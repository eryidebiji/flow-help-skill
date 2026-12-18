---
title: 用飞牛 NAS 部署 CouchDB 与 Obsidian LiveSync 同步
category: blog
url: https://21obsidian.com/blog/obsidian-livesync-fn-nas-couchdb
updated_at: 2026-10-01
---

# 用飞牛 NAS 部署 CouchDB 与 Obsidian LiveSync 同步

> 用飞牛 NAS Docker 部署 CouchDB，配合 Self-hosted LiveSync 插件实现 Mac、Windows 与手机之间的实时增量同步与端到端加密。

官网原文：https://21obsidian.com/blog/obsidian-livesync-fn-nas-couchdb
可用小节锚点：`#local-network-sync`（局域网同步流程）、`#deploy-couchdb`（飞牛部署 CouchDB）、`#setup-livesync-on-mac`（Mac 端连接 CouchDB）、`#apply-recommended-fixes`（确认推荐修复项）、`#overwrite-server-from-vault`（用当前设备初始化服务器）、`#add-windows`（在 Windows 上接入已有同步）、`#add-phones`（手机端接入同步）、`#customization-sync`（插件与设置同步）、`#troubleshoot-sync-failures`（同步异常排查）、`#public-sync`（公网同步）、`#conclusion`（方案权衡与使用建议）

Self-hosted LiveSync 是一款支持自建服务的 Obsidian 同步插件。它依靠在 NAS 上运行的 CouchDB 数据库在设备间交换数据，每次只传输发生修改的数据块（Chunks），改动在几秒内就能同步到其他设备，并且原生支持端到端加密。

这篇教程用飞牛 NAS 的 Docker 应用演示完整流程。镜像、目录映射、配置文件和端口的设置，换到群晖、威联通或绿联等支持 Docker 的 NAS 上也同样适用。如果你还在挑选方案，可以参考 [Obsidian 同步方案总览](https://21obsidian.com/sync) 与 [Obsidian 11 种主流同步方案对比](https://21obsidian.com/blog/obsidian-sync-methods-comparison)。

这套方案需要配置数据库与端到端加密，其中关键一步是首次配置时的同步方向，避免用空库把服务器上的已有数据覆盖掉。正式动手前，先给现有的 Obsidian 笔记库完整复制一份做本地备份。

整个流程先在局域网内跑通电脑之间的互相同步，再接入手机，最后处理人在外面时的远程访问。

## 局域网同步流程 {#local-network-sync}

家里的局域网环境最干净，出了问题也最好排查。电脑、手机和 NAS 连在同一个路由器下时，LiveSync 会把每次保存的改动写进 NAS 上的 CouchDB，其他设备实时拉取增量变动。数据只在内网流转，传输速度快，配合端到端加密，离开设备前就已经是密文。

下面先在飞牛 NAS 上把 CouchDB 服务端跑起来。

### 飞牛部署 CouchDB {#deploy-couchdb}

打开飞牛自带的 Docker 应用，点击左侧的「镜像仓库」。

在搜索框输入 `couchdb`，选排在第一个、下载量 100M+ 的官方镜像 `couchdb`。下面的 `apache/couchdb` 在简介里写明了是非官方打包。

![飞牛 Docker 镜像仓库搜索 CouchDB](https://pic.eryinote.com/PicGo/20260525150012-1-01-couchdb-image-search.webp)

点击右侧的下载按钮，「镜像标签」保持默认的 `latest`，点「确认」。

![飞牛下载 CouchDB latest 镜像](https://pic.eryinote.com/PicGo/20260525150012-2-02-couchdb-image-tag.webp)

确认后，飞牛会开始创建后台下载任务。

![飞牛创建 CouchDB 镜像下载任务](https://pic.eryinote.com/PicGo/20260525150012-3-03-couchdb-download-task.webp)

下载完成后，切换到「本地镜像」，找到刚下载好的 `couchdb`。

点击右侧的启动按钮，进入容器创建流程。

![飞牛本地镜像里的 CouchDB](https://pic.eryinote.com/PicGo/20260525150012-4-04-couchdb-local-image.webp)

容器名称填 `couchdb`。

「资源限制」不用勾选，CPU 权重和内存限制保持「自动」。

勾选「开机自动开启」。NAS 停电或者更新系统重启后，CouchDB 会跟着自动启动，同步不会就此断掉。

点击「下一步」。

![飞牛创建 CouchDB 容器的基础设置](https://pic.eryinote.com/PicGo/20260525150012-5-05-couchdb-container-basic.webp)

进入「高级设置」后，要动的只有「端口设置」「存储位置」和「环境变量」三项，其余保持默认。

![飞牛 CouchDB 容器高级设置页面](https://pic.eryinote.com/PicGo/20260525150012-6-06-couchdb-advanced-settings.webp)

关联存储位置前，先打开飞牛的「文件管理」，给 CouchDB 准备好文件夹。

在「我的文件」的 `docker` 文件夹里新建 `obsidian-couchdb`，再进去新建两个子文件夹，分别放数据和配置。

- `data`，存放数据库本身的数据
- `local.d`，存放 CouchDB 的配置文件

文件夹名只用英文字母、数字和普通短横线。中文、空格或者从别处复制来的特殊横线，都可能让飞牛在创建容器时报「容器的存储位置」参数错误。

![飞牛文件管理里创建 CouchDB 数据目录](https://pic.eryinote.com/PicGo/20260525150012-7-07-couchdb-folder-structure.webp)

回到 Docker 的高级设置，展开「存储位置」，添加两条路径映射。左边填 NAS 上的文件夹，右边填容器里的路径。

- NAS 上的 `docker/obsidian-couchdb/data`，对应容器里的 `/opt/couchdb/data`
- NAS 上的 `docker/obsidian-couchdb/local.d`，对应容器里的 `/opt/couchdb/etc/local.d`

左边的路径不要手动输入，点输入框右侧的文件夹图标，在弹出的窗口里选中刚建好的 `data` 和 `local.d`。手动输入时，目录不存在、短横线不对或者路径格式不对，都会让容器创建失败。选好后，输入框里可能显示成 `/vol2/1000/docker/…` 这样带存储空间编号的完整路径，截图第二行就是这样，属于正常情况。

![飞牛 Docker 配置 CouchDB 存储映射](https://pic.eryinote.com/PicGo/20260525150012-8-08-couchdb-storage-mapping.webp)

接下来准备 CouchDB 的配置文件。

在电脑上新建一个纯文本文件，把下面这段内容粘贴进去。

```ini
[couchdb]
single_node = true
max_document_size = 50000000

[chttpd]
require_valid_user = true
max_http_request_size = 4294967296
enable_cors = true

[chttpd_auth]
require_valid_user = true
authentication_redirect = /_utils/session.html

[httpd]
WWW-Authenticate = Basic realm="couchdb"
enable_cors = true

[cors]
origins = app://obsidian.md,capacitor://localhost,http://localhost
credentials = true
headers = accept, authorization, content-type, origin, referer
methods = GET, PUT, POST, HEAD, DELETE
max_age = 3600
```

保存后把文件名改成 `local.ini`。保存时注意检查文件后缀，不要被文本编辑器自动补成 `local.ini.txt`，否则 CouchDB 无法正常识别。

![创建 CouchDB local.ini 配置文件](https://pic.eryinote.com/PicGo/20260525150012-9-09-couchdb-local-ini.webp)

用飞牛的「文件管理」把 `local.ini` 上传到前面建好的 `local.d` 文件夹。上传后「类型」一栏显示 `ini`，说明后缀没问题。

![把 local.ini 上传到 CouchDB 配置目录](https://pic.eryinote.com/PicGo/20260525150012-10-10-couchdb-local-ini-uploaded.webp)

回到 Docker 的高级设置，展开「环境变量」。前面几行是镜像自带的，不用动，在下面新增两行，设置 CouchDB 的管理员账号。

- `COUCHDB_USER` 填管理员用户名
- `COUCHDB_PASSWORD` 填一串足够长的强密码

用户名自己取，密码别用 `admin`、`123456` 这类一猜就中的组合。后面在 Obsidian 里连接 CouchDB 时，也要填这组用户名和密码。

![飞牛 Docker 设置 CouchDB 用户名和密码](https://pic.eryinote.com/PicGo/20260525150012-11-11-couchdb-env-vars.webp)

展开「端口设置」，检查端口映射。

CouchDB 在容器内部默认使用 `5984` 端口。为了减少配置时的混乱，建议本地端口也直接使用 `5984`。

- 本地端口 5984
- 容器端口 5984
- 协议 TCP

这样 CouchDB 的访问地址就是 `http://飞牛局域网 IP:5984`。

如果 5984 已经被其他服务占用，也可以把本地端口换成别的空闲端口（例如 15984），后面在 Obsidian 里填的地址也要跟着改成 `http://飞牛局域网 IP:15984`。右边的容器端口保持 5984 不动。

确认页里核对这几项。

- 容器名称是 `couchdb`
- 开机自动开启显示「是」
- 存储位置映射到 `/opt/couchdb/data` 和 `/opt/couchdb/etc/local.d`
- 环境变量里有 `COUCHDB_USER` 和 `COUCHDB_PASSWORD`
- 端口映射的容器端口是 `5984`

确认无误后勾选「创建后启动」，点击「创建容器」。

![飞牛确认 CouchDB 容器配置并创建](https://pic.eryinote.com/PicGo/20260525150012-12-12-couchdb-create-confirm.webp)

创建完成后回到「容器」列表。

`couchdb` 左侧亮起绿色圆点，并且能看到 CPU 和内存占用，说明 CouchDB 已经跑起来了。

![飞牛 CouchDB 容器运行状态](https://pic.eryinote.com/PicGo/20260525150012-13-13-couchdb-running.webp)

服务端到这里就部署好了，接下来回到 Obsidian 安装插件。

### Mac 端连接 CouchDB {#setup-livesync-on-mac}

打开 Mac 上的 Obsidian，进入「设置」里的「第三方插件」。第一次安装社区插件的完整步骤，可以看 [Obsidian 最新全平台插件安装教程](https://21obsidian.com/blog/obsidian-plugin-install-guide)。

在插件市场搜索 `livesync`，找到作者为 vrtmrz 的 `Self-hosted LiveSync`，点击「安装」。

![Obsidian 社区插件市场搜索 Self-hosted LiveSync](https://pic.eryinote.com/PicGo/20260525150012-14-14-livesync-plugin-search.webp)

安装后点击「启用」。第一次启用时可能弹出翻译提示，点 `OK` 继续，不影响后面的配置。

随后插件会拉起初始化向导。

Mac 是第一台设备，选择「我是第一次进行设置」，再点「是的，我要配置新的同步」。

![Self-hosted LiveSync 首次设置向导](https://pic.eryinote.com/PicGo/20260525150012-15-15-livesync-first-setup.webp)

连接方式选「手动输入服务器信息」，再点「我知道服务器详情，让我手动输入」。上面那个标着推荐的 Setup URI，是服务器安装脚本或者已经配好的设备生成的一串连接信息。这里是在飞牛上手动部署的 CouchDB，手里还没有这串信息。

![Self-hosted LiveSync 选择手动输入服务器信息](https://pic.eryinote.com/PicGo/20260525150012-16-16-livesync-manual-server-info.webp)

接下来是端到端加密设置。

建议开启端到端加密，并设置一个单独的加密密码（不要使用 CouchDB 的管理员密码）。后面在其他电脑或手机上接入同一个同步库时，也需要输入完全一致的加密密码。这个密码一旦遗忘，服务器上的数据即便还在也无法解密，建议保存在密码管理器中。

![Self-hosted LiveSync 设置端到端加密密码](https://pic.eryinote.com/PicGo/20260525150012-17-17-livesync-e2ee-password.webp)

`Obfuscate Properties` 就在加密密码下方。这个选项的作用是把远程服务器里能看到的文件路径、文件大小、创建时间、修改时间等属性也做一层混淆。开启后，即使有人能看到 CouchDB 里的原始数据，也更难直接看出你的文件结构。建议勾选，然后点击 `Proceed`。

![Self-hosted LiveSync 开启 Obfuscate Properties](https://pic.eryinote.com/PicGo/20260525150012-18-18-livesync-obfuscate-properties.webp)

服务器类型选 `CouchDB`，点「继续进行 CouchDB 设置」。

![Self-hosted LiveSync 选择 CouchDB 服务器类型](https://pic.eryinote.com/PicGo/20260525150012-19-19-livesync-select-couchdb.webp)

在 `CouchDB Configuration` 面板里填写连接信息。

- URL 填飞牛的局域网地址，比如我这里是 `http://192.168.31.158:5984`
- 用户名和密码填前面在环境变量里设的 `COUCHDB_USER` 和 `COUCHDB_PASSWORD`
- 数据库名称自己取，我这里用 `obsidian_db`

数据库名称可以自己设定（例如 `obsidian_db`），但不要使用大写字母、空格和特殊字符，也不要以下划线开头。

这里会看到一条提醒，说明移动端通常需要 HTTPS 连接。现在我们先把电脑端的局域网流程跑通，远程访问放到后面单独处理。

`Use Internal API` 先不要勾选。只有遇到跨域问题且普通方式无法连接时，再考虑开启。

填好后，先点击 `Detect and Fix CouchDB Issues`。下方显示 `All checks passed successfully!` 后，再点击 `Test Settings and Continue`。

![Self-hosted LiveSync 检测 CouchDB 连接配置](https://pic.eryinote.com/PicGo/20260525150012-20-20-livesync-couchdb-checks.webp)

随后出现的提示代表连接已经配置成功，插件准备把当前设备里的库作为首份同步数据初始化到服务器上。

点击 `Restart and Initialise Server`。

![Self-hosted LiveSync 初始化远程服务器](https://pic.eryinote.com/PicGo/20260525150012-21-21-livesync-initialise-server.webp)

接下来可能会弹出 `Fetch Remote Configuration Failed`。第一次配置全新的服务器时，远端还没有任何历史配置可以读取，这个提示属于正常现象，直接点击 `Skip and proceed` 即可。

![Self-hosted LiveSync 跳过首次远程配置读取失败提示](https://pic.eryinote.com/PicGo/20260525150012-22-22-livesync-skip-remote-config.webp)

插件会重启同步流程，右上角陆续弹出本地数据库重置、远程数据库已创建或连接之类的提示。只要没有持续报错，等下一个窗口出现就行。

### 确认推荐修复项 {#apply-recommended-fixes}

连接建立后，插件通常会弹出「配置诊断」，检查当前笔记库的 LiveSync 设置适不适合跨设备同步，并列出要调整的项目。点「确定」开始处理。

![Self-hosted LiveSync 配置诊断提示](https://pic.eryinote.com/PicGo/20260525150012-23-23-livesync-config-diagnosis.webp)

之后会逐项询问，按插件推荐全部点「修复」。修复项处理完，插件会弹出最后一道确认，决定服务器上的数据怎么建立。

### 用当前设备初始化服务器 {#overwrite-server-from-vault}

下面这个窗口表示，插件将删除服务器上现有的 LiveSync 同步数据，然后用当前设备里的 Obsidian 笔记库重新生成一份服务器数据。

如果你是第一次配置一个空的 CouchDB 数据库，这是正常流程。

但如果这个 CouchDB 里已经有你正在使用的同步数据，就不要随便点，因为它会把服务器端原来的同步数据覆盖掉。在本教程里，我们使用的是一个全新的测试库，所以可以继续。

![Self-hosted LiveSync 用当前设备初始化服务器](https://pic.eryinote.com/PicGo/20260525150012-24-24-livesync-overwrite-server.webp)

这里需要勾选三个确认项。

- 我知道其他手机或电脑上的更改可能会丢失
- 我知道其他设备需要重新设置同步信息
- 我知道这个动作执行后无法撤销

下面还会询问是否已经备份。如果是正式使用的笔记库，建议先复制整个文件夹做一份本地备份，再选择 `I have created a backup of my Vault`。如果和我一样是在测试库里演示，也可以选择 `I understand the risks and will proceed without a backup`。

确认后，点击 `I Understand, Overwrite Server`。

随后可能会出现一个提示，说本机设置和服务器设置略有不同，插件已经用服务器设置补齐了不兼容的部分，这里点 `OK`。

如果继续出现询问 `Do you want to send all chunks before replication?`，第一次初始化服务器时建议点「是」，让插件先把当前库的数据块发送到服务器，再开始后续同步。

如果出现数据库大小通知，自建飞牛 CouchDB 可以先选择 `2GB（标准）`。这个设置只是提醒用的上限，不代表立刻占用 2GB 空间。

到这里，Mac 这台设备上的 Self-hosted LiveSync 就已经配置完成了。

### 在 Windows 上接入已有同步 {#add-windows}

目前我们已经完成的是第一台设备（Mac 端）的初始化。Windows 端不要再重新初始化服务器，它要做的是加入 Mac 已经建立好的同步配置。

先回到已经配置好的 Mac，打开 Self-hosted LiveSync 的设置页，进入带有小巫师图标的标签页。

在「设置其他设备」里，点击「将当前设置复制为设置 URI」右侧的「复制」。

![在 Mac 上复制 Self-hosted LiveSync Setup URI](https://pic.eryinote.com/PicGo/20260525150012-25-25-livesync-copy-setup-uri.webp)

如果前面开启了端到端加密，插件会让你输入一个密码来保护即将复制出来的 Setup URI。为了避免混乱，可以直接使用前面端到端加密时的同一个密码。后面在 Windows 或手机上导入这段 URI 时，也要输入同一个密码。

![给 Self-hosted LiveSync Setup URI 设置保护密码](https://pic.eryinote.com/PicGo/20260525150012-26-26-livesync-setup-uri-password.webp)

复制成功后，插件会提示 `Your Setup URI is ready to be copied`，这时 Setup URI 已经在剪贴板里。

![Self-hosted LiveSync Setup URI 已复制完成](https://pic.eryinote.com/PicGo/20260525150012-27-27-livesync-setup-uri-ready.webp)

把这段 Setup URI 发到 Windows。可以用局域网传输、聊天工具、剪贴板同步，或者临时保存成文本文件。这段 URI 里面包含连接服务器所需的信息，不要发到公开地方。

回到 Windows，先安装并启用 `Self-hosted LiveSync`。首次向导里选择「我要将设备加入现有同步配置」，然后点击「是的，我要把这台设备加入现有同步」。

![Windows 端加入已有 LiveSync 同步配置](https://pic.eryinote.com/PicGo/20260525151548-1-28-livesync-windows-join-existing.webp)

接下来选择导入方式。建议选择「使用 Setup URI」，这种方式会把服务器地址、数据库名称、用户名等设置一次性带过来，出错概率比手动重新输入低得多。

![Windows 端选择使用 Setup URI 导入配置](https://pic.eryinote.com/PicGo/20260525151548-2-29-livesync-import-setup-uri.webp)

把刚才从 Mac 复制出来的 Setup URI 粘贴进去，再输入对应密码。如果下方出现 `The Setup-URI is valid and ready to use`，说明这段 URI 可以使用，然后点击 `Test Settings and Continue`。

![Windows 端验证 Self-hosted LiveSync Setup URI](https://pic.eryinote.com/PicGo/20260525151548-3-30-livesync-setup-uri-valid.webp)

连接通过后，插件会提示准备从服务器获取同步数据。这里点击 `Restart and Fetch Data`，让 Windows 从服务器下载最新同步数据，并用服务器上的数据重建本机的 LiveSync 本地数据库。

![Windows 端从服务器获取 LiveSync 数据](https://pic.eryinote.com/PicGo/20260525151548-4-31-livesync-windows-fetch-data.webp)

随后可能会出现「重置此设备上的同步」确认页。这里要根据 Windows 这个库的实际状态选择。

- 如果 Windows 是一个全新的空库，或者里面只有刚刚新建的少量空文件，选第二项 `This Vault is empty, or contains only new files that are not on the server.`
- 如果 Windows 是从 Mac 完整复制过来的库，内容几乎和服务器一致，选第一项 `The files in this Vault are almost identical to the server's.`
- 如果 Windows 这边已经编辑过很多文件，而且不确定和服务器是否一致，才选第三项 `There may be differences between the files in this Vault and the server.`

第三项最谨慎，但也最容易产生大量冲突记录，因为插件会重新检查每个文件的元数据。根据实际情况选择即可，不用一律选第三项。

无论选哪一项，继续前都建议先备份 Windows 里的笔记库。确认后点击 `Reset and Resume Synchronisation`。

![Windows 端选择重置同步数据的方式](https://pic.eryinote.com/PicGo/20260525151548-5-32-livesync-windows-reset-choice.webp)

如果接入后没有自动开始同步，打开 LiveSync 的设置页，切到带循环箭头图标的「同步设置」，把「同步预设」设为 `LiveSync 同步`，点击「应用」。

![Self-hosted LiveSync 设置同步预设](https://pic.eryinote.com/PicGo/20260525151548-6-33-livesync-sync-preset.webp)

### 手机端接入同步 {#add-phones}

安卓和 iPhone 加入同步的步骤和 Windows 一样。安装并启用 `Self-hosted LiveSync` 后，首次向导选「我要将设备加入现有同步配置」。

导入方式有两种。可以像 Windows 一样选「使用 Setup URI（推荐）」，把 URI 粘贴进来，截图里的手机就是这样导入的。也可以选「扫描二维码（移动端推荐）」，在 Mac 的「设置其他设备」里点「使用QR码」，用手机摄像头扫一下，省得在手机上处理那一长串字符。

![手机端 Self-hosted LiveSync 扫码接入同步](https://pic.eryinote.com/PicGo/20260525150012-34-34-livesync-mobile-setup-qr.webp)

输入密码解密后，后面的窗口和 Windows 上一样。手机上通常是全新的空库，「重置此设备上的同步」选第二项 `This Vault is empty…`，最后点 `Restart and Fetch Data`，从服务器拉取笔记。

![手机端导入 Self-hosted LiveSync 同步配置](https://pic.eryinote.com/PicGo/20260525150012-35-35-livesync-mobile-import-uri.webp)

### 插件与设置同步 {#customization-sync}

上面这些步骤只同步笔记和附件。第三方插件、主题、快捷键和 Obsidian 本身的设置，LiveSync 用另一套机制单独管理。

LiveSync 里有两个容易混淆的功能。

- `Hidden Files Sync`，偏向同步隐藏文件，不作为同步插件设置的主要入口
- `Customization Sync`，用来同步 Obsidian 设置、主题、代码片段和插件配置

想让其他设备也用上 Mac 上的插件和设置，就配置 `Customization Sync`。

打开 LiveSync 的设置页，切到带小巫师图标的标签页，把「启用高级功能」和「启用高级用户功能」两个开关打开。这两个开关关着时，部分高级同步入口不会出现。

![Self-hosted LiveSync 开启高级功能和高级用户功能](https://pic.eryinote.com/PicGo/20260601221130-1-01-livesync-enable-advanced.webp)

打开后，顶部会多出几个标签页。切换到带插头图标的 `Customization sync`，先给当前设备起一个好认的名字，比如截图里的 `M5Max`，或者 `MacBook`、`iPhone`。之后在其他设备上挑选套用哪台设备的配置时，就靠这个名字区分。设备名要在打开开关前填好，界面上也写着，启用自定义同步后，要先关掉它才能修改设备名。

然后打开「启用自定义同步」。

![Self-hosted LiveSync 进入 Customization Sync 页面并启用自定义同步](https://pic.eryinote.com/PicGo/20260601221130-2-02-livesync-customization-entry.webp)

继续往下，把「自动扫描自定义设置」「定期扫描自定义设置」「通知自定义设置」三个开关也打开，再点页面底部的 `Open`，打开 `Customization Sync (Beta3)` 窗口。

![Self-hosted LiveSync 自定义同步相关选项](https://pic.eryinote.com/PicGo/20260601221130-3-03-livesync-customization-options.webp)

后面要用到的 `Scan changes`、`Sync once`、`Refresh`、`Select All Shiny` 和 `Apply All Selected` 都在窗口顶部这一排。截图里标着 ① ② 的两个按钮，留到第二台设备上最后两步再点。

![Self-hosted LiveSync 在其他设备上套用自定义设置](https://pic.eryinote.com/PicGo/20260601221130-4-04-livesync-apply-customization.webp)

在第一台设备，也就是已经配好的 Mac 上，按这个顺序操作。

1. 点击 `Scan changes`，扫描这台设备上的设置
2. 扫描完成后点击 `Sync once`，把设置上传到服务器
3. 等右上角的同步状态回到 `↑ 0 ↓ 0`

在第二台设备上，按这个顺序操作。

1. 先正常同步一次笔记
2. 用同样的路径打开 `Customization Sync (Beta3)` 窗口，点击 `Refresh`
3. 点击 `Select All Shiny`，选中所有新配置
4. 点击 `Apply All Selected`，套用这些设置
5. 重启 Obsidian

**同时在用 FLO.W Core 的话**，第二台设备重启后，先退出受限模式、启用 FLO.W Core，再同步一次。新设备第一次同步会带上它那份不完整的插件启用清单，其他设备上的第三方插件会被一起关掉。遇到这种情况，到那台设备的「设置」里的「第三方插件」把插件重新打开就行。

### 同步异常排查 {#troubleshoot-sync-failures}

某台设备接入后没有自动同步时，先别急着重置数据库。

最常见的原因是几台设备的同步预设不一致。在每台设备的「同步设置」里，把「同步预设」统一设为 `LiveSync 同步`，点击「应用」。这个预设会打开 LiveSync 常用的实时同步配置，大多数人直接用它就行。

![Self-hosted LiveSync 同步预设排查位置](https://pic.eryinote.com/PicGo/20260525150012-36-36-livesync-sync-preset-troubleshoot.webp)

如果还是不同步，按下面的顺序逐项检查。

- 在这台设备的浏览器里打开 `http://飞牛局域网 IP:5984`，能弹出登录框或看到 CouchDB 的欢迎信息，说明网络是通的
- 数据库名称、用户名和密码，和第一台设备完全一致
- 端到端加密密码一致
- 这个笔记库没有同时交给 iCloud、OneDrive 或坚果云同步，两个同步工具同时改同一批文件，很容易互相打架
- 打开 LiveSync 的日志，看有没有网络超时、认证失败或 CORS 跨域拦截之类的报错

执行 Reset、Overwrite 或 Fetch 这类操作前，先把整个笔记库文件夹备份一份。同步方向上，第一台设备用自己的笔记库覆盖服务器，之后接入的设备都从服务器获取数据。方向反了，就会拿一台设备上的旧数据或空库，把服务器上的新数据整份换掉。

## 公网同步 {#public-sync}

因为飞牛目前还不支持统一网关直接访问 Docker，如果需要公网同步，目前暂时不支持这个需求，等后续飞牛系统支持后我会再更新补充，这里先暂时留空。

## 方案权衡与使用建议 {#conclusion}

这套方案的核心特点是同步无感、延迟极低。LiveSync 只同步发生变化的数据块，日常写笔记几乎没有等待感。端到端加密加上自建 NAS，数据完全留在自己手里，CouchDB 对多设备版本冲突的处理也比普通网盘更可靠，简单冲突会自动合并，复杂冲突会保留标记方便人工核对。

不过它的配置门槛确实偏高，容易遇到阻碍的环节集中在 Docker 目录映射、CouchDB 配置文件、端口设置、端到端加密密码，以及多设备接入时的数据覆盖方向。

另外，LiveSync 的数据库会随着长期使用逐渐变大。文件删除后，已经生成过的数据块不一定会立刻从数据库中彻底抹除，因为这些数据块还可能用于历史版本、冲突处理和其他文件的复用。换句话说，即便在笔记库里删除了文件，CouchDB 的占用空间也不会马上成比例下降。

如果平时经常批量删除、重命名或移动大量文件，数据库膨胀会更明显。真正需要缩减数据库体积时，最彻底的办法是执行 LiveSync 的重建流程，让插件根据当前笔记库的文件重新构建本地和远程数据库。可以在笔记库根目录放置一个空白文件 `flag_rebuild.md`（旧版本叫 `redflag2.md`）后重启 Obsidian，插件就会进入重建流程。执行前一定先做好本地备份，确认其他设备上的修改都已经同步完毕。

如果只是想要一个更省心的方案，[Remotely Save 配合飞牛 WebDAV](https://21obsidian.com/blog/obsidian-remotely-save-fn-connect-webdav) 或者官方 Obsidian Sync 会简单很多，可调的选项少，出了问题也好排查。LiveSync 更适合已经有 NAS、希望打完字几秒内同步到其他设备、也愿意花精力折腾配置的人。

建议先按这篇把局域网内的一台 Mac 和一台 Windows 跑通，确认双端来回同步都顺畅后，再考虑后续的拓展。不要一开始就把所有设备、插件配置和复杂大文件全部塞进去，一旦出错，很难快速定位问题出在哪一环。

笔记库能在不同设备之间流转之后，如果配合 FLO.W Obsidian 使用，先按 [新手起步](https://21obsidian.com/docs/getting-started) 把 `FLO.W Obsidian` 作为独立的笔记库打开，再将这个笔记库接入同步即可。
