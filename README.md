<p align="center">
  <img src="assets/kiko-icon.svg" width="76" height="76" alt="Kiko icon" />
</p>

<h1 align="center">Kiko</h1>

<p align="center">
  A local-first native AI coding agent workspace for macOS.
</p>

<p align="center">
  <a href="https://kiko.ainyue.com">Website</a> ·
  <a href="https://kiko.ainyue.com/docs">Documentation</a> ·
  <a href="https://github.com/inyue946983/kiko/releases">Download</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="https://kiko.ainyue.com/feedback">Feedback</a> ·
  <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="assets/workbench-preview.png" alt="Kiko Desktop Workbench preview" width="100%" />
</p>

---

## Why Kiko

Different coding agents excel at different tasks, but each keeps its history isolated and risks clobbering shared working trees when run side by side. Kiko gives your local native agents a single workbench while keeping **context, directory boundaries, diff review, and annotations** under your control:

- **Parallel work without collisions**: Isolated Git worktrees let multiple agents work in parallel without overwriting each other.
- **Mid-task handoffs**: Switch agents in place with curated context and automatic handoff summaries instead of starting over.
- **Lean context, quiet UI**: Edit AI replies in place, exclude noisy turns, summarize tool traces, and keep secondary workflows in installable plugins with zero layout-jumping banners.

---

## Supported Agents

Kiko drives locally installed native agents directly over their own protocols (JSON streams, RPC, or ACP), reusing your existing local configuration and subscriptions without proxying third-party API keys:

- **Claude Code** (`claude`)
- **Codex** (`codex`)
- **Antigravity** (`agy`)
- **Cursor Agent** (`cursor-agent`)
- **GitHub Copilot** (`copilot`)
- **OpenCode** (`opencode`)
- **Pi** (`pi`) & **Oh My Pi** (`omp`)
- **Generic ACP** agents and custom providers

---

## Core Capabilities

- **Pure-native runtime**: Rust GPUI desktop client paired with a pure-Rust daemon and CLI—zero background Node processes, bounded memory budgets, and automatic idle reclamation for plugin panels.
- **User-controlled context**: Edit assistant replies in place (with undo), exclude any turn from future model input, control tool-trace inclusion (`summary` / `full` / `excluded`), and branch with native hot forks or automatic handoff summaries.
- **Reading & code review**: Local LSP + Tree-sitter code navigation paired with unified `#N` annotations across source code, Git diffs, Markdown, PDFs, web pages, and design canvases that agents can inspect, fix, and resolve.
- **Local-first with optional remote collaboration**: Local AES-256-GCM credential vault with per-project agent authorization, SSH / Linux remote daemon management, optional E2EE mobile companion (`KikoBot` for iOS), and a self-hostable single-binary thread sync & review server.
- **Extensible v1 plugin ecosystem**: Install or uninstall the 8 official plugins (**Sketch**, **Knowledge Base**, **Office & PDF**, **Design**, **Media Player**, **SVN**, **SQLite Inspector**, **SOP Playbook**) or build your own with the [Plugin SDK](plugins-sdk/README.md).

---

## Download & Install

| Platform                                  | Download                                                                                                                                                          | Notes                                                                                                                |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| **macOS (Apple Silicon)**                 | [GitHub Releases](https://github.com/inyue946983/kiko/releases) · [Official Portal](https://kiko.ainyue.com/download)                                             | Notarized & Ed25519-signed `.dmg` / `.zip`; built-in dual-track auto-updater (China OSS + GitHub Releases)           |
| **Linux Remote Daemon (`x64` / `arm64`)** | [`daemon-stable`](https://github.com/inyue946983/kiko/releases/tag/daemon-stable) · [`daemon-beta`](https://github.com/inyue946983/kiko/releases/tag/daemon-beta) | Single-binary Rust `kiko-daemon` + `kiko` CLI; can also be deployed and upgraded directly from Kiko Desktop over SSH |

**Requirements**: macOS on Apple Silicon (`arm64`) and at least one supported native coding agent installed locally.

For package verification (`SHA256SUMS`, Ed25519 signatures, and macOS notarization), see [docs/verification.md](docs/verification.md).

---

## About This Repository

This repository (`inyue946983/kiko`) is Kiko's official **public distribution, issue tracking, and plugin ecosystem repository** (application source code is maintained privately). Complete documentation lives at [kiko.ainyue.com/docs](https://kiko.ainyue.com/docs).

### Release Tags Reference

| Tag                               | Contents                                                              |
| --------------------------------- | --------------------------------------------------------------------- |
| `v<version>`                      | macOS installers (`Kiko.dmg`, `Kiko.zip`) and `SHA256SUMS`            |
| `updates-stable` / `updates-beta` | Ed25519-signed desktop update manifests (`stable.json` / `beta.json`) |
| `daemon-stable` / `daemon-beta`   | Linux `x64` & `arm64` remote daemon archives and signed manifests     |
| `plugins-registry`                | Official plugin `.tar.gz` archives and signed `registry.json`         |

### Build a Plugin

Extend Kiko with custom panels, MCP tools, `@` context providers, `/` slash commands, or session hooks using the [Plugin SDK & Examples](plugins-sdk/README.md).

---

## Feedback, Security & Notices

- **Bug reports & feature requests**: Open an issue in [GitHub Issues](https://github.com/inyue946983/kiko/issues) or submit via the [web feedback portal](https://kiko.ainyue.com/feedback). For bug reports, export a sanitized diagnostics bundle from **Settings → About & Updates → Export Diagnostics**.
- **Security & trust boundaries**: See [SECURITY.md](SECURITY.md).
- **Third-party open-source attributions**: See [NOTICE](NOTICE).
