---
title: 用飞牛 NAS Docker 搭建 Obsidian Fast Note Sync 多端同步
category: blog
url: https://21obsidian.com/blog/obsidian-fast-note-sync-fn-docker
updated_at: 2026-06-04
---

# 用飞牛 NAS Docker 搭建 Obsidian Fast Note Sync 多端同步

> 用飞牛 NAS Docker 部署 Fast Note Sync 服务端，并配置 Obsidian 插件完成 Mac、iPhone 与多设备之间的笔记库同步。

官网原文：https://21obsidian.com/blog/obsidian-fast-note-sync-fn-docker
可用小节锚点：`#deploy-fast-note-sync-server`（在飞牛 Docker 配置服务端）、`#connect-mac-to-server`（安装并配置电脑端 Obsidian 插件）、`#connect-iphone-and-devices`（配置 iPhone 与移动设备）、`#configure-plugin-sync-options`（插件常用设置与同步控制）、`#why-choose-fast-note-sync`（总结）

Fast Note Sync 是一个需要自建服务端的 Obsidian 同步插件。它的运行逻辑是在 NAS、服务器或一台常开机的电脑上跑一个轻量同步服务，再让每台设备里的 Obsidian 插件通过授权连接到这个服务。

这篇文章以飞牛 NAS 的 Docker 为例演示。如果你用的是群晖、威联通，或者常开机的一台 Mac mini，底层思路完全一致。

如果你还没确定哪种同步方式适合自己，可以先看 [Obsidian 同步方案总览](https://21obsidian.com/sync) 与 [Obsidian 11 种主流同步方案对比](https://21obsidian.com/blog/obsidian-sync-methods-comparison)。

## 在飞牛 Docker 配置服务端 {#deploy-fast-note-sync-server}

Fast Note Sync 需要先部署服务端，容器跑起来之后，再把网页后台生成的授权配置导入到各设备的 Obsidian 插件里

先打开飞牛的「文件管理」，进入平时放 Docker 数据的 `docker` 文件夹。如果之前没有这个文件夹，就先建一个

然后在 `docker` 文件夹里新建一个项目文件夹，名字可以用 `obsidian-fast-note-sync`

进入这个项目文件夹，继续新建两个子文件夹

- `config`，用来保存服务端配置
- `storage`，用来保存数据库、日志和同步文件

完整的文件夹层级结构如下

```txt
docker
└── obsidian-fast-note-sync
    ├── config
    └── storage
```

![飞牛文件管理中创建 obsidian-fast-note-sync、config 和 storage 文件夹](https://pic.eryinote.com/PicGo/20260604091920-2-cleanshot-2026-06-04-at-07-12-56-2x.webp)

接着打开飞牛的 Docker 应用，进入左侧的 Compose 页面，点击「新增项目」

![飞牛 Docker Compose 页面点击新增项目](https://pic.eryinote.com/PicGo/20260604091920-3-cleanshot-2026-06-04-at-07-15-28-2x.webp)

项目名称填写 `obsidian-fast-note-sync`

路径选择刚才创建的 `obsidian-fast-note-sync` 文件夹。如果你的飞牛 NAS 挂载了多个存储空间，这里确认选到的是刚才放 `config` 和 `storage` 的目录

来源选择「创建 docker-compose.yml」，然后粘贴下面这段配置

```yaml
services:
  fast-note-sync-service:
    image: haierkeys/fast-note-sync-service:latest
    container_name: fast-note-sync-service
    restart: always
    ports:
      - "9000:9000"
    volumes:
      - ./config:/fast-note-sync/config
      - ./storage:/fast-note-sync/storage
```

粘贴以后，重点检查 `volumes` 下面的两行

```yaml
- ./config:/fast-note-sync/config
- ./storage:/fast-note-sync/storage
```

这里的 `./config` 和 `./storage` 代表当前项目目录下的两个子文件夹，也就是前面手动建好的目录。后面的 `/fast-note-sync/config` 和 `/fast-note-sync/storage` 是容器内部的固定路径，保持原样即可

勾选「创建项目后立即启动」，点击「确认」，等待镜像拉取和容器启动完成

启动成功后，在容器列表里能看到 `fast-note-sync-service`，端口状态显示为 `9000:9000`

![Fast Note Sync 服务端容器启动成功](https://pic.eryinote.com/PicGo/20260604091920-6-cleanshot-2026-06-04-at-07-22-19-2x.webp)

接着在浏览器打开访问地址，格式为你的飞牛局域网 IP 加上 9000 端口

例如我的飞牛内网地址是 `192.168.31.158`，就在浏览器打开 `http://192.168.31.158:9000`

能看到 Fast Note Sync 的注册页面，说明服务端已经成功运行

![浏览器打开 Fast Note Sync 注册页面](https://pic.eryinote.com/PicGo/20260604091920-7-cleanshot-2026-06-04-at-07-23-21-2x.webp)

第一次访问需要先注册一个管理员账号。完成注册并登录后，就会进入服务端的控制台后台

![Fast Note Sync 服务端后台首页](https://pic.eryinote.com/PicGo/20260604091920-9-cleanshot-2026-06-04-at-07-53-01-2x.webp)

## 安装并配置电脑端 Obsidian 插件 {#connect-mac-to-server}

服务端就绪后，先以 Mac 为例连接笔记库

在电脑上的 Obsidian 里打开社区插件，搜索 `Fast Note Sync`，点击安装并启用。如果你以前没有安装过第三方插件，可以参考 [Obsidian 最新全平台插件安装教程](https://21obsidian.com/blog/obsidian-plugin-install-guide) 开启社区插件功能

![Obsidian 社区插件里安装 Fast Note Sync](https://pic.eryinote.com/PicGo/20260604091920-1-cleanshot-2026-06-03-at-21-42-38-2x.webp)

回到网页控制台，打开左侧的「笔记库管理」。初次使用还没有添加过库，点击卡片中的「一键授权 Obsidian」

![Fast Note Sync 笔记库管理里点击一键授权 Obsidian](https://pic.eryinote.com/PicGo/20260604091920-8-cleanshot-2026-06-04-at-07-52-21-2x.webp)

在弹出的窗口里填写设备备注，比如输入「我的 Mac」，方便后续在管理列表里识别

![选择授权设备备注](https://pic.eryinote.com/PicGo/20260604091920-10-cleanshot-2026-06-04-at-07-53-34-2x.webp)

点击生成授权，随后点击界面上的「一键授权到 Obsidian」

![生成授权后点击一键授权到 Obsidian](https://pic.eryinote.com/PicGo/20260604091920-11-cleanshot-2026-06-04-at-07-56-25-2x.webp)

浏览器会通过协议直接唤醒电脑上的 Obsidian 软件，插件会自动把服务端地址和授权令牌填充进去，并自动开始同步当前笔记库。右上角弹出「同步完成」提示即代表初次同步成功

![Obsidian 插件自动导入授权配置并完成同步](https://pic.eryinote.com/PicGo/20260604091920-12-cleanshot-2026-06-04-at-07-56-48-2x.webp)

回到浏览器后台，点击侧边栏的「笔记管理」。在这里能看到刚同步上来的所有笔记和文件夹结构，说明 Mac 端的笔记已经完整上传到了飞牛 NAS

![Fast Note Sync Web 管理界面显示已同步的笔记和文件夹](https://pic.eryinote.com/PicGo/20260604091920-13-cleanshot-2026-06-04-at-07-58-50-2x.webp)

## 配置 iPhone 与移动设备 {#connect-iphone-and-devices}

iPhone 端先准备一个纯本地的空白笔记库，具体步骤如下

1. 在 iPhone 上打开 Obsidian，点击 `Create new Vault`
2. 填写一个库名称，不需要和电脑端名字完全一致
3. 选择保存在「我的 iPhone」本地目录，不要勾选 `Store in iCloud`
4. 点击 `Create` 创建并进入这个空白库
5. 在手机端同样搜索安装并启用 `Fast Note Sync` 插件

空白库准备好后，回到电脑端的 Fast Note Sync 网页后台。在「笔记库管理」页面找到刚才同步好的笔记库，点击右上角的「授权 Obsidian」

![Fast Note Sync 网页端为已有笔记库授权新设备](https://pic.eryinote.com/PicGo/20260604091920-14-cleanshot-2026-06-04-at-08-16-52-2x.webp)

设备备注填写「我的 iPhone」，勾选「仅限访问当前笔记库」，然后点击「生成授权令牌」。

![为 iPhone 生成仅限当前笔记库的授权令牌](https://pic.eryinote.com/PicGo/20260604091920-15-cleanshot-2026-06-04-at-08-17-23-2x.webp)

生成后会获得一段 JSON 格式的文本令牌。把这段代码复制下来，发送到手机上

在 iPhone 上复制这段令牌，打开手机端 Obsidian 的 Fast Note Sync 插件设置。在「远端配置」一栏点击「粘贴服务器授权配置」，手机端就会自动解析参数并开始把服务端的笔记拉取到手机本地

![iPhone Obsidian 插件里粘贴服务器授权配置](https://pic.eryinote.com/PicGo/20260604091920-16-cleanshot-2026-06-04-at-08-19-56-2x.webp)

其他平板、安卓手机或另一台笔记本电脑，完全沿用这套接入方式。在新设备上建好纯本地库，在网页端为该设备签发专属令牌，粘贴进插件即可

## 插件常用设置与同步控制 {#configure-plugin-sync-options}

在插件设置的「通用」面板中，可以根据自己的网络环境切换更新源。国内宽带环境下优先选择「腾讯 cnb」，拉取插件版本会更稳定

![Fast Note Sync 插件通用设置里选择更新源](https://pic.eryinote.com/PicGo/20260604091920-17-cleanshot-2026-06-04-at-08-27-01-2x.webp)

进入「同步控制」面板，插件默认会同步 Markdown 笔记和图片等各类附件。下方有一个「配置项同步」开关，负责把 `.obsidian` 目录里的插件列表、外观主题和热键配置同步到其他设备

跨设备使用电脑和手机时，建议先关闭配置项同步。桌面端和移动端的屏幕尺寸与交互逻辑悬殊，很多电脑端常用的插件在手机端无法正常运行，强行同步全套配置可能导致移动端启动卡死或崩溃。通常更推荐保持关闭，只同步笔记和附件，让两端保持各自独立的外观和插件环境

![Fast Note Sync 插件同步控制设置](https://pic.eryinote.com/PicGo/20260604091920-18-cleanshot-2026-06-04-at-08-28-05-2x.webp)

Fast Note Sync 也提供了完整的路径排除、扩展名排除与白名单机制。遇到不需要同步的大体积素材文件夹或者临时缓存，直接填入排除路径即可

日常使用时，Obsidian 左侧功能栏会常驻 Fast Note Sync 的快捷图标。点击它可以手动触发同步、执行完整检查、查看同步日志，或者进入服务端的回收站找回误删的文档

![Obsidian 侧边栏 Fast Note Sync 同步按钮和操作菜单](https://pic.eryinote.com/PicGo/20260604091920-19-cleanshot-2026-06-04-at-08-29-25-2x.webp)

## 总结 {#why-choose-fast-note-sync}

整体体验下来，Fast Note Sync 最明显的优势是配置过程更短。只要熟悉 Docker，服务端几分钟就能跑起来；就算没怎么配过 NAS 容器，按上面的截图一步步走，也基本不会卡在看不懂的参数里。飞牛 Docker 这套流程最麻烦的地方，其实只有确认文件夹真实路径和 Compose 里的目录映射，搞懂之后就没问题了。

服务端一旦配置完成，多端接入就更简单了。无论 Mac、iPhone、iPad 还是其他电脑，本质上都是在网页端生成一个授权令牌，再粘贴到对应设备的 Obsidian 插件里。新设备不需要重新理解整套同步原理，也不用在每台设备上重复填一堆服务端参数，这一点比很多自建同步方案省心。

因为是国内开发者维护，插件和后台都是地道的中文界面，不用对着机翻英文配置项猜测。很多国外插件的问题是设置模块分散，用是能用，但折腾起来确实麻烦，普通用户很难判断自己到底配对了没有。

和 LiveSync 相比，Fast Note Sync 更适合普通 NAS 用户的长期使用。LiveSync 同步速度很快，也支持端到端加密，但底层要维护 CouchDB 数据库，长期使用后数据库膨胀、压缩、同步状态异常这些问题都可能出现，排查起来也是个负担。Fast Note Sync 直接围绕笔记库和文件管理展开，不需要额外理解一套数据库的维护逻辑。

而且实际同步速度很快，Mac 上写完，iPhone 通常很快就能拉到更新。更关键的是，它的网页后台可以直接查看笔记，甚至可以不打开 Obsidian，在浏览器里查看和编辑内容。再加上历史版本、回收站、全量备份和增量备份，对重要笔记库会多一层保障。把数据放在自己的 NAS 上，再额外做一层备份，安全感会比单纯依赖某个网盘同步踏实很多。

不过 Fast Note Sync 目前还不支持端到端加密，如果你打算把服务暴露到公网，账号安全、访问入口和备份策略仍然要考虑到这点。此外，插件本身也还有 AI 相关能力可以挖掘，不过这篇文章就先只讲同步，AI 联动等以后再单独更新一篇文章。

把同步底座搭稳之后，你的 Obsidian 笔记库就具备了可靠的多端流转能力。如果配合 FLO.W Obsidian 使用，先按 [新手起步](https://21obsidian.com/docs/getting-started) 把 `FLO.W Obsidian` 作为独立的笔记库打开，再按本文接入多端同步即可。

如果你更倾向于零 Docker 的轻量方案，可以参考 [飞牛 WebDAV + Remotely Save 教程](https://21obsidian.com/blog/obsidian-remotely-save-fn-connect-webdav)；如果你的笔记包含极度敏感的商业隐私、明确需要端到端加密，建议继续阅读 [LiveSync 飞牛 NAS 自建教程](https://21obsidian.com/blog/obsidian-livesync-fn-nas-couchdb)。还在多种方案间犹豫的朋友，可以随时回到 [Obsidian 同步方案总览](https://21obsidian.com/sync) 挑选最适合自己硬件与精力的路线
