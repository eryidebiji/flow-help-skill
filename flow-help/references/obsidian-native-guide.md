# Obsidian 原生高频操作、Base 筛选语法与官方手册兜底索引

> 本文件用于核对 Obsidian 现行语法与菜单位置。界面中文文案均已对照 **Obsidian `1.15.1`** 实际简体中文界面核准，`.base` 语法均对照 **FLO.W 标准母本**与 **Obsidian 官方中文文档**核验。

---

## 一、Obsidian 数据库（Bases / `.base`）界面操作与真实筛选语法

> **硬禁令**：Obsidian 原生 **Bases（数据库 / `.base`）** 是独立内置功能，使用 YAML 表达式语法；**严禁写成旧版 Dataview 插件的 `TABLE ... FROM ... WHERE ...` 语法！**

### 1. 界面点选入口（零代码就能点出来）
- **切换 / 新建视图**：点数据库左上角当前视图名下拉 → 点 **「添加视图」**（可选表格、卡片、看板 `FLO.W Kanban`、日历 `Calendar Bases` 等；点 **「更改视图」** 可切布局）。
- **设筛选条件**：点数据库右上角 **「筛选器」** → **「添加筛选器」** 或 **「添加筛选器组」**（界面支持「所有视图」全局筛选和「当前视图」单独筛选）。
- **排顺序 / 分组 / 显隐列**：点右上角 **「排序」**（可设分组依据与排序字段）和 **「属性」**（勾选要在表格里显示的列，点 **「添加公式」** 可加计算列）。

### 2. 真实 `.base` 合法表达式速查（写或改自定义 `.base` 时严格照此格式）
- **目录与文件条件**：
  - 在指定文件夹（含子文件夹）：`file.inFolder("任务")`
  - 排除指定文件夹：`'!file.inFolder("工具")'`（注意以 `!` 开头时整行用单引号包住）
  - 仅限精确某一层文件夹（不含子目录）：`file.folder == "任务"`
  - 排除当前笔记自身：`file.path != this.file.path`
  - 按扩展名筛选：`file.ext == "md"`、`file.ext == "base"`、`file.ext == "canvas"`
- **笔记属性条件（FLO.W 多为列表属性）**：
  - 精确匹配列表属性值：`note["FLO.W"] == ["Task"]`、`Status == ["Doing"]`、`笔记类型 == ["Exp"]`、`任务类型 == ["日程"]`
  - 列表包含某链接/某值（兼容单值）：`note["关联项目"].contains(this.file.asLink())` 或 `note["关联项目"] == this.file.asLink()`
  - 非空判断：`"!计划结束.isEmpty()"`、`"!优先级.isEmpty()"`
  - 日期比较：`计划结束 < today()`（逾期）、`计划开始 == today()`
- **双链与当前页引用（嵌入笔记正文时围栏必须是 `` ```base ``，不是 `` ```yaml ``）**：
  - 引用当前所在笔记：`this.file.asLink()`
  - 当前笔记正文双链指向了目标笔记：`this.file.links.contains(file.asLink())`
  - 目标笔记正文双链指向了当前笔记：`file.links.contains(this.file.asLink())`
- **常用视图字段**：`type`（`table` / `cards` / `kanban` / `calendar`）、`name`、`filters`（`and:` / `or:`）、`groupBy`（`property` + `direction: ASC|DESC`）、`groupOrder`（自定义中文分组顺序）、`order`（显示列清单）、`sort`、`startDate` / `endDate`（仅日历视图）。

### 3. 五套高频可抄筛选配方（均不破坏系统主总览）

**配方 A｜新建 `.base` 文件只筛选特定文件夹（排除工具目录）**
```yaml
filters:
  and:
    - file.inFolder("你的文件夹名")
    - '!file.inFolder("工具")'
views:
  - type: table
    name: 全部笔记
    order:
      - file.name
      - file.mtime
    sort:
      - property: file.mtime
        direction: DESC
```

**配方 B｜在 `任务总览.base` 追加「按自定义优先级分组的看板」子视图**
> 提示：中文优先级（如 `高 / 中 / 低`）仅用 `direction: ASC` 会按字序排成「中 / 低 / 高」，须配 `groupOrder` 固定顺序；`Status != ["Done"]` 也会包含空状态任务，如需排除空状态可额外加 `"!Status.isEmpty()"`。
```yaml
  - type: kanban
    name: 优先级看板
    filters:
      and:
        - Status != ["Done"]
        - "!Status.isEmpty()"
        - "!优先级.isEmpty()"
    groupBy:
      property: note.优先级
      direction: ASC
    groupOrder:
      - 高
      - 中
      - 低
    order:
      - file.name
```

**配方 C｜筛选未完成的逾期任务**
```yaml
    filters:
      and:
        - Status != ["Done"]
        - "!计划结束.isEmpty()"
        - 计划结束 < today()
```

**配方 D｜在专题笔记或项目页正文内嵌「关联笔记」表格（围栏必须写 `` ```base ``）**
> 提示：项目页被关联用 `关联项目`，专题笔记（`FLO.W: Note`）被关联用 `关联笔记`，下面配方同时兼容两者、兼容单值与列表并排除当前页自身；如需精简可只留对应字段。
````markdown
```base
views:
  - type: table
    name: 关联笔记
    filters:
      and:
        - this.file.asLink() != null
        - file.path != this.file.path
        - file.inFolder("笔记")
        - note["FLO.W"] == ["Note"]
        - or:
            - note["关联项目"].contains(this.file.asLink())
            - note["关联项目"] == this.file.asLink()
            - note["关联笔记"].contains(this.file.asLink())
            - note["关联笔记"] == this.file.asLink()
            - file.links.contains(this.file.asLink())
    order:
      - file.name
      - 笔记类型
```
````

**配方 E｜专题笔记去重：排除正文已经手动双链整理过的笔记**
- 在配方 D 的 `and:` 下额外加一行：`'!this.file.links.contains(file.asLink())'`，底部表格就只剩尚未收进正文整理的笔记。

---

## 二、Obsidian 笔记属性、双链与全局搜索速查

- **双链必须带 `[[ ]]`**：在「关联领域」「关联项目」等属性栏里直接打纯文本不会建立关联，必须输 `[[` 从候选里点选（或点右侧 FLO.W 面板「添加关联」）。
- **属性下拉只显示已用过的值**：新建领域/项目未在下拉出现属原生机制，用 `[[` 选过一次后以后就会常驻下拉。
- **精准搜残留旧属性（清删掉的示例领域）**：在最左侧放大镜搜索框输入 `[关联领域:旧名字]`，把搜出来的旧笔记对应属性清空即可。
- **快速建待办复选框**：快捷键 `Cmd/Ctrl + L`，或标准 Markdown 写法 `- [ ] 内容`（漏写 `- ` 或空格不会渲染成复选框）。

---

## 三、Obsidian `1.15.1` 真实简体中文设置路径速查

| 用户想做的事 | 真实简体中文入口（Obsidian `1.15.1` 实查） | 防踩坑提示 |
| --- | --- | --- |
| 打开解压后的 FLO.W 完整库 | 左下角库名 → **管理仓库** → **打开本地仓库** | 选最内层 `FLO.W Obsidian` 文件夹，别选外层套壳或 `.dmg` |
| 信任并开启第三方插件 | 首次弹窗点 **「信任仓库作者并启用插件」**；或进 **设置 → 第三方插件** | 出现 **「允许社区插件」** 按钮 = 当前处于受限模式（插件已禁用）；出现 **「安全模式」** 且右侧按钮写 **「开启」** = 当前已允许插件（点它才会重新开启安全模式） |
| 让页面左右铺满不留白 | **设置 → 编辑器 → 限制行宽**（关闭） | 也可以按 `Cmd/Ctrl + P` 搜「切换限制行宽」 |
| 双链搜到 Excel / XMind / HTML | **设置 → 文件与链接 → 检测所有类型文件**（开启） | 同时保持 **忽略文件** 里有 `工具/`，防止 `[[` 冒出 `.json` |
| 核对附件位置与防断链 | **设置 → 文件与链接 → 附件默认存放路径**（应为 `工具/附件`）＋ **始终更新内部链接**（必须保持开启） | 切勿关闭「始终更新内部链接」 |
| 找回消失的最左侧图标栏 | **设置 → 界面 → 显示功能区**（`1.15` 之前版本在「外观」里） | 若只缺「面板/报表/行动」单个图标，去 FLO.W Core 设置查左侧栏图标开关 |
| 调外观颜色、字号（不碰插件） | **设置 → 外观 → CSS 样式代码片段**（点文件夹图标放 `.css` 文件并开启） | 放大报表/速记字体也可直接按 `Cmd/Ctrl + +` |
| 救回单篇改坏的笔记 | **设置 → 核心插件 → 文件恢复 → 快照 → 查看**（或按 `Cmd/Ctrl + P` 搜「打开快照列表」） | 仅对 `.md` 有效；库内误删文件在隐藏目录 `.trash`（Mac 按 `Cmd + Shift + .` 显示） |
| 把剪藏文章远程图片存本地 | 打开文章按 `Cmd/Ctrl + P` → 搜 **「下载当前文件内的所有附件」** | 会自动存进 `工具/附件` 并改写为本地链接 |

---

## 四、Obsidian 原生做法 vs FLO.W 机制对照

- **日笔记模板**：别教用户开 Obsidian 核心插件「模板」去写 `{{date}}`（日笔记由 FLO.W Core 生成，不走核心模板插件），改从右侧面板「动作 → 当前页 → 编辑模板」修改。
- **附件位置**：别按 Obsidian 默认习惯把附件设为「当前文件所在文件夹」，FLO.W 统一放 `工具/附件` 再拖进项目页建立双链。
- **切模式打字**：用户说「点不进去打不了字」，先看右上角书本/铅笔图标是不是停在阅读视图，点一下切回编辑视图即可。

---

## 五、官方帮助手册兜底索引（本地未覆盖或用户要求进一步查资料时优先用）

> **使用规则**：
> 1. 日常回答优先查本 Skill 内置的 `references/`（**不要**频繁联网抓取 `21obsidian.com`）；
> 2. 只有当问题超出本地资料范围、涉及冷门 Obsidian 原生高级语法，或用户明确要求「帮我再查查官方资料 / 给官方手册入口」时，优先从以下已核验官方入口查找或直接指路给用户，绝不凭记忆编造，也别引用过时第三方博客。

### A. Obsidian 官方中文帮助手册（全量对照 Publish 真实索引核验）
- **数据库（Bases）总览**：https://help.obsidian.md/zh/bases
- **创建与嵌入 Base**：https://help.obsidian.md/zh/bases/create-base
- **Base 筛选器与 YAML 语法**：https://help.obsidian.md/zh/bases/syntax
- **Base 全部内置函数**：https://help.obsidian.md/zh/bases/functions
- **Base 视图（表格、卡片等）**：https://help.obsidian.md/zh/bases/views
- **笔记属性（Properties）**：https://help.obsidian.md/zh/properties
- **全局搜索语法**：https://help.obsidian.md/zh/plugins/search
- **Obsidian 官方同步配置与设置**：https://help.obsidian.md/zh/sync/setup ｜ https://help.obsidian.md/zh/sync/settings
- **CSS 样式代码片段**：https://help.obsidian.md/zh/snippets
- **官方浏览器剪藏（Web Clipper）**：https://help.obsidian.md/zh/web-clipper
- **文件恢复快照**：https://help.obsidian.md/zh/plugins/file-recovery
- **第三方社区插件与管理仓库**：https://help.obsidian.md/zh/community-plugins ｜ https://help.obsidian.md/zh/manage-vaults

### B. FLO.W Obsidian 官网核心与互动工具索引（供用户延伸查阅或动手体验）
- **官方完整使用手册目录**：https://21obsidian.com/docs
- **博客与场景实战教程**：https://21obsidian.com/blog
- **买前在线交互体验模拟器**：https://21obsidian.com/sim
- **多端同步工具交互筛选器 & 异常自助排查**：https://21obsidian.com/sync ｜ https://21obsidian.com/sync-check
- **Notion 转 Obsidian 专题页**：https://21obsidian.com/notion-to-obsidian
- **FLO.W Core 历史版本更新日志**：https://21obsidian.com/core-updates
- **老用户优惠说明 & 退款政策**：https://21obsidian.com/pricing#old-user-help ｜ https://21obsidian.com/refund
- **电脑设备解绑后台 & 验证码设密码／忘密码**：https://21obsidian.com/account/devices ｜ https://21obsidian.com/auth/forgot-password

### C. FLO.W Obsidian 官方 B 站视频教程（已核验直达）
- **全系列视频合集入口**：https://space.bilibili.com/130772828/lists/9028625?type=season
- **新手入门 01（10 分钟全流转，最高频）**：https://www.bilibili.com/video/BV1CobH6yEmU
- **教程 01｜打开笔记库与激活插件**：https://www.bilibili.com/video/BV1KSWu6PELT
- **教程 02｜用 iCloud 把笔记库同步到 iPhone**：https://www.bilibili.com/video/BV1gkW362EBc
- **教程 03｜认识文件目录与自定义分区**：https://www.bilibili.com/video/BV1pMWj6LE5s
- **教程 04｜自动路由与自定义规则**：https://www.bilibili.com/video/BV1TKWR6cEfe
- **教程 05｜专题笔记与 6 类笔记区分（06:29 处）**：https://www.bilibili.com/video/BV13DymzSEHK
