---
title: 用百度网盘同步空间实现电脑端 Obsidian 同步
category: blog
url: https://21obsidian.com/blog/obsidian-baidu-netdisk-sync
updated_at: 2026-05-31
---

# 用百度网盘同步空间实现电脑端 Obsidian 同步

> 用百度网盘客户端自带的同步空间功能，在多台电脑之间同步同一个 Obsidian 笔记库。配置前先确认当前百度账号是否具备对应的网盘同步权益。

官网原文：https://21obsidian.com/blog/obsidian-baidu-netdisk-sync
可用小节锚点：`#paid-sync-space`（同步空间机制与权益前提）、`#create-space-then-copy-vault`（配置步骤与路径迁移）、`#check-account-space-and-vault`（未能同步时的排查顺序）、`#for-existing-baidu-desktop-users`（适用场景与方案局限）、`#related-sync-guides`（相关同步方案）

## 同步空间机制与权益前提 {#paid-sync-space}

这套方案直接借用百度网盘客户端自带的「同步空间」，不需要在 Obsidian 里安装任何第三方插件。在电脑底层，Obsidian 笔记库本质就是一个普通文件夹，平时的 Markdown 笔记、图片附件、插件设置和外观样式，全都是硬盘里的真实文件。

需要先说明，百度网盘的「同步空间」属于会员增值权益，不同等级账号在同步容量和实时同步支持上有明显差异。动手配置之前，先在网盘客户端里看一眼当前账号是否已经开通了同步空间，避免白忙活一场。

用百度网盘同步 Obsidian，核心动作主要分三步

- 在电脑上开启百度网盘的同步空间
- 把完整的 Obsidian 笔记库文件夹放进同步空间内部
- 在另一台电脑上等待网盘同步完毕，用 Obsidian 重新定位打开该文件夹

初次配置最容易把同步对象搞混。Obsidian 同步需要针对整个笔记库文件夹，单篇 Markdown 文档只是其中的一小部分。只有把包含 `.obsidian` 配置目录的整套文件夹一起放进同步盘，换到另一台电脑打开时，插件、主题和快捷键才不会凭空丢失。

这套方案适合桌面电脑之间双向互传，无论 Windows 与 Windows、Mac 与 Mac，还是 Windows 与 Mac 跨系统互通都没问题。由于手机端网盘应用不支持本地文件夹的双向对等映射，本方案暂不适用于手机端同步。如果手头有连接手机查阅笔记的刚需，可以优先参考 [Remotely Save 教程](https://21obsidian.com/blog/obsidian-remotely-save-sync) 或 [iCloud 教程](https://21obsidian.com/blog/obsidian-icloud-sync)。

## 配置步骤与路径迁移 {#create-space-then-copy-vault}

先确认两台电脑上的百度网盘客户端登录了同一个百度账号。两端账号要是对不上，文件自然无法互通。

![确认百度网盘登录同一个账号](https://pic.eryinote.com/PicGo/20260519142107-1-01-baidu-same-account.webp)

打开百度网盘客户端，点击左侧功能栏的「同步」选项卡。初次使用时，界面中间会弹出同步空间的初始化向导。

![进入百度网盘同步空间设置](https://pic.eryinote.com/PicGo/20260519142107-2-02-baidu-sync-start.webp)

第一步同步模式选择「普通同步」。这个模式会把云端更新的文件完整下载到本地硬盘。Obsidian 启动和索引都需要高频读写本地文件，保留完整的本地副本，能避免文件只存在于云端而导致的打开延迟与白屏异常。

窗口下方的「实时同步不丢文件，开机自动启动」选项建议保持勾选，确保开机后同步服务在后台保持就绪，省去每次手动启动的繁琐。

![选择百度网盘普通同步模式](https://pic.eryinote.com/PicGo/20260519142107-3-03-baidu-normal-sync.webp)

第二步同步内容选择「全部同步」，让笔记库中的文本、图片以及隐藏的配置文件完整参与双向传输，选好后点击下一步继续。

![选择全部同步](https://pic.eryinote.com/PicGo/20260519142107-4-04-baidu-sync-all.webp)

第三步选择本地同步文件夹的存储盘符。百度网盘会在指定的路径下生成专属的同步目录，后续只有存放在该目录下的文件才会同步到云端。

截图里把路径设在了 `E:\百度同步盘`，初始化完成后，电脑上会生成专属的「百度网盘同步空间」访问入口。

设置完成后，文件管理器侧边栏会出现「百度网盘同步空间」的快捷入口。

![文件管理器里的百度网盘同步空间入口](https://pic.eryinote.com/PicGo/20260519142107-5-05-baidu-sync-space-entry.webp)

点击该快捷入口，就能看到本地同步空间的主目录。

![百度网盘同步空间目录](https://pic.eryinote.com/PicGo/20260519142107-6-06-baidu-sync-space-folder.webp)

把现有的 Obsidian 笔记库完整复制到该目录下。文件夹内应完整包含 Markdown 笔记、附件资源以及 `.obsidian` 配置目录。这一步建议直接复制，旧路径下能完整留下一份未经修改的原始备份，等后续两端同步完全顺畅后再处理旧文件。

![把整个 Obsidian 仓库复制到百度网盘同步空间](https://pic.eryinote.com/PicGo/20260519142107-7-07-copy-vault-into-baidu-sync-space.webp)

文件夹放好后，关键要在 Obsidian 客户端中重新打开同步空间里的这套新路径。如果继续在原有的旧位置编辑，百度网盘根本无法捕获任何改动。

打开 Obsidian 启动面板，点击「打开本地仓库」，选中同步空间里的 `Obsidian` 文件夹。

![在 Obsidian 中打开百度网盘同步空间里的仓库](https://pic.eryinote.com/PicGo/20260519142107-8-08-open-baidu-sync-vault-in-obsidian.webp)

在第二台电脑上同样安装百度网盘并登录相同账号，进入同步面板开启同步空间。

截图演示了从 Windows 同步到 Mac 的界面。反向同步或者在同类系统之间传输，操作逻辑完全一致。

![在另一台电脑上同步同一个百度网盘空间](https://pic.eryinote.com/PicGo/20260519142107-9-09-second-computer-baidu-sync.webp)

等待第二台电脑将云端的笔记库完整拉取到本地后，打开该设备上的 Obsidian 客户端，选择「打开本地仓库」，定位到同步空间内的对应文件夹。

此时两台电脑共用同一套底层数据。在一端保存编辑后，网盘客户端会在后台自动将改动推送到云端并下发至另一端。

后续如果需要查看或迁移同步盘在本地的存储盘符，可以在百度网盘设置里的「同步空间」面板调整。

![查看百度网盘同步空间的本地位置](https://pic.eryinote.com/PicGo/20260519142107-10-10-baidu-sync-location-settings.webp)

实测在普通家庭网络下，停止编辑后数秒内即可完成云端同步，传输响应较为轻快。

不过公有网盘主要面向大文件传输与静态存储，面对数千篇碎片笔记的高频读写，难免会有偶发的同步延迟或文件冲突。

## 未能同步时的排查顺序 {#check-account-space-and-vault}

如果发现两端内容迟迟没有正常同步，可以顺着下面三项逐个排查

- 两台电脑上的百度网盘客户端登录的账号是否完全一致
- 发送端与接收端的网盘客户端是否均已完成传输，没有挂起或暂停
- 两台电脑上的 Obsidian 是否都已经切换到同步空间目录下的新路径，没有留在原硬盘的旧路径

第三项在初次配置时最容易踩坑。可以通过网盘设置中的同步路径反向核对 Obsidian 当前打开的具体目录，确保两边路径完全对齐。

## 适用场景与方案局限 {#for-existing-baidu-desktop-users}

如果你主要在电脑之间使用 Obsidian，并且已经长期使用百度网盘、也开通了可用的同步空间权益，这套方案的上手成本很低。

它不需要安装 Obsidian 第三方插件，也不用自己配置对象存储、WebDAV 或 API 密钥。真正要注意的是路径，让所有电脑都打开百度网盘同步空间里的同一个笔记库。

但它的限制很明确

- 同步空间不是免费能力，使用前要确认账号权益
- 不支持手机端同步
- 不适合多台设备同时频繁编辑
- 遇到冲突文件时需要手动检查
- 对百度网盘客户端的后台运行有依赖

如果需要电脑和手机一起同步，可以优先看 [Remotely Save 方案](https://21obsidian.com/blog/obsidian-remotely-save-sync)；如果只在苹果设备之间同步，直接看 [iCloud 方案](https://21obsidian.com/blog/obsidian-icloud-sync) 即可。

## 相关同步方案 {#related-sync-guides}

- [Obsidian iCloud 同步教程，Mac 与 iPhone 设置方法](https://21obsidian.com/blog/obsidian-icloud-sync)
- [Obsidian Remotely Save 同步教程，腾讯云 COS 配置完整指南](https://21obsidian.com/blog/obsidian-remotely-save-sync)
- [Obsidian 飞牛 NAS 同步教程，WebDAV 与 Remotely Save 配置指南](https://21obsidian.com/blog/obsidian-remotely-save-fn-connect-webdav)
