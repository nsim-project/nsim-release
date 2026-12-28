<div align="center">
  <a href="https://docs.nsim.cc/en/"><img src="docs/assets/logo.svg" alt="nSIM" width="88" height="88" /></a>
  <h1>nSIM</h1>
  <p><strong>Connect 4G/5G modems and USB SIM readers to your own host. Manage SMS/MMS, VoWiFi and VoLTE calls, eSIM profiles, per-SIM proxies and automation in one lightweight binary.</strong></p>
  <p>
    <a href="https://github.com/nsim-project/nsim-release/releases/latest"><img src="https://img.shields.io/github/v/release/nsim-project/nsim-release?style=flat-square&amp;logo=github&amp;label=release&amp;color=0058c8" alt="Latest Release" /></a>
    <a href="https://github.com/orgs/nsim-project/packages/container/package/nsim"><img src="https://img.shields.io/badge/ghcr.io-nsim--project%2Fnsim-2496ED?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="GHCR Image" /></a>
    <a href="https://github.com/nsim-project/nsim-release/actions/workflows/publish-image.yml"><img src="https://img.shields.io/github/actions/workflow/status/nsim-project/nsim-release/publish-image.yml?style=flat-square&amp;label=image%20build" alt="Image Build" /></a>
    <a href="https://preview.nsim.cc"><img src="https://img.shields.io/badge/demo-preview.nsim.cc-0ea5e9?style=flat-square" alt="Live Demo" /></a>
    <a href="https://docs.nsim.cc/en/"><img src="https://img.shields.io/badge/docs-nSIM-0058c8?style=flat-square" alt="Documentation" /></a>
    <a href="EULA.md"><img src="https://img.shields.io/badge/license-Freeware%20EULA-555555?style=flat-square" alt="License" /></a>
  </p>
  <p><a href="https://preview.nsim.cc">Live demo</a> · <a href="https://docs.nsim.cc/en/">Docs</a> · <a href="https://github.com/nsim-project/nsim-release/releases">Downloads</a> · <a href="https://github.com/nsim-project/nsim-release/issues/new/choose">Report an issue</a> · <a href="https://t.me/nSIMGroup">Telegram group</a> · <a href="https://t.me/nSIMcc">Announcements</a></p>
  <p><strong>English</strong> | <a href="README.zh-CN.md">简体中文</a></p>
</div>

<p align="center">
  <a href="https://preview.nsim.cc">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/pc-devices-dark.webp" />
      <source media="(prefers-color-scheme: light)" srcset="docs/screenshots/pc-devices.webp" />
      <img alt="nSIM Device Dashboard &amp; Live Traffic" src="docs/screenshots/pc-devices.webp" width="92%" />
    </picture>
  </a>
</p>

The built-in Web UI works on desktop and mobile, with Chinese and English, light and dark themes, and PWA installation. SQLite runs locally with no separate database server. The demo simulates devices in your browser.

> This is the **official binary and container release repository** for nSIM, proprietary software free for personal, household and internal organizational use. GitHub Actions checks the binaries against `SHA256SUMS` before building multi-architecture images for GHCR.
> See the [release notes](https://docs.nsim.cc/en/reference/release-notes/) and [upgrade guide](https://docs.nsim.cc/en/guides/deploy/upgrade/).

<details>
<summary><strong>More screenshots · Voice dialer, VoWiFi diagnostics, messages, call transcripts, proxies, automation and mobile views</strong></summary>

**Desktop**

<table>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-voice.webp"><img src="docs/screenshots/pc-voice.webp" alt="Voice &amp; Dialer" width="100%"></a><br><sub>Voice &amp; Dialer</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-vowifi-diag.webp"><img src="docs/screenshots/pc-vowifi-diag.webp" alt="VoWiFi 5-Step Diagnostics" width="100%"></a><br><sub>VoWiFi 5-Step Diagnostics</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-sms.webp"><img src="docs/screenshots/pc-sms.webp" alt="SMS, MMS &amp; Conversations" width="100%"></a><br><sub>SMS, MMS &amp; Conversations</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-voice-records.webp"><img src="docs/screenshots/pc-voice-records.webp" alt="Call Records, Audio &amp; Transcript" width="100%"></a><br><sub>Call Records, Audio &amp; Transcript</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-proxy-inbound.webp"><img src="docs/screenshots/pc-proxy-inbound.webp" alt="Per-SIM Inbound Proxies" width="100%"></a><br><sub>Per-SIM Inbound Proxies</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-proxy-egress.webp"><img src="docs/screenshots/pc-proxy-egress.webp" alt="VoWiFi Egress Routing" width="100%"></a><br><sub>VoWiFi Egress Routing</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-automation.webp"><img src="docs/screenshots/pc-automation.webp" alt="Keep-Alive &amp; Automation" width="100%"></a><br><sub>Keep-Alive &amp; Automation</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/pc-notify-rules.webp"><img src="docs/screenshots/pc-notify-rules.webp" alt="Multi-Channel Routing Rules" width="100%"></a><br><sub>Multi-Channel Routing Rules</sub></td>
</tr>
</table>

**Mobile**

<table>
<tr>
<td width="25%" align="center" valign="top"><a href="docs/screenshots/mobile-devices.webp"><img src="docs/screenshots/mobile-devices.webp" alt="Mobile Devices" width="100%"></a><br><sub>Mobile Devices</sub></td>
<td width="25%" align="center" valign="top"><a href="docs/screenshots/mobile-incoming-call.webp"><img src="docs/screenshots/mobile-incoming-call.webp" alt="Incoming Browser Call" width="100%"></a><br><sub>Incoming Browser Call</sub></td>
<td width="25%" align="center" valign="top"><a href="docs/screenshots/mobile-sms-thread-dark.webp"><img src="docs/screenshots/mobile-sms-thread-dark.webp" alt="Mobile SMS Thread (Dark)" width="100%"></a><br><sub>Mobile SMS Thread (Dark)</sub></td>
<td width="25%" align="center" valign="top"><a href="docs/screenshots/mobile-esim.webp"><img src="docs/screenshots/mobile-esim.webp" alt="Mobile eSIM Profiles" width="100%"></a><br><sub>Mobile eSIM Profiles</sub></td>
</tr>
</table>

<p align="center"><sub><em>All screenshots use synthetic data from a local offline demo. They do not demonstrate live carrier connectivity.</em></sub></p>

</details>

## Choose your hardware

A reader may be enough to manage eSIM profiles or make VoWiFi calls over an existing network. For cellular data or host-side VoLTE, choose a modem with the required interfaces.

| Connection | SIM / eSIM | VoWiFi | Cellular data proxy | Host-side VoLTE | Modem voice |
| --- | --- | --- | --- | --- | --- |
| Exclusive PC/SC or direct USB CCID reader | SIM access, eUICC management | Requires SIM authentication | No | No | No |
| AT-only modem | eSIM requires APDU access | Depends on SIM access | Usually binds to an existing ECM / RNDIS or similar interface | No | Requires ATD and audio |
| Generic MBIM, including PCIe MHI | eSIM requires UICC access | Requires UICC or authentication services | Managed data session | No generic support | Requires an AT sidecar and audio |
| Qualcomm QMI + QMAP | UIM access | With SIM authentication | Managed data session | Requires a separate IMS PDN | QMI VOICE or ATD with UAC |

The Quectel EC20 has been tested on hardware. For the EC25, EG25 and other models, check [modems and firmware](https://docs.nsim.cc/en/reference/supported-modems/) and [platform limits](https://docs.nsim.cc/en/reference/platform-support/). eSIM requires an eUICC. IMS services depend on carrier provisioning. **On generic MBIM, enabling VoWiFi leaves the cellular radio on. Roaming charges may apply.**

`./nsim probe` is passive and read-only by default. Review its redacted output before sharing. AT, QMI and MBIM are peer control planes. Switching at runtime on supported devices may briefly interrupt service. QMI uses upstream `wwan-go`. Linux kernel mode still prefers `qmi-proxy`. Userspace USB QMI/QMAP runs independently of it. Cross-platform VoLTE over userspace QMAP is experimental.

## What you can do

### Monitor multiple SIMs

On desktop and mobile, the device list shows each device’s status, carrier icon and carrier name. Open a device to check its live traffic and VoWiFi Stability. Choose which devices to manage or ignore. nSIM rediscovers USB devices after hot-plugging and recovers connections in stages. The Windows WinUSB wizard binds individual interfaces to preserve audio and system mobile broadband.

### Send messages and route notifications

- SMS can automatically select VoWiFi → host-side VoLTE → cellular. Search conversations, handle MMS in multiple character sets, run multi-step USSD sessions, look up numbers locally and review blocked messages.
- Route **10 event categories** across [12 notification channels](https://docs.nsim.cc/en/reference/notification-channels/) with rule-based SMS forwarding and persistent retries. **Telegram, Feishu, QQ, WeCom Intelligent Bot, DingTalk, Discord and Slack** accept interactive commands (Feishu is disabled on 32-bit builds). Webhook, Bark, Email, PushPlus and Web Push are one-way.

### Call from a browser or SIP client

- The built-in host-side IMS stack handles VoWiFi SWu tunnels, host-side VoLTE and XCAP/Ut supplementary services. **Five-step VoWiFi diagnostics** infer progress from runtime state without active scans. The panel follows ePDG DNS → Fake-IP → UDP 500/4500 → IKEv2 EAP-AKA → IPsec/SIP.
- Browser calls use WebRTC with G.722 / G.711 and DTMF. IMS supports AMR-WB / AMR / G.711. The external `evs-codec` is off by default and downloads on demand after you accept the patent terms. Native modem calls can use ALSA / WASAPI / CoreAudio.
- The built-in SIP gateway is off by default and supports Linphone. Use `NSIM_SIPGW_PBX_CONFIG` for optional PBX trunks, push wake-up and a local answering machine. Global and per-device [terminal identities](https://docs.nsim.cc/en/guides/devices/terminal-identity/) identify the client in signaling only and imply no hardware compatibility.
- Optional features include call recording, live AI transcription, translated captions, [AI SMS translation](https://docs.nsim.cc/en/guides/sms/translate-sms/) and translated notifications. **AI features send relevant audio, transcripts or message text to your configured AI provider and may incur charges.**

### Separate per-SIM proxies from VoWiFi routing

- **Inbound SOCKS5 / HTTP** proxies bind to the selected SIM via `SO_BINDTODEVICE` on Linux, `IP_UNICAST_IF` / `IPV6_UNICAST_IF` on Windows or `cellstack` in userspace. `bounddns` sends DNS queries through the same SIM.
- Set billing-cycle data quotas and alerts. Manual or scheduled IP changes reconnect the modem and interrupt all existing connections on that device. Success requires a different public IP in the same address family.
- **VoWiFi egress** follows independent rules in order of precedence, SIM > country > default. Plain SOCKS5 nodes with UDP support connect directly. Other supported nodes use `sing-box`, downloaded on demand.

### Manage eSIMs and schedule keep-alive tasks

Use the local LPA to download profiles by QR or activation code, discover pending downloads via SM-DS, and enable, disable, rename or delete profiles. STK and SIM OTA are also supported.

[Automation](https://docs.nsim.cc/en/reference/automation/) has five triggers — manual, Cron, fixed interval, inbound SMS and device events. Combine SMS, waiting for replies, USSD, calls, IP changes, profile switching and timer resets. A successful outgoing SMS or connected outbound call can postpone the next fixed-interval task. This does not guarantee a charge or service renewal.

> **Experimental features** · MMTEL extensions, RTT, VoWiFi video and RCS are off by default. VVM requires explicit activation or a query. These features lack full live-network validation. Only some GSMA TS.43 ODSA eligibility checks have been verified on live networks. Neither pSIM-to-eSIM conversion nor cross-device transfer has been verified end to end with a carrier.

### Integrate via API and MCP

The single administrator can enable two-factor authentication. [20 API key scopes](https://docs.nsim.cc/en/reference/api-scopes/) include 19 granular scopes plus `admin`. `system:update` is independent of `system:write`. The API supports `X-NSIM-Confirm` for dangerous actions, `Idempotency-Key` and audit logs.

Connect to the built-in MCP endpoint over Streamable HTTP (`POST /api/mcp`). See `/llms.txt` on your instance for setup instructions. MCP accepts API keys only. All six permission profiles are subject to key scopes and device allowlists.

## Quick start

> **For new installations only.** Before upgrading, [export an encrypted backup](https://docs.nsim.cc/en/guides/deploy/backup-restore/) and read the [upgrade and rollback guide](https://docs.nsim.cc/en/guides/deploy/upgrade/) and [release notes](https://docs.nsim.cc/en/reference/release-notes/). On Linux, disable ModemManager or exclude the target modem.

### Docker Compose (recommended on Linux)

Get [docker-compose.yml](deploy/docker/docker-compose.yml) and [config.example.yaml](config/config.example.yaml) from the [same release](https://github.com/nsim-project/nsim-release/releases), check them against `SHA256SUMS` and place them in an empty directory. Pin `NSIM_IMAGE=ghcr.io/nsim-project/nsim:<version>` in `.env`. Replace `<version>` with the numeric version, without the `v` prefix.

```sh
mkdir -p config data logs
cp config.example.yaml config/config.yaml && chmod 600 config/config.yaml
docker compose up -d
curl -fsS --retry 10 --retry-connrefused --retry-delay 2 http://127.0.0.1:6746/ready
```

The [Compose example](https://docs.nsim.cc/en/guides/deploy/install-docker/) uses host networking for interface binding and mounts all of `/dev` to discover new nodes after hot-plugging. **Persist the entire `/app/data` directory on local storage.** Saving just the database loses `data/secrets/master.key` and makes encrypted credentials unreadable. NFS and SMB are unsupported.

### Native installation

Download the binary for your architecture from [Releases](https://github.com/nsim-project/nsim-release/releases) and verify it against the matching `SHA256SUMS`. Binary filenames include the `v` prefix, as in `nsim_v<version>_linux_amd64`.

| Platform | Launch |
| --- | --- |
| [Linux](https://docs.nsim.cc/en/guides/deploy/install-binary/) | Rename the binary to `nsim` and follow the guide to configure the [systemd service](deploy/systemd/nsim.service). |
| [Windows](https://docs.nsim.cc/en/guides/deploy/install-windows/) | Save as `%LOCALAPPDATA%\nSIM\nsim.exe` and double-click for tray mode, or register an SCM service. |
| [macOS](https://docs.nsim.cc/en/guides/deploy/try-on-mac/) | Launch the standalone binary to access nSIM from the menu bar. Current macOS releases are **not yet signed or notarized**. If you need Linux drivers, use OrbStack to pass USB devices through to a Linux container. |

Wait for [`/ready`](http://127.0.0.1:6746/ready) to report `status=ok`. Open [http://127.0.0.1:6746](http://127.0.0.1:6746) to accept the EULA and set the administrator password. Use an [HTTPS reverse proxy](https://docs.nsim.cc/en/guides/deploy/https-reverse-proxy/) for remote microphone, camera scanning and Web Push access. Avoid exposing the management port directly to the internet.

**Future upgrades** · Managed native installations support in-app updates with two layers of Ed25519 verification, an offline rehearsal and an external watchdog that rolls back a failed 120-second trial. In-place replacement is disabled for macOS `.app` bundles. Upgrade containers by replacing the image. Manual binary and image replacements create no built-in rollback point.

## Supported platforms

There are 13 native build targets. The multi-architecture GHCR image covers seven Linux targets. Hardware testing varies by configuration.

| Platform | Native architectures | GHCR | Notes |
| --- | --- | --- | --- |
| Linux Tier-1 | `amd64`, `arm64` | Both | Primary targets. `arm64` skips UPX |
| Linux Tier-2 | `armv7`, `armv6`, `386`, `riscv64`, `ppc64le`, `loong64` | First five | `loong64` is an uncompressed binary with build-only validation. Feishu is disabled on the first three |
| Windows | Tier-1 `amd64`, `arm64` and Tier-2 `386` | None | Single pure Go executable, no console window or UPX. `386` is experimental and disables Feishu |
| macOS 13+ | Apple Silicon (`arm64`), Intel (`amd64`) | None | Hardware tests with a Quectel EC20 verified userspace USB QMI/QMAP via IOKit, active probing and CoreAudio device matching. PC/SC was also verified with a physical card reader. |

## Security, privacy and support

- **Data protection** · Sensitive database columns use AES-256-GCM. Backups support `age` encryption. nSIM retrieves carrier settings and icons by PLMN from `carrier.nsim.cc` on demand, verifying the Ed25519-signed manifest and file hashes. These requests exclude IMSI, ICCID, GID and SPN.
- **Troubleshooting** · The flight recorder captures incident context. In **Settings › Feedback & Logs**, select **GitHub Encrypted** to export a bundle (20 MiB limit) redacted locally and encrypted with `age`. Review it before attaching it to an [issue](https://github.com/nsim-project/nsim-release/issues/new/choose). Never upload plaintext inspection bundles, raw captures, configuration, master keys or rollback snapshots.
- **Vulnerabilities** · Follow [SECURITY.md](SECURITY.md) and [report privately](https://github.com/nsim-project/nsim-release/security/advisories/new).

## Release repository files

| Files | Purpose |
| --- | --- |
| [config/config.example.yaml](config/config.example.yaml) and [deploy/](deploy/) | Sample configuration, Compose, systemd, log rotation and udev rules |
| [Dockerfile.release](Dockerfile.release) and [tools/pcsc-runtime/](tools/pcsc-runtime/) | Package release binaries and build the open-source PC/SC runtime |
| [.github/workflows/publish-image.yml](.github/workflows/publish-image.yml) | Verify release files and publish multi-architecture images |

## License and disclaimer

nSIM is proprietary, closed-source software. Personal, household and internal organizational use is free, including internal commercial use. Redistribution is prohibited. Hosting or operating the service for others requires written permission. See [LICENSE](LICENSE), the [EULA](EULA.md) and [third-party notices](THIRD_PARTY_NOTICES.txt).

nSIM is an independent project with no official affiliation to modem vendors or carriers. The software is provided as is. **Emergency calls are not guaranteed. Keep another means of emergency communication available.** You are responsible for local laws, carrier terms, recording consent and all network and third-party service charges.
