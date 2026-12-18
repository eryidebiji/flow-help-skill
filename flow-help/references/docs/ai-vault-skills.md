---
title: 库内 10 个 Skill
category: doc/ai
url: https://21obsidian.com/docs/ai-vault-skills
updated_at: 
---

# 库内 10 个 Skill

> 分清笔记库自带的 10 个内置 Skill 与外部 FLO.W 使用助手的区别，了解两者如何自动衔接以及如何按习惯微调规则。

官网原文：https://21obsidian.com/docs/ai-vault-skills
可用小节锚点：`#how-they-work-together`（装完助手后怎么自动配合）、`#scenes`（10 个内置 Skill 各自管什么）、`#customize`（按习惯微调规则与不可改动项）

很多人装完「FLO.W 使用助手」后打开笔记库的 `工具/插件/AI/` 文件夹，会看到里面还有 10 个内置 Skill，容易疑惑这两套东西有什么区别、是不是要装两遍。

看下面这张分工图就能分清，助手跟着官方版本同步更新，库内 10 个 Skill 随你的笔记库保存、可按个人习惯直接修改。

（配图说明：FLO.W 使用助手与库内 10 个 Skill 的分工与自动衔接）

## 装完助手后怎么自动配合 {#how-they-work-together}

在 WorkBuddy、Claudian 或 Codex 里装好最新版「FLO.W 使用助手」并绑定 `FLO.W Obsidian` 目录后，涉及整理速记、新建任务、提炼剪藏或起草复盘时，助手会自动先读取 `工具/插件/AI/skills/flow-router/SKILL.md` 并转给对应的内置 Skill 执行。

如果在没有装助手的其他 AI 工具里打开了笔记库，在第一句话发「先阅读 `工具/插件/AI/AGENTS.md`」同样能启用这 10 个 Skill。

让外部 AI 改写库内笔记前，请守住 [三条安全底线](https://21obsidian.com/docs/ai-assist#safety-rules)，尤其要**保持桌面端 Obsidian 打开**，文件才会实时触发自动路由归位。

## 10 个内置 Skill 各自管什么 {#scenes}

（配图说明：工具/插件/AI 文件夹结构与 10 个 FLO.W Skill 中文功能速览）

平时不需要背英文目录名，调用「FLO.W 使用助手」后直接用大白话提需求即可：

- 「帮我把今天 FLO.W 里的速记整理一下，筛出真正需要跟进的事项建成任务」
- 「帮我把这门课的学习计划梳理成 FLO.W 项目，拆出接下来几步任务」
- 「回顾这周在 FLO.W 里完成了哪些任务，起草一份周复盘提纲」

## 按习惯微调规则与不可改动项 {#customize}

想让 AI 固定沿用你的命名方式、默认领域或写作模板，直接打开 `工具/插件/AI/skills/` 对应子文件夹里的 `SKILL.md` 写下要求即可。微调只保存在当前笔记库，不会被 FLO.W Core 插件更新覆盖，更多可改范围见 [修改边界](https://21obsidian.com/docs/customization-boundaries)。

> [!info] 这两处不要手改或让 AI 改动
> 同目录里的 `flow-core-create-contract.json` 由插件运行时自动生成，不要手改；领域改名与归档请始终在 FLO.W Core 设置中心里完成。
