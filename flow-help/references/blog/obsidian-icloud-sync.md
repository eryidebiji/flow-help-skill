---
title: 用 iCloud 实现 Mac 与 iPhone 的 Obsidian 笔记同步
category: blog
url: https://21obsidian.com/blog/obsidian-icloud-sync
updated_at: 2026-11-16
---

# 用 iCloud 实现 Mac 与 iPhone 的 Obsidian 笔记同步

> 说明先在 iPhone 生成带官方图标的 Obsidian iCloud 专属目录，再把已有笔记库或新库接入 Mac 与手机并开启保留下载的完整流程。

官网原文：https://21obsidian.com/blog/obsidian-icloud-sync
可用小节锚点：`#video-tutorial`（视频教程）、`#use-app-created-icloud-folder`（同步目录与适用前提）、`#create-icloud-vault-on-iphone`（在 iPhone 上生成专属文件夹）、`#open-or-copy-existing-vault`（把电脑已有笔记库放进 iCloud）、`#open-same-vault-on-mac`（在 Mac 端打开笔记库并开启保留下载）、`#check-vault-sync-and-attachments`（双向同步检查清单）、`#faq`（常见疑问与排查）、`#prefer-iphone-to-create-vault`（为什么不在 Mac 上直接新建 iCloud 文件夹）、`#use-only-one-sync-method`（与其他同步方案混用的风险）、`#slow-sync-keep-files-downloaded`（首次同步很慢或一直转圈怎么排查）、`#vault-must-be-in-icon-folder`（手机端 Obsidian 里找不到刚刚放进去的笔记库）、`#icloud-sync-takeaways`（适用场景与总结）、`#related-sync-guides`（相关同步方案）

## 视频教程 {#video-tutorial}

参考视频：《FLO.W Obsidian 教程 02 用 iCloud 把笔记库同步到 iPhone》（https://www.bilibili.com/video/BV1gkW362EBc）

## 同步目录与适用前提 {#use-app-created-icloud-folder}

iCloud 是苹果设备自带的文件同步方式，不需要额外安装第三方插件。使用 iCloud 同步时，笔记库在云盘里的存放路径有固定要求。

`iCloud 云盘/Obsidian/你的笔记库名称`

这个路径里的「**Obsidian**」文件夹必须由 **iPhone 或 iPad 上的 Obsidian 应用自己创建**，在系统「文件」App 中会带有官方图标。如果在电脑上手动新建一个同名文件夹，外观只是普通目录，手机端 Obsidian 往往识别不到里面的笔记库。

首次配置时，先在 iPhone 上新建一次空白仓库，让系统生成这个带图标的父级目录。之后无论是直接从零记录，还是把 Mac 本地已有的笔记库或刚解压的模板库放进来，都统一存放在这个目录下。

开始配置前，先留意三项前提条件。

- **仅限苹果设备之间使用**，Windows 电脑不要用 Windows 版 iCloud 客户端同步 Obsidian 笔记库，极易引发文件卡死、冲突副本和配置损坏。跨 Windows 与 iPhone 建议改用 [官方同步](https://21obsidian.com/blog/obsidian-official-sync) 或 [OneDrive 同步](https://21obsidian.com/blog/obsidian-onedrive-sync)
- **不带版本历史与冲突合并**，换另一台设备编辑前，先确认文件旁边的云朵下载图标已经消失，避免两端未同步完同时修改同一篇笔记
- **免费空间上限为 5 GB**，且同步时机由苹果系统后台决定，首次传输大体积笔记库时需要留出等待时间

## 在 iPhone 上生成专属文件夹 {#create-icloud-vault-on-iphone}

先在 iPhone 上安装并打开 Obsidian，新建一个空白仓库来生成带官方图标的 iCloud 目录。

1. 点击「**创建仓库**」
2. 点击「**设置同步**」
3. 选择 **iCloud** 并开启在 iCloud 中存储的开关
4. 输入笔记库名称（准备直接用新库的填正式名称；准备把电脑已有库或 `FLO.W Obsidian` 移进来的，随便填一个临时名称即可）
5. 点击「**创建仓库**」完成创建

![在 iPhone 上创建 Obsidian iCloud 笔记库](https://pic.eryinote.com/PicGo/20260518214339-68-004-obsidian-icloud-sync-iphone-create-vault.jpg)

完成创建后，Obsidian 会直接进入初始笔记页面。

此时返回手机桌面，打开系统自带的「**文件**」App 并进入 iCloud 云盘，能看到一个带有紫色 Obsidian 图标的文件夹。

![iCloud 云盘里带 Obsidian 图标的专属文件夹](https://pic.eryinote.com/PicGo/20260518214339-69-005-obsidian-icloud-sync-icloud-obsidian-folder.jpg)

看到这个带图标的「Obsidian」文件夹后，按手头的情况往下走。

- **电脑上已有现成笔记库，或刚下载解压好 `FLO.W Obsidian` 模板库**，直接看下一节 [把电脑已有笔记库放进 iCloud](#open-or-copy-existing-vault)（FLO.W 用户请先在电脑上打开原库完成 [登录激活](https://21obsidian.com/docs/plugin-activation)，再执行复制）
- **没有任何旧库、打算从零开始写新笔记**，跳过下一节，直接看 [在 Mac 端打开笔记库并开启保留下载](#open-same-vault-on-mac)

## 把电脑已有笔记库放进 iCloud {#open-or-copy-existing-vault}

如果此前已经在 iPad 或其他苹果设备上生成过带图标的「Obsidian」目录，不需要在手机上重复新建。

如果原本只在 Mac 本地硬盘使用 Obsidian，或者刚在电脑上解压并激活了 `FLO.W Obsidian`，在 Mac 的访达（Finder）里把整个笔记库文件夹**复制**到 `iCloud 云盘/Obsidian/` 目录下。

复制时确认两件事。

- **选对文件夹层级**，要复制进去的那一层文件夹，点开后应当能直接看到日常的笔记目录和隐藏的 `.obsidian` 配置目录（FLO.W 模板库里能直接看到「笔记」「项目」「任务」等文件夹），不要多套一层外层解压目录
- **用复制代替剪切移动**，iCloud 首次上传大量文件耗时较长，先在本地硬盘保留原始副本作为备份，等两端同步核对无误后再决定是否清理本地旧副本

放好之后，笔记库在云盘里的路径结构如下（刚才在手机上临时建的空白测试库如果用不上，可以在访达里直接删掉那个临时库文件夹，只保留外层带图标的 `Obsidian` 目录）。

`iCloud 云盘/Obsidian/你的笔记库名称/`

## 在 Mac 端打开笔记库并开启保留下载 {#open-same-vault-on-mac}

回到 Mac 电脑，确认登录了同一个 Apple ID，并在系统设置中开启了 iCloud 云盘功能。

在 Mac 上打开 Obsidian。如果是初次安装，点击开始面板上的「**打开本地仓库**」；如果已有正在使用的笔记库，点击左下角的仓库名称打开管理窗口，再选择打开本地文件夹。

![Mac 端 Obsidian 打开本地仓库入口](https://pic.eryinote.com/PicGo/20260518214339-63-006-obsidian-icloud-sync-mac-open-local-vault.png)

在访达弹出的浏览窗口中，进入 `iCloud 云盘` 里的 `Obsidian` 文件夹，选中你要正式使用的那个笔记库文件夹（刚复制进去的已有库，或新建的正式库）。

![在 Mac 上选择 iCloud 云盘里的 Obsidian 笔记库](https://pic.eryinote.com/PicGo/20260518214339-64-007-obsidian-icloud-sync-mac-select-icloud-vault.png)

如果系统弹出文件夹访问权限提示，点击「**允许**」继续。

![允许 Obsidian 访问所选文件夹](https://pic.eryinote.com/PicGo/20260518214339-65-008-obsidian-icloud-sync-mac-allow-folder.png)

如果是从电脑本地复制过来的旧库，**以后在 Mac 上只使用 iCloud 里的这一份**。原本留在本地硬盘的那一份仅作备份，不要再从最近记录里点开编辑，否则两边内容会对不上。

为了防止苹果系统在存储空间紧张时自动清理本地缓存，导致 Obsidian 启动白屏卡顿或第三方插件文件被卸载，建议在电脑和手机两端都开启「**保留下载**」。

- **Mac 端（macOS 15 及以上）**，在访达中右键点击 `iCloud 云盘` 里的 `Obsidian` 文件夹，选择「**保留下载**」（macOS 14 及更早版本请前往系统设置的 iCloud 页面关闭「优化 Mac 储存空间」）
- **iPhone / iPad 端（iOS 18 及以上）**，打开系统「文件」App 进入 `iCloud 云盘`，长按带图标的 `Obsidian` 文件夹，选择「**保留下载**」

如果是把电脑上的已有库或 `FLO.W Obsidian` 复制进了 iCloud，等手机「文件」App 里该笔记库旁边的云朵下载图标完全消失后，还需要在 iPhone 上切换到这个正式仓库。

1. 打开 iPhone 上的 Obsidian，从屏幕左边缘向右滑呼出侧栏，点击左下角的当前仓库名称，在列表里**切换到正式的笔记库**
2. 如果库里装有第三方插件，进入手机端「**设置 → 第三方插件**」，点击「**退出受限模式**」，刷新已安装插件列表并打开对应插件开关
3. 将手机上的 Obsidian **从后台彻底上滑关闭再重新打开**（FLO.W 用户的手机端激活核对步骤见 [同步到手机](https://21obsidian.com/docs/core-sync)）

完成以上配置后，Mac 与 iPhone 两端就共用同一份笔记库文件，日常修改会由 iCloud 自动同步。

## 双向同步检查清单 {#check-vault-sync-and-attachments}

无论是全新建库还是迁入已有库，配置完成后建议按下面五项逐一验证一次。

- Mac 与 iPhone 左下角显示的都是同一个正式笔记库，且两边都没有误开本地旧副本
- iPhone「文件」App 中笔记库文件夹旁边的云朵或下载箭头图标已经消失
- 电脑端新建一篇测试笔记，等待片刻能在手机端刷出
- 在手机端向这篇测试笔记追加一行文字，回到电脑端能看到新增内容
- 包含图片或 PDF 的笔记在手机端能正常加载预览

## 常见疑问与排查 {#faq}

### 为什么不在 Mac 上直接新建 iCloud 文件夹 {#prefer-iphone-to-create-vault}

在 Mac 上新建笔记库时，虽然可以直接把存储位置选在 iCloud 云盘中，但在电脑访达里手动新建的同名 `Obsidian` 文件夹只是普通目录，缺少 iOS 系统分配给该应用的专属容器标识。

iPhone 端 Obsidian 受限于系统沙盒规则，只能读取那个带有紫色官方图标的专属容器。先用手机端创建一次生成该目录，再从电脑端放入或打开仓库，两端才都能正常识别。

### 与其他同步方案混用的风险 {#use-only-one-sync-method}

同一个笔记库只保留一种同步方式。如果把仓库放在 iCloud 云盘目录里的同时，又在库内开启了官方 Sync、Remotely Save 或坚果云等同步工具，两套机制同时读写同一批文件，极易造成时间戳错乱、生成大量冲突副本甚至覆盖插件配置。

### 首次同步很慢或一直转圈怎么排查 {#slow-sync-keep-files-downloaded}

遇到同步迟缓或手机端打开卡在加载界面时，先确认两端登录了同一个 Apple ID 且 iCloud 剩余空间充足。如果笔记库内包含大量高清图片或上千份历史文档，首次全量上传和下载需要留出等待时间，期间尽量让手机保持亮屏联网。

日常如果开启了双端「保留下载」仍然偶尔延迟，可以在手机端打开「文件」App 进入 `iCloud 云盘/Obsidian/` 目录下拉刷新一次，让系统拉取云端更新。

### 手机端 Obsidian 里找不到刚刚放进去的笔记库 {#vault-must-be-in-icon-folder}

打开 iPhone 的「文件」App，检查笔记库是否确实放在带紫色图标的 `Obsidian` 文件夹内部，且点开该库文件夹后直接就是笔记目录和 `.obsidian`，没有多套一层外壳。

如果误放在了 iCloud 云盘根目录或没有图标的同名普通文件夹下，在「文件」App 或 Mac 访达里将它移入带图标的 `Obsidian` 目录内，等待云朵图标消失后重新打开 Obsidian 即可看到。

## 适用场景与总结 {#icloud-sync-takeaways}

手头只有 Mac、iPhone 和 iPad，且笔记库体积在 5 GB 免费额度以内时，用 iCloud 同步不需要安装任何额外软件，配置成本最低。

只要先由手机生成带图标的专属目录、双端开启「**保留下载**」，并在切换设备编辑前确认云朵图标已同步完毕，日常记录就能顺畅衔接。如果后续加入了 Windows 或安卓设备，或者笔记库体积越来越大、经常遇到后台同步延迟，再迁移到官方 Sync 等跨平台方案即可。

## 相关同步方案 {#related-sync-guides}

- [用 Obsidian 官方同步实现多设备流转](https://21obsidian.com/blog/obsidian-official-sync)
- [Obsidian OneDrive 免费同步教程，电脑与手机多端配置方法](https://21obsidian.com/blog/obsidian-onedrive-sync)
- [Obsidian 11 种主流同步方案对比](https://21obsidian.com/blog/obsidian-sync-methods-comparison)
