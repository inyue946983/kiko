# Changelog

## 1.1.3 - 2027-01-02

- Add failed-update rollback surfacing in desktop notifications, symlink-safe updater process path checks, and hardened packaged smoke verification
- Unify paired other-input fields in permission questions and stabilize iOS option rows, dictation composer switching, and inline reference layout
- Add Ed25519-signed domestic/overseas dual-track update feed and in-app updater experience on iOS

## 1.1.2 - 2027-01-02

- Extract zero-GPUI desktop state machines into kiko-desktop-state, decouple independent SettingsWindow repaints, and unify auxiliary session timeline controllers
- Modularize wire protocol messages, daemon client runtime, collaboration engine, plugin host, and updater crates while deduplicating Git runners and pruning dead code and dependencies
- Declare explicit plugins/office dependencies, align plugin manifest schema and architecture guards, and calibrate project and security documentation against live code
- Read iOS app version dynamically from the app bundle at runtime, fixing version mismatch in settings and WebSocket handshakes

## 1.1.1 - 2027-01-01

- Converge microkernel single-SQLite transactions and four orthogonal primitives, plus visual editor and stack presets for host-trusted project local gates (localGates)
- Support binding plugin/user skills to Bot profiles with automatic sync, capability-gated Team Bot tools, and sop-playbook v1.1.0 orchestration settings
- Unify desktop workspace file-to-plugin routing with 1-click install prompts, native tab-window reorder, bounded desktop log rotation, and panic diagnostics
- Harden HTTP/WebSocket, MCP pool, and subprocess environment security guards across daemon, relay gateway, and sync-server WAL read pool with on-demand large blob sync
- Adopt pure UIKit root drawer controller on iOS and align shared sessions, Bot skills/tools, temporary sessions, and optimistic timeline reconciliation

## 1.1.0 - 2026-12-30

- Split-pane agent and model selector: full in-session agent switching, context relay sync, and off-ready provider recovery on Desktop and iOS
- Multi-window workbench: detachable editor, terminal, and browser tabs with configurable plugin launch placement
- Thread collaboration and async review: unified 4-tier sharing, tiered snapshot sandboxes, inline annotations, and safe rollback
- Plugin ecosystem and security hardening: Kiko Vault passkey integration, `@` project resources, and hardened capability isolation
- Dual-track Linux remote daemon distribution: automatic domestic OSS / overseas GitHub Releases failover, `x64` + `arm64` packages, and CLI self-update
- Mobile enhancements: native Markdown viewer and live highlighted editor, customizable bottom tab bar, zero-knowledge Live Activity push, and temporary session keepalive

## 1.0.1 - 2026-12-28

- Dual-track downloads and automatic failover across China Aliyun OSS and overseas GitHub Releases for desktop updates, Linux daemon packages, and official plugins
- Complete Simplified Chinese (`zh-CN`) and English (`en`) localization with instant live switching across desktop, protocol, official plugins, and iOS
- Standalone public website, documentation portal, and web feedback handoff

## 1.0.0 - 2026-12-28

- Initial stable release of Kiko: native Rust GPUI macOS desktop client, pure-Rust `kiko-daemon`, and `kiko` CLI
- Unified Simplified Chinese (`zh-CN`) and English (`en`) localization with native live switching
- Plugin host bus and standalone official plugins with concurrent cross-project multi-window browser and sidebar mounting
- Embedded Chromium, native Markdown / Office / Design / terminal workbenches, and thread-level async collaboration
- Unified Harness native capability matrix, signed layered auto-updates, and independent `stable` / `beta` release channels
