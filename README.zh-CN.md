<p align="center">
  <img src="assets/kiko-icon.svg" width="76" height="76" alt="Kiko 图标" />
</p>

<h1 align="center">Kiko</h1>

<p align="center">
  面向 macOS 的本地优先原生 AI 智能体工作台。
</p>

<p align="center">
  <a href="https://kiko.ainyue.com">官网</a> ·
  <a href="https://kiko.ainyue.com/docs">使用文档</a> ·
  <a href="https://github.com/inyue946983/kiko/releases">下载安装包</a> ·
  <a href="CHANGELOG.zh-CN.md">更新日志</a> ·
  <a href="https://kiko.ainyue.com/feedback">问题反馈</a> ·
  <a href="README.md">English</a>
</p>

<p align="center">
  <img src="assets/workbench-preview.png" alt="Kiko 桌面工作台界面预览" width="100%" />
</p>

---

## 为什么选择 Kiko

不同 AI 编程智能体各有长处，但各自历史相互孤立，同时改同一个目录又容易冲突。Kiko 为本机原生智能体提供统一工作台，把**上下文、目录边界、改动审阅与批注**牢牢握在你手里：

- **并行协作不冲突**：通过隔离 Git Worktree 让多个智能体并行工作，互不覆盖。
- **中途无缝切换**：卡壳或触及限额时，带着整理好的上下文与自动交接摘要原地切换智能体，无需重头交代背景。
- **上下文精简、界面克制**：支持原位编辑 AI 回复、剔除无效轮次与压缩工具过程，低频扩展拆为可装卸插件，界面零挤动横幅干扰。

---

## 支持的原生智能体

Kiko 通过各家原生协议（流式 JSON、RPC 或 ACP）直接驱动本机已安装的智能体，复用现有本地配置与订阅账号，不代理也不劫持第三方 API Key：

- **Claude Code**（`claude`）
- **Codex**（`codex`）
- **Antigravity**（`agy`）
- **Cursor Agent**（`cursor-agent`）
- **GitHub Copilot**（`copilot`）
- **OpenCode**（`opencode`）
- **Pi**（`pi`）与 **Oh My Pi**（`omp`）
- **通用 ACP 智能体**及自定义 Provider

---

## 核心能力

- **纯原生运行**：桌面端采用 Rust GPUI，后台守护进程与 CLI 均为纯 Rust 单二进制，运行期零 Node 辅助进程；内存占用有界，闲置插件面板自动回收释放资源。
- **用户主导上下文**：支持原位编辑 AI 回复（含一步回退）、逐条排除无效轮次、按轮次控制工具过程纳入方式（摘要 / 完整 / 不纳入），以及原生热分叉与自动交接摘要。
- **阅读与代码审阅**：基于本机 LSP 与 Tree-sitter 的轻量代码导航，配合贯穿源码、Git Diff、Markdown、PDF、网页与设计画布的统一 `#N` 批注，批注可直接派发给智能体修复并关闭。
- **本地优先，按需远程协作**：内置本地 AES-256-GCM 凭据库与项目级 Agent 授权、SSH / Linux 远程守护进程管理、可选端到端加密 iOS 伴侣（`KikoBot`），以及支持自建的单二进制会话同步与评审服务。
- **可扩展的 v1 插件体系**：8 款官方插件（**草图**、**知识库**、**Office 与 PDF**、**设计**、**媒体播放器**、**SVN**、**SQLite 检查器**、**工程协同剧本**）按需装卸，也可基于 [插件 SDK](plugins-sdk/README.zh-CN.md) 开发自定义插件。

---

## 下载与安装

| 平台                                      | 下载入口                                                                                                                                                          | 说明                                                                           |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| **macOS（Apple Silicon）**                | [官网下载（国内推荐）](https://kiko.ainyue.com/download) · [GitHub Releases（海外推荐）](https://github.com/inyue946983/kiko/releases)                            | 经 Apple 公证与 Ed25519 签名的 `.dmg` / `.zip`，内置国内外双轨自动更新         |
| **Linux 远程守护进程（`x64` / `arm64`）** | [`daemon-stable`](https://github.com/inyue946983/kiko/releases/tag/daemon-stable) · [`daemon-beta`](https://github.com/inyue946983/kiko/releases/tag/daemon-beta) | 纯 Rust 单二进制 `kiko-daemon` + `kiko` CLI，也可在桌面端通过 SSH 一键部署升级 |

**环境要求**：Apple Silicon（`arm64`）Mac，且本机至少已安装一个支持的原生智能体。

校验安装包 `SHA256SUMS`、Ed25519 签名与 macOS 公证请查阅 [docs/verification.zh-CN.md](docs/verification.zh-CN.md)。

---

## 关于本仓库

本仓库（`inyue946983/kiko`）是 Kiko 的官方**公开分发、版本验签、问题追踪与插件生态仓库**（客户端与守护进程源码暂不公开）。完整使用手册请访问 [kiko.ainyue.com/docs](https://kiko.ainyue.com/docs)。

### Releases 标签说明

| 标签                              | 内容                                                           |
| --------------------------------- | -------------------------------------------------------------- |
| `v<version>`                      | macOS 安装包（`Kiko.dmg`、`Kiko.zip`）与 `SHA256SUMS`          |
| `updates-stable` / `updates-beta` | 经 Ed25519 签名的桌面端更新索引（`stable.json` / `beta.json`） |
| `daemon-stable` / `daemon-beta`   | Linux `x64` / `arm64` 远程守护进程归档与签名索引               |
| `plugins-registry`                | 官方插件 `.tar.gz` 归档与签名市场索引 `registry.json`          |

### 开发插件

使用 [插件 SDK 与示例](plugins-sdk/README.zh-CN.md) 为 Kiko 扩展独立面板、MCP 工具、`@` 上下文提供者、`/` 斜杠命令或会话钩子。

---

## 问题反馈、安全与致谢

- **反馈与建议**：欢迎在 [GitHub Issues](https://github.com/inyue946983/kiko/issues) 提交，或通过 [网页反馈台](https://kiko.ainyue.com/feedback) 附带截图/录屏反馈。报 Bug 时建议在桌面端「**设置 → 关于与更新 → 导出诊断包**」生成自动脱敏的诊断压缩包。
- **安全与信任边界**：见 [SECURITY.md](SECURITY.md)。
- **第三方开源致谢**：见 [NOTICE](NOTICE)。
