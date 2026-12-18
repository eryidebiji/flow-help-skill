---
title: 用 Obsidian 官方同步实现多设备流转
category: blog
url: https://21obsidian.com/blog/obsidian-official-sync
updated_at: 2026-10-05
---

# 用 Obsidian 官方同步实现多设备流转

> 说明 Obsidian Sync 的购买方案选择、远程仓库创建、端到端加密与选择性同步配置，以及多端同步时避免文件冲突的具体方法。

官网原文：https://21obsidian.com/blog/obsidian-official-sync
可用小节锚点：`#overview`（方案定位与选型建议）、`#setup`（配置步骤）、`#sign-in-and-enable-sync`（注册与登录账号）、`#buy-plan`（购买同步方案）、`#create-remote-vault`（创建远程仓库与端到端加密）、`#selective-sync`（配置选择性同步范围）、`#connect-other-devices`（移动端接入流程）、`#新建手机纯本地库`（新建手机纯本地库）、`#登录官方同步账号`（登录官方同步账号）、`#连接已有远程仓库`（连接已有远程仓库）、`#开启文件与插件同步选项`（开启文件与插件同步选项）、`#enable-mobile-plugins`（退出受限模式与启用插件）、`#confirm-sync`（同步状态检查与日志排查）、`#faq`（常见疑问与边界说明）、`#dont-mix-with-icloud`（与 iCloud 混用的冲突风险）、`#when-standard-is-enough`（Standard 方案容量与文件上限）、`#lost-encryption-password`（加密密码遗忘的应对办法）、`#plugins-themes`（插件配置与外观主题的同步范围）、`#who-its-for`（适合人群与方案权衡）、`#related`（相关同步方案）

## 方案定位与选型建议 {#overview}

Obsidian 官方同步（Obsidian Sync）是所有同步路线里最省心的一种。它通过官方内置的核心插件连接云端服务，不需要安装第三方同步插件，也不需要折腾服务器与中转服务。

使用时只要登录同一个 Obsidian 账号，建立一个加密的远程仓库，把其他电脑和手机接入进来，笔记就能在 Mac、Windows、iPhone、Android 和 Linux 之间顺畅流转。

这项服务主要适合以下使用场景。

- 追求省心，不想把时间耗费在环境配置和网络排查上
- 常用设备跨越桌面端和移动端，需要在不同系统之间频繁流转
- 希望外观主题、快捷键配置与核心插件设置能随笔记一并同步
- 依赖版本历史，误删误改后需要保留安全撤回的底牌

如果对订阅费用较为敏感，或者本身具备维护 Git、NAS、WebDAV 的动手经验，官方同步未必是最划算的选择。它省心的地方在于抹平了底层配置门槛，让同步回归为一个开箱即用的基础功能。

在方案定价上，Sync Standard 年付折合每月 4 美元，月付为每月 5 美元；Sync Plus 年付折合每月 8 美元，月付为每月 10 美元。Standard 提供 1 个同步仓库、1 GB 存储空间、5 MB 单文件上限和 1 个月的版本历史。Plus 提供 10 个同步仓库、10 GB 起步空间、200 MB 单文件上限和 12 个月的版本历史，支持进一步付费扩容。

大多数以文字记录为主的用户，从 Standard 方案起步就已经足够。只要笔记库里以 Markdown 文本、常规配图和少量文档为主，1 GB 空间可以使用相当长时间。如果有多个独立的笔记库需要同步，或者平时需要频繁在笔记中嵌入音视频、高清无损大图和百兆以上的 PDF，再考虑升级到 Plus。

同步和独立备份是两码事。Obsidian Sync 虽然自带版本历史与误删恢复，但它终究属于多端联动机制，某台设备上的误删操作依然会在联网后同步抹掉其他设备上的对应文件。重要的数据资产，建议依然在本地保留定期的冷备份。

## 配置步骤 {#setup}

### 注册与登录账号 {#sign-in-and-enable-sync}

打开 Obsidian 的「设置」面板，在左侧导航栏中找到「同步」。还没注册过账号可以点击「注册」，已有账号直接输入邮箱和密码登录。

![Obsidian 官方同步注册和登录入口](https://pic.eryinote.com/PicGo/20260528121323-1-01-register-login.webp)

如果设置侧边栏中没有显示「同步」选项，先进入「核心插件」列表开启「同步」。Sync 属于官方核心插件，不需要前往第三方社区市场下载。

![在核心插件里开启 Obsidian Sync](https://pic.eryinote.com/PicGo/20260528121323-2-02-core-plugin.webp)

如果当前的笔记库已经放在 iCloud、OneDrive、Dropbox 等网盘的同步文件夹里，Obsidian 会主动弹出冲突风险提示。

![Obsidian Sync 检测到第三方文件同步冲突](https://pic.eryinote.com/PicGo/20260528121323-3-03-sync-conflict-warning.webp)

多套同步服务同时接管同一个文件夹，极易引发文件写入冲突、旧版本覆盖新版本以及附件损坏。启用 Obsidian Sync 之后，这个笔记库单独交给 Sync 管理即可，不用再叠加其他网盘的文件同步机制。

### 购买同步方案 {#buy-plan}

购买入口位于 [Obsidian 官网账号页面](https://obsidian.md/zh/account/sync)。

登录账号后进入 Sync 管理页面，点击「购买 Sync」。

![Obsidian Sync 购买入口](https://pic.eryinote.com/PicGo/20260528121323-4-04-buy-sync.webp)

支付渠道支持银行卡、PayPal、微信与支付宝，国内用户选择微信或支付宝支付相对更为便捷。

![Obsidian Sync 支付方式](https://pic.eryinote.com/PicGo/20260528121323-5-05-payment-methods.webp)

选购前建议先检查笔记库中是否有超大附件。如果单个附件都不超过 5 MB，Standard 方案完全可以满足需求，支持无限数量的设备连接。

![Obsidian Sync Standard 方案](https://pic.eryinote.com/PicGo/20260528121323-6-06-sync-standard-plan.webp)

后续如果空间不够用，或者需要同步多个独立的笔记库，随时可以在后台补差价升级到 Plus。

完成支付仅代表账号获得了 Sync 权益，当前本地库并不会立刻开始上传，还需要回到客户端建立专属的远程仓库。

### 创建远程仓库与端到端加密 {#create-remote-vault}

回到 Obsidian 设置里的「同步」面板，点击选择或新建远程仓库。

![选择 Obsidian Sync 远程仓库](https://pic.eryinote.com/PicGo/20260528121323-7-07-select-remote-vault.webp)

这里的远程仓库指 Sync 在官方云端为你的笔记库开辟的存储槽位，与本地文件夹相互对应。

如果列表中尚无项目，点击「新建远程仓库」。

![创建 Obsidian Sync 远程仓库](https://pic.eryinote.com/PicGo/20260528121323-8-08-create-remote-vault.webp)

创建时需要逐项确认以下关键参数。

- 远程仓库名称，建议直接使用当前的笔记库名称
- 存储区域，选择地理位置离自己最近的节点，国内通常选择 Asia
- 加密模式，选择「端到端加密」，所有数据在离开本地设备前都会在本地完成高强度加密
- 自定义加密密码，这个密码用于解密远端数据，独立于账号登录密码，建议保存在密码管理器里，一旦遗失官方也无法找回明文
- 确认创建，区域节点和加密方式一旦设定后无法中途更改

建立连接后，FLO.W Core 用户的文件夹排除列表保持留空，直接点击「开始同步」。

![连接成功后点击开始同步](https://pic.eryinote.com/PicGo/20261005160909-1-01-connection-annotated.webp)

初次全量同步需要上传所有文档、附件与插件配置，耗时相对较长。如果首台设备还没上传完毕就提前接入第二台设备，可能会因为远端数据不完整导致两端索引混乱。先等首台设备右下角的同步状态变成绿色对勾，然后再去其他设备上连接。

### 配置选择性同步范围 {#selective-sync}

远程仓库连接成功后，打开设置面板中的 **同步 → 选择性同步**。电脑端与手机端都需要单独检查这组选项。

打开「同步所有其他类型文件」开关，避免遗漏笔记与标准附件之外的特殊配置文件。

![已开启同步所有其他类型文件](https://pic.eryinote.com/PicGo/20261005160909-2-02-other-types-annotated.webp)

图片、音频、视频与 PDF 选项根据库内的实际内容按需开启。使用 FLO.W Core 时，「需要排除的文件夹」保持留空即可。

在当前页面向下滚动，开启「第三方插件启用情况」与「已安装的第三方插件」两项，确保插件文件、参数与启用状态在多端保持一致。

![已开启第三方插件启用情况和已安装的第三方插件](https://pic.eryinote.com/PicGo/20261005160909-3-03-plugins-annotated.webp)

这里有一个客观限制需要留意，Standard 方案的单个文件上限为 5 MB，插件自身的代码文件同样受这个限制约束。极个别大型插件的 `main.js` 文件体积超过 5 MB 时，即便打开了插件同步，该文件也无法被推送到远端，在另一台设备上会表现为插件缺失。遇到这种情况时，可以通过同步日志排查具体文件名与体积，再决定是在手机上手动安装，还是升级到 Plus 方案。

### 移动端接入流程 {#connect-other-devices}

电脑端右下角出现绿色对勾代表首台设备同步就绪，此时可以拿出手机配置移动端。以下按 iPhone 客户端的实际操作界面演示。

#### 新建手机纯本地库 {#新建手机纯本地库}

在手机上打开 Obsidian，进入仓库管理页点击 **Create new vault**。输入库名称，关闭 **Store in iCloud** 开关，然后点击 **Create**。这个本地库后续专门用来接收官方 Sync 同步下来的数据，这里不需要开启 iCloud 同步，避免两套同步机制同时争抢文件。

![iPhone 新建本地库](https://pic.eryinote.com/PicGo/20261005172921-1-01-iphone-create-hd.webp)

#### 登录官方同步账号 {#登录官方同步账号}

进入手机端的设置面板，向下滚动找到「同步」，点击「登录」，输入购买了 Sync 方案的同一个账号和密码。

![iPhone 登录 Obsidian Sync](https://pic.eryinote.com/PicGo/20261005172921-2-02-iphone-login-hd.webp)

#### 连接已有远程仓库 {#连接已有远程仓库}

在「远程仓库」一栏点击「选择」，找到电脑端刚刚上传好的远程仓库，点击右侧对应的「同步」按钮。这里直接连接已有的远程仓库，无需新建。

![iPhone 选择远程仓库](https://pic.eryinote.com/PicGo/20261005172921-3-03-iphone-remote-hd.webp)

输入此前设定的端到端加密密码并点击解锁。建立连接后，FLO.W Core 用户的排除列表同样保持留空，直接点击「开始同步」。界面右上角出现绿色对勾，表示已经连上官方服务，数据下载会在后台持续进行。

![iPhone 解锁并开始同步](https://pic.eryinote.com/PicGo/20261005172921-4-04-iphone-connect-hd.webp)

#### 开启文件与插件同步选项 {#开启文件与插件同步选项}

返回手机端的「同步」设置页面，打开「同步所有其他类型文件」与「已安装的第三方插件」。弹出风险提示时，确认是自己的仓库，点击确认开启。此时「第三方插件启用情况」先保持关闭，留待后续手动启用 FLO.W Core 之后再开启，避免把电脑端的插件启用列表意外冲掉。

![iPhone 文件和插件同步设置](https://pic.eryinote.com/PicGo/20261005172921-5-05-iphone-options-hd.webp)

保持手机端 Obsidian 处于前台，等待首轮数据同步完成。

#### 退出受限模式与启用插件 {#enable-mobile-plugins}

移动端笔记文件同步完毕后，需要手动退出沙盒受限模式，插件才能正常加载运行。

1. 打开手机端 **设置 → 第三方插件**，点击「退出受限模式」
2. 如果界面已经处于开启状态，不需要重复点击

![iPhone 打开第三方插件并退出受限模式](https://pic.eryinote.com/PicGo/20261005173330-1-06-iphone-unrestrict-hd.webp)

3. 点击「已安装插件」列表右侧的刷新图标，刷新刚刚下载的本地插件清单
4. 在列表中找到 **FLO.W Core**，打开其右侧的激活开关

![iPhone 刷新已安装插件并开启 FLO.W Core](https://pic.eryinote.com/PicGo/20261005173330-2-07-iphone-refresh-core-hd.webp)

5. 返回 **设置 → 同步**，打开刚才暂缓开启的「第三方插件启用情况」开关

### 同步状态检查与日志排查 {#confirm-sync}

电脑端右下角的同步图标变为绿色对勾，代表当前设备已同云端完全对齐。

![官方 Sync 已同步完成，右下角显示绿色勾](https://pic.eryinote.com/PicGo/20261005161512-1-status-annotated.webp)

点击绿色对勾可以打开详细的「同步日志」，能看到带有具体时间戳的 Fully synced 记录。

![Fully synced](https://pic.eryinote.com/PicGo/20261005161951-1-log-annotated.webp)

如果发现某项插件或附件在移动端未能成功出现，可以通过日志快速排查是否存在单文件超限情况。

- 点击右下角同步图标展开「同步日志」
- 日志类别切换为「所有」，在上方过滤框中输入 `File too large` 检索
- 如果记录中显示 `File too large to sync`，代表该文件的物理体积超过了 Standard 方案的 5 MB 上限
- 根据日志指引的文件名核对具体插件或大体积素材，决定是在手机上手动安装，还是升级容量配额

排查完毕后，可以通过一个日常动作验证整套多端同步是否通畅。在电脑端新建一篇测试笔记，等待同步图标变绿；打开手机端确认该笔记已经拉取下来；接着在手机端追加一段文字并保存，回到电脑端看改动是否能自动带回。

## 常见疑问与边界说明 {#faq}

### 与 iCloud 混用的冲突风险 {#dont-mix-with-icloud}

不建议在同一个笔记库上同时开启两套同步。可以让工作库交给官方 Sync，生活库保存在 iCloud 中各自独立。同一个物理目录被两套同步机制同时监听，极易导致写入冲突与文件相互覆盖。

### Standard 方案容量与文件上限 {#when-standard-is-enough}

日常文字记录为主的小型笔记库，Standard 方案完全能够胜任。这里主要存在 1 GB 空间配额与 5 MB 单文件上限两个客观限制。如果日常笔记里存有较多视频片段、高采样音频或大体积素材，需要根据文件大小提前评估。

### 加密密码遗忘的应对办法 {#lost-encryption-password}

端到端加密密码由本地设备单独管理，官方服务器不存储该密码的明文。如果密码遗失，云端的加密数据将无法逆向解密。好在只要电脑本地的原始文件依然完整，就可以在设置里重新建立一个远程仓库，完成新一轮加密上传。

### 插件配置与外观主题的同步范围 {#plugins-themes}

官方 Sync 完整支持外观主题、CSS 代码片段、自定义热键与核心插件设置的同步。第三方插件的数据同步依赖具体插件本身的写入逻辑，更换设备后如果主题或样式没有即刻刷新，完全退出并重新启动一次 Obsidian 就会重新加载生效。

### 适合人群与方案权衡 {#who-its-for}

如果追求跨多端写作的连续性与极低的维护成本，官方同步是体验最省心的选择。它的局限在于需要按月或按年订阅，且单个文件存在硬性上限。如果更偏好数据完全自持、希望不受限制同步各类大文件，自建 NAS 或 Git 方案会是更契合的探索方向。

## 相关同步方案 {#related}

- [Obsidian Git 同步教程，GitHub 备份、插件设置与多端拉取流程](https://21obsidian.com/blog/obsidian-git-sync)
- [Obsidian iCloud 同步教程，Mac 与 iPhone 设置方法](https://21obsidian.com/blog/obsidian-icloud-sync)
- [Obsidian Syncthing 同步教程，Mac、Windows、安卓和 iPhone 多端同步](https://21obsidian.com/blog/obsidian-syncthing-sync)
- [Obsidian Remotely Save 同步教程，腾讯云 COS 配置完整指南](https://21obsidian.com/blog/obsidian-remotely-save-sync)
