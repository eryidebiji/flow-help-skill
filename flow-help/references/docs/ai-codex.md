---
title: Codex 教程
category: doc/ai
url: https://21obsidian.com/docs/ai-codex
updated_at: 
---

# Codex 教程

> 用 Codex 打开 FLO.W Obsidian 文件夹的真实影响，以及一句话安装、调用与更新 FLO.W 使用助手的完整步骤。

官网原文：https://21obsidian.com/docs/ai-codex
可用小节锚点：`#open-folder`（用 Codex 打开 FLO.W 笔记库）、`#impact`（打开并信任后的实际影响）、`#install-skill`（一句话安装并调用 FLO.W 使用助手）、`#update`（后续更新）

平时已经在电脑上用 OpenAI Codex，每次问 FLO.W 问题还得手动复制路径和笔记内容，来回切换很绕。

直接在 Codex 里打开 `FLO.W Obsidian` 文件夹并装上「FLO.W 使用助手」，问手册、排错和整理库内笔记都能一站完成。

## 用 Codex 打开 FLO.W 笔记库 {#open-folder}

点击顶部菜单「文件 → 打开文件夹…」（`File → Open Folder…`，快捷键 `Cmd + O` / `Ctrl + O`）选中本地的 `FLO.W Obsidian` 文件夹；用命令行版 Codex CLI 时，直接在该目录运行 `codex` 即可。

> [!note] 选中正确的文件夹层级
> 选打开后能直接看到「笔记」「任务」「项目」的那一层 `FLO.W Obsidian` 文件夹，不要多套一层外层解压目录。

首次打开按图点击信任，再核对顶部工作目录与左下角权限档位：

（配图说明：首次用 Codex 打开 FLO.W Obsidian 时点击信任文件夹）

（配图说明：确认 Codex 工作目录已显示为 FLO.W Obsidian 并留意左下角权限档位）

> [!warning] 留意权限档位的真实边界
> 即使停留在默认的「请求批准（`Ask for approval`）」，Codex 改写当前已打开的 `FLO.W Obsidian` 目录里的文件时，**依然不会逐次弹窗拦截**（它主要在访问目录外文件或联网时才会弹窗询问）。
>
> 大批量整理前务必先 [备份笔记库](https://21obsidian.com/docs/vault-backup)；通过 `$flow-help` 整理时助手会先列改动清单，直接让 Codex 改文件时记得在句尾加上「动笔前先列出准备改动的文件和属性清单给我确认」。

## 打开并信任后的实际影响 {#impact}

- **不会改动旧笔记或写入隐藏文件**，仅仅打开并点击信任不会改动、删除或重排任何文件，也不会往库里写入 `.codex/` 或 `.git/`，只有下达修改指令时才会动手
- **改笔记时保持 Obsidian 打开**，Codex 只负责改写 Markdown 文本，真正触发 FLO.W Core 自动路由、把文件挪到对应文件夹的是运行中的 Obsidian；关着 Obsidian 时文件会暂留原位，下次开库再归位
- **严禁触碰插件目录**，改写库内文件前守住 [三条安全底线](https://21obsidian.com/docs/ai-assist#safety-rules)

## 一句话安装并调用 FLO.W 使用助手 {#install-skill}

把下面这句提示词发进对话框，Codex 会直接从 GitHub 安装最新版技能：

```text
帮我安装这个 FLO.W 使用助手技能：https://github.com/eryidebiji/flow-help-skill/tree/main/flow-help
```

（配图说明：在 Codex 对话框里粘贴安装提示词并点击发送）

安装过程中通常会弹出两次沙盒授权提示（一次请求联网，一次请求写入库外目录 `~/.codex/skills/flow-help`），核对目标无误后点击允许即可。

装好后先**新开一轮对话**（`Cmd + N` / `Ctrl + N`；CLI 版退出重开），按图输入 `$flow-help` 唤醒；提问里直接带上「FLO.W」也能触发，没提到 FLO.W 的日常任务不会受干扰：

（配图说明：在 Codex 输入框输入 $flow-help 并选中弹出的 Flow Help 技能）

整理速记、拆任务或起草周复盘时直接用 `$flow-help` 提出需求即可，助手会自动衔接库内 10 个 Skill 执行，分工见 [库内 10 个 Skill](https://21obsidian.com/docs/ai-vault-skills)。

## 后续更新 {#update}

需要更新时（本机须装有 Python 3），在对话里发一句「帮我检查 FLO.W 使用助手有没有更新」，在沙盒弹窗请求联网或替换目录时点允许即可。日常优先选 `Astra 6.3` 等第一梯队模型，拿不准的步骤以官方文档为准。
