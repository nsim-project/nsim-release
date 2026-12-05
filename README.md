# nSIM

> 面向高通 4G/LTE/5G 模组（Quectel EC20/EC25/EC21/EG25/EM20 等）与 USB SIM 读卡器的综合管理与代理服务平台。

nSIM 将模组热插拔管理、SOCKS5/HTTP 代理编排、短信与彩信收发、VoWiFi / 主机侧 VoLTE 通话、eSIM 全生命周期管理与自动化整合到单一静态二进制服务中，并内嵌一套现代化的响应式 Web 管理界面。

> **本仓库为二进制发行版与问题反馈仓库**（不公开源代码）。请从 [GitHub Releases](https://github.com/nsim-project/nsim-release/releases) 下载预编译二进制或拉取多架构容器镜像 `ghcr.io/nsim-project/nsim`。

- 在线体验（浏览器内模拟，不连真卡）：<https://preview.nsim.cc>
- 完整使用与部署文档：<https://docs.nsim.cc>
- 下载发布物与校验文件：[GitHub Releases](https://github.com/nsim-project/nsim-release/releases)
- 问题反馈与硬件兼容报告：[GitHub Issues](https://github.com/nsim-project/nsim-release/issues/new/choose)

## 界面预览

**桌面端**

<table>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-dashboard.webp"><img src="docs/screenshots/pc-dashboard.webp" alt="总览" width="100%"></a><br><sub>总览</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-devices.webp"><img src="docs/screenshots/pc-devices.webp" alt="设备" width="100%"></a><br><sub>设备</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-sms.webp"><img src="docs/screenshots/pc-sms.webp" alt="短信 · 会话" width="100%"></a><br><sub>短信 · 会话</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-voice.webp"><img src="docs/screenshots/pc-voice.webp" alt="语音 · 拨号" width="100%"></a><br><sub>语音 · 拨号</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-proxy.webp"><img src="docs/screenshots/pc-proxy.webp" alt="代理" width="100%"></a><br><sub>代理</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-settings.webp"><img src="docs/screenshots/pc-settings.webp" alt="设置" width="100%"></a><br><sub>设置</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-diagnostics.webp"><img src="docs/screenshots/pc-diagnostics.webp" alt="诊断 · 日志" width="100%"></a><br><sub>诊断 · 日志</sub></td>
<td width="50%"></td>
</tr>
</table>

**手机端**

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-dashboard.webp"><img src="docs/screenshots/mobile-dashboard.webp" alt="总览" width="100%"></a><br><sub>总览</sub></td>
<td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-devices.webp"><img src="docs/screenshots/mobile-devices.webp" alt="设备" width="100%"></a><br><sub>设备</sub></td>
<td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-sms.webp"><img src="docs/screenshots/mobile-sms.webp" alt="短信" width="100%"></a><br><sub>短信</sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-sms-thread.webp"><img src="docs/screenshots/mobile-sms-thread.webp" alt="短信 · 会话详情" width="100%"></a><br><sub>短信 · 会话详情</sub></td>
<td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-voice.webp"><img src="docs/screenshots/mobile-voice.webp" alt="语音 · 拨号" width="100%"></a><br><sub>语音 · 拨号</sub></td>
<td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-proxy.webp"><img src="docs/screenshots/mobile-proxy.webp" alt="代理" width="100%"></a><br><sub>代理</sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-settings.webp"><img src="docs/screenshots/mobile-settings.webp" alt="设置" width="100%"></a><br><sub>设置</sub></td>
<td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-diagnostics.webp"><img src="docs/screenshots/mobile-diagnostics.webp" alt="诊断 · 日志" width="100%"></a><br><sub>诊断 · 日志</sub></td>
<td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-incoming-call.webp"><img src="docs/screenshots/mobile-incoming-call.webp" alt="来电（VoWiFi · 模组 04）" width="100%"></a><br><sub>来电（VoWiFi · 模组 04）</sub></td>
</tr>
</table>

**深色模式**

<table>
<tr>
<td width="72%" align="center" valign="top"><a href="docs/screenshots/pc-dashboard-dark.webp"><img src="docs/screenshots/pc-dashboard-dark.webp" alt="总览（深色）" width="100%"></a><br><sub>总览（深色）</sub></td>
<td width="28%" align="center" valign="top"><a href="docs/screenshots/mobile-sms-thread-dark.webp"><img src="docs/screenshots/mobile-sms-thread-dark.webp" alt="会话详情（深色）" width="100%"></a><br><sub>会话详情（深色）</sub></td>
</tr>
</table>

## 核心特性

- **多模组与读卡器管理**：支持高通 4G/5G 模组（AT / QMI / MBIM）与 USB CCID / PC/SC 读卡器热插拔自动发现与分级自愈；内置只读零隐私硬件探测 `./nsim probe`。
- **按卡隔离的轻量级代理**：每张卡可独立绑定 SOCKS5 / HTTP 入站代理，出站流量与 DNS 均经对应模组网卡严格隔离，支持账期流量额度与定时换 IP。
- **短信、彩信与 USSD**：统一收发入口（VoWiFi → 主机侧 VoLTE → 蜂窝自动选路）、多渠道通知转发（Telegram / Bark / 飞书 / 邮件 / Webhook / 浏览器推送等）、本地黄页与拦截箱。
- **VoWiFi / 主机侧 VoLTE 与浏览器通话**：支持 SWu IKEv2/IPsec 隧道、浏览器 WebRTC 接打（可选录音与实时转写翻译）、原生 USB 声卡拨号及内建 SIP 网关（适配 Linphone）。
- **eSIM 全生命周期**：支持二维码/激活码下载、Profile 切换与删除、SM-DS 发现、通知回执管理与独立 APDU 仲裁。
- **自动化与安全隐私**：cron / 固定间隔 / 短信 / 设备事件触发保号与运维流程；默认零遥测、库内敏感凭据 AES-256-GCM 落盘加密、`age` 加密备份与端到端加密脱敏诊断包。

## 快速开始

> 上手前请先确认 Linux 宿主机已停用或排除 `ModemManager`（避免抢占模组串口/控制口），完整说明请见 <https://docs.nsim.cc>。

### 方式一：Docker 发布镜像（推荐）

准备 [docker-compose.yml](deploy/docker/docker-compose.yml) 与 [config.example.yaml](config/config.example.yaml)：

```bash
mkdir -p config data logs
cp config.example.yaml config/config.yaml && chmod 600 config/config.yaml
docker compose up -d
curl -fsS http://127.0.0.1:7575/ready
```

镜像地址：`ghcr.io/nsim-project/nsim:0.0.1`（或 `ghcr.io/nsim-project/nsim:latest`，生产环境建议钉住具体版本号）。

### 方式二：预编译静态二进制（Linux systemd）

从 [GitHub Releases](https://github.com/nsim-project/nsim-release/releases) 下载对应架构的二进制（如 `nsim_v0.0.1_linux_amd64`）、随包文件与 `SHA256SUMS`：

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

启动后在浏览器打开 `http://<主机>:7575`，按首次使用引导创建管理员账号并确认许可条款。如需网页通话（麦克风）、推送通知或扫码，请经 HTTPS 访问（配置步骤见 <https://docs.nsim.cc>）。

## 本仓库文件说明

| 路径 | 用途 |
| --- | --- |
| [`config/config.example.yaml`](config/config.example.yaml) | 完整配置模板与逐项说明 |
| [`deploy/docker/docker-compose.yml`](deploy/docker/docker-compose.yml) | Docker Compose 部署示例 |
| [`deploy/systemd/nsim.service`](deploy/systemd/nsim.service) | Linux systemd 服务单元模板 |
| [`deploy/logrotate/nsim`](deploy/logrotate/nsim) | 标准输出日志轮转配置示例 |
| [`deploy/udev/60-nsim-modem-autosuspend.rules`](deploy/udev/60-nsim-modem-autosuspend.rules) | 可选宿主机 udev 规则（关闭模组 USB 自动挂起） |
| [`SECURITY.md`](SECURITY.md) | 安全漏洞私密报告方式与加密诊断包说明 |
| [`EULA.md`](EULA.md) | 二进制软件许可条款（中英双语，中文为准） |
| [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) | 第三方开源组件版权与许可全文 |

## 安全与反馈

- **安全漏洞**：请勿在公开 Issue 披露，请按 [`SECURITY.md`](SECURITY.md) 通过 GitHub Private Vulnerability Reporting 提交。
- **排查故障**：建议在界面 **诊断 → 诊断包** 选择 **GitHub 反馈包（≤20 MiB）** 导出；正式发布版会自动使用维护者公钥加密内层脱敏日志，可直接作为 Issue 附件上传。

## License & 免责声明

专有软件，保留一切权利，不公开源代码。详见 [`LICENSE`](LICENSE) 与 [`EULA.md`](EULA.md)；第三方开源组件声明见 [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt)。

nSIM 为独立开发的第三方软件，与任何模组、芯片或电信运营商均无官方关联；请遵守所在地法律法规与运营商条款，请勿将本软件作为紧急通信的唯一手段。
