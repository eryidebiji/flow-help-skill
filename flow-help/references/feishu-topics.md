# FLO.W 飞书交流群精选历史讨论索引（脱敏版）

> 本文件收录 **60 条**经过核验、未过时且有实质结论的 FLO.W Obsidian 飞书交流群真实话题直达链接（全部已脱敏，不含群友姓名或隐私信息）。
>
> **使用规则**：
> 1. **严禁整文件读取本文件**，查链接一律用定向 `Grep` 搜索 1 个关键词（`head_limit: 10`）。
> 2. 仅当用户当前问题与某条话题**高度贴切**时，才在回答末尾附带 **最多 1 条**飞书话题链接，不要硬凑。
> 3. **严禁编造或拼接 `open_thread_id`**，只能引用本表登记过的真实链接。
> 4. 附带链接简短说明：「群内同类讨论：《主题》（链接）——已入飞书群可直接点开查看原讨论（无 +86 手机号的海外/港澳台用户请加 Discord：`https://discord.gg/eQKgdtFFcV`）。」

---

## 一、多端同步与故障排查

- **Mac 端一直显示加载失败排查（同步漏文件与存放目录核对）**
  - 适用症状：Mac 打开库报加载失败、同步漏掉 `main.js`、排查是否放在网盘/iCloud 目录
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_18795386c4cf5bad
- **打开报加载失败时绝不要点「卸载/删除插件」（会连 `data.json` 一起删光）**
  - 适用症状：插件报加载失败想卸载重装、需要保住 `data.json` 个人配置
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_18453f69acc15ca4
- **手机端同步了 `data.json` 仍更新不了插件或读不到授权（须同步 `main.js` 并杀后台重启）**
  - 适用症状：电脑已升新版且同步过，手机仍旧版或未激活、漏同步 `main.js`、未杀后台重启
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187a127b0ecf5b9d
- **手机端左滑呼出右侧面板误触发系统返回（应从屏幕正中左滑而非最边缘）**
  - 适用症状：安卓/iOS 左滑拉不出右侧 FLO.W 面板、一滑就返回上一页或退出
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19d3faef124f1c8c
- **新添安卓手机或电纸本如何安全同步，避免与电脑端互相覆盖设置**
  - 适用症状：新设备首次接入同步、怕手机和电脑互相冲掉个性化设置
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187d7083470f9c9d
- **Remotely Save 接腾讯云 S3 反复弹出「文件夹保护」解法**
  - 适用症状：Remotely Save + S3 / 腾讯云 COS 一直弹文件夹保护提示，需每端将「是否生成文件夹 Object」改为「生成」
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_199a1f03ab0f1ba7
- **网盘同步改写文件创建时间导致报表日期偏差的讨论**
  - 适用症状：换电脑后报表统计日期不对、网盘覆盖创建时间、与官方同步/OneDrive 方案对比
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_186dceac348f1bb0
- **误以为更新版本后个性化设置被重置，实际是多端同步覆盖配置**
  - 适用症状：感觉每次更新 Core 设置就被清空还原、同步覆写排查
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_186dccaa24cf9b53
- **群晖 NAS Drive 在 iPhone 无法选本地库，改用同步插件 + WebDAV**
  - 适用症状：群晖 Drive 同步、iPhone 受系统限制打不开本地库、NAS 多端同步路线
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_199772eb25cf9c9e
- **官方同步后手机和电脑显示不一致（排查文件夹图标等第三方插件冲突）**
  - 适用症状：Obsidian 官方同步双端表现不同、关闭第三方插件控制变量排查
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19b7c8f8b08f1a51
- **手机端同步完整笔记库后是否需要额外安装插件**
  - 适用症状：新手问手机端除了同步文件夹外还要不要自己装插件
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19bdebf691cf1a7b
- **Remotely Save 产生冲突副本与「增量同步（待删除）」注意事项**
  - 适用症状：Remotely Save 冲突文件频发、多设备编辑节奏建议
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1996662b518f1b4b

---

## 二、定制边界、目录改名与开箱结构

- **系统里的英文状态、分类能不能改成中文，哪些能改哪些不能改**
  - 适用症状：想把 Todo / Doing / Done / Ask / Log 改成中文、担心改动破坏系统联动
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187efc3afbcfdb43
- **6 种笔记类型子文件夹改名边界，以及改路由字段为何不自动改文件夹和 Base**
  - 适用症状：改 `笔记类型` 子文件夹和 `.base` 名称、理解 `.base` 三层独立机制
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1844e1da8bcf1c9a
- **修改状态时先点 `×` 删空导致弹回原值或卡顿 5 秒报错**
  - 适用症状：改 Status 时先点叉号删空瞬间跳回原状态、点空白处直接覆盖解法
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19dffc81fbcf9a47
- **新建笔记找不到顶部属性栏（默认新建进了 Inbox，未走 FLO.W 面板/预设目录）**
  - 适用症状：直接新建笔记一片空白没有属性栏、改用右侧 FLO.W 面板创建
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187b21c33a8f1b7c
- **下载的 `FLO.W Obsidian` 笔记库目录能否重命名、预设分区如何改名**
  - 适用症状：外层库名修改规则与预设文件夹红线
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187f0df4fa0f1bb7
- **把 FLO.W 文件夹拖进已有 Obsidian 目录后不显示的排查**
  - 适用症状：把 FLO.W 嵌套塞进旧库文件夹、独立仓库与子目录混淆
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187fd36eb0ce5a79
- **领域目录下的四个关联文件少了如何恢复**
  - 适用症状：领域里关联项目/任务/笔记/剪藏文件缺失，通过设置修复恢复
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187f87fd62ce1ca5
- **手动复制笔记库副本后看不到插件（漏拷隐藏目录 `.obsidian`）**
  - 适用症状：为了给 AI 用或备份而手动复制一份库，打开后插件全没了
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_186669a8650f5be7
- **直接在属性 `Status` 修改项目状态触发自动路由说明**
  - 适用症状：修改状态属性 vs 拖动文件夹、自动路由实际生效方式
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1863f485738cdc9e

---

## 三、领域层级、关联机制与 Base 视图

- **如何给新建的 Base 指定筛选特定文件夹（右上角筛选入口）**
  - 适用症状：自建 `.base` 文件筛选某个文件夹的笔记、配置筛选条件
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187a5aabd50f1b48
- **为什么没有二级领域，以及用主项目 + 关联项目 Base 实现多层级**
  - 适用症状：想在领域下再建二级子领域、多层级项目组织方式
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19d2f795548e5c95
- **从传统目录树思维转向 FLO.W 专题笔记（MOC）的组织方法**
  - 适用症状：习惯按多层文件夹树归档资料，不知道在平铺结构下怎么归拢专题
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_18628dc688cf9b52
- **Log 日记和笔记写多了越来越长怎么回看管理**
  - 适用症状：担心平铺目录文件越积越多不好找、理解放弃文件夹找笔记的设计思路
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1868a215808e5be6
- **新建的领域或项目在属性下拉菜单里找不到（Obsidian 预选项机制）**
  - 适用症状：刚建完领域/项目去关联时下拉没出现、误以为是 Bug
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_199711e63d0fdbad
- **删除旧领域或示例领域后仍残留在属性下拉里的清理方法**
  - 适用症状：删掉示例领域后下拉还一直出现、排查仍引用该旧值的文档
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19a21f17f04f9cb8
- **领域、项目、任务/笔记之间的关联设计初衷（要不要严格层级关联）**
  - 适用症状：纠结每条笔记要不要同时填关联领域和关联项目、理解松散关联心法
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19918243548f9b52
- **AI 时代不必为了「怕以后找不到」而强迫每篇笔记填满关联**
  - 适用症状：记笔记时担心不分类以后找不到、分类焦虑与 AI 检索取舍
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1994f2ae884fdb5f
- **新记一篇笔记暂时不知道归属哪个项目或领域怎么办**
  - 适用症状：随手记下的灵感怕被淹没、先记下来再靠专题或 AI 收拢
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187d7a46c4169c98
- **使用面板「复制内链」从短名变成完整路径的原因**
  - 适用症状：复制内链突然带上文件夹路径（库里存在同名文件防止指错）
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1980cf95b84f1ce7
- **Obsidian Base 是否支持像 Notion 一样在同库建多个不同视图**
  - 适用症状：Notion 老用户询问 Base 多视图切换与白板用法
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187cf66a7bcf9b96
- **FLO.W 报表提示「绑定的视图已丢失」的重绑步骤**
  - 适用症状：改过 Base 视图名后点击报表报视图丢失、在设置里重新绑定目标 View
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19c8d3c9680f5b8b
- **快捷收藏为什么只保留一级分组、不设二级子分组**
  - 适用症状：希望收藏支持多级分组、理解有限优先级的克制设计
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19cf8f5a8e4fdbe8

---

## 四、AI 协作、WorkBuddy 与搬家迁移

- **Claudian 插件接入新库 ＋ 同步推进旧库迁移的配合方式**
  - 适用症状：新库装了 Claudian，同时要把旧库笔记搬进来，如何分工不乱套
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187880b10e0e1a58
- **WorkBuddy 文献阅读 Skill 如何把生成的 `.md` 自动存进 FLO.W 指定目录**
  - 适用症状：WorkBuddy 其他 Skill 产出的笔记如何按 FLO.W 规则自动落盘到正确目录
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_186f42101bcfdb59
- **如何让 AI 读懂 FLO.W 规则、避免在自己库里会错意乱改**
  - 适用症状：AI 在自己库里乱改结构、对比先读预设 Skill 与不读 Skill 的差异
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_199beca8908e1a5e
- **让外部 AI 接管整理 FLO.W 目录时的注意事项（根目录不能当项目文件夹）**
  - 适用症状：打算把整个 FLO.W 根目录交给外部 AI 建项目改造前的防踩坑提醒
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_18621c692c8d9a5e
- **从 FLO.W Notion 搬家到 FLO.W Obsidian 的实战思路（AI + Notion MCP）**
  - 适用症状：Notion 老用户迁入 Obsidian 版，双边读取 Skill 小批试迁
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_186c965f89cfdb40
- **有了 FLO.W Obsidian 后还要不要保留 FLO.W Notion（定位区别）**
  - 适用症状：比较两套模板覆盖场景差异，决定是否双开或全切
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_18797aa40e4f5ce7

---

## 五、速记、行动页、日历、新版报表、周期模板与剪藏

- **升级后报表里「未完成待办明细」去哪了（已独立到最左侧「行动」入口）**
  - 适用症状：1.0.38+ 升级后在报表里找不到待办清单
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_186628a4de0f1a5c
- **如何把之前未完成的待办快速转到今天**
  - 适用症状：昨日遗留待办顺延到今日行动的操作入口
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_18619883a10f1a4a
- **未读剪藏为何一直显示为空（仅筛选 `Status = Todo`）**
  - 适用症状：信息目录里有剪藏文章，但行动页未读剪藏里看不到
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1986742c29cfdb53
- **0 条剪藏却显示「1 条未设置」、点恢复默认无效（删除出厂 `信息/README.md`）**
  - 适用症状：没有任何剪藏文章仍显示 1 条未设置、重置默认无效
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187f2c1ed54fda4c
- **排了计划日期的任务为什么不出现在日程日历里（须同时设 `任务类型 = 日程`）**
  - 适用症状：填了计划开始/结束日期但日程日历看不到该任务
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19c14f10ed4f5c9a
- **任务总览「日程日历」显示「数据库配置了未知视图类型：calendar」排查**
  - 适用症状：日程日历报错未知视图、排查误删或禁用 `Calendar Bases` 插件
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1845107cad0d9a7d
- **第三方 Day Planner 插件时间线如何联动写入 FLO.W 日笔记**
  - 适用症状：想用 Day Planner 排时间块并与 FLO.W 日笔记联动（目录 `笔记/Log`、格式 `YYYYMMDD - 日笔记`）
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187a14402d8e9c90
- **发送速记提示「找不到周期笔记模板」的恢复步骤**
  - 适用症状：误删日笔记模板后发速记报错，如何恢复默认模板
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1868ab20ac42db51
- **把日笔记类型从 `Log` 改为 `Exp` 后速记日历找不到日笔记的原因**
  - 适用症状：改动周期笔记类型导致速记日历断联
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19aafe1779cfdb59
- **周期笔记模板里写 Obsidian 核心插件日期占位符不生效的原因**
  - 适用症状：在日笔记模板里写 `{{date}}` 或第三方日期模板语法没展开
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19bc4c317d151b4f
- **微信公众号剪藏提示「当前环境异常」的替代剪藏方法**
  - 适用症状：Web Clipper 剪藏微信文章被拦截、改用 Safari 分享剪藏
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19941fe190cf1b48
- **手机端快速调出速记的两种方式，以及安卓/桌面小组件预期说明**
  - 适用症状：想在手机上像 flomo 一样一键速记、询问独立小组件或快捷指令
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1878bba27a0f1bb3

---

## 六、内网离线、存放禁区、性能、名额与产品边界

- **Windows 把笔记库放进 iCloud 导致硬链接失效、改状态不自动移动**
  - 适用症状：Windows 电脑把库放进 iCloud 目录，拖动能改状态但改属性不会自动移动
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1983943eab0f1bbf
- **完全不联网的内网电脑如何使用 FLO.W（1.0.40 内网离线激活与更新）**
  - 适用症状：涉密或内网隔离电脑激活与更新 FLO.W Core
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187c727f194f5a5a
- **Windows 打开 Obsidian 加载 FLO.W 特别慢（Windows Defender 排除目录）**
  - 适用症状：Windows 开机或冷启动加载插件卡慢
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_186576ee57cf9be6
- **笔记库放在 U 盘 exFAT 分区写速记报 `EISDIR` 错误的排查记录**
  - 适用症状：U 盘直接打开库写速记报错，需迁回本机硬盘/NTFS
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19aea510cf0f1a5f
- **macOS 通过 SMB 打开 NAS 上的库自动路由报 `ENOTSUP` 排查记录**
  - 适用症状：直接挂载 NAS SMB 盘打开 Obsidian 导致路由/写入失败
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_19ad38993bcf1ce7
- **同一台电脑开多个 FLO.W 笔记库是否重复占用设备名额**
  - 适用症状：同机开工作库/错题库/个人库，确认只占 1 台电脑名额
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_1990d1fd280f1b90
- **报表字体偏小的缩放调整方式与暂不做独立缩放的原因**
  - 适用症状：觉得报表和速记字体偏小，用 `Cmd/Ctrl + +` 调整全局缩放
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_199a646fb60fdb7d
- **关于为什么暂不开放报表自定义拓展图表的深度产品讨论**
  - 适用症状：希望在 FLO.W 报表里自由扩展自定义图表、了解产品取舍与边界
  - 话题直达：https://applink.feishu.cn/client/thread/open?open_chat_id=oc_c2914e84fc76e0c54e2cd86f0de9ea88&open_thread_id=omt_187948b2214f5a49
