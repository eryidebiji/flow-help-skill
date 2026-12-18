---
title: 同步整个笔记库
category: doc/sync
url: https://21obsidian.com/docs/sync-whole-vault
updated_at: 2026-10-08
---

# 同步整个笔记库

> 打开正确的那一层文件夹，并连同隐藏的 .obsidian 和所有文件类型一起同步。

官网原文：https://21obsidian.com/docs/sync-whole-vault
可用小节锚点：`#choose-the-right-folder`（选对文件夹）、`#required-settings`（两项必开设置）、`#another-computer`（接入另一台电脑）、`#一连接同一份内容`（一、连接同一份内容）、`#二确认插件和激活`（二、确认插件和激活）、`#三验证两个方向`（三、验证两个方向）

## 选对文件夹 {#choose-the-right-folder}

**无论使用什么设备和同步方案，都要打开正确的笔记库文件夹，并把整个笔记库一起同步。**

解压 [FLO.W Obsidian 模板](https://21obsidian.com/docs/plugin-activation#download-and-extract) 后，找到打开就能直接看到「笔记」「项目」「任务」等文件夹的那一层，在 Obsidian 中将这一层作为笔记库打开。如果打开后还要再进入一个 `FLO.W Obsidian` 文件夹，说明你选到了外层。

（配图说明：FLO.W 同步 - 打开哪一层文件夹）

图中的 `.obsidian` 默认会被系统隐藏，模板的插件和设置就放在这里，需要一并同步。**打开外层文件夹时，Obsidian 不会使用内层的这份配置，所以即使能看到笔记文件，模板插件也可能没有出现。**

打开后，左侧文件列表顶部会出现「FLO.W 系统」分区，下面是主页、笔记、任务等文件夹。看到这个分区，说明打开的层级对了，插件也已经加载；看不到的话，先检查是不是打开了外层文件夹，或者 `.obsidian` 没有同步过来。

（配图说明：FLO.W 同步 - 左侧出现 FLO.W 系统分区）

另一台设备也要打开同一层文件夹，手机上怎么打开见 [同步到手机](https://21obsidian.com/docs/core-sync#get-the-vault)。手机上从屏幕左边缘向右滑打开文件列表，同样能看到「FLO.W 系统」：

（配图说明：FLO.W 同步 - 手机文件列表里的 FLO.W 系统）

同步完成后，新建一条测试笔记，确认另一台设备能看到即可。

## 两项必开设置 {#required-settings}

FLO.W 的插件、设置和激活信息都放在隐藏的 `.obsidian` 文件夹里。不管用哪种同步方式，都要确认下面两项已经打开。

**一、同步 `.obsidian` 隐藏文件夹**

`.obsidian` 默认会被系统隐藏，很多同步工具也默认不同步它。不同步它，另一台设备就收不到插件和设置。

（配图说明：FLO.W 同步 - 隐藏文件夹一并同步）

**二、允许同步所有文件类型**

至少要包含 `.md`、`.base`、`.canvas`、`.json` 等格式，避免漏掉插件、设置或数据库文件。

（配图说明：FLO.W 同步 - 允许所有文件类型）

各同步工具的具体开关位置，见 [打开同步设置](https://21obsidian.com/docs/sync-settings)。

## 接入另一台电脑 {#another-computer}

先确认原电脑上的笔记库能正常使用。如果两台电脑都已经写入了不同内容，先分别[备份](https://21obsidian.com/docs/vault-backup)并核对，不要直接把一份覆盖到另一份上。

### 一、连接同一份内容 {#一连接同一份内容}

- 用 iCloud 或同步盘客户端：等完整笔记库下载到另一台电脑，再在 Obsidian 中选择「打开本地仓库」，打开包含「笔记」「项目」「任务」和 `.obsidian` 的那一层
- 用官方 Sync：按 [官方 Sync 教程](https://21obsidian.com/blog/obsidian-official-sync#setup)，在另一台电脑连接已有的远程仓库
- 用 Remotely Save、坚果云等同步插件：按 [打开同步设置](https://21obsidian.com/docs/sync-settings) 中的完整步骤，在另一台电脑接入同一个账号和远程目录。需要空库时新建空库，不直接使用另一份已有独有内容的库

新设备连上后注意顺序：用官方 Sync 的，「第三方插件启用情况」要等新设备启用 FLO.W Core 之后再打开，顺序反了，其他设备上的第三方插件会被一起关掉。用同步插件的，新设备第一次同步也会把其他设备的第三方插件关掉，新设备启用 Core 后再同步一次，再到其他设备的「设置 → 第三方插件」把被关掉的重新打开。

用坚果云的，先看 [坚果云的请求次数限制](https://21obsidian.com/docs/sync-settings#nutstore)，文件多的库不适合一次性全量同步。

笔记库可以改名，同名也可能是两份不同的库。核对实际同步位置，不只看名字。尚未选择工具时，先看 [选择同步方案](https://21obsidian.com/docs/sync-choose) 或 [同步方案总览](https://21obsidian.com/sync)。

### 二、确认插件和激活 {#二确认插件和激活}

两台电脑都按上面的 [两项必开设置](#required-settings) 核对配置文件夹和文件类型。等原电脑上传完、另一台下载完，完全退出并重新打开另一台电脑上的 Obsidian。

确认文件列表里出现「FLO.W 系统」。第二台电脑仍需要用购买账号 [登录激活](https://21obsidian.com/docs/plugin-activation#sign-in-to-activate)，不能用「同步手机授权」替代电脑登录。

### 三、验证两个方向 {#三验证两个方向}

在原电脑新建一条容易辨认的测试笔记并同步。另一台收到后，在这条笔记里补一行，再同步回原电脑。原电脑能看到新增的一行，才确认这两台的笔记能往返更新。

如果只看到插件、没有收到笔记修改，或者出现冲突和报错，可以对照 [打开同步设置](https://21obsidian.com/docs/sync-settings) 检查。保留两边的内容和错误提示，不直接重置或覆盖。

> **照着做了，还是没同步成功？** 手机上找不到 FLO.W、显示体验期，或者同步工具报错，都可以一步一步对照截图排查。 入口：https://21obsidian.com/sync-check
