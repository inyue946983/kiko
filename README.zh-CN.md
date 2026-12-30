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

## 为什么做 Kiko

### 让每个智能体各显神通，把协作和上下文留给自己

不同厂商做出来的智能体各有强项，今天谁领先、明天谁反超都说不准。CLI 只是它们现在常见的样子，未来形态还会变，但有一点不会变：很长一段时间里，你不会只用一个智能体。

问题在于，每家智能体都把记录关在自己的小黑屋里。换个工具就得重头讲背景，同时开两个又怕改乱同一个目录。

Kiko 不替厂商重造智能体，而是给它们搭一个共用工作台——每个智能体照常发挥原本的实力，而**上下文、隔离目录、看改动和写批注**统一握在你手里：

- **并行试错不串台**：用隔离的 Git Worktree 让不同智能体同时写方案，互不覆盖。
- **中途切换不断档**：卡壳或限额时，直接带着整理好的上下文换另一个智能体继续。
- **一套地方看全盘**：不管代码是谁写的，审改动、做批注、调度多个智能体协作，都在同一处搞定。

### Less is more：给模型减负，也给产品瘦身

模型越强，产出越快，越需要有人帮它做减法。不加节制地堆工具、滚上下文、塞满界面，只会让模型分心、让人疲惫。

Kiko 的做法刚好相反——尽量少做多余的事，把核心打磨扎实：

- **帮模型聚焦**：不塞重复工具、不硬灌整条长历史，划清目录边界，让模型轻装上阵。
- **替产出瘦身**：直接编辑 AI 回复、剔除废话、压缩过程，只把干净有效的内容带进下一轮。
- **让核心保持克制**：高频刚需做到极致，低频扩展全部拆成按需装卸的插件；界面安静克制，没有乱跳的弹窗和干扰。

---

## 支持的原生智能体

Kiko 通过各家原生协议（流式 JSON、RPC 或 ACP）直接驱动你本机已安装的智能体，复用你现有的本地配置与订阅账号，不代理也不劫持第三方 API Key：

- **Claude Code**（`claude`）
- **Codex**（`codex`）
- **Antigravity**（`agy`）
- **Cursor Agent**（`cursor-agent`）
- **GitHub Copilot**（`copilot`）
- **OpenCode**（`opencode`）
- **Pi**（`pi`）与 **Oh My Pi**（`omp`）
- **通用 ACP 智能体**及自定义 Provider

---

## 核心特性

- **纯原生性能**：桌面端采用 Rust GPUI，后台守护进程与 CLI 均为纯 Rust 单二进制，运行期零 Node 辅助进程；内存占用有界，闲置插件面板自动回收释放资源。
- **用户主导上下文**：支持原位编辑 AI 回复（含一步回退）、逐条排除无效轮次、按轮次控制工具过程纳入方式（摘要 / 完整 / 不纳入），以及原生热分叉与超限自动交接摘要。
- **为阅读与审阅而生**：基于本机 LSP 与 Tree-sitter 的轻量代码导航，配合贯穿源码、Git Diff、Markdown、PDF、网页与设计画布的统一 `#N` 批注，批注可直接派发给智能体修复并关闭。
- **本地优先，按需协作**：内置本地 AES-256-GCM 凭据库与项目级 Agent 授权、SSH / Linux 远程主机管理、可选端到端加密 iOS 伴侣（`KikoBot`），以及支持自建的单二进制跨人会话同步与评审服务。
- **可扩展的 v1 插件体系**：官方扩展工作台（草图白板、知识库、Office、设计、SVN、SQLite 检查器）均以独立插件按需装卸，也可基于 [插件 SDK](plugins-sdk/README.zh-CN.md) 开发自定义插件。

---

## 下载与安装

| 平台                                      | 下载入口                                                                                                                                                          | 说明                                                                           |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| **macOS（Apple Silicon）**                | [官网下载（国内推荐）](https://kiko.ainyue.com/download) · [GitHub Releases（海外推荐）](https://github.com/inyue946983/kiko/releases)                            | 经 Apple 公证与 Ed25519 签名的 `.dmg` / `.zip`，内置国内外双轨自动更新         |
| **Linux 远程守护进程（`x64` / `arm64`）** | [`daemon-stable`](https://github.com/inyue946983/kiko/releases/tag/daemon-stable) · [`daemon-beta`](https://github.com/inyue946983/kiko/releases/tag/daemon-beta) | 纯 Rust 单二进制 `kiko-daemon` + `kiko` CLI，也可在桌面端通过 SSH 一键部署升级 |

**环境要求**：Apple Silicon（`arm64`）Mac，且本机至少已安装一个常用原生智能体（如 Claude Code、Codex 等）。

校验安装包 `SHA256SUMS`、Ed25519 签名与 macOS 公证请查阅 [docs/verification.zh-CN.md](docs/verification.zh-CN.md)。

---

## 关于本仓库

本仓库（`inyue946983/kiko`）是 Kiko 的官方**公开分发、版本验签、问题追踪与插件生态仓库**（客户端与守护进程源码暂不公开）。完整使用手册请访问 [kiko.ainyue.com/docs](https://kiko.ainyue.com/docs)。

### Releases 标签说明

GitHub Releases 采用固定标签结构，同时服务于人工下载与签名自动更新：

| 标签                              | 内容                                                           |
| --------------------------------- | -------------------------------------------------------------- |
| `v<version>`                      | macOS 安装包（`Kiko.dmg`、`Kiko.zip`）与 `SHA256SUMS`          |
| `updates-stable` / `updates-beta` | 经 Ed25519 签名的桌面端更新索引（`stable.json` / `beta.json`） |
| `daemon-stable` / `daemon-beta`   | Linux `x64` / `arm64` 远程守护进程归档与签名索引               |
| `plugins-registry`                | 官方插件 `.tar.gz` 归档与签名市场索引 `registry.json`          |

### 开发插件

如果你想为 Kiko 扩展独立面板、MCP 工具、`@` 上下文提供者、`/` 斜杠命令或会话钩子，请从 [插件 SDK 与示例](plugins-sdk/README.zh-CN.md) 开始。

---

## 问题反馈、安全与致谢

- **反馈与建议**：欢迎在 [GitHub Issues](https://github.com/inyue946983/kiko/issues) 提交，或通过 [网页反馈台](https://kiko.ainyue.com/feedback) 附带截图/录屏反馈。报 Bug 时建议在桌面端「**设置 → 关于与更新 → 导出诊断包**」生成自动脱敏的诊断压缩包。
- **安全与信任边界**：见 [SECURITY.md](SECURITY.md)。
- **第三方开源致谢**：见 [NOTICE](NOTICE)。
