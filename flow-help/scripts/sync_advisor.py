#!/usr/bin/env python3
"""
FLO.W Obsidian 同步方案筛选命令行工具（1:1 复刻官网 recommendations.ts 规则）。

用法示例（Windows 可用 py -3 或 python）：
  python3 scripts/sync_advisor.py --devices mac,iphone --payment free --effort easy
  python3 scripts/sync_advisor.py --devices windows,iphone,mac --payment paid --effort easy
  python3 scripts/sync_advisor.py --devices mac,windows,android --resources nas --payment free --effort easy --json
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

SITE_ORIGIN = "https://21obsidian.com"

DEVICE_LABELS = {
    "mac": "macOS",
    "windows": "Windows",
    "iphone": "iOS / iPadOS",
    "android": "Android",
    "linux": "Linux",
}

VALID_RESOURCES = {
    "nas",
    "webdav-s3",
    "onedrive",
    "nutstore",
    "new-vault",
    "baidu-vip",
    "git",
}

VALID_ROUTE_KINDS = {
    "official",
    "cloud-drive",
    "plugin-cloud",
    "self-hosted",
}

CAPABILITY_LABELS = {
    "version-history": "版本历史",
    "e2ee": "端到端加密",
    "auto-sync": "自动同步",
}

TIE_ORDER = [
    "icloud",
    "remotely-save-onedrive",
    "nutstore",
    "obsidian-sync",
    "baidu-netdisk",
    "syncthing",
    "git",
    "livesync",
    "remotely-save-webdav-s3",
    "fast-note-sync",
]

SOLUTIONS: list[dict[str, Any]] = [
    {
        "id": "icloud",
        "name": "iCloud",
        "summary": "Apple 生态内最省心的免费方案，适合 Mac、iPhone、iPad 为主的人。",
        "verdict": "Apple 设备之间顺手；一旦加入 Windows、Android 或 Linux，就不应再作为推荐方案。",
        "supportedDevices": ["mac", "iphone", "windows"],
        "resources": [],
        "routeKind": "cloud-drive",
        "capabilities": ["auto-sync"],
        "costKind": "free",
        "effortKind": "easy",
        "cost": "免费",
        "difficulty": "低",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-icloud-sync",
        "notFor": ["Android 或 Linux 是必选设备", "Windows 混用易不稳定", "需要强冲突控制"],
    },
    {
        "id": "remotely-save-onedrive",
        "name": "Remotely Save + OneDrive",
        "summary": "用 OneDrive 免费空间作为后端，通过 Remotely Save 实现多端同步。",
        "verdict": "适合想要免费、多平台，又能接受一次插件授权的人；不要把库直接放进 OneDrive 桌面同步文件夹。",
        "supportedDevices": ["mac", "windows", "linux", "iphone", "android"],
        "resources": ["onedrive"],
        "routeKind": "plugin-cloud",
        "capabilities": ["version-history", "e2ee", "auto-sync"],
        "costKind": "free",
        "effortKind": "easy",
        "cost": "免费",
        "difficulty": "低",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-onedrive-sync",
        "notFor": ["完全不想装插件", "Vault 超过免费空间或频繁大文件同步"],
    },
    {
        "id": "nutstore",
        "name": "Nutstore Sync + 坚果云",
        "summary": "只推荐坚果云付费用户，或从文件很少的新库起步的用户。",
        "verdict": "WebDAV 免费版每 30 分钟最多 600 次请求，付费版 1500 次，存量库全量同步容易触发 503。",
        "supportedDevices": ["mac", "windows", "linux", "iphone", "android"],
        "resources": ["nutstore"],
        "routeKind": "plugin-cloud",
        "capabilities": ["version-history", "auto-sync"],
        "costKind": "paid",
        "effortKind": "easy",
        "cost": "新库可免费起步／付费",
        "difficulty": "低",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-nutstore-sync",
        "notFor": ["免费账号迁移多文件存量库", "大型 Vault", "多端频繁同时编辑"],
    },
    {
        "id": "obsidian-sync",
        "name": "Obsidian Sync（官方同步）",
        "summary": "最省心的官方付费方案，适合不想再花精力维护同步的人。",
        "verdict": "跨平台、手机端和冲突控制都更稳，主要成本是订阅费用。",
        "supportedDevices": ["mac", "windows", "linux", "iphone", "android"],
        "resources": [],
        "routeKind": "official",
        "capabilities": ["version-history", "e2ee", "auto-sync"],
        "costKind": "paid",
        "effortKind": "easy",
        "cost": "付费订阅",
        "difficulty": "低",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-official-sync",
        "notFor": ["完全不想订阅", "强烈要求自建数据链路"],
    },
    {
        "id": "baidu-netdisk",
        "name": "百度网盘同步空间",
        "summary": "国内用户电脑之间省心同步，适合 Windows 和 macOS 之间先跑起来。",
        "verdict": "只支持 Mac 和 Windows 电脑端场景；包含 Linux 或手机端时不应推荐。",
        "supportedDevices": ["mac", "windows"],
        "resources": ["baidu-vip"],
        "routeKind": "cloud-drive",
        "capabilities": ["auto-sync"],
        "costKind": "paid",
        "effortKind": "easy",
        "cost": "付费会员",
        "difficulty": "低",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-baidu-netdisk-sync",
        "notFor": ["需要 Linux", "需要手机端同步", "完全不想承担会员成本"],
    },
    {
        "id": "syncthing",
        "name": "Syncthing",
        "summary": "免费、点对点、跨平台的强方案，适合愿意配置和排查的人。",
        "verdict": "不依赖单一网盘，但属于自主掌控路线，需要理解设备配对与冲突文件。",
        "supportedDevices": ["mac", "windows", "linux", "iphone", "android"],
        "resources": [],
        "routeKind": "self-hosted",
        "capabilities": ["version-history", "auto-sync"],
        "costKind": "free",
        "effortKind": "control",
        "cost": "免费",
        "difficulty": "高",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-syncthing-sync",
        "notFor": ["只接受开箱即用", "不想理解设备配对和冲突文件"],
    },
    {
        "id": "git",
        "name": "Git / Obsidian Git",
        "summary": "适合高级用户的版本历史和备份方案，不适合作为普通人的省心同步入口。",
        "verdict": "移动端体验和冲突维护成本较高。",
        "supportedDevices": ["mac", "windows", "linux", "iphone", "android"],
        "resources": ["git"],
        "routeKind": "self-hosted",
        "capabilities": ["version-history"],
        "costKind": "free",
        "effortKind": "control",
        "cost": "免费",
        "difficulty": "高",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-git-sync",
        "notFor": ["普通移动端同步", "不熟悉版本控制", "只想自动同步"],
    },
    {
        "id": "livesync",
        "name": "Self-hosted LiveSync",
        "summary": "适合 NAS / Docker 用户的自建实时同步方案。",
        "verdict": "控制感最强，维护成本也最高；没有稳定后端环境不要轻易选它。",
        "supportedDevices": ["mac", "windows", "linux", "iphone", "android"],
        "resources": ["nas"],
        "routeKind": "self-hosted",
        "capabilities": ["version-history", "e2ee", "auto-sync"],
        "costKind": "paid",
        "effortKind": "control",
        "cost": "需自有 NAS / 服务器",
        "difficulty": "高",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-livesync-fn-nas-couchdb",
        "notFor": ["不想折腾", "没有稳定在线的服务环境", "不想维护 CouchDB"],
    },
    {
        "id": "fast-note-sync",
        "name": "Fast Note Sync + 飞牛 Docker",
        "summary": "国人开发的自建同步方案，适合已有 NAS、想要中文 Web 后台和细粒度控制的人。",
        "verdict": "比 LiveSync 更容易理解，支持版本历史和回收站，目前暂不支持端到端加密。",
        "supportedDevices": ["mac", "windows", "linux", "iphone", "android"],
        "resources": ["nas"],
        "routeKind": "self-hosted",
        "capabilities": ["version-history", "auto-sync"],
        "costKind": "paid",
        "effortKind": "control",
        "cost": "需自有 NAS / 服务器",
        "difficulty": "中",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-fast-note-sync-fn-docker",
        "notFor": ["强依赖端到端加密", "没有稳定在线的服务环境", "不想维护 Docker"],
    },
    {
        "id": "remotely-save-webdav-s3",
        "name": "Remotely Save + WebDAV / S3",
        "summary": "用 Remotely Save 连接 WebDAV、腾讯云 COS 或 S3，适合已有后端存储的人。",
        "verdict": "灵活度高，适合已有 NAS WebDAV 或对象存储且需要电脑手机全覆盖的用户。",
        "supportedDevices": ["mac", "windows", "linux", "iphone", "android"],
        "resources": ["webdav-s3", "nas"],
        "routeKind": "self-hosted",
        "capabilities": ["e2ee", "auto-sync"],
        "costKind": "paid",
        "effortKind": "control",
        "cost": "需自有后端或对象存储",
        "difficulty": "高",
        "tutorial_url": f"{SITE_ORIGIN}/blog/obsidian-remotely-save-sync",
        "notFor": ["只想开箱即用", "没有可靠后端", "不想维护授权和接口"],
    },
]


def configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def recommend(
    devices: list[str],
    resources: list[str],
    payment: str,
    effort: str,
    route_kinds: list[str],
    capabilities: list[str],
) -> dict[str, Any]:
    res_set = set(resources)

    def supports_devices(s: dict[str, Any]) -> bool:
        return all(d in s["supportedDevices"] for d in devices)

    def has_existing_paid(s: dict[str, Any]) -> bool:
        sid = s["id"]
        if sid == "baidu-netdisk":
            return "baidu-vip" in res_set
        if sid in ("livesync", "fast-note-sync"):
            return "nas" in res_set
        if sid == "remotely-save-webdav-s3":
            return "webdav-s3" in res_set or "nas" in res_set
        return False

    def has_existing_control(s: dict[str, Any]) -> bool:
        sid = s["id"]
        if sid == "git":
            return "git" in res_set
        if sid in ("livesync", "fast-note-sync"):
            return "nas" in res_set
        if sid == "remotely-save-webdav-s3":
            return "webdav-s3" in res_set or "nas" in res_set
        return False

    def matches_payment(s: dict[str, Any]) -> bool:
        if payment == "paid":
            return True
        if s["id"] == "nutstore" and "new-vault" in res_set:
            return True
        if s["costKind"] == payment:
            return True
        if any(r in res_set for r in s["resources"]):
            return True
        return payment == "free" and has_existing_paid(s)

    def blocked_easy(s: dict[str, Any]) -> bool:
        return effort == "easy" and s["id"] in ("git", "livesync") and not has_existing_control(s)

    def matches_effort(s: dict[str, Any]) -> bool:
        if blocked_easy(s):
            return False
        if effort == "control":
            return True
        if s["effortKind"] == effort:
            return True
        return has_existing_control(s)

    def matches_route(s: dict[str, Any]) -> bool:
        return not route_kinds or s["routeKind"] in route_kinds

    def matches_caps(s: dict[str, Any]) -> bool:
        return all(c in s["capabilities"] for c in capabilities)

    def icloud_with_win(s: dict[str, Any]) -> bool:
        return s["id"] == "icloud" and "windows" in devices

    def satisfies_hard(s: dict[str, Any]) -> bool:
        return (
            supports_devices(s)
            and matches_payment(s)
            and matches_route(s)
            and matches_caps(s)
            and not icloud_with_win(s)
        )

    def is_eligible(s: dict[str, Any]) -> bool:
        return satisfies_hard(s) and matches_effort(s) and not blocked_easy(s)

    def score_one(s: dict[str, Any]) -> dict[str, Any]:
        score = 40
        reasons: list[str] = []
        hard_blockers: list[str] = []
        pref_effects: list[str] = []

        def add(pts: int, cond: bool, text: str | None = None) -> None:
            nonlocal score
            if cond:
                score += pts
                if text:
                    reasons.append(text)

        def sub(pts: int, cond: bool) -> None:
            nonlocal score
            if cond:
                score -= pts

        add(120, is_eligible(s))
        sub(120, not supports_devices(s))
        sub(70, not matches_payment(s))
        sub(48, not matches_effort(s))
        sub(96, not matches_route(s))
        sub(96, not matches_caps(s))
        sub(120, blocked_easy(s))
        sub(180, icloud_with_win(s))

        add(72, any(r in res_set for r in s["resources"]))
        add(16, not s["resources"] and not res_set, "不依赖额外前置条件")
        add(14, len(devices) >= 4 and len(s["supportedDevices"]) >= 5, "覆盖全平台多设备")
        add(18, bool(route_kinds) and s["routeKind"] in route_kinds, "匹配你选择的路线类型")
        add(18, bool(capabilities) and matches_caps(s), "具备你选择的必要能力")
        add(18, effort == "control" and s["effortKind"] == "control", "愿意配置时可考虑自主掌控路线")
        add(12, len(devices) <= 2 and s["difficulty"] == "低", "适合轻量起步")

        sid = s["id"]
        if sid == "icloud":
            add(36, bool(devices) and all(d in ("mac", "iphone") for d in devices), "你的设备全部在 Apple 生态内")
        elif sid == "obsidian-sync":
            add(26, len(devices) >= 3, "多设备长期使用更适合官方同步")
            add(20, payment == "paid" and effort == "easy", "愿意付费且想省心时优先官方同步")
        elif sid == "baidu-netdisk":
            add(34, "baidu-vip" in res_set, "你已有百度网盘同步权益")
        elif sid == "remotely-save-onedrive":
            add(32, "onedrive" in res_set, "你已有 OneDrive 免费空间")
        elif sid == "nutstore":
            add(32, "nutstore" in res_set, "你已有坚果云付费账号")
            add(12, "new-vault" in res_set, "从文件很少的新库开始")
        elif sid == "git":
            add(58, "git" in res_set, "你熟悉 Git")
            add(18, "git" in res_set and effort == "easy", "需维持提交和拉取习惯")
        elif sid == "livesync":
            add(58, "nas" in res_set, "你已有 NAS 或服务器")
            add(18, "nas" in res_set and effort == "easy", "已有 NAS 可抵消部分自建门槛")
        elif sid == "fast-note-sync":
            add(58, "nas" in res_set, "你已有 NAS，可运行 Fast Note Sync 服务端")
            add(26, "nas" in res_set and effort == "easy", "比 LiveSync 更容易起步")
        elif sid == "remotely-save-webdav-s3":
            add(58, "webdav-s3" in res_set or "nas" in res_set, "已有 NAS 可走 WebDAV 中转" if "nas" in res_set else "已有 WebDAV / S3 后端")
            add(30, "nas" in res_set and effort == "easy", "飞牛 WebDAV 比自建 LiveSync 更容易起步")

        # 与官网 recommendations.ts getDecisionExplanation / getBlockers / getCautions 对齐
        if not supports_devices(s):
            missing = "、".join(DEVICE_LABELS[d] for d in devices if d not in s["supportedDevices"])
            hard_blockers.append(f"不支持设备：{missing}")
        if not matches_payment(s):
            hard_blockers.append("预算条件：需要新增付费" if payment == "free" else "预算条件不匹配")
        if not matches_effort(s):
            pref_effects.append("维护条件：需要更多配置" if effort == "easy" else "不属于自主掌控路线")
        elif effort == "easy" and s["effortKind"] == "control":
            pref_effects.append("维护条件：需要更多配置")
        if not matches_route(s):
            hard_blockers.append("不属于所选路线类型")
        if not matches_caps(s):
            for c in capabilities:
                if c not in s["capabilities"]:
                    hard_blockers.append(f"不具备{CAPABILITY_LABELS[c]}")
        if blocked_easy(s):
            pref_effects.append("省心优先时不作为主推荐")
        if icloud_with_win(s):
            hard_blockers.append("Windows 会削弱 iCloud 稳定性")
        if sid == "git" and "git" in res_set and effort == "easy":
            pref_effects.append("需要维持提交和拉取习惯")

        blockers = (hard_blockers[:4] + pref_effects[:4])[:5]
        cautions = list(s["notFor"])
        if not supports_devices(s):
            missing = "、".join(DEVICE_LABELS[d] for d in devices if d not in s["supportedDevices"])
            cautions.insert(0, f"不支持设备：{missing}")

        return {
            **s,
            "score": score,
            "eligible": is_eligible(s),
            "hard_ok": satisfies_hard(s),
            "reasons": reasons[:4],
            "blockers": blockers,
            "cautions": cautions[:4],
        }

    ranked = sorted(
        (score_one(s) for s in SOLUTIONS),
        key=lambda x: (
            (1 if (effort == "easy" and x["effortKind"] == "control") else 0),
            -x["score"],
            TIE_ORDER.index(x["id"]),
        ),
    )

    positive = [x for x in ranked if x["eligible"]]
    hard_ok = [x for x in ranked if x["hard_ok"]]
    pool = positive or hard_ok or ranked
    quality = "eligible" if positive else ("hard-only" if hard_ok else "none")
    primary = pool[0]
    alternatives = [x for x in pool if x["id"] != primary["id"]][:2]
    chosen = {primary["id"], *(a["id"] for a in alternatives)}
    avoid = [x for x in ranked if x["id"] not in chosen and not x["hard_ok"]][:4]

    return {
        "input": {
            "devices": devices,
            "resources": resources,
            "payment": payment,
            "effort": effort,
            "route_kinds": route_kinds,
            "capabilities": capabilities,
        },
        "match_quality": quality,
        "primary": primary,
        "alternatives": alternatives,
        "avoid": avoid,
    }


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description="FLO.W Obsidian 同步方案筛选器（与官网同源规则）")
    parser.add_argument("--devices", required=True, help="逗号分隔设备：mac,windows,linux,iphone,android")
    parser.add_argument("--resources", default="", help="逗号分隔已有条件：nas,webdav-s3,onedrive,nutstore,new-vault,baidu-vip,git")
    parser.add_argument("--payment", choices=["free", "paid"], default="free", help="预算偏好：free 或 paid")
    parser.add_argument("--effort", choices=["easy", "control"], default="easy", help="折腾意愿：easy 或 control")
    parser.add_argument("--route-kinds", default="", help="可选限定路线：official,cloud-drive,plugin-cloud,self-hosted")
    parser.add_argument("--capabilities", default="", help="可选必要能力：version-history,e2ee,auto-sync")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    def split_csv(val: str) -> list[str]:
        return [x.strip().lower() for x in val.split(",") if x.strip()]

    devices = split_csv(args.devices)
    if not devices:
        print(f"错误：至少提供 1 台设备（--devices 不能为空），可选：{','.join(DEVICE_LABELS)}", file=sys.stderr)
        return 1
    for d in devices:
        if d not in DEVICE_LABELS:
            print(f"未知设备：{d}，可选：{','.join(DEVICE_LABELS)}", file=sys.stderr)
            return 1

    resources = split_csv(args.resources)
    for r in resources:
        if r not in VALID_RESOURCES:
            print(f"未知已有条件：{r}，可选：{','.join(sorted(VALID_RESOURCES))}", file=sys.stderr)
            return 1

    route_kinds = split_csv(args.route_kinds)
    for rk in route_kinds:
        if rk not in VALID_ROUTE_KINDS:
            print(f"未知路线类型：{rk}，可选：{','.join(sorted(VALID_ROUTE_KINDS))}", file=sys.stderr)
            return 1

    capabilities = split_csv(args.capabilities)
    for c in capabilities:
        if c not in CAPABILITY_LABELS:
            print(f"未知必要能力：{c}，可选：{','.join(CAPABILITY_LABELS)}", file=sys.stderr)
            return 1

    res = recommend(
        devices=devices,
        resources=resources,
        payment=args.payment,
        effort=args.effort,
        route_kinds=route_kinds,
        capabilities=capabilities,
    )

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    p = res["primary"]
    print(f"匹配质量：{res['match_quality']}")
    print(f"\n【首选推荐】{p['name']}（费用：{p['cost']}｜难度：{p['difficulty']}）")
    print(f"  核心判断：{p['verdict']}")
    if p["reasons"]:
        print(f"  推荐理由：{'；'.join(p['reasons'])}")
    if p.get("cautions"):
        print(f"  注意避坑：{'；'.join(p['cautions'][:2])}")
    print(f"  教程链接：{p['tutorial_url']}")

    if res["alternatives"]:
        print("\n【备选方案】")
        for a in res["alternatives"]:
            print(f"  - {a['name']}（{a['cost']}）：{a['summary']}｜教程：{a['tutorial_url']}")

    if res["avoid"]:
        print("\n【不建议选择】")
        for v in res["avoid"]:
            why = "；".join(v["blockers"]) or v["verdict"]
            print(f"  - {v['name']}：{why}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
