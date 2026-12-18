# FLO.W Obsidian 多端同步方案筛选指南

> 规则 1:1 同步自 `https://21obsidian.com/sync` 官网同步推荐器（`recommendations.ts`），共涵盖 **10 套主流方案**。
> **必附铁律**：所有与同步相关的问题（包括状态 1 追问设备/预算的轮次），尾行都必须同时提供同步方案自主筛选页 `https://21obsidian.com/sync` 与同步问题自助排查页 `https://21obsidian.com/sync-check`。
> 当用户问「用什么同步工具」「怎么选同步方案」时，先补齐缺失条件，再按本规则默认给出 **1 个首选方案 ＋ 1 句理由 ＋ 1 条避坑 ＋ 1 个教程链接**；仅在用户追问备选时再展开 1–2 个备选方案。
> 提醒：提到 Remotely Save、Nutstore Sync、Fast Note Sync、LiveSync、Obsidian Git 等第三方同步插件设置项时，附 1 句防幻觉提醒（以插件实际界面为准）。
> 若本机有 Python 环境，可直接运行 `scripts/sync_advisor.py ...`（macOS/Linux 用 `python3`，Windows 优先 `py -3` 或 `python`）获取与官网完全一致的精确打分结果。

---

## 一、先确认 4 个关键问题（缺哪项才追问哪项，不要机械盘问）

1. **设备组合（必选）**：`mac`（macOS）、`windows`、`linux`、`iphone`（含 iPad）、`android`
2. **预算偏好**：`free`（不想新增付费）还是 `paid`（可以接受付费换省心）
3. **折腾意愿**：`easy`（尽量省心，不想维护技术链路）还是 `control`（愿意配置换取自主掌控）
4. **已有现成条件（可选，有则显著加分）**：
   - `nas`：已有 NAS（如飞牛/群晖）或自有服务器
   - `webdav-s3`：已有 WebDAV / 腾讯云 COS / S3 对象存储
   - `onedrive`：已有 Microsoft OneDrive 空间
   - `nutstore`：已有坚果云付费账号
   - `new-vault`：从文件很少的新库起步
   - `baidu-vip`：已有百度网盘同步空间会员权益
   - `git`：本来就熟悉 Git

（如果用户有硬需求，也可顺带确认是否要求：`version-history` 版本历史、`e2ee` 端到端加密、`auto-sync` 自动同步。）

---

## 二、5 条绝对硬红线（命中即劝退，不可作为首选）

1. **有 Windows 时不推荐 iCloud**：哪怕其余全是 Apple 设备，只要包含 Windows，Windows 版 iCloud 会明显削弱稳定性，直接排除 iCloud。
2. **有 Android 或 Linux 时不能选 iCloud**：iCloud 仅覆盖 Apple 生态（加勉强可用的 Windows）。
3. **有 Linux 或任何手机端（iPhone/Android）时不能选百度网盘同步空间**：官网仅按 Mac + Windows 双电脑场景推荐百度网盘同步空间。
4. **不想折腾且没有现成 Git / NAS 基础时，不推荐 Git 和 LiveSync**：二者维护与排障成本高，不可塞进「省心起步」主推。
5. **坚果云免费版不适合多文件存量库**：WebDAV 免费版每 30 分钟仅 600 次请求（付费版 1,500 次），存量库全量同步极易触发 `503` 限流报错；只推荐坚果云付费用户或文件很少的新库起步。

---

## 三、10 套同步方案速查表

### A. 免费省心组

1. **iCloud**（`icloud`）
   - 覆盖设备：macOS、iOS / iPadOS（含 Windows 但不推荐混用）
   - 费用 / 难度：免费 / 低；冲突风险：中；支持自动同步
   - 适用：纯 Apple 全家桶（Mac + iPhone / iPad）、不想装同步插件、轻量个人库
   - 劝退：包含 Windows、Android 或 Linux；需要强冲突控制
   - 教程：`https://21obsidian.com/blog/obsidian-icloud-sync`

2. **Remotely Save + OneDrive**（`remotely-save-onedrive`）
   - 覆盖设备：全平台（Mac / Win / Linux / iPhone / Android）
   - 费用 / 难度：免费 / 低；能力：版本历史、端到端加密、自动同步
   - 适用：免费跨全平台、已有微软账号、能接受配一次插件
   - 注意：走 Remotely Save 连接 OneDrive 免费空间，**不要把笔记库直接放进 OneDrive 桌面同步文件夹**
   - 教程：`https://21obsidian.com/blog/obsidian-onedrive-sync`

### B. 付费省心组

3. **Obsidian Sync（官方同步）**（`obsidian-sync`）
   - 覆盖设备：全平台（Mac / Win / Linux / iPhone / Android）
   - 费用 / 难度：付费订阅 / 低；冲突风险：低；手机端体验：好；能力：版本历史、端到端加密、自动同步
   - 适用：3 台以上多设备长期使用、手机与电脑都要稳、愿意付费省心
   - 关键提醒：务必在设置中打开「同步所有其他类型文件」「已安装的第三方插件」等开关（见 `https://21obsidian.com/docs/sync-settings#obsidian-sync-switches`）
   - 教程：`https://21obsidian.com/blog/obsidian-official-sync`

4. **百度网盘同步空间**（`baidu-netdisk`）
   - 覆盖设备：**仅 macOS、Windows**
   - 费用 / 难度：付费会员 / 低；冲突风险：中到高
   - 适用：只在 Mac/Win 电脑间同步且已有百度网盘会员权益，想先跑起来
   - 劝退：任何需要手机端或 Linux 的场景
   - 教程：`https://21obsidian.com/blog/obsidian-baidu-netdisk-sync`

5. **Nutstore Sync + 坚果云**（`nutstore`）
   - 覆盖设备：全平台
   - 费用 / 难度：新库可免费起步 / 付费 / 低；冲突风险：中到高；能力：版本历史、自动同步
   - 适用：已有坚果云付费账号，或从文件很少的新库起步
   - 劝退：免费账号同步大存量库（极易 503 限流）、多端频繁同时编辑
   - 教程：`https://21obsidian.com/blog/obsidian-nutstore-sync`

### C. 自主掌控组（适合愿意配置或已有 NAS / 后端资源）

6. **Fast Note Sync + 飞牛 Docker**（`fast-note-sync`）
   - 覆盖设备：全平台
   - 费用 / 难度：需自有 NAS/服务器 / 中；能力：版本历史、自动同步（**暂不支持端到端加密**）
   - 适用：已有 NAS 或服务器、希望中文 Web 后台管理与细粒度排除/白名单，比 LiveSync 更容易上手
   - 教程：`https://21obsidian.com/blog/obsidian-fast-note-sync-fn-docker`

7. **Remotely Save + WebDAV / S3**（`remotely-save-webdav-s3`）
   - 覆盖设备：全平台
   - 费用 / 难度：需自有后端 / 高；能力：端到端加密、自动同步
   - 适用：已有 NAS WebDAV（如飞牛/群晖）或腾讯云 COS / S3 对象存储，希望电脑手机全覆盖
   - 避坑：S3 每台设备务必把「是否生成文件夹 Object」设为「生成」
   - 教程（腾讯云 COS）：`https://21obsidian.com/blog/obsidian-remotely-save-sync`
   - 教程（飞牛 NAS WebDAV）：`https://21obsidian.com/blog/obsidian-remotely-save-fn-connect-webdav`

8. **Syncthing**（`syncthing`）
   - 覆盖设备：全平台（iOS 需第三方客户端）
   - 费用 / 难度：免费 / 高；隐私掌控：高；能力：版本历史、自动同步
   - 适用：不想新增付费、跨全平台且希望数据只在自己设备间点对点流转、愿意理解配对与冲突处理
   - 教程：`https://21obsidian.com/blog/obsidian-syncthing-sync`

9. **Self-hosted LiveSync**（`livesync`）
   - 覆盖设备：全平台
   - 费用 / 难度：需自有 NAS/服务器 / 高；能力：版本历史、端到端加密、自动同步
   - 适用：已有 NAS / Docker 环境、熟悉 CouchDB 运维且追求实时与强掌控
   - 教程：`https://21obsidian.com/blog/obsidian-livesync-fn-nas-couchdb`

10. **Git / Obsidian Git**（`git`）
    - 覆盖设备：全平台（移动端体验弱到中）
    - 费用 / 难度：免费 / 高；冲突风险：高；能力：版本历史
    - 适用：本来就熟悉 Git、需要严格版本历史且愿意手动处理冲突的开发者
    - 劝退：普通用户移动端日常自动同步
    - 教程：`https://21obsidian.com/blog/obsidian-git-sync`

---

## 四、高频典型组合速判（方便快速给结论）

- **纯 Mac + iPhone / iPad + 想免费省心** → 首选 **iCloud**；若愿付费求最稳冲突控制，选 **Obsidian Sync**。
- **Windows + iPhone / Android + 想免费省心** → 首选 **Remotely Save + OneDrive**（避开 iCloud）；若有现成 NAS，优先 **Fast Note Sync** 或 **Remotely Save + WebDAV**。
- **Mac + Windows + 手机多端长期主力 + 愿付费省心** → 首选 **Obsidian Sync**；备选 **Remotely Save + OneDrive**。
- **仅 Mac + Windows 双电脑 + 已有百度网盘会员** → 可选 **百度网盘同步空间** 快速跑通，或 **Remotely Save + OneDrive**。
- **已有 NAS（飞牛/群晖）+ 全平台** → 优先 **Fast Note Sync**（易上手、中文后台）或 **Remotely Save + WebDAV**（iPhone 可用，避开群晖 Drive App 限制）；极客向再选 **LiveSync**。

## 五、推荐后必补的 2 句防踩坑提醒

1. **同一笔记库绝不同时叠加两种同步工具**，否则极易产生大量冲突副本和设置覆盖。
2. 同步一定要包含隐藏目录 `.obsidian`，并在配置完成后对照官网 `https://21obsidian.com/docs/sync-settings` 核对关键开关，手机端同步完重启一次 Obsidian。
3. 附全量横向对比页与自助排查页：
   - 方案挑选页：`https://21obsidian.com/sync`
   - 11 种方案横向对比：`https://21obsidian.com/blog/obsidian-sync-methods-comparison`
   - 同步异常自助排查：`https://21obsidian.com/sync-check`
