---
title: Obsidian 与 Readwise 联动配置
category: blog
url: https://21obsidian.com/blog/obsidian-readwise-sync
updated_at: 2026-05-31
---

# Obsidian 与 Readwise 联动配置

> 说明 Readwise Official 插件的安装授权、网页端导出设置、文件命名规范、正文版式以及 YAML 属性字段配置，把划线高亮有序接入笔记库。

官网原文：https://21obsidian.com/blog/obsidian-readwise-sync
可用小节锚点：`#install-and-connect`（插件安装与服务授权）、`#web-export-settings`（网页端导出格式配置）、`#group-by-category`（分类文件夹整理）、`#export-full-documents`（全文档导出开关）、`#custom-filename`（自定义文件命名）、`#format-notes-and-properties`（正文与属性格式定制）、`#choose-export-range`（同步范围与条目筛选）、`#configure-local-sync`（本地插件端同步控制）、`#start-with-small-sync`（小范围验证再扩大同步）

## 插件安装与服务授权 {#install-and-connect}

平时在 Reader、微信读书或者网页里划线，如果每次都要靠手动复制粘贴搬运，阅读的连贯感很快就会被割裂。官方提供的 `Readwise Official` 插件，就是把这些分散的高亮、批注和文章正文自动拉回本地笔记库的一条通路。如果不熟悉插件安装流程，可以先参考 [Obsidian 最新全平台插件安装教程](https://21obsidian.com/blog/obsidian-plugin-install-guide)。

打开 Obsidian 的社区插件市场，搜索 `Readwise Official` 并点击安装。

![在 Obsidian 社区插件里搜索 Readwise Official](https://pic.eryinote.com/PicGo/20260518213143-1-01-readwise-plugin-search.webp)

安装完成后开启插件，进入插件设置页面，点击顶部的 `Connect` 按钮。

![安装并启用 Readwise Official 插件后点击 Connect](https://pic.eryinote.com/PicGo/20260518213143-2-02-readwise-plugin-connect.webp)

浏览器会自动弹出授权确认页面。登录自己的 Readwise 账号并点击确认授权。

![浏览器显示 Obsidian 已连接 Readwise](https://pic.eryinote.com/PicGo/20260518213143-3-03-readwise-authorization-success.webp)

网页跳转并出现绿色的连接成功提示后，本地 Obsidian 和 Readwise 账号便顺利完成了绑定。

## 网页端导出格式配置 {#web-export-settings}

很多人在 Obsidian 本地找了一圈没发现模板设置，其实 Readwise 把核心的导出控制面板放在了网页端。同步进来的 Markdown 文件排版长什么样、带有哪些属性字段以及如何分类归档，全凭网页后台的几组规则来定。

![Readwise 网页端导出设置总览](https://pic.eryinote.com/PicGo/20260518213143-4-04-readwise-export-settings.webp)

### 分类文件夹整理 {#group-by-category}

开启这个开关后，Readwise 会按内容形态在本地自动分流出四个二级子文件夹。

- 书籍笔记归入 `Books`
- 网络长文归入 `Articles`
- 社交推文归入 `Tweets`
- 播客音频归入 `Podcasts`

输入框中的名称支持自定义，可以根据日常阅读习惯修改为书籍、长文、推文等中文名称。

如果关闭开关，插件不会额外创建分类子文件夹，所有同步进来的文档会统一平铺在插件指定的主目录中，更适合习惯用单层收件箱或依赖属性过滤的场景。

![关闭分类文件夹后内容同步到总文件夹](https://pic.eryinote.com/PicGo/20260518213143-5-05-readwise-category-folders-off.webp)

### 全文档导出开关 {#export-full-documents}

平时读长文做笔记，最怕的是把网页原文不加筛选地整篇搬进库里，久而久之把本地笔记库塞满二手材料。这项设置就是用来掌控同步颗粒度的。

如果平时只关心自己在阅读过程中划过的高亮句子和写的批注，保持该开关关闭即可。

开启后，Readwise 会把 Reader 里读过的整篇文章完整导出。对于需要保留完整原始材料做深度精读的长文，可以按需开启。

![Export All Reader Documents 设置项](https://pic.eryinote.com/PicGo/20260518213143-6-06-readwise-export-all-reader-documents.webp)

### 自定义文件命名 {#custom-filename}

关闭开关时，插件采用默认命名。开启后，可以使用变量按需组装每篇笔记的文件名。

`File name` 负责控制普通高亮笔记的命名。直接填入 `{{title}}`，代表沿用文章原本的标题作为文件名。

![Readwise 自定义高亮笔记文件名设置](https://pic.eryinote.com/PicGo/20260518213143-7-07-readwise-file-name-setting.webp)

`Full Document Text file name` 控制导出的全文文件命名，只有在前面开启了全文档导出后才会生效。若开启了全文导出，建议为全文文件名增加标识，避免与高亮笔记重名。

![Readwise 全文文件名设置](https://pic.eryinote.com/PicGo/20260518213143-8-08-readwise-full-document-file-name-setting.webp)

命名中支持使用 `{{title}}`、`{{author}}`、`{{category}}` 等模板变量，同步时系统会自动解析并替换为真实的作者、标题与抓取内容。

### 正文与属性格式定制 {#format-notes-and-properties}

`Page title` 决定正文第一行是否自动插入大标题。许多人的 Obsidian 开启了「显示行内标题」，如果这里依然保留默认的 `# {{ title }}`，进入笔记就会看到两个一模一样的大标题叠在一起。若不希望正文重复出现大标题，将该输入框清空即可。

![Readwise Page title 格式设置](https://pic.eryinote.com/PicGo/20260518213143-9-09-readwise-page-title-format.webp)

`Page metadata` 负责在正文中打印作者、链接与标签等信息。如果打算统一把这些信息收拢到文件顶部的属性面板中，该区域直接留空，能避免元数据在正文上方以杂乱的纯文本重复出现。

![Readwise Page metadata 格式设置](https://pic.eryinote.com/PicGo/20260518213143-10-10-readwise-page-metadata-format.webp)

`Highlights header` 控制高亮列表上方的二级小标题。默认模板会带上一串时间戳提示，如果追求清爽整洁，可以将其设定为纯文本的二级标题。

```text
## Highlights
```

如果希望正文直接陈列高亮内容、不需要额外的过渡小标题，将此项留空即可。

![Readwise Highlights header 格式设置](https://pic.eryinote.com/PicGo/20260518213143-11-11-readwise-highlights-header-format.webp)

`Highlight` 决定单条划线段落与批注的呈现排版，包含原文引文、返回 Reader 原文的跳转定位符以及个人思考批注。初次配置建议保留官方默认格式，等阅读量累积后再根据排版喜好微调。

![Readwise Highlight 格式设置](https://pic.eryinote.com/PicGo/20260518213143-12-12-readwise-highlight-format.webp)

`Full Document Text Link` 负责在高亮笔记中嵌入一条跳转到对应全文文件的超链接。平时如果不做全文联动，可以直接留空。

![Readwise Full Document Text Link 格式设置](https://pic.eryinote.com/PicGo/20260518213143-13-13-readwise-full-document-link-format.webp)

`Full Document Text` 负责控制全文内容的排版样式，同样仅在启用全文导出时生效。

![Readwise Full Document Text 格式设置](https://pic.eryinote.com/PicGo/20260518213143-14-14-readwise-full-document-text-format.webp)

`YAML front matter` 是整套配置中最核心的模块，用于为每一篇生成的 Markdown 文档自动注入顶部属性字段。输入框内无需填写首尾的三道减号，直接写入键值对逻辑即可。

![Readwise YAML front matter 格式设置](https://pic.eryinote.com/PicGo/20260518213143-15-15-readwise-yaml-frontmatter-format.webp)

日常使用可以参考以下配置模板，同步后的文档会自动挂载规范的标题、来源、作者与内容类型，方便后续在 Base 表格中直接按维度透视，免去手动补齐字段的重复劳动。

```yaml
title: '{% if category == 'tweets' %}{{author|replace("'", "''")|replace('@','')|replace(' on Twitter','')}} - {{book_id}}{% else %}{{ title|replace("'", "''") }}{% endif %}'
source: '{{ url|replace("'", "''") }}'
author: '{{ author|replace("'", "''") }}'
内容载体: {% if source == 'youtube' or (url and ('youtube.com' in url or 'youtu.be' in url)) %}视频{% elif category == 'articles' %}文章{% elif category == 'tweets' %}帖子{% elif category == 'books' %}书籍{% elif category == 'podcasts' %}播客{% else %}文章{% endif %}
Status: Todo
捕获意图:
内容梗概:
关联去向:
```

这套属性模板重点兼顾了中文检索和后续整理的习惯。

- 针对推文标题做了清洗，推特通常没有固定标题，直接提取正文容易导致文件名过长，这里用作者名搭配编号保持整齐
- 来源链接与作者名统一沉淀在属性中，查阅回溯时一目了然
- 将 Readwise 的底层英文分类映射为更符合中文直觉的内容载体字段，并将 YouTube 链接自动归入视频类型
- 状态预设为 Todo，所有新进入库内的材料统一作为待阅待办资产，方便后续安排时间二次研读与提炼

同步到 Obsidian 客户端后的实际属性效果如下图所示。

![Readwise 同步到 Obsidian 后的属性字段效果](https://pic.eryinote.com/PicGo/20260518213143-16-16-readwise-synced-note-properties.webp)

`Sync notification` 负责在每次同步后生成日志文档，记录增量变更明细。如果不想在库里多出一批琐碎的临时日志文件，保持关闭即可。

![Readwise Sync notification 设置](https://pic.eryinote.com/PicGo/20260518213143-17-17-readwise-sync-notification-format.webp)

### 同步范围与条目筛选 {#choose-export-range}

开启内容筛选开关后，支持精准划定同步的时间跨度与条目上限，例如只同步最近一周的新增内容，或者只导出最新的 100 条高亮，也支持在列表下方手动逐篇勾选具体书籍。

![Readwise 选择需要导出的内容范围](https://pic.eryinote.com/PicGo/20260518213143-18-18-readwise-export-selection.webp)

初次把 Readwise 接入 Obsidian 时，非常建议先在这里挑选两三篇熟悉的文章做小范围测试，确认排版和属性完全合心意后，再放开全量同步。

## 本地插件端同步控制 {#configure-local-sync}

在 Obsidian 客户端内打开 Readwise 插件面板，主要负责管理本地文件的存放目录与后台拉取频率。

![Obsidian Readwise 插件端同步设置](https://pic.eryinote.com/PicGo/20260518213143-19-19-readwise-obsidian-plugin-settings.webp)

面板中有几项与日常使用密切相关的选项。

- `Customize base folder` 设定同步内容在笔记库内部的根存放目录，可以指定到常用的收件箱或阅读素材文件夹
- `Configure resync frequency` 与 `Sync automatically when Obsidian opens` 控制后台静默同步的频次与软件开机时的触发时机
- `Resync deleted files` 建议保持关闭，避免此前在本地主动清理过的废弃笔记在后续同步中被重新拉回

首次配置完成后，先点击面板最上方的 `Initiate Sync` 按钮手动触发一轮同步。在文件列表里点开新生成的笔记，检查目录结构、属性字段与高亮排版是否符合预期，确认顺畅后再开启全量自动运行。

## 小范围验证再扩大同步 {#start-with-small-sync}

Readwise 联动适合已经长期使用 Readwise 或 Reader 的人。对于普通 Obsidian 用户来说，先把剪藏内容顺畅放进笔记库，比一次性追求完整自动化更重要。

建议先同步少量内容，检查文件夹、属性字段和正文格式，确认这些都符合自己的整理习惯后，再扩大同步范围。特别是推文帖子和全文导出，先测试几条，因为这两类最容易产生重复文件。
