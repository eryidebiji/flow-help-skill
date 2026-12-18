# FLO.W 使用助手（`/flow-help`）

适用于 **WorkBuddy**、**Claude Code**、**Codex** 与 **Cursor** 的 [FLO.W Obsidian](https://21obsidian.com) 官方 AI 使用助手 Skill（当前为 `v0.0.5` 公测版）。

内置 55 篇官方中文使用手册（含 AI 辅助全套实拍教程与 49 条高频 FAQ）、25 篇场景实战博客（750 个精准章节锚点）、111 个 FLO.W Core 历史版本记录、60 条精选社区历史讨论、10 套多端同步方案筛选器与本地只读体检工具，用短平快、一步一确认的方式陪你上手与排错。

> [!WARNING]
> **使用前必读（模型能力提醒与插件安全底线）**
>
> - **回答质量受模型影响**：受限于不同 AI 模型的理解与推理能力，本助手的回答准确度会随所选模型有所波动；遇到拿不准或无法确认的操作步骤，请先核对 [官方文档](https://21obsidian.com/docs) 或发截图复查，不要盲目修改笔记库配置
> - **绝对底线（严禁修改插件本体）**：任何情况下都不要让 AI 或手动修改 `.obsidian/plugins/flow-core/` 下的任何插件本体代码或配置文件；凡涉及插件本体的自行修改，均无法获得官方与社群售后支持，出现无法修复的问题只能重置插件回原版
> - **推荐模型档位**：优先使用 **Opus 5.5**、**Astra 6.3**（国内或开源模型建议选择 **DeepSeek-V4.1-Flash** 或 **DeepSeek-V4-Pro**），避免因模型能力不足漏看规则或编造菜单入口

---

## 一、怎么安装

### 方式 A：WorkBuddy 技能市场一键安装（推荐，国内直连、支持一键更新）

1. 打开 **WorkBuddy**，进入左侧「专家·技能·连接器」→ 顶部「技能」→ 下方子页签「SkillHub」
2. 搜索 **`FLO.W 使用助手`**（或 `flow-help`），点击「安装」即可生效
3. 也可以先在 [SkillHub 公开页](https://www.skillhub.cn/skills/user_331505be/flow-help) 查看版本说明与双引擎安全扫描报告

### 方式 B：下载 GitHub 压缩包安装（适合 Claude Code / Codex / Cursor 或手动导入）

1. 前往右侧 **[Releases 页面](https://github.com/eryidebiji/flow-help-skill/releases/latest)**，下载最新版的 **`flow-help.zip`**
2. 解压后，将里面的 `flow-help` 文件夹放进对应 AI 工具的技能目录（或直接导入压缩包）
   - **WorkBuddy**：`~/.workbuddy/skills/flow-help`（Windows：`%USERPROFILE%\.workbuddy\skills\flow-help`）
   - **Claude Code**：`~/.claude/skills/flow-help`
   - **Codex / 通用**：`~/.agents/skills/flow-help`
3. 新开一个对话即可生效

### 方式 C：通过 Git 获取

```bash
git clone https://github.com/eryidebiji/flow-help-skill.git
```

然后将仓库内的 `flow-help` 文件夹复制到所用 AI 工具对应的 `skills/` 目录。

---

## 二、怎么使用（重要提示）

为了不打扰你平时处理写邮件、写周报、办公等其他事务，本助手采用**主动唤醒**机制。

- 提问时直接输入 **`/flow-help`**，或在问题里明确带上 **`FLO.W`**（比如「FLO.W 下载好了怎么打开？」「手机同步完看不到 FLO.W Core 插件怎么办？」「FLO.W 在 Mac 和 iPhone 之间选哪种同步合适？」）
- 未明确提及 FLO.W 的日常通用提问，本助手不会自动抢答

---

## 三、怎么更新资料包

官方文档与排错补丁会随版本迭代持续同步，更新方式按安装来源区分。

- **WorkBuddy 市场安装**：打开左侧「专家·技能·连接器」→ 顶部「技能」→ 右上角「已安装」，找到「FLO.W 使用助手」点击「更新」即可一键升级
- **GitHub 手动安装**：直接在对话里说一句「帮我检查 FLO.W 使用助手有没有更新」，确认后脚本会自动校验压缩包完整性（SHA-256）并完成替换
- 你本机记住的笔记库路径存放在技能目录之外（`~/.flow-help/local-state.json`），无论走哪种方式升级都不会丢失

---

## 四、功能边界与安全承诺

- **本地只读体检**：默认先看你发的截图；仅在单靠对话与截图查不出原因时，才对你的笔记库执行严格只读检查，绝不修改任何笔记与配置，也绝不上传笔记正文或个人路径
- **严禁触碰插件本体**：一刀切禁止 AI 读取、修改或输出补丁脚本改动 `.obsidian/plugins/flow-core/` 下的任何文件；凡自行改动插件本体，均无法获得官方与社群售后支持，遇无法修复的问题只能重置回原版
- **写库规范与克制提醒**：当你要求向笔记库新建或写入内容时，助手会先读取你库内 `工具/插件/AI/AGENTS.md` 的真实规范，不凭空猜目录和属性；遇到整篇 AI 扩写或批量灌水，会先提醒尽量只保留经你思考的必要要点，写入前列出文件、目录与属性清单等你确认
- **零环境依赖降级**：电脑未安装 Python 时自动静默降级为阅读精简参考表与看图排查，绝不弹出命令行报错

---

## 五、功能建议与缺陷反馈

如果在排错后确认属于插件暂不支持的功能、明确缺陷或机制体验问题，助手会先帮你整理并自动脱敏草稿，确认后再通过以下任一通道提交评估。

- **有 GitHub 账号**：前往官方反馈仓库 [eryidebiji/flow-core-issues](https://github.com/eryidebiji/flow-core-issues/issues)（先搜索已有讨论，同类直接点赞补充）
- **没有 GitHub 账号**：填写免登录 [飞书反馈表单](https://h9ttbgjzk5.feishu.cn/share/base/shrcnx9sXobgFGGfV3eGS4iztFg)

账号登录、订单激活、老用户优惠与退款等售后事项，请访问 [21obsidian.com](https://21obsidian.com) 或联系原购买渠道店铺客服。
