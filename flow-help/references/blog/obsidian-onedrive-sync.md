---
title: 用 Remotely Save 与 OneDrive 实现多端同步
category: blog
url: https://21obsidian.com/blog/obsidian-onedrive-sync
updated_at: 2026-09-29
---

# 用 Remotely Save 与 OneDrive 实现多端同步

> 用 Remotely Save 插件连接微软 OneDrive 个人版，在 Mac、Windows、iPhone 和安卓之间搭建一套低成本的 Obsidian 多端同步。

官网原文：https://21obsidian.com/blog/obsidian-onedrive-sync
可用小节锚点：`#how-sync-works`（网盘中转同步机制）、`#setup`（配置步骤）、`#sign-in-to-onedrive`（注册与登录 OneDrive）、`#install-remotely-save`（安装 Remotely Save）、`#setup-first-mac-vault`（电脑端完成授权）、`#check-onedrive-vault-folder`（检查云端应用目录）、`#sync-to-other-devices`（移动端与多设备接入）、`#who-its-for`（适用场景与方案权衡）、`#faq`（常见疑问与排查）、`#企业版与学校账号兼容性`（企业版与学校账号兼容性）、`#云端应用文件夹改名影响`（云端应用文件夹改名影响）、`#同步连接失败的排查顺序`（同步连接失败的排查顺序）、`#other-sync-methods`（相关同步方案）

## 网盘中转同步机制 {#how-sync-works}

这套方案通过 Obsidian 同步插件 Remotely Save 连接微软 OneDrive 个人版。先把第一台电脑上的笔记库上传到云端，其他设备再登录同一个微软账号，把笔记完整拉取下来。

Remotely Save 会同步整个 Vault 文件夹里的所有笔记、附件与配置。动手配置之前，先给手头的笔记库随手打个压缩包存好。如果第一次接触网盘同步，建议先拿一个空白测试库把流程跑顺，心里有底了再搬主力笔记。

## 配置步骤 {#setup}

### 注册与登录 OneDrive {#sign-in-to-onedrive}

这套同步需要一个可以正常使用的微软 OneDrive 个人版账号。如果手头已经有微软账号可以直接登录，还没有的话可以在微软官网花两分钟注册一个。

打开微软官方的 OneDrive 网页端登录入口，输入账号密码登录。如果还没有账号，点击输入框下方的创建账号链接直接注册。

![OneDrive 登录页创建账号入口](https://pic.eryinote.com/PicGo/20260527161113-1-01-onedrive-login-create-account.webp)

### 安装 Remotely Save {#install-remotely-save}

在需要参与同步的设备上装好 Remotely Save 插件。如果还没在 Obsidian 里装过第三方社区插件，可以先看这篇 [Obsidian 最新全平台插件安装教程](https://21obsidian.com/blog/obsidian-plugin-install-guide)。

插件装好并启用后，打开 Remotely Save 的设置面板，把第一项「选择远程服务」切到 `OneDrive（个人版）`。

![Remotely Save 选择 OneDrive 个人版](https://pic.eryinote.com/PicGo/20260527161113-2-02-remotely-save-select-onedrive.webp)

### 电脑端完成授权 {#setup-first-mac-vault}

这里以 Mac 为例先配置首台设备的笔记库。选好 OneDrive 个人版后，直接点击下方的「鉴权」按钮。

![Remotely Save 点击鉴权按钮](https://pic.eryinote.com/PicGo/20260527161113-3-03-remotely-save-auth-button.webp)

点击鉴权后，Obsidian 会尝试自动唤醒默认浏览器打开微软授权页。如果浏览器没有自动弹出来，点击弹窗里的复制链接按钮，手动粘贴到浏览器地址栏回车打开。

![复制 OneDrive 授权链接](https://pic.eryinote.com/PicGo/20260527161113-4-04-copy-auth-url.webp)

在浏览器里确认登录的是自己的微软账号，页面会列出 remotely-save 申请的文件访问权限，确认无误后点击「接受」。

![微软授权 remotely-save 访问 OneDrive](https://pic.eryinote.com/PicGo/20260527161113-5-05-microsoft-accept-permission.webp)

授权完成后浏览器会自动跳回 Obsidian，界面右上角会提示正在连接 OneDrive。如果长时间卡在正在连接的提示上，通常是因为云端还没有自动生成对应的目录，可以先按下一节检查云端文件夹结构。

![Obsidian 正在连接 OneDrive](https://pic.eryinote.com/PicGo/20260527161113-6-06-obsidian-connecting-onedrive.webp)

### 检查云端应用目录 {#check-onedrive-vault-folder}

在浏览器中登录 OneDrive 网页版，进入「我的文件」下的「应用」目录，能看到一个名为 `remotely-save` 的文件夹。

![OneDrive 应用文件夹里的 remotely-save](https://pic.eryinote.com/PicGo/20260527161113-7-07-onedrive-remotely-save-folder.webp)

点进 `remotely-save` 文件夹，检查里面有没有和本地笔记库同名的子目录。比如本地库名叫 `FLO.W Obsidian`，这里就应该有一个同名的 `FLO.W Obsidian` 文件夹。如果已经存在就直接保留，如果没有看到，手动新建一个同名文件夹即可。

云端的完整目录层级如下。

```text
OneDrive
└── 应用
    └── remotely-save
        └── FLO.W Obsidian
```

这个文件夹是插件在微软云端存放同步数据的专属空间。如果刚才遇到授权后一直卡住的情况，在网页端手动补齐这个同名文件夹，重新点击鉴权通常就能顺利连上。

目录就位后，回到电脑端 Obsidian，点击左侧边栏的 Remotely Save 同步图标，先手动执行一次全量上传。等右下角提示同步完成且没有报错，再进入插件设置开启自动运行，建议设置成每 10 分钟自动同步一次，并勾选启动 30 秒后自动同步。

![Remotely Save 自动运行设置](https://pic.eryinote.com/PicGo/20260527161113-8-08-remotely-save-auto-run.webp)

### 移动端与多设备接入 {#sync-to-other-devices}

要在第二台电脑或者手机上接入同步，先在 Obsidian 里新建一个空白文件夹作为新库，库的名字一定要和第一台电脑上的完全一致。比如电脑上叫 `FLO.W Obsidian`，新设备上也输入 `FLO.W Obsidian`，这样 Remotely Save 才会自动找准云端的同一个目录。

![Windows 新建 Obsidian 同步文件夹](https://pic.eryinote.com/PicGo/20260527161113-9-09-windows-create-empty-vault-folder.webp)

进入这个新建的空白库后，按相同的步骤完成配置。

1. 安装并启用 Remotely Save 插件
2. 远程服务选择 `OneDrive（个人版）`
3. 登录同一个微软个人账号完成网页授权
4. 点击左侧同步图标手动拉取一次，把云端内容完整同步到本地

Windows、iPhone 和安卓设备都走这同一套流程。手机端初次打开如果有读取本地存储的系统权限弹窗，点击允许即可。

如果笔记库里同时在使用 FLO.W Core 并开启了配置文件夹同步，在新设备初次拉取完成后，先在设置里关闭受限模式，手动开启 FLO.W Core，随后再点一次同步。这是因为刚建的空白库默认处于安全受限状态，初次同步可能把未开启插件的状态同步到云端，导致其他设备上的插件也被连带关闭。遇到这种情况不用慌，直接在对应设备的第三方插件列表里重新开启即可。

平时在多台设备之间轮流写笔记，换到下一台电脑或手机前，随手点一下同步拉取最新进度，就能避开两头同时编辑同一篇笔记产生的冲突副本。

## 适用场景与方案权衡 {#who-its-for}

OneDrive 个人版自带 5GB 免费空间，放纯文字 Markdown 笔记和日常配图完全够用。但如果库里存了大量无损原图、录音素材或者几十兆起步的 PDF 文档，需要偶尔留意一下网盘的剩余空间。

这套方案很适合手头已有微软账号、想在 Mac、Windows、iPhone 和安卓之间低成本打通同步的朋友。只要设备能装插件、能正常访问微软服务，各端就能跑同一套逻辑，几乎没有金钱成本。

相比自己折腾 WebDAV 服务器或者配置 Syncthing 穿透，直接借用 OneDrive 省去了维护网络环境的心智负担。不过网盘同步本质上是定时轮询，做不到 LiveSync 那样敲完字秒级同步的连贯感。如果平时只是下班合上电脑、偶尔在手机上翻看查阅，每隔几分钟自动轮询一次已经足够应付日常节奏。

## 常见疑问与排查 {#faq}

### 企业版与学校账号兼容性 {#企业版与学校账号兼容性}

这篇教程只适用于 OneDrive 个人版。学校或公司分配的微软 365 商业账号通常开启了严格的安全策略，在第三方应用授权那一步就会被管理员权限直接拦截下来。

### 云端应用文件夹改名影响 {#云端应用文件夹改名影响}

尽量不要重命名云端 `remotely-save` 文件夹。这个路径是 Remotely Save 在微软应用沙盒里登记的专用目录，一旦手动改名，插件在云端就找不到对应的同步路径了。

### 同步连接失败的排查顺序 {#同步连接失败的排查顺序}

遇到同步报错或者拉取不到文件时，可以按下面的顺序排查。

- 各台设备登录同一个微软个人账号
- 插件设置里的远程服务都切到了 `OneDrive（个人版）`
- OneDrive 网页端的 `应用/remotely-save` 目录下能看到与本地库完全同名的文件夹
- 新设备初次配置时先建立空白文件夹接入，再拉取云端内容，避免两端历史文件发生混乱对撞

## 相关同步方案 {#other-sync-methods}

- [Obsidian iCloud 同步教程，Mac 与 iPhone 设置方法](https://21obsidian.com/blog/obsidian-icloud-sync)
- [Obsidian 百度网盘同步教程，电脑之间同步 Vault 的完整设置方法](https://21obsidian.com/blog/obsidian-baidu-netdisk-sync)
- [Obsidian 飞牛 NAS WebDAV 同步教程，WebDAV 与 Remotely Save 配置指南](https://21obsidian.com/blog/obsidian-remotely-save-fn-connect-webdav)
- [Obsidian LiveSync 自建教程，飞牛 NAS 部署 CouchDB 完整指南](https://21obsidian.com/blog/obsidian-livesync-fn-nas-couchdb)
- [Obsidian Syncthing 同步教程，Mac、Windows、安卓和 iPhone 多端同步](https://21obsidian.com/blog/obsidian-syncthing-sync)
