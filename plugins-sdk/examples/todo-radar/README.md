# TODO Radar (Starter Example)

Minimal zero-dependency Kiko v1 plugin demonstrating:

- `kiko-plugin.json` (`schemaVersion: 1`) manifest with `workspace:read` and `mcp`
- Bilingual (`en` & `zh-CN`) WebView UI using host-injected `--kiko-*` tokens and `.k-*` classes
- Live locale hot-switching via `window.kiko.context.onChange`
- Idle reclamation state preservation via `window.__kikoDehydrate` / `window.__kikoHydrate`
- Bidirectional stdio MCP tool (`scan_todos`) and `@todos` context provider via `kiko_mcp.py`

## Try It Locally

```bash
kiko plugin validate .
kiko plugin open . --cwd /path/to/any/project
# Or mount into Kiko Desktop:
kiko plugin install . --dev --trust
```
