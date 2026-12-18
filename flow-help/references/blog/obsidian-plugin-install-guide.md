---
title: Obsidian 2026 最新全平台插件安装教程，官方市场、BRAT 和手机端一次讲清楚
category: blog
url: https://21obsidian.com/blog/obsidian-plugin-install-guide
updated_at: 2026-05-31
---

# Obsidian 2026 最新全平台插件安装教程，官方市场、BRAT 和手机端一次讲清楚

> 这篇教程会说明 Obsidian 插件的几种来源，以及在电脑端、手机端安装社区插件、用 BRAT 安装 GitHub 插件的完整流程。

官网原文：https://21obsidian.com/blog/obsidian-plugin-install-guide
可用小节锚点：`#desktop`（电脑端安装教程）、`#marketplace`（方法一：安装官方市场插件）、`#brat`（方法二：使用 BRAT 安装 GitHub 插件）、`#mobile`（手机端安装教程）、`#faq`（常见问题）、`#plugin-not-found`（为什么我搜不到插件？）、`#plugin-not-working`（安装了插件为什么没有效果？）、`#github-plugin-safety`（GitHub 插件安全吗？）、`#related`（站内插件教程合集）

很多 Obsidian 教程都会提到「安装某某插件」，但插件来源不完全一样。

Templater、Dataview、Calendar、Excalidraw 这类插件，可以直接在 Obsidian 的社区插件市场里搜索安装。有些插件还没有进入官方市场，作者只发布在 GitHub 上，这类插件通常需要借助 BRAT 安装。

这篇会按电脑端、BRAT 和手机端分别说明安装流程。

## 电脑端安装教程 {#desktop}

Mac 和 Windows 电脑端 Obsidian 的入口基本一致，界面细节可能略有不同。

### 方法一：安装官方市场插件 {#marketplace}

1. 进入 Obsidian 的「设置」页面，打开「第三方插件」选项。第一次使用第三方插件时，需要先关闭安全模式，才能安装社区插件。

![Obsidian 电脑端关闭安全模式](https://pic.eryinote.com/PicGo/20260518214339-2-010-obsidian-plugin-install-guide-desktop-disable-safe-mode.webp)

2. 关闭安全模式之后，回到「第三方插件」页面，找到「社区插件市场」，点击右侧的「浏览」按钮。

![进入 Obsidian 社区插件市场](https://pic.eryinote.com/PicGo/20260518214339-3-011-obsidian-plugin-install-guide-desktop-browse-community-plugins.webp)

3. 进入社区插件市场后，可以在顶部搜索框里输入插件名称。

![在 Obsidian 社区插件市场搜索插件](https://pic.eryinote.com/PicGo/20260518214339-4-012-obsidian-plugin-install-guide-desktop-search-plugin.webp)

4. 以 Templater 为例，在搜索框输入「Templater」，然后在搜索结果里点击对应的插件卡片。

![搜索并打开 Templater 插件](https://pic.eryinote.com/PicGo/20260518214339-5-013-obsidian-plugin-install-guide-desktop-templater-result.webp)

5. 进入插件详情页后，确认插件名称、作者和 GitHub 仓库地址没有问题，再点击「安装」。

![安装 Obsidian 社区插件](https://pic.eryinote.com/PicGo/20260518214339-6-014-obsidian-plugin-install-guide-desktop-install-plugin.webp)

6. 安装完成后，按钮会变成「启用」。点击「启用」之后，这个插件才会真正开始工作。

![启用 Obsidian 社区插件](https://pic.eryinote.com/PicGo/20260518214339-7-015-obsidian-plugin-install-guide-desktop-enable-plugin.webp)

### 方法二：使用 BRAT 安装 GitHub 插件 {#brat}

如果插件没有进入官方市场，教程里给的是 GitHub 仓库地址，就可以用 BRAT 安装。

BRAT 自己也是一个 Obsidian 插件，需要先从社区插件市场安装 BRAT，再用它安装其他 GitHub 插件。

1. 先在社区插件市场里搜索「BRAT」，然后点击 BRAT 插件卡片。

![在 Obsidian 社区插件市场搜索 BRAT](https://pic.eryinote.com/PicGo/20260518214339-8-016-obsidian-plugin-install-guide-brat-search-plugin.webp)

2. 进入 BRAT 插件详情页后，点击「安装」。BRAT 的作用是帮助你从 GitHub 仓库安装插件，尤其适合安装测试版插件。

![安装 BRAT 插件](https://pic.eryinote.com/PicGo/20260518214339-9-017-obsidian-plugin-install-guide-brat-install-plugin.webp)

3. 安装完成后，点击「启用」，让 BRAT 插件开始工作。

![启用 BRAT 插件](https://pic.eryinote.com/PicGo/20260518214339-10-018-obsidian-plugin-install-guide-brat-enable-plugin.webp)

4. 启用后，左侧边栏会出现 BRAT 的图标。点击这个图标，就可以打开 BRAT 的操作入口。

![打开 BRAT 插件入口](https://pic.eryinote.com/PicGo/20260518214339-11-019-obsidian-plugin-install-guide-brat-sidebar-icon.webp)

5. 在 BRAT 的命令列表里，选择「Plugins: Add a beta plugin for testing」。这个命令的意思是添加一个用于测试的插件。

![选择 BRAT 添加测试插件命令](https://pic.eryinote.com/PicGo/20260518214339-12-020-obsidian-plugin-install-guide-brat-add-beta-command.webp)

6. 在弹出的窗口里，粘贴插件的 GitHub 仓库地址。版本位置一般保持「Latest version」即可。确认下方勾选了「Enable after installing the plugin」，最后点击「Add plugin」，BRAT 就会安装并启用这个 GitHub 插件。

![用 BRAT 添加 GitHub 插件仓库](https://pic.eryinote.com/PicGo/20260518214339-13-021-obsidian-plugin-install-guide-brat-add-github-plugin.webp)

## 手机端安装教程 {#mobile}

手机端 Obsidian 也可以安装插件，整体流程和电脑端一致。先进入「第三方插件」，关闭安全模式，再进入社区插件市场搜索、安装和启用插件。

1. 在手机端 Obsidian 首页，点击右下角的设置按钮，进入「设置」。然后找到「第三方插件」，点击进入。

进入第三方插件页面后，点击「关闭安全模式」。关闭后，手机端才可以安装社区插件。

![Obsidian 手机端关闭安全模式](https://pic.eryinote.com/PicGo/20260518214339-14-022-obsidian-plugin-install-guide-mobile-disable-safe-mode.webp)

2. 安全模式关闭后，点击「社区插件市场」里的「浏览」，进入插件市场。

在搜索框输入插件名称，比如「Templater」。找到对应插件后，进入详情页，点击「安装」。安装完成后，再点击「启用」。

![Obsidian 手机端安装并启用插件](https://pic.eryinote.com/PicGo/20260518214339-15-023-obsidian-plugin-install-guide-mobile-install-plugin.webp)

安装插件之后，建议再检查一次启用状态：

1. 回到「设置」里的「第三方插件」
2. 找到「已安装插件」
3. 确认插件右侧开关已经打开
4. 如果插件有自己的设置页，再进入插件设置继续配置

只安装不启用，插件不会工作，很多新手都会卡在这一步。

## 常见问题 {#faq}

> [!question]- 为什么我搜不到插件？ {#plugin-not-found}
> 常见原因有三种：
>
> 1. 插件名称拼写不对
> 2. 插件没有进入官方市场
> 3. 插件已经下架或改名
>
> 如果官方市场搜不到，但教程提供了 GitHub 地址，可以尝试用 BRAT 安装。

> [!question]- 安装了插件为什么没有效果？ {#plugin-not-working}
> 安装之后还需要点击「启用」。只安装不启用，插件不会工作。有些插件启用后还要单独配置，比如设置模板文件夹、快捷键、命令入口。

> [!question]- GitHub 插件安全吗？ {#github-plugin-safety}
> GitHub 插件也属于第三方插件。安装前最好看一下作者、更新日期、下载量、说明文档和仓库活跃度。来源不清楚、长期不更新、没有说明文档的插件，不建议随便安装。

## 站内插件教程合集 {#related}

插件装好后，可以继续看这几篇配置教程：

- [Obsidian 与 Readwise 联动教程：剪藏、高亮和属性字段设置指南](https://21obsidian.com/blog/obsidian-readwise-sync)
- [Obsidian Remotely Save 同步教程：腾讯云 COS 配置完整指南](https://21obsidian.com/blog/obsidian-remotely-save-sync)
- [Obsidian 飞牛 NAS 同步教程：WebDAV + Remotely Save 配置指南](https://21obsidian.com/blog/obsidian-remotely-save-fn-connect-webdav)
