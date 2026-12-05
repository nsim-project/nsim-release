<div align="center">
  <a href="https://docs.nsim.cc">
    <img src="docs/assets/logo.svg" alt="nSIM Logo" width="88" height="88" />
  </a>

  <h1>nSIM</h1>

  <p>
    <strong>Self-hosted cellular modem, USB SIM reader, VoWiFi/VoLTE IMS, eSIM, and per-SIM proxy platform.</strong>
  </p>

  <p>
    <a href="https://github.com/nsim-project/nsim-release/releases/latest"><img src="https://img.shields.io/github/v/release/nsim-project/nsim-release?style=flat-square&logo=github&label=release&color=0058c8" alt="Latest Release" /></a>
    <a href="https://github.com/orgs/nsim-project/packages/container/package/nsim"><img src="https://img.shields.io/badge/ghcr.io-nsim--project%2Fnsim-2496ED?style=flat-square&logo=docker&logoColor=white" alt="GHCR Image" /></a>
    <a href="https://github.com/nsim-project/nsim-release/actions/workflows/publish-image.yml"><img src="https://img.shields.io/github/actions/workflow/status/nsim-project/nsim-release/publish-image.yml?style=flat-square&label=image%20build" alt="Image Build" /></a>
    <a href="https://preview.nsim.cc"><img src="https://img.shields.io/badge/demo-preview.nsim.cc-0ea5e9?style=flat-square" alt="Live Demo" /></a>
    <a href="https://docs.nsim.cc"><img src="https://img.shields.io/badge/docs-docs.nsim.cc-0058c8?style=flat-square" alt="Documentation" /></a>
    <a href="https://t.me/nSIMGroup"><img src="https://img.shields.io/badge/telegram-community-26A5E4?style=flat-square&logo=telegram&logoColor=white" alt="Telegram Community" /></a>
    <a href="EULA.md"><img src="https://img.shields.io/badge/license-Freeware%20EULA-555555?style=flat-square" alt="License" /></a>
  </p>

  <p>
    <a href="https://preview.nsim.cc">Live Demo</a> ·
    <a href="https://docs.nsim.cc">Documentation</a> ·
    <a href="https://github.com/nsim-project/nsim-release/releases">Releases</a> ·
    <a href="https://github.com/nsim-project/nsim-release/issues/new/choose">Issues</a> ·
    <a href="https://t.me/nSIMcc">Announcements</a>
  </p>

  <p>
    <strong>English</strong> | <a href="README.zh-CN.md">简体中文</a>
  </p>
</div>

<br />

<p align="center">
  <a href="https://preview.nsim.cc">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/pc-dashboard-dark.webp" />
      <source media="(prefers-color-scheme: light)" srcset="docs/screenshots/pc-dashboard.webp" />
      <img alt="nSIM Dashboard" src="docs/screenshots/pc-dashboard.webp" width="92%" />
    </picture>
  </a>
</p>

---

**nSIM** consolidates multi-modem hardware orchestration, USB CCID/PC-SC smart card readers, per-SIM SOCKS5/HTTP outbound proxies, SMS/MMS/USSD messaging, host-side VoWiFi & VoLTE IMS calling, eSIM lifecycle management, and scheduled automation into a **single statically linked binary** with an embedded responsive Web UI.

> **Binary Distribution Repository**: This repository hosts official pre-built binaries, multi-arch container packaging, configuration templates, and the public issue tracker. Source code is proprietary; container images on GHCR are built transparently by GitHub Actions directly from the checksum-verified release binaries.

<details>
<summary><strong>Screenshots — Desktop, Mobile & Dark Mode</strong></summary>
<br />

**Desktop**
<table>
<tr>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-devices.webp"><img src="docs/screenshots/pc-devices.webp" alt="Devices" width="100%" /></a><br /><sub>Devices & Hardware</sub></td>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-sms.webp"><img src="docs/screenshots/pc-sms.webp" alt="SMS Threads" width="100%" /></a><br /><sub>SMS & Conversations</sub></td>
</tr>
<tr>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-voice.webp"><img src="docs/screenshots/pc-voice.webp" alt="Voice & Dialer" width="100%" /></a><br /><sub>Voice & WebRTC Softphone</sub></td>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-proxy.webp"><img src="docs/screenshots/pc-proxy.webp" alt="Proxy Pool" width="100%" /></a><br /><sub>Per-SIM Proxy & Egress</sub></td>
</tr>
<tr>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-settings.webp"><img src="docs/screenshots/pc-settings.webp" alt="Settings" width="100%" /></a><br /><sub>System Settings</sub></td>
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-diagnostics.webp"><img src="docs/screenshots/pc-diagnostics.webp" alt="Diagnostics" width="100%" /></a><br /><sub>Flight Recorder & Diagnostics</sub></td>
</tr>
</table>

**Mobile & Dark Mode**
<table>
<tr>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-dashboard.webp"><img src="docs/screenshots/mobile-dashboard.webp" alt="Mobile Dashboard" width="100%" /></a><br /><sub>Dashboard</sub></td>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-incoming-call.webp"><img src="docs/screenshots/mobile-incoming-call.webp" alt="Incoming VoWiFi Call" width="100%" /></a><br /><sub>Incoming VoWiFi Call</sub></td>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-sms-thread-dark.webp"><img src="docs/screenshots/mobile-sms-thread-dark.webp" alt="Mobile SMS Dark Mode" width="100%" /></a><br /><sub>SMS Thread (Dark)</sub></td>
</tr>
<tr>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-devices.webp"><img src="docs/screenshots/mobile-devices.webp" alt="Mobile Devices" width="100%" /></a><br /><sub>Devices</sub></td>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-voice.webp"><img src="docs/screenshots/mobile-voice.webp" alt="Mobile Voice" width="100%" /></a><br /><sub>Dialer</sub></td>
  <td width="33%" align="center" valign="top"><a href="docs/screenshots/mobile-proxy.webp"><img src="docs/screenshots/mobile-proxy.webp" alt="Mobile Proxy" width="100%" /></a><br /><sub>Proxy</sub></td>
</tr>
</table>

</details>

---

## Key Capabilities

| Area | Highlights |
| --- | --- |
| **Modems & SIM Readers** | Hot-plug USB & PCIe MHI orchestration for Qualcomm 4G/5G modems (Quectel EC20/EC25/EG25/EM20/RM5xx, etc.) over unified **AT / QMI / MBIM** backends; native **USB CCID** & exclusive **PC/SC** reader support; staged hardware self-healing and zero-privacy `./nsim probe`. |
| **Per-SIM Proxy Pool** | Dedicated SOCKS5 & HTTP inbound instances per SIM card, strictly pinned to each modem interface via `SO_BINDTODEVICE` with **carrier-bound DNS** (no host DNS leaks), billing-cycle traffic quotas, and one-click or scheduled IP rotation. |
| **SMS, MMS & Notifications** | Unified send/receive across VoWiFi → host VoLTE → cellular; MMS with CJK charsets; multi-round USSD; local yellow pages & spam blocking; forwarding rules across **Telegram, Bark, Feishu, Email, PushPlus, QQ, Webhook, and Web Push**. |
| **VoWiFi, VoLTE & Calling** | Host-side IMS stack (SWu IKEv2/IPsec + EAP-AKA/AKA', QMAP userspace VoLTE, SIP-IPsec, XCAP/Ut supplementary services); **WebRTC browser softphone** with optional call recording and real-time AI transcription/translation; native USB Audio (ALSA) calling; built-in SIP gateway (e.g., Linphone). |
| **eSIM & Automation** | Local LPA (QR/activation code download, switch, rename, delete, SM-DS discovery, notification cleanup, STK/SIM OTA); scriptable automation engine triggered by cron, intervals, inbound SMS, or device events for SIM keep-alive and operations. |
| **Privacy & Security** | Zero telemetry by default; single admin + 19 fine-grained API Key scopes; **AES-256-GCM** encryption at rest for database secrets; `age`-encrypted backups; locally redacted & maintainer-key encrypted diagnostic bundles for safe public issue reports. |

---

## Quick Start

> **Linux Host Prerequisite**: Disable or exclude `ModemManager` before starting so it does not contend for modem serial/control ports. Run `./nsim probe` to inspect hardware readiness without modifying configuration. Full deployment guides are available at <https://docs.nsim.cc>.

### Option 1: Docker Compose (Recommended)

Download [`docker-compose.yml`](deploy/docker/docker-compose.yml) and [`config.example.yaml`](config/config.example.yaml) into an empty directory:

```bash
mkdir -p config data logs
cp config.example.yaml config/config.yaml && chmod 600 config/config.yaml
docker compose up -d
curl -fsS http://127.0.0.1:7575/ready
```

Container image: `ghcr.io/nsim-project/nsim:latest` (for production, pin a specific version such as `ghcr.io/nsim-project/nsim:0.0.1`).

> **Important**: Always mount the entire `/app/data` directory onto local disk (do not bind-mount only `nsim.db`, and do not use NFS/SMB). The directory holds `data/secrets/master.key`, which decrypts credentials stored in SQLite.

### Option 2: Pre-built Static Binary (Linux `systemd`)

Download the binary for your architecture, companion files, and `SHA256SUMS` from [GitHub Releases](https://github.com/nsim-project/nsim-release/releases):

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

Open `http://<host>:7575` in your browser to complete the initial setup wizard. To use browser calling (microphone), Web Push notifications, or QR scanning, serve nSIM behind HTTPS (see [HTTPS Reverse Proxy Guide](https://docs.nsim.cc/guides/deploy/https-reverse-proxy/)).

---

## Supported Platforms

| Tier | Linux Architectures | Container Image (`ghcr.io/nsim-project/nsim`) | Notes |
| --- | --- | --- | --- |
| **Tier-1 (Primary)** | `amd64`, `arm64` | Supported | Primary production targets |
| **Tier-2 (Experimental)** | `armv7`, `armv6`, `386`, `riscv64`, `ppc64le` | Supported | Cross-compiled & smoke-tested; 32-bit omits Feishu SDK; `ppc64le` omits ALSA native audio |
| **Tier-2 (Binary Only)** | `loong64` | Not built | Uncompressed static binary only (pinned Alpine base lacks `loong64`) |

---

## Security & Support

- **Security Vulnerabilities**: Do not disclose security issues in public issues. Report privately via [GitHub Private Vulnerability Reporting](https://github.com/nsim-project/nsim-release/security/advisories/new) (see [`SECURITY.md`](SECURITY.md)).
- **Bug Reports & Diagnostics**: In nSIM, go to **Diagnostics → Diagnostic Bundle**, select **GitHub Feedback Bundle (≤20 MiB)**, and attach the downloaded archive directly to a [GitHub Issue](https://github.com/nsim-project/nsim-release/issues/new/choose). Sensitive identifiers are redacted locally and the inner archive is end-to-end encrypted with the maintainer's `age` public key.
- **Documentation & Community**:
  - User Documentation: <https://docs.nsim.cc> ([Docs Repository](https://github.com/nsim-project/nsim-docs))
  - Interactive Preview (in-browser simulation): <https://preview.nsim.cc>
  - Telegram Community: <https://t.me/nSIMGroup> · Channel: <https://t.me/nSIMcc>

---

## Repository Contents

| Path | Description |
| --- | --- |
| [`config/config.example.yaml`](config/config.example.yaml) | Complete configuration template with inline documentation |
| [`deploy/docker/docker-compose.yml`](deploy/docker/docker-compose.yml) | Production-ready Docker Compose example |
| [`deploy/systemd/nsim.service`](deploy/systemd/nsim.service) | Hardened Linux `systemd` service unit |
| [`deploy/logrotate/nsim`](deploy/logrotate/nsim) | Logrotate configuration for redirected stdout deployments |
| [`deploy/udev/60-nsim-modem-autosuspend.rules`](deploy/udev/60-nsim-modem-autosuspend.rules) | Optional host `udev` rule disabling USB autosuspend for modems |
| [`Dockerfile.release`](Dockerfile.release) & [`tools/pcsc-runtime/`](tools/pcsc-runtime/build.sh) | Multi-arch container image definition and open-source PC/SC runtime build scripts |
| [`.github/workflows/publish-image.yml`](.github/workflows/publish-image.yml) | Automated GHCR multi-arch build workflow triggered on release publication |
| [`SECURITY.md`](SECURITY.md) | Security disclosure policy and diagnostic bundle privacy model |
| [`EULA.md`](EULA.md) / [`LICENSE`](LICENSE) / [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) | Software license terms and third-party open-source attributions |

---

## License & Disclaimer

nSIM is proprietary software provided **free of charge** for personal, household, and internal organizational use (including commercial internal use), without source code redistribution or hosted/resold service rights. See [`LICENSE`](LICENSE) and [`EULA.md`](EULA.md) for the complete bilingual terms, and [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) for third-party open-source notices.

nSIM is an independent project and is not affiliated with or endorsed by Quectel, Qualcomm, or any telecom carrier. Users are responsible for complying with local laws and carrier terms. Do not rely on nSIM as the sole means of emergency communication.
