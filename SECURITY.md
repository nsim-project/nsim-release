# Security Policy / 安全策略

## Reporting a Vulnerability / 安全漏洞报告

如果您在 nSIM 中发现任何安全漏洞（包括但不限于鉴权绕过、命令注入、路径穿越、凭据或短信/身份信息意外泄漏），**请勿在公开 GitHub Issue 中披露细节**。

请通过以下私密渠道提交报告：

- **推荐**：使用本仓库的 [GitHub Private Vulnerability Reporting (Security Advisories)](https://github.com/nsim-project/nsim-release/security/advisories/new) 提交。
- 请在报告中附上受影响的版本号（`GET /api/system/info` 中的 `version`）、复现步骤以及影响范围。

我们会在收到报告后尽快确认并评估修复计划。

## Diagnostic Bundles & Privacy Model / 诊断包与隐私保护说明

nSIM 遵循「**默认零遥测、零自动上传、本地脱敏**」原则：

1. **无自动上传**：nSIM 不会主动向任何外部服务器发送日志、设备信息或崩溃报告。
2. **本地导出即脱敏**：通过 **诊断 → 诊断包** 生成压缩包时，会在本机流式完成脱敏（凭据掩码为 `***`；IMSI/IMEI/ICCID/EID/电话号码按包随机加盐化名；短信/USSD 正文与 DTMF 替换为字数占位），且不提供「附原文」导出选项。
3. **GitHub 公开反馈的端到端加密**：
   - 正式发布构建可通过 `-ldflags "-X nsim/internal/platform/diagbundle.SupportAgePublicKey=age1..."` 注入维护者的 `age` X25519 公钥。
   - 选择 **GitHub 反馈包（≤20 MiB）** 时，外层 `.zip` 仅包含零敏感信息的 `triage-summary.json`、`README.txt` 与经过维护者公钥加密的 `bundle.zip.age`，可直接作为公开 GitHub Issue 附件提交；维护者使用 `cmd/diagopen` 配合离线私钥解包排查。
   - **本机核对版（`inspect` 模式）** 以及开发构建生成的未加密 `.zip`、现场转储（`flight/*.log`）和原始信令报文，均**不应**直接上传至公开 Issue。

## Supported Versions / 支持版本

安全修复原则上针对最新发布的正式版本与 `main` 分支提供。
