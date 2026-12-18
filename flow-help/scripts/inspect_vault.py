#!/usr/bin/env python3
"""
FLO.W Obsidian 本地笔记库严格只读体检脚本（零第三方依赖）。

用途：
在 WorkBuddy 回答用户排错/配置问题前，以严格只读方式快速核对用户本机笔记库与目标文件的真实状态，
把「凭感觉猜原因」升级为「先看真实配置与文件再给一步动作」。

安全底线：
1. 100% 严格只读：绝不创建、修改、移动或删除用户笔记库中的任何文件。
2. 严守隐私白名单：绝不读取或打印 license、mobileAccess、密码、API Key、Access Key、Token、邮箱等敏感字段。
3. 零外部依赖：仅使用 Python 3 标准库，兼容 macOS / Windows / Linux（含 UTF-8 管道与 BOM/CRLF 容错）。

用法（Windows 可用 py -3 或 python）：
  python3 scripts/inspect_vault.py                          # 自动查找：~/.flow-help/local-state.json → 当前目录 → Obsidian 已打开库列表
  python3 scripts/inspect_vault.py --vault-name "FLO.W"     # 按截图左下角库名精准匹配
  python3 scripts/inspect_vault.py "/path/to/FLO.W Obsidian" # 检查指定库并记住到 ~/.flow-help/local-state.json
  python3 scripts/inspect_vault.py --file "任务/Doing/示例任务.md"
  python3 scripts/inspect_vault.py --set-vault "/path/to/FLO.W Obsidian"
  python3 scripts/inspect_vault.py --show-state | --clear-state
"""

from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import json
import os
import pathlib
import platform
import re
import sys
from typing import Any

TZ_CST = dt.timezone(dt.timedelta(hours=8))
SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
LOCAL_STATE_JSON = pathlib.Path.home() / ".flow-help" / "local-state.json"
LEGACY_LOCAL_STATE_JSON = SKILL_DIR / "local-state.json"

CORE_FOLDERS = ("主页", "笔记", "任务", "项目", "领域", "信息", "Inbox", "工具")

SKIP_SCAN_DIRS = {
    "node_modules",
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "Library",
    "Applications",
    "AppData",
    "Program Files",
    "Program Files (x86)",
    "Windows",
    "System",
    "Pictures",
    "Photos",
    "Music",
    "Movies",
}

SENSITIVE_PROP_KEYWORDS = (
    "key",
    "token",
    "secret",
    "password",
    "passwd",
    "cookie",
    "auth",
    "密码",
    "密钥",
    "口令",
)

KNOWN_CONFLICT_PLUGINS = {
    "open-tab-settings": "易导致模板无法编辑或 Base 切视图报「找不到视图」",
    "nutstore-sync": "易挡住下拉列表，或夹带第三方 AI 窗口与同步冲突",
    "obsidian-icon-folder": "易引起电脑与手机端显示不一致或同步异常",
    "obsidian-tasks-plugin": "会在属性里生成 TQ 开头字段，与行动页筛选口径不同",
    "day-planner": "与日笔记联动需核对目录（笔记/Log）与格式（YYYYMMDD - 日笔记）",
}

SYNC_PLUGINS = {
    "remotely-save": "Remotely Save",
    "obsidian-livesync": "Self-hosted LiveSync",
    "nutstore-sync": "坚果云同步插件",
    "obsidian-git": "Obsidian Git",
    "fast-note-sync": "Fast Note Sync",
}

CLOUD_PATH_MARKERS = (
    ("icloud", "iCloud 云盘"),
    ("onedrive", "OneDrive 同步目录"),
    ("nutstore", "坚果云同步目录"),
    ("坚果云", "坚果云同步目录"),
    ("google drive", "Google Drive 同步目录"),
    ("googledrive", "Google Drive 同步目录"),
    ("baidunetdisk", "百度网盘同步目录"),
    ("百度网盘", "百度网盘同步目录"),
    ("dropbox", "Dropbox 同步目录"),
)


def configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def safe_resolve(path: pathlib.Path) -> pathlib.Path | None:
    try:
        return path.expanduser().resolve()
    except (OSError, RuntimeError):
        return None


def safe_read_json(path: pathlib.Path) -> tuple[Any | None, str | None]:
    try:
        if not path.is_file():
            return None, "missing"
        return json.loads(path.read_text(encoding="utf-8-sig")), None
    except Exception as exc:
        return None, f"parse_error: {exc.__class__.__name__}"


def parse_version_tuple(v: str) -> tuple[int, ...]:
    nums = re.findall(r"\d+", v or "")
    return tuple(int(x) for x in nums[:3]) if nums else ()


def get_obsidian_config_dirs() -> list[pathlib.Path]:
    system = platform.system()
    home = pathlib.Path.home()
    candidates: list[pathlib.Path] = []
    if system == "Darwin":
        candidates.append(home / "Library" / "Application Support" / "obsidian")
    elif system == "Windows":
        appdata = os.environ.get("APPDATA")
        if appdata:
            candidates.append(pathlib.Path(appdata) / "obsidian")
    else:
        candidates.append(home / ".config" / "obsidian")
        candidates.append(home / ".var" / "app" / "md.obsidian.Obsidian" / "config" / "obsidian")
    return candidates


def detect_local_obsidian_version() -> dict[str, Any]:
    """只读检测本机桌面版 Obsidian 渲染器版本号（obsidian-*.asar）。"""
    versions: list[str] = []
    for base in get_obsidian_config_dirs():
        try:
            if not base.is_dir():
                continue
            for p in base.glob("obsidian-*.asar"):
                m = re.match(r"obsidian-(\d+\.\d+\.\d+)\.asar$", p.name)
                if m:
                    versions.append(m.group(1))
        except OSError:
            continue
    if not versions:
        return {
            "detected": False,
            "version": None,
            "meets_1_14_4": None,
            "ribbon_tab_hint": None,
            "note": "未检测到热更新 asar（若是官网全新安装且尚未触发过热更新属正常，可在 Obsidian「设置 → 关于」查看版本号）。",
        }

    latest = sorted(versions, key=parse_version_tuple)[-1]
    vt = parse_version_tuple(latest)
    meets = vt >= (1, 14, 4)
    ribbon_tab = "设置 → 界面 → 显示功能区" if vt >= (1, 15, 0) else "设置 → 外观 → 显示功能区"
    return {
        "detected": True,
        "version": latest,
        "meets_1_14_4": meets,
        "ribbon_tab_hint": ribbon_tab,
    }


def detect_nested_vault(root: pathlib.Path, max_entries: int = 40) -> str | None:
    """检查指定目录是否选错了外层解压套壳目录（.obsidian 藏在下一层或下两层目录里）。"""
    try:
        entries = sorted(root.iterdir())
    except OSError:
        return None
    scanned = 0
    for depth1 in entries:
        if scanned >= max_entries:
            break
        try:
            if not depth1.is_dir() or depth1.name.startswith(".") or depth1.name in SKIP_SCAN_DIRS:
                continue
            scanned += 1
            if (depth1 / ".obsidian").is_dir():
                return depth1.name
            sub_scanned = 0
            for depth2 in sorted(depth1.iterdir()):
                if sub_scanned >= 25:
                    break
                try:
                    if not depth2.is_dir() or depth2.name.startswith(".") or depth2.name in SKIP_SCAN_DIRS:
                        continue
                    sub_scanned += 1
                    if (depth2 / ".obsidian").is_dir():
                        return f"{depth1.name}/{depth2.name}"
                except OSError:
                    continue
        except OSError:
            continue
    return None


def _strip_unquoted_yaml_comment(val: str) -> str:
    """剥离 YAML 行内非引号包裹的 `# 注释`。"""
    in_single = False
    in_double = False
    for idx, ch in enumerate(val):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or val[idx - 1].isspace():
                return val[:idx].rstrip()
    return val.rstrip()


def _split_yaml_inline_list(inner: str) -> list[str]:
    """按引号外逗号切分 YAML 行内数组（兼容 ["[[A, B]]", "[[C]]"]）。"""
    items: list[str] = []
    buf: list[str] = []
    in_single = False
    in_double = False
    for ch in inner:
        if ch == "'" and not in_double:
            in_single = not in_single
            buf.append(ch)
        elif ch == '"' and not in_single:
            in_double = not in_double
            buf.append(ch)
        elif ch == "," and not in_single and not in_double:
            token = "".join(buf).strip()
            if token:
                items.append(token.strip('"').strip("'"))
            buf = []
        else:
            buf.append(ch)
    tail = "".join(buf).strip()
    if tail:
        items.append(tail.strip('"').strip("'"))
    return items


def _strip_yaml_quotes(val: str) -> str:
    val = val.strip()
    if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
        return val[1:-1]
    return val


def _mask_sensitive_properties(props: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k in list(props.keys())[:20]:
        kl = k.lower()
        if any(word in kl for word in SENSITIVE_PROP_KEYWORDS):
            out[k] = "[已脱敏]"
        else:
            out[k] = props[k]
    return out


def inspect_markdown_frontmatter(file_path: pathlib.Path) -> dict[str, Any]:
    raw = file_path.read_text(encoding="utf-8-sig", errors="replace")
    m = re.match(r"^---[ \t]*\r?\n(.*?)(?:\r?\n)?---[ \t]*(?:\r?\n|$)", raw, flags=re.S)
    if not m:
        return {
            "kind": "markdown",
            "has_frontmatter": False,
            "properties": {},
            "findings": ["该笔记顶部没有属性栏（YAML Frontmatter），若是在 Inbox 直接新建的，建议改从右侧 FLO.W 面板创建或补上对应属性。"],
        }

    fm_lines = m.group(1).splitlines()
    props: dict[str, Any] = {}
    cur_key: str | None = None
    in_block_scalar = False
    block_indent = 0
    block_buf: list[str] = []

    def flush_block() -> None:
        nonlocal in_block_scalar, block_buf
        if in_block_scalar and cur_key is not None:
            props[cur_key] = "\n".join(block_buf).strip()
        in_block_scalar = False
        block_buf = []

    for line in fm_lines:
        if in_block_scalar:
            if line.strip() == "":
                block_buf.append("")
                continue
            indent = len(line) - len(line.lstrip(" \t"))
            if indent >= block_indent and indent > 0:
                block_buf.append(line[block_indent:] if len(line) >= block_indent else line.lstrip())
                continue
            flush_block()

        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if re.match(r"^\s*-\s+", line) and cur_key:
            raw_item = re.sub(r"^\s*-\s+", "", line)
            val = _strip_yaml_quotes(_strip_unquoted_yaml_comment(raw_item))
            if not isinstance(props.get(cur_key), list):
                props[cur_key] = [props[cur_key]] if props.get(cur_key) not in (None, "") else []
            props[cur_key].append(val)
            continue

        kv = re.match(r"^([^:\n]+?):\s*(.*)$", line)
        if kv:
            cur_key = kv.group(1).strip().strip('"').strip("'")
            raw_val = _strip_unquoted_yaml_comment(kv.group(2).strip())
            if raw_val in ("|", ">", "|-", ">-", "|+", ">+"):
                in_block_scalar = True
                block_indent = 2
                block_buf = []
                props[cur_key] = ""
            elif raw_val.startswith("[") and raw_val.endswith("]"):
                inner = raw_val[1:-1].strip()
                props[cur_key] = _split_yaml_inline_list(inner) if inner else []
            else:
                props[cur_key] = _strip_yaml_quotes(raw_val)

    flush_block()

    findings: list[str] = []
    flow_val = props.get("FLO.W")
    if flow_val is None:
        for k in props:
            if k.lower() == "flo.w" and k != "FLO.W":
                findings.append(f"属性名大小写不标准：当前是 `{k}`，应为全大写 `FLO.W`。")
    else:
        vals = flow_val if isinstance(flow_val, list) else [flow_val]
        valid_flow = {"Note", "Task", "Project", "Area", "Info"}
        for v in vals:
            if v and v not in valid_flow:
                findings.append(f"`FLO.W` 属性值 `{v}` 不在标准集合（Note/Task/Project/Area/Info）内，需注意首字母大写。")

    status_val = props.get("Status")
    if status_val is None:
        for k in props:
            if k.lower() == "status" and k != "Status":
                findings.append(f"属性名大小写不标准：当前是 `{k}`，应为 `Status`。")
    else:
        svals = status_val if isinstance(status_val, list) else [status_val]
        for v in svals:
            if v and v.lower() in {"todo", "doing", "done"} and v not in {"Todo", "Doing", "Done"}:
                findings.append(f"`Status` 值 `{v}` 大小写不标准，应为首字母大写（Todo/Doing/Done）。")
            elif v and v.lower() in {"doen", "dnoe"}:
                findings.append(f"`Status` 值 `{v}` 疑似拼写错误，应为 `Done`。")

    note_type = props.get("笔记类型")
    if note_type:
        nvals = note_type if isinstance(note_type, list) else [note_type]
        for v in nvals:
            if v and v.lower() in {"log", "ask", "exp", "how", "idea", "ref"} and v not in {"Log", "Ask", "Exp", "How", "Idea", "Ref"}:
                findings.append(f"`笔记类型` 值 `{v}` 大小写不标准，应为首字母大写（如 Ask / Log）。")

    flow_list = flow_val if isinstance(flow_val, list) else ([flow_val] if flow_val else [])
    if "Task" in flow_list:
        task_type = props.get("任务类型")
        tt_list = task_type if isinstance(task_type, list) else ([task_type] if task_type else [])
        has_date = bool(props.get("计划开始")) or bool(props.get("计划结束"))
        if has_date and "日程" not in tt_list:
            findings.append("该任务填了计划日期，但「任务类型」不是「日程」，因此不会显示在预设「日程日历」视图里。")
        if "日程" in tt_list and not has_date:
            findings.append("该任务「任务类型」为「日程」，但未填写「计划开始」或「计划结束」，因此不会显示在「日程日历」里。")

    for rel_key in ("关联领域", "关联项目", "关联任务", "关联笔记"):
        rv = props.get(rel_key)
        if not rv:
            continue
        rvals = rv if isinstance(rv, list) else [rv]
        plain = [x for x in rvals if x and not (x.startswith("[[") and x.endswith("]]"))]
        if plain:
            findings.append(f"`{rel_key}` 中有纯文本值 `{', '.join(plain[:3])}`（缺少 `[[ ]]` 双链括号），无法建立真正关联。")

    return {
        "kind": "markdown",
        "has_frontmatter": True,
        "properties": _mask_sensitive_properties(props),
        "findings": findings,
    }


def inspect_base_file(file_path: pathlib.Path) -> dict[str, Any]:
    raw = file_path.read_text(encoding="utf-8-sig", errors="replace")
    view_names = re.findall(r"^\s*name:\s*(.+?)\s*$", raw, flags=re.M)
    view_types = re.findall(r"^\s*-\s*type:\s*(.+?)\s*$", raw, flags=re.M)
    in_folders = re.findall(r'file\.inFolder\(["\']([^"\']+)["\']\)', raw)
    return {
        "kind": "base",
        "view_count": len(view_names),
        "view_names": [_strip_yaml_quotes(v) for v in view_names[:20]],
        "view_types": [t.strip() for t in view_types[:20]],
        "referenced_folders": sorted(set(in_folders)),
        "findings": [],
    }


def detect_windows_storage_risks(root: pathlib.Path) -> dict[str, Any]:
    """检测 Windows 下的 SMB UNC 路径、网络映射盘、可移动 U 盘与 exFAT/FAT 分区。"""
    raw_str = str(root)
    is_unc = raw_str.startswith("\\\\") or raw_str.startswith("//")
    drive_type: str | None = None
    fs_name: str | None = None

    if platform.system() == "Windows" and not is_unc and root.drive:
        drive_root = root.drive.rstrip("\\/") + "\\"
        try:
            k32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
            dt_code = k32.GetDriveTypeW(drive_root)
            if dt_code == 2:
                drive_type = "removable"
            elif dt_code == 4:
                drive_type = "network_mapped"
            fs_buf = ctypes.create_unicode_buffer(64)
            if k32.GetVolumeInformationW(drive_root, None, 0, None, None, None, fs_buf, 64):
                fs_name = fs_buf.value or None
        except Exception:
            pass

    return {
        "is_windows_unc_smb": is_unc,
        "windows_drive_type": drive_type,
        "windows_filesystem": fs_name,
    }


def inspect_vault(vault_path: pathlib.Path, target_file: str | None = None) -> dict[str, Any]:
    root = safe_resolve(vault_path)
    if root is None:
        return {
            "vault_path": str(vault_path),
            "os": platform.system(),
            "obsidian_desktop": detect_local_obsidian_version(),
            "alerts": [f"路径解析失败（可能含循环符号链接或权限不足）：{vault_path}"],
            "checks": {},
        }

    result: dict[str, Any] = {
        "vault_path": str(root),
        "os": platform.system(),
        "obsidian_desktop": detect_local_obsidian_version(),
        "alerts": [],
        "checks": {},
    }
    alerts: list[str] = result["alerts"]

    try:
        if not root.is_dir():
            alerts.append(f"目录不存在：{root}")
            return result
    except OSError as exc:
        alerts.append(f"目录无法访问：{root}（{exc.__class__.__name__}）")
        return result

    obs_dir = root / ".obsidian"
    has_obsidian = obs_dir.is_dir()
    present_core_folders = [d for d in CORE_FOLDERS if (root / d).is_dir()]
    missing_core_folders = [d for d in CORE_FOLDERS if not (root / d).is_dir()]
    try:
        top_dirs = [p.name for p in sorted(root.iterdir()) if p.is_dir() and not p.name.startswith(".")]
    except OSError:
        top_dirs = []
    extra_dirs = [d for d in top_dirs if d not in CORE_FOLDERS]

    result["checks"]["structure"] = {
        "has_dot_obsidian": has_obsidian,
        "present_core_folders": present_core_folders,
        "missing_core_folders": missing_core_folders,
        "extra_top_folders": extra_dirs[:15],
    }

    if not has_obsidian:
        nested = detect_nested_vault(root)
        result["checks"]["structure"]["nested_vault_found"] = nested
        if nested:
            alerts.append(f"【高危命中·套娃目录】当前目录没有 `.obsidian`，但在下一层 `{nested}` 里发现了它！请在 Obsidian「管理仓库 → 打开本地仓库」直接选中 `{nested}` 这一层。")
        else:
            alerts.append("当前目录缺少隐藏配置文件夹 `.obsidian`（常见原因：选错目录、新建空库手动拖了文件、或同步漏掉了 `.obsidian`）。")
    elif len(missing_core_folders) >= 4:
        alerts.append(f"核心系统文件夹缺失较多（缺少：{', '.join(missing_core_folders)}），疑似把 FLO.W 拆开塞进了旧库或打开了子目录。")

    # Path risk detection (macOS + Windows)
    path_lower = str(root).lower()
    cloud_hits = [label for marker, label in CLOUD_PATH_MARKERS if marker in path_lower]
    is_volumes = str(root).startswith("/Volumes/")
    is_win_icloud = platform.system() == "Windows" and "icloud" in path_lower
    win_storage = detect_windows_storage_risks(root)
    result["checks"]["storage_path"] = {
        "cloud_folder_markers": cloud_hits,
        "is_macos_external_or_smb_volume": is_volumes,
        "is_windows_icloud": is_win_icloud,
        **win_storage,
    }
    if is_win_icloud:
        alerts.append("【高危命中·Windows+iCloud】检测到 Windows 下笔记库位于 iCloud 目录，易导致自动路由建不出硬链接而移动失效，Windows 请勿用 iCloud 放库。")
    if is_volumes:
        alerts.append("【高危命中·外接盘或 SMB】检测到笔记库位于 `/Volumes/`（外接 U 盘或 NAS SMB 挂载盘），exFAT/SMB 会导致写速记或自动路由报 EISDIR/ENOTSUP，请迁回本机硬盘。")
    if win_storage["is_windows_unc_smb"] or win_storage["windows_drive_type"] == "network_mapped":
        alerts.append("【高危命中·Windows 网络共享盘】检测到笔记库位于 SMB 网络共享（`\\\\...` 或映射网络盘），会导致写速记或自动路由报 EISDIR/ENOTSUP，请迁回本机 NTFS 硬盘。")
    elif win_storage["windows_drive_type"] == "removable" or (win_storage["windows_filesystem"] or "").upper() in ("EXFAT", "FAT32", "FAT"):
        fs_txt = win_storage["windows_filesystem"] or "可移动磁盘"
        alerts.append(f"【高危命中·U 盘/exFAT】检测到笔记库位于 {fs_txt} 可移动磁盘，缺少文件硬链接与权限特性，易导致自动路由报错，请迁回本机硬盘。")

    # Obsidian native configs
    app_cfg, app_err = safe_read_json(obs_dir / "app.json")
    if isinstance(app_cfg, dict):
        att_path = app_cfg.get("attachmentFolderPath")
        show_unsup = app_cfg.get("showUnsupportedFiles")
        ignore_filters = app_cfg.get("userIgnoreFilters") or []
        readable_len = app_cfg.get("readableLineLength")
        result["checks"]["app_json"] = {
            "attachmentFolderPath": att_path,
            "showUnsupportedFiles": show_unsup,
            "userIgnoreFilters": ignore_filters,
            "readableLineLength": readable_len,
            "newFileFolderPath": app_cfg.get("newFileFolderPath"),
            "trashOption": app_cfg.get("trashOption"),
        }
        if att_path and att_path != "工具/附件":
            alerts.append(f"Obsidian 附件存放位置当前为 `{att_path}`（默认应为 `工具/附件`），导入音频或图片可能散落在其他目录。")
        if show_unsup is False:
            alerts.append("Obsidian「检测所有类型文件」当前关闭，Excel / XMind / HTML 等非 Markdown 文件不会显示在左侧栏和双链补全里。")
        if show_unsup is True and not any("工具" in str(x) for x in ignore_filters):
            alerts.append("开启了「检测所有类型文件」，但「忽略文件」未包含 `工具/`，输入 `[[` 时可能会冒出 `.json` 配置文件。")
    else:
        result["checks"]["app_json"] = {"status": app_err}

    appearance_cfg, app_appear_err = safe_read_json(obs_dir / "appearance.json")
    if isinstance(appearance_cfg, dict):
        css_theme = appearance_cfg.get("cssTheme") or ""
        show_ribbon = appearance_cfg.get("showRibbon", True)
        result["checks"]["appearance_json"] = {
            "cssTheme": css_theme,
            "showRibbon": show_ribbon,
            "theme": appearance_cfg.get("theme"),
        }
        if css_theme:
            alerts.append(f"当前启用了第三方主题 `{css_theme}`，如遇报表变窄或界面排版异常，先切回默认主题对照测试。")
        if show_ribbon is False:
            hint = result["obsidian_desktop"].get("ribbon_tab_hint") or "设置 → 界面（1.15+）/ 外观（旧版）→ 显示功能区"
            alerts.append(f"最左侧功能区图标栏（`showRibbon`）当前已关闭，会导致看不到左侧「行动」「报表」图标，请在「{hint}」重新打开。")
    else:
        result["checks"]["appearance_json"] = {"status": app_appear_err}

    # Community plugins & conflicts
    comm_plugins, comm_err = safe_read_json(obs_dir / "community-plugins.json")
    enabled_plugins = comm_plugins if isinstance(comm_plugins, list) else []
    conflict_hits = {p: KNOWN_CONFLICT_PLUGINS[p] for p in enabled_plugins if p in KNOWN_CONFLICT_PLUGINS}
    sync_plugin_hits = [SYNC_PLUGINS[p] for p in enabled_plugins if p in SYNC_PLUGINS]
    other_plugins = [p for p in enabled_plugins if p not in ("flow-core", "calendar-bases")]

    result["checks"]["community_plugins"] = {
        "status": "ok" if comm_err is None else comm_err,
        "flow_core_enabled": "flow-core" in enabled_plugins,
        "calendar_bases_enabled": "calendar-bases" in enabled_plugins,
        "other_enabled_plugins": other_plugins,
        "known_conflict_suspects": conflict_hits,
        "enabled_sync_plugins": sync_plugin_hits,
    }
    if has_obsidian and "flow-core" not in enabled_plugins:
        alerts.append("`community-plugins.json` 中未启用 `flow-core`（常见原因：未点「允许社区插件」退出受限模式，或尚未打开 FLO.W Core 开关）。")
    if has_obsidian and "calendar-bases" not in enabled_plugins:
        alerts.append("未启用 `calendar-bases` 插件，任务总览里的「日程日历」会显示未知视图。")
    if conflict_hits:
        alerts.append("检测到已知易冲突或需核对配置的第三方插件：" + "；".join(f"`{k}`（{v}）" for k, v in conflict_hits.items()))
    if cloud_hits and sync_plugin_hits:
        alerts.append(f"【高危命中·双同步混用】库目录位于 {'/'.join(cloud_hits)}，同时又启用了同步插件 {'/'.join(sync_plugin_hits)}，极易导致路由失灵或文件冲突，两者必须只留一种！")

    # Official Sync config (strictly safe boolean allowlist)
    sync_cfg, _ = safe_read_json(obs_dir / "sync.json")
    if isinstance(sync_cfg, dict):
        safe_sync = {
            k: sync_cfg.get(k)
            for k in ("syncUnsupported", "syncInstalledPlugins", "syncEnabledPlugins", "syncAppearance", "excludeFolders")
            if k in sync_cfg
        }
        result["checks"]["obsidian_sync_safe"] = safe_sync
        if safe_sync.get("syncUnsupported") is False:
            alerts.append("Obsidian 官方同步未开启「同步所有其他类型文件」（`syncUnsupported`），容易漏同步 `.json`/`.base` 配置。")
        if safe_sync.get("syncInstalledPlugins") is False:
            alerts.append("Obsidian 官方同步未开启「已安装的第三方插件」（`syncInstalledPlugins`），手机或新电脑会缺少 FLO.W Core。")

    # FLO.W Core plugin files + safe behavioral settings allowlist (NEVER reads license/mobileAccess!)
    fc_dir = obs_dir / "plugins" / "flow-core"
    fc_files: dict[str, tuple[bool, int]] = {}
    for name in ("manifest.json", "main.js", "styles.css", "data.json"):
        fp = fc_dir / name
        try:
            exists = fp.is_file()
            size = fp.stat().st_size if exists else 0
        except OSError:
            exists, size = False, 0
        fc_files[name] = (exists, size)

    fc_manifest, _ = safe_read_json(fc_dir / "manifest.json")
    fc_data, _ = safe_read_json(fc_dir / "data.json")

    fc_info: dict[str, Any] = {
        "dir_exists": fc_dir.is_dir(),
        "files": {k: {"exists": v[0], "bytes": v[1]} for k, v in fc_files.items()},
        "version": fc_manifest.get("version") if isinstance(fc_manifest, dict) else None,
        "minAppVersion": fc_manifest.get("minAppVersion") if isinstance(fc_manifest, dict) else None,
    }
    if has_obsidian and (not fc_files["main.js"][0] or fc_files["main.js"][1] == 0):
        alerts.append("`.obsidian/plugins/flow-core/main.js` 缺失或为空文件（常见于同步漏传），切勿点卸载插件，请保留 `data.json` 仅补齐三文件。")

    if isinstance(fc_data, dict):
        routing_path = fc_data.get("routingConfigPath")
        routing_exists: bool | None = None
        if isinstance(routing_path, str) and routing_path.strip():
            rp = safe_resolve(root / routing_path)
            if rp is not None:
                try:
                    rp.relative_to(root)
                    routing_exists = rp.is_file()
                except ValueError:
                    routing_exists = False
                    alerts.append("路由配置路径指向当前笔记库目录之外，已拒绝越界读取。")

        cot = fc_data.get("coreObjectTemplates") if isinstance(fc_data.get("coreObjectTemplates"), dict) else {}
        cot_title = cot.get("title") if isinstance(cot.get("title"), dict) else {}
        ribbon = fc_data.get("ribbonIcons") if isinstance(fc_data.get("ribbonIcons"), dict) else {}
        startup = fc_data.get("startupOpen") if isinstance(fc_data.get("startupOpen"), dict) else {}
        focus = fc_data.get("focus") if isinstance(fc_data.get("focus"), dict) else {}
        qc = fc_data.get("quickCapture") if isinstance(fc_data.get("quickCapture"), dict) else {}

        fc_info["safe_settings"] = {
            "automaticRoutingEnabled": fc_data.get("automaticRoutingEnabled"),
            "routingConfigPath": routing_path,
            "routingConfigFileExists": routing_exists,
            "ribbonIcons": {k: ribbon.get(k) for k in ("panel", "report", "action") if k in ribbon},
            "startupOpenTarget": startup.get("openTarget"),
            "titlePrefixEnabled": cot_title.get("enabled"),
            "titleDateFormat": cot_title.get("dateFormat"),
            "focusCompletionSoundEnabled": focus.get("completionSoundEnabled"),
            "quickCaptureCalendarAlwaysFullMonth": qc.get("calendarAlwaysFullMonth"),
            "quickCaptureCheckCheckboxesOnConvert": qc.get("checkCheckboxesOnConvert"),
        }
        if fc_data.get("automaticRoutingEnabled") is False:
            alerts.append("FLO.W Core「自动路由」总开关当前为关闭状态，修改状态属性不会自动移动文件。")
        if routing_exists is False:
            alerts.append(f"路由配置文件 `{routing_path}` 当前缺失，常见于同步漏传非 Markdown 文件。")
        icon_labels = {"panel": "面板", "report": "报表", "action": "行动"}
        hidden_icons = [label for key, label in icon_labels.items() if ribbon.get(key) is False]
        if hidden_icons:
            alerts.append(f"FLO.W Core 设置里已关闭左侧功能区图标：{'、'.join(hidden_icons)}（可在 FLO.W Core 设置重新开启）。")

    result["checks"]["flow_core"] = fc_info

    # Pack-bug & workspace integrity checks (CRLF + BOM safe)
    info_readme = root / "信息" / "README.md"
    info_readme_issue = False
    if info_readme.is_file():
        readme_fm = inspect_markdown_frontmatter(info_readme)
        fv = readme_fm.get("properties", {}).get("FLO.W")
        fv_list = fv if isinstance(fv, list) else ([fv] if fv else [])
        if "Info" not in fv_list:
            info_readme_issue = True
            alerts.append("【已知旧版打包遗留】检测到 `信息/README.md` 且缺少 `FLO.W: Info` 属性，在旧版 Core 中会导致 0 剪藏显示「1 条未设置」；FLO.W Core 1.0.41 已修复该问题，优先更新至 1.0.41+，旧版暂无法更新时再删掉或移出该文件。")

    agents_md = root / "工具" / "插件" / "AI" / "AGENTS.md"
    periodic_tpl_dir = root / "工具" / "插件" / "FLO.W Core" / "模板" / "周期笔记模板"
    result["checks"]["integrity"] = {
        "info_readme_unset_bug": info_readme_issue,
        "agents_md_exists": agents_md.is_file(),
        "periodic_template_dir_exists": periodic_tpl_dir.is_dir(),
    }

    od = result["obsidian_desktop"]
    if od.get("detected") and od.get("meets_1_14_4") is False:
        alerts.append(f"本机 Obsidian 桌面渲染器版本为 `{od['version']}`，低于统一要求 `1.14.4+`，请前往 Obsidian 官网下载最新安装包重新安装。")

    if target_file:
        tf = safe_resolve(root / target_file)
        if tf is None:
            alerts.append("目标文件路径解析失败，已拒绝读取。")
        else:
            try:
                tf.relative_to(root)
            except ValueError:
                alerts.append("目标文件路径超出当前笔记库目录范围，已拒绝读取。")
            else:
                if not tf.is_file():
                    result["checks"]["target_file"] = {"path": target_file, "exists": False}
                    alerts.append(f"指定的目标文件不存在：`{target_file}`")
                elif tf.suffix.lower() == ".md":
                    md_info = inspect_markdown_frontmatter(tf)
                    result["checks"]["target_file"] = {"path": target_file, "exists": True, **md_info}
                    for f in md_info["findings"]:
                        alerts.append(f"【目标笔记诊断】{f}")
                elif tf.suffix.lower() == ".base":
                    base_info = inspect_base_file(tf)
                    result["checks"]["target_file"] = {"path": target_file, "exists": True, **base_info}
                else:
                    result["checks"]["target_file"] = {"path": target_file, "exists": True, "kind": tf.suffix.lower()}

    return result


def format_human(data: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append(f"=== FLO.W 本地库只读体检：{data['vault_path']} ({data['os']}) ===")
    od = data.get("obsidian_desktop", {})
    if od.get("detected"):
        lines.append(f"- 本机 Obsidian 渲染器：{od['version']}（满足 1.14.4+：{'是' if od['meets_1_14_4'] else '否'}｜功能区入口：{od['ribbon_tab_hint']}）")
    fc = data.get("checks", {}).get("flow_core", {})
    if fc.get("version"):
        lines.append(f"- FLO.W Core 版本：{fc['version']}（已启用：{'是' if data['checks'].get('community_plugins', {}).get('flow_core_enabled') else '否'}）")
    cp = data.get("checks", {}).get("community_plugins", {})
    if cp.get("other_enabled_plugins"):
        lines.append(f"- 其他已启用插件（{len(cp['other_enabled_plugins'])}）：{', '.join(cp['other_enabled_plugins'])}")
    lines.append("")
    if data["alerts"]:
        lines.append(f"【发现 {len(data['alerts'])} 项关键线索】")
        for idx, a in enumerate(data["alerts"], 1):
            lines.append(f"{idx}. {a}")
    else:
        lines.append("【未发现明显配置异常】目录结构、Core 文件、核心插件开关与常见配置项均正常。")
    tf = data.get("checks", {}).get("target_file")
    if tf and tf.get("exists"):
        lines.append("")
        lines.append(f"【目标文件核查：{tf['path']}】")
        if tf.get("kind") == "markdown":
            lines.append(f"- 属性栏：{'有' if tf.get('has_frontmatter') else '无'}｜关键属性：{json.dumps(tf.get('properties', {}), ensure_ascii=False)}")
        elif tf.get("kind") == "base":
            lines.append(f"- 视图（{tf.get('view_count')} 个）：{', '.join(tf.get('view_names', []))}｜引用文件夹：{', '.join(tf.get('referenced_folders', []))}")
    return "\n".join(lines)


def now_cst_iso() -> str:
    return dt.datetime.now(TZ_CST).isoformat(timespec="seconds")


def load_local_state() -> dict[str, Any]:
    for candidate in (LOCAL_STATE_JSON, LEGACY_LOCAL_STATE_JSON):
        data, err = safe_read_json(candidate)
        if isinstance(data, dict) and err is None:
            return data
    return {}


def save_local_state(vault_path: pathlib.Path, source: str) -> tuple[dict[str, Any], bool]:
    """将已确认的库路径持久化保存到技能目录之外（~/.flow-help/local-state.json），避免市场覆盖更新触发本地修改警告或丢失记忆。"""
    resolved = safe_resolve(vault_path) or vault_path
    state = load_local_state()
    state["vault_path"] = str(resolved)
    state["source"] = source
    state["updated_at"] = now_cst_iso()
    try:
        LOCAL_STATE_JSON.parent.mkdir(parents=True, exist_ok=True)
        tmp = LOCAL_STATE_JSON.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, LOCAL_STATE_JSON)
        return state, True
    except OSError:
        return state, False


def is_likely_flow_vault(path: pathlib.Path) -> bool:
    try:
        if not path.is_dir() or not (path / ".obsidian").is_dir():
            return False
        if (path / ".obsidian" / "plugins" / "flow-core").is_dir():
            return True
        core_hits = sum(1 for d in CORE_FOLDERS if (path / d).is_dir())
        return core_hits >= 4
    except OSError:
        return False


def is_broad_generic_dir(path: pathlib.Path) -> bool:
    """判断目录是否为主目录/桌面/文档/根目录等宽泛目录，避免 CWD 递归误绑或触发系统权限弹窗。"""
    home = safe_resolve(pathlib.Path.home())
    if path == path.parent:
        return True
    if home is not None:
        broad_set = {
            home,
            home / "Desktop",
            home / "Documents",
            home / "Document",
            home / "Downloads",
        }
        if path in broad_set:
            return True
    return False


def scan_cwd_flow_vaults(cwd: pathlib.Path, max_entries: int = 50) -> list[dict[str, Any]]:
    """安全扫描非宽泛 CWD 下 1-2 层中的所有 FLO.W 候选库（收集全量，避免字母序误绑）。"""
    found: list[dict[str, Any]] = []
    seen: set[str] = set()
    try:
        entries = sorted(cwd.iterdir())
    except OSError:
        return found

    scanned = 0
    for d1 in entries:
        if scanned >= max_entries:
            break
        try:
            if not d1.is_dir() or d1.name.startswith(".") or d1.name in SKIP_SCAN_DIRS:
                continue
            scanned += 1
            if is_likely_flow_vault(d1):
                r1 = safe_resolve(d1)
                if r1 and str(r1) not in seen:
                    seen.add(str(r1))
                    found.append({"name": r1.name, "path": str(r1), "open": False, "ts": 0})
                continue
            sub_scanned = 0
            for d2 in sorted(d1.iterdir()):
                if sub_scanned >= 25:
                    break
                try:
                    if not d2.is_dir() or d2.name.startswith(".") or d2.name in SKIP_SCAN_DIRS:
                        continue
                    sub_scanned += 1
                    if is_likely_flow_vault(d2):
                        r2 = safe_resolve(d2)
                        if r2 and str(r2) not in seen:
                            seen.add(str(r2))
                            found.append({"name": r2.name, "path": str(r2), "open": False, "ts": 0})
                except OSError:
                    continue
        except OSError:
            continue
    return found


def discover_obsidian_registry_flow_vaults() -> list[dict[str, Any]]:
    """只读读取本机 Obsidian 登记表（obsidian.json），筛出已安装 flow-core 或符合 FLO.W 结构的本地库。"""
    found: list[dict[str, Any]] = []
    seen: set[str] = set()
    for base in get_obsidian_config_dirs():
        reg = base / "obsidian.json"
        data, err = safe_read_json(reg)
        if not isinstance(data, dict) or err:
            continue
        vaults = data.get("vaults")
        if not isinstance(vaults, dict):
            continue
        for entry in vaults.values():
            if not isinstance(entry, dict):
                continue
            raw_p = entry.get("path")
            if not isinstance(raw_p, str) or not raw_p.strip():
                continue
            # Windows 上跳过离线 UNC 路径以免长时间 SMB 超时
            if platform.system() == "Windows" and (raw_p.startswith("\\\\") or raw_p.startswith("//")):
                continue
            vp = pathlib.Path(raw_p)
            resolved_p = safe_resolve(vp)
            if resolved_p is None:
                continue
            resolved = str(resolved_p)
            if resolved in seen:
                continue
            if is_likely_flow_vault(resolved_p):
                seen.add(resolved)
                found.append({
                    "name": resolved_p.name,
                    "path": resolved,
                    "open": bool(entry.get("open", False)),
                    "ts": int(entry.get("ts") or 0),
                })
    found.sort(key=lambda x: (x["open"], x["ts"]), reverse=True)
    return found


def resolve_vault_target(explicit_vault: pathlib.Path | None, save: bool, vault_name: str | None = None) -> dict[str, Any]:
    """按「显式传入 → --vault-name 精准匹配 → local-state.json 记忆 → 当前工作目录（非宽泛目录）→ Obsidian 注册表」顺序定位笔记库。"""
    if explicit_vault is not None:
        p = safe_resolve(explicit_vault)
        if p is None or not p.is_dir():
            return {"resolution_status": "invalid_path", "vault_path": str(explicit_vault), "message": f"指定的路径不存在或无法访问：{explicit_vault}"}
        saved = False
        if save and (is_likely_flow_vault(p) or (p / ".obsidian").is_dir()):
            _, saved = save_local_state(p, source="user_specified")
        return {"resolution_status": "resolved", "source": "explicit_arg", "vault_path": p, "saved_to_local_state": saved}

    # 0. 若调用方从截图左下角读到了明确库名，先在 Obsidian 登记表里按名字精准匹配
    if vault_name and vault_name.strip():
        want = vault_name.strip()
        reg_hits = discover_obsidian_registry_flow_vaults()
        exact = [x for x in reg_hits if x["name"] == want]
        if not exact:
            exact = [x for x in reg_hits if x["name"].lower() == want.lower()]
        if len(exact) == 1:
            vp = pathlib.Path(exact[0]["path"])
            saved = False
            if save:
                _, saved = save_local_state(vp, source="vault_name_match")
            return {"resolution_status": "resolved", "source": "vault_name_match", "vault_path": vp, "saved_to_local_state": saved}
        if len(exact) > 1:
            return {
                "resolution_status": "multiple_candidates",
                "total_candidates": len(exact),
                "candidates": exact[:6],
                "message": f"找到 {len(exact)} 个同名笔记库「{want}」，需确认路径。",
            }

    # 1. 读 Skill 内记住的 local-state.json
    state = load_local_state()
    saved_str = state.get("vault_path")
    if isinstance(saved_str, str) and saved_str.strip():
        sp = safe_resolve(pathlib.Path(saved_str))
        if sp is not None and sp.is_dir():
            return {"resolution_status": "resolved", "source": "local_state", "vault_path": sp, "saved_to_local_state": True}

    # 2. 检查当前工作目录（宽泛目录如主目录/桌面跳过递归扫描，防误绑与系统弹窗）
    cwd = safe_resolve(pathlib.Path.cwd())
    if cwd is not None:
        if is_likely_flow_vault(cwd):
            saved = False
            if save:
                _, saved = save_local_state(cwd, source="cwd_auto")
            return {"resolution_status": "resolved", "source": "cwd_auto", "vault_path": cwd, "saved_to_local_state": saved}
        if not is_broad_generic_dir(cwd):
            cwd_hits = scan_cwd_flow_vaults(cwd)
            if len(cwd_hits) == 1:
                np = pathlib.Path(cwd_hits[0]["path"])
                saved = False
                if save:
                    _, saved = save_local_state(np, source="cwd_nested_auto")
                return {"resolution_status": "resolved", "source": "cwd_nested_auto", "vault_path": np, "saved_to_local_state": saved}
            if len(cwd_hits) > 1:
                return {
                    "resolution_status": "multiple_candidates",
                    "total_candidates": len(cwd_hits),
                    "candidates": cwd_hits[:6],
                    "message": f"当前目录下发现 {len(cwd_hits)} 个 FLO.W 笔记库，需先确认要绑定哪一个。",
                }

    # 3. 最后只读扫描 Obsidian 注册表中的 FLO.W 库
    reg_hits = discover_obsidian_registry_flow_vaults()
    if len(reg_hits) == 1:
        vp = pathlib.Path(reg_hits[0]["path"])
        saved = False
        if save:
            _, saved = save_local_state(vp, source="obsidian_registry_auto")
        return {"resolution_status": "resolved", "source": "obsidian_registry_auto", "vault_path": vp, "saved_to_local_state": saved}
    if len(reg_hits) > 1:
        return {
            "resolution_status": "multiple_candidates",
            "total_candidates": len(reg_hits),
            "candidates": reg_hits[:6],
            "message": f"在本机 Obsidian 中发现 {len(reg_hits)} 个 FLO.W 笔记库，需先确认要绑定哪一个（列出最近使用的前 {min(6, len(reg_hits))} 个）。",
        }

    return {
        "resolution_status": "not_found",
        "message": "暂未自动找到本地 FLO.W 笔记库，请提供 FLO.W 笔记库路径（绑定后将写入 ~/.flow-help/local-state.json 记住）。",
    }


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description="FLO.W Obsidian 本地库严格只读体检与路径记忆脚本（零库修改、零敏感信息输出）")
    parser.add_argument("vault", nargs="?", type=pathlib.Path, default=None, help="可选：用户本地 FLO.W Obsidian 笔记库路径；省略时按 local-state.json → 当前目录 → Obsidian 已开库自动定位")
    parser.add_argument("--vault-name", type=str, default=None, help="可选：根据截图左下角看到的库名精准匹配 Obsidian 登记表中的唯一库")
    parser.add_argument("--set-vault", type=pathlib.Path, default=None, help="显式指定并持久化保存用户的 FLO.W 笔记库路径到 ~/.flow-help/local-state.json")
    parser.add_argument("--show-state", action="store_true", help="查看当前已记住的 local-state.json")
    parser.add_argument("--clear-state", action="store_true", help="清除 local-state.json 中记住的路径")
    parser.add_argument("--no-save", action="store_true", help="本次仅检查，不写入 local-state.json")
    parser.add_argument("--file", type=str, default=None, help="可选：库内相对路径（.md 笔记或 .base 视图），核查属性或筛选")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式输出完整体检结果")
    args = parser.parse_args()

    if args.clear_state:
        try:
            for candidate in (LOCAL_STATE_JSON, LEGACY_LOCAL_STATE_JSON):
                if candidate.exists():
                    candidate.unlink()
            out = {"status": "cleared", "state_file": str(LOCAL_STATE_JSON)}
        except OSError as exc:
            out = {"status": "error", "message": f"清除状态文件失败：{exc}"}
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    if args.show_state:
        state = load_local_state()
        exists = LOCAL_STATE_JSON.is_file() or LEGACY_LOCAL_STATE_JSON.is_file()
        out = {"state_file": str(LOCAL_STATE_JSON), "exists": exists, "state": state}
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    target_arg = args.set_vault or args.vault
    res = resolve_vault_target(target_arg, save=not args.no_save, vault_name=args.vault_name)
    if res["resolution_status"] != "resolved":
        if args.json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            print(f"【未锁定单一笔记库】status={res['resolution_status']}｜{res.get('message', '')}")
            cands = res.get("candidates") or []
            for i, c in enumerate(cands, 1):
                tag = "（当前正打开）" if c.get("open") else ""
                print(f"  {i}. {c['name']}{tag} — {c['path']}")
            total = res.get("total_candidates") or len(cands)
            if total > len(cands):
                print(f"  （另有 {total - len(cands)} 个未展开）")
        return 0

    report = inspect_vault(res["vault_path"], args.file)
    report["vault_resolution"] = {
        "source": res["source"],
        "saved_to_local_state": res["saved_to_local_state"],
        "state_file": str(LOCAL_STATE_JSON),
    }
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_human(report))
        if res["saved_to_local_state"]:
            print(f"\n（已通过 {res['source']} 锁定并记住路径至 `local-state.json`，后续对话无需再问）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
