#!/usr/bin/env python3
"""
FLO.W 使用助手（flow-help）单入口本地快速检索与规则护栏脚本（零外部依赖）。

设计目标：
- 用 1 次确定性调用（<60ms，输出严格控制在 ~2.8 KB 内）替代模型多轮手翻 8 张手工表与 75 篇文档；
- 在代码层硬性注入必附链接（同步 /sync + /sync-check、AI /docs/ai-assist）、第三方插件防幻觉提醒、
  红灯禁令与需求反馈通道规矩，大幅降低轻量模型的输入 Token 消耗、响应延迟与规则遗忘率。
"""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import re
import sys
from typing import Any

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
REF_DIR = SKILL_DIR / "references"

SYNONYM_GROUPS = [
    ["同步", "会员", "官方同步", "sync", "icloud", "onedrive", "remotely", "坚果云", "nutstore", "webdav", "nas", "syncthing", "livesync", "百度网盘", "云端", "冲突副本", "新设备", "电纸本"],
    ["ai", "workbuddy", "claudian", "claude", "codex", "cursor", "agents", "读obsidian", "读库", "大模型", "ai辅助"],
    ["倒数", "倒数纪念", "countdown", "农历", "重复", "循环", "生日", "纪念日"],
    ["日历", "日程", "calendar", "calendar bases", "未知视图", "时间线"],
    ["day planner", "日记", "日笔记", "planner heading", "周期笔记"],
    ["侧边栏", "左侧栏", "功能区", "ribbon", "显示功能区", "行动", "未读剪藏", "待办"],
    ["未激活", "体验期", "激活", "购买记录", "小店", "邮箱", "密码", "忘记密码", "设备", "解绑", "3台"],
    ["离线", "内网", "zip", "解压失败", "退款", "7天"],
    ["改名", "重命名", "中文", "繁体", "英文", "定制", "红线", "锁", "笔记类型", "自动路由", "添加路由", "跳回", "弹回"],
    ["六类", "6类", "ref", "info", "exp", "how", "idea", "ask", "log", "笔记类型", "分类", "经验沉淀"],
    ["关联", "下拉", "示例", "残留", "双向", "单向", "内链", "全路径", "双链"],
    ["领域", "子领域", "二级领域", "专题", "moc", "4个关联", "修复"],
    ["base", "视图", "筛选", "看板", "kanban", "分组", "视图丢失", "报表"],
    ["剪藏", "公众号", "微信", "附件", "图片", "excel", "xmind", "pdf", "canvas", "信息", "readme", "未设置"],
    ["卸载", "删除插件", "加载失败", "无法加载", "冲突", "三文件", "诊断", "记录复现", "data.json"],
    ["u盘", "exfat", "smb", "开机慢", "启动慢", "defender", "存放位置"],
    ["旧库", "搬家", "迁移", "notion", "老用户", "优惠", "差价"],
    ["番茄", "提示音", "音频", "打卡", "补打", "收藏", "速记", "换行"],
    ["试用", "体验", "sim", "买断", "收费", "发票", "新手", "最好用", "常用功能", "视频"],
    ["甘特图", "思维导图", "记账", "不内置", "不支持", "需求", "issue", "表单"],
    ["工作", "周报", "会议", "自媒体", "选题", "公众号", "小红书"],
]

STOPWORDS = {
    "obsidian", "flow", "flo.w", "请问", "怎么", "如何", "这个", "什么", "可以",
    "一下", "问题", "老师", "我的", "不会", "一个", "是不是", "有没有",
    "为什么", "怎么弄", "求助", "大家", "里面", "就是", "然后", "或者",
}


def configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def tokenize(text: str) -> list[str]:
    s = (text or "").lower()
    words = [w for w in re.findall(r"[a-z0-9_.-]{2,}", s) if w not in STOPWORDS]
    cjk_runs = re.findall(r"[\u4e00-\u9fff]+", s)
    grams: list[str] = []
    for run in cjk_runs:
        if len(run) <= 2:
            if run not in STOPWORDS:
                grams.append(run)
        else:
            for i in range(len(run) - 1):
                g = run[i : i + 2]
                if g not in STOPWORDS:
                    grams.append(g)
            if len(run) <= 6 and run not in STOPWORDS:
                grams.append(run)
    return words + grams


def expand_query_terms(query: str) -> tuple[set[str], set[str]]:
    q_low = query.lower()
    raw_terms = set(tokenize(q_low))
    expanded: set[str] = set()
    for group in SYNONYM_GROUPS:
        if any(kw in q_low for kw in group):
            for kw in group:
                expanded.update(tokenize(kw))
    return raw_terms, expanded - raw_terms


def score_record(query: str, raw_terms: set[str], exp_terms: set[str], title: str, body: str) -> float:
    t_low = title.lower()
    b_low = body.lower()
    t_toks = set(tokenize(t_low))
    b_toks = set(tokenize(b_low))
    score = 0.0
    for tok in raw_terms:
        if tok in t_toks or tok in t_low:
            score += 4.0 if len(tok) >= 2 else 1.5
        elif tok in b_toks or tok in b_low:
            score += 1.6 if len(tok) >= 2 else 0.5
    for tok in exp_terms:
        if tok in t_toks:
            score += 1.2
        elif tok in b_toks:
            score += 0.45
    for phrase in re.findall(r"[a-z0-9._-]{2,}|[\u4e00-\u9fff]{2,5}", query.lower()):
        if phrase in STOPWORDS:
            continue
        if phrase in t_low:
            score += 6.0 if len(phrase) >= 2 else 3.0
        elif phrase in b_low:
            score += 2.2
    return score / (1.0 + 0.08 * math.log1p(max(1, len(body) // 120)))


def detect_guards(query: str) -> dict[str, Any]:
    q = query.lower()
    guards: list[str] = []
    mandatory_links: list[dict[str, str]] = []
    flags: dict[str, bool] = {}

    is_sync = bool(re.search(
        r"同步|icloud|onedrive|remotely|坚果云|nutstore|webdav|nas|syncthing|livesync|百度网盘|冲突副本|云端|电纸本|新设备|data\.?json|datajosn|obsidian.*会员|官方会员|手机.*插件|缺.*core",
        q,
    ))
    if is_sync:
        flags["sync"] = True
        mandatory_links.append({"label": "同步方案筛选", "url": "https://21obsidian.com/sync"})
        mandatory_links.append({"label": "同步问题自助排查", "url": "https://21obsidian.com/sync-check"})
        guards.append("【同步全轮必附】状态 1 追问与状态 2 回复尾行均必须同时附带 https://21obsidian.com/sync 与 https://21obsidian.com/sync-check。")

    is_ai = bool(re.search(
        r"\bai\b|让\s*ai|用\s*ai|接\s*ai|ai\s*读|ai\s*协作|ai\s*辅助|workbuddy|claudian|claude|codex|cursor|agents\.md|大模型",
        q,
    ))
    if is_ai:
        flags["ai"] = True
        mandatory_links.append({"label": "AI 辅助文档", "url": "https://21obsidian.com/docs/ai-assist"})
        guards.append("【AI 全轮必附】状态 1 追问与状态 2 回复尾行均必须附带 https://21obsidian.com/docs/ai-assist。")

    is_third_party = bool(re.search(
        r"day\s*planner|remotely\s*save|nutstore|坚果云|claudian|calendar\s*bases|tasks|open\s*tab|icon\s*folder|syncthing|livesync|obsidian\s*git|excalidraw|dataview|templater|第三方插件|社区插件|别的.*插件|其他插件",
        q,
    ))
    if is_third_party:
        flags["third_party_plugin"] = True
        guards.append("【第三方插件防幻觉必带】回复中必须附 1 句透明提醒：第三方插件随版本更新，AI 提到的选项名或模块位置可能有误差，动手前请以插件设置里的实际名称为准。")

    is_red = bool(re.search(
        r"main\.js|styles\.css|manifest\.json|改插件|修改插件|二开|补丁脚本|写脚本改|卸载插件|删除插件|重装插件|todo.*中文|系统.*中文|改中文|双同步|拖进旧库|放进旧库|u盘|exfat|smb",
        q,
    ))
    if is_red:
        flags["red_light"] = True
        guards.append("【红灯首句必拦】严禁 AI 读/改/写补丁改 .obsidian/plugins/flow-core/*（自改失售后只能重置，连替代方案也不能改插件）；加载失败禁点卸载插件；禁改内置 Todo/Doing/Done/Log 与核心目录；禁双同步与 U盘/SMB/Win+iCloud。")

    is_feedback = bool(re.search(
        r"支持吗|能不能加|可不可以加|希望.*加|想要.*功能|有没有.*功能|不内置|暂不支持|建议|需求|bug|农历|甘特图|思维导图|记账|循环任务|重复时间|导出.*pdf|反馈|issue|表单",
        q,
    ))
    if is_feedback:
        flags["feedback_candidate"] = True
        guards.append("【反馈通道铁律】确认属插件暂不支持/不内置功能、明确 Bug 或机制卡点时，严禁主动引导去飞书群或发邮件提需求；统一主动问要不要提交 GitHub Issue 或填写飞书反馈表单，且替代办法严禁通过修改 FLO.W 插件本体实现。")

    if "农历" in q and ("倒数" in q or "纪念" in q or "生日" in q):
        flags["lunar_countdown"] = True
        guards.append("【倒数纪念现行口径】新建倒数已支持「重复：每年」，快速添加里预置的除夕/中秋等已换算公历；但自定义农历生日目前明确暂不内置（切勿让用户去新建窗口找农历开关），请直接答清并询问要不要提 GitHub Issue 或飞书反馈表单。")

    is_vault_write = bool(re.search(
        r"写[入进到].*库|存[入进到].*库|帮我写.*(?:笔记|任务|项目|复盘|周报|速记)|(?:新建|创建|生成|整理成).*(?:笔记|任务|项目|复盘|周报|ref|info)|批量.*(?:写|生成|导入|整理).*(?:笔记|任务|文件)|整理.*速记",
        q,
    ))
    if is_vault_write:
        flags["vault_write"] = True
        guards.append("【写库转交与克制刹车】1）严禁凭记忆瞎写属性或目录，必须先定位用户 FLO.W 笔记库并读取库内 `工具/插件/AI/AGENTS.md`（遵循 `flow-router` 与 `flow-core-create-contract.json` 的现场路由与模板）；2）若涉及大段 AI 扩写或批量写入，先简短提醒控制信息量，尽量只写入经用户自己思考且真正必要的要点，避免笔记库堆满杂乱 AI 信息失去人类可读性与可维护性；3）落盘前必先列出文件名、目录、关键属性与内容摘要，提醒保持 Obsidian 打开以触发自动路由，用户确认后再写入（批量改动须先整库备份）。")
        if not flags.get("ai"):
            mandatory_links.append({"label": "AI 辅助文档", "url": "https://21obsidian.com/docs/ai-assist"})

    is_trial = bool(re.search(r"试用|买前体验|先体验|退款", q))
    if is_trial:
        flags["trial_or_refund"] = True
        mandatory_links.append({"label": "在线交互体验", "url": "https://21obsidian.com/sim"})
        mandatory_links.append({"label": "退款说明", "url": "https://21obsidian.com/refund"})

    return {"flags": flags, "guards": guards, "mandatory_links": mandatory_links}


def parse_presets() -> list[dict[str, str]]:
    p = REF_DIR / "faq-presets.md"
    if not p.is_file():
        return []
    text = p.read_text("utf-8")
    records: list[dict[str, str]] = []
    blocks = re.split(r"(?=^### P\d-\d+)", text, flags=re.M)
    for b in blocks:
        b = b.strip()
        if b.startswith("### P"):
            first = b.splitlines()[0].lstrip("# ").strip()
            body = re.split(r"^---$|^## ", b, maxsplit=1, flags=re.M)[0].strip()
            body = "\n".join(ln for ln in body.splitlines() if not ln.startswith("- **配图槽位**"))
            records.append({"id": first.split("｜")[0].strip(), "title": first, "body": body})
    for line in text.splitlines():
        if line.startswith("- **`P2-"):
            m = re.match(r"- \*\*`(P2-\d+)`\s*([^*\n]+)\*\*：(.+)", line)
            if m:
                records.append({"id": m.group(1), "title": f"{m.group(1)}｜{m.group(2).strip()}", "body": line})
    return records


def parse_sections(rel_path: str, prefix: str = "## ") -> list[dict[str, str]]:
    p = REF_DIR / rel_path
    if not p.is_file():
        return []
    text = p.read_text("utf-8")
    pat = r"(?=^" + re.escape(prefix) + r")"
    blocks = re.split(pat, text, flags=re.M)
    out: list[dict[str, str]] = []
    for b in blocks:
        b = b.strip()
        if not b.startswith(prefix):
            continue
        lines = b.splitlines()
        title = lines[0].lstrip("# ").strip()
        body = "\n".join(lines[1:]).strip()
        if body:
            out.append({"source": rel_path, "title": title, "body": body[:900]})
    return out


def parse_feishu_topics() -> list[dict[str, str]]:
    p = REF_DIR / "feishu-topics.md"
    if not p.is_file():
        return []
    lines = p.read_text("utf-8").splitlines()
    out: list[dict[str, str]] = []
    cur: dict[str, str] | None = None
    for line in lines:
        m = re.match(r"^- \*\*(.+?)\*\*", line)
        if m:
            if cur and cur.get("url"):
                out.append(cur)
            cur = {"title": m.group(1).strip(), "symptoms": "", "url": ""}
        elif cur is not None:
            if "适用症状：" in line:
                cur["symptoms"] = line.split("适用症状：", 1)[1].strip()
            elif "话题直达：" in line:
                u = re.search(r"https://applink\.feishu\.cn/\S+", line)
                if u:
                    cur["url"] = u.group(0).rstrip("）)")
    if cur and cur.get("url"):
        out.append(cur)
    return out


def parse_catalog() -> list[dict[str, Any]]:
    p = REF_DIR / "catalog.md"
    if not p.is_file():
        return []
    out: list[dict[str, Any]] = []
    for line in p.read_text("utf-8").splitlines():
        if not line.startswith("- **"):
            continue
        m_title = re.match(r"- \*\*(.+?)\*\*（本地：`([^`]+)`｜官网：(https://21obsidian\.com[^\）\s]+)）\s*—\s*([^｜\n]+)", line)
        if not m_title:
            continue
        title, local_ref, url, desc = m_title.groups()
        anchors = re.findall(r"`(#[^`]+)`\(([^)]+)\)", line)
        out.append({
            "title": title.strip(),
            "local_ref": local_ref.strip(),
            "url": url.strip(),
            "desc": desc.strip(),
            "anchors": anchors,
        })
    return out


def pick_bilibili_videos(query: str) -> list[dict[str, str]]:
    q = query.lower()
    vids = [
        ("新手入门 01（10 分钟全流转）", "https://www.bilibili.com/video/BV1CobH6yEmU", r"新手|刚买|入门|最好用|常用功能|怎么用|视频|先学|流程"),
        ("教程 01｜打开笔记库与激活", "https://www.bilibili.com/video/BV1KSWu6PELT", r"解压|打不开|下载好|没有.*系统|激活|首次打开"),
        ("教程 02｜iCloud 同步到 iPhone", "https://www.bilibili.com/video/BV1gkW362EBc", r"icloud|iphone.*同步|苹果.*同步"),
        ("教程 03｜文件目录与自定义分区", "https://www.bilibili.com/video/BV1pMWj6LE5s", r"平铺|文件夹|分区|目录"),
        ("教程 04｜自动路由与自定义规则", "https://www.bilibili.com/video/BV1TKWR6cEfe", r"自动路由|添加路由|自定义.*分类|中文分类"),
        ("教程 05｜专题笔记与 6 类笔记（06:29）", "https://www.bilibili.com/video/BV13DymzSEHK", r"六类|6类|笔记类型|exp|how|idea|ref|专题笔记|二级领域|moc"),
    ]
    hits = []
    for label, url, pat in vids:
        if re.search(pat, q):
            hits.append({"label": label, "url": url})
    return hits[:1]


def lookup(query: str, top_k: int = 2) -> dict[str, Any]:
    raw_terms, exp_terms = expand_query_terms(query)
    guard_info = detect_guards(query)

    presets = parse_presets()
    scored_presets = sorted(
        ((score_record(query, raw_terms, exp_terms, r["title"], r["body"]), r) for r in presets),
        key=lambda x: x[0],
        reverse=True,
    )
    top_presets = [
        {"id": r["id"], "score": round(sc, 2), "content": r["body"]}
        for sc, r in scored_presets[:top_k]
        if sc >= 3.0
    ]

    mech_pool = (
        parse_sections("core-mechanics.md", "## ")
        + parse_sections("faq-patches.md", "### ")
        + parse_sections("obsidian-native-guide.md", "## ")
    )
    scored_mech = sorted(
        ((score_record(query, raw_terms, exp_terms, r["title"], r["body"]), r) for r in mech_pool),
        key=lambda x: x[0],
        reverse=True,
    )
    top_mech = [
        {"source": r["source"], "title": r["title"], "score": round(sc, 2), "snippet": r["body"][:520]}
        for sc, r in scored_mech[:2]
        if sc >= 3.5
    ]

    cat = parse_catalog()
    scored_docs = []
    for d in cat:
        anchor_text = " ".join(f"{a} {lbl}" for a, lbl in d["anchors"])
        sc = score_record(query, raw_terms, exp_terms, d["title"], d["desc"] + " " + anchor_text)
        best_anchor = None
        best_a_sc = 0.0
        for a, lbl in d["anchors"]:
            asc = score_record(query, raw_terms, exp_terms, lbl, a)
            if asc > best_a_sc:
                best_a_sc = asc
                best_anchor = (a, lbl)
        scored_docs.append((sc + min(best_a_sc * 0.4, 4.0), d, best_anchor if best_a_sc >= 3.5 else None))
    scored_docs.sort(key=lambda x: x[0], reverse=True)
    top_docs = []
    for sc, d, ba in scored_docs[:2]:
        if sc < 3.5:
            continue
        url = d["url"] + (ba[0] if ba else "")
        label = f"{d['title']} · {ba[1]}" if ba else d["title"]
        top_docs.append({"label": label, "url": url, "local_ref": d["local_ref"], "score": round(sc, 2)})

    feishu = parse_feishu_topics()
    scored_fs = sorted(
        ((score_record(query, raw_terms, exp_terms, r["title"], r["symptoms"]), r) for r in feishu),
        key=lambda x: x[0],
        reverse=True,
    )
    best_feishu = None
    if scored_fs and scored_fs[0][0] >= 5.5:
        r = scored_fs[0][1]
        best_feishu = {"title": r["title"], "url": r["url"], "score": round(scored_fs[0][0], 2)}

    bili = pick_bilibili_videos(query)

    return {
        "query": query,
        "guards": guard_info["guards"],
        "mandatory_links": guard_info["mandatory_links"],
        "presets": top_presets,
        "mechanics": top_mech,
        "docs": top_docs,
        "bilibili": bili,
        "feishu_topic": best_feishu,
    }


def format_markdown(res: dict[str, Any]) -> str:
    lines: list[str] = [
        "> 优先级提示：以本结果中的「强制护栏」「高频预设」「现行机制与补丁」为准；若查阅 `references/docs/*.md` 发现旧段落与预设边界冲突，严禁被旧文档推翻。"
    ]
    if res["guards"]:
        lines.append("## 强制护栏（必守）")
        for g in res["guards"]:
            lines.append(f"- {g}")
    if res["mandatory_links"]:
        lines.append("## 全轮必附链接")
        for lk in res["mandatory_links"]:
            lines.append(f"- [{lk['label']}]({lk['url']})")
    if res["presets"]:
        lines.append("## 命中高频预设（优先直接采用）")
        for p in res["presets"]:
            lines.append(p["content"])
    if res["mechanics"]:
        lines.append("## 命中现行机制与补丁（高优先级真源）")
        for m in res["mechanics"]:
            lines.append(f"### [{m['source']}] {m['title']}\n{m['snippet']}")
    links_sec: list[str] = []
    for d in res["docs"]:
        links_sec.append(f"- 文档：[{d['label']}]({d['url']})（如需深读再 Read `{d['local_ref']}`）")
    for b in res["bilibili"]:
        links_sec.append(f"- B站视频：[{b['label']}]({b['url']})")
    if res["feishu_topic"]:
        ft = res["feishu_topic"]
        links_sec.append(f"- 飞书讨论：[{ft['title']}]({ft['url']})")
    if links_sec:
        lines.append("## 已核验参考链接（直接引用，严禁再读 catalog.md / feishu-topics.md）")
        lines.extend(links_sec)
    if len(lines) == 1:
        return "未直接命中预设；请按 `references/routing-map.md` 只打开 1 篇对口文档，或走状态 1 追问。"
    return "\n".join(lines)


def main() -> int:
    configure_utf8_stdio()
    ap = argparse.ArgumentParser(description="FLO.W 使用助手单入口快速检索与护栏工具")
    ap.add_argument("--q", "--query", dest="query", required=True, help="用户原始提问文本")
    ap.add_argument("--top", type=int, default=2, help="最多返回几条预设短答（默认 2）")
    ap.add_argument("--json", dest="as_json", action="store_true", help="以 JSON 输出")
    args = ap.parse_args()
    res = lookup(args.query, top_k=max(1, min(args.top, 3)))
    if args.as_json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
