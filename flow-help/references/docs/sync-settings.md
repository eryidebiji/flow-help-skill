---
title: 打开同步设置
category: doc/sync
url: https://21obsidian.com/docs/sync-settings
updated_at: 2026-10-20
---

# 打开同步设置

> 按你用的同步方式，打开影响 FLO.W Core 插件和设置同步的关键选项；第一次设置的，从连接开始一步步照做。多台设备一起用时的注意事项也在这里。

官网原文：https://21obsidian.com/docs/sync-settings
可用小节锚点：`#obsidian-sync-switches`（关键开关）、`#obsidian-sync`（完整步骤）、`#icloud-switches`（关键开关）、`#icloud`（完整步骤）、`#remotely-save-switches`（关键开关）、`#remotely-save`（完整步骤）、`#nutstore-switches`（关键开关）、`#nutstore`（完整步骤）、`#fast-note-sync-switches`（关键开关）、`#fast-note-sync`（完整步骤）、`#livesync-switches`（关键开关）、`#livesync`（完整步骤）、`#git-switches`（关键开关）、`#git`（完整步骤）、`#settings-one-tool`（只用一种同步方式）、`#settings-obsidian-sync`（官方同步）、`#settings-icloud`（iCloud）、`#icloud-video-tutorial`（视频教程）、`#icloud-steps`（图文步骤）、`#settings-remotely-save`（Remotely Save）、`#settings-nutstore`（坚果云插件）、`#settings-fast-note-sync`（Fast Note Sync）、`#settings-livesync`（LiveSync）、`#settings-git`（Git）、`#multiple-devices`（多台设备一起用时）

找到你用的同步方式，照图打开影响 FLO.W Core 插件和设置同步的关键选项。电脑和手机都要分别检查。

改完开关，先在电脑上同步一次，等上传完再让手机同步。同步完成后，用 iCloud 的，iPhone「文件」App 里 `FLO.W Obsidian` 旁边不再有云朵或下载箭头；用官方同步的，电脑右下角出现绿色勾；用同步插件或同步盘 App 的，同步进度走完、没有报错。

## 只用一种同步方式 {#settings-one-tool}

同一个笔记库只留一种同步，两种叠加会冒出重复文件。

## 官方同步 {#settings-obsidian-sync}

#### 关键开关 {#obsidian-sync-switches}

**Obsidian 设置 → 同步**

打开「同步所有其他类型文件」：

（配图说明：官方同步：打开同步所有其他类型文件）

打开「第三方插件启用情况」和「已安装的第三方插件」，「核心插件设置」保持开启：

（配图说明：官方同步：核心插件设置保持开启，打开第三方插件的两项同步）

接入新设备时，「第三方插件启用情况」要等新设备启用 FLO.W Core 之后再打开，否则其他设备上的第三方插件会被一起关掉，见「完整步骤」。

#### 完整步骤 {#obsidian-sync}

安装和连接的完整步骤见 [官方 Sync 教程](https://21obsidian.com/blog/obsidian-official-sync#setup)。

连接成功后，**FLO.W Core 用户不要排除任何文件夹，直接点击「开始同步」**。已经连接的设备，也请确认「需要排除的文件夹」保持空白。

![连接成功后点击开始同步](https://pic.eryinote.com/PicGo/20261005160909-1-01-connection-annotated.webp)

电脑和手机上都要单独设置，一台设备开了，另一台不会跟着开。

打开 **Obsidian 设置 → 同步 → 选择性同步**，**一定要开启「同步所有其他类型文件」**，避免漏掉笔记和常见附件以外的文件。图片、音频、视频和 PDF 按笔记库里的实际内容开启。

同一页继续往下，**开启「第三方插件启用情况」和「已安装的第三方插件」两项**，让插件的启用情况、插件文件和设置一起同步。这两步的截图见「关键开关」。

**Standard 方案的单文件上限是 5 MB，插件文件也受这个限制。** 有些插件的 `main.js` 会超过 5 MB，即使开启了插件同步，也可能无法同步到另一台设备，表现为插件缺失或无法加载。遇到这种情况，先检查同步日志和该文件的大小，再考虑升级到单文件上限为 200 MB 的 Plus，或按插件官方说明在另一台设备安装。开启「同步所有其他类型文件」不能绕过大小限制。[官方方案限制](https://obsidian.md/help/sync/plans)

设置完成后，等电脑右下角的同步图标变成绿色勾，再去另一台设备执行同步。绿色勾表示当前设备已与远程仓库同步完成。

![官方 Sync 同步完成的绿色勾](https://pic.eryinote.com/PicGo/20261005161512-1-status-annotated.webp)

点击绿色勾，打开「同步日志」，可以看到「Fully synced」完成记录。日志较多时，可在「筛选…」中输入 `Fully synced` 查找；同时核对记录时间，确认是这次同步。

![同步日志中的 Fully synced 完成记录](https://pic.eryinote.com/PicGo/20261005161951-1-log-annotated.webp)

**iPhone 同步完成后还要手动启用插件。** 打开「设置 → 第三方插件」，点击「退出受限模式」，再点「已安装插件」右边的刷新按钮，最后打开 FLO.W Core 的开关。若「安全模式」按钮写着「开启」，说明受限模式已关闭，不要再点。详见 [手机端启用插件图文步骤](https://21obsidian.com/blog/obsidian-official-sync#enable-mobile-plugins)。

**接入新设备时注意顺序。** 新设备先只开「同步所有其他类型文件」和「已安装的第三方插件」，等同步完成、退出受限模式并启用 FLO.W Core 后，再打开「第三方插件启用情况」。顺序反了，其他设备上的第三方插件会被一起关掉。

插件没有同步到手机时，可以在日志中搜索文件超限记录：

1. 点击电脑右下角的同步图标，打开「同步日志」
2. 日志类型选择「所有」，在「筛选…」中输入 `File too large`；之前填过 `Fully synced` 的，先清空
3. 只搜 `File too large`，不用输入文件大小。比如 `File too large to sync (9.10 MB, max 5.00 MB)`，表示这个文件有 **9.10 MB**，超过了方案允许的 **5.00 MB**，因此无法同步
4. 核对记录时间和文件名。若指向缺失插件的 `main.js`，就需要处理该插件的超限问题；若是图片或 PDF，则是那个附件没有同步

没有搜到，只说明当前日志没有匹配记录，不能据此确认所有文件都已同步。

## iCloud {#settings-icloud}

### 视频教程 {#icloud-video-tutorial}

参考视频：《FLO.W Obsidian 教程 02：用 iCloud 把笔记库同步到 iPhone》（https://www.bilibili.com/video/BV1gkW362EBc）

### 图文步骤 {#icloud-steps}

#### 关键开关 {#icloud-switches}

笔记库放在 iCloud 云盘里带 Obsidian 图标的文件夹：

![iCloud 云盘里带 Obsidian 图标的文件夹](https://pic.eryinote.com/PicGo/20260518214339-69-005-obsidian-icloud-sync-icloud-obsidian-folder.jpg)

Mac 上在 Finder 里右键这个文件夹，选「保留下载」。

（配图说明：iCloud：在访达里右键 Obsidian 文件夹，选保留下载）

Windows 上不要用 iCloud 同步笔记库。

#### 完整步骤 {#icloud}

iCloud 同步要求笔记库放在 `iCloud 云盘/Obsidian/` 里，而且这个「Obsidian」文件夹必须由 Obsidian App 自己创建，图标上会带 Obsidian 的 Logo。手动新建的同名文件夹没有 Logo，手机端 Obsidian 可能识别不到。完整说明见 [iCloud 同步教程](https://21obsidian.com/blog/obsidian-icloud-sync#use-app-created-icloud-folder)。

**1. 在 iPhone 上创建 Obsidian 文件夹**

在 iPhone 上打开 Obsidian，点击「创建仓库」，选择「设置同步」，点选 iCloud 并启用 iCloud 存储，输入任意笔记库名称后点击「创建仓库」。这一步只是为了让 App 在 iCloud 里生成正确的「Obsidian」文件夹。

![在 iPhone 上创建 Obsidian iCloud 笔记库](https://pic.eryinote.com/PicGo/20260518214339-68-004-obsidian-icloud-sync-iphone-create-vault.jpg)

**2. 确认 iCloud 里出现带图标的文件夹**

打开 iPhone 的「文件」App，进入 iCloud 云盘，能看到一个带 Obsidian 图标的「Obsidian」文件夹，就说明创建成功了。截图见「关键开关」。

**3. 在 Mac 上把 FLO.W Obsidian 放进去**

回到 Mac，确认登录的是同一个 Apple ID。把解压后的整个 `FLO.W Obsidian` 文件夹复制到 `iCloud 云盘/Obsidian/` 里，不用再新建一层文件夹。建议用复制代替移动，确认两边都能正常打开后，再处理本地原来那一份。

放好之后，在 iPhone 的「文件」App 里打开 iCloud 云盘的「Obsidian」文件夹，能看到 `FLO.W Obsidian` 和其他笔记库并列放在一起：

（配图说明：FLO.W 同步 - FLO.W Obsidian 放在 iCloud 的 Obsidian 文件夹里）

**4. 在 Mac 上打开这个笔记库**

在 Mac 的 Obsidian 里点击「打开本地仓库」，找到 iCloud 云盘里的 Obsidian 文件夹，选择 `FLO.W Obsidian`。

（配图说明：FLO.W 同步 - 在 Mac 上选择 iCloud 里的 FLO.W Obsidian）

如果弹出访问提示，点击「允许」。以后 Mac 上只用 iCloud 里这一份，原来那份留作备份，别再在里面写东西，否则两边内容会对不上。

![允许 Obsidian 访问所选文件夹](https://pic.eryinote.com/PicGo/20260518214339-65-008-obsidian-icloud-sync-mac-allow-folder.png)

**5. 在 iPhone 上确认**

等 iCloud 同步完成后，在 iPhone 的「文件」App 里进入 `iCloud 云盘/Obsidian/FLO.W Obsidian`，能直接看到笔记、任务、项目等文件夹，就说明位置对了。之后在 iPhone 的 Obsidian 里切换到 `FLO.W Obsidian` 这个笔记库：从屏幕左边缘向右滑打开文件列表，点左下角的笔记库名字，在列表里选它。

（配图说明：FLO.W 同步 - iPhone 文件 App 中的 FLO.W Obsidian）

如果之前多套了一层，将完整的笔记库文件夹移到上面的位置；遇到同名文件夹时，先核对两边内容，不要直接覆盖。

## Remotely Save {#settings-remotely-save}

#### 关键开关 {#remotely-save-switches}

**Obsidian 设置 → Remotely Save**

找到「进阶设置」，打开配置文件夹同步：

（配图说明：Remotely Save：配置文件夹同步已开启）

再检查「基本设置」里的两个过滤框。没有自定义过滤需求时，都留空：

（配图说明：Remotely Save：忽略列表和允许列表保持空白）

已有自定义规则的，先核对是否挡住了插件和配置文件，不要直接清空。

「基本设置」里打开「自动运行」，或打开「启动后自动运行一次」。

（配图说明：Remotely Save：打开自动运行，或打开启动后自动运行一次）

「基本设置」里的「跳过大文件」保持「（不设置）」，不要打开；「进阶设置」里的「同步方向（实验性质）」保持「双向同步（默认）」。

「选择远程服务」选的是「S3 或兼容 S3 的服务」时（腾讯云 COS、阿里云 OSS、Cloudflare R2 都属于这一类），再把 S3 设置末尾的「是否生成文件夹 Object」改为「生成」。每台设备都要单独改，电脑上改了不会跟着同步到手机。用 WebDAV、Dropbox、OneDrive 的不用改这一项。

（配图说明：Remotely Save：选择远程服务为 S3 时，是否生成文件夹 Object 改为生成）

#### 完整步骤 {#remotely-save}

安装和连接的完整步骤见 [Remotely Save 同步教程](https://21obsidian.com/blog/obsidian-remotely-save-sync)。

打开 **Obsidian 设置 → Remotely Save**，完成远程服务连接后，在每台设备上检查下面几处：

**开启配置文件夹同步**

在「进阶设置」中，将「同步配置文件夹（实验性质）」从「关闭」改为「开启」，让 `.obsidian` 中的插件和设置一起同步。

接入第二台设备时，先在第二台新建一个空库，只安装 Remotely Save 并连上同一个远程服务。同步完成后，FLO.W Core 不会自己启用：在第二台的「设置 → 第三方插件」里，手动启用 FLO.W Core 和 Calendar Bases 两个插件（和第一台一样），然后再同步一次。

第二台第一次同步会带上它那份只有 Remotely Save 的插件启用清单，第一台上的第三方插件会被一起关掉。第二台启用 Core 并再同步一次后，回第一台的「设置 → 第三方插件」检查，被关掉的重新打开。

第二台自己的外观和编辑器设置会覆盖第一台，第一台开着的 Obsidian 会当场跟着变。接入后在任一台把这些设置重新设一遍即可。

**保持过滤列表为空**

在「基本设置」中，没有自定义过滤需求时，「忽略的文件或文件夹的正则表达式」和「允许同步的文件或文件夹的正则表达式」都保持空白，避免漏掉文件。

这里不需要逐个填写 `.md`、`.json` 等文件类型。这两步的截图见「关键开关」。

**S3 存储打开「生成文件夹 Object」**

「选择远程服务」选的是「S3 或兼容 S3 的服务」时（腾讯云 COS、阿里云 OSS、Cloudflare R2 都属于这一类），在 S3 设置末尾、「检查可否连接」上方，把「是否生成文件夹 Object」从「不生成（默认）」改为「生成」，每台设备都改。Remotely Save 自己的设置不会跟着同步，手机上也要打开设置改一遍。截图见「关键开关」。

保持「不生成」时，空文件夹不会上传到云端，同步时会被当成云端已删除，本地的也跟着删掉。FLO.W 的出厂文件夹刚建好时是空的，会被删掉又补建，反复弹出「文件夹保护」提示。

改完后每台设备手动同步两次。第一次同步时提示可能还会出现一次，之后不再出现。

**OneDrive 同步一直卡住**

如果用 Remotely Save 连接 OneDrive 时一直卡住，在 OneDrive 的「应用 → remotely-save」里看有没有和笔记库同名的文件夹（出厂库默认叫 FLO.W Obsidian）。没有就补建一个，已经有就直接保留，不用再新建一层。具体操作见 [OneDrive 同步教程：检查云端文件夹](https://21obsidian.com/blog/obsidian-onedrive-sync#check-onedrive-vault-folder)。

两位群友补建文件夹后恢复了连接；如果仍然失败，可以用 [同步自助排查](https://21obsidian.com/sync-check) 继续检查网络连接和账号授权。

## 坚果云插件 {#settings-nutstore}

#### 关键开关 {#nutstore-switches}

**Obsidian 设置 → Nutstore Sync → 同步**

找到「过滤规则」：

（配图说明：Nutstore Sync：配置目录同步全部，以及编辑规则入口）

#### 完整步骤 {#nutstore}

**坚果云同步只推荐付费用户，或从文件很少的新库开始的用户。** 免费版每月仅能上传 1GB、下载 3GB；WebDAV 每 30 分钟最多 600 次请求，付费版也只有 1500 次。**不建议把多文件存量库一次性全量同步**，短时间内大量请求容易触发限流，出现 503 错误和同步失败；付费也不能免除这个限制。

安装和连接的完整步骤见 [坚果云同步教程](https://21obsidian.com/blog/obsidian-nutstore-sync)。

打开 **Obsidian 设置 → Nutstore Sync → 同步**，向下找到「过滤规则」，将「配置目录同步」改为「同步全部」，让插件和设置一起同步。截图见「关键开关」。

如果某些文件一直没有同步，点击「编辑规则」。

列表中，每行最左侧的勾选框控制这条规则是否生效。

若你曾添加针对 `.obsidian`、FLO.W Core 插件目录，或插件需要的 `.json`、`.js`、`.css` 文件的排除规则，取消那条规则的勾选，再滚动到底部点击「保存」。图中的默认规则可以保留，不需要全部取消。

（配图说明：同步设置-nutstore-filter-dialog）

## Fast Note Sync {#settings-fast-note-sync}

**首次开启「配置项同步」会使用服务端配置覆盖本地配置。** 先[备份本地笔记库](https://21obsidian.com/docs/vault-backup)，并确认服务端存的是你要保留的配置。

#### 关键开关 {#fast-note-sync-switches}

**Obsidian 设置 → Fast Note Sync → 同步控制**

保持下面两项开启：

（配图说明：Fast Note Sync：笔记和附件同步、配置项同步均已开启）

同页检查下面两处，避免开了同步却仍然漏文件：

（配图说明：Fast Note Sync：路径排除与后缀排除入口）

#### 完整步骤 {#fast-note-sync}

安装和连接的完整步骤见 [Fast Note Sync 同步教程](https://21obsidian.com/blog/obsidian-fast-note-sync-fn-docker)。

打开 **Obsidian 设置 → Fast Note Sync → 同步控制**，保持「笔记和附件同步」开启。需要同步插件和设置时，还要开启「配置项同步」。

同页检查排除规则，避免漏掉插件和配置文件。这两步的截图见「关键开关」。

如果较大的附件没有同步，还要检查同页的「附件同步大小限制」。

## LiveSync {#settings-livesync}

#### 关键开关 {#livesync-switches}

**Obsidian 设置 → Self-hosted LiveSync → Extra menus**

打开「启用高级功能」：

（配图说明：LiveSync：高级功能已开启）

进入 **Customisation sync**：

（配图说明：LiveSync：填写设备名称并开启自定义同步）

另一台设备还需要应用收到的配置，见 [LiveSync 配置同步步骤](https://21obsidian.com/blog/obsidian-livesync-fn-nas-couchdb#customization-sync)。

#### 完整步骤 {#livesync}

LiveSync 的插件与外观设置同步有单独入口。打开 **Obsidian 设置 → Self-hosted LiveSync → Extra menus**，开启「启用高级功能」。

返回插件设置首页，进入 **Customisation sync**，先为每台设备填写不同的「设备名称」，再开启「启用自定义同步」。这两步的截图见「关键开关」。

开启后，点击同页底部的「Open」，打开配置管理窗口。第一台设备依次点击 `Scan changes → Sync once`；另一台设备同步完成后，点击 `Refresh → Select All Shiny → Apply All Selected`，再重启 Obsidian。

重启后先退出受限模式、启用 FLO.W Core，再同步一次。新设备第一次同步会带上它那份不完整的插件启用清单，其他设备上的第三方插件会被一起关掉；遇到了，到那台设备的「设置 → 第三方插件」里重新打开。

详细操作见 [LiveSync 同步教程](https://21obsidian.com/blog/obsidian-livesync-fn-nas-couchdb#customization-sync)。

![LiveSync 选择并应用同步配置](https://pic.eryinote.com/PicGo/20260601221130-4-04-livesync-apply-customization.webp)

## Git {#settings-git}

#### 关键开关 {#git-switches}

Git 没有单独的「同步插件」开关。检查笔记库的 `.gitignore`，确认没有排除 FLO.W Core 插件目录（默认在 `.obsidian/plugins/flow-core/`）及需要同步的配置文件。已有忽略规则不要全部清空。

自动同步间隔只决定多久同步一次，不能让被忽略的文件参与同步。仓库连接和上传、拉取设置见 [Git 同步教程](https://21obsidian.com/blog/obsidian-git-sync#obsidian-git-tutorial)。

#### 完整步骤 {#git}

先按 [Git 同步教程](https://21obsidian.com/blog/obsidian-git-sync#obsidian-git-tutorial) 完成仓库与远程连接，再打开 **Obsidian 设置 → Git**。在「Automatic」中，将「Auto commit-and-sync interval (minutes)」设为你希望的自动同步间隔，例如 `5` 分钟；`0` 表示关闭自动提交与同步。

（配图说明：同步设置-git-auto-on）

在「Commit-and-sync」中，保持「Push on commit-and-sync」和「Pull on commit-and-sync」开启，让提交与同步操作同时包含上传和拉取。

（配图说明：同步设置-git-transfer）

最后检查 `.gitignore`，做法见「关键开关」。

## 多台设备一起用时 {#multiple-devices}

电脑和手机一起用 FLO.W 时，留意下面五件事。

**用官方同步的，每台设备都要打开「同步所有其他类型文件」。** 专注、字数、草稿、提醒、打卡、收藏这些记录，要靠这个开关才能传到其他设备。哪台没打开，哪台就只看得到自己记下的专注、字数等记录。开关位置见上面的 [官方同步](#settings-obsidian-sync)。

**两台都断网时各改同一篇，官方同步可能只保留一边。**

**两台同时改同一条记录，只保留一边。** 比如在电脑和手机上差不多同一时间改同一条草稿，同步之后只会留下其中一台的改法。

**还没更新的设备，看不到新版本记下的记录。** 插件版本较旧的设备看不到新版本记下的专注、字数等记录，几台设备都更新到最新版本即可。

**旧版本设备上的删除和修改，要在「设备同步差异」里确认。** 还在用旧版本的设备删除或修改了草稿、收藏等记录时，当前设备不会自动跟着改，会提示「发现正在使用旧版本 FLO.W Core 插件的设备」。点「去处理」，到设置中心「诊断报告」的「设备同步差异」逐条选择：对方删掉的，选「删除」或「保留」；对方改过的，选「用那台的」或「用现在的」。处理完后，把那台设备的 FLO.W Core 插件更新到最新版本。

> **照着做了，还是没同步成功？** 手机上找不到 FLO.W、显示体验期，或者同步工具报错，都可以一步一步对照截图排查。 入口：https://21obsidian.com/sync-check
