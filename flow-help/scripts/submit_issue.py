#!/usr/bin/env python3
"""
FLO.W 使用助手（flow-help）需求 / Bug / 机制反馈脱敏草稿与双通道提交脚本。

双通道策略（零第三方依赖，绝不内置开发者 Token）：
1. 有 GitHub：
   - 查重：支持 --check-dup 查询仓库已有相似 Issue，有同类直接引导去点赞（+1）防刷屏；
   - 自动直发：若用户本机已安装并登录 gh CLI，在用户预览草稿并明确同意（--confirmed）后自动调用 gh issue create；
   - 一键预填：若未装/未登 gh CLI，自动生成预填好标题、标签与脱敏正文的 GitHub 新建 Issue 链接。
2. 无 GitHub（或未开启 GitHub / 打不开 GitHub）：
   - 引导填写免登录飞书收集表单（version.json 的 feedback_source.feishu_form_url），同时给出可直接粘贴的脱敏反馈正文（不主动引导发邮件提需求）。

隐私硬底线：
- 自动脱敏本机路径用户名、邮箱地址与常见 Token/密钥片段；
- --prepare 只生成预览草稿，绝不写入任何外部平台；--submit 必须显式传入 --confirmed 才执行提交。
"""

from __future__ import annotations

import argparse
import json
import pathlib
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
VERSION_JSON = SKILL_DIR / "version.json"

KIND_META = {
    "feature": {"prefix": "[功能]", "label": "feature", "zh": "功能建议"},
    "bug": {"prefix": "[缺陷]", "label": "bug", "zh": "缺陷反馈"},
    "mechanism": {"prefix": "[机制]", "label": "feature", "zh": "机制与体验建议"},
}

ALLOWED_API_HOSTS = {"api.github.com"}
HTTP_TIMEOUT_SEC = 4.0


def configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def load_feedback_config() -> dict[str, Any]:
    default_cfg = {
        "github_repo": "eryidebiji/flow-core-issues",
        "github_issues_enabled": True,
        "feishu_form_url": "",
        "fallback_note": "有 GitHub 账号优先走 flow-core-issues 查重提交，无 GitHub 账号走飞书反馈表单（不主动引导发邮件提需求）。",
    }
    if not VERSION_JSON.is_file():
        return default_cfg
    try:
        data = json.loads(VERSION_JSON.read_text(encoding="utf-8-sig"))
        if not isinstance(data, dict):
            return default_cfg
        fb = data.get("feedback_source") if isinstance(data.get("feedback_source"), dict) else {}
        src = data.get("update_source") if isinstance(data.get("update_source"), dict) else {}
        out = dict(default_cfg)
        out.update({k: v for k, v in fb.items() if v is not None})
        if not out.get("github_repo"):
            out["github_repo"] = "eryidebiji/flow-core-issues"
        return out
    except (OSError, json.JSONDecodeError, ValueError):
        return default_cfg


def sanitize_text(text: str) -> str:
    """强制脱敏：剥离系统路径用户名、邮箱地址与常见 Token/密钥。"""
    s = str(text or "")
    # macOS / Linux / Windows 用户目录名脱敏
    s = re.sub(r"/Users/[^/\s`\"'<>]+", "/Users/<user>", s)
    s = re.sub(r"/home/[^/\s`\"'<>]+", "/home/<user>", s)
    s = re.sub(r"[A-Za-z]:\\Users\\[^\\\s`\"'<>]+", r"C:\\Users\\<user>", s)
    # 邮箱脱敏（保留官方客服邮箱 eryidebiji@gmail.com 不误伤）
    def mask_email(m: re.Match[str]) -> str:
        val = m.group(0)
        return val if val.lower() == "eryidebiji@gmail.com" else "[已脱敏邮箱]"

    s = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", mask_email, s)
    # 常见密钥/Token/授权码/JWT 脱敏
    s = re.sub(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat|sk|rk|pk)_[A-Za-z0-9_-]{12,}\b", "[已脱敏密钥]", s)
    s = re.sub(r"(?i)(Bearer\s+)[A-Za-z0-9._-]{16,}", r"\1[已脱敏令牌]", s)
    s = re.sub(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{6,}\b", "[已脱敏令牌]", s)
    s = re.sub(
        r"(?i)\b((?:license|activation|device|access|refresh|api|auth|client)?[_-]?(?:key|token|secret|password|code)\s*[:=]\s*)['\"]?[A-Za-z0-9._+/=-]{8,}['\"]?",
        r"\1[已脱敏凭证]",
        s,
    )
    return s.strip()


def format_issue_draft(
    kind: str,
    title: str,
    body: str,
    os_name: str | None = None,
    obsidian_ver: str | None = None,
    core_ver: str | None = None,
    diag_id: str | None = None,
) -> dict[str, str]:
    meta = KIND_META[kind]
    clean_title = sanitize_text(title)
    if not clean_title.startswith(meta["prefix"]):
        full_title = f"{meta['prefix']} {clean_title}"
    else:
        full_title = clean_title

    env_lines = [
        f"- 反馈类型：{meta['zh']}",
        f"- 操作系统：{sanitize_text(os_name or platform.system())}",
        f"- Obsidian 版本：{sanitize_text(obsidian_ver or '未提供')}",
        f"- FLO.W Core 版本：{sanitize_text(core_ver or '未提供')}",
    ]
    if diag_id and diag_id.strip():
        env_lines.append(f"- 诊断报告编号：`{sanitize_text(diag_id.strip())}`")

    clean_body = sanitize_text(body)
    full_body = (
        "### 环境信息\n"
        + "\n".join(env_lines)
        + "\n\n### 问题描述 / 期望效果\n"
        + clean_body
        + "\n\n---\n_由 FLO.W 使用助手协助整理。_"
    )
    return {
        "kind": kind,
        "label": meta["label"],
        "title": full_title,
        "body": full_body,
    }


def is_gh_authenticated() -> bool:
    if not shutil.which("gh"):
        return False
    try:
        proc = subprocess.run(
            ["gh", "auth", "status"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        return proc.returncode == 0
    except Exception:
        return False


def build_github_prefill_url(repo: str, title: str, body: str, label: str) -> str:
    # 保护浏览器 URL 长度上限，正文过长时截断并提示用户粘贴完整草稿
    body_param = body
    if len(body_param.encode("utf-8")) > 3500:
        body_param = body_param[:1200] + "\n\n（正文较长，已自动截断，请粘贴助手给出的完整草稿）"
    qs = urllib.parse.urlencode({"title": title, "body": body_param, "labels": label})
    return f"https://github.com/{repo}/issues/new?{qs}"


def check_duplicates(repo: str, query: str) -> dict[str, Any]:
    clean_q = sanitize_text(query)
    if not clean_q:
        return {"status": "skipped", "matches": [], "message": "未提供检索关键词。"}

    # 优先使用已登录 gh，其次走 GitHub 公开只读搜索 API
    if is_gh_authenticated():
        try:
            proc = subprocess.run(
                ["gh", "issue", "list", "-R", repo, "--state", "all", "--search", clean_q, "--limit", "5", "--json", "number,title,state,url"],
                capture_output=True,
                text=True,
                timeout=8,
                check=False,
            )
            if proc.returncode == 0:
                rows = json.loads(proc.stdout or "[]")
                return {"status": "ok", "source": "gh_cli", "matches": rows}
        except Exception:
            pass

    q_param = urllib.parse.quote(f"repo:{repo} is:issue {clean_q}")
    url = f"https://api.github.com/search/issues?q={q_param}&per_page=5"
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or (parsed.hostname or "").lower() not in ALLOWED_API_HOSTS:
        return {"status": "skipped", "matches": [], "message": "请求地址不在白名单。"}

    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "flow-help-skill-feedback/0.2.6",
            "Accept": "application/vnd.github+json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT_SEC) as resp:
            payload = json.loads(resp.read(512 * 1024).decode("utf-8", errors="replace"))
        items = payload.get("items") if isinstance(payload, dict) else []
        matches = [
            {
                "number": it.get("number"),
                "title": it.get("title"),
                "state": it.get("state"),
                "url": it.get("html_url"),
            }
            for it in (items or [])[:5]
            if isinstance(it, dict)
        ]
        return {"status": "ok", "source": "github_api", "matches": matches}
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError, ValueError) as exc:
        return {"status": "offline_skipped", "matches": [], "error": str(exc), "message": "查重网络超时或不可达，已静默跳过。"}


def submit_via_gh(repo: str, draft: dict[str, str]) -> dict[str, Any]:
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".md", delete=False) as tf:
        tf.write(draft["body"])
        tmp_path = pathlib.Path(tf.name)
    try:
        cmd = ["gh", "issue", "create", "-R", repo, "--title", draft["title"], "--body-file", str(tmp_path)]
        # 先带标签尝试；若仓库尚未建该 label，自动回退无标签重试
        proc = subprocess.run(cmd + ["--label", draft["label"]], capture_output=True, text=True, timeout=20, check=False)
        if proc.returncode != 0 and "label" in (proc.stderr or "").lower():
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=20, check=False)
        if proc.returncode == 0:
            issue_url = (proc.stdout or "").strip().splitlines()[-1].strip()
            return {"status": "submitted", "channel": "gh_cli", "issue_url": issue_url}
        return {"status": "gh_failed", "error": (proc.stderr or proc.stdout).strip()[:300]}
    finally:
        try:
            tmp_path.unlink(missing_ok=True)
        except OSError:
            pass


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description="FLO.W 使用助手需求/Bug/机制反馈脱敏整理与双通道提交工具")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check-dup", action="store_true", help="查询 GitHub 仓库是否已有同类 Issue（仅只读）")
    mode.add_argument("--prepare", action="store_true", help="生成脱敏反馈草稿与可用通道预览（不提交）")
    mode.add_argument("--submit", action="store_true", help="在用户明确确认后执行提交或生成一键填报链接")

    parser.add_argument("--query", type=str, default="", help="--check-dup 检索关键词")
    parser.add_argument("--kind", choices=list(KIND_META.keys()), default="feature", help="反馈类型：feature / bug / mechanism")
    parser.add_argument("--title", type=str, default="", help="简短标题")
    parser.add_argument("--body", type=str, default="", help="现象、期望效果与复现步骤")
    parser.add_argument("--os", dest="os_name", type=str, default="", help="可选：操作系统（如 macOS / Windows / iOS）")
    parser.add_argument("--obsidian-version", type=str, default="", help="可选：Obsidian 版本号")
    parser.add_argument("--core-version", type=str, default="", help="可选：FLO.W Core 版本号")
    parser.add_argument("--diag-id", type=str, default="", help="可选：FLO.W 诊断报告编号")
    parser.add_argument("--confirmed", action="store_true", help="执行 --submit 时必传，表示用户已预览草稿并明确同意发送")
    parser.add_argument("--channel", choices=["auto", "github", "feishu-form"], default="auto", help="提交通道：auto（默认）/ github / feishu-form")
    parser.add_argument("--repo", type=str, default=None, help="可选：临时覆盖目标 GitHub 仓库（owner/repo）")
    args = parser.parse_args()

    cfg = load_feedback_config()
    repo = args.repo or cfg.get("github_repo") or "eryidebiji/flow-help-skill"
    gh_enabled = bool(cfg.get("github_issues_enabled") or args.repo)
    feishu_form_url = str(cfg.get("feishu_form_url") or "").strip()

    if args.check_dup:
        if not gh_enabled:
            print(json.dumps({"status": "disabled", "matches": [], "message": "GitHub Issue 仓库尚未启用公开查重。"}, ensure_ascii=False, indent=2))
            return 0
        res = check_duplicates(repo, args.query)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    if not args.title.strip() or not args.body.strip():
        print(json.dumps({"status": "error", "message": "缺少 --title 或 --body，无法整理反馈草稿。"}, ensure_ascii=False, indent=2))
        return 1

    draft = format_issue_draft(
        kind=args.kind,
        title=args.title,
        body=args.body,
        os_name=args.os_name or None,
        obsidian_ver=args.obsidian_version or None,
        core_ver=args.core_version or None,
        diag_id=args.diag_id or None,
    )

    gh_authed = is_gh_authenticated() if gh_enabled else False
    prefill_url = build_github_prefill_url(repo, draft["title"], draft["body"], draft["label"]) if gh_enabled else ""

    channels = {
        "github_issues_enabled": gh_enabled,
        "gh_cli_authenticated": gh_authed,
        "github_prefill_url": prefill_url,
        "feishu_form_url": feishu_form_url,
        "fallback_note": cfg.get("fallback_note"),
    }

    if args.prepare:
        recommended = (
            "gh_cli_direct"
            if gh_authed
            else ("github_prefill_url" if gh_enabled else ("feishu_form" if feishu_form_url else "draft_ready_pending_channel"))
        )
        out = {
            "status": "preview_ready",
            "recommended_channel": recommended,
            "draft": draft,
            "channels": channels,
            "note": "请先向用户展示标题与脱敏正文，并确认用户选择 GitHub Issue 还是飞书反馈表单，待用户明确回复「可以发」后再调用 --submit --confirmed。",
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    # --submit
    if not args.confirmed:
        print(json.dumps({"status": "blocked", "message": "必须先向用户预览草稿并获得明确同意后，携带 --confirmed 才能提交。"}, ensure_ascii=False, indent=2))
        return 2

    if args.channel == "feishu-form":
        out = {
            "status": "feishu_form_ready" if feishu_form_url else "fallback_manual",
            "channel": "feishu_form" if feishu_form_url else "fallback",
            "draft": draft,
            "channels": channels,
            "message": (
                "请引导用户打开飞书反馈表单，粘贴下方已脱敏草稿提交。"
                if feishu_form_url
                else "飞书反馈表单入口即将接入 Skill；已为你生成完整脱敏草稿，请暂保存待表单链接上线后直填（勿引导发邮件提需求）。"
            ),
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    if gh_enabled and gh_authed:
        sub = submit_via_gh(repo, draft)
        if sub.get("status") == "submitted":
            print(json.dumps({**sub, "draft": draft}, ensure_ascii=False, indent=2))
            return 0
        # gh 失败时无缝回退到预填链接 + 飞书表单
        out = {
            "status": "fallback_manual",
            "gh_error": sub.get("error"),
            "draft": draft,
            "channels": channels,
            "message": "自动提交未成功，请直接点击预填好的 GitHub 链接提交；如果没有 GitHub 账号，请通过飞书表单或交流群提交。",
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    out = {
        "status": "manual_link_ready",
        "draft": draft,
        "channels": channels,
        "message": (
            "已准备好 GitHub 一键预填链接（有 GitHub 账号点开提交即可），无 GitHub 账号可走飞书反馈表单。"
            if gh_enabled and feishu_form_url
            else (
                "已准备好 GitHub 一键预填链接；飞书反馈表单入口待接入后也将同步支持。"
                if gh_enabled
                else (
                    "请引导用户打开飞书反馈表单粘贴下方脱敏草稿提交。"
                    if feishu_form_url
                    else "GitHub 仓库与飞书反馈表单入口即将接入；已先为你整理好完整脱敏草稿供后续一键提交（勿主动引导发邮件提需求）。"
                )
            )
        ),
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
