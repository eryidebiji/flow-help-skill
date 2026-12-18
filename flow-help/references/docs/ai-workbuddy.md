---
title: WorkBuddy 教程
category: doc/ai
url: https://21obsidian.com/docs/ai-workbuddy
updated_at: 
---

# WorkBuddy 教程

> 在 WorkBuddy 技能市场搜索安装 FLO.W 使用助手，按需绑定笔记库目录并在对话框里直接调用与更新。

官网原文：https://21obsidian.com/docs/ai-workbuddy
可用小节锚点：`#find-skill`（在技能市场找到并安装助手）、`#invoke`（在对话框里调用并核对模型）、`#bind-folder`（按需绑定本地笔记库目录）、`#update`（后续更新与安全底线）

平时没接触过命令行，想在电脑软件里点几下就随时问 FLO.W 用法和排错，最省心的方式是用 WorkBuddy。

在腾讯 WorkBuddy 技能市场里可以国内直连安装「FLO.W 使用助手」，绑定笔记库目录后也能协助整理笔记。

> [!info] 安装前先看前提
> 本教程仅提供电脑端（macOS 与 Windows）操作。前往 [腾讯 WorkBuddy 官网](https://cloud.tencent.com/product/workbuddy) 下载安装并登录；新号默认免费模型偏轻量，可在左下角「Buddy加油站」领取每日免费额度再选用内置 DeepSeek 模型。

## 在技能市场找到并安装助手 {#find-skill}

打开并登录 WorkBuddy 后，按图在 SkillHub 里找到「FLO.W 使用助手」：

（配图说明：在 WorkBuddy 的 SkillHub 分组搜索并找到 FLO.W 使用助手）

> [!note] 搜不到时先核对分组
> 打开「技能」后默认停在「推荐」页签，直接在「推荐」「套件」「专家」或「连接器」里搜 `flo.w` 结果会为空，先点一下「SkillHub」就能搜到。

点击黑色「安装」（或卡片右上角 `+`），装好后点「去试试」直接进入对话（版本记录与安全扫描见 [SkillHub 公开页](https://www.skillhub.cn/skills/user_331505be/flow-help)）：

（配图说明：在 FLO.W 使用助手详情弹窗点击黑色安装按钮）

（配图说明：顶部弹出已安装提示且黑色按钮变为去试试）

## 在对话框里调用并核对模型 {#invoke}

跳回对话框后按图核对三处，内置模型优先选 `DeepSeek-V4.1-Flash` 或 `DeepSeek-V4-Pro`，权限保持「默认权限」即可，不用改成「允许完全访问」：

（配图说明：在对话框里确认已带入 FLO.W 使用助手标签、选择内置 DeepSeek 模型并保持默认权限）

在「默认权限」沙盒下，助手首次运行本地查询脚本或记入本机配置时会弹出确认提示，点击「允许」即可继续。

以后新开任务时，按图点击 `+ → 技能` 勾选「FLO.W 使用助手」，或在问题里直接带上「FLO.W」（例如「FLO.W 手机同步完看不到插件怎么排查」）；没提到 FLO.W 的日常对话不会插话：

（配图说明：新开任务时点击左下角加号再点技能再次调用助手）

## 按需绑定本地笔记库目录 {#bind-folder}

希望助手顺带排查本机配置或直接整理笔记库时，再按图绑定本地解压后的 `FLO.W Obsidian` 文件夹（选打开后能直接看到「笔记」「任务」的那一层，不要多套外层解压目录）：

（配图说明：点击输入框左下角的选择分组并选择本地文件夹）

在 macOS 上首次选中「桌面」或「文稿」里的文件夹时，系统会弹出访问授权提示，点击「允许」即可。

绑定后在带上「FLO.W 使用助手」标签的对话里直接让它整理速记、拆任务或起草周复盘，助手会自动衔接库内 10 个 Skill 执行，分工见 [库内 10 个 Skill](https://21obsidian.com/docs/ai-vault-skills)。

## 后续更新与安全底线 {#update}

有新版发布时，按图进入「已安装 → 来自市场」，卡片上会出现更新按钮，点击即可原地升级：

（配图说明：在技能页面点击右上角已安装按钮进入管理列表）

（配图说明：在已安装技能的来自市场分组找到 FLO.W 使用助手）

让 WorkBuddy 改写或批量整理笔记前，务必守住 [三条安全底线](https://21obsidian.com/docs/ai-assist#safety-rules)（先备份看清单、改笔记时保持 Obsidian 打开、严禁碰插件目录）。
