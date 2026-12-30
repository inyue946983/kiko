# Kiko Plugin SDK (`kiko-plugin.json` v1)

[简体中文](README.zh-CN.md)

A Kiko plugin is a self-contained directory (or `.tar.gz` archive) with a `kiko-plugin.json` (`schemaVersion: 1`) manifest. The exact same package can run:

- Docked or detached inside Kiko Desktop's right-hand workbench
- In a standalone native window (`kiko plugin open`)
- In a local browser micro-host with hot reload (`kiko plugin run`)
- As a standalone lightweight macOS `.app` (`kiko plugin app`)

## Directory Layout

| Path                             | Description                                                                                           |
| -------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `schema/kiko-plugin.schema.json` | JSON Schema for `kiko-plugin.json` (`schemaVersion: 1`)                                               |
| `schema/kiko-plugin.d.ts`        | Ambient TypeScript definitions for `window.kiko`                                                      |
| `sdk/kiko-plugin-kit.css`        | Reference stylesheet for host-injected `--kiko-*` tokens and `.k-*` UI primitives                     |
| `sdk/kiko_mcp.py`                | Zero-dependency Python 3.9+ bidirectional stdio MCP & Host Extension Bus micro-SDK                    |
| `sdk/kiko_mcp.mjs`               | Zero-dependency Node.js ESM bidirectional stdio MCP & Host Extension Bus micro-SDK                    |
| `examples/todo-radar/`           | Minimal starter plugin (UI panel + Python MCP tool + `@` context provider + bilingual UI)             |
| `examples/sqlite-inspector/`     | Real-world official plugin (read-only SQLite browser, skills, `@` provider, `/` command, annotations) |

## Quick Start

Install Kiko Desktop (and the `kiko` CLI at `~/.local/bin/kiko`), then scaffold a new plugin or try an example directly:

```bash
# 1. Try the minimal starter plugin in an isolated native window
kiko plugin open ./plugins-sdk/examples/todo-radar --cwd /path/to/your/repo

# 2. Or scaffold a brand-new plugin
kiko plugin init my-plugin --with-mcp --ts
# For Node.js ESM MCP instead of Python:
kiko plugin init my-plugin --mcp-runtime node --ts
```

### Core CLI Workflow

```bash
kiko plugin validate ./my-plugin                 # Static manifest, icon, UI & skill checks
kiko plugin run ./my-plugin --cwd /path/to/repo  # Browser micro-host (supports dev.devUrl HMR)
kiko plugin open ./my-plugin --cwd /path/to/repo # Native window ([⋯] menu opens Web Inspector)
kiko plugin install ./my-plugin --dev --trust    # Mount live into Kiko Desktop
kiko plugin logs my-plugin --follow              # Stream MCP stderr & RPC diagnostic logs
kiko plugin pack ./my-plugin                     # Build, strip dev block, output verified .tar.gz
kiko plugin app ./my-plugin --out ~/Applications # Export a standalone signed macOS .app
```

## Key Contracts & Guardrails

1. **No hardcoded colors & zero layout-shifting notices**: The host automatically injects `--kiko-*` theme variables and `.k-*` classes before `<head>`. Use `.k-toast` / `.k-notice` for feedback rather than inserting banners into document flow.
2. **Bilingual support (`en` & `zh-CN`)**: Read `locale` from `await window.kiko.context.get()` and subscribe to `window.kiko.context.onChange` so your UI switches languages live.
3. **Idle memory reclamation**: Inactive plugin panels are dehydrated and unloaded after 3 minutes. Implement `window.__kikoDehydrate` and `window.__kikoHydrate` to preserve UI state seamlessly.
4. **Tiered permissions (L0–L2)**: Declare minimum required permissions in `kiko-plugin.json`. Plugins using `mcp`, `vault`, `dialog`, `code_intel:read`, `hooks`, `network`, or non-official `workspace:write` require explicit user approval on install or permission expansion.
5. **Secret isolation**: `secret` settings are stored in mode `0600` files and injected exclusively into MCP subprocesses via `mcp.secretEnv`—never exposed to frontend WebViews.

For full API references and tutorials, see [kiko.ainyue.com/docs](https://kiko.ainyue.com/docs).
