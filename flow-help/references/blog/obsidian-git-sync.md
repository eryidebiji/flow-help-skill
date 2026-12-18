---
title: 用 Git 与 GitHub 实现 Obsidian 多端版本同步
category: blog
url: https://21obsidian.com/blog/obsidian-git-sync
updated_at: 2026-10-01
---

# 用 Git 与 GitHub 实现 Obsidian 多端版本同步

> 用 GitHub 与 Obsidian Git 插件实现笔记库的版本控制与多端同步，并说明 Windows、Android 与 iPhone 设备的拉取与协作方法。

官网原文：https://21obsidian.com/blog/obsidian-git-sync
可用小节锚点：`#when-to-choose-git`（适用场景与技术门槛）、`#obsidian-git-tutorial`（配置步骤）、`#create-private-github-repo`（注册 GitHub 并建立私有仓库）、`#install-git`（安装底层 Git 工具）、`#set-git-identity`（配置全局提交者身份）、`#initialize-vault-and-gitignore`（初始化本地笔记库与忽略规则）、`#install-obsidian-git-plugin`（安装 Obsidian Git 插件）、`#first-push-with-token`（推送本地仓库到 GitHub）、`#source-control-buttons`（插件功能面板与操作习惯）、`#clone-vault-on-windows`（Windows 端克隆与拉取）、`#sync-android-with-gitsync`（Android 移动端搭配 GitSync 同步）、`#sync-iphone-working-copy`（iPhone 端搭配 Working Copy 同步）、`#create-obsidian-icloud-folder`（建立专属同步目录）、`#install-working-copy`（在 Working Copy 中克隆并链接目录）、`#open-vault-on-iphone`（在手机端打开笔记库）、`#git-sync-tradeoffs`（总结）、`#faq`（常见问题）、`#related-sync-guides`（相关同步方案）

## 适用场景与技术门槛 {#when-to-choose-git}

Git 是所有 Obsidian 同步方案中门槛相对最高的一种。这套方案依赖 Git 版本控制系统，通过代码仓库完成本地改动的暂存、提交、远程推送与增量拉取。

如果单纯追求多台设备即时看到同一份内容，优先考虑官方 Obsidian Sync、[iCloud](https://21obsidian.com/blog/obsidian-icloud-sync) 或 [Syncthing](https://21obsidian.com/blog/obsidian-syncthing-sync)。坚果云 WebDAV 对高频小文件有严格的请求频次限制，免费版每 30 分钟限制 600 次请求，付费版也仅放宽至 1500 次，成百上千篇存量笔记一次性全量同步极易触发 503 报错，不适合作为大库同步主力。

Git 的核心价值在于给笔记库提供精细的版本快照管理。它适合需要随时追溯单篇文档修改轨迹、回退历史版本，或者热衷于频繁调整插件配置、CSS 样式与模板代码的折腾型用户。只要在改动前完成一次本地提交，即便后续折腾把库内环境弄乱，也能在几秒钟内彻底恢复到整洁的状态。

多端同步的整体流转关系如下。

![Obsidian Git 同步关系图](https://pic.eryinote.com/PicGo/20260528110114-1-01-obsidian-git-sync-obsidian-git.webp)

完整的配置流程由四个环节串联起来

1. 准备一个私有的云端远程代码仓库
2. 在电脑本地将现有笔记库初始化为 Git 仓库并推送到远程
3. 其他设备克隆或关联同一个远程仓库
4. 日常写作时先拉取最新远端修改，写完后再提交并推送

桌面端由 Obsidian Git 社区插件接管提交动作。移动端受限于系统沙盒，Android 端通常搭配专门的 GitSync 应用，iPhone 端则由 Working Copy 客户端接管文件同步，Obsidian 只负责阅读与编辑。

## 配置步骤 {#obsidian-git-tutorial}

### 注册 GitHub 并建立私有仓库 {#create-private-github-repo}

首先准备一个远程代码托管仓库，国内 Gitee 或国际 GitHub 均可使用，本文以 GitHub 为例。

注册并登录账号后，在个人仓库列表页面点击绿色的 `New` 按钮新建仓库。

![Obsidian Git 教程截图 07.37.56](https://pic.eryinote.com/PicGo/20260528110114-2-02-obsidian-git-sync-cleanshot-2026-05-28-at-07-37-56.webp)

仓库名称输入容易辨认的名字，例如 `obsidian` 或当前笔记库名称。访问权限勾选 `Private` 私有仓库，笔记库中往往包含私人日记、截图附件与配置密钥，保持私密状态能避免内容公开到网上。

![Obsidian Git 教程截图 07.39.12](https://pic.eryinote.com/PicGo/20260528110114-3-03-obsidian-git-sync-cleanshot-2026-05-28-at-07-39-12.webp)

创建完成后，页面会给出专属的仓库克隆地址，后续关联远程仓库时需要用到这段地址。

```bash
https://github.com/你的用户名/你的仓库名.git
```

![Obsidian Git 教程截图 07.40.08](https://pic.eryinote.com/PicGo/20260528110114-4-04-obsidian-git-sync-cleanshot-2026-05-28-at-07-40-08.webp)

### 安装底层 Git 工具 {#install-git}

电脑端需要预先安装 Git 命令行工具，Obsidian 内的插件仅负责调用底层环境，无法独立运行。

前往 [Git 官方网站](https://git-scm.com/downloads) 下载对应操作系统的安装包。

安装完成后打开系统终端，输入以下命令核验。

```bash
git --version
```

终端正确回显软件版本号，代表底层工具已就绪。

### 配置全局提交者身份 {#set-git-identity}

初次使用 Git 需要在全局环境声明提交记录中显示的作者身份。打开 Windows 的 PowerShell 或 Mac 的终端，依次执行以下两行。

```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱@example.com"
```

这里的邮箱推荐填写 GitHub 注册邮箱，主要用于关联提交记录的头像与签名。

### 初始化本地笔记库与忽略规则 {#initialize-vault-and-gitignore}

在操作前先为本地的 Obsidian 笔记库完整打一份压缩包备份。

在终端中切换到笔记库所在的绝对路径下。

Windows 进入目录示例

```powershell
cd "C:\Users\你的用户名\Documents\Obsidian\你的库名"
```

Mac 进入目录示例

```bash
cd "/Users/你的用户名/Documents/Obsidian/你的库名"
```

进入笔记库根目录后，执行初始化命令。

```bash
git init
git branch -m main
```

命令执行成功后，笔记库根目录下会生成隐藏的 `.git` 文件夹。

![Obsidian Git 教程截图 08.13.07](https://pic.eryinote.com/PicGo/20260528110114-5-05-obsidian-git-sync-cleanshot-2026-05-28-at-08-13-07.webp)

初次初始化的完整流转过程大致如下。

![Obsidian Git 初始化流程图](https://pic.eryinote.com/PicGo/20260528110114-6-06-obsidian-git-sync-obsidian-git.webp)

接着在笔记库根目录下新建一个名为 `.gitignore` 的纯文本文件。这个文件直接保存在笔记库根目录下，不用放进 `.git` 文件夹里。

`.gitignore` 用于指定哪些临时缓存或设备专属文件不需要纳入版本追踪。推荐的基础忽略清单如下

```text
# 1. 设备特定的界面布局与窗口状态（避免不同设备反复冲突）
.obsidian/workspace.json
.obsidian/app.json

# 2. 系统自动生成的临时隐藏文件
.DS_Store
Thumbs.db
.directory

# 3. Obsidian 回收站目录
.trash/

# 4. 插件敏感数据（避免意外上传第三方 API 密钥）
.obsidian/plugins/*/data.json

# 5. 常见日志与缓存
*.log
*.tmp
.cache/
```

### 安装 Obsidian Git 插件 {#install-obsidian-git-plugin}

打开 Obsidian 的「第三方插件」市场，搜索 `Git`。如果不熟悉插件开启步骤，可以参考 [Obsidian 最新全平台插件安装教程](https://21obsidian.com/blog/obsidian-plugin-install-guide)。

![Obsidian Git 教程截图 08.29.45](https://pic.eryinote.com/PicGo/20260528110114-7-07-obsidian-git-sync-cleanshot-2026-05-28-at-08-29-45.webp)

安装并启用插件后，在设置项里重点配置两个选项。

首先是 `Auto commit-and-sync interval`，控制每隔多久自动提交并推送一次。日常推荐设为 5 或 10 分钟，避免每次轻微修改都产生过度碎片化的提交历史。

![Obsidian Git 教程截图 08.34.25](https://pic.eryinote.com/PicGo/20260528110114-8-08-obsidian-git-sync-cleanshot-2026-05-28-at-08-34-25.webp)

其次是 `Pull on startup`，勾选开启。每次启动软件时先拉取远端最新改动，能规避绝大多数跨设备编辑冲突。

![Obsidian Git 教程截图 08.34.58](https://pic.eryinote.com/PicGo/20260528110114-9-09-obsidian-git-sync-cleanshot-2026-05-28-at-08-34-58.webp)

其余参数先保持默认即可。

### 推送本地仓库到 GitHub {#first-push-with-token}

回到终端中，确认当前仍位于笔记库目录下。

先建立本地仓库与 GitHub 远程地址的关联。

```bash
git remote add origin https://github.com/你的用户名/你的仓库名.git
```

接着将文件纳入暂存区、生成首次提交并推送到远端主分支。

```bash
git add .
git commit -m "Initial commit: Add all vault files"
git push -u origin main
```

执行推送时，终端会要求输入用户名。

![Obsidian Git 教程截图 08.43.20](https://pic.eryinote.com/PicGo/20260528110114-10-10-obsidian-git-sync-cleanshot-2026-05-28-at-08-43-20.webp)

这里的用户名填写个人的 GitHub 账户名，例如截图中的 `leonlin21`。

![Obsidian Git 教程截图 08.44.34](https://pic.eryinote.com/PicGo/20260528110114-11-11-obsidian-git-sync-cleanshot-2026-05-28-at-08-44-34.webp)

随后终端会提示输入密码。

![Obsidian Git 教程截图 08.45.25](https://pic.eryinote.com/PicGo/20260528110114-12-12-obsidian-git-sync-cleanshot-2026-05-28-at-08-45-25.webp)

GitHub 已经停止支持使用账户密码提交代码，Git 操作改用个人访问令牌（Personal Access Token）认证。

在浏览器中进入 GitHub 个人设置的 Tokens 页面，点击右上角的 `Generate new token (classic)`。

![Obsidian Git 教程截图 08.49.14](https://pic.eryinote.com/PicGo/20260528110114-13-13-obsidian-git-sync-cleanshot-2026-05-28-at-08-49-14.webp)

在令牌设置中，Note 填入用途说明，作用域（Select scopes）勾选 `repo` 完整仓库权限即可。

![Obsidian Git 教程截图 08.51.21](https://pic.eryinote.com/PicGo/20260528110114-14-14-obsidian-git-sync-cleanshot-2026-05-28-at-08-51-21.webp)

拉到页面底部，点击绿色的 `Generate token` 按钮生成令牌。

![Obsidian Git 教程截图 08.52.19](https://pic.eryinote.com/PicGo/20260528110114-15-15-obsidian-git-sync-cleanshot-2026-05-28-at-08-52-19.webp)

复制生成的 `ghp_` 开头 Token 字符串并保存在密码管理器中。回到终端，在密码提示符后粘贴该 Token 并回车。终端输入密码时默认不显示字符，直接敲回车即可。

![Obsidian Git 教程截图 08.53.36](https://pic.eryinote.com/PicGo/20260528110114-16-16-obsidian-git-sync-cleanshot-2026-05-28-at-08-53-36.webp)

看到分支成功跟踪远端的提示，代表首次推送完成。返回 GitHub 页面刷新，文件列表与首次提交记录已经完整出现在仓库中。

![GitHub 同步成功记录](https://pic.eryinote.com/PicGo/20260528110114-17-17-obsidian-git-sync-github.webp)

### 插件功能面板与操作习惯 {#source-control-buttons}

配置完成后，Obsidian 右侧边栏会展开 Source Control 操作面板。

面板顶部前五个按钮负责版本保存与上传。

![Obsidian Git 插件按钮 1-5](https://pic.eryinote.com/PicGo/20260528110114-18-18-obsidian-git-sync-obsidian-git-1-5.webp)

- `提交并同步`，一键生成本地提交并推送至 GitHub，适合日常最频繁使用
- `只提交`，仅在本地生成版本节点，暂不推送到远端
- `全部暂存`，将所有文件变更移入暂存区
- `全部取消暂存`，将已暂存的文件撤回至工作区
- `推送到 GitHub`，将本地已提交的历史节点批量上传到远端

面板中段包含拉取、刷新与提交信息区域。

![Obsidian Git 插件按钮 6-10](https://pic.eryinote.com/PicGo/20260528110114-19-19-obsidian-git-sync-obsidian-git-6-10.webp)

- `从 GitHub 拉取`，从远端获取最新提交并合并到本地
- `切换显示方式`，调整变更文件的层级展示形态
- `刷新状态`，重新扫描本地文件的实际变动状态
- `Commit Message`，填入简要的改动说明，留空则沿用预设模板
- `Staged Changes`，展示已进入暂存区的待提交文件

面板底部展示文件的具体修改状态。

![Obsidian Git 插件按钮 11-12](https://pic.eryinote.com/PicGo/20260528110114-20-20-obsidian-git-sync-obsidian-git-11-12.webp)

- `Changes`，记录发生变化但尚未暂存的文件
- 文件右侧的 `+` 负责单文件暂存，回转箭头负责丢弃当前改动并还原至上一版本

多设备流转时，建议每次打开软件先点一次从 GitHub 拉取，结束编辑离开设备前点一次提交并同步，避免两台设备都在旧版本上修改同一份笔记造成冲突。

### Windows 端克隆与拉取 {#clone-vault-on-windows}

在第二台电脑上配置时，不需要再次执行初始化。核心动作是将远端仓库完整克隆到本地，再用 Obsidian 打开这个目录。

在 Windows 上安装 Git for Windows 并在终端中配置好作者身份，进入准备存放笔记库的目录，执行克隆命令。

```bash
git clone https://github.com/你的用户名/你的仓库名.git
```

克隆完成后打开 Obsidian，选择「打开文件夹作为库」，选中克隆出来的文件夹即可正常读取笔记。

在 Windows 端同样安装并启用 Obsidian Git 插件，开启启动时自动拉取。初次认证时填入相同的 GitHub 账号与 Token，系统凭据管理器会自动保存，后续无需反复输入。

### Android 移动端搭配 GitSync 同步 {#sync-android-with-gitsync}

Android 设备建议使用独立的 GitSync 客户端接管版本拉取，Obsidian 仅专注于文本编辑。移动端直接运行插件容易因内存回收或沙盒读写限制导致卡顿。

在手机上安装 Obsidian 与 GitSync 应用。

在 GitSync 中新建同步仓库，填入 GitHub 仓库地址、用户名与个人访问令牌，指定手机本地用于存放笔记的专属文件夹。初次同步会完整拉取远端笔记库，完成后在 Obsidian 中打开该本地目录即可。

日常在 Android 端配合使用时有两个关键细节

- 手机端 Obsidian 内不要再开启 Obsidian Git 插件，避免两套进程争抢文件写入
- 换回电脑编辑前，确认手机端 GitSync 已完成本地改动的推送上传

### iPhone 端搭配 Working Copy 同步 {#sync-iphone-working-copy}

iOS 生态下由于严格的文件沙盒限制，推荐采用 Working Copy 客户端与 Obsidian 协同工作。整个流转链路如下图所示。

![Obsidian Git iPhone Working Copy 链路图](https://pic.eryinote.com/PicGo/20260528110114-21-21-obsidian-git-sync-obsidian-git-iphone-working-copy.webp)

#### 建立专属同步目录 {#create-obsidian-icloud-folder}

在 iPhone 上先打开 Obsidian，新建一个测试库，位置选择 iCloud。

这一步的核心目的是让应用在系统的「文件」App 内自动生成带紫色 Logo 的官方专属 Obsidian 目录，确保移动端后续能正常识别外部挂载的文件夹。

#### 在 Working Copy 中克隆并链接目录 {#install-working-copy}

从 App Store 安装 Working Copy 客户端。

打开应用，点击右上角的 Clone repository，填入 GitHub 仓库地址与 Token 完成克隆。

进入已克隆的仓库，找到 Status and Configuration，点击 Link Repository to Folder，将本地仓库关联到系统「文件」App 中带 Obsidian 专属图标的目录下。

#### 在手机端打开笔记库 {#open-vault-on-iphone}

回到手机端 Obsidian，点击打开本地文件夹作为库，选中刚才 Working Copy 链接生成的文件夹，即可完整加载跨端同步的笔记。

日常在 iPhone 上操作时，编辑前先在 Working Copy 中执行一次 Pull，编辑完成后在 Working Copy 中执行 Commit 与 Push 上传修改。手机端同样不需要再启用 Obsidian Git 插件。

## 总结 {#git-sync-tradeoffs}

Git 同步最大的好处是保留修改记录。每次提交都像给笔记库拍一张快照，可以回头看改过什么，也可以回到某个历史版本。它不挑平台，只要远程仓库还在，Mac、Windows、Android、iPhone 都能用同一份仓库。

第一次配置确实比网盘同步麻烦，得搞清楚仓库、提交、推送、拉取和 Token。多设备同时改同一份文件可能冲突，需要自己判断保留哪一段。手机端直接在 Obsidian 里跑 Git 插件不够稳定，交给 GitSync 或 Working Copy 更靠谱。

我的选择顺序是

1. 只在 Apple 设备之间用，[iCloud](https://21obsidian.com/blog/obsidian-icloud-sync) 最省心
2. 多平台但不想折腾，考虑 Obsidian Sync、[iCloud](https://21obsidian.com/blog/obsidian-icloud-sync)、[坚果云付费版](https://21obsidian.com/blog/obsidian-nutstore-sync) 或 [Syncthing](https://21obsidian.com/blog/obsidian-syncthing-sync)
3. 明确需要版本记录或跨多平台深度管理，再选 Git
4. 决定用 Git，电脑端用 Obsidian Git 插件，Android 用 GitSync，iPhone 用 Working Copy

换设备前先提交推送，换设备后先拉取。把这个动作做顺了，Git 会比普通网盘更可控。

### 常见问题 {#faq}

> [!question]- 执行 git init 没反应正常吗？
> 正常。

> [!question]- 执行 git remote add origin 没反应正常吗？
> 正常。可以用 `git remote -v` 检查，能看到 GitHub 地址就说明已经添加成功。

> [!question]- 如果提示 remote origin already exists 怎么办？
> 说明之前已经添加过远程地址。先用 `git remote -v` 查看当前地址，如果地址不对，再用 `git remote set-url origin https://github.com/你的用户名/你的仓库名.git` 替换。

> [!question]- Token 粘贴后看不到任何字符，是不是没粘上？
> 终端输入密码时默认不显示字符，也不会显示星号。直接粘贴后按回车即可。

> [!question]- Token 过期后怎么办？
> 重新进入 GitHub 的 Token 页面生成一个新的。旧 Token 过期只会影响上传和拉取，不会删除本地已有笔记。

> [!question]- 我应该同步整个 .obsidian 文件夹吗？
> 如果你希望不同设备的主题、插件列表、快捷键尽量一致，可以同步一部分 `.obsidian` 配置。但不建议无脑同步所有插件数据，因为部分插件会把 API Key、Token 之类的敏感信息放进 `data.json`。新手可以先用本文给出的 `.gitignore`，等同步顺畅后再按自己的需求调整。

## 相关同步方案 {#related-sync-guides}

- [Obsidian iCloud 同步教程，Mac 与 iPhone 设置方法](https://21obsidian.com/blog/obsidian-icloud-sync)
- [Obsidian 坚果云同步教程，电脑与手机同步配置](https://21obsidian.com/blog/obsidian-nutstore-sync)
- [Obsidian Syncthing 同步教程，Mac、Windows、安卓和 iPhone 多端同步](https://21obsidian.com/blog/obsidian-syncthing-sync)
- [Obsidian Remotely Save 同步教程，腾讯云 COS 配置完整指南](https://21obsidian.com/blog/obsidian-remotely-save-sync)
- [Obsidian 最新全平台插件安装教程](https://21obsidian.com/blog/obsidian-plugin-install-guide)
