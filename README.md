<p align="center">
  <img src="assets/kiko-icon.svg" width="76" height="76" alt="Kiko icon" />
</p>

<h1 align="center">Kiko</h1>

<p align="center">
  <strong>A minimal, restrained workbench for multi-agent collaboration.</strong><br />
  Run Claude Code, Codex, and other coding agents in parallel git worktrees on macOS. Review diffs line by line, verify changes in the built-in browser, and merge when ready.
</p>

<p align="center">
  <a href="https://kiko.ainyue.com">Website</a> ·
  <a href="https://kiko.ainyue.com/docs">Documentation</a> ·
  <a href="https://kiko.ainyue.com/plugins">Plugins</a> ·
  <a href="https://github.com/inyue946983/kiko/releases">Download</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="https://kiko.ainyue.com/feedback">Feedback</a> ·
  <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/kiko-overview-en-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/kiko-overview-en.webp" />
    <img
      src="assets/kiko-overview-en.webp"
      alt="Kiko shows acme-web sessions on the left, the ZIP validation fix and test results in the center, and a California address with ZIP code 10001 flagged in the built-in browser on the right."
      width="100%"
    />
  </picture>
</p>

<p align="center">
  <sub>Claude Code fixed ZIP validation and Codex added tests. Annotation #1 marks the field in the built-in browser.</sub>
</p>

---

## Inside Kiko

- **Multi-Agent** — Run Claude Code, Codex, and other agents side by side in isolated git worktrees and remote SSH hosts. ([Orchestration](https://kiko.ainyue.com/docs/orchestration))
- **Annotations** — Pin notes directly onto browser elements, diffs, or docs so agents fix and verify in place. ([Built-in browser](https://kiko.ainyue.com/docs/browser))
- **Plugins** — Keep the core lean and mount signed workspaces—Sketch, Office/PDF, KikoDesign, SQLite, SVN—on demand. ([Browse plugins](https://kiko.ainyue.com/plugins))
- **iOS & Island** — Track live tasks on Dynamic Island and approve commands from KikoBot iOS over an encrypted relay. ([Connectivity](https://kiko.ainyue.com/docs/connectivity))

---

## Use the Agents You Already Have

Kiko launches the official CLIs and ACP harnesses already on your machine. Keep your existing subscriptions, skills, and MCP servers.

| Agent                                                                 | Protocol         |
| --------------------------------------------------------------------- | ---------------- |
| **Claude Code**                                                       | `CLI`            |
| **Codex**                                                             | `CLI`            |
| **Antigravity**                                                       | `ACP / CLI`      |
| **Cursor**                                                            | `ACP / CLI`      |
| **GitHub Copilot**                                                    | `ACP / CLI`      |
| **OpenCode**                                                          | `ACP / CLI`      |
| **Pi**                                                                | `JSONL RPC`      |
| **Oh My Pi**                                                          | `ACP / CLI`      |
| **[12 presets & ACP](https://kiko.ainyue.com/docs/custom-providers)** | `ACP & gateways` |

See all built-in agents and ACP options in the [Providers documentation](https://kiko.ainyue.com/docs/providers).

---

## Everything in the App Is Scriptable

Every action in the desktop app talks to the same local daemon protocol, exposed directly to the CLI, MCP, and protocol RPC.

- **`kiko` CLI** — Single-binary CLI for local machines and remote headless hosts. ([CLI docs](https://kiko.ainyue.com/docs/cli))
- **MCP** — Fan out worktree subtasks between agents through standard Actor MCP primitives (`actor_spawn`). ([MCP docs](https://kiko.ainyue.com/docs/mcp))
- **Protocol RPC** — Call any typed daemon RPC via `kiko api` from your own scripts or CI. ([RPC docs](https://kiko.ainyue.com/docs/cli#protocol-rpc))

```bash
kiko run --provider claude "Fix checkout ZIP validation"
kiko ls -a

# Query a remote headless host over SSH tunnel or VPN
kiko --daemon 127.0.0.1:16867 ls -a
```

---

## What We Chose

- **Native app, not a web wrapper** (`Rust · GPUI`) — No Electron and no Node runtime. Agent threads, Git diff review, Markdown editing, and terminals live in one native window.
- **Install plugins only when needed** (`Signed packages`) — Git review, terminals, and the browser come built in. Sketch, Office & PDF, KikoDesign, Knowledge Base, SVN, Media Player, SQLite Inspector, and SOP Playbook ship as signed packages you install on demand—or build your own with the [Plugin SDK](plugins-sdk/README.md).
- **Your code never passes through our servers** (`Local-first · Zero telemetry`) — Code goes only between your machine and the model provider you choose. Kiko never uploads or proxies it, and has no accounts or telemetry. Connect to remote hosts over SSH or a self-hosted encrypted relay. ([Security model](https://kiko.ainyue.com/docs/security))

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
