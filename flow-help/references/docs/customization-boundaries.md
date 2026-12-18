---
title: 哪些能改，哪些不能改
category: doc/general
url: https://21obsidian.com/docs/customization-boundaries
updated_at: 2026-12-11
---

# 哪些能改，哪些不能改

> 调整文件夹、笔记属性、数据库视图、模板与插件设置前先查这一页，分清哪些改动会断开系统联动，哪些可以放心修改。

官网原文：https://21obsidian.com/docs/customization-boundaries
可用小节锚点：`#vault-root`（笔记库根目录）、`#explorer`（左侧文件列表与分区）、`#home-bases`（主页数据库与视图）、`#properties`（笔记属性、状态与正文）、`#auto-routing`（新增自定义状态与笔记类型）、`#area`（领域文件夹与关联页）、`#templates`（模板与日笔记固定小节）、`#quick-buttons`（侧边栏快捷按钮与标签）、`#obsidian-settings`（外观主题、插件与 Obsidian 设置）、`#config-sync`（系统配置目录与多端同步）、`#ai-repair`（AI 协作文件与改错恢复）

FLO.W Core 没有中英文后台映射层，核心属性名和英文状态值改名后会断开联动，中文适合用在分区名、标题、标签、新建视图与新增分类里。

下文各图均按红黄绿三色标注，繁体用户见 [繁体中文使用](https://21obsidian.com/docs/traditional-chinese)。

（配图说明：自己写的内容可以改，系统按字面读取的保持原样）

## 笔记库根目录 {#vault-root}

给笔记库改名或移动位置，都在 Obsidian 的「管理仓库」里操作，做法见 [存储位置](https://21obsidian.com/docs/vault-location) 与 [旧库迁入](https://21obsidian.com/docs/vault-migration)。

（配图说明：笔记库名称和预设说明文件可以改，.obsidian 与八个预设目录不能动）

## 左侧文件列表与分区 {#explorer}

项目与信息下的状态子目录同样不能改，也不要在访达或资源管理器里绕过插件修改，否则重启后会重新生成空目录。

未在自动路由登记的子目录里，右侧「当前页」按钮会收起，做法见 [文件目录](https://21obsidian.com/docs/file-directory) 与 [自动路由](https://21obsidian.com/docs/auto-routing)。

（配图说明：分区名到设置里改，八个预设目录与状态目录不能改，自建分区和目录可以改）

## 主页数据库与视图 {#home-bases}

误改报表默认视图名称会导致点击报表报错，可以按指引重新绑定。

分类子目录下的十六个 `.base` 文件也可以自由调整，做法见 [视图组织](https://21obsidian.com/docs/view-organization) 与 [绑定视图丢失处理](https://21obsidian.com/docs/faq#report-view-missing)。

（配图说明：七个主页数据库与锁定总览视图不能改，报表默认视图不建议改，新建视图与列排序可以改）

## 笔记属性、状态与正文 {#properties}

核心属性的数据类型不能改动，例如不要把列表改为文本。

领域报表只统计文档与领域本体之间的直接双链，关联属性不要改为纯文本，做法见 [笔记属性](https://21obsidian.com/docs/note-properties)、[添加属性](https://21obsidian.com/docs/add-properties) 与 [关联逻辑](https://21obsidian.com/docs/relation-resolution)。

（配图说明：标题、正文与自定义属性可以改，预设属性名与核心英文值维持原样，关联双链不可改纯文本）

## 新增自定义状态与笔记类型 {#auto-routing}

自动路由里虽然能点开修改 `Todo`、`Doing`、`Done`，但改成中文会同时断开标记完成、报表进度、今日行动、未读剪藏、状态图与看板六处联动。

需要中文状态或分类时点击下方「添加路由」新增，做法见 [自动路由](https://21obsidian.com/docs/auto-routing)。

（配图说明：内置 Todo、Doing、Done 与 Log 路由不要改值，新增路由规则可用中文状态）

## 领域文件夹与关联页 {#area}

关联数据库底层的过滤条件也要保持原样，领域改名仅在电脑端设置里提供。

操作步骤见 [领域构筑](https://21obsidian.com/docs/area-management) 与 [领域结构](https://21obsidian.com/docs/area-structure)。

（配图说明：领域文件夹、本体与四个关联页不能直接改删，改名修复与归档到设置里操作）

## 模板与日笔记固定小节 {#templates}

编辑模板时保留日笔记里的「快速捕捉」「今日打卡」标题、速记块头，以及自定义项目模板里的预设任务分隔块。

做法见 [创建模板](https://21obsidian.com/docs/create-template)、[预设项目任务](https://21obsidian.com/docs/preset-project-tasks)、[速记](https://21obsidian.com/docs/quick-capture) 与 [每日打卡](https://21obsidian.com/docs/daily-check-in)。

（配图说明：默认模板路径与目录名不能改，正文修改与自定义模板新建通过面板完成）

## 侧边栏快捷按钮与标签 {#quick-buttons}

正文里的 `#标签` 和 `tags` 属性不参与系统路由或统计，按习惯使用或留空都可以，按钮定制见 [快捷按钮](https://21obsidian.com/docs/quick-buttons)。

（配图说明：插入笔记属性按钮支持右键自定义、归档或新建）

## 外观主题、插件与 Obsidian 设置 {#obsidian-settings}

关闭「始终更新内部链接」会让改名后的双链全部失效，默认新建位置修改时请指向普通目录。

不用日程日历时可以关闭 `Calendar Bases`，说明见 [插件兼容](https://21obsidian.com/docs/plugin-compatibility) 与 [附件管理](https://21obsidian.com/docs/attachment-management)。

（配图说明：主题外观、默认新建位置与附件目录可以改，始终更新内部链接与核心插件不能关）

## 系统配置目录与多端同步 {#config-sync}

多端同步只选一套方案，同一个笔记库叠加两种同步工具极易造成文件冲突。

配置与容灾做法见 [同步总览](https://21obsidian.com/docs/sync-overview)、[同步设置](https://21obsidian.com/docs/sync-settings) 与 [笔记库备份](https://21obsidian.com/docs/vault-backup)。

（配图说明：配置目录里的系统 JSON 文件不要删改移走，警示说明文件建议保留）

## AI 协作文件与改错恢复 {#ai-repair}

AI 目录里的修改不会被插件更新覆盖，用法见 [AI 辅助](https://21obsidian.com/docs/ai-assist)。

改错后先点击「体检并修复」或领域「修复」，单篇误改用「文件恢复」，大范围改动用整库备份回滚，做法见 [笔记库备份](https://21obsidian.com/docs/vault-backup) 与 [常见问题](https://21obsidian.com/docs/faq)。

（配图说明：AI 目录里的规则与技能可以自由修改，改错后可在设置里运行体检并修复）
