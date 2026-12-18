---
title: Notion 迁移助手
category: doc/ai
url: https://21obsidian.com/docs/ai-notion-migration
updated_at: 
---

# Notion 迁移助手

> 通过电脑端 WorkBuddy 或 Codex、Claudian、Claude Code 将 FLO.W Notion 核心数据只读迁移到 FLO.W Obsidian，无需手动导出压缩包，保留历史编辑时间、关联与原图。

官网原文：https://21obsidian.com/docs/ai-notion-migration
可用小节锚点：`#prepare`（开始前准备）、`#steps`（四步完成迁移并激活新库）、`#scope`（搬后结构变化）、`#faq`（常见疑问）

> [!danger] 仅适用于 FLO.W Notion 模板用户
> 本篇教程与「FLO.W Notion 迁移助手」**只适用于曾经购买并使用过 FLO.W Notion 模板的用户**，不适用于普通自建 Notion 页面或其他笔记软件。
>
> 如果你想把原有的本地 Obsidian 旧库迁入 FLO.W，请看 [旧库迁入](https://21obsidian.com/docs/vault-migration)；如果只想给日常使用配 AI 助手，直接看 [AI 辅助基础说明](https://21obsidian.com/docs/ai-assist)。

之前一直在 FLO.W Notion 里记录笔记、项目和信息港口，想换到 FLO.W Obsidian 又不想逐篇复制粘贴、丢掉原编辑时间和图片。

通过「FLO.W Notion 迁移助手」（支持 [SkillHub](https://www.skillhub.cn/skills/user_331505be/flow-notion-to-obsidian) 与 [GitHub](https://github.com/eryidebiji/flow-notion-to-obsidian-skill)），工具会在本机只读拉取核心数据并整理进 Obsidian，不用手动导出压缩包，原 Notion 内容丝毫不受改动。

（配图说明：FLO.W Notion 迁移助手 5 大核心模块映射与安全兜底流程）

> [!warning] 使用前必读
> - **模型影响准确度**，在 WorkBuddy 里不要用默认的免费 `Hy4 flash`，先改选内置 `DeepSeek-V4.1-Flash` 或 `DeepSeek-V4-Pro`；在 Codex、Claudian 或 Claude Code 里优先选 `Opus 5.5` 或 `Astra 6.3`，开搬前核对盘点清单
> - **用全新空白备用库且搬前先不要打开**，不要直接搬进日常在用的旧库，下载解压空白库后先留在硬盘上，等搬运完成后再统一打开
> - **严禁修改插件本体**，改写与迁移全程守住 [三条安全底线](https://21obsidian.com/docs/ai-assist#safety-rules)

## 开始前准备 {#prepare}

正式开搬前，确认下面四项准备：

- **确认 Notion 账号与网络**，支持 Notion **免费版与付费版全套餐**（只需为工作区正式成员而非访客）。中国大陆网络须提前开启可访问 Notion 的网络环境，否则登录授权与拉取会超时
- **下载全新空白备用库**，前往 [官网下载页](/download) 下载并解压最新版 FLO.W Obsidian 完整库（`1.0.40+`），建议改名为 `FLO.W Notion 迁移备用库` 方便区分。搬前不用提前用 Obsidian 打开（提前打开会生成默认配置文件，在旧版检查里可能被判为非空库，且搬完后工具会自动替你打开）
- **安装迁移技能（按手上的 AI 工具二选一）**
  - **WorkBuddy（推荐，国内直连）**，进入「专家·技能·连接器 → 顶部技能 → **SkillHub**」，搜索 `FLO.W Notion 迁移助手` 安装（操作入口见 [WorkBuddy 教程](https://21obsidian.com/docs/ai-workbuddy)）；卡片旁若带小钥匙图标，**不需要**在 WorkBuddy 里填 Notion API Key，授权走后面的浏览器登录完成
  - **Codex、Claudian、Claude Code 或 Cursor（从 GitHub 一句话安装）**，能访问 GitHub 时直接发下面这句即可装好，装完新开对话调用（也可在 [最新 Release](https://github.com/eryidebiji/flow-notion-to-obsidian-skill/releases/latest) 手动下载 `flow-notion-to-obsidian.zip` 放进技能目录）

    ```text
    帮我从 https://github.com/eryidebiji/flow-notion-to-obsidian-skill 安装最新的 flow-notion-to-obsidian 技能到你的技能目录里，安装完成后告诉我怎么调用。
    ```

- **安装官方 `ntn` 工具并登录（不懂命令行可跳过，直接让 AI 带装）**，技能内置环境预检，缺哪项 AI 会按你的系统一步步教装。习惯自己备好的用户，先装 [Node.js 18+](https://nodejs.org/)，再按系统运行对应命令并执行 `ntn login`，在浏览器里选对工作区、勾选顶层 FLO.W 页面完成授权

```bash
# Mac 安装官方 ntn
curl -fsSL https://ntn.dev | bash

# Windows（PowerShell）安装官方 ntn
winget install --exact --id Notion.ntn

# 通用 npm 备选（需 Node.js 22 及以上）
npm install --global ntn
```

## 四步完成迁移并激活新库 {#steps}

在带上「FLO.W Notion 迁移助手」的 WorkBuddy 对话框，或已装好该技能的 Codex、Claudian、Claude Code 里发送下面这句：

```text
请用 flow-notion-to-obsidian 帮我把 FLO.W Notion 迁移到 FLO.W Obsidian
```

1. **放行本机安全沙箱弹窗**，在默认安全沙箱下，脚本检查环境或读取本地目录时会弹出权限确认，核对动作正常后点「允许」即可
2. **确认搬前边界并选任务范围**，AI 会依次弹出 6 张搬前确认卡，随后选择任务范围（默认只搬未完成，也可选近 3 个月或全部；想分步验收时可以直接说「先试搬 5 篇」）
3. **发给 AI 空白库路径和 Notion「核心数据」链接**
   - **空白库文件夹**，把解压好的 `FLO.W Notion 迁移备用库` 直接拖进对话框（或复制文件夹路径），**不要发 `.zip` 压缩包**
   - **Notion 链接**，老版模板可能叫「数据核心」，按图拷贝链接发给 AI，**不要在分享弹窗里误点「公开发布」**
   - 等 AI 只读盘点完，核对数量与范围清单后再确认开搬

   （配图说明：在 Notion 左侧展开 FLO.W 找到核心数据页面点击右侧三点并选择拷贝链接）

4. **等待完成并在 Obsidian 激活新库**，后台约 5 到 15 分钟完成搬运，终检全绿会自动打开新库（若有红灯项会先停下提示补搬，不会自动开库）。首次打开时点「信任仓库作者并启用插件」并登录激活 FLO.W Core，验完满意后再转成主力库或开启多端同步

## 搬后结构变化 {#scope}

具体搬入与保留在 Notion 里的模块见文章开头流程图，搬入后需要留意两处自动结构合并，**二级领域会转为专题项目**，**来源、书单与摘录会合并写入对应信息港口笔记的属性与正文**。

## 常见疑问 {#faq}

> [!question]- 误发了正在用的旧库，或者提前打开过空白库会怎样
> 环境检查会先拦停并给出二次确认，避免把新旧笔记混在一起。如果用的是旧版迁移技能且提前打开过空白库，重新解压一份全新空白文件夹且不要先打开，把新路径发给 AI 即可。

> [!question]- 搬运中途断网、电脑休眠或有几篇和几张图片失败怎么办
> 已搬完的笔记和图片都保存在本地硬盘里，恢复网络后在原对话让 AI 继续即可断点续跑，也能单独补搬失败篇目或补图；外站防盗链图片会自动跳过并在正文留提示，网络持续波动时可让 AI 改用兼容模式继续。

> [!question]- 搬完不满意想重来，或者清理缓存后还能撤回吗
> 验收期间不满意可以直接让 AI「一键全部撤回」。请等彻底验完再让 AI 清理隐藏缓存，一旦清理缓存，后续将无法再一键撤回或增量补图。

> [!question]- 先只搬了未完成任务，之后还能补搬历史任务吗
> 可以。在对话里告诉 AI 补搬近 3 个月或全部历史任务即可，工具会跳过已搬内容只补增量，不会重复创建文件。

> [!question]- 迁移报错或终检出现红黄灯，怎么反馈排查
> 直接在对话里让 AI 整理脱敏反馈摘要，助手会自动剔除笔记标题、正文、链接与本机路径，展示给你确认后再提交。有 GitHub 账号可发到 [官方反馈仓](https://github.com/eryidebiji/flow-core-issues)，没有 GitHub 可直接填写 [免登录飞书反馈表单](https://h9ttbgjzk5.feishu.cn/share/base/shrcn8nGhIy6nWVRHPxQq8dheuf)。
