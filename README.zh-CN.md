<div align="center">
  <a href="https://docs.nsim.cc">
    <img src="docs/assets/logo.svg" alt="nSIM Logo" width="88" height="88" />
  </a>

  <h1>nSIM</h1>

  <p>
    <strong>面向 4G / 5G 蜂窝模组与 USB SIM 读卡器的自托管综合管理、VoWiFi / VoLTE 通话、eSIM 与按卡代理平台。</strong>
  </p>

  <p>
    <a href="https://github.com/nsim-project/nsim-release/releases/latest"><img src="https://img.shields.io/github/v/release/nsim-project/nsim-release?style=flat-square&logo=github&label=release&color=0058c8" alt="最新版本" /></a>
    <a href="https://github.com/orgs/nsim-project/packages/container/package/nsim"><img src="https://img.shields.io/badge/ghcr.io-nsim--project%2Fnsim-2496ED?style=flat-square&logo=docker&logoColor=white" alt="GHCR 镜像" /></a>
    <a href="https://github.com/nsim-project/nsim-release/actions/workflows/publish-image.yml"><img src="https://img.shields.io/github/actions/workflow/status/nsim-project/nsim-release/publish-image.yml?style=flat-square&label=image%20build" alt="镜像构建状态" /></a>
    <a href="https://preview.nsim.cc"><img src="https://img.shields.io/badge/demo-preview.nsim.cc-0ea5e9?style=flat-square" alt="在线体验" /></a>
    <a href="https://docs.nsim.cc"><img src="https://img.shields.io/badge/docs-docs.nsim.cc-0058c8?style=flat-square" alt="使用文档" /></a>
    <a href="https://t.me/nSIMGroup"><img src="https://img.shields.io/badge/telegram-%E4%BA%A4%E6%B5%81%E7%BE%A4-26A5E4?style=flat-square&logo=telegram&logoColor=white" alt="Telegram 交流群" /></a>
    <a href="EULA.md"><img src="https://img.shields.io/badge/license-Freeware%20EULA-555555?style=flat-square" alt="许可条款" /></a>
  </p>

  <p>
    <a href="https://preview.nsim.cc">在线体验</a> ·
    <a href="https://docs.nsim.cc">使用文档</a> ·
    <a href="https://github.com/nsim-project/nsim-release/releases">下载发布物</a> ·
    <a href="https://github.com/nsim-project/nsim-release/issues/new/choose">问题反馈</a> ·
    <a href="https://t.me/nSIMcc">公告频道</a>
  </p>

  <p>
    <a href="README.md">English</a> | <strong>简体中文</strong>
  </p>
</div>

<br />

<p align="center">
  <a href="https://preview.nsim.cc">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/pc-dashboard-dark.webp" />
      <source media="(prefers-color-scheme: light)" srcset="docs/screenshots/pc-dashboard.webp" />
      <img alt="nSIM 控制台总览" src="docs/screenshots/pc-dashboard.webp" width="92%" />
    </picture>
  </a>
</p>

---

**nSIM** 将多模组硬件编排、USB CCID / PC-SC 读卡器、按卡严格隔离的 SOCKS5 / HTTP 代理、短信/彩信/USSD 消息中心、主机侧 VoWiFi / VoLTE 通话、eSIM 全生命周期管理与自动化引擎整合进**单个静态链接二进制**中，并内嵌一套现代化的响应式 Web 管理界面。

> **二进制发行仓库**提供官方预编译程序、多架构容器打包文件、配置模板和问题跟踪。nSIM 为闭源软件。Release 发布后，GitHub Actions 校验发行二进制的 `SHA256SUMS`，再构建并推送 GHCR 镜像。

**v0.0.6** 新增 4G/5G 驻网、移动数据与 VoLTE 多轨连接连续性监控及软件更新/回滚停机归因，全面加固 GSMA TS.43 ODSA（运营商配置按需核验、换卡隔离、仅限 ODSA 的 Apple/iOS → `galaxys24ultra` Android 自动回退、`terminal_id` 令牌隔离与改机型即清/单次 EAP-AKA 回退、`text/vnd.wap.connectivity-xml` 与 OMA JSON 解码及脱敏诊断日志），补齐全局改机型 SIM 画像缓存清理与活跃会话重连提示，修复 Windows WASAPI USB 声卡探测与复合父节点关联（`PKEY_Device_InstanceId`，已在 Windows 11 ARM64 搭配移远 EC25 `MI_05` 实机验证），升级 IMS 协议栈至 `imsue v0.5.2`，取消历史去注册率对自动安装的阻断锁并优化高频发版选版、旧暂存清理与草稿原子发布。已有安装请先看[从 v0.0.5 升级](#从-v005-升级)和[版本更新日志](https://docs.nsim.cc/reference/release-notes/)。

<details>
<summary><strong>更多界面截图（桌面端 / 手机端 / 深色模式）</strong></summary>
<br />

**桌面端**
<table>
<tr>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-devices.webp"><img src="docs/screenshots/pc-devices.webp" alt="设备管理" width="100%" /></a><br /><sub>设备与硬件编排</sub></td>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-sms.webp"><img src="docs/screenshots/pc-sms.webp" alt="短信会话" width="100%" /></a><br /><sub>短信与会话中心</sub></td>
</tr>
<tr>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-voice.webp"><img src="docs/screenshots/pc-voice.webp" alt="语音拨号" width="100%" /></a><br /><sub>语音与浏览器软电话</sub></td>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-proxy.webp"><img src="docs/screenshots/pc-proxy.webp" alt="代理出口" width="100%" /></a><br /><sub>按卡代理与出口选路</sub></td>
</tr>
<tr>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-settings.webp"><img src="docs/screenshots/pc-settings.webp" alt="系统设置" width="100%" /></a><br /><sub>系统设置</sub></td>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-diagnostics.webp"><img src="docs/screenshots/pc-diagnostics.webp" alt="诊断日志" width="100%" /></a><br /><sub>现场记录与诊断</sub></td>
</tr>
</table>

**手机端与深色模式**
<table>
<tr>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-dashboard.webp"><img src="docs/screenshots/mobile-dashboard.webp" alt="手机端总览" width="100%" /></a><br /><sub>总览</sub></td>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-incoming-call.webp"><img src="docs/screenshots/mobile-incoming-call.webp" alt="VoWiFi 来电" width="100%" /></a><br /><sub>VoWiFi 来电</sub></td>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-sms-thread-dark.webp"><img src="docs/screenshots/mobile-sms-thread-dark.webp" alt="深色模式会话" width="100%" /></a><br /><sub>会话详情（深色）</sub></td>
</tr>
<tr>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-devices.webp"><img src="docs/screenshots/mobile-devices.webp" alt="手机端设备" width="100%" /></a><br /><sub>设备</sub></td>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-voice.webp"><img src="docs/screenshots/mobile-voice.webp" alt="手机端拨号" width="100%" /></a><br /><sub>拨号</sub></td>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-proxy.webp"><img src="docs/screenshots/mobile-proxy.webp" alt="手机端代理" width="100%" /></a><br /><sub>代理</sub></td>
</tr>
</table>

</details>

---

## 核心特性

| 模块 | 能力摘要 |
| --- | --- |
| **模组与读卡器** | 支持高通 4G / 5G 模组（Quectel EC20/EC25/EG25/EM20/RM5xx 等）USB / PCIe MHI 热插拔、AT / QMI / MBIM、原生 USB CCID、独占 PC/SC 与分级自愈。`./nsim probe` 只读探测，输出已脱敏。 |
| **[对外终端身份](https://docs.nsim.cc/guides/devices/terminal-identity/)** | 全局可选 Apple、Samsung、Google 三品牌 34 款机型，默认 iPhone 18 Pro Max。模组和读卡器可单独选机型或填通过 Luhn 校验的自有 15 位备用 IMEI。SIP User-Agent 按品牌匹配，已有会话重连后生效。机型目录仅用于协议身份，硬件兼容性见[支持列表](https://docs.nsim.cc/reference/supported-modems/)。 |
| **按卡隔离代理** | SOCKS5 / HTTP 入站代理通过 `SO_BINDTODEVICE` 绑定模组网卡，DNS 查询也经该网卡发出，支持账期额度和提醒。VoWiFi 出口单独配置。支持手动或定时换 IP，繁忙时自动重拨可能延后，只有同一地址族的公网地址发生变化才确认换 IP 成功。 |
| **短信、彩信与通知** | 按可用性从 VoWiFi、主机侧 VoLTE 和蜂窝通道收发短信。支持未读筛选、全文定位、多字符集彩信、多轮 USSD、黄页与拦截，可按规则转发到 12 种渠道：Telegram、飞书、QQ、企业微信智能机器人、钉钉、Discord、Slack、Webhook、Bark、邮件、PushPlus 和浏览器推送。 |
| **[短信翻译](https://docs.nsim.cc/guides/sms/translate-sms/)** | 可翻译或重译单条短信，也可自动翻译新收短信。推送可选原文、中文、英文或双文对照，失败或超时回退原文。**翻译会把正文交给配置的 AI 服务，可能产生费用。** 即使关闭收信自动翻译，选择译文推送仍可能外发正文。 |
| **VoWiFi / VoLTE 与通话** | 主机侧 IMS（VoWiFi 隧道与 QMAP VoLTE）、XCAP/Ut 补充业务、浏览器 WebRTC 通话、USB 声卡和 SIP 网关。按卡显示注册状态及不可拨原因。可选录音、实时 AI 转写与字幕翻译。录音和信箱留言不会同时播放，网关按当前协商结果处理保持、恢复与按键。 |
| **eSIM 与自动化** | 支持扫码或激活码下载、SM-DS 发现、切换、重命名、删除和通知管理，另有 STK 与 SIM OTA。切换结果未明时先核对在用 Profile。支持 Cron、固定间隔、收信或设备事件触发，同周期重试可保留已受理步骤的进度，未能切回原卡时告警。 |
| **[保号计时](https://docs.nsim.cc/reference/automation/)** | 固定间隔任务可按成功外发短信或已接通外呼的实际时间顺延，也可手动或由其他自动化重置。顺延不保证扣费或续期，不能替代运营商要求的充值。 |
| **隐私与授权** | 默认不发送遥测。单一管理员，API Key 有 19 项可选细分权限，另有完整管理权限 `admin`（共 20 项）。`system:update` 与 `system:write` 相互独立。`sms:write` 可调用外部翻译，`device:read` 可读对外 IMEI。库内敏感凭据以 AES-256-GCM 加密，备份使用 `age` 加密。 |

---

## 快速开始

> 以下命令仅用于新装。已有安装请按[升级步骤](#从-v005-升级)操作，避免覆盖配置。Linux 主机请先停用 `ModemManager` 或将目标模组排除，避免争用串口和控制口。可用 `./nsim probe` 检查设备与驱动。

### 方式一：Docker Compose（Linux 推荐）

将 [`docker-compose.yml`](deploy/docker/docker-compose.yml) 与 [`config.example.yaml`](config/config.example.yaml) 放入空目录。请把整个 `/app/data` 持久化到本地磁盘，保留 `data/secrets/master.key`。只挂载数据库文件会遗漏主密钥，数据目录不支持 NFS / SMB。

Compose 默认使用 `ghcr.io/nsim-project/nsim:latest`。要固定版本，先在 Compose 目录的 `.env` 中设置 `NSIM_IMAGE=ghcr.io/nsim-project/nsim:0.0.6`。镜像标签不带 `v`，请等相应平台的镜像构建完成后再启动。

```bash
mkdir -p config data logs
cp config.example.yaml config/config.yaml && chmod 600 config/config.yaml
docker compose up -d
curl -fsS http://127.0.0.1:6746/ready
```

### 方式二：预编译静态二进制（Linux `systemd`）

从 [GitHub Releases](https://github.com/nsim-project/nsim-release/releases) 下载同版程序、随包文件和 `SHA256SUMS`，放在同一目录。先运行校验。

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

确认目标程序对应行显示 `OK` 后再安装。以下以 amd64 为例，其他架构请替换文件名。

```bash
sudo install -d -m 0755 /opt/nsim
sudo install -d -m 0700 /opt/nsim/config /opt/nsim/data /opt/nsim/logs
sudo install -m 0755 nsim_v0.0.6_linux_amd64 /opt/nsim/nsim
sudo install -m 0600 config.example.yaml /opt/nsim/config/config.yaml
sudo install -m 0644 nsim.service /etc/systemd/system/nsim.service
sudo systemctl daemon-reload && sudo systemctl enable --now nsim
curl -fsS http://127.0.0.1:6746/ready
```

### 方式三：Windows 桌面托盘 / Windows 服务

从 [GitHub Releases](https://github.com/nsim-project/nsim-release/releases) 下载对应架构的 `nsim_v0.0.6_windows_<arch>.exe`（支持 `amd64` / `arm64` / `386`，纯 Go 静态单文件，无黑框）与 `SHA256SUMS` 并核验 SHA-256。推荐放到用户私有目录 **`%LOCALAPPDATA%\nSIM\nsim.exe`** 后直接双击运行：

- 程序常驻右下角系统托盘并自动打开 `http://127.0.0.1:6746` 完成首次引导；
- 右键托盘菜单支持打开控制台、开机自启、自动更新开关、检查更新、打开数据/日志目录与退出；
- 详细安装、NTFS 权限要求与 Windows 服务模式见 [Windows 安装指南](https://docs.nsim.cc/guides/deploy/install-windows/)。

启动后等待 `/ready` 正文中的 `status` 为 `ok`，再打开 `http://<主机>:6746` 完成首次引导。浏览器通话、推送和扫码请参考 [HTTPS 反向代理指南](https://docs.nsim.cc/guides/deploy/https-reverse-proxy/)。

## 从 v0.0.5 升级

**已升至 v0.0.5、v0.0.4 或 v0.0.3 的受管 Linux 二进制（`systemd`/`procd`）与 Windows 安装支持直接应用内一键/自动更新至 v0.0.6**（健康提交后最多保留 7 天内置回退点，下一次更新开始时可能提前替换）。仍在 v0.0.2 / v0.0.1 的实例仍需手动替换一次程序或镜像。**手动替换二进制或更换容器镜像不生成内置回退点。**

1. 记录旧程序或镜像版本，在运行状态下导出[加密备份](https://docs.nsim.cc/guides/deploy/backup-restore/)并检查磁盘空间。等通话、收发、代理与切卡结束再操作；如需离线副本，须先停止服务再完整复制 `config` 与整个 `data` 目录（含 `data/secrets/master.key`），切勿在进程运行时直接复制 SQLite 文件。
2. v0.0.5 / v0.0.4 / v0.0.3 受管实例可直接在「设置 › 关于 › 软件更新」检查并安装（或按策略等待空闲自动安装）；手动替换二进制请先用同版 `SHA256SUMS` 核验 `nsim_v0.0.6_*` 再替换实际程序路径（Windows 须先退出托盘或停服），Docker 请固定镜像为 `ghcr.io/nsim-project/nsim:0.0.6` 并执行 `docker compose pull && docker compose up -d`。已有 `config.yaml` 与 `EULA.md` 相对 v0.0.5 保持完全兼容（从更早版本直升请一并核对跨过版本的升级说明）。
3. **数据库迁移与回退数据风险**：数据格式代保持 **`1`**。**`v0.0.5 → v0.0.6` 自动迁移数据库结构 `84 → 85`**（仅新增 `connectivity_continuity_segments` 表及约束索引；从 v0.0.4 直升为 `83 → 85`，从 v0.0.3 / v0.0.2 直升为 `78 → 85`，从 v0.0.1 直升为 `75 → 85`）。v0.0.5 及更早版本无法直接打开迁移后的数据库，降级须同时恢复旧程序或镜像与升级前快照，且升级后新增的短信、通话记录不会自动合回在线数据库。
4. **Windows 真机验证边界与自动更新去注册提示**：已在真实 Windows 11 ARM64 上实机验证冷启动、`nsim probe` 与移远 EC25 `MI_05` USB 声卡探测（`PKEY_Device_InstanceId`）；因移远 EC25 缺少 Windows ARM64 AT/NDIS 驱动，Windows x64 真机蜂窝 WWAN/MBIM 运行态、移动数据回调保护与 v0.0.5 漫游防护仍仅完成三架构交叉编译与离线模拟验证。v0.0.6 起取消历史去注册率低于 95% 对自动安装的阻断，并自动清理升级前残留的旧阻断提示。
5. 启动时 `/ready` 可能返回 503，交接期可能返回 200 与 `maintenance`。等 `status=ok` 再核对版本（`v0.0.6`）、主密钥、4G/VoLTE/VoWiFi 连接稳定性与在位设备。

详见[升级与回退](https://docs.nsim.cc/guides/deploy/upgrade/)和[版本更新日志](https://docs.nsim.cc/reference/release-notes/)。

---

## 支持平台与架构分级

提供 8 种 Linux 架构与 3 种 Windows 架构的静态二进制文件，其中 7 种 Linux 架构同时提供容器镜像。具体以发行附件和已构建的镜像为准。

| 分级 | 平台与架构产物 | 容器镜像（`ghcr.io/nsim-project/nsim`） | 说明 |
| --- | --- | --- | --- |
| **Tier-1（主力推荐）** | Linux `amd64`、`arm64` | 支持 | 推荐用于生产部署 |
| **Tier-1（Windows 桌面 / 服务）** | Windows `amd64`、`arm64`、`386` | 无镜像 | 纯 Go 无黑框静态单文件（跳过 UPX），内置系统托盘与 SCM 服务支持；`386` 属 Tier-2 实验支持且禁用飞书渠道；主机侧 VoLTE 仅限 Linux（Windows 保留模组原生 IMS / VoLTE） |
| **Tier-2（实验支持）** | Linux `armv7`、`armv6`、`386`、`riscv64`、`ppc64le` | 支持 | 跨平台编译与基础启动验证通过；32 位禁用飞书渠道；纯 Go Linux UAPI 按架构编码 ioctl，已修正 `ppc64le` ABI，ALSA 原生声卡通话待真机验证 |
| **Tier-2（仅裸机）** | Linux `loong64` | 无镜像 | 未经 UPX 压缩的静态二进制（钉住的 Alpine 基础镜像不含 `loong64`） |

---

## 安全反馈与社区支持

- **安全漏洞**：请勿在公开 Issue 披露，请通过 [GitHub Private Vulnerability Reporting](https://github.com/nsim-project/nsim-release/security/advisories/new) 私密报告（详见 [`SECURITY.md`](SECURITY.md)）。
- **故障反馈**请到「设置 › 诊断与反馈」选择「GitHub 加密包」。界面显示 20 MB，程序限额为 20 MiB。确认本地脱敏且内包已加密后，再将下载的包附到 [GitHub Issue](https://github.com/nsim-project/nsim-release/issues/new/choose)。请勿公开「本机明文核对」结果、原始现场记录、配置、密钥或回退快照。
- **文档与交流**：
  - 在线文档：<https://docs.nsim.cc>（[文档仓库](https://github.com/nsim-project/nsim-docs)）
  - 在线体验（纯浏览器模拟）：<https://preview.nsim.cc>
  - Telegram 交流群：<https://t.me/nSIMGroup> · 公告频道：<https://t.me/nSIMcc>

---

## 本仓库文件说明

| 路径 | 用途 |
| --- | --- |
| [`config/config.example.yaml`](config/config.example.yaml) | 完整配置模板与逐项注释说明 |
| [`deploy/docker/docker-compose.yml`](deploy/docker/docker-compose.yml) | Docker Compose 生产部署示例 |
| [`deploy/systemd/nsim.service`](deploy/systemd/nsim.service) | Linux `systemd` 服务单元模板 |
| [`deploy/logrotate/nsim`](deploy/logrotate/nsim) | 标准输出日志轮转配置示例 |
| [`deploy/udev/60-nsim-modem-autosuspend.rules`](deploy/udev/60-nsim-modem-autosuspend.rules) | 宿主机可选 `udev` 规则，关闭匹配模组及标准 CCID 读卡器的 USB 自动挂起。读卡器规则不匹配厂商自定义接口类。 |
| [`Dockerfile.release`](Dockerfile.release) 与 [`tools/pcsc-runtime/`](tools/pcsc-runtime/build.sh) | 多架构容器镜像定义与开源 PC/SC 运行时构建脚本 |
| [`.github/workflows/publish-image.yml`](.github/workflows/publish-image.yml) | Release 发布后自动触发的多架构 GHCR 构建工作流 |
| [`SECURITY.md`](SECURITY.md) | 安全漏洞私密报告方式与加密诊断包隐私模型 |
| [`EULA.md`](EULA.md) / [`LICENSE`](LICENSE) / [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) | 二进制软件许可条款与第三方开源组件声明全文 |

---

## License 与免责声明

nSIM 为专有软件，保留一切权利，不公开源代码，向个人、家庭及组织内部（含营利性内部使用）**免费授权使用**（禁止再分发与对外代运营/托管）。完整中英双语条款以 [`EULA.md`](EULA.md)（中文为准）与 [`LICENSE`](LICENSE) 为准；第三方开源组件声明见 [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt)。

nSIM 为独立开发的第三方软件，与 Quectel、Qualcomm 或任何电信运营商均无官方关联；请遵守所在地法律法规与运营商条款，切勿将本软件作为紧急通信的唯一手段。
