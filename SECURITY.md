# Security

Kiko is a local-first desktop workspace that manages native AI coding agents on your machine (and optionally on remote Linux/macOS hosts you control). This document explains Kiko's trust boundaries, update verification, credential isolation, plugin permissions, and how to report vulnerabilities.

## Architecture & Local Trust Boundary

Kiko uses a client-daemon model:

- **`kiko-daemon`** runs locally on your machine (default `127.0.0.1:6867`, state in `~/.kiko`) and manages native agent processes, worktrees, terminals, and local state.
- **Clients** (`Kiko.app` on macOS, `kiko` CLI, and the optional `KikoBot` iOS companion) communicate with the daemon over WebSocket/HTTP.
- **Local access control**: On each startup, `kiko-daemon` writes a mode `0600` local credential file under `$KIKO_HOME` and validates `Host` headers and CORS origins on every HTTP and WebSocket request to defend against DNS rebinding. If you expose `kiko-daemon` beyond loopback (e.g. `0.0.0.0`, reverse proxy, or container), configure a strong daemon password (`auth.password` or `KIKO_PASSWORD`) and restrict network access.

## Agent Credentials & Data Ownership

- **No API key hijacking**: Kiko invokes your locally installed native agents (Claude Code, Codex, Antigravity, Cursor Agent, GitHub Copilot, OpenCode, Pi, OMP, or ACP agents) directly in your user environment. Each provider handles its own authentication and billing; Kiko does not proxy or intercept third-party provider API keys.
- **Encrypted local credential vault**: Passwords, API keys, SSH keys, database connections, and `.env` sets stored in Kiko's built-in vault are sealed locally with AES-256-GCM using a dedicated key file outside the SQLite catalog. Secrets are never exposed to plugin WebViews and are only injected or resolved for agents/plugins according to explicit per-project policies and approval rules.
- **No silent data destruction**: If Kiko encounters corrupted or incompatible persisted state, it fails explicitly and preserves the original bytes rather than silently wiping or overwriting your data.

## Signed Updates & Binary Integrity

- **Ed25519 signed manifests**: All desktop update feeds (`stable.json`, `beta.json`), remote Linux daemon manifests (`daemon-stable.json`, `daemon-beta.json`), and official plugin registry indexes (`registry.json`) are signed with Kiko's offline Ed25519 private key and verified against the pinned public key built into Kiko before download or installation.
- **Exact SHA-256 verification**: Every downloaded binary, installer, and plugin archive is verified against its expected SHA-256 digest and byte size. Signature or checksum failures never silently fall back to another mirror.
- **macOS code signing & notarization**: Official macOS releases are signed with an Apple Developer ID certificate (hardened runtime enabled) and notarized by Apple. Updates are swapped atomically outside the app and rolled back automatically if startup health checks fail.
- See [docs/verification.md](docs/verification.md) for manual verification instructions.

## Remote Connections & Thread Collaboration

- **End-to-end encrypted relay**: When connecting mobile clients (`KikoBot`) via a relay gateway (`kiko-relay-gateway`), the daemon and client perform a Curve25519 ECDH key exchange anchored by the daemon's persistent `0600` keypair and encrypt all subsequent frames with XSalsa20-Poly1305 (NaCl `box`). The relay only sees transport metadata and cannot read or forge messages.
- **Thread review & sync**: Sharing a session for async code review or teammate handoff uses content-addressed sparse snapshots of changed files—the sync server never asks for your private Git repository tokens or SSH keys, filters sensitive paths (`.env*`, `*.pem`, `*.key`, etc.), and can be self-hosted as a single Rust binary.

## Plugin Sandbox & Permission Gates

- **Origin & CSP isolation**: Plugin UI panels run in isolated `kiko-asset://<plugin-id>.plugin.localhost/` origins with `connect-src 'none'` by default unless explicit HTTPS hosts are declared in `kiko-plugin.json` and approved by the user.
- **Tiered permissions (L0–L2)**: Plugins requesting MCP subprocesses, vault access, native file dialogs, code-intelligence queries, session hooks, workspace writes (non-official), or network access require explicit user trust approval on installation and whenever permissions expand.
- **Secret isolation**: Plugin `secret` settings are stored in mode `0600` files and injected exclusively into the plugin's MCP subprocess environment via `secretEnv`; they are never sent to the frontend WebView.

## Diagnostics Export Hygiene

When you export a diagnostics bundle via **Settings → About & Updates → Export Diagnostics**, Kiko packages only environment metadata and bounded tails of `daemon.log` / `desktop-panic.log`, automatically replacing `$HOME`/`$KIKO_HOME` paths and redacting common bearer tokens and secret prefixes. It never includes `config.json`, credential vault files, or chat histories.

## Reporting a Vulnerability

Please **do not** disclose security vulnerabilities, exploits, or private credentials in public GitHub Issues.

Instead, report security issues privately through the [Kiko Feedback Portal](https://kiko.ainyue.com/feedback) (mark the subject with `[Security]`) with reproduction steps, affected version, and impact. We will acknowledge and investigate as quickly as possible.
