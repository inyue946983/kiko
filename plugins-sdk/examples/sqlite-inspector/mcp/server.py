#!/usr/bin/env python3
"""Official Kiko sample plugin MCP server: SQLite Inspector (strict read-only)."""

from __future__ import annotations

import contextvars
import json
import os
import re
import sqlite3
import sys
from pathlib import Path
from urllib.parse import quote

_CURRENT_CALL_TOKEN: contextvars.ContextVar[str | None] = contextvars.ContextVar(
    "_kiko_call_token", default=None
)

DB_EXTS = {".sqlite", ".db", ".sqlite3"}
SKIP_DIRS = {".git", "node_modules", "target", ".venv", "__pycache__", ".dev"}
READONLY_PREFIX_RE = re.compile(r"^\s*(SELECT|PRAGMA|EXPLAIN|WITH)\b", re.IGNORECASE)
WRITE_KEYWORD_RE = re.compile(
    r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|REPLACE|VACUUM|ATTACH|DETACH|REINDEX|BEGIN|COMMIT|ROLLBACK)\b",
    re.IGNORECASE,
)


def load_settings():
    raw = os.environ.get("KIKO_PLUGIN_SETTINGS_JSON", "{}")
    try:
        data = json.loads(raw)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def max_rows_limit(args):
    settings = load_settings()
    default_limit = int(settings.get("max_rows", 200))
    req_limit = args.get("limit")
    limit = int(req_limit) if isinstance(req_limit, (int, float)) else default_limit
    return max(1, min(limit, 2000))


def resolve_cwd(args):
    raw = args.get("cwd") or args.get("_kikoCwd") or os.getcwd()
    return Path(raw).resolve()


def resolve_db_path(cwd: Path, rel_or_abs: str) -> Path:
    if not rel_or_abs or not isinstance(rel_or_abs, str):
        raise ValueError("缺少数据库文件路径参数 path")
    p = Path(rel_or_abs)
    candidate = (p if p.is_absolute() else (cwd / p)).resolve()
    try:
        candidate.relative_to(cwd)
    except ValueError:
        raise PermissionError(f"数据库路径越出当前工作区边界: {rel_or_abs}")
    if not candidate.is_file():
        raise FileNotFoundError(f"数据库文件不存在: {rel_or_abs}")
    return candidate


def open_readonly_sqlite(db_path: Path) -> sqlite3.Connection:
    uri = f"file:{quote(str(db_path))}?mode=ro"
    conn = sqlite3.connect(uri, uri=True, timeout=5.0)
    conn.execute("PRAGMA query_only = ON;")
    return conn


def tool_list_databases(args):
    cwd = resolve_cwd(args)
    found = []
    for root, dirs, files in os.walk(cwd):
        dirs[:] = [d for d in sorted(dirs) if d not in SKIP_DIRS]
        for fname in sorted(files):
            ext = Path(fname).suffix.lower()
            if ext in DB_EXTS:
                full = Path(root) / fname
                try:
                    rel = full.relative_to(cwd).as_posix()
                    size = full.stat().st_size
                except OSError:
                    continue
                found.append({"path": rel, "name": fname, "size": size})
                if len(found) >= 100:
                    return {"cwd": str(cwd), "databases": found, "truncated": True}
    return {"cwd": str(cwd), "databases": found, "truncated": False}


def tool_list_tables(args):
    cwd = resolve_cwd(args)
    db_path = resolve_db_path(cwd, args.get("path", ""))
    conn = open_readonly_sqlite(db_path)
    try:
        cur = conn.execute(
            "SELECT name, type, sql FROM sqlite_master "
            "WHERE type IN ('table', 'view') AND name NOT LIKE 'sqlite_%' "
            "ORDER BY type, name"
        )
        tables = []
        for name, kind, ddl in cur.fetchall():
            row_count = None
            if kind == "table":
                try:
                    quoted = '"' + name.replace('"', '""') + '"'
                    row_count = conn.execute(f"SELECT COUNT(*) FROM {quoted}").fetchone()[0]
                except Exception:
                    row_count = None
            tables.append(
                {
                    "name": name,
                    "type": kind,
                    "rowCount": row_count,
                    "sql": ddl or "",
                }
            )
        return {
            "path": db_path.relative_to(cwd).as_posix(),
            "tables": tables,
        }
    finally:
        conn.close()


def tool_query_readonly(args):
    cwd = resolve_cwd(args)
    db_path = resolve_db_path(cwd, args.get("path", ""))
    sql = (args.get("sql") or "").strip()
    if not sql:
        raise ValueError("SQL 语句不能为空")
    stripped = sql.rstrip(";").strip()
    if ";" in stripped:
        raise PermissionError("只读检查器仅允许单条 SQL 语句")
    if not READONLY_PREFIX_RE.match(stripped) or WRITE_KEYWORD_RE.search(stripped):
        raise PermissionError("仅允许只读查询语句（SELECT / PRAGMA / EXPLAIN / WITH）")

    limit = max_rows_limit(args)
    conn = open_readonly_sqlite(db_path)
    try:
        cur = conn.execute(stripped)
        columns = [d[0] for d in (cur.description or [])]
        rows = []
        truncated = False
        for r in cur:
            if len(rows) == limit:
                truncated = True
                break
            rows.append([v.hex() if isinstance(v, (bytes, bytearray)) else v for v in r])
        rel_path = db_path.relative_to(cwd).as_posix()
        emit_ui_event(
            "query_completed",
            {
                "path": rel_path,
                "sql": stripped,
                "columns": columns,
                "rowCount": len(rows),
                "truncated": truncated,
            },
        )
        return {
            "path": rel_path,
            "sql": stripped,
            "columns": columns,
            "rows": rows,
            "rowCount": len(rows),
            "truncated": truncated,
        }
    finally:
        conn.close()


def send_json(obj):
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def emit_ui_event(event_type: str, payload: dict):
    params = {"eventType": event_type, "payload": payload}
    call_token = _CURRENT_CALL_TOKEN.get()
    if call_token:
        params["_callToken"] = call_token
    send_json(
        {
            "jsonrpc": "2.0",
            "method": "notifications/kiko/ui_event",
            "params": params,
        }
    )


TOOLS = [
    {
        "name": "list_databases",
        "description": "Scan the current workspace for .sqlite / .db / .sqlite3 database files.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "cwd": {"type": "string", "description": "Optional workspace root directory"}
            },
        },
    },
    {
        "name": "list_tables",
        "description": "List tables, views, row counts, and CREATE DDL in a workspace SQLite database.",
        "inputSchema": {
            "type": "object",
            "required": ["path"],
            "properties": {
                "path": {"type": "string", "description": "Workspace-relative path to the SQLite file"}
            },
        },
    },
    {
        "name": "query_readonly",
        "description": "Run a strict read-only SQL query (SELECT/PRAGMA/EXPLAIN/WITH) against a workspace SQLite database.",
        "inputSchema": {
            "type": "object",
            "required": ["path", "sql"],
            "properties": {
                "path": {"type": "string", "description": "Workspace-relative path to the SQLite file"},
                "sql": {"type": "string", "description": "Read-only SQL query to execute"},
                "limit": {"type": "integer", "description": "Max rows to return (default 200, max 2000)"},
            },
        },
    },
]


def handle_context_query(params):
    cwd = resolve_cwd(params)
    query = (params.get("query") or "").strip().lower()
    dbs = tool_list_databases({"cwd": str(cwd)}).get("databases", [])
    items = []
    for db in dbs:
        rel = db["path"]
        if query and query not in rel.lower() and query not in db["name"].lower():
            continue
        items.append(
            {
                "id": rel,
                "label": db["name"],
                "description": f"SQLite 表结构 ({rel})",
                "detail": f"{db['size']} B",
            }
        )
        if len(items) >= 24:
            break
    return {"items": items}


def handle_context_resolve(params):
    cwd = resolve_cwd(params)
    item_id = (params.get("itemId") or "").strip()
    tables_res = tool_list_tables({"cwd": str(cwd), "path": item_id})
    lines = [f"# SQLite Schema: {tables_res['path']}"]
    for tbl in tables_res.get("tables", []):
        rc = f" ({tbl['rowCount']} rows)" if tbl.get("rowCount") is not None else ""
        lines.append(f"\n## {tbl['type'].upper()} `{tbl['name']}`{rc}")
        if tbl.get("sql"):
            lines.append(f"```sql\n{tbl['sql']}\n```")
    return {"title": f"SQLite 表结构 · {tables_res['path']}", "content": "\n".join(lines)}


def handle_command_execute(params):
    cwd = resolve_cwd(params)
    arg = (params.get("args") or "").strip()
    if arg:
        resolved = handle_context_resolve({"cwd": str(cwd), "itemId": arg})
        return {"additionalContext": resolved["content"]}
    dbs = tool_list_databases({"cwd": str(cwd)}).get("databases", [])
    if not dbs:
        return {"additionalContext": "当前工作区未发现 `.sqlite` / `.db` / `.sqlite3` 数据库文件。"}
    blocks = []
    for db in dbs[:5]:
        try:
            blocks.append(handle_context_resolve({"cwd": str(cwd), "itemId": db["path"]})["content"])
        except Exception as exc:
            blocks.append(f"# {db['path']}\n读取表结构失败: {exc}")
    return {"additionalContext": "\n\n".join(blocks)}


def main():
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            continue
        rid = req.get("id")
        method = req.get("method")
        if method == "initialize":
            send_json(
                {
                    "jsonrpc": "2.0",
                    "id": rid,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "sqlite-inspector", "version": "1.0.0"},
                    },
                }
            )
        elif method == "notifications/initialized":
            continue
        elif method == "tools/list":
            send_json({"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
        elif method in ("kiko/context.query", "kiko/context.resolve", "kiko/command.execute"):
            params = req.get("params") or {}
            try:
                if method == "kiko/context.query":
                    res = handle_context_query(params)
                elif method == "kiko/context.resolve":
                    res = handle_context_resolve(params)
                else:
                    res = handle_command_execute(params)
                send_json({"jsonrpc": "2.0", "id": rid, "result": res})
            except Exception as exc:
                send_json(
                    {
                        "jsonrpc": "2.0",
                        "id": rid,
                        "error": {"code": -32000, "message": str(exc)},
                    }
                )
        elif method == "tools/call":
            params = req.get("params") or {}
            name = params.get("name") or ""
            args = params.get("arguments") or {}
            meta = params.get("_meta")
            call_token = None
            if isinstance(meta, dict):
                raw_tok = meta.get("callToken")
                if isinstance(raw_tok, str) and raw_tok.strip():
                    call_token = raw_tok.strip()
            tok_reset = _CURRENT_CALL_TOKEN.set(call_token)
            try:
                if name == "list_databases":
                    data = tool_list_databases(args)
                elif name == "list_tables":
                    data = tool_list_tables(args)
                elif name == "query_readonly":
                    data = tool_query_readonly(args)
                else:
                    raise ValueError(f"未知工具: {name}")
                send_json(
                    {
                        "jsonrpc": "2.0",
                        "id": rid,
                        "result": {
                            "content": [
                                {"type": "text", "text": json.dumps(data, ensure_ascii=False)}
                            ],
                            "structuredContent": data,
                            "isError": False,
                        },
                    }
                )
            except Exception as exc:
                send_json(
                    {
                        "jsonrpc": "2.0",
                        "id": rid,
                        "result": {
                            "content": [{"type": "text", "text": str(exc)}],
                            "isError": True,
                        },
                    }
                )
            finally:
                _CURRENT_CALL_TOKEN.reset(tok_reset)


if __name__ == "__main__":
    main()
