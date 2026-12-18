# FLO.W 使用助手 · 问题快速查证路由地图

> **查证铁律（预算内精准直达，绝不盲扫与整读大文件）**：
> 1. **截图优先，按需再查本地库**：截图已带清晰 FLO.W 元素且能定因时**严禁跑体检脚本**；只有单靠截图与对话无法定因、必须核对本机真实配置或目标文件时，才运行 `scripts/inspect_vault.py [--vault-name "<库名>"] [--file "<相对路径>"]`（macOS/Linux 用 `python3`，Windows 优先 `py -3` 或 `python`；无 Python 静默跳过）。
> 2. **高频先直取预设**：优先打开 `references/faq-presets.md`（26 道 ≤120 字标准短答）或 `references/core-mechanics.md`（现行底层机制）；涉及 Obsidian 原生菜单与 Base 语法查 `references/obsidian-native-guide.md`；需要红灯/错位分流查 `references/insight-map.md`。
> 3. **按需只翻 1 篇原文**：只有需要具体操作细节时，才打开下表指向的 1 篇 `references/docs/*.md` 或 `references/blog/*.md`；查链接只对 `catalog.md`、`feishu-topics.md` 用定向 `Grep`，**严禁整文件读取**。
> 4. **新旧口径覆盖优先级**：当 `references/docs/*.md` 中尚未同步的旧段落与 `references/faq-patches.md`（第 0 节）、`references/core-mechanics.md` 或 `references/core-updates.md` 冲突时，**后三者严格胜出**。

| 用户口语问法 / 真实症状 | 第一优先（短答 / 机制 / 按需脚本） | 深入原文（按需只读 1 篇） |
| --- | --- | --- |
| **选同步工具**（Mac/Win/iPhone/Android/NAS 怎么选、免费还是付费） | `references/sync-advisor.md` ＋ `scripts/sync_advisor.py` | `references/docs/sync-choose.md` |
| **同步后缺插件 / 设置重置 / 冲突副本 / 手机开关弹回 / Win+iCloud** | `faq-presets.md`（`P0-01`/`P1-09`）＋ `faq-patches.md`（按需 `inspect_vault.py`） | `references/docs/sync-settings.md` |
| **下载打不开 / 左侧无「FLO.W 系统」/ 拖进旧库 / 重置干净库 / 格式化** | `faq-presets.md`（`P0-02`）＋ `insight-map.md`（按需 `inspect_vault.py`） | `references/docs/getting-started.md` |
| **改中文会失效吗 / 哪些能改不能改 / 笔记类型子夹锁 / `.base` 改名** | `core-mechanics.md`（第 1–2 节）＋ `faq-presets.md`（`P0-09`） | `references/docs/customization-boundaries.md` |
| **改状态自动跳回 / 卡 5 秒报错 / 自动路由不归位 / 自定义模板失效** | `core-mechanics.md`（第 5 节）＋ `faq-presets.md`（`P0-09`）（按需 `inspect_vault.py --file`） | `references/docs/auto-routing.md` |
| **1.0.38+ 待办去哪了 / 行动页排期闸门 / 标题前缀 / 左侧栏消失 / 0 剪藏 1 未设置** | `core-mechanics.md`（第 3、6 节）＋ `faq-presets.md`（`P0-04`）（按需 `inspect_vault.py`） | `references/docs/faq.md` |
| **日程日历看不到任务 / `Calendar Bases` 未知视图 / 循环重复任务** | `core-mechanics.md`（第 4 节）＋ `faq-presets.md`（`P1-06`）（按需 `inspect_vault.py --file`） | `references/docs/faq.md`（`#calendar-task-missing`） |
| **关联下拉找不到新项 / 删掉示例残留 / 单向关联另一边为空 / 内链变全路径** | `faq-presets.md`（`P0-03`）＋ `faq-patches.md`（第 11、17 节） | `references/docs/relation-resolution.md` |
| **无二级领域 / 领域 4 关联页缺失修复 / 专题笔记 MOC** | `faq-presets.md`（`P0-06`）＋ `faq-patches.md`（第 3 节） | `references/docs/sub-items.md` |
| **速记与周期笔记模板修改 / 日笔记改 Exp 日历失联 / Day Planner 联动日笔记** | `faq-presets.md`（`P0-05`）＋ `faq-patches.md`（第 5 节） | `references/docs/create-template.md` |
| **公众号剪藏存本地图 / 本地 MD·flomo·Zotero 导入「信息」/ 附件放哪 / Excel 搜不到** | `faq-presets.md`（`P0-07`）＋ `core-mechanics.md`（第 6 节）（按需 `inspect_vault.py`） | `references/docs/info-clipping.md` / `attachment-management.md` |
| **六类笔记区分 / Ref vs Info / 任务与项目取舍 / 经验沉淀为 0 / 孤岛笔记定义** | `faq-presets.md`（`P0-08`）＋ `faq-patches.md`（第 7 节） | `references/docs/note-management.md` / `task-or-project.md` |
| **番茄钟没弹窗 / 提示音散落左侧栏 / 打卡补打 / 收藏分组 / 倒数纪念与农历** | `faq-presets.md`（`P2-04`/`P2-05`）＋ `core-mechanics.md`（第 6 节） | `references/docs/focus-timer.md` / `daily-check-in.md` |
| **插件冲突 / 报表太窄 / 页面铺满 / 字号缩放 / 三文件救急 / 诊断编号** | `faq-presets.md`（`P0-10`）＋ `faq-patches.md`（第 6 节）（按需 `inspect_vault.py`） | `references/docs/plugin-compatibility.md` |
| **U 盘 exFAT / NAS SMB 报错 / Windows 开机启动慢** | `faq-presets.md`（`P0-11`）＋ `faq-patches.md`（第 18 节）（按需 `inspect_vault.py`） | `references/docs/vault-location.md` |
| **Base 视图筛选/写公式 / 官方看板 `FLO.W Kanban` / 报表提示视图已丢失** | `references/obsidian-native-guide.md`（一节）＋ `faq-presets.md`（`P0-04`/`P1-05`） | `references/docs/view-organization.md` |
| **旧库搬家 / 旧库快速切换降权 / FLO.W Notion 迁移助手（仅限 FLO.W Notion 模板用户）** | `insight-map.md`（四、五节）＋ `faq-presets.md`（`P1-04`） | `references/docs/ai-notion-migration.md` / `vault-migration.md` |
| **AI 协作（WorkBuddy / Claudian / Codex / 库内 10 个 Skill / `AGENTS.md`）** | `faq-presets.md`（`P1-02`）＋ `faq-patches.md`（第 4 节） | `references/docs/ai-assist.md` / `ai-workbuddy.md` / `ai-claudian.md` / `ai-codex.md` / `ai-vault-skills.md` |
| **内网断网离线激活 / 同机跨库共享离线凭证 / 导入本地 `.zip` 更新 / 解压失败** | `faq-presets.md`（`P1-10`）＋ `faq-patches.md`（第 0 节） | `references/docs/offline-activation.md` |
| **手机升级 Core / 找不到右侧栏 / 边缘左滑误返 / 启动进速记 / 兼容版本（`1.14.4+`）** | `faq-presets.md`（`P1-08`）＋ `faq-patches.md`（第 0、16 节） | `references/docs/plugin-update.md` |
| **收费买断 / 7 天退款与离线例外 / 3 台名额解绑 / 家人共用隔离 / 验证码忘密码 / 小店开通与加群** | `faq-presets.md`（`P1-03`、`P2-01`~`P2-05`）＋ `faq-patches.md`（第 0、19 节） | `references/docs/before-purchase.md` |
| **繁體中文使用 / 英文系統與介面 / 資料夾屬性改繁體或英文會失效嗎 / 海外 Discord** | `insight-map.md`（七节）＋ `core-mechanics.md` | `references/docs/traditional-chinese.md` |
| **哪个版本加了某功能 / 更新后界面哪里变了 / 某旧 Bug 修复了吗** | `references/core-updates.md`（官网 `/core-updates` 版本历史摘要） | `references/faq-patches.md` |
| **Obsidian 原生设置入口 / 页面铺满 / CSS 样式代码片段 / 查找官方手册** | `references/obsidian-native-guide.md`（三、五节，含 `help.obsidian.md/zh` 兜底索引） | `references/core-mechanics.md` |
| **新功能建议 / 排除配置后的明确 Bug / 机制卡手反馈（发 Issue 或填飞书表单）** | `scripts/submit_issue.py`（先排错→查重→脱敏预览→确认后发） | `SKILL.md`（第四节第 5 条） |

## 二、场景案例长文 · 25 个实操章节直达索引

当用户问「日常工作怎么用」「怎么记会议/写周报/追多轮修改」「怎么做自媒体选题到复盘」时，直接读取对应博客并附带精确的 `#章节` 链接：

### A. 《用 FLO.W Obsidian 管理日常工作》（`references/blog/flow-obsidian-daily-work.md`）
- 刚拿到库不知道从哪下手 → `https://21obsidian.com/blog/flow-obsidian-daily-work#先从三步开始`
- 任务、项目、笔记、领域各自怎么分工 → `https://21obsidian.com/blog/flow-obsidian-daily-work#需求与模块分工`
- 平时怎么随手记下零碎事 → `https://21obsidian.com/blog/flow-obsidian-daily-work#先把事情记下来`
- 每天早上怎么安排一天的任务 → `https://21obsidian.com/blog/flow-obsidian-daily-work#安排一天的任务`
- 需求反复改、多轮修改的任务怎么管 → `https://21obsidian.com/blog/flow-obsidian-daily-work#面对多轮修改的事`
- 卡在别人那、需要等待反馈的事怎么跟进 → `https://21obsidian.com/blog/flow-obsidian-daily-work#跟进需要等待的事`
- 怎么写会议记录并拆出会后待办 → `https://21obsidian.com/blog/flow-obsidian-daily-work#会议记录与会后任务`
- 怎么沉淀固定流程模板与常用参考资料 → `https://21obsidian.com/blog/flow-obsidian-daily-work#流程模板与常用资料`
- 什么时候该把长期工作建成项目 → `https://21obsidian.com/blog/flow-obsidian-daily-work#周期长的工作建为项目`
- 踩坑与学到的经验怎么留下来 → `https://21obsidian.com/blog/flow-obsidian-daily-work#把学到的经验留下来`
- 日报和周报模板怎么配 → `https://21obsidian.com/blog/flow-obsidian-daily-work#日报和周报的模板`
- 怎么快速汇总周报与半年述职材料 → `https://21obsidian.com/blog/flow-obsidian-daily-work#汇总周报与半年述职`
- 什么时候再建领域、怎么管多个方向 → `https://21obsidian.com/blog/flow-obsidian-daily-work#事情多了再建领域`

### B. 《用 FLO.W Obsidian 经营自媒体》（`references/blog/flow-obsidian-creator-workflow.md`）
- 自媒体新手最小起步路径 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#新手的最小路径`
- 自媒体场景下的模块分工 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#需求与模块分工`
- 一条内容从灵感、选题到发布的完整流转 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#一条内容的诞生`
- 商单沟通、剪辑琐事等零碎杂事怎么记 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#记录零碎杂事`
- 随手记下灵感怎么转化成选题 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#随手记下想法并转化`
- 单期内容清单与多期系列项目怎么区分 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#单期清单与系列项目`
- 怎么建领域并按 B 站/小红书/公众号等平台查看 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#建立领域并分平台查看`
- 怎么回看所有已发过的内容 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#查看发过的内容`
- 自媒体常用参考资料放哪里 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#常用参考资料`
- 怎么用 Base 表格统计阅读/播放数据 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#用表格统计数据`
- 怎么记录踩过的坑与复盘经验 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#记录踩过的坑`
- 每天、每周、每期内容的固定节奏 → `https://21obsidian.com/blog/flow-obsidian-creator-workflow#每天每周与每期的节奏`

## 三、链接与社群讨论校验铁律

- 官网文档与博客链接、小节锚点**只允许**从本页第四节、`references/catalog.md`（仅 `Grep` 定向搜，严禁整文件读）或刚读过的正文头部引用，严禁猜测或拼接。
- 飞书交流群历史讨论链接**只允许**从 `references/feishu-topics.md`（仅 `Grep` 定向搜）选取高度贴切的 **最多 1 条**，绝不凑数、绝不编造 `open_thread_id`。

## 四、按题型默认附带的高效参考链接（常用链接速查表）

> **全轮次必附两条硬律（状态 1 刹车追问与状态 2 均不得省略）**：
> 1. **所有同步相关问题** → 必附 `https://21obsidian.com/sync`（自主筛选）＋ `https://21obsidian.com/sync-check`（问题自助排查，Docs 同步说明第 5 项）。
> 2. **所有 AI 相关问题** → 必附 `https://21obsidian.com/docs/ai-assist`。
> 3. **涉及第三方社区插件的问题** → 必附 1 句防幻觉提示（提醒 AI 提到的选项名或模块可能随版本变动有误差，请以插件实际界面为准）。

### A. 官网 9 个互动工具与业务直达页（对号入座直接给）
| 题型 / 用户诉求 | 默认直达链接 | 使用说明 |
| --- | --- | --- |
| **买前体验 / 问有没有试用版** | `https://21obsidian.com/sim` | 实机交互模拟器（搭配说明：无独立试用安装包，买后 7 天内可退，离线激活订单除外） |
| **多端同步方案怎么选** | `https://21obsidian.com/sync` | 交互式同步方案筛选器（跑完 `sync_advisor.py` 给首选方案后附此页） |
| **同步出异常 / 缺插件 / 冲突排查** | `https://21obsidian.com/sync-check` | 同步异常自助排查页（同步翻车时附此页或 `#obsidian-sync-switches`） |
| **Notion 用户迁移 / 两版对比** | `https://21obsidian.com/notion-to-obsidian` | Notion 转 Obsidian 专题页（配 `https://21obsidian.com/blog/notion-vs-obsidian`） |
| **老用户优惠（买过 Notion 版）** | `https://21obsidian.com/pricing#old-user-help` | 优惠领取说明直达 |
| **3 台电脑名额解绑** | `https://21obsidian.com/account/devices` | 设备管理解绑后台（离线激活设备禁自助解绑，需人工核实） |
| **验证码注册想设密码 / 忘记密码** | `https://21obsidian.com/auth/forgot-password` | 重设/首次设置密码直达页 |
| **查历史更新与版本功能变化** | `https://21obsidian.com/core-updates` | FLO.W Core 完整公开版本记录 |
| **问退款规则与细则** | `https://21obsidian.com/refund` | 退款政策专页（配 `https://21obsidian.com/docs/before-purchase#refund`） |

### B. 官网嵌入的 6 集 B 站官方视频教程 + 全集入口（适合看图/看视频比看文字更快的问题）
| 题型 / 场景 | B 站直达链接 | 为什么发这条 |
| --- | --- | --- |
| **找全套视频教程 / 刚入门想系统看** | `https://space.bilibili.com/130772828/lists/9028625?type=season` | 官方 B 站 FLO.W Obsidian 合集总入口 |
| **新手 10 分钟看懂全流转（最推荐先看）** | `https://www.bilibili.com/video/BV1CobH6yEmU` | 新手入门 01：10 分钟跑通常用功能与操作流程 |
| **刚下载好不会解压打开与登录激活** | `https://www.bilibili.com/video/BV1KSWu6PELT` | 教程 01：打开笔记库与激活插件 |
| **全苹果用 iCloud 同步到 iPhone** | `https://www.bilibili.com/video/BV1gkW362EBc` | 教程 02：iCloud 同步全流程实拍 |
| **纠结平铺结构、自定义分区与文件夹红线** | `https://www.bilibili.com/video/BV1pMWj6LE5s` | 教程 03：认识文件目录与自定义分区 |
| **想新增中文分类、理解自动路由规则** | `https://www.bilibili.com/video/BV1TKWR6cEfe` | 教程 04：自动路由与添加自定义规则 |
| **纠结 6 类笔记怎么分、专题笔记怎么多层组织** | `https://www.bilibili.com/video/BV13DymzSEHK` | 教程 05：专题笔记与笔记分类（`06:29` 处专讲 6 类笔记） |

### C. 高频题型默认精准 Docs / Blog 锚点（优先发带 `#anchor` 的直达链接）
| 高频题型 | 首选精准链接 | 补充强链接（二选一，总计 ≤2 条） |
| --- | --- | --- |
| **AI 协作 / WorkBuddy·Claudian·Codex·库内 Skill（#1 高频，全轮必附）** | `https://21obsidian.com/docs/ai-assist` | `https://21obsidian.com/docs/ai-workbuddy` / `ai-claudian` / `ai-codex` / `ai-vault-skills` |
| **FLO.W Notion 迁移到 Obsidian（仅限 FLO.W Notion 模板用户）** | `https://21obsidian.com/docs/ai-notion-migration` | `https://21obsidian.com/docs/faq#notion-migration` |
| **信息剪藏 / 手机微信剪藏 / 外部工具导入** | `https://21obsidian.com/docs/info-clipping#what-is-info` | `https://21obsidian.com/blog/obsidian-iphone-share-clipping` |
| **电脑与手机更新插件** | `https://21obsidian.com/docs/plugin-update#mobile` | `https://21obsidian.com/docs/plugin-update` |
| **为什么平铺、不做多级领域、不建附件子文件夹** | `https://21obsidian.com/blog/flow-obsidian-devlog-03#order-in-finite-space` | `https://21obsidian.com/docs/attachment-management` |
| **旧库渐进搬家三阶段** | `https://21obsidian.com/docs/vault-migration` | `https://21obsidian.com/docs/file-directory#section-vs-folder` |
| **关联机制 / 边建边联 / 插入关联 Base 表 / 下拉找不到** | `https://21obsidian.com/docs/relation-resolution#link-while-creating` | `https://21obsidian.com/docs/relation-resolution#insert-related-base` |
| **专题笔记 MOC 与多层级组织** | `https://21obsidian.com/docs/create-topic-note` | `https://www.bilibili.com/video/BV13DymzSEHK` |
| **手机同步完整流程 / iCloud / RS+OneDrive** | `https://21obsidian.com/docs/core-sync` | `https://21obsidian.com/blog/obsidian-onedrive-sync` 或 `https://21obsidian.com/docs/sync-settings#icloud` |
| **新增自动路由规则 / 状态与 6 类笔记改名红线** | `https://21obsidian.com/docs/faq#rename-status-note-types` | `https://21obsidian.com/docs/auto-routing#add-route` 或 `https://21obsidian.com/docs/customization-boundaries#auto-routing` |
| **六类笔记拿不准 / 什么是孤岛笔记 / 任务升格项目 / 交付成果管理** | `https://21obsidian.com/docs/note-management#when-in-doubt` | `https://21obsidian.com/docs/note-management#orphan-notes` 或 `https://21obsidian.com/docs/task-to-project` |
| **领域 4 个关联页缺失修复** | `https://21obsidian.com/docs/faq#area-linked-pages-repair` | `https://21obsidian.com/docs/area-structure#repair` |
| **插件加载失败勿卸载 / 插件冲突排查 / 发标准诊断编号** | `https://21obsidian.com/docs/faq#plugin-load-failed` | `https://21obsidian.com/docs/plugin-compatibility#troubleshoot` 或 `https://21obsidian.com/docs/faq#send-diagnostics` |
| **存储禁区（U 盘/NAS/Win iCloud）与 Windows 开机冷启动慢** | `https://21obsidian.com/docs/faq#vault-storage-location` | `https://21obsidian.com/docs/faq#windows-slow-startup` 或 `https://21obsidian.com/docs/vault-location` |
| **旧库渐进搬家 / 旧库快速切换搜不到（忽略文件降权）** | `https://21obsidian.com/docs/faq#old-vault-quick-switcher` | `https://21obsidian.com/docs/vault-migration` |
| **专题正文与关联表重复显示** | `https://21obsidian.com/docs/faq#related-base-body-links` | `https://21obsidian.com/docs/create-topic-note` |
| **内网离线激活、同机多库名额与本地 `.zip` 更新** | `https://21obsidian.com/docs/offline-activation` | `https://21obsidian.com/docs/faq#login-each-device` |
| **系统与 Obsidian 版本要求（含 Android WebView 111+）** | `https://21obsidian.com/docs/faq#system-requirements` | `https://21obsidian.com/docs/plugin-update#mobile` |
