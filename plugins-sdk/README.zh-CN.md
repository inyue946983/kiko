# Kiko 插件 SDK（`kiko-plugin.json` v1）

[English](README.md)

Kiko 插件是一个包含 `kiko-plugin.json`（`schemaVersion: 1`）清单的自包含目录或 `.tar.gz` 归档包。同一份插件包无需修改即可运行在：

- Kiko 桌面端右侧工作台（停靠或独立分窗）
- 独立原生单窗口（`kiko plugin open`）
- 本地浏览器微宿主，支持热重载（`kiko plugin run`）
- 轻量独立 macOS `.app` 应用（`kiko plugin app`）

## 目录说明

| 路径                             | 说明                                                                       |
| -------------------------------- | -------------------------------------------------------------------------- |
| `schema/kiko-plugin.schema.json` | `kiko-plugin.json`（`schemaVersion: 1`）JSON Schema                        |
| `schema/kiko-plugin.d.ts`        | `window.kiko` 完整 TypeScript 类型定义                                     |
| `sdk/kiko-plugin-kit.css`        | 宿主自动注入的 `--kiko-*` 主题变量与 `.k-*` 组件样式参考                   |
| `sdk/kiko_mcp.py`                | 零依赖 Python 3.9+ 双向 stdio MCP 与宿主扩展总线微 SDK                     |
| `sdk/kiko_mcp.mjs`               | 零依赖 Node.js ESM 双向 stdio MCP 与宿主扩展总线微 SDK                     |
| `examples/todo-radar/`           | 极简上手模板（UI 面板 + Python MCP 工具 + `@` 上下文提供者 + 中英热切换）  |
| `examples/sqlite-inspector/`     | 官方实战插件源码（只读 SQLite 检查器、技能、`@` 引用、`/` 命令与批注联动） |

## 快速开始

安装 Kiko 桌面端（及位于 `~/.local/bin/kiko` 的 `kiko` CLI）后，可直接运行示例或脚手架创建新插件：

```bash
# 1. 在独立原生窗口里直接试跑极简示例插件
kiko plugin open ./plugins-sdk/examples/todo-radar --cwd /path/to/your/repo

# 2. 或使用脚手架新建插件
kiko plugin init my-plugin --with-mcp --ts
# 使用 Node.js ESM 运行时：
kiko plugin init my-plugin --mcp-runtime node --ts
```

### 常用开发命令

```bash
kiko plugin validate ./my-plugin                 # 静态校验清单、图标、UI 入口与技能
kiko plugin run ./my-plugin --cwd /path/to/repo  # 浏览器微宿主调试（支持 dev.devUrl 热重载）
kiko plugin open ./my-plugin --cwd /path/to/repo # 独立原生窗口调试（[⋯] 菜单可开 Web Inspector）
kiko plugin install ./my-plugin --dev --trust    # 实时挂载到 Kiko 桌面端主工作台
kiko plugin logs my-plugin --follow              # 实时查看 MCP stderr 与 RPC 诊断日志
kiko plugin pack ./my-plugin                     # 执行构建、剥离 dev 块并产出已校验的 .tar.gz
kiko plugin app ./my-plugin --out ~/Applications # 导出轻量独立 macOS .app
```

## 核心契约与约束

1. **禁止硬编码颜色、禁止挤动布局**：宿主会在 `<head>` 最前自动注入 `--kiko-*` 主题变量与 `.k-*` 组件类。提示反馈统一使用 `.k-toast` / `.k-notice`，不要向文档流插入横幅。
2. **双语热切换（`zh-CN` 与 `en`）**：通过 `await window.kiko.context.get()` 读取 `locale` 并订阅 `window.kiko.context.onChange`，随用户界面语言实时切换。
3. **闲置内存回收恢复**：非活跃插件面板闲置 3 分钟后会自动脱水销毁并释放内存。实现 `window.__kikoDehydrate` 与 `window.__kikoHydrate` 即可无感保留界面状态。
4. **分级权限（L0–L2）**：按最小权限原则声明 `permissions`。涉及 `mcp`、`vault`、`dialog`、`code_intel:read`、`hooks`、`network` 或非官方插件请求 `workspace:write` 时，安装与权限升级均需用户明确授权。
5. **密钥隔离**：`secret` 类型配置以 `0600` 权限独立落盘，仅通过 `mcp.secretEnv` 注入 MCP 子进程环境变量，绝不下发至前端 WebView。

完整文档与更多教程请访问 [kiko.ainyue.com/docs](https://kiko.ainyue.com/docs)。
