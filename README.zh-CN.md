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

> **二进制发行仓库说明**：本仓库用于托管官方预编译二进制、多架构容器镜像打包定义、部署模板与公开问题跟踪（不公开源代码）。GHCR 多架构镜像由本仓库的 GitHub Actions 在每次 Release 发布后，直接下载并校验 `SHA256SUMS` 后透明构建推送。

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
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-diagnostics.webp"><img src="docs/screenshots/pc-diagnostics.webp" alt="诊断日志" width="100%" /></a><br /><sub>飞行记录器与诊断</sub></td>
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
| **多模组与读卡器** | 支持高通 4G / 5G 模组（Quectel EC20/EC25/EG25/EM20/RM5xx 等）热插拔管理，统一抽象 **AT / QMI / MBIM** 三控制面；支持原生 **USB CCID** 直连与独占 **PC/SC** 读卡器；具备分级自愈状态机与只读零隐私硬件探测 `./nsim probe`。 |
| **按卡隔离代理池** | 每张卡可独立绑定 SOCKS5 / HTTP 入站代理，通过 `SO_BINDTODEVICE` 严格绑定模组网卡，**域名解析同样经模组网卡发出**（不泄露宿主机 DNS）；支持账期流量额度、提醒阈值与一键/定时换 IP。 |
| **短信、彩信与通知** | 统一收发入口（VoWiFi → 主机侧 VoLTE → 蜂窝自动选路）、多字符集彩信、多轮 USSD、本地黄页与拦截箱；支持 **Telegram、Bark、飞书、邮件、PushPlus、QQ、Webhook 与浏览器推送**多渠道转发。 |
| **VoWiFi / VoLTE 与通话** | 独立主机侧 IMS 协议栈（SWu IKEv2/IPsec + EAP-AKA/AKA'、QMAP 用户态 VoLTE、SIP-IPsec、XCAP/Ut 补充业务）；**浏览器 WebRTC 通话**（可选录音与实时 AI 转写翻译）、原生 USB 声卡拨号及内建 SIP 网关（适配 Linphone）。 |
| **eSIM 与自动化** | 本地 LPA（二维码/激活码下载、启停切换、重命名、删除、SM-DS 发现、通知清理与 STK / SIM OTA）；支持 cron、固定间隔、入站短信与设备事件触发的自动化脚本，适合多卡保号与日常运维。 |
| **隐私与安全防线** | 默认零遥测；单一管理员 + 19 项细粒度 API Key 权限；库内敏感凭据 **AES-256-GCM** 落盘加密；`age` 口令加密备份；本地脱敏并经维护者公钥端到端加密的诊断包，可安全附于公开 Issue。 |

---

## 快速开始

> **Linux 宿主机前提**：启动前请先停用或排除 `ModemManager`（避免抢占模组串口/控制口），也可先跑 `./nsim probe` 只读评估宿主机驱动与设备就绪度。完整部署与排障教程见 <https://docs.nsim.cc>。

### 方式一：Docker Compose（推荐）

准备 [`docker-compose.yml`](deploy/docker/docker-compose.yml) 与 [`config.example.yaml`](config/config.example.yaml) 放入空目录：

```bash
mkdir -p config data logs
cp config.example.yaml config/config.yaml && chmod 600 config/config.yaml
docker compose up -d
curl -fsS http://127.0.0.1:7575/ready
```

镜像地址：`ghcr.io/nsim-project/nsim:latest`（生产环境建议钉住具体版本号，例如 `ghcr.io/nsim-project/nsim:0.0.1`）。

> **重要提醒**：必须挂载整个 `/app/data` 目录到宿主机本地磁盘（不要只挂载单个 `nsim.db` 文件，也不支持 NFS / SMB）。目录内的 `data/secrets/master.key` 负责解密库内凭据，丢失将无法恢复已加密凭据。

### 方式二：预编译静态二进制（Linux `systemd`）

从 [GitHub Releases](https://github.com/nsim-project/nsim-release/releases) 下载对应架构的二进制、随包文件与 `SHA256SUMS`：

```bash
sha256sum -c --ignore-missing SHA256SUMS
sudo install -d -m 0755 /opt/nsim
sudo install -d -m 0700 /opt/nsim/config /opt/nsim/data /opt/nsim/logs
sudo install -m 0755 nsim_v0.0.1_linux_amd64 /opt/nsim/nsim
sudo install -m 0600 config.example.yaml /opt/nsim/config/config.yaml
sudo install -m 0644 nsim.service /etc/systemd/system/nsim.service
sudo systemctl daemon-reload && sudo systemctl enable --now nsim
curl -fsS http://127.0.0.1:7575/ready
```

启动后打开 `http://<主机>:7575` 按首次引导创建管理员账号并确认许可条款。使用浏览器通话（麦克风）、推送通知或扫码功能需经 HTTPS 访问（见 [配置 HTTPS 反向代理](https://docs.nsim.cc/guides/deploy/https-reverse-proxy/)）。

---

## 支持平台与架构分级

| 分级 | Linux 架构产物 | 容器镜像（`ghcr.io/nsim-project/nsim`） | 说明 |
| --- | --- | --- | --- |
| **Tier-1（主力推荐）** | `amd64`、`arm64` | 支持 | 推荐用于生产部署 |
| **Tier-2（实验支持）** | `armv7`、`armv6`、`386`、`riscv64`、`ppc64le` | 支持 | 跨平台编译与基础启动验证通过；32 位不含飞书通知；`ppc64le` 不含 ALSA 原生声卡 |
| **Tier-2（仅裸机）** | `loong64` | 无镜像 | 未经 UPX 压缩的静态二进制（钉住的 Alpine 基础镜像不含 `loong64`） |

---

## 安全反馈与社区支持

- **安全漏洞**：请勿在公开 Issue 披露，请通过 [GitHub Private Vulnerability Reporting](https://github.com/nsim-project/nsim-release/security/advisories/new) 私密报告（详见 [`SECURITY.md`](SECURITY.md)）。
- **故障排查与 Issue**：在界面 **诊断 → 诊断包** 选择 **GitHub 反馈包（≤20 MiB）**，下载后直接作为附件提交到 [GitHub Issues](https://github.com/nsim-project/nsim-release/issues/new/choose)；包内已本地脱敏并经维护者 `age` 公钥加密。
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
| [`deploy/udev/60-nsim-modem-autosuspend.rules`](deploy/udev/60-nsim-modem-autosuspend.rules) | 可选宿主机 `udev` 规则（关闭模组 USB 自动挂起） |
| [`Dockerfile.release`](Dockerfile.release) 与 [`tools/pcsc-runtime/`](tools/pcsc-runtime/build.sh) | 多架构容器镜像定义与开源 PC/SC 运行时构建脚本 |
| [`.github/workflows/publish-image.yml`](.github/workflows/publish-image.yml) | Release 发布后自动触发的多架构 GHCR 构建工作流 |
| [`SECURITY.md`](SECURITY.md) | 安全漏洞私密报告方式与加密诊断包隐私模型 |
| [`EULA.md`](EULA.md) / [`LICENSE`](LICENSE) / [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) | 二进制软件许可条款与第三方开源组件声明全文 |

---

## License 与免责声明

nSIM 为专有软件，保留一切权利，不公开源代码，向个人、家庭及组织内部（含营利性内部使用）**免费授权使用**（禁止再分发与对外代运营/托管）。完整中英双语条款以 [`EULA.md`](EULA.md)（中文为准）与 [`LICENSE`](LICENSE) 为准；第三方开源组件声明见 [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt)。

nSIM 为独立开发的第三方软件，与 Quectel、Qualcomm 或任何电信运营商均无官方关联；请遵守所在地法律法规与运营商条款，切勿将本软件作为紧急通信的唯一手段。
