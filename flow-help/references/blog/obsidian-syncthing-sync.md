---
title: 用 Syncthing 实现 Obsidian 多设备对等同步
category: blog
url: https://21obsidian.com/blog/obsidian-syncthing-sync
updated_at: 2026-05-31
---

# 用 Syncthing 实现 Obsidian 多设备对等同步

> 用 Syncthing 和 Syncthing-Fork 实现 Obsidian 在 Mac、Windows、安卓手机与 iPhone 之间的对等同步，并说明文件夹 ID 与设备互联设置。

官网原文：https://21obsidian.com/blog/obsidian-syncthing-sync
可用小节锚点：`#when-to-use`（对等同步原理）、`#mac-setup`（Mac 端设置）、`#windows-setup`（Windows 端设置）、`#connect-mac-and-windows`（连接 Mac 和 Windows）、`#sync-to-android`（同步到安卓手机）、`#sync-to-iphone`（同步到 iPhone）、`#always-on-relay-device`（中转节点）、`#who-its-for`（适合谁）、`#other-sync-methods`（相关同步方案）

## 对等同步原理 {#when-to-use}

如果你希望在 Mac、Windows、安卓手机和 iPhone 之间同步 Obsidian 笔记，又不想按年付费订阅官方同步服务，Syncthing 是一个完全私有且去中心化的方案。

Syncthing 本身是一个独立的后台同步程序，不需要在 Obsidian 里面安装任何第三方同步插件。它的逻辑是在每台设备上各跑一个同步进程，把同一个笔记文件夹设为同步目录。文件直接在设备之间加密互传，全程不经过任何第三方公有网盘，数据始终保存在自己的设备里。

下面从 Mac 端开始演示，依次接入 Windows、安卓和 iPhone。动手配置之前，先把现有的 Obsidian 笔记库完整复制一份压缩包备份，这是折腾任何同步工具前最管用的防线。

## Mac 端设置 {#mac-setup}

前往 Syncthing 官网下载 macOS 安装包完成安装。

安装完成后，软件会在顶部菜单栏常驻图标。点击这个图标，选择打开 Web 控制台。

![Mac 状态栏打开 Syncthing 管理页面](https://pic.eryinote.com/PicGo/20260527110403-1-01-mac-menu-open.webp)

浏览器会自动打开后台页面，默认地址是 `http://127.0.0.1:8384`。首次打开如果弹出设置后台账号密码的提示，可以先关掉弹窗，等全部连通后再去设置里补齐。

在控制台中间的文件夹区域，点击「添加文件夹」按钮。

![Mac Syncthing 添加文件夹入口](https://pic.eryinote.com/PicGo/20260527110403-2-02-mac-add-folder-entry.webp)

先回到 Obsidian，在左侧库列表或者设置里复制当前笔记库的绝对路径。路径要指向包含 `.obsidian` 文件夹的那一层根目录。

![Obsidian 复制当前库路径](https://pic.eryinote.com/PicGo/20260527110403-3-03-obsidian-copy-vault-path.webp)

回到控制台的文件夹添加窗口，在常规设置里填入三项信息

- 文件夹标签填写 `Mac`，方便后续在多台设备之间辨认来源
- 文件夹路径直接粘贴刚才复制的本地库绝对路径
- 文件夹 ID 是该目录在同步网络中的唯一身份标识，后续所有新设备都必须填入完全一致的字符串

确认信息无误后点击保存。

![Mac Syncthing 文件夹设置](https://pic.eryinote.com/PicGo/20260527110403-4-04-mac-folder-settings.webp)

Mac 端的目录添加完成后，接着去 Windows 端建立对应的同步位置。

## Windows 端设置 {#windows-setup}

在 Windows 上下载并安装 Syncthing 客户端，按默认选项一路下一步即可。安装完成后，浏览器会自动打开控制台页面。

如果浏览器弹出证书安全警告，点击页面上的「高级」按钮。这里打开的是本机内部的 `127.0.0.1` 地址，不会产生外部网络风险。

![Windows 浏览器展开本地证书提示](https://pic.eryinote.com/PicGo/20260527110403-5-05-windows-browser-advanced.webp)

点击展开内容中的「继续前往 127.0.0.1（不安全）」，即可进入控制台首页。

![Windows 浏览器继续进入 Syncthing 本地页面](https://pic.eryinote.com/PicGo/20260527110403-6-06-windows-browser-continue.webp)

打开 Windows 文件资源管理器，找一个合适的磁盘位置新建一个空文件夹当作笔记目录，并复制它的完整路径。

![Windows 复制同步文件夹路径](https://pic.eryinote.com/PicGo/20260527110403-7-07-windows-copy-folder-path.webp)

回到浏览器控制台，在文件夹区域点击「添加文件夹」。

![Windows Syncthing 添加文件夹入口](https://pic.eryinote.com/PicGo/20260527110403-8-08-windows-add-folder-entry.webp)

文件夹标签填写 `Windows`，文件夹 ID 必须准确填入 Mac 端设定的同一个字符串，文件夹路径粘贴刚才新建的空目录地址，点击保存。

![Windows Syncthing 文件夹设置](https://pic.eryinote.com/PicGo/20260527110403-9-09-windows-folder-settings.webp)

到这一步，两台电脑都已经明确了各自本地的存放位置，接下来让两台设备互相配对建立连接。

## 连接 Mac 和 Windows {#connect-mac-and-windows}

在 Mac 控制台右上角打开「操作」菜单，点击「显示 ID」并复制这串长字符。这是设备在网络中的唯一地址，供其他设备发起配对。

![Mac 复制 Syncthing 设备 ID](https://pic.eryinote.com/PicGo/20260527110403-10-10-mac-copy-device-id.webp)

切到 Windows 端控制台，点击右下角的「添加远程设备」。设备 ID 粘贴刚才复制的 Mac 字符，设备名填入 `Mac` 便于识别，点击保存。

![Windows 添加 Mac 远程设备](https://pic.eryinote.com/PicGo/20260527110403-11-11-windows-add-mac-device.webp)

配对请求发出后，Mac 控制台顶部会出现发现新设备的横幅提醒，点击「添加设备」。Syncthing 要求两边双向确认，单方面发起申请是连不上的。

![Mac 接受 Windows 新设备](https://pic.eryinote.com/PicGo/20260527110403-12-12-mac-accept-windows-device.webp)

两台设备握手成功后，Windows 控制台会接着弹出共享文件夹的确认提示，点击接受共享，两端才会正式开始同步文件。

![Windows 接受 Mac 共享文件夹](https://pic.eryinote.com/PicGo/20260527110403-13-13-windows-accept-folder-share.webp)

几秒钟后打开 Windows 上的本地同步文件夹，可以看到原本空白的目录里已经拉取出了包含插件和主题的 `.obsidian` 配置文件夹。

![Windows 文件夹同步完成后出现 Obsidian 配置](https://pic.eryinote.com/PicGo/20260527110403-14-14-windows-vault-synced.webp)

可以在 Mac 上的笔记库里随手建一篇测试笔记，看 Windows 目录能不能在几秒钟内自动出现，验证双向通信是否顺畅。

## 同步到安卓手机 {#sync-to-android}

在安卓设备上，推荐使用界面和操作体验更成熟的开源客户端 Syncthing-Fork。

安装好后打开软件，按系统提示允许管理所有文件的权限。国产安卓系统的后台清理往往比较激进，记得去系统电池设置里把它的后台策略改为「无限制」，防止同步进程在后台被杀掉。

![安卓安装 Syncthing-Fork 并授予权限](https://pic.eryinote.com/PicGo/20260527110403-15-15-android-install-permissions.webp)

在应用里点击添加文件夹。文件夹 ID 依然要准确填入电脑端使用的同一个字符串，存储目录选择手机内部存储里的一个空文件夹，允许应用访问该路径。

![安卓创建 Obsidian 同步文件夹](https://pic.eryinote.com/PicGo/20260527110403-16-16-android-create-folder.webp)

在文件夹详情的共享设备列表里，勾选需要同步的电脑。首次配置建议先勾选 Mac，等单条链路跑顺了再扩展到其他设备。

![安卓选择要同步的电脑设备](https://pic.eryinote.com/PicGo/20260527110403-17-17-android-select-device.webp)

手机端发起连接后，Mac 控制台顶部同样会弹出新设备连接提醒，点击「添加设备」。

![Mac 接受小米手机新设备](https://pic.eryinote.com/PicGo/20260527110403-18-18-mac-accept-xiaomi-device.webp)

回到 Mac 文件夹设置的共享标签页，勾选新加入的这台安卓手机并保存。

![Mac 将 Obsidian 文件夹共享给小米手机](https://pic.eryinote.com/PicGo/20260527110403-19-19-mac-share-folder-to-xiaomi.webp)

稍等片刻，手机端文件夹状态会变为绿色的「最新」，文件总大小也与电脑端一致，说明笔记已经同步完毕。

![安卓端显示同步完成](https://pic.eryinote.com/PicGo/20260527110403-20-20-android-sync-latest.webp)

打开安卓版 Obsidian，点击「打开本地文件夹作为库」，定位到刚才同步好的目录，就能直接打开整座笔记库进行编辑。

## 同步到 iPhone {#sync-to-iphone}

在 iOS 端，可以使用兼容 Syncthing 协议的第三方工具 SyncTrain。

首次打开 SyncTrain 时允许访问本地网络权限，这样软件才能在同一个 Wi-Fi 局域网里发现其他设备。

![iPhone SyncTrain 初次设置](https://pic.eryinote.com/PicGo/20260527110403-21-21-iphone-synctrain-onboarding.webp)

iOS 系统有着严格的沙盒限制，Obsidian 移动端无法自由读取手机本地任意路径的文件，只能直接读写 iCloud 云盘里的 Obsidian 专属目录。因此在 SyncTrain 里添加同步文件夹时，路径必须选在 iCloud 云盘的 Obsidian 文件夹下。

如果 iCloud 云盘里还没有带紫色图标的官方目录，可以先在手机端打开一次 Obsidian 新建一个空库触发系统创建，也可以参考 [Obsidian iCloud 同步教程](https://21obsidian.com/blog/obsidian-icloud-sync) 完成初始化。

![iPhone 在 iCloud 云盘选择 Obsidian 文件夹](https://pic.eryinote.com/PicGo/20260527110403-22-22-iphone-select-icloud-obsidian-folder.webp)

在该目录下新建一个子文件夹，在 SyncTrain 里关联它，填入之前一直使用的文件夹 ID 并保存。

![iPhone 创建 SyncTrain 同步文件夹](https://pic.eryinote.com/PicGo/20260527110403-23-23-iphone-create-synctrain-folder.webp)

切到设备页面点击添加局域网里的 Mac，并在详情里打开对应文件夹的共享开关。

![iPhone 添加 Mac 设备并开启文件夹共享](https://pic.eryinote.com/PicGo/20260527110403-24-24-iphone-add-mac-device.webp)

Mac 控制台收到配对请求后，点击「添加设备」同意连接。

![Mac 接受 iPhone 新设备](https://pic.eryinote.com/PicGo/20260527110403-25-25-mac-accept-iphone-device.webp)

在 Mac 弹出的共享设置中，勾选对应的笔记文件夹。

![Mac 将 Obsidian 文件夹共享给 iPhone](https://pic.eryinote.com/PicGo/20260527110403-26-26-mac-share-folder-to-iphone.webp)

如果局域网内没有自动搜到 iPhone，也可以在 Mac 控制台右下角手动点击「添加远程设备」。

![Mac 手动添加远程设备入口](https://pic.eryinote.com/PicGo/20260527110403-27-27-mac-add-remote-device.webp)

把 iPhone 端 SyncTrain 页面里展示的设备 ID 复制过来，填好设备名称后点击保存。

![Mac 手动填写 iPhone 设备 ID](https://pic.eryinote.com/PicGo/20260527110403-28-28-mac-enter-iphone-device-id.webp)

在共享标签页里把笔记文件夹勾选上，完成双向绑定。

![Mac 开启 iPhone 文件夹共享](https://pic.eryinote.com/PicGo/20260527110403-29-29-mac-enable-iphone-folder-share.webp)

回到 Mac 控制台首页，看到所有接入的远程设备状态都变成了「最新」，说明各端文件已经全部对齐。

![Syncthing 所有远程设备显示最新](https://pic.eryinote.com/PicGo/20260527110403-30-30-all-devices-latest.webp)

在 iPhone 上打开 Obsidian，选择「打开文件夹作为库」载入该目录，即可开始使用。

## 中转节点 {#always-on-relay-device}

Syncthing 会在你的设备之间传文件，不会把文件长期存放在云端。要完成同步，至少需要有一台保存了最新文件的设备在线，目标设备也要有机会和它同时在线。

如果希望多端流转更顺畅，建议固定一台常用设备作为长期在线节点，比如

- 家里常年开机的 Mac mini 或台式主机
- 一台常年插电运行的 Windows 小主机
- 一台常年插电的备用旧设备

这台设备负责保留一份相对较新的副本。其他设备不一定要同时在线，但中转设备最好经常在线。比如在手机上改了笔记，只要手机和这台中转设备有机会同时在线，中转设备就能拿到最新内容，之后电脑上线时，再从中转设备同步过去。

## 适合谁 {#who-its-for}

Syncthing 这套方案的设置过程确实比较繁琐。每个平台都要安装客户端、添加设备、共享文件夹，还要反复核对文件夹 ID 是否一致。配置完成后的主要优势是

- 不依赖 Obsidian 内部插件，应用没有打开时后台也能静默传输
- 可以跨 Mac、Windows、安卓和 iPhone 使用
- 文件直接在自己的设备之间传输，不经过第三方网盘
- 不需要自己搭建数据库或对象存储

Syncthing 更接近设备之间的点对点文件同步工具。没有设备在线时，新修改不会自动传到其他设备。如果追求更省心的体验，最好准备一台常在线设备充当中转节点。

手头已有 NAS 或服务器的话，也可以考虑 Self-hosted LiveSync；如果只是想把笔记在手头的电脑和手机之间互通，Syncthing 的后期维护相对简单。

## 相关同步方案 {#other-sync-methods}

- [Obsidian iCloud 同步教程，Mac 与 iPhone 设置方法](https://21obsidian.com/blog/obsidian-icloud-sync)
- [Obsidian 百度网盘同步教程，电脑之间同步 Vault 的完整设置方法](https://21obsidian.com/blog/obsidian-baidu-netdisk-sync)
- [Obsidian Remotely Save 同步教程，腾讯云 COS 配置完整指南](https://21obsidian.com/blog/obsidian-remotely-save-sync)
- [Obsidian 飞牛 NAS WebDAV 同步教程，WebDAV 与 Remotely Save 配置指南](https://21obsidian.com/blog/obsidian-remotely-save-fn-connect-webdav)
- [Obsidian LiveSync 自建教程，飞牛 NAS 部署 CouchDB 完整指南](https://21obsidian.com/blog/obsidian-livesync-fn-nas-couchdb)
