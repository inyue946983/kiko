---
name: sqlite-inspector
description: 使用 SQLite 检查器插件的只读 MCP 工具探索工作区 .sqlite/.db/.sqlite3 数据库、查看表结构 DDL 与执行只读 SELECT 查询。
---

# SQLite 检查器（`sqlite-inspector`）

当需要检查当前工作区内的 SQLite 数据库时，使用以下只读 MCP 工具：

1. `ext_sqlite-inspector__list_databases`：扫描工作区内所有 `.sqlite` / `.db` / `.sqlite3` 文件。
2. `ext_sqlite-inspector__list_tables`：列出目标数据库的表、视图、行数和完整建表 DDL。
3. `ext_sqlite-inspector__query_readonly`：以严格只读模式（`mode=ro` + `PRAGMA query_only=ON`）执行单条 `SELECT` / `PRAGMA` / `EXPLAIN` / `WITH` 查询，并实时将查询事件同步至右侧 SQLite 检查器面板。
