# FLO.W Obsidian 高频问题 26 题预设标准短答库

> 整理自常见使用与排错场景的 **26 道高频问题**。
> **硬标准**：每条预设短答严格控制在 **≤120 字**（1 句结论 + 1 步最小动作 + 1 句验收钩子），绝不一次性抛长说明书；口径对齐 **FLO.W Core `1.0.41`** 与 **Obsidian `1.15.1`（最低 `1.14.4+`）**。
> **配图槽位约定**：标为 `待补` 时仅作未来挂接占位；当对应 `assets/faq/<filename>` 文件就位且当前通道支持图片输出时，优先直出预制图、不现场手画 Mermaid。

---

## 一、P0 核心高频（11 题）

### P0-01｜同步后看不到 FLO.W 插件 / 手机缺 Core / 开关漏开
- **常见问法**：同步后只有 Calendar Bases / iPhone 打开没插件没侧边栏 / Remotely Save 弹文件夹保护 / 手机开关弹回或设置重置
- **先刹车追问**（若未通过本地检查确定）：先别卸载插件！你用哪种同步？① iCloud ② 官方同步 ③ RS / 网盘 / NAS
- **预设短答（官方同步分支）**：缺插件是隐藏配置文件夹（`.obsidian`）没同步全。先在原电脑「设置 → 同步」开启「同步所有其他类型文件」和「已安装的第三方插件」，排除文件夹留空，同步完再到手机点「允许社区插件」。电脑这两个开关开了吗？
- **预设短答（iCloud 分支）**：全苹果同步必须把整个库放在 `iCloud 云盘/Obsidian/` 目录，并在手机文件 App 对库长按开「保持下载」，等云朵图标全部消失再开 Obsidian（Windows 切勿用 iCloud）。你确认库在 `iCloud 云盘/Obsidian` 里了吗？
- **预设短答（Remotely Save / 网盘分支）**：S3 / COS 弹文件夹保护时，在每台设备把「是否生成文件夹 Object」改为「生成」；切勿把库放网盘同步盘又开同步插件。若手机开关一开就弹回，先核对 Obsidian `1.14.4+` 与系统 WebView 版本。你目前卡在哪一种提示？
- **配图槽位**：`assets/faq/p0-01-sync-switches.png`（A 类实机标框 · 待补）
- **参考（状态 1/2 均必带筛选与排查）**：`https://21obsidian.com/sync` ｜ 自助排查 `https://21obsidian.com/sync-check` ｜ 开关 `https://21obsidian.com/docs/sync-settings#obsidian-sync-switches` ｜ iCloud 视频 `https://www.bilibili.com/video/BV1gkW362EBc` ｜ 飞书 `omt_19bdebf691cf1a7b`

### P0-02｜打开库左侧没有「FLO.W 系统」/ 拖进旧库 / 刚下完包怎么开
- **常见问法**：下载解压打开全是空的 / 刚下完压缩包怎么弄 / 拖进旧库看不到 / 复制副本丢插件 / 怎么重置干净库
- **先刹车追问**：你是刚下完压缩包还没解压打开，还是已经打开但左边没有「FLO.W 系统」？
- **预设短答（刚下完包第一步）**：先装好 Obsidian `1.14.4+`，把下载的压缩包**解压到本机硬盘**（别放在 U 盘或旧库里）。打开 Obsidian 点「打开本地仓库」，选解压后最内层能直接看到「笔记」「任务」的 `FLO.W Obsidian` 文件夹。解压好了吗？
- **预设短答（已打开但界面不对 / 重置干净库）**：多半选错了外层文件夹或塞进旧库了。点左下角「管理仓库 → 打开本地仓库」，选中解压后**最内层**的 `FLO.W Obsidian` 文件夹（想重置干净库直接重解原压缩包打开即可）。打开后左边出现「FLO.W 系统」了吗？
- **配图槽位**：`assets/faq/p0-02-open-right-folder.png`（A 类实机标框 · 待补）
- **参考**：`https://21obsidian.com/docs/faq#open-right-folder` ｜ 开箱视频 `https://www.bilibili.com/video/BV1KSWu6PELT` ｜ 10 分钟上手 `https://www.bilibili.com/video/BV1CobH6yEmU` ｜ 飞书 `omt_187fd36eb0ce5a79`

### P0-03｜关联下拉找不到新建领域/项目，或删掉旧领域仍残留
- **常见问法**：新建了领域下拉找不到 / 手输领域名没关联上 / 示例领域删了下拉还有 / 单向关联另一边为空
- **先刹车追问**：你遇到哪种？① 新建项下拉找不到 ② 删掉旧项下拉还在 ③ 关联了另一边是空的
- **预设短答（新项找不到）**：这不是 Bug，Obsidian 下拉只显示「已被关联过至少一次」的项。首次关联点右侧面板「添加关联」，或在属性格输 `[[` 点选该领域/项目，用过一次就会常驻下拉（关联本是单向，另一边为空属正常）。输 `[[` 能搜到它吗？
- **预设短答（旧项清不掉）**：说明库里还有旧笔记（常见是几篇示例笔记）属性里挂着它，不是去删 `.trash`。在左上角放大镜搜 `[关联领域:旧名字]`，把搜出来的旧笔记对应属性清空，下拉就会自动消失。你搜一下看看还有几篇？
- **配图槽位**：`assets/faq/p0-03-relation-add.png`（A 类实机标框 · 待补）
- **参考**：新项 `https://21obsidian.com/docs/relation-resolution#new-area-not-in-dropdown` ｜ 边建边联 `https://21obsidian.com/docs/relation-resolution#link-while-creating` ｜ 飞书 `omt_199711e63d0fdbad`

### P0-04｜1.0.38+ 行动页 / 未读剪藏为空 / 0 剪藏 1 未设置 / 报表视图丢失
- **常见问法**：更新后报表里未完成待办没了 / 未读（待读）剪藏空的 / 0 剪藏显示 1 未设置 / 报表提示绑定视图已丢失
- **先刹车追问**：你是遇到哪一个？① 找不到未完成待办 ② 未读剪藏为空或提示 1 条未设置 ③ 报表提示视图已丢失
- **预设短答（行动页入口）**：`1.0.38` 起未完成待办挪到了**最左侧图标栏的「行动」按钮**，集中看今日行动、未来规划与未读剪藏（只显示 `Status = Todo` 的剪藏）。最左侧栏看到「行动」图标了吗？（整个左侧栏消失去「设置 → 界面 → 显示功能区」）
- **预设短答（0 剪藏 1 未设置）**：这是旧版出厂 `信息/README.md` 缺 `FLO.W: Info` 属性导致的，**`1.0.41` 已修复**，优先更新插件到 `1.0.41+`（暂无法更新再删该文件）。你目前插件是哪个版本？
- **预设短答（报表视图已丢失）**：通常是改了主页总览表格（Base）里的视图名字导致脱钩。打开电脑端「FLO.W Core 设置 → 报表」，把报错那一项重新绑定回现有的目标视图就能恢复。你在报表设置里看到重绑入口了吗？
- **配图槽位**：`assets/faq/p0-04-action-sidebar.png`（A 类实机标框 · 待补）
- **参考**：视图丢失 `https://21obsidian.com/docs/faq#report-view-missing`（行动页暂以内置机制为准）｜ 飞书 `omt_186628a4de0f1a5c`、`omt_187f2c1ed54fda4c`

### P0-05｜速记与周期笔记模板在哪改 / 找不到模板 / 日笔记日历失联
- **常见问法**：日笔记模板在哪改 / 发速记提示找不到模板 / 日笔记改 Exp 后日历找不到 / `{{date}}` 不生效
- **先刹车追问**：直答
- **预设短答**：先打开今天的日笔记，在右侧 FLO.W 面板点「动作 → 当前页 → 编辑模板」即可修改。**务必保留 `### 快速捕捉` 和 `### 今日打卡` 标题**，属性保持 `Log`（改类型会失联，且 `{{date}}` 不生效）。你找到「编辑模板」了吗？
- **配图槽位**：`assets/faq/p0-05-periodic-template.png`（A 类实机标框 · 待补）
- **参考**：`https://21obsidian.com/docs/create-template#edit-periodic-template` ｜ 飞书 `omt_1868ab20ac42db51`

### P0-06｜为什么没有二级领域 / 领域 4 个关联页缺失修复 / 专题笔记 MOC
- **常见问法**：能不能建二级子领域 / 平铺资料多怎么归类 / 领域 4 个关联文件删少了怎么恢复 / 项目改领域没反应
- **先刹车追问**：你是想归拢同主题的多层资料，还是领域的 4 个关联页少了？
- **预设短答**：FLO.W 刻意只留一级领域（须点「创建领域」建在根目录）。多层归类改用**主项目 + 子项目**或建**专题笔记**内嵌关联表；若领域 4 个关联页少了，去电脑端「FLO.W Core 设置 → 自动路由 → 领域 → 点击右侧『修复』→ 点击『更新』」。你想先归类哪类资料？
- **配图槽位**：`assets/faq/p0-06-area-moc-hierarchy.png`（B 类极简概念图 · 待补）
- **参考**：领域修复 `https://21obsidian.com/docs/faq#area-linked-pages-repair` ｜ 结构修复 `https://21obsidian.com/docs/area-structure#repair` ｜ 专题笔记 `https://21obsidian.com/docs/create-topic-note` ｜ 设计理念 `https://21obsidian.com/blog/flow-obsidian-devlog-03#order-in-finite-space` ｜ 视频 `https://www.bilibili.com/video/BV13DymzSEHK` ｜ 飞书 `omt_19d2f795548e5c95`

### P0-07｜网页/公众号剪藏存本地图、微信拦截与附件/非 MD 管理
- **常见问法**：公众号剪藏报环境异常或图片断网看不了 / PDF 和 Excel 附件放哪 / 双链 `[[` 搜不到 Excel / Canvas 进 Inbox
- **先刹车追问**：你卡在哪一块？① 公众号剪藏拦截或存本地图 ② PDF/Excel 附件放哪或双链搜不到
- **预设短答（附件管理）**：所有附件统一放 `工具/附件`，**不要给项目另建附件子文件夹**，直接拖进项目文档建双链即可。若 `[[` 搜不到 Excel/XMind，去「设置 → 文件与链接」开「检测所有类型文件」（并保持忽略 `工具/`）。开关开了吗？
- **预设短答（公众号剪藏）**：微信内置浏览器会拦截抓取，先用 Safari 打开再通过系统分享剪藏；把文内远程图片存到本地 `工具/附件`，打开文章按 `Cmd/Ctrl + P` 搜并点「下载当前文件内的所有附件」。你先试试图片落本地了吗？
- **配图槽位**：`assets/faq/p0-07-attachments-clipping.png`（A 类实机标框 · 待补）
- **参考**：附件 `https://21obsidian.com/docs/attachment-management` ｜ 剪藏 `https://21obsidian.com/docs/info-clipping#what-is-info` ｜ iPhone 分享剪藏 `https://21obsidian.com/blog/obsidian-iphone-share-clipping` ｜ 飞书 `omt_19941fe190cf1b48`

### P0-08｜六类笔记（Ref vs Info 等）区分 & 任务/项目取舍与经验沉淀为 0
- **常见问法**：6 种笔记类型总纠结选哪个 / Ref 和 Info 啥区别 / 算任务还是算项目 / 完成了任务经验沉淀还是 0
- **先刹车追问**：直答
- **预设短答**：分类选错随时能改：原样收的外部素材放 `Info`，自己消化整理的参考才是 `Ref`；只有 `Note` 计入报表「经验沉淀」。任务和项目只是容器大小不同，先凭直觉建，以后改顶部 `FLO.W` 属性随时互转。这条是外部原文还是自己写的？
- **配图槽位**：`assets/faq/p0-08-note-types-matrix.png`（B 类极简概念图 · 待补）
- **参考**：选类 `https://21obsidian.com/docs/note-management#when-in-doubt` ｜ 孤岛笔记 `https://21obsidian.com/docs/note-management#orphan-notes` ｜ 任务/项目 `https://21obsidian.com/docs/task-or-project` ｜ 成果 `https://21obsidian.com/docs/outcome-management` ｜ 6 类笔记视频（06:29）`https://www.bilibili.com/video/BV13DymzSEHK` ｜ 飞书 `omt_187d7a46c4169c98`

### P0-09｜哪些能改哪些不能改（中文改名红线、改状态跳回、自定义模板）
- **常见问法**：Todo/Doing/Done/Log 能改中文吗 / 改状态跳回或卡 5 秒 / 手建模板没反应 / 改路由字段怎么没改文件夹和 Base
- **先刹车追问**：你是想改中文分类名、遇到改状态跳回，还是自定义模板插不进去？
- **预设短答（改名红线）**：**绝不能把内置 `Todo`、`Doing`、`Done`、`Log` 改中文**，会断开 6 处核心联动！想用中文分类请去桌面端「自动路由 → 添加路由」新增（外层库名、分区名与 6 类笔记子夹可改，但改路由字段不会自动改文件夹和 Base）。你想改哪项？
- **预设短答（改状态跳回）**：改状态时**不要先点叉号 `×` 删空再填**，删空瞬间会被自动路由弹回原值。直接点击属性栏空白处，从下拉选项点选新状态覆盖就能秒切。你试一下这样切还会弹回吗？
- **预设短答（自定义模板失效）**：自定义模板必须通过右侧面板的模板按钮新建，不能自己在文件夹里手建空 `.md`——手建文件缺少系统内置 `FLO.W` 属性会导致插入没反应。你刚才是在面板里建的，还是手动新建的文件？
- **配图槽位**：`assets/faq/p0-09-customization-redlines.png`（B 类极简概念图 · 待补）
- **参考**：改名红线 `https://21obsidian.com/docs/faq#rename-status-note-types` ｜ 修改边界 `https://21obsidian.com/docs/customization-boundaries#auto-routing` ｜ 添加路由 `https://21obsidian.com/docs/auto-routing#add-route` ｜ 视频 `https://www.bilibili.com/video/BV1TKWR6cEfe` ｜ 飞书 `omt_187efc3afbcfdb43`、`omt_19dffc81fbcf9a47`

### P0-10｜插件冲突排查、界面缩放、三文件救急与标准诊断报障
- **常见问法**：界面变窄/点按钮没反应/找不到视图 / 报表字太小 / Core 损坏怎么救 / 怎么发诊断编号
- **先刹车追问**：除了 FLO.W 自带的两个插件，你还装了其他第三方插件或主题吗？
- **预设短答**：先切回默认主题、暂关其他第三方插件（重点查 `Open Tab Settings`、`Nutstore Sync`、`Icon Folder`），字小按 `Cmd/Ctrl++`。仍异常搜「FLO.W 记录复现」发编号进群。关插件后还报吗？
- **配图槽位**：`assets/faq/p0-10-diagnostics-flow.png`（A 类实机标框 · 待补）
- **参考**：加载失败勿卸载 `https://21obsidian.com/docs/faq#plugin-load-failed` ｜ 冲突排查 `https://21obsidian.com/docs/plugin-compatibility#troubleshoot` ｜ 发诊断 `https://21obsidian.com/docs/faq#send-diagnostics` ｜ 飞书 `omt_19b7c8f8b08f1a51`

### P0-11｜笔记库存放禁区（U 盘 exFAT / NAS SMB / Win+iCloud）与 Windows 启动慢
- **常见问法**：库放 U 盘写速记报 `EISDIR` / 挂 NAS SMB 报 `ENOTSUP` / Win 放 iCloud 不移动 / Windows 打开很慢
- **先刹车追问**：你是遇到写入/路由报错，还是 Windows 开机打开很慢？
- **预设短答（存放禁区）**：笔记库**绝不能**放 exFAT U 盘、NAS 的 SMB 挂载盘或 Windows 的 iCloud 目录，会导致路由与原子写入报 `EISDIR`/`ENOTSUP`。请整库迁回本机硬盘（Win 用 NTFS），再配同步跨设备。迁回本机后正常了吗？
- **预设短答（Win 启动慢）**：先测 10 秒：别重启电脑，彻底关闭 Obsidian 再重开一次。若第二次明显变快，就是 Windows Defender 开机冷扫描拖慢的，把整个笔记库目录加进 Defender 排除项即可提速。重开第二次变快了吗？
- **配图槽位**：`assets/faq/p0-11-vault-storage-rules.png`（B 类极简概念图 · 待补）
- **参考**：存储禁区 `https://21obsidian.com/docs/faq#vault-storage-location` ｜ 存放位置 `https://21obsidian.com/docs/vault-location` ｜ Win 启动慢 `https://21obsidian.com/docs/faq#windows-slow-startup` ｜ 飞书 `omt_19aea510cf0f1a5f`、`omt_1983943eab0f1bbf`

---

## 二、P1 分支高频（10 题）

### P1-01｜多端同步方案怎么选
- **先刹车追问**：同步方案看设备组合，你要同步哪几台设备？① 全苹果 ② 含 Win 或安卓 ③ 有 NAS
- **预设短答（方案速览，优先跑 `sync_advisor.py`）**：全苹果免费选 **iCloud**；含 Win/安卓省心选**官方同步**，免费选 **Remotely Save+OneDrive**；有 NAS 优先 **Fast Note Sync** 或 WebDAV。同一库只留一种同步。你偏免费还是付费省心？
- **配图槽位**：`assets/faq/p1-01-sync-decision-tree.png`（B 类极简概念图 · 待补）
- **参考（状态 1/2 均必带筛选与排查）**：交互筛选器 `https://21obsidian.com/sync` ｜ 同步自助排查 `https://21obsidian.com/sync-check` ｜ RS+OneDrive `https://21obsidian.com/blog/obsidian-onedrive-sync` ｜ iCloud 视频 `https://www.bilibili.com/video/BV1gkW362EBc` ｜ 飞书 `omt_199772eb25cf9c9e`

### P1-02｜AI 协作怎么接（不自带 AI / `AGENTS.md` / WorkBuddy / Claudian）
- **先刹车追问**：FLO.W 不自带 AI 订阅，你准备用哪款 AI？① 外部 AI（WorkBuddy / Claude Code） ② 插件（Claudian） ③ 还没选
- **预设短答**：防 AI 乱改库只有最关键一步：动手前**先让它读你库里的 `工具/插件/AI/AGENTS.md`**（自带 10 个操作规范），操作时保持 Obsidian 开着触发自动路由。你现在已经在用哪款 AI 了？
- **配图槽位**：`assets/faq/p1-02-ai-agents-flow.png`（B 类极简概念图 · 待补）
- **参考（AI 问题状态 1/2 均必附）**：`https://21obsidian.com/docs/ai-assist` ｜ WorkBuddy `https://21obsidian.com/docs/ai-workbuddy` ｜ Claudian `https://21obsidian.com/docs/ai-claudian` ｜ Codex `https://21obsidian.com/docs/ai-codex` ｜ 库内 10 个 Skill `https://21obsidian.com/docs/ai-vault-skills` ｜ 飞书 `omt_199beca8908e1a5e`

### P1-03｜已购未激活 / 仅发邮箱求开通 / 忘记密码 / 怎么加群
- **先刹车追问**（注意：若用户直接发来邮箱如「`xxx@qq.com` 注册好了」，**跳过此 3 选项追问**，直接给「小店刚买/只发邮箱」短答！）：你卡在哪件事？① 小店刚买要开通 ② 官网已购未激活/忘密码 ③ 想加交流群
- **预设短答（小店刚买 / 只发邮箱直答）**：我这边无法直接开通权限；如果你在小红书、B 站或微信小店买的，请把这个**官网注册邮箱**发给对应**店铺客服**人工关联开通。你是在哪家店下单的？
- **预设短答（未激活 / 忘密码）**：先核对登录邮箱与购买邮箱是否一致，去官网设备管理看是否满 3 台；验证码注册想设密码直接点「忘记密码」。仍异常带订单号发邮件至 `eryidebiji@gmail.com`。你先核对邮箱了吗？
- **预设短答（加交流群）**：飞书交流群仅限已购用户（需 `+86` 手机号），请通过购买渠道发货说明或官网已购指引获取入群方式；无 `+86` 手机号请加入官方 **Discord 社群**（`https://discord.gg/eQKgdtFFcV`）。你属于哪一类？
- **配图槽位**：无图（D 类纯分流）
- **参考**：激活 `https://21obsidian.com/docs/plugin-activation#sign-in-to-activate` ｜ 忘密码/设密码 `https://21obsidian.com/auth/forgot-password` ｜ 设备解绑 `https://21obsidian.com/account/devices`

### P1-04｜老用户优惠（买过 Notion）& Notion 版与 Obsidian 版区别及搬家
- **先刹车追问**：你主要想办哪件事？① 领老用户优惠 ② 看两版核心区别 ③ 把 Notion 搬过来
- **预设短答（优惠）**：买过 Notion 版直接看 `https://21obsidian.com/pricing#old-user-help` 领优惠；若已原价买完，联系原购买渠道店铺客服退差价即可。你是之前在官网买的还是在少数派/小店买的？
- **预设短答（两版区别）**：两版方法论一致但载体不同：Notion 版偏云端免配同步、适合轻协作；Obsidian 版纯本地离线快、强 AI 读写、买断制，只需自选一种多端同步。你平时更看重云端协作还是本地和 AI 协作？
- **预设短答（搬家）**：**仅适用于曾购买 FLO.W Notion 模板的用户**（不适用普通 Notion 页面）：官方已出纯只读工具 **FLO.W Notion 迁移助手**，用全新空白库试搬、原库不动；非模板用户建议先双库并行。你是 FLO.W Notion 用户吗？
- **配图槽位**：无图（C 类文本流）
- **参考**：迁移教程 `https://21obsidian.com/docs/ai-notion-migration` ｜ 迁移 FAQ `https://21obsidian.com/docs/faq#notion-migration` ｜ 旧库快速切换 `https://21obsidian.com/docs/faq#old-vault-quick-switcher` ｜ 两版对比 `https://21obsidian.com/notion-to-obsidian` ｜ 老用户优惠 `https://21obsidian.com/pricing#old-user-help` ｜ 飞书 `omt_186c965f89cfdb40`

### P1-05｜Base 视图筛选/分组与官方看板（`FLO.W Kanban`）
- **先刹车追问**：你是想在总览表里新建筛选视图，还是看板分组显示异常？
- **预设短答**：点主页总览表（Base）左上角视图菜单选「添加视图」即可建多视图（官方彩色看板叫 **`FLO.W Kanban`**）；按多值属性（如多项目）分组会合并成一列，改按 `Status` 单值分组即可。你想建哪种视图？
- **配图槽位**：`assets/faq/p1-05-base-view-menu.png`（A 类实机标框 · 待补）
- **参考**：`https://21obsidian.com/docs/view-organization#add-homepage-view` ｜ 飞书 `omt_187cf66a7bcf9b96`

### P1-06｜日程日历不显示任务 / `Calendar Bases` 报错 / 循环重复任务
- **先刹车追问**：你是日历看不到任务、报错未知视图，还是想设循环重复任务？
- **预设短答（日历看不到任务）**：预设「日程日历」须同时满足：① `任务类型` 选成 **`日程`**；② 填了**计划开始或计划结束**；③ 已启用 **`Calendar Bases`** 插件（另暂不内置循环任务）。你先看这条任务的「任务类型」是日程吗？
- **预设短答（Calendar Bases 未知视图）**：报错「未知视图类型：calendar」说明日历插件没开或被误删。去「设置 → 第三方插件」确认已安装并开启 **`Calendar Bases`**（别装成普通 `Calendar`），不用日历也可以直接关闭它。你设置里有看到这个插件吗？
- **配图槽位**：`assets/faq/p1-06-task-date-property.png`（A 类实机标框 · 待补）
- **参考**：日历不显示 `https://21obsidian.com/docs/faq#calendar-task-missing` ｜ 未知视图 `https://21obsidian.com/docs/faq#calendar-unknown-view` ｜ 飞书 `omt_19c14f10ed4f5c9a`、`omt_1845107cad0d9a7d`

### P1-07｜零基础不会折腾 Obsidian 能上手吗 / 是完整库还是单装插件
- **先刹车追问**：直答
- **预设短答**：零基础也能直接用！FLO.W 是**开箱即用的完整笔记库**（已配好目录、模板、视图和插件），解压打开登录就能开始记；如果你已有旧库，两个库互相独立、绝不动旧库配置。你现在准备买还是刚下载好？
- **配图槽位**：`assets/faq/p1-07-vault-vs-plugin.png`（B 类极简概念图 · 待补）
- **参考**：新手起步 `https://21obsidian.com/docs/getting-started#overview` ｜ 打开与激活 `https://21obsidian.com/docs/getting-started#activate` ｜ B 站全集 `https://space.bilibili.com/130772828/lists/9028625?type=season`

### P1-08｜手机/平板端操作、移动端升级 Core 与系统兼容要求
- **先刹车追问**：你想查哪一项？① 手机升级插件 ② 手机找不到右侧面板 ③ 确认系统版本要求
- **预设短答（手机升级与兼容）**：手机无更新按钮，须先在电脑端检查更新并同步，再**彻底杀掉手机 Obsidian 后台重启**。支持 Mac/Win/Linux、iOS 16.2+、Android（WebView 111+），统一要求 Obsidian `1.14.4+`。电脑端升完了吗？
- **预设短答（手机找不到右侧面板）**：在手机上点右下角「三条横线」按钮，或在**屏幕正中**往左滑即可拉出右侧 FLO.W 面板——注意别从屏幕最右边缘滑，不然会误触发手机系统的「返回上一页」。你从屏幕正中左滑能拉出来吗？
- **配图槽位**：无图（C 类文本流）
- **参考**：系统要求 `https://21obsidian.com/docs/faq#system-requirements` ｜ 手机更新 `https://21obsidian.com/docs/plugin-update#mobile` ｜ 飞书 `omt_19d3faef124f1c8c`

### P1-09｜同步冲突副本、删不掉旧目录与网盘篡改创建时间
- **先刹车追问**：你是冒出冲突副本，还是删掉的旧文件夹又冒出来了？
- **预设短答**：你的笔记都在本地不会丢，先**整库复制备份一份**。冲突副本或删不掉的旧目录，是多设备没等同步完就同时编辑引起的；比对留最新稿后，保持「一次只在一台设备编辑、切设备前等同步完」。先备份好了吗？
- **配图槽位**：无图（C 类文本流）
- **参考（状态 1/2 均必带筛选与排查）**：交互筛选器 `https://21obsidian.com/sync` ｜ 同步异常排查 `https://21obsidian.com/sync-check` ｜ 整库备份 `https://21obsidian.com/docs/vault-backup#copy` ｜ 飞书 `omt_1996662b518f1b4b`

### P1-10｜内网电脑离线激活与本地 `.zip` 离线更新（`1.0.40+`）
- **先刹车追问**：你是首次在内网离线激活，还是导入本地 `.zip` 更新报错？
- **预设短答**：`1.0.40` 起已支持桌面端离线激活与 `.zip` 更新（同机多库共享凭证）：内网导出设备码，联网电脑去官网生成激活文件拷回导入（`.zip` 失败重装官网最新版 Obsidian）。注意**生成离线文件后放弃 7 天退款且不可自助解绑**。导出设备码了吗？
- **配图槽位**：无图（C 类文本流）
- **参考**：`https://21obsidian.com/docs/offline-activation` ｜ 飞书 `omt_187c727f194f5a5a`

---

## 三、P2 政策与边界速答（5 题，全部无图）

- **`P2-01` 收费、买断与发票**：FLO.W Obsidian 是一次性买断制，买完永久使用，后续迭代免费更新、不收订阅费；支持开电子发票。参考：`https://21obsidian.com/docs/before-purchase#updates`
- **`P2-02` 试用版与 7 天无条件退款**：无单独试用安装包，可先在 `https://21obsidian.com/sim` 在线体验交互，购买后 **7 天内无条件退款**（发订单到 `eryidebiji@gmail.com`；**例外：已生成离线激活文件的订单不适用 7 天退款**）。参考：`https://21obsidian.com/refund` ｜ `https://21obsidian.com/docs/before-purchase#refund`
- **`P2-03` 3 台电脑名额、同机多库与解绑**：Pro 支持 **3 台电脑**（同机多库只算 1 台），手机平板不占名额；普通电脑可在 `https://21obsidian.com/account/devices` 一键解绑（**离线激活设备禁止自助解绑，需联系客服人工核实**）。参考：`https://21obsidian.com/docs/before-purchase#devices`
- **`P2-04` 明确不内置/不排期边界**：为保持克制，记账、甘特图、思维导图、内置循环任务、自定义报表图表、安卓独立速记小组件与农历倒数均暂不内置；临时替代仅可用社区第三方插件搭配双链或原生做法（**绝不可通过修改 FLO.W 插件本体实现**），同时主动问用户要不要提 **GitHub Issue** 或填**飞书反馈表单**（绝不主动引导发邮件或去飞书群提需求）。参考：`https://21obsidian.com/docs/customization-boundaries`
- **`P2-05` 效率组件速答（番茄/打卡/收藏/倒数）**：`1.0.40` 起番茄支持提示音开关与自定义音频（无弹窗查系统通知权限；音频散落左侧栏查附件路径是否为 `工具/附件`），多端统计自动汇总；打卡支持补打；收藏仅一级；倒数在报表页添加。参考：`https://21obsidian.com/docs/focus-timer`
