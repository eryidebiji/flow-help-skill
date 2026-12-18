---
title: Claudian 教程
category: doc/ai
url: https://21obsidian.com/docs/ai-claudian
updated_at: 
---

# Claudian 教程

> 在 Obsidian 社区插件市场安装 Claudian，启用本地引擎并装入完整的 FLO.W 使用助手，直接在笔记库侧边栏对话。

官网原文：https://21obsidian.com/docs/ai-claudian
可用小节锚点：`#open-market`（安装 Claudian 并改为简体中文）、`#enable-model`（启用引擎并勾选模型）、`#install-skill`（装入完整的 FLO.W 使用助手）、`#invoke`（在侧边栏调用并收紧写入权限）、`#auto-read-rules`（进阶，新对话默认遵循助手规则）、`#notes`（后续更新与安全底线）

记笔记时遇到属性拿不准或想随手整理当前页面，每次离开 Obsidian 再把路径粘进别的软件里很容易打断思路。

安装社区插件 Claudian 后，就能把 AI 对话框直接嵌进 Obsidian 侧边栏，一边看笔记一边调用完整的「FLO.W 使用助手」。

> [!info] 安装前先看前提
> 本教程面向电脑端 Obsidian（要求 `v1.14.4+`）。Claudian 本身不自带模型账号，本机须先装好并登录至少一个本地 CLI 引擎（如 Codex CLI 或 Claude Code CLI）；没接触过命令行更推荐直接用 [WorkBuddy 教程](https://21obsidian.com/docs/ai-workbuddy)。

## 安装 Claudian 并改为简体中文 {#open-market}

先打开 Obsidian 设置进入社区插件市场（若「安全模式」右侧显示的是受限状态，先点「退出受限模式」；市场拉取自 GitHub，一直转圈请先检查网络）：

（配图说明：点击 Obsidian 左下角齿轮打开设置）

（配图说明：打开 Obsidian 设置里的第三方插件并点击浏览）

搜索 `Claudian` 安装并启用，认准 `Yishen Tu` 发布的正版，避开旁边的 `Claudian Plus`、`Oh My Claudian` 或 `Claudian Mobile`：

（配图说明：在社区插件市场搜索 Claudian 并认准 Yishen Tu 发布的版本点击安装）

（配图说明：安装完成后点击启用按钮激活 Claudian）

首次启用后插件界面默认为英文，回到设置窗口改成简体中文：

（配图说明：在 Claudian 英文设置的 General 页签把 Language 改为简体中文）

## 启用引擎并勾选模型 {#enable-model}

刚装好打开侧边栏若提示「模型不可用」，按图启用本机引擎并勾选至少一个主力模型（优先选 `Opus 5.5` 或 `Astra 6.3`，避开偏弱的轻量模型）：

（配图说明：在 Claudian 设置的提供商页签启用引擎并刷新勾选模型）

## 装入完整的 FLO.W 使用助手 {#install-skill}

按你手头的条件选一种方式装好助手即可：

- **已在 Codex 或 Claude Code 全局装过**，不用重复装，直接看下一节调用（设置里的「技能」页签只显示当前库内目录，全局安装后这里为空属于正常现象）
- **能访问 GitHub**，打开右侧 Claudian 侧边栏发下面这句即可安装，弹出「需要授权」时点「允许一次」；用 Claude Code 引擎时若没立刻刷出命令，新开一轮对话或重启一次 Obsidian 即可

```text
帮我从 https://github.com/eryidebiji/flow-help-skill 安装最新的 flow-help 技能到你的技能目录里，安装完成后告诉我怎么调用。
```

- **不便访问 GitHub**，从 [百度网盘永久分享目录](https://pan.baidu.com/s/1otdV_2tuGW8BeYCyQk2tpA?pwd=flow)（提取码 `flow`，进入「`最新 → FLO.W 使用助手 vX.Y.Z`」）下载 `flow-help.zip`，在侧边栏直接让 Claudian 解压装进技能目录

> [!warning] 多设备同步用户不要点击「技能 → 同步」
> 设置里的「技能 → 同步」会在不同引擎目录间创建系统软链接并重写技能元数据，使用云盘、WebDAV 或 Git 多端同步笔记库时点击容易导致同步冲突或文件损坏，直接跳过即可。

## 在侧边栏调用并收紧写入权限 {#invoke}

关闭设置窗口回到笔记库，按图展开侧边栏并唤醒助手（使用 Codex 引擎时也可输入 `$flow-help`）：

（配图说明：点击左侧 Claudian 图标并在右侧输入框输入 /flow-help 调用并选择 Manual）

> [!warning] 留意默认权限不会在改笔记前弹窗拦截
> 新装默认状态下，Claude Code 处于 `Auto`，Codex 处于「代我批准（`Approve for me`）＋工作区可写」，两者改写文件前默认都不会停下来问你。希望每次写入都经你确认时，Claude Code 在右下角选 **`Manual`**；Codex 先改为「请求批准（`Ask for approval`）」，需要彻底防误写时再到「提供商 → Codex → 安全 → 沙盒」选「只读」。

整理速记、建任务或起草复盘时助手会自动衔接库内 10 个 Skill，分工见 [库内 10 个 Skill](https://21obsidian.com/docs/ai-vault-skills)。

## 进阶，新对话默认遵循助手规则 {#auto-read-rules}

不想每次新开对话都手输 `/flow-help`，按图在「自定义系统提示词」里粘贴下面这一句即可，笔记库根目录保持零改动：

（配图说明：在 Claudian 通用设置的自定义系统提示词里填写助手总指引）

```text
处理本 FLO.W 笔记库的使用咨询、排错或整理笔记时，一律遵循已安装的 FLO.W 使用助手（flow-help）规则；涉及读写、整理、复盘或排查库内笔记时，自动先读取 工具/插件/AI/skills/flow-router/SKILL.md。
```

这条配置存在 `.claudian/claudian-settings.json` 里；如果多端同步方案不同步隐藏目录，在另一台电脑重新粘贴一次即可。

## 后续更新与安全底线 {#notes}

需要更新时，能访问 GitHub 且本机装有 Python 3 的电脑直接在侧边栏发「帮我检查 FLO.W 使用助手有没有更新」按提示确认即可；不便访问 GitHub 时回 [百度网盘永久分享目录](https://pan.baidu.com/s/1otdV_2tuGW8BeYCyQk2tpA?pwd=flow)（提取码 `flow`）下载新版让 Claudian 替换。

日常改写笔记前，务必守住 [三条安全底线](https://21obsidian.com/docs/ai-assist#safety-rules)。
