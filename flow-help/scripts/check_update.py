#!/usr/bin/env python3
"""
FLO.W 使用助手（flow-help）轻量版本检查与多源安全更新脚本。

特性：
- 仅使用 Python 3 标准库，跨 macOS / Windows / Linux 零第三方依赖。
- 支持多源顺序容灾（优先 CDN 镜像 + GitHub 备用），绝不访问 21obsidian.com 消耗官网主站资源。
- 严格安全防护：强制 HTTPS + 允许域名白名单（含重定向校验）、下载/解压体积上限、
  SHA-256 完整性校验、Zip Slip 严格 relative_to 校验、拒绝压缩包符号链接。
- 24 小时成功节流 + 6 小时失败退避（杜绝无代理/断网环境每轮对话重复等待 3 秒）。
- 跨平台原子更新：Windows 下对运行中的 scripts/ 采用逐文件安全覆盖 + 跨目录回滚保护；
  纳入 references/、scripts/、assets/ 受管同步，100% 保护用户 local-state.json；
  更新后刷新父目录（如 ~/.workbuddy/skills/）mtime 触发客户端实时重载。
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import io
import json
import os
import pathlib
import platform
import shutil
import stat
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from typing import Any

TZ_CST = dt.timezone(dt.timedelta(hours=8))
SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
VERSION_JSON = SKILL_DIR / "version.json"

THROTTLE_SECONDS = 24 * 3600
FAILURE_BACKOFF_SECONDS = 6 * 3600
HTTP_TIMEOUT_SEC = 3.0
DOWNLOAD_TIMEOUT_SEC = 45.0
MAX_MANIFEST_BYTES = 2 * 1024 * 1024
MAX_ZIP_BYTES = 50 * 1024 * 1024
MAX_UNZIP_BYTES = 100 * 1024 * 1024

MANAGED_DIRS = ("references", "scripts", "assets")

ALLOWED_HTTPS_HOSTS = {
    "pic.eryinote.com",
    "github.com",
    "raw.githubusercontent.com",
    "objects.githubusercontent.com",
    "release-assets.githubusercontent.com",
    "codeload.github.com",
}


def configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def now_cst() -> dt.datetime:
    return dt.datetime.now(TZ_CST)


def now_cst_iso() -> str:
    return now_cst().isoformat(timespec="seconds")


def load_local_version() -> dict[str, Any]:
    if not VERSION_JSON.exists():
        return {}
    try:
        data = json.loads(VERSION_JSON.read_text(encoding="utf-8-sig"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError, ValueError):
        return {}


def save_local_version(data: dict[str, Any]) -> None:
    tmp = VERSION_JSON.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, VERSION_JSON)


def parse_semver(v: str) -> tuple[int, ...]:
    nums = []
    for part in str(v or "0").lstrip("vV").split("."):
        digits = "".join(ch for ch in part if ch.isdigit())
        nums.append(int(digits) if digits else 0)
    return tuple(nums)


def is_newer(remote: dict[str, Any], local: dict[str, Any]) -> bool:
    rv = str(remote.get("version") or "")
    lv = str(local.get("version") or "")
    if rv and lv and parse_semver(rv) > parse_semver(lv):
        return True
    rh = str(remote.get("content_hash") or "")
    lh = str(local.get("content_hash") or "")
    if rv == lv and rh and lh and rh != lh:
        return True
    return False


def validate_https_url(url: str) -> str:
    parsed = urllib.parse.urlparse(str(url or "").strip())
    if parsed.scheme.lower() != "https":
        raise ValueError(f"仅允许 HTTPS 协议下载，已拒绝：{url}")
    host = (parsed.hostname or "").lower()
    if host not in ALLOWED_HTTPS_HOSTS:
        raise ValueError(f"远端域名不在允许白名单内，已拒绝：{host or url}")
    return parsed.geturl()


class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    """校验重定向后的目标地址同样满足 HTTPS + 域名白名单。"""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        resolved = urllib.parse.urljoin(req.full_url, newurl)
        validate_https_url(resolved)
        return super().redirect_request(req, fp, code, msg, headers, resolved)


def http_get_bytes(url: str, timeout: float, max_bytes: int, user_agent: str) -> bytes:
    safe_url = validate_https_url(url)
    opener = urllib.request.build_opener(SafeRedirectHandler())
    req = urllib.request.Request(
        safe_url,
        headers={
            "User-Agent": user_agent,
            "Accept": "application/json, application/octet-stream, */*",
        },
    )
    with opener.open(req, timeout=timeout) as resp:
        final_url = resp.geturl()
        if final_url:
            validate_https_url(final_url)
        chunks: list[bytes] = []
        total = 0
        while True:
            chunk = resp.read(65536)
            if not chunk:
                break
            total += len(chunk)
            if total > max_bytes:
                raise ValueError(f"远端响应超过体积上限（>{max_bytes // (1024 * 1024)} MB），已中止下载。")
            chunks.append(chunk)
        return b"".join(chunks)


def get_url_list(src: dict[str, Any], list_key: str, single_key: str) -> list[str]:
    urls: list[str] = []
    raw_list = src.get(list_key)
    if isinstance(raw_list, list):
        for item in raw_list:
            if isinstance(item, str) and item.strip() and item.strip() not in urls:
                urls.append(item.strip())
    single = src.get(single_key)
    if isinstance(single, str) and single.strip() and single.strip() not in urls:
        urls.append(single.strip())
    return urls


def timestamp_within(iso_str: Any, window_sec: float) -> bool:
    if not iso_str:
        return False
    try:
        prev = dt.datetime.fromisoformat(str(iso_str))
        if prev.tzinfo is None:
            prev = prev.replace(tzinfo=TZ_CST)
        age = (now_cst() - prev).total_seconds()
        return 0 <= age < window_sec
    except ValueError:
        return False


def check_remote(local: dict[str, Any], force: bool, repo_override: str | None) -> dict[str, Any]:
    src = dict(local.get("update_source") or {})
    ua_ver = str(local.get("version") or "0.2.5")
    user_agent = f"flow-help-skill-updater/{ua_ver}"

    if repo_override:
        src["repo"] = repo_override
        src["manifest_urls"] = [f"https://raw.githubusercontent.com/{repo_override}/main/flow-help/version.json"]
        src["release_zip_urls"] = [f"https://github.com/{repo_override}/releases/latest/download/flow-help.zip"]
        src["manifest_url"] = src["manifest_urls"][0]
        src["release_zip_url"] = src["release_zip_urls"][0]
        src["remote_enabled"] = True

    if not src.get("remote_enabled") and not repo_override:
        return {
            "status": "disabled",
            "local_version": local.get("version"),
            "message": "远端自动更新尚未启用（当前为本地模式）。",
        }

    # 24 小时成功节流 + 6 小时失败退避
    if not force:
        if timestamp_within(local.get("last_checked_at"), THROTTLE_SECONDS):
            return {
                "status": "throttled",
                "local_version": local.get("version"),
                "last_checked_at": local.get("last_checked_at"),
                "message": "24 小时内已检查过版本，跳过重复联网。",
            }
        if timestamp_within(local.get("last_failed_at"), FAILURE_BACKOFF_SECONDS):
            return {
                "status": "backoff_skipped",
                "local_version": local.get("version"),
                "last_failed_at": local.get("last_failed_at"),
                "message": "6 小时内联网检查失败过，已自动退避跳过，避免拖慢对话。",
            }

    manifest_urls = get_url_list(src, "manifest_urls", "manifest_url")
    if not manifest_urls:
        return {"status": "disabled", "message": "未配置远端 manifest 地址。"}

    remote: dict[str, Any] | None = None
    last_error = ""
    used_manifest_url = ""
    for m_url in manifest_urls:
        try:
            raw = http_get_bytes(m_url, timeout=HTTP_TIMEOUT_SEC, max_bytes=MAX_MANIFEST_BYTES, user_agent=user_agent)
            parsed = json.loads(raw.decode("utf-8-sig"))
            if not isinstance(parsed, dict):
                raise ValueError("远端清单格式异常（非 JSON 对象）")
            remote = parsed
            used_manifest_url = m_url
            break
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, UnicodeDecodeError, ValueError, OSError) as exc:
            last_error = f"{m_url}: {exc}"
            continue

    if remote is None:
        # 写入失败退避时间戳，彻底避免无代理/断网用户每轮对话重复卡等
        local["last_failed_at"] = now_cst_iso()
        try:
            save_local_version(local)
        except OSError:
            pass
        return {
            "status": "offline_skipped",
            "local_version": local.get("version"),
            "error": last_error,
            "message": "网络不可达或检查超时，已静默跳过并退避 6 小时，继续使用本地资料。",
        }

    # 成功获取清单，记录检查时间并清除失败退避
    local["last_checked_at"] = now_cst_iso()
    local.pop("last_failed_at", None)
    try:
        save_local_version(local)
    except OSError:
        pass

    remote_src = remote.get("update_source") if isinstance(remote.get("update_source"), dict) else {}
    zip_urls = get_url_list(remote_src, "release_zip_urls", "release_zip_url") or get_url_list(src, "release_zip_urls", "release_zip_url")

    if is_newer(remote, local):
        return {
            "status": "update_available",
            "local_version": local.get("version"),
            "remote_version": remote.get("version"),
            "remote_updated_at": remote.get("updated_at"),
            "remote_summary": remote.get("summary") or "文档与问答资料已更新",
            "manifest_url_used": used_manifest_url,
            "release_zip_url": zip_urls[0] if zip_urls else None,
            "release_zip_urls": zip_urls,
            "zip_sha256": remote.get("zip_sha256"),
        }

    return {
        "status": "up_to_date",
        "local_version": local.get("version"),
        "remote_version": remote.get("version"),
        "manifest_url_used": used_manifest_url,
        "message": "当前已是最新版本。",
    }


def _rmtree_robust(path: pathlib.Path) -> None:
    if not path.exists():
        return

    def on_rm_error(func, p, _exc):
        try:
            os.chmod(p, stat.S_IWRITE | stat.S_IREAD | stat.S_IEXEC)
            func(p)
        except OSError:
            pass

    for attempt in range(3):
        try:
            shutil.rmtree(path, onerror=on_rm_error)
            return
        except OSError:
            if attempt < 2:
                time.sleep(0.15)


def _sync_scripts_per_file(src_scripts: pathlib.Path, dst_scripts: pathlib.Path, backup_dir: pathlib.Path) -> None:
    """
    Windows 安全策略：对当前脚本所在的 scripts/ 不做整目录 os.replace，
    改用逐文件备份 + .tmp 原子替换，彻底规避 WinError 5/32 文件锁崩溃。
    """
    if backup_dir.exists():
        _rmtree_robust(backup_dir)
    if dst_scripts.exists():
        shutil.copytree(dst_scripts, backup_dir, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.tmp", "*.old"))
    dst_scripts.mkdir(parents=True, exist_ok=True)

    new_rel_files: set[pathlib.Path] = set()
    for p in sorted(src_scripts.rglob("*")):
        if p.is_file():
            if "__pycache__" in p.parts or p.name == ".DS_Store" or p.name.endswith(".tmp"):
                continue
            rel = p.relative_to(src_scripts)
            new_rel_files.add(rel)
            target = dst_scripts / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            tmp_file = target.with_name(f".{target.name}.new.tmp")
            shutil.copy2(p, tmp_file)
            try:
                os.replace(tmp_file, target)
            except PermissionError:
                # Windows 极端占用回退：先把旧文件改名再替换
                old_file = target.with_name(f".{target.name}.old")
                if old_file.exists():
                    try:
                        old_file.unlink()
                    except OSError:
                        pass
                if target.exists():
                    os.replace(target, old_file)
                os.replace(tmp_file, target)
                try:
                    if old_file.exists():
                        old_file.unlink()
                except OSError:
                    pass

    # 清理新版已删除的旧脚本文件（跳过 __pycache__ 与临时文件）
    for existing in sorted(dst_scripts.rglob("*")):
        if not existing.is_file():
            continue
        if "__pycache__" in existing.parts or existing.name.endswith(".old") or existing.name.endswith(".tmp"):
            continue
        rel = existing.relative_to(dst_scripts)
        if rel not in new_rel_files:
            try:
                existing.unlink()
            except OSError:
                pass


def touch_workbuddy_directory_stamps() -> bool:
    """
    刷新 SKILL_DIR 与其父目录（如 ~/.workbuddy/skills/）的 mtime，
    并在 skills 父目录下执行一次瞬时占位创建/删除，强制触发 WorkBuddy local_directory_stamp 重扫。
    """
    parent_touched = False
    for target_dir in (SKILL_DIR, SKILL_DIR.parent):
        try:
            os.utime(target_dir, None)
            if target_dir == SKILL_DIR.parent:
                parent_touched = True
        except OSError:
            pass

    if SKILL_DIR.parent.name == "skills" and os.access(SKILL_DIR.parent, os.W_OK):
        marker = SKILL_DIR.parent / f".flow-help-refresh-{os.getpid()}.tmp"
        try:
            marker.write_text("", encoding="utf-8")
            parent_touched = True
        except OSError:
            pass
        finally:
            try:
                if marker.exists():
                    marker.unlink()
            except OSError:
                pass
            try:
                os.utime(SKILL_DIR.parent, None)
            except OSError:
                pass
    return parent_touched


def apply_zip_bytes(zip_bytes: bytes, expected_sha256: str | None = None) -> dict[str, Any]:
    """校验压缩包结构与哈希，并将 flow-help/ 下的受管目录与核心文件事务化替换到当前 Skill 目录。"""
    if len(zip_bytes) > MAX_ZIP_BYTES:
        raise ValueError(f"压缩包体积超限（>{MAX_ZIP_BYTES // (1024 * 1024)} MB），已取消更新。")

    if expected_sha256:
        actual = hashlib.sha256(zip_bytes).hexdigest().lower()
        want = str(expected_sha256).strip().lower()
        if actual != want:
            raise ValueError(f"压缩包 SHA-256 校验不通过（期望 {want[:12]}...，实际 {actual[:12]}...），已取消更新。")

    with tempfile.TemporaryDirectory(prefix="flow-help-update-") as tmp_dir:
        tmp_root = pathlib.Path(tmp_dir)
        tmp_root_resolved = tmp_root.resolve()
        with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
            total_uncompressed = 0
            for info in zf.infolist():
                # 拒绝压缩包内符号链接
                mode = info.external_attr >> 16
                if stat.S_ISLNK(mode):
                    raise ValueError(f"压缩包包含符号链接条目，已拒绝：{info.filename}")
                # 严格 Zip Slip 路径穿越防护（杜绝 startswith 前缀绕过）
                target = (tmp_root / info.filename).resolve()
                try:
                    target.relative_to(tmp_root_resolved)
                except ValueError as exc:
                    raise ValueError(f"压缩包包含非法路径：{info.filename}") from exc
                total_uncompressed += max(0, info.file_size)
                if total_uncompressed > MAX_UNZIP_BYTES:
                    raise ValueError("压缩包解压后体积超限，已拒绝解压。")
            zf.extractall(tmp_root)

        # 兼容顶层直接是 SKILL.md 或包一层 flow-help/
        if (tmp_root / "flow-help" / "SKILL.md").is_file():
            src_skill = tmp_root / "flow-help"
        elif (tmp_root / "SKILL.md").is_file():
            src_skill = tmp_root
        else:
            raise ValueError("压缩包中缺少 SKILL.md，已取消更新以保护现有文件。")

        if not (src_skill / "version.json").is_file():
            raise ValueError("压缩包中缺少 version.json，已取消更新。")

        new_meta = json.loads((src_skill / "version.json").read_text(encoding="utf-8-sig"))
        if not isinstance(new_meta, dict):
            raise ValueError("压缩包中的 version.json 格式异常，已取消更新。")
        new_meta["last_checked_at"] = now_cst_iso()
        new_meta.pop("last_failed_at", None)

        # 事务化替换受管目录（references / scripts / assets）、SKILL.md 与 version.json；
        # 100% 保护用户本地记忆文件 local-state.json，任一步失败整体回滚。
        dir_backups: list[tuple[str, pathlib.Path, pathlib.Path, bool]] = []
        scripts_backup = SKILL_DIR / ".scripts.bak"
        scripts_updated = False
        skill_md_bak = SKILL_DIR / ".SKILL.md.bak"
        skill_md_dst = SKILL_DIR / "SKILL.md"
        skill_md_updated = False

        try:
            # 1. 先准备并切换除 scripts 之外的受管目录（references、assets）
            for sub in ("references", "assets"):
                src_sub = src_skill / sub
                dst_sub = SKILL_DIR / sub
                staging = SKILL_DIR / f".{sub}.staging"
                backup = SKILL_DIR / f".{sub}.bak"
                _rmtree_robust(staging)
                _rmtree_robust(backup)

                had_dst = dst_sub.exists()
                if src_sub.is_dir():
                    shutil.copytree(src_sub, staging)
                    if had_dst:
                        os.replace(dst_sub, backup)
                    os.replace(staging, dst_sub)
                    dir_backups.append((sub, dst_sub, backup, had_dst))
                elif had_dst:
                    # 新版已移除该受管目录时，安全归档并在提交后清理
                    os.replace(dst_sub, backup)
                    dir_backups.append((sub, dst_sub, backup, had_dst))

            # 2. 更新 scripts/（跨平台兼容：Windows 用逐文件替换，避免替换运行中目录报 WinError 5/32）
            src_scripts = src_skill / "scripts"
            dst_scripts = SKILL_DIR / "scripts"
            if src_scripts.is_dir():
                if platform.system() == "Windows":
                    _sync_scripts_per_file(src_scripts, dst_scripts, scripts_backup)
                    scripts_updated = True
                else:
                    staging = SKILL_DIR / ".scripts.staging"
                    _rmtree_robust(staging)
                    _rmtree_robust(scripts_backup)
                    had_dst = dst_scripts.exists()
                    shutil.copytree(src_scripts, staging)
                    if had_dst:
                        os.replace(dst_scripts, scripts_backup)
                    os.replace(staging, dst_scripts)
                    dir_backups.append(("scripts", dst_scripts, scripts_backup, had_dst))

            # 3. 原子替换 SKILL.md
            if skill_md_dst.is_file():
                shutil.copy2(skill_md_dst, skill_md_bak)
            skill_md_tmp = SKILL_DIR / ".SKILL.md.new.tmp"
            shutil.copy2(src_skill / "SKILL.md", skill_md_tmp)
            os.replace(skill_md_tmp, skill_md_dst)
            skill_md_updated = True

            # 4. 原子写入 version.json
            save_local_version(new_meta)

        except Exception:
            # 发生任何失败时统一回滚，绝不留半更新撕裂状态
            if skill_md_updated and skill_md_bak.is_file():
                try:
                    os.replace(skill_md_bak, skill_md_dst)
                except OSError:
                    pass
            if scripts_updated and scripts_backup.is_dir():
                try:
                    _sync_scripts_per_file(scripts_backup, SKILL_DIR / "scripts", SKILL_DIR / ".scripts.rollback.tmp")
                except OSError:
                    pass
            for _sub, dst_sub, backup, had_dst in reversed(dir_backups):
                try:
                    if dst_sub.exists():
                        _rmtree_robust(dst_sub)
                    if had_dst and backup.exists():
                        os.replace(backup, dst_sub)
                except OSError:
                    pass
            raise
        finally:
            # 清理临时 staging / backup
            for sub in MANAGED_DIRS:
                _rmtree_robust(SKILL_DIR / f".{sub}.staging")
                _rmtree_robust(SKILL_DIR / f".{sub}.bak")
            _rmtree_robust(SKILL_DIR / ".scripts.rollback.tmp")
            for leftover in (skill_md_bak, SKILL_DIR / ".SKILL.md.new.tmp"):
                try:
                    if leftover.exists():
                        leftover.unlink()
                except OSError:
                    pass

        parent_touched = touch_workbuddy_directory_stamps()
        local_state_preserved = (
            (pathlib.Path.home() / ".flow-help" / "local-state.json").is_file()
            or (SKILL_DIR / "local-state.json").is_file()
        )
        assets_synced = (SKILL_DIR / "assets").is_dir()

        return {
            "status": "updated",
            "version": new_meta.get("version"),
            "updated_at": new_meta.get("updated_at"),
            "summary": new_meta.get("summary"),
            "counts": new_meta.get("counts"),
            "local_state_preserved": local_state_preserved,
            "assets_synced": assets_synced,
            "parent_mtime_touched": parent_touched,
            "note": "更新已完成，本地记住的笔记库路径已原样保留。请新开一轮对话（必要时重启客户端或刷新技能列表）以加载最新规则。",
        }


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description="FLO.W 使用助手版本检测与多源安全更新脚本")
    parser.add_argument("--force", action="store_true", help="忽略 24 小时节流与 6 小时失败退避立即检查")
    parser.add_argument("--apply", action="store_true", help="从远端多源下载最新 flow-help.zip 并事务化更新")
    parser.add_argument("--local-zip", type=pathlib.Path, default=None, help="从本地 zip 包执行离线覆盖更新（测试或内网使用）")
    parser.add_argument("--sha256", type=str, default=None, help="可选：配合 --local-zip 校验压缩包 SHA-256")
    parser.add_argument("--repo", type=str, default=None, help="临时覆盖 GitHub 仓库（owner/repo）")
    args = parser.parse_args()

    local = load_local_version()
    ua_ver = str(local.get("version") or "0.2.5")
    user_agent = f"flow-help-skill-updater/{ua_ver}"

    if args.local_zip:
        try:
            if not args.local_zip.is_file():
                raise FileNotFoundError(f"找不到本地更新包：{args.local_zip}")
            res = apply_zip_bytes(args.local_zip.read_bytes(), expected_sha256=args.sha256)
            print(json.dumps(res, ensure_ascii=False, indent=2))
            return 0
        except Exception as exc:
            print(json.dumps({"status": "error", "message": f"本地更新失败：{exc}"}, ensure_ascii=False, indent=2))
            return 1

    if args.apply:
        chk = check_remote(local, force=True, repo_override=args.repo)
        if chk.get("status") in ("disabled", "offline_skipped"):
            print(json.dumps({"status": "error", "reason": chk.get("status"), "message": chk.get("message") or "无法连接远端更新源。"}, ensure_ascii=False, indent=2))
            return 1
        zip_urls = chk.get("release_zip_urls") or get_url_list(local.get("update_source") or {}, "release_zip_urls", "release_zip_url")
        if not zip_urls:
            print(json.dumps({"status": "error", "message": "未找到远端 release_zip_urls，无法拉取更新。"}, ensure_ascii=False, indent=2))
            return 1
        last_err = ""
        for z_url in zip_urls:
            try:
                blob = http_get_bytes(z_url, timeout=DOWNLOAD_TIMEOUT_SEC, max_bytes=MAX_ZIP_BYTES, user_agent=user_agent)
                res = apply_zip_bytes(blob, expected_sha256=chk.get("zip_sha256"))
                res["download_url_used"] = z_url
                print(json.dumps(res, ensure_ascii=False, indent=2))
                return 0
            except Exception as exc:
                last_err = f"{z_url}: {exc}"
                continue
        print(json.dumps({"status": "error", "message": f"所有更新源下载均失败：{last_err}"}, ensure_ascii=False, indent=2))
        return 1

    res = check_remote(local, force=args.force, repo_override=args.repo)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
