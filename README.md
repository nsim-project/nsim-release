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

> **Binary distribution repository** for official builds, container packaging, deployment templates and issue tracking. nSIM is proprietary. After each release, GitHub Actions verifies the binaries against `SHA256SUMS` before building and publishing the GHCR images.

**v0.0.6** adds multi-track 4G/5G cellular registration, mobile data, and VoLTE stability monitoring with software-update/rollback outage attribution, hardens GSMA TS.43 ODSA (on-demand carrier-config verification, SIM-swap isolation, ODSA-only Apple/iOS → `galaxys24ultra` Android fallback, `terminal_id`-scoped token caching with identity-change invalidation and single EAP-AKA retry, `text/vnd.wap.connectivity-xml`/OMA JSON decoding, and redacted `Warn` diagnostics), aligns global terminal-identity SIM cache invalidation with active-session reconnect notices, fixes Windows WASAPI USB audio probing and composite parent correlation (`PKEY_Device_InstanceId`, live-verified on Windows 11 ARM64 with Quectel EC25 `MI_05`), upgrades the IMS stack to `imsue v0.5.2`, removes the `< 95%` deregister-rate auto-install block, and hardens daily-release selection, stale staged cleanup, and draft-first publishing. Read [Upgrading from v0.0.5](#upgrading-from-v005) and the [release notes](https://docs.nsim.cc/en/reference/release-notes/) before upgrading.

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
  <td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-diagnostics.webp"><img src="docs/screenshots/pc-diagnostics.webp" alt="Diagnostics" width="100%" /></a><br /><sub>Flight Records &amp; Diagnostics</sub></td>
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
| **Modems & SIM readers** | Manage USB and PCIe MHI hot-plug for Qualcomm 4G/5G modems (Quectel EC20/EC25/EG25/EM20/RM5xx and others) over AT, QMI or MBIM. Use native USB CCID or exclusive PC/SC access, staged recovery and `./nsim probe`, a read-only hardware probe with redacted output. |
| **[Terminal identity](https://docs.nsim.cc/guides/devices/terminal-identity/)** | Choose from 34 Apple, Samsung and Google profiles. The default is iPhone 18 Pro Max. Each modem or reader can override the profile or use your own Luhn-valid 15-digit fallback IMEI. SIP User-Agent selection follows the brand. Existing sessions pick up changes on reconnect. See [hardware support](https://docs.nsim.cc/reference/supported-modems/) for tested devices. |
| **Per-SIM proxies** | Pin inbound SOCKS5 and HTTP proxies to a modem interface with `SO_BINDTODEVICE`. DNS queries use the same interface. Set billing-cycle quotas and alerts. Configure VoWiFi egress separately. Rotate IPs manually or on a schedule. Active traffic can delay automatic redial. Rotation succeeds only after the public address changes within the same IP family. |
| **SMS, MMS & notifications** | Route SMS over VoWiFi, host-side VoLTE or cellular service as available. Filter unread threads, search message text, use MMS with multiple character sets, multi-step USSD, caller ID and spam blocking. Forward by rule across 12 channels: Telegram, Feishu, QQ, WeCom AI Bot, DingTalk, Discord, Slack, webhooks, Bark, email, PushPlus and Web Push. |
| **[SMS translation](https://docs.nsim.cc/guides/sms/translate-sms/)** | Translate or retranslate one message, or translate new incoming SMS automatically. Notifications can carry the original, Chinese, English or both original and translation. Failures and timeouts fall back to the original. **Translation sends message text to the configured AI service and may incur charges.** Translated notifications can trigger this even when automatic inbox translation is off. |
| **VoWiFi, VoLTE & calling** | Host-side IMS (VoWiFi tunnels and QMAP VoLTE), XCAP/Ut supplementary services, WebRTC browser calls, USB audio and a SIP gateway. Check registration and dialing restrictions per SIM. Optional recording, live AI transcription and caption translation. Recordings and voicemail play one at a time. Hold, resume and keypad tones follow the current SIP negotiation. |
| **eSIM & automation** | Download via QR or activation code, discover profiles via SM-DS, switch, rename, delete and manage notifications. STK and SIM OTA are also supported. Check the active profile if a switch is inconclusive. Trigger tasks by cron, interval, incoming SMS or device events. Retries within the same cycle preserve progress. An alert warns you if the original profile could not be restored. |
| **[SIM activity schedules](https://docs.nsim.cc/reference/automation/)** | Defer fixed-interval tasks based on a successful outgoing SMS or a connected outbound call. Reset the timer manually or from another task. Activity does not guarantee a charge or renewal. Required top-ups still apply. |
| **Privacy & permissions** | Telemetry is off by default. One administrator, 19 selectable fine-grained API key scopes plus full `admin` access (20 scopes in total). `system:update` and `system:write` are independent. `sms:write` allows external translation and `device:read` can expose the effective IMEI. AES-256-GCM protects stored credentials. Backups use `age` encryption. |

---

## Quick Start

> These commands are for a fresh installation. To keep your existing configuration, follow the [upgrade steps](#upgrading-from-v005). Disable `ModemManager` or exclude your modem on Linux to prevent port conflicts. Run `./nsim probe` to check the Linux host's drivers and devices.

### Option 1: Docker Compose (Recommended on Linux)

Place [`docker-compose.yml`](deploy/docker/docker-compose.yml) and [`config.example.yaml`](config/config.example.yaml) in an empty directory. Persist the **entire `/app/data` directory** on local storage. Mounting only the database leaves out `data/secrets/master.key`, which decrypts stored credentials. NFS and SMB are unsupported.

Compose defaults to `ghcr.io/nsim-project/nsim:latest`. To pin a version, set `NSIM_IMAGE=ghcr.io/nsim-project/nsim:0.0.6` in the Compose directory's `.env` file before starting. Image tags omit the `v`. Wait for the image build for your platform to finish.

```bash
mkdir -p config data logs
cp config.example.yaml config/config.yaml && chmod 600 config/config.yaml
docker compose up -d
curl -fsS http://127.0.0.1:6746/ready
```

### Option 2: Pre-built Static Binary (Linux `systemd`)

Download the matching binary, companion files and `SHA256SUMS` from the same [GitHub release](https://github.com/nsim-project/nsim-release/releases). Put them in one directory and verify the files first.

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

Check that the line for **your binary** says `OK` before installing. This example uses amd64. Substitute the filename for your architecture.

```bash
sudo install -d -m 0755 /opt/nsim
sudo install -d -m 0700 /opt/nsim/config /opt/nsim/data /opt/nsim/logs
sudo install -m 0755 nsim_v0.0.6_linux_amd64 /opt/nsim/nsim
sudo install -m 0600 config.example.yaml /opt/nsim/config/config.yaml
sudo install -m 0644 nsim.service /etc/systemd/system/nsim.service
sudo systemctl daemon-reload && sudo systemctl enable --now nsim
curl -fsS http://127.0.0.1:6746/ready
```

### Option 3: Windows Desktop Tray / Windows Service

Download `nsim_v0.0.6_windows_<arch>.exe` (`amd64`, `arm64`, or `386`; pure Go single binary with no console window) and `SHA256SUMS` from [GitHub Releases](https://github.com/nsim-project/nsim-release/releases), and verify the SHA-256 hash. Place it in the user-private folder **`%LOCALAPPDATA%\nSIM\nsim.exe`** and double-click to start:

- Runs in the Windows system tray and automatically opens `http://127.0.0.1:6746` for initial setup.
- Right-click the tray icon to open the Web UI, toggle start-on-login or automatic updates, check for updates, open data/log folders, or exit.
- See the [Windows Installation Guide](https://docs.nsim.cc/en/guides/deploy/install-windows/) for NTFS ACL rules and Windows Service (SCM) deployment.

Wait until `/ready` reports `status=ok`, then open `http://<host>:6746` to complete setup. See the [HTTPS reverse proxy guide](https://docs.nsim.cc/en/guides/deploy/https-reverse-proxy/) for browser calling, Web Push and QR scanning.

## Upgrading from v0.0.5

**Managed Linux binary (`systemd`/`procd`) and Windows installations on v0.0.5, v0.0.4, or v0.0.3 support verified in-app updates directly to v0.0.6** (retaining a built-in rollback point for at most 7 days after healthy commit; the next update may replace it earlier). Installations still on v0.0.2 or v0.0.1 must upgrade manually once. **Manual binary or container image upgrades do not create a built-in rollback point.**

1. Record the current binary or image version, export an [encrypted backup](https://docs.nsim.cc/en/guides/deploy/backup-restore/) while running, and check free disk space. Wait for active calls, messaging, proxy transfers and SIM switches to finish; for an offline copy, stop the service first before copying `config` and all of `data` (including `data/secrets/master.key`)—do not copy SQLite files while nSIM is running.
2. On v0.0.5 / v0.0.4 / v0.0.3 supervised hosts, check and install from **Settings → About → Software Update** (or wait for idle auto-install if enabled). For manual binary or Docker upgrades, verify `nsim_v0.0.6_*` against `SHA256SUMS` before replacing your actual executable (exit the Windows tray app or stop the service first), or pin `ghcr.io/nsim-project/nsim:0.0.6` and run `docker compose pull && docker compose up -d`. Existing `config.yaml` and `EULA.md` remain fully compatible with v0.0.5 (if jumping across older versions, review the intermediate upgrade notes as well).
3. **Database migration and rollback data risk.** Data format generation remains **`1`**. **`v0.0.5 → v0.0.6` migrates database schema `84 → 85`** (adding only `connectivity_continuity_segments` and its constraints/indexes; `83 → 85` from v0.0.4, `78 → 85` from v0.0.3/v0.0.2, `75 → 85` from v0.0.1). v0.0.5 and earlier cannot open the migrated database: downgrading requires restoring both the previous binary/image and a pre-upgrade DB snapshot, and post-upgrade SMS/call records are not automatically merged back into the active database.
4. **Windows verification boundary and deregister gate removal.** Cold boot, `nsim probe`, and Quectel EC25 `MI_05` USB audio probing (`PKEY_Device_InstanceId`) are live-verified on Windows 11 ARM64; because Quectel EC25 lacks Windows ARM64 AT/NDIS drivers, physical Windows x64 cellular WWAN/MBIM runtime, mobile-data completion safeguards, and the v0.0.5 roaming guard remain verified via three-architecture cross-builds and offline simulation tests. Starting with v0.0.6, the `< 95%` deregister-rate auto-install block is removed and stale persisted block notices are cleared automatically on startup.
5. `/ready` may return 503 during startup and 200 with `maintenance` during handoff. Wait for `status=ok`, then verify version (`v0.0.6`), master key, 4G/VoLTE/VoWiFi stability views and active devices.

See the [upgrade and rollback guide](https://docs.nsim.cc/en/guides/deploy/upgrade/) and [release notes](https://docs.nsim.cc/en/reference/release-notes/).

---

## Supported Platforms

Pre-built static binaries cover eight Linux architectures and three Windows architectures; container images cover seven Linux architectures. Check release assets and published images for availability.

| Tier | Platform & Architectures | Container Image (`ghcr.io/nsim-project/nsim`) | Notes |
| --- | --- | --- | --- |
| **Tier-1 (Primary)** | Linux `amd64`, `arm64` | Supported | Primary production targets |
| **Tier-1 (Windows Desktop / Service)** | Windows `amd64`, `arm64`, `386` | Not built | Pure Go no-console static binary (UPX skipped) with native system tray and SCM service support; `386` is Tier-2 experimental and disables Feishu; host-side VoLTE is Linux-only (Windows preserves native modem IMS/VoLTE) |
| **Tier-2 (Experimental)** | Linux `armv7`, `armv6`, `386`, `riscv64`, `ppc64le` | Supported | Cross-compiled & smoke-tested; 32-bit disables Feishu; the pure Go Linux UAPI implementation uses architecture-specific ioctl codes and fixes the `ppc64le` ABI. Native ALSA calls await hardware verification |
| **Tier-2 (Binary Only)** | Linux `loong64` | Not built | Uncompressed static binary only (pinned Alpine base lacks `loong64`) |

---

## Security & Support

- **Security Vulnerabilities**: Do not disclose security issues in public issues. Report privately via [GitHub Private Vulnerability Reporting](https://github.com/nsim-project/nsim-release/security/advisories/new) (see [`SECURITY.md`](SECURITY.md)).
- **Bug reports**. Under **Settings → Feedback & Logs**, choose **GitHub Encrypted**. The UI displays 20 MB. The enforced limit is 20 MiB. Confirm that the bundle was redacted locally and the inner archive was encrypted before attaching it to a [GitHub issue](https://github.com/nsim-project/nsim-release/issues/new/choose). Keep **Local Plaintext** exports, raw flight records, configuration, keys and rollback snapshots private.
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
| [`deploy/udev/60-nsim-modem-autosuspend.rules`](deploy/udev/60-nsim-modem-autosuspend.rules) | Optional host `udev` rules disable USB autosuspend for matching modems and standard CCID readers. The reader rule excludes vendor-specific interface classes. |
| [`Dockerfile.release`](Dockerfile.release) & [`tools/pcsc-runtime/`](tools/pcsc-runtime/build.sh) | Multi-arch container image definition and open-source PC/SC runtime build scripts |
| [`.github/workflows/publish-image.yml`](.github/workflows/publish-image.yml) | Automated GHCR multi-arch build workflow triggered on release publication |
| [`SECURITY.md`](SECURITY.md) | Security disclosure policy and diagnostic bundle privacy model |
| [`EULA.md`](EULA.md) / [`LICENSE`](LICENSE) / [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) | Software license terms and third-party open-source attributions |

---

## License & Disclaimer

nSIM is proprietary software provided **free of charge** for personal, household, and internal organizational use (including commercial internal use), without source code redistribution or hosted/resold service rights. See [`LICENSE`](LICENSE) and [`EULA.md`](EULA.md) for the complete bilingual terms, and [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) for third-party open-source notices.

nSIM is an independent project and is not affiliated with or endorsed by Quectel, Qualcomm, or any telecom carrier. Users are responsible for complying with local laws and carrier terms. Do not rely on nSIM as the sole means of emergency communication.
