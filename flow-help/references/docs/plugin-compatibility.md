---
title: 插件兼容
category: doc/general
url: https://21obsidian.com/docs/plugin-compatibility
updated_at: 2026-10-14
---

# 插件兼容

> FLO.W 笔记库预装了哪个第三方插件，哪些社区插件暂不兼容，以及怀疑插件冲突时怎么排查。

官网原文：https://21obsidian.com/docs/plugin-compatibility
可用小节锚点：`#preinstalled`（预装插件）、`#conflicts`（暂不兼容的插件）、`#troubleshoot`（冲突排查步骤）

## 预装插件 {#preinstalled}

打开 Obsidian 设置中的「第三方插件」，在「已安装插件」列表里会看到两个插件。FLO.W Core 是系统核心插件，另一个 Calendar Bases 是笔记库预装的第三方插件，「任务总览」里的「日程日历」依靠它来呈现。

（配图说明：已安装插件里的 Calendar Bases 和 FLO.W Core，两个开关都保持打开）

**FLO.W 笔记库只预装了这一个第三方插件，不需要额外安装其他插件就能完整运转。**

社区插件市场里有名称相近的日历插件，它们无法代替 Calendar Bases。装错以后日历视图会无法正常渲染，重新安装时认准作者 Edrick Leong 即可，处理办法见 [日程日历显示未知视图类型](https://21obsidian.com/docs/faq#calendar-unknown-view)。

其他社区插件可以照常按需安装。图标、主题美化这类插件通常不影响底层路由。装上某个插件后，如果界面开始出现报错或按钮点击无响应，可以按后文的 [冲突排查步骤](#troubleshoot) 进行检查。

## 暂不兼容的插件 {#conflicts}

以下插件暂时还不兼容 FLO.W Core，一起使用时可能出现偶发问题。

- Open Tab Settings
- 坚果云同步插件，在插件列表里的名称是 Nutstore Sync

如果有安装其中之一，日常使用时可以多加留意。遇到报错或者按钮点击没有反应的情况，先在 Obsidian 设置「第三方插件」里把它右侧的开关关闭，再重新做一次刚才的操作，排查是否由它引起。

## 冲突排查步骤 {#troubleshoot}

刚安装了新的社区插件，FLO.W 出现报错、按钮点击无反应或界面显示异常时，可以按下面的顺序排查。

如果是新建日笔记、写速记或自动路由移动笔记时报错，先看笔记库放在哪里。笔记库放在 U 盘、移动硬盘、NAS 或 Google Drive 虚拟盘里，这几项操作会失败，见 [存储位置](https://21obsidian.com/docs/vault-location)。

1. **先关闭最近新装的第三方插件**，重新做一次刚才的操作。如果恢复正常，通常说明是该插件产生了冲突
2. 关闭后问题仍在，先把 FLO.W Core [更新到最新版](https://21obsidian.com/docs/plugin-update) 再试一次
3. 更新后依然出现，可以用「记录复现」把异常过程录制下来生成诊断报告

第三步在 Obsidian 设置里进入「FLO.W Core → 诊断报告」，展开「诊断」，点击右侧红框标出的「生成诊断」。

（配图说明：在「诊断报告」的「诊断」里点击「生成诊断」）

在弹出的窗口里选择下方的「记录复现」。

（配图说明：在「生成诊断」窗口里选「记录复现」）

点击「开始」，回到出现问题的地方，按平时的步骤重新操作一遍，操作完毕后点击「结束记录」。单次最长记录 5 分钟。

录制结束后点击界面上的「发送给开发者」，再点击「复制编号」，在交流群里新建一个话题并贴上编号，说明安装了哪个插件以及具体操作过程。更详细的说明见 [常见问题](https://21obsidian.com/docs/faq#send-diagnostics)。
