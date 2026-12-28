<div align="center">
  <a href="https://docs.nsim.cc/"><img src="docs/assets/logo.svg" alt="nSIM" width="88" height="88" /></a>
  <h1>nSIM</h1>
  <p><strong>把 4G/5G 蜂窝模组与 USB SIM 读卡器接入自有主机，用一个轻量程序收发短信和彩信、拨打 VoWiFi / VoLTE 电话、管理 eSIM、按卡代理与自动化保号。</strong></p>
  <p>
    <a href="https://github.com/nsim-project/nsim-release/releases/latest"><img src="https://img.shields.io/github/v/release/nsim-project/nsim-release?style=flat-square&amp;logo=github&amp;label=release&amp;color=0058c8" alt="Latest Release" /></a>
    <a href="https://github.com/orgs/nsim-project/packages/container/package/nsim"><img src="https://img.shields.io/badge/ghcr.io-nsim--project%2Fnsim-2496ED?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="GHCR Image" /></a>
    <a href="https://github.com/nsim-project/nsim-release/actions/workflows/publish-image.yml"><img src="https://img.shields.io/github/actions/workflow/status/nsim-project/nsim-release/publish-image.yml?style=flat-square&amp;label=image%20build" alt="Image Build" /></a>
    <a href="https://preview.nsim.cc"><img src="https://img.shields.io/badge/demo-preview.nsim.cc-0ea5e9?style=flat-square" alt="Live Demo" /></a>
    <a href="https://docs.nsim.cc/"><img src="https://img.shields.io/badge/docs-nSIM-0058c8?style=flat-square" alt="Documentation" /></a>
    <a href="EULA.md"><img src="https://img.shields.io/badge/license-Freeware%20EULA-555555?style=flat-square" alt="License" /></a>
  </p>
  <p><a href="https://preview.nsim.cc">在线体验</a> · <a href="https://docs.nsim.cc/">使用文档</a> · <a href="https://github.com/nsim-project/nsim-release/releases">下载发布物</a> · <a href="https://github.com/nsim-project/nsim-release/issues/new/choose">问题反馈</a> · <a href="https://t.me/nSIMGroup">Telegram 交流群</a> · <a href="https://t.me/nSIMcc">公告频道</a></p>
  <p><a href="README.md">English</a> | <strong>简体中文</strong></p>
</div>

<p align="center">
  <a href="https://preview.nsim.cc">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/pc-devices-dark.webp" />
      <source media="(prefers-color-scheme: light)" srcset="docs/screenshots/pc-devices.webp" />
      <img alt="nSIM 设备主控与实时流量" src="docs/screenshots/pc-devices.webp" width="92%" />
    </picture>
  </a>
</p>

内嵌 Web 界面适配桌面和手机，支持中英文、深浅色主题与 PWA 安装。数据存入本地 SQLite，无需另装数据库。在线体验在浏览器内模拟设备，不连接真卡。

> 这里是 nSIM **官方二进制与容器镜像发行仓库**。nSIM 为专有软件，个人、家庭与组织内部可免费使用。GitHub Actions 对照 `SHA256SUMS` 校验二进制后构建 GHCR 多架构镜像。
> 查看[版本更新日志](https://docs.nsim.cc/reference/release-notes/)与[升级指南](https://docs.nsim.cc/guides/deploy/upgrade/)。

<details>
<summary><strong>展开更多界面截图 · 语音拨号、VoWiFi 诊断、短信、通话转写、代理、自动化与手机界面</strong></summary>

**桌面端**

<table>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-voice.webp"><img src="docs/screenshots/pc-voice.webp" alt="语音 · 拨号" width="100%"></a><br><sub>语音 · 拨号</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-vowifi-diag.webp"><img src="docs/screenshots/pc-vowifi-diag.webp" alt="VoWiFi 5 步状态诊断" width="100%"></a><br><sub>VoWiFi 5 步状态诊断</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-sms.webp"><img src="docs/screenshots/pc-sms.webp" alt="短信、彩信与会话中心" width="100%"></a><br><sub>短信、彩信与会话中心</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-voice-records.webp"><img src="docs/screenshots/pc-voice-records.webp" alt="通话记录、录音与文字转写" width="100%"></a><br><sub>通话记录、录音与文字转写</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-proxy-inbound.webp"><img src="docs/screenshots/pc-proxy-inbound.webp" alt="按卡入站代理（SOCKS5 / HTTP）" width="100%"></a><br><sub>按卡入站代理（SOCKS5 / HTTP）</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-proxy-egress.webp"><img src="docs/screenshots/pc-proxy-egress.webp" alt="VoWiFi 出站选路与节点" width="100%"></a><br><sub>VoWiFi 出站选路与节点</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-automation.webp"><img src="docs/screenshots/pc-automation.webp" alt="保号与定时自动化" width="100%"></a><br><sub>保号与定时自动化</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-notify-rules.webp"><img src="docs/screenshots/pc-notify-rules.webp" alt="多渠道通知与转发规则" width="100%"></a><br><sub>多渠道通知与转发规则</sub></td>
</tr>
</table>

**手机端**

<table>
<tr>
<td width="25%" align="center" valign="top"><a href="docs/screenshots/mobile-devices.webp"><img src="docs/screenshots/mobile-devices.webp" alt="手机端设备列表" width="100%"></a><br><sub>手机端设备列表</sub></td>
<td width="25%" align="center" valign="top"><a href="docs/screenshots/mobile-incoming-call.webp"><img src="docs/screenshots/mobile-incoming-call.webp" alt="浏览器来电接听" width="100%"></a><br><sub>浏览器来电接听</sub></td>
<td width="25%" align="center" valign="top"><a href="docs/screenshots/mobile-sms-thread-dark.webp"><img src="docs/screenshots/mobile-sms-thread-dark.webp" alt="手机端短信会话（深色）" width="100%"></a><br><sub>手机端短信会话（深色）</sub></td>
<td width="25%" align="center" valign="top"><a href="docs/screenshots/mobile-esim.webp"><img src="docs/screenshots/mobile-esim.webp" alt="手机端 eSIM 管理" width="100%"></a><br><sub>手机端 eSIM 管理</sub></td>
</tr>
</table>

<p align="center"><sub><em>所有截图均使用本地离线演示的合成数据，不代表真实运营商网络连通性。</em></sub></p>

</details>

## 硬件怎么选

只需管理 eSIM 或通过现有网络打 VoWiFi 电话，可先看读卡器。需要蜂窝数据出口或主机侧 VoLTE 时，再按下表选模组。

| 接入方式 | SIM / eSIM | VoWiFi | 蜂窝数据代理 | 主机侧 VoLTE | 模组原生语音 |
| --- | --- | --- | --- | --- | --- |
| PC/SC 独占或原生 USB CCID 读卡器 | SIM 访问、eUICC 管理 | 需支持卡鉴权 | 无 | 无 | 无 |
| 纯 AT 模组 | eSIM 需固件开放 APDU | 取决于卡接口 | 通常仅绑定已就绪的 ECM / RNDIS 等网卡 | 无 | 需 ATD 与声卡 |
| 通用 MBIM（含 PCIe MHI） | eSIM 需 UICC 访问 | 需 UICC 或鉴权服务 | 受管拨号 | 通用路径不支持 | 需 AT 旁路与声卡 |
| 高通 QMI + QMAP | 通过 UIM 访问 | 支持卡鉴权时可用 | 受管拨号 | 需独立 IMS PDN | QMI VOICE 或 ATD，配合 UAC |

Quectel EC20 有真机记录。EC25、EG25 等应逐一核对[模组与固件](https://docs.nsim.cc/reference/supported-modems/)及[平台限制](https://docs.nsim.cc/reference/platform-support/)。eSIM 需要 eUICC，IMS 服务还取决于运营商授权。**通用 MBIM 开启 VoWiFi 不会自动关闭蜂窝射频，漫游时可能产生费用。**

`./nsim probe` 默认被动只读探测，输出已脱敏（分享前请核对）。AT、QMI、MBIM 是平等的控制面，可按设备能力在运行时切换，切换可能短暂断线。QMI 使用上游 `wwan-go`。Linux 内核模式仍优先使用 `qmi-proxy`，用户态 USB QMI/QMAP 无需它。跨平台用户态 QMAP VoLTE 属实验性能力。

## 核心能力

### 同时查看多张卡

桌面和手机都使用设备列表与详情页。列表汇总各设备状态，显示运营商图标和名称。打开设备详情可查看实时流量和 VoWiFi 连接稳定性。你可以逐台选择接管或忽略。nSIM 会在 USB 热插拔后重新发现设备，掉线时分级自愈。Windows 的 WinUSB 引导按接口绑定，保护声卡和系统移动宽带接口。

### 收发消息与分发通知

- 短信可按 VoWiFi → 主机侧 VoLTE → 蜂窝自动选路。支持会话搜索、多字符集彩信、多轮 USSD、本地黄页与拦截箱。
- [12 种通知渠道](https://docs.nsim.cc/reference/notification-channels/)可分发 **10 类内容**，支持按规则转发短信与持久化重试。**Telegram、飞书、QQ、企业微信智能机器人、钉钉、Discord、Slack** 支持交互指令（32 位构建禁用飞书）。Webhook、Bark、Email、PushPlus、Web Push 仅单向推送。

### 在浏览器或 SIP 客户端通话

- 内建主机侧 IMS 协议栈处理 VoWiFi 的 SWu 隧道、主机侧 VoLTE 与 XCAP/Ut 补充业务。**VoWiFi 5 步诊断**从运行状态推导 ePDG DNS → Fake-IP → UDP 500/4500 → IKEv2 EAP-AKA → IPsec/SIP 各阶段的结果，不主动扫描。
- 浏览器通过 WebRTC 通话，使用 G.722 / G.711 与 DTMF。IMS 侧支持 AMR-WB / AMR / G.711。外置 `evs-codec` 默认关闭，同意专利条款后可按需下载。模组原生语音可通过 ALSA / WASAPI / CoreAudio 接入。
- 内建 SIP 网关默认关闭，可接入 Linphone。通过 `NSIM_SIPGW_PBX_CONFIG` 可选配 PBX 中继、推送唤醒与本地留言机。全局或按设备设置的[对外终端身份](https://docs.nsim.cc/guides/devices/terminal-identity/)仅用于协议标识，不代表硬件兼容性。
- 可选通话录音、AI 实时转写与字幕翻译、[AI 短信翻译](https://docs.nsim.cc/guides/sms/translate-sms/)与译文推送。**启用相应 AI 功能会将音频、转写文本或短信正文发送到所配 AI 服务，可能产生费用。**

### 分开配置按卡代理和 VoWiFi 出口

- **入站 SOCKS5 / HTTP** 按卡绑定蜂窝出口。Linux 内核使用 `SO_BINDTODEVICE`，Windows 使用 `IP_UNICAST_IF` / `IPV6_UNICAST_IF`，用户态走 `cellstack`。`bounddns` 让 DNS 查询也从同一张卡发出。
- 可设账期流量额度与提醒。手动或定时换 IP 会断线重拨并中断该设备的现有连接，只有同一地址族的公网 IP 变化才确认成功。
- **VoWiFi 出站**按「卡 > 国家 > 默认」独立选路。支持 UDP 的纯 SOCKS5 节点可直拨，其他受支持节点交给按需下载的 `sing-box` 托管。

### 管理 eSIM 与安排保号任务

本地 LPA 可扫码或输入激活码下载 Profile，通过 SM-DS 发现待下载配置，并可启停、重命名或删除 Profile。另支持 STK 与 SIM OTA。

[自动化](https://docs.nsim.cc/reference/automation/)支持手动、Cron、固定间隔、入站短信、设备事件五种触发，可组合发短信、等回复、USSD、呼叫、换 IP、切换 Profile 和重置周期。固定间隔保号任务可在短信成功发出或外呼接通后顺延，不保证运营商扣费或续期。

> **实验性功能** · MMTEL 补全、RTT、VoWiFi 视频、RCS 默认关闭，VVM 需主动激活或查询。这些扩展尚未经过全面现网验证。GSMA TS.43 ODSA 仅有部分现网资格校验记录，pSIM 转 eSIM 与跨设备转移均未完成真实运营商全链路验证。

### 通过 API 与 MCP 集成

单一管理员可启用两步验证，另有 [20 项 API Key 权限](https://docs.nsim.cc/reference/api-scopes/)（19 个细分 scope 加 `admin`）。`system:update` 与 `system:write` 独立。危险操作有 `X-NSIM-Confirm` 确认机制，支持幂等键 `Idempotency-Key` 与操作审计。

通过 Streamable HTTP（`POST /api/mcp`）接入内建 MCP 服务，接入说明见实例的 `/llms.txt`。MCP 仅接受 API Key，六档权限 Profile 均受密钥 scope 和设备白名单限制。

## 快速开始

> **以下步骤仅用于新装。** 已有实例请先[导出加密备份](https://docs.nsim.cc/guides/deploy/backup-restore/)，再查阅[升级与回退指南](https://docs.nsim.cc/guides/deploy/upgrade/)和[更新日志](https://docs.nsim.cc/reference/release-notes/)。Linux 上先停用 ModemManager 或将目标模组排除在其管理范围外。

### Docker Compose（推荐用于 Linux）

从[同一发行版](https://github.com/nsim-project/nsim-release/releases)取 [docker-compose.yml](deploy/docker/docker-compose.yml) 和 [config.example.yaml](config/config.example.yaml)，对照 `SHA256SUMS` 校验后放入空目录。将 `<version>` 替换为以点分隔的版本号，在 `.env` 固定 `NSIM_IMAGE=ghcr.io/nsim-project/nsim:<version>`，镜像标签不带 `v`。

```sh
mkdir -p config data logs
cp config.example.yaml config/config.yaml && chmod 600 config/config.yaml
docker compose up -d
curl -fsS --retry 10 --retry-connrefused --retry-delay 2 http://127.0.0.1:6746/ready
```

[Compose 示例](https://docs.nsim.cc/guides/deploy/install-docker/)使用宿主网络绑定网卡，挂载整个 `/dev` 以发现热插拔后的新节点。**将整个 `/app/data` 持久化到本地磁盘**，只保留数据库会丢失 `data/secrets/master.key`，导致加密凭据无法读取。不支持 NFS / SMB。

### 原生安装

从 [Releases](https://github.com/nsim-project/nsim-release/releases) 下载对应架构的文件，用同版 `SHA256SUMS` 校验。二进制文件名带 `v`，例如 `nsim_v<version>_linux_amd64`。

| 平台 | 启动方式 |
| --- | --- |
| [Linux](https://docs.nsim.cc/guides/deploy/install-binary/) | 将二进制命名为 `nsim`，按指南配置 [systemd 服务](deploy/systemd/nsim.service)。 |
| [Windows](https://docs.nsim.cc/guides/deploy/install-windows/) | 放到 `%LOCALAPPDATA%\nSIM\nsim.exe`，双击常驻托盘，或按指南注册为 SCM 服务。 |
| [macOS](https://docs.nsim.cc/guides/deploy/try-on-mac/) | 原生独立二进制支持菜单栏常驻，**当前发行物暂未签名或公证**。需要 Linux 驱动时，可用 OrbStack 将 USB 设备透传给 Linux 容器。 |

等待 [`/ready`](http://127.0.0.1:6746/ready) 返回 `status=ok`，打开 [http://127.0.0.1:6746](http://127.0.0.1:6746) 确认 EULA 并设置管理员口令。远程使用麦克风、摄像头扫码或 Web Push 请配置 [HTTPS 反向代理](https://docs.nsim.cc/guides/deploy/https-reverse-proxy/)，避免直接向公网开放管理端口。

**后续升级** · 受管原生实例支持应用内自动更新，经双层 Ed25519 验签和离线预演，由外部进程守护，120 秒试运行失败时回滚。macOS `.app` 禁用原地替换。容器请更换镜像，手动替换程序和换镜像均不生成内置回退点。

## 支持平台

共 13 个原生构建目标，GHCR 多架构镜像覆盖其中 7 个 Linux 目标。构建支持不代表所有硬件组合均已实测。

| 平台 | 原生架构 | GHCR | 说明 |
| --- | --- | --- | --- |
| Linux Tier-1 | `amd64`、`arm64` | 全部 | 主力平台，`arm64` 跳过 UPX |
| Linux Tier-2 | `armv7`、`armv6`、`386`、`riscv64`、`ppc64le`、`loong64` | 前五项 | `loong64` 仅提供未压缩二进制，仅有编译记录。前三项禁用飞书 |
| Windows | Tier-1 `amd64`、`arm64`，Tier-2 `386` | 无 | 纯 Go 单文件，无控制台窗口，跳过 UPX。`386` 为实验性支持，禁用飞书 |
| macOS 13+ | Apple Silicon（`arm64`）、Intel（`amd64`） | 无 | 已用 Quectel EC20 真机验证用户态 IOKit USB QMI/QMAP、主动探测和 CoreAudio 声卡归属，并用实体读卡器验证 PC/SC。 |

## 安全、隐私与反馈

- **数据保护** · 数据库敏感列使用 AES-256-GCM 加密，备份支持 `age` 加密。需要运营商配置与图标时，按 PLMN 从 `carrier.nsim.cc` 获取，验证 Ed25519 签名清单及文件摘要。该分发链路不上传 IMSI、ICCID、GID 或 SPN。
- **故障排查** · 飞行记录器保留故障现场。请在「设置 › 诊断与反馈」导出本地脱敏并用 `age` 加密的 **GitHub 加密包**（上限 20 MiB），核对后再附到 [Issue](https://github.com/nsim-project/nsim-release/issues/new/choose)。切勿上传明文核对包、原始记录、配置、主密钥或回退快照。
- **漏洞披露** · 请参阅 [SECURITY.md](SECURITY.md)，并[私下报告安全问题](https://github.com/nsim-project/nsim-release/security/advisories/new)。

## 发行仓库文件

| 文件 | 用途 |
| --- | --- |
| [config/config.example.yaml](config/config.example.yaml) 与 [deploy/](deploy/) | 配置示例、Compose、systemd、日志轮转和 udev 规则 |
| [Dockerfile.release](Dockerfile.release) 与 [tools/pcsc-runtime/](tools/pcsc-runtime/) | 从发行二进制打包镜像，构建开源 PC/SC 运行时 |
| [.github/workflows/publish-image.yml](.github/workflows/publish-image.yml) | 校验发行文件并发布多架构镜像 |

## 许可与免责声明

nSIM 是专有闭源软件。个人、家庭与组织内部使用免费，包括商业内部使用。禁止再分发，未经书面许可不得对外托管或代运营。完整条款见 [LICENSE](LICENSE)、[EULA](EULA.md) 和[第三方许可声明](THIRD_PARTY_NOTICES.txt)。

nSIM 是独立项目，非模组厂商或运营商官方产品。软件按现状提供，**不保证紧急呼叫可用，请另备紧急通信方式**。请遵守当地法规、运营商条款与录音授权要求，自行承担通信及第三方服务费用。
