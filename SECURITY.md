# Security

Kiko is a local-first desktop workspace that manages native AI coding agents on your machine (and optionally on remote Linux/macOS hosts you control). This document outlines Kiko's trust boundaries, E2EE relay protocol, credential isolation, update verification, plugin sandbox, and vulnerability reporting process.

## Architecture & Local Trust Boundary

Kiko uses a client–daemon model:

- **`kiko-daemon`** runs locally (default `127.0.0.1:6867`, state in `~/.kiko`) and manages native agent processes, worktrees, terminals, and local state.
- **Clients** (`Kiko.app` on macOS, `kiko` CLI, and the optional `KikoBot` iOS companion) communicate with the daemon over WebSocket/HTTP.
- **Loopback credentials & HTTP/WS guards**: On each startup, `kiko-daemon` creates mode `0600` loopback credential files under `$KIKO_HOME` (`desktop-session.token` for native desktop capability and `local-credential` for CLI/operator tools) and removes them on shutdown. Because `kiko-daemon` serves no browser Web UI, it rejects any HTTP/WebSocket request carrying an `Origin` header (`403`) to prevent Cross-Site WebSocket Hijacking, and strictly validates `Host` against `127.0.0.1`, `localhost`, and `[::1]` on loopback TCP listeners to block DNS rebinding. Agent MCP endpoints (`/mcp/agents`) are loopback-only and require HMAC-SHA256 agent-scoped tokens bound to the caller's `agent_id`.
- **Exposing beyond loopback**: Non-loopback connections always require authentication (paired `deviceToken`, single-use `pairing`, or `KIKO_PASSWORD`). If you bind beyond loopback (e.g. `0.0.0.0`, reverse proxy, or Docker), always configure a strong `KIKO_PASSWORD` and restrict network access.

## Agent Credentials & Data Ownership

- **No API key hijacking**: Kiko invokes locally installed native agents (Claude Code, Codex, Antigravity, Cursor Agent, GitHub Copilot, OpenCode, Pi, Oh My Pi, or generic ACP / custom providers) directly in your user environment. Each provider handles its own authentication and billing; Kiko does not proxy or intercept third-party provider API keys.
- **Encrypted local credential vault**: Passwords, API keys, SSH keys, database connections, and `.env` sets stored in Kiko's built-in vault are sealed locally with **AES-256-GCM** using a dedicated key file stored separately outside the SQLite catalog (`0700`/`0600`). Secrets are never exposed to plugin WebViews and are resolved for agents or plugins only under explicit per-project policies and approval rules.
- **No silent data destruction**: If Kiko encounters corrupted or incompatible persisted state, it fails explicitly and preserves the original bytes rather than silently wiping or overwriting your data.

## Signed Updates & Binary Integrity

- **Ed25519 signed manifests**: All desktop update feeds (`stable.json`, `beta.json`), remote Linux daemon manifests (`daemon-stable.json`, `daemon-beta.json`), and official plugin registry indexes (`registry.json`) are signed with Kiko's offline Ed25519 private key and verified against the pinned public key built into Kiko before download or installation.
- **Exact SHA-256 verification**: Every downloaded binary, installer, and plugin archive is verified against its expected SHA-256 digest and byte size. Signature or checksum failures fail closed and never silently fall back to another mirror.
- **macOS code signing & notarization**: Official macOS releases are signed with an Apple Developer ID certificate (hardened runtime enabled) and notarized by Apple. Updates are swapped atomically outside the app and rolled back automatically if startup health checks fail.
- See [docs/verification.md](docs/verification.md) for manual verification instructions.

## Remote Connections & Thread Collaboration

- **End-to-end encrypted relay**: Mobile clients (`KikoBot`) pair via a single-use, 5-minute TTL `kiko://pair?v=2` QR/URI carrying the daemon's persistent `0600` X25519 public key. The daemon authenticates its outbound relay tunnel (`/ws/daemon/:server_id`) with persistent Ed25519 challenge-response (`server_id -> Ed25519 public key` binding) to prevent tunnel hijacking. Each client channel derives a fresh session key via **RFC 7748 X25519 + HKDF-SHA256** and encrypts all frames with **RFC 8439 ChaCha20-Poly1305** (`[12-byte nonce][ciphertext][16-byte tag]`), requiring a valid paired `deviceToken`, pairing offer, or `KIKO_PASSWORD` inside the encrypted channel. The relay sees only transport metadata and cannot read or forge messages.
- **Thread review & sync**: Sharing a session for async code review or teammate handoff uses content-addressed sparse snapshots of changed files—the sync server never asks for your private Git repository tokens or SSH keys, filters sensitive paths (`.env*`, `*.pem`, `*.key`, etc.), and can be self-hosted as a single Rust binary.

## Plugin Sandbox & Permission Gates

- **Origin & CSP isolation**: Plugin WebView panels run in isolated `kiko-asset://<plugin-id>.plugin.localhost/` origins with `default-src 'none'` and `connect-src 'self' data: blob:` by default, blocking all external network hosts unless explicit HTTPS origins are declared in `kiko-plugin.json` and approved by the user.
- **Tiered permissions (L0–L2)**: Plugins requesting `mcp`, `vault`, `dialog`, `code_intel:read`, `hooks`, `network`, or non-official `workspace:write` require explicit user trust approval on installation and whenever permissions expand.
- **Secret isolation**: Plugin `secret` settings are stored in mode `0600` files and injected exclusively into the plugin's MCP subprocess environment via `mcp.secretEnv`; they are never sent to the frontend WebView.

## Diagnostics Export Hygiene

When you export a diagnostics bundle via **Settings → About & Updates → Export Diagnostics**, Kiko packages only `environment.json` and bounded, sanitized tails of `daemon.log`, `desktop.log`, and `desktop-panic.log`, automatically replacing `$HOME`/`$KIKO_HOME` paths and redacting common bearer tokens and secret prefixes. It never includes `config.json`, credential vault files, or chat histories.

## Reporting a Vulnerability

Please **do not** disclose security vulnerabilities, exploits, or private credentials in public GitHub Issues.

Instead, report security issues privately through the [Kiko Feedback Portal](https://kiko.ainyue.com/feedback) (mark the subject with `[Security]`) with reproduction steps, affected version, and impact. We will acknowledge and investigate as quickly as possible.
