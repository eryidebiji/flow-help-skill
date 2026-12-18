---
title: Obsidian iPhone 剪藏教程，不装插件用系统分享保存网页
category: blog
url: https://21obsidian.com/blog/obsidian-iphone-share-clipping
updated_at: 2026-11-05
---

# Obsidian iPhone 剪藏教程，不装插件用系统分享保存网页

> 不用装浏览器扩展，在 iPhone 的 Safari 里点「共享」就能把网页文章存进 Obsidian。添加一篇剪藏模板，设置好分享位置，文章会带着来源链接和属性存进 FLO.W 的「信息」文件夹。

官网原文：https://21obsidian.com/blog/obsidian-iphone-share-clipping
可用小节锚点：`#add-template`（一、添加剪藏模板）、`#share-location`（二、设置分享位置）、`#first-article`（三、保存第一篇文章）、`#default-status`（四、剪藏的默认状态）、`#faq`（常见问题）、`#template-missing`（库里找不到「iPhone 文章剪藏」模板）、`#no-obsidian-in-share`（分享菜单里没有 Obsidian）、`#template-not-found`（选模板时搜不到「iPhone 文章剪藏」）、`#properties-missing`（保存后属性没有生成，或者显示成了正文）、`#author-empty`（「作者」一栏是空的）、`#ipad-and-apps`（iPad 或其他 App 能这样剪藏吗）、`#related`（相关指引）

在 iPhone 上看到想保存的文章，可以用系统的分享菜单把它发给 Obsidian，正文和来源链接会一起存进 FLO.W 的「信息」文件夹，之后再慢慢读、整理，或者关联到手头的项目。

这项功能需要 **iOS 18 及以上、Obsidian 1.13.0 及以上**，不用另外安装浏览器剪藏扩展，系统要求见 [Obsidian 官方说明](https://obsidian.md/help/ios)。

## 一、添加剪藏模板 {#add-template}

在 FLO.W 里，收藏的每篇资料都靠笔记开头的几项属性来管理。其中「内容载体」标明它是文章还是视频，`Status` 记录读到了哪一步，「来源」保存原网页的链接。少了这些属性，文章存进库里以后，在主页的「信息总览」表格里就分不清它是什么类型、现在读到了哪一步。

所以在分享之前，我们先准备一篇剪藏模板。它就是一篇提前写好这些属性的普通笔记，以后每次分享网页，Obsidian 都会照着它生成新文章，并自动填入网页链接和作者。

> [!tip] 新下载的库已经自带这篇模板
> 1.0.37 起下载的 FLO.W Obsidian 完整库已经带上这篇模板，路径是 `工具/插件/FLO.W Core/模板/自定义信息模板/iPhone 文章剪藏`，可以跳到[设置分享位置](#share-location)。更早下载的库需要按下面的步骤手动添加一次，只升级 FLO.W Core 插件不会在库里自动补上这篇模板笔记。

添加模板在 iPhone 或电脑的 Obsidian 里操作都可以；如果在电脑上添加，建好后等这篇笔记同步到 iPhone 上的同一个库，再继续下一节。

在文件列表里依次展开 `工具/插件/FLO.W Core/模板`，在「模板」下新建一个名为「自定义信息模板」的文件夹，和原有的「自定义笔记模板」等文件夹放在同一层，最终路径如下。

```text
工具/插件/FLO.W Core/模板/自定义信息模板
```

![在 Obsidian 文件列表里右键「模板」文件夹，选择「新建文件夹」并命名为「自定义信息模板」](https://pic.eryinote.com/PicGo/20261025193533-7-01-iphone-clip-new-folder.png)

在这个文件夹里新建一篇笔记，命名为「iPhone 文章剪藏」。这个名字只用来在分享设置里找到模板，换成自己好认的名字也可以。剪藏文章的标题会从网页带入，保存前还能单独修改。

![在「自定义信息模板」文件夹里新建笔记，命名为「iPhone 文章剪藏」](https://pic.eryinote.com/PicGo/20261025193533-8-02-iphone-clip-new-template-note.png)

接着点笔记右上角的「更多选项」，切换到「源码模式」，直接编辑笔记的原始文本。

![点笔记右上角的「更多选项」，在菜单里选择「源码模式」](https://pic.eryinote.com/PicGo/20261025193533-9-03-iphone-clip-source-mode.png)

把下面的内容完整粘贴进去，开头和结尾的三条短横线都要保留。

```yaml
---
FLO.W:
  - Info
Status:
  - Doing
内容载体:
  - 文章
来源: "{{url}}"
作者: "{{author}}"
捕获意图:
内容梗概:
关联: []
---
```

![在源码模式下把剪藏模板的属性文本粘贴进「iPhone 文章剪藏」笔记](https://pic.eryinote.com/PicGo/20261025193533-10-04-iphone-clip-paste-template.png)

这里预填的三项属性里，`Info` 表示这是一份外部资料，`Doing` 表示正在阅读或处理，「内容载体」把它归为文章。`{{url}}` 和 `{{author}}` 是分享功能的占位符，保存时会分别替换成网页链接和作者（作者能否抓到取决于网页本身有没有提供）。剩下的「捕获意图」「内容梗概」和「关联」先空着，等阅读时再补。

![切回阅读视图后的模板属性，FLO.W 为 Info、Status 为 Doing、内容载体为文章，来源和作者是占位符](https://pic.eryinote.com/PicGo/20261025193533-11-05-iphone-clip-template-properties.png)

## 二、设置分享位置 {#share-location}

在 Safari 打开一篇想收藏的文章，点底部的「页面菜单」，再点「共享」，在分享菜单里选 Obsidian。

![iPhone Safari 里依次点「页面菜单」和「共享」，在系统分享菜单中选择 Obsidian](https://pic.eryinote.com/PicGo/20261025204311-1-06-iphone-clip-open-share.webp)

分享面板打开后，点「保存」左边的位置名称。第一次使用时这里显示「当前仓库」，配置好之后会换成你起的名字，比如图里的「文章剪藏」。

在位置列表底部点「＋」新建一个位置。这个位置会记住文章的保存规则，以后每次分享都按它来。先把「名称」从默认的「收件箱」改成「文章剪藏」，再点「仓库」，选中自己的 FLO.W Obsidian 库并点右上角的勾号确认。

![Obsidian 分享面板里新建保存位置，把名称改为「文章剪藏」并选中自己的 FLO.W Obsidian 库](https://pic.eryinote.com/PicGo/20261025204235-2-07-iphone-clip-new-location.webp)

回到新位置页面，「行为」保持默认的「新建笔记」。点「文件夹」，弹出的目录直接显示库的第一层，「信息」和「笔记」「任务」「项目」等文件夹并排放在一起。点进「信息」文件夹，再点右上角的「打开」确认。

![在分享位置的文件夹选择器里点进「信息」文件夹，再点右上角的「打开」](https://pic.eryinote.com/PicGo/20261025204235-3-08-iphone-clip-choose-folder.webp)

接着点「模板」，在底部弹出的面板里再点一次「模板」，搜索并选中刚才添加的「iPhone 文章剪藏」。回到设置页后，核对下面这五项配置，没问题就点右上角的「保存」。

- 名称填为「文章剪藏」
- 仓库选为自己的 FLO.W Obsidian 库
- 行为保持「新建笔记」
- 文件夹选为「信息」
- 模板选为「iPhone 文章剪藏」，下方的笔记内容保持「全文」

![在分享位置里选择「iPhone 文章剪藏」模板，核对名称、仓库、行为、文件夹和模板五项配置后保存](https://pic.eryinote.com/PicGo/20261025204235-4-09-iphone-clip-choose-template.webp)

以后分享文章时，选择「文章剪藏」这个位置就可以了。

## 三、保存第一篇文章 {#first-article}

回到分享面板，确认位置是「文章剪藏」，看一眼标题和抓到的正文，再点「保存」。

打开 Obsidian，在「信息」文件夹里找到这篇文章，检查顶部的属性是否已按模板生成、「来源」是否带入了原网页链接，以及正文是否完整。

![在分享面板确认位置为「文章剪藏」后保存，文章出现在 iPhone Obsidian 的「信息」文件夹里，属性和来源链接已自动填好](https://pic.eryinote.com/PicGo/20261025204311-2-10-iphone-clip-save-article.webp)

再打开「主页」里的「信息总览」，这篇文章的「内容载体」应该是「文章」，`Status` 是 `Doing`。第一次核对没问题，以后就可以一直沿用这套配置。下图是我在同一个库的电脑版上核对的结果。

![电脑版 Obsidian 主页的「信息总览」表格里，新剪藏的文章归在「文章」分组，状态为 Doing](https://pic.eryinote.com/PicGo/20261025204235-6-11-iphone-clip-info-overview.webp)

有些网页的正文抓不全。遇到这种情况，保留来源链接，回原网页阅读就好。

## 四、剪藏的默认状态 {#default-status}

FLO.W 的信息状态和存放文件夹一一对应。

- `Doing` 对应「信息」根目录，表示正在阅读或处理
- `Todo` 对应「信息/待处理」，表示留待以后处理
- `Done` 对应「信息/已完成」，表示已经读完或整理完

这份模板默认把 `Status` 设为 `Doing`，和分享设置里选的「信息」文件夹对应，新保存的文章会直接归到正在阅读的资料里。修改模板只影响之后保存的文章，已经存下来的不会跟着变。

如果想让剪藏的文章默认存进别的状态，比如留到以后再处理，要同时改两个地方。

- 在剪藏模板里，把 `Status` 改成 `Todo`
- 在分享面板的位置列表里打开「文章剪藏」，把「文件夹」改成「信息/待处理」

## 常见问题 {#faq}

> [!question]- 库里找不到「iPhone 文章剪藏」模板 {#template-missing}
> 1.0.37 之前下载的库不带这篇模板，需要按第一节手动添加一次。只升级 FLO.W Core 插件也不会补上，这些库里没有「自定义信息模板」文件夹是正常的。

> [!question]- 分享菜单里没有 Obsidian {#no-obsidian-in-share}
> 先确认 iPhone 是 iOS 18 及以上，Obsidian 是 1.13.0 及以上，版本不够时分享菜单里不会出现 Obsidian。版本没问题的话，把分享菜单里那一排 App 图标滑到最右边，点「更多」，在列表里找到 Obsidian。

> [!question]- 选模板时搜不到「iPhone 文章剪藏」 {#template-not-found}
> 模板要从位置所选的那个库里挑，先确认「仓库」选的是放了模板的 FLO.W Obsidian 库。如果模板是在电脑上建的，打开 iPhone 上的 Obsidian，在文件列表里确认 `工具/插件/FLO.W Core/模板/自定义信息模板` 下已经有这篇笔记，还没同步过来就等同步完成再选。

> [!question]- 保存后属性没有生成，或者显示成了正文 {#properties-missing}
> 先打开「文章剪藏」这个位置，确认「模板」选的是「iPhone 文章剪藏」。再打开模板笔记切到源码模式，检查开头和结尾的三条短横线是否都在，少了任何一条，这段内容就不会被当成属性。

> [!question]- 「作者」一栏是空的 {#author-empty}
> 作者由网页自己提供，有些网页没有写明作者，这一栏就会空着，需要的话手动补上。

> [!question]- iPad 或其他 App 能这样剪藏吗 {#ipad-and-apps}
> 按 Obsidian 官方说明，iPadOS 18 及以上同样可以用系统分享保存到 Obsidian，YouTube 等 App 的分享按钮也能用。设置方法和本文相同。

## 相关指引 {#related}

- [信息剪藏](https://21obsidian.com/docs/info-clipping)，文章存好以后怎么阅读、整理成笔记
- [笔记属性](https://21obsidian.com/docs/note-properties#info-properties)，剪藏模板里每项信息属性的含义
- [自动路由](https://21obsidian.com/docs/auto-routing)，修改 `Status` 后文件怎么自动换文件夹
- [Obsidian 同步方案对比](https://21obsidian.com/blog/obsidian-sync-methods-comparison)，让电脑和 iPhone 打开同一个库
- [Obsidian Web Clipper 安装教程](https://21obsidian.com/blog/obsidian-web-clipper-setup)，在电脑浏览器上剪藏网页
