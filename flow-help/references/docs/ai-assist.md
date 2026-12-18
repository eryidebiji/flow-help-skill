---
title: 基础说明
category: doc/ai
url: https://21obsidian.com/docs/ai-assist
updated_at: 
---

# 基础说明

> 分清 FLO.W 使用助手与库内 10 个 Skill 的分工，了解推荐模型与安全底线，再按手上的工具进入对应教程。

官网原文：https://21obsidian.com/docs/ai-assist
可用小节锚点：`#choose-tool`（先选你手上的工具）、`#safety-rules`（使用前必守的三条底线）、`#faq`（常见疑问）

用 FLO.W 时遇到同步方案拿不准、配置异常查不出原因，或者手头积了不少速记和剪藏想整理，全靠自己翻文档、逐条手改很费时间。

在电脑端本地 AI 工具里装好「FLO.W 使用助手」这一个总入口，查手册排错和整理笔记都能直接交给它。

（配图说明：FLO.W 使用助手与库内 10 个 Skill 的分工与自动衔接）

> [!info] 适用范围与推荐模型
> 本系列仅提供电脑端（Mac 与 Windows）的操作教程。模型能力直接影响准确度，优先选用 `Opus 5.5` 或 `Astra 6.3` 等第一梯队模型，国内或开源模型至少选用 `DeepSeek-V4.1-Flash` 及以上版本。

## 先选你手上的工具 {#choose-tool}

- **[WorkBuddy 教程](https://21obsidian.com/docs/ai-workbuddy)**（零基础首选）：国内直连免费起步，不用碰命令行，技能市场一键安装
- **[Claudian 教程](https://21obsidian.com/docs/ai-claudian)**（Obsidian 插件）：需本机先装好 Codex 或 Claude Code，在侧边栏直接对话
- **[Codex 教程](https://21obsidian.com/docs/ai-codex)**（ChatGPT 桌面端）：适合已有 ChatGPT 账号，打开笔记库目录直接对话
- **[Notion 迁移助手](https://21obsidian.com/docs/ai-notion-migration)**（旧库一次性搬家，仅适用于曾购买 FLO.W Notion 模板的用户）：只读拉取 FLO.W Notion 核心数据迁进 Obsidian

需要进一步了解笔记库自带规则的用法或按习惯微调，见 [库内 10 个 Skill](https://21obsidian.com/docs/ai-vault-skills)。

## 使用前必守的三条底线 {#safety-rules}

让任何 AI 工具协助整理或改写笔记前，务必守住下面三条底线（大批量改动前先 [备份笔记库](https://21obsidian.com/docs/vault-backup)，日常也建议克制写入，只保留经个人思考筛选后的要点）：

（配图说明：安全底线 01：大改前先备份，改文件前先看清单）

（配图说明：安全底线 02：让 AI 改笔记时，保持 Obsidian 打开）

（配图说明：绝对红线 03：严禁让 AI 读取或修改插件代码目录）

## 常见疑问 {#faq}

> [!question]- 用本地 AI 助手一定要花钱买海外账号吗
> 不需要。国内用户可以直接安装腾讯云 WorkBuddy 桌面端，扫码登录即可使用，每天在左下角「Buddy加油站」领免费额度就能用内置 `DeepSeek-V4.1-Flash` 等模型，不强制购买海外订阅。

> [!question]- 升级 FLO.W 使用助手会丢掉记住的笔记库路径吗
> 不会。助手记住的本机笔记库路径独立保存在用户目录 `~/.flow-help/local-state.json`（技能文件夹之外），无论通过 WorkBuddy 技能市场、百度网盘还是 GitHub 升级，都不会覆盖已有设置。

> [!question]- 遇到插件暂不支持的功能或异常怎么反馈
> 在对话里直接说明想补什么功能或遇到了哪类报错，助手会整理好问题摘要，并按你手头是否有 GitHub 账号给出对应的提交入口（[GitHub Issues](https://github.com/eryidebiji/flow-core-issues) 或免登录 [飞书反馈表单](https://h9ttbgjzk5.feishu.cn/share/base/shrcnx9sXobgFGGfV3eGS4iztFg)）。
