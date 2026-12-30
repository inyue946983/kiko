#!/usr/bin/env python3
"""Minimal Kiko starter plugin MCP server: scans workspace TODO/FIXME markers."""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

from kiko_mcp import KikoPluginServer

app = KikoPluginServer(name="todo-radar", version="0.1.0")

SKIP_DIRS = {
    ".git",
    "node_modules",
    "target",
    "dist",
    "build",
    ".venv",
    "__pycache__",
    ".dev",
}
TEXT_EXTS = {
    ".rs",
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".mjs",
    ".py",
    ".go",
    ".swift",
    ".md",
    ".json",
    ".toml",
    ".yaml",
    ".yml",
    ".sh",
    ".css",
    ".html",
}
MARKER_RE = re.compile(r"\b(TODO|FIXME)\b[:\s-]*(.*)$")


def scan_workspace_todos(cwd: Path, query: str = "", limit: int = 50) -> list[dict[str, Any]]:
    needle = query.strip().lower()
    cap = max(1, min(limit, 200))
    items: list[dict[str, Any]] = []

    for root, dirs, files in os.walk(cwd):
        dirs[:] = [d for d in sorted(dirs) if d not in SKIP_DIRS]
        for fname in sorted(files):
            if Path(fname).suffix.lower() not in TEXT_EXTS:
                continue
            full = Path(root) / fname
            try:
                if full.stat().st_size > 512 * 1024:
                    continue
                rel = full.relative_to(cwd).as_posix()
                lines = full.read_text(encoding="utf-8", errors="ignore").splitlines()
            except OSError:
                continue

            for idx, line in enumerate(lines, start=1):
                match = MARKER_RE.search(line)
                if not match:
                    continue
                tag = match.group(1)
                text = match.group(2).strip() or line.strip()
                if needle and needle not in rel.lower() and needle not in text.lower():
                    continue
                items.append(
                    {
                        "id": f"{rel}:{idx}",
                        "tag": tag,
                        "path": rel,
                        "line": idx,
                        "text": text[:200],
                    }
                )
                if len(items) >= cap:
                    return items
    return items


@app.tool(
    "scan_todos",
    description="Scan the active workspace for TODO and FIXME comments.",
    schema={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Optional substring filter"},
            "limit": {"type": "integer", "description": "Max items to return (1-200)"},
        },
    },
)
def scan_todos(args: dict[str, Any]) -> dict[str, Any]:
    cwd = app.resolve_cwd(args)
    default_limit = int(app.settings.get("max_results", 50))
    raw_limit = args.get("limit")
    limit = int(raw_limit) if isinstance(raw_limit, (int, float)) else default_limit
    items = scan_workspace_todos(cwd, str(args.get("query") or ""), limit)
    return {"cwd": str(cwd), "count": len(items), "items": items}


@app.context_provider("todos")
def query_todos_context(params: dict[str, Any]) -> dict[str, Any]:
    cwd = app.resolve_cwd(params)
    items = scan_workspace_todos(cwd, str(params.get("query") or ""), limit=20)
    return {
        "items": [
            {
                "id": item["id"],
                "label": f"[{item['tag']}] {item['path']}:{item['line']}",
                "description": item["text"],
            }
            for item in items
        ]
    }


@app.context_resolver("todos")
def resolve_todo_context(params: dict[str, Any]) -> dict[str, Any]:
    cwd = app.resolve_cwd(params)
    item_id = str(params.get("id") or "")
    rel, _, line_str = item_id.rpartition(":")
    if not rel or not line_str.isdigit():
        return {"text": f"Invalid TODO reference: {item_id}"}
    target = app.resolve_cwd_path(params, rel)
    line_no = int(line_str)
    lines = target.read_text(encoding="utf-8", errors="ignore").splitlines()
    start = max(1, line_no - 3)
    end = min(len(lines), line_no + 3)
    snippet = "\n".join(f"{i}: {lines[i - 1]}" for i in range(start, end + 1))
    return {
        "text": f"TODO reference `{rel}:{line_no}`:\n```\n{snippet}\n```",
    }


if __name__ == "__main__":
    app.run()
