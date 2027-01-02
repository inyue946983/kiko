<p align="center">
  <img src="assets/kiko-icon.svg" width="76" height="76" alt="Kiko 图标" />
</p>

<h1 align="center">Kiko</h1>

<p align="center">
  <strong>简约克制的多智能体协作工作台。</strong><br />
  在 Mac 上用独立 git worktree 并行运行 Claude Code、Codex 等编程 Agent，在一个窗口里审阅代码、用内置浏览器验证改动并合并分支。
</p>

<p align="center">
  <a href="https://kiko.ainyue.com/zh-CN">官网</a> ·
  <a href="https://kiko.ainyue.com/zh-CN/docs">文档</a> ·
  <a href="https://kiko.ainyue.com/zh-CN/plugins">插件</a> ·
  <a href="https://github.com/inyue946983/kiko/releases">下载</a> ·
  <a href="CHANGELOG.zh-CN.md">更新日志</a> ·
  <a href="https://kiko.ainyue.com/zh-CN/feedback">问题反馈</a> ·
  <a href="README.md">English</a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/kiko-overview-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/kiko-overview.webp" />
    <img
      src="assets/kiko-overview.webp"
      alt="Kiko 左侧列出 acme-web 开发会话，中间汇总邮编校验修复和测试结果，右侧内置浏览器标出了加州地址误填的邮编 10001。"
      width="100%"
    />
  </picture>
</p>

<p align="center">
  <sub>Claude Code 修复邮编校验，Codex 补齐单测。在内置浏览器里核对批注 #1 对应的报错。</sub>
</p>

---

## 核心能力

- **多 Agent 协作** — 在独立 git worktree 与远端主机上并行调度 Claude Code、Codex 等多个 Agent，互不干扰。（[多智能体编排](https://kiko.ainyue.com/zh-CN/docs/orchestration)）
- **批注** — 直接在内置浏览器、代码差异或文档上打批注，Agent 定点修改并原位验收。（[内置浏览器](https://kiko.ainyue.com/zh-CN/docs/browser)）
- **插件体系** — 核心保持轻量，草图、Office/PDF、设计画布、SQLite 与 SVN 等独立签名插件按需装卸。（[浏览官方插件](https://kiko.ainyue.com/zh-CN/plugins)）
- **iOS 与灵动岛** — 灵动岛实时追踪任务进度，离开电脑也能通过加密中继在 KikoBot iOS 上随时审批放行。（[远程连接](https://kiko.ainyue.com/zh-CN/docs/connectivity)）

---

## 用你已经装好的 Agent

直接启动你电脑上的官方 CLI 和 ACP 进程，订阅、技能和 MCP 配置照常用。

| Agent                                                                      | 协议         |
| -------------------------------------------------------------------------- | ------------ |
| **Claude Code**                                                            | `CLI`        |
| **Codex**                                                                  | `CLI`        |
| **Antigravity**                                                            | `ACP / CLI`  |
| **Cursor**                                                                 | `ACP / CLI`  |
| **GitHub Copilot**                                                         | `ACP / CLI`  |
| **OpenCode**                                                               | `ACP / CLI`  |
| **Pi**                                                                     | `JSONL RPC`  |
| **Oh My Pi**                                                               | `ACP / CLI`  |
| **[12 种预设与 ACP](https://kiko.ainyue.com/zh-CN/docs/custom-providers)** | `ACP 与网关` |

查看全部 8 款内置 Agent 与 ACP 配置：[Provider 文档](https://kiko.ainyue.com/zh-CN/docs/providers)。

---

## 界面上能做的，命令行也能做

桌面端的所有操作都走同一套本地 daemon 协议，CLI、MCP 和协议 RPC 直接复用。

- **`kiko` CLI** — 单二进制命令行工具，可直接驱动本机或远端无界面主机。（[CLI 文档](https://kiko.ainyue.com/zh-CN/docs/cli)）
- **MCP** — 通过标准 Actor MCP 原语（`actor_spawn`），让 Agent 之间用独立 worktree 派发子任务。（[MCP 文档](https://kiko.ainyue.com/zh-CN/docs/mcp)）
- **协议 RPC** — 用 `kiko api` 直接调用任意 daemon RPC，方便接进脚本和 CI 流水线。（[RPC 文档](https://kiko.ainyue.com/zh-CN/docs/cli#protocol-rpc)）

```bash
kiko run --provider claude "Fix checkout ZIP validation"
kiko ls -a

# 通过 SSH 隧道或 VPN 查询另一台无界面主机
kiko --daemon 127.0.0.1:16867 ls -a
```

---

## 我们的取舍

- **原生应用，不是网页套壳**（`Rust · GPUI`）— 不用 Electron，也不依赖 Node 运行时。Agent 对话、Git 差异审阅、Markdown 编辑和终端都在同一个原生窗口里。
- **插件用到再装**（`独立签名`）— Git 审阅、终端和浏览器默认内置。草图、Office/PDF、设计画布、知识库、SVN、媒体播放器、SQLite 检视器和 SOP 剧本都是独立签名包，需要时再装；也可基于 [插件 SDK](plugins-sdk/README.zh-CN.md) 开发自定义插件。
- **代码不经过我们的服务器**（`本地优先 · 零遥测`）— 代码只在你的机器和你选的模型服务之间传输，Kiko 不上传、不中转，也没有账号系统和遥测。远程机器走 SSH 或自建加密中继。（[安全边界](https://kiko.ainyue.com/zh-CN/docs/security)）

---

## 下载与安装

| 平台                                      | 下载入口                                                                                                                                                          | 说明                                                                           |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| **macOS（Apple Silicon）**                | [官网下载（国内推荐）](https://kiko.ainyue.com/zh-CN/download) · [GitHub Releases（海外推荐）](https://github.com/inyue946983/kiko/releases)                      | 经 Apple 公证与 Ed25519 签名的 `.dmg` / `.zip`，内置国内外双轨自动更新         |
| **Linux 远程守护进程（`x64` / `arm64`）** | [`daemon-stable`](https://github.com/inyue946983/kiko/releases/tag/daemon-stable) · [`daemon-beta`](https://github.com/inyue946983/kiko/releases/tag/daemon-beta) | 纯 Rust 单二进制 `kiko-daemon` + `kiko` CLI，也可在桌面端通过 SSH 一键部署升级 |

**环境要求**：Apple Silicon（`arm64`）Mac，且本机至少已安装一个支持的原生智能体。

校验安装包 `SHA256SUMS`、Ed25519 签名与 macOS 公证请查阅 [docs/verification.zh-CN.md](docs/verification.zh-CN.md)。

---

## 关于本仓库

本仓库（`inyue946983/kiko`）是 Kiko 的官方**公开分发、版本验签、问题追踪与插件生态仓库**（客户端与守护进程源码暂不公开）。完整使用手册请访问 [kiko.ainyue.com/zh-CN/docs](https://kiko.ainyue.com/zh-CN/docs)。

### Releases 标签说明

| 标签                              | 内容                                                           |
| --------------------------------- | -------------------------------------------------------------- |
| `v<version>`                      | macOS 安装包（`Kiko.dmg`、`Kiko.zip`）与 `SHA256SUMS`          |
| `updates-stable` / `updates-beta` | 经 Ed25519 签名的桌面端更新索引（`stable.json` / `beta.json`） |
| `daemon-stable` / `daemon-beta`   | Linux `x64` & `arm64` 远程守护进程归档与签名索引               |
| `plugins-registry`                | 官方插件 `.tar.gz` 归档与签名市场索引 `registry.json`          |

### 开发插件

使用 [插件 SDK 与示例](plugins-sdk/README.zh-CN.md) 为 Kiko 扩展独立面板、MCP 工具、`@` 上下文提供者、`/` 斜杠命令或会话钩子。

---

## 问题反馈、安全与致谢

- **反馈与建议**：欢迎在 [GitHub Issues](https://github.com/inyue946983/kiko/issues) 提交，或通过 [网页反馈台](https://kiko.ainyue.com/zh-CN/feedback) 附带截图/录屏反馈。报 Bug 时建议在桌面端「**设置 → 关于与更新 → 导出诊断包**」生成自动脱敏的诊断压缩包。
- **安全与信任边界**：见 [SECURITY.md](SECURITY.md)。
- **第三方开源致谢**：见 [NOTICE](NOTICE)。
