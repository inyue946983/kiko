#!/usr/bin/env python3
"""Zero-dependency Kiko Plugin stdio MCP & Host Extension Bus micro-SDK (Python 3.9+ stdlib).

Features:
- Concurrent bidirectional JSON-RPC 2.0 multiplexing over stdin/stdout (safe to call
  `app.code_intel.*` reverse queries inside tools, `@` context providers, `/` commands, or hooks
  without deadlocking or misrouting interleaved messages)
- Automatic public vs `ui_only` tool filtering (`ui_only=True` stays hidden from Agent `tools/list`
  while remaining callable from `window.kiko.mcp.call`)
- Built-in `KIKO_PLUGIN_SETTINGS_JSON` parsing, `KIKO_PLUGIN_DATA_DIR` helpers, `cwd` path boundary
  guard (`resolve_cwd_path`), and `notifications/kiko/ui_event` helper (`emit_ui_event`).
"""

from __future__ import annotations

import concurrent.futures
import contextvars
import json
import os
import queue
import sys
import threading
from pathlib import Path
from typing import Any, Callable

_REQUEST_CONTEXT: contextvars.ContextVar[dict[str, Any] | None] = contextvars.ContextVar(
    "kiko_request_context",
    default=None,
)
_REQUEST_SECRETS: contextvars.ContextVar[list[str] | None] = contextvars.ContextVar(
    "kiko_request_secrets",
    default=None,
)

_PUBLIC_CONTEXT_FIELDS: tuple[str, ...] = (
    "projectId",
    "projectRootPath",
    "workspaceId",
    "cwd",
    "callToken",
)

DEFAULT_VAULT_TIMEOUT: float = 240.0
_MIN_REDACTED_SECRET_LEN: int = 6


def _record_request_secrets(values: dict[str, Any]) -> None:
    bag = _REQUEST_SECRETS.get()
    if not isinstance(bag, list):
        return
    for val in values.values():
        if isinstance(val, str) and len(val) >= _MIN_REDACTED_SECRET_LEN and val not in bag:
            bag.append(val)


def _sanitize_error_text(text: str) -> str:
    if not text:
        return ""
    bag = _REQUEST_SECRETS.get()
    if not isinstance(bag, list) or not bag:
        return text
    out = text
    for secret in sorted(bag, key=len, reverse=True):
        if isinstance(secret, str) and len(secret) >= _MIN_REDACTED_SECRET_LEN and secret in out:
            out = out.replace(secret, "[REDACTED]")
    return out


class CodeIntelClient:
    """Read-only reverse `kiko/host/code_intel.*` queries (requires `permissions.code_intel:read`)."""

    def __init__(self, server: "KikoPluginServer") -> None:
        self._server = server

    def workspace_symbols(self, query: str, limit: int = 50, cwd: str | None = None) -> Any:
        params: dict[str, Any] = {"query": query, "limit": limit}
        if cwd:
            params["cwd"] = cwd
        return self._server.call_host("kiko/host/code_intel.workspaceSymbols", params)

    def document_symbols(self, path: str, cwd: str | None = None) -> Any:
        params: dict[str, Any] = {"path": path}
        if cwd:
            params["cwd"] = cwd
        return self._server.call_host("kiko/host/code_intel.documentSymbols", params)

    def definition(self, path: str, line: int, column: int, cwd: str | None = None) -> Any:
        params: dict[str, Any] = {"path": path, "line": line, "column": column}
        if cwd:
            params["cwd"] = cwd
        return self._server.call_host("kiko/host/code_intel.definition", params)

    def references(self, path: str, line: int, column: int, cwd: str | None = None) -> Any:
        params: dict[str, Any] = {"path": path, "line": line, "column": column}
        if cwd:
            params["cwd"] = cwd
        return self._server.call_host("kiko/host/code_intel.references", params)

    def hover(self, path: str, line: int, column: int, cwd: str | None = None) -> Any:
        params: dict[str, Any] = {"path": path, "line": line, "column": column}
        if cwd:
            params["cwd"] = cwd
        return self._server.call_host("kiko/host/code_intel.hover", params)


class VaultClient:
    """Controlled Vault Bridge (`kiko/host/vault.*`) bound automatically to the active callToken."""

    def __init__(self, server: "KikoPluginServer") -> None:
        self._server = server

    def _require_token(self, call_token: str | None = None) -> str:
        tok = (call_token or self._server.current_call_token or "").strip()
        if not tok:
            raise RuntimeError("缺少在途 callToken，无法访问宿主 Vault Bridge")
        return tok

    def list(
        self,
        *,
        kind: str | None = None,
        tag: str | None = None,
        query: str | None = None,
        call_token: str | None = None,
        timeout: float = DEFAULT_VAULT_TIMEOUT,
    ) -> list[dict[str, Any]]:
        params: dict[str, Any] = {"callToken": self._require_token(call_token)}
        if kind:
            params["kind"] = kind
        if tag:
            params["tag"] = tag
        if query:
            params["query"] = query
        res = self._server.call_host("kiko/host/vault.list", params, timeout=timeout)
        if isinstance(res, dict) and isinstance(res.get("entries"), list):
            return res["entries"]
        return res if isinstance(res, list) else []

    def exec(
        self,
        command: str,
        args: list[str] | None = None,
        *,
        cwd: str | None = None,
        env: dict[str, str] | None = None,
        env_refs: dict[str, str] | None = None,
        stdin: str | None = None,
        timeout_ms: int | None = None,
        call_token: str | None = None,
        timeout: float = DEFAULT_VAULT_TIMEOUT,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {
            "callToken": self._require_token(call_token),
            "command": command,
            "args": list(args or []),
            "envRefs": dict(env_refs or {}),
        }
        if cwd is not None:
            params["cwd"] = cwd
        if env is not None:
            params["env"] = dict(env)
        if stdin is not None:
            params["stdin"] = stdin
        effective_timeout = float(timeout)
        if timeout_ms is not None:
            ms_int = int(timeout_ms)
            params["timeoutMs"] = ms_int
            # Ensure client wait covers max 180s interactive approval + full exec budget + buffer
            effective_timeout = max(effective_timeout, 180.0 + (ms_int / 1000.0) + 30.0)
        return self._server.call_host("kiko/host/vault.exec", params, timeout=effective_timeout)

    def resolve(
        self,
        refs: list[str],
        *,
        call_token: str | None = None,
        timeout: float = DEFAULT_VAULT_TIMEOUT,
    ) -> dict[str, str]:
        params: dict[str, Any] = {
            "callToken": self._require_token(call_token),
            "refs": list(refs),
        }
        res = self._server.call_host("kiko/host/vault.resolve", params, timeout=timeout)
        if isinstance(res, dict) and isinstance(res.get("values"), dict):
            _record_request_secrets(res["values"])
            return res["values"]
        return {}


class ProjectClient:
    """Project resource registry bridge (`kiko/host/project.*`) bound to active callToken."""

    def __init__(self, server: "KikoPluginServer") -> None:
        self._server = server

    def _require_token(self, call_token: str | None = None) -> str:
        tok = (call_token or self._server.current_call_token or "").strip()
        if not tok:
            raise RuntimeError("缺少在途 callToken，无法访问宿主项目资源接口")
        return tok

    def get_resources(
        self,
        *,
        call_token: str | None = None,
        timeout: float = 10.0,
    ) -> list[dict[str, Any]]:
        res = self._server.call_host(
            "kiko/host/project.getResources",
            {"callToken": self._require_token(call_token)},
            timeout=timeout,
        )
        if isinstance(res, dict) and isinstance(res.get("resources"), list):
            return res["resources"]
        return res if isinstance(res, list) else []

    def set_resources(
        self,
        items: list[dict[str, Any]],
        *,
        call_token: str | None = None,
        timeout: float = 10.0,
    ) -> list[dict[str, Any]]:
        res = self._server.call_host(
            "kiko/host/project.setResources",
            {"callToken": self._require_token(call_token), "items": list(items)},
            timeout=timeout,
        )
        if isinstance(res, dict) and isinstance(res.get("resources"), list):
            return res["resources"]
        return res if isinstance(res, list) else []


class KikoPluginServer:
    def __init__(self, name: str | None = None, version: str = "0.1.0", workers: int = 8) -> None:
        self.plugin_id = os.environ.get("KIKO_PLUGIN_ID") or name or "kiko-plugin"
        self.name = name or self.plugin_id
        self.version = version
        self.plugin_dir = Path(os.environ.get("KIKO_PLUGIN_DIR") or os.getcwd()).resolve()
        data_env = os.environ.get("KIKO_PLUGIN_DATA_DIR", "").strip()
        self.data_dir = Path(data_env).resolve() if data_env else (self.plugin_dir / ".data")
        self.code_intel = CodeIntelClient(self)
        self.vault = VaultClient(self)
        self.project = ProjectClient(self)

        self._write_lock = threading.Lock()
        self._pending_lock = threading.Lock()
        self._pending_calls: dict[str, queue.Queue[dict[str, Any]]] = {}
        self._seq = 0

        self._tools: dict[str, dict[str, Any]] = {}
        self._context_queries: dict[str, Callable[[dict[str, Any]], Any]] = {}
        self._context_resolvers: dict[str, Callable[[dict[str, Any]], Any]] = {}
        self._commands: dict[str, Callable[[dict[str, Any]], Any]] = {}
        self._hooks: dict[str, Callable[[dict[str, Any]], Any]] = {}
        self._pool = concurrent.futures.ThreadPoolExecutor(max_workers=max(2, workers))

    @property
    def current_context(self) -> dict[str, Any]:
        ctx = _REQUEST_CONTEXT.get()
        if not isinstance(ctx, dict):
            return {}
        return {k: ctx[k] for k in _PUBLIC_CONTEXT_FIELDS if k in ctx}

    @property
    def current_call_token(self) -> str | None:
        ctx = _REQUEST_CONTEXT.get()
        if isinstance(ctx, dict):
            tok = ctx.get("callToken")
            if isinstance(tok, str) and tok.strip():
                return tok.strip()
        return None

    @property
    def settings(self) -> dict[str, Any]:
        raw = os.environ.get("KIKO_PLUGIN_SETTINGS_JSON", "{}")
        try:
            parsed = json.loads(raw)
            return parsed if isinstance(parsed, dict) else {}
        except Exception:
            return {}

    def resolve_cwd(self, params: dict[str, Any] | None = None) -> Path:
        p = params or {}
        raw = p.get("cwd") or p.get("_kikoCwd") or os.getcwd()
        return Path(str(raw)).resolve()

    def resolve_cwd_path(
        self,
        params: dict[str, Any] | None,
        rel_or_abs: str,
        *,
        allow_missing: bool = False,
    ) -> Path:
        if not rel_or_abs or not isinstance(rel_or_abs, str):
            raise ValueError("缺少有效路径参数")
        cwd = self.resolve_cwd(params)
        raw_path = Path(rel_or_abs.strip())
        candidate = (raw_path if raw_path.is_absolute() else (cwd / raw_path)).resolve()
        try:
            candidate.relative_to(cwd)
        except ValueError as exc:
            raise PermissionError(f"路径越出当前工作区边界: {rel_or_abs}") from exc
        if not allow_missing and not candidate.exists():
            raise FileNotFoundError(f"目标路径不存在: {rel_or_abs}")
        return candidate

    def _send(self, payload: dict[str, Any]) -> None:
        line = json.dumps(payload, ensure_ascii=False) + "\n"
        with self._write_lock:
            sys.stdout.write(line)
            sys.stdout.flush()

    def emit_ui_event(self, event_type: str, payload: Any = None) -> None:
        params: dict[str, Any] = {
            "eventType": event_type,
            "payload": {} if payload is None else payload,
        }
        tok = self.current_call_token
        if tok:
            params["_callToken"] = tok
        self._send(
            {
                "jsonrpc": "2.0",
                "method": "notifications/kiko/ui_event",
                "params": params,
            }
        )

    def set_badge(self, badge: bool | int | None) -> None:
        if badge is None or badge is False or badge == 0:
            self.emit_ui_event("clear_badge", {})
        else:
            self.emit_ui_event("set_badge", {"badge": badge})

    def call_host(
        self,
        method: str,
        params: dict[str, Any] | None = None,
        *,
        timeout: float = 5.0,
    ) -> Any:
        q: queue.Queue[dict[str, Any]] = queue.Queue(maxsize=1)
        with self._pending_lock:
            self._seq += 1
            req_id = f"krev_{self._seq}"
            self._pending_calls[req_id] = q
        try:
            self._send(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "method": method,
                    "params": params or {},
                }
            )
            try:
                resp = q.get(timeout=timeout)
            except queue.Empty as exc:
                raise TimeoutError(f"宿主反向查询超时 ({timeout}s): {method}") from exc
            if "error" in resp and resp["error"] is not None:
                err = resp["error"]
                msg = err.get("message") if isinstance(err, dict) else str(err)
                raise RuntimeError(f"宿主反向查询被拒绝 ({method}): {msg}")
            return resp.get("result")
        finally:
            with self._pending_lock:
                self._pending_calls.pop(req_id, None)

    def tool(
        self,
        name: str | None = None,
        *,
        description: str = "",
        schema: dict[str, Any] | None = None,
        ui_only: bool = False,
    ) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
        def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
            tool_name = name or fn.__name__
            input_schema = schema or {"type": "object", "properties": {}}
            self._tools[tool_name] = {
                "name": tool_name,
                "description": description or (fn.__doc__ or "").strip() or tool_name,
                "inputSchema": input_schema,
                "uiOnly": ui_only,
                "handler": fn,
            }
            return fn

        return decorator

    def context_provider(
        self, provider_id: str
    ) -> Callable[[Callable[[dict[str, Any]], Any]], Callable[[dict[str, Any]], Any]]:
        def decorator(fn: Callable[[dict[str, Any]], Any]) -> Callable[[dict[str, Any]], Any]:
            self._context_queries[provider_id] = fn
            return fn

        return decorator

    def context_resolver(
        self, provider_id: str
    ) -> Callable[[Callable[[dict[str, Any]], Any]], Callable[[dict[str, Any]], Any]]:
        def decorator(fn: Callable[[dict[str, Any]], Any]) -> Callable[[dict[str, Any]], Any]:
            self._context_resolvers[provider_id] = fn
            return fn

        return decorator

    def command(
        self, command_id: str
    ) -> Callable[[Callable[[dict[str, Any]], Any]], Callable[[dict[str, Any]], Any]]:
        def decorator(fn: Callable[[dict[str, Any]], Any]) -> Callable[[dict[str, Any]], Any]:
            self._commands[command_id] = fn
            return fn

        return decorator

    def hook(
        self, event: str
    ) -> Callable[[Callable[[dict[str, Any]], Any]], Callable[[dict[str, Any]], Any]]:
        def decorator(fn: Callable[[dict[str, Any]], Any]) -> Callable[[dict[str, Any]], Any]:
            self._hooks[event] = fn
            return fn

        return decorator

    def _format_tool_output(self, out: Any) -> dict[str, Any]:
        if isinstance(out, dict) and isinstance(out.get("content"), list):
            return out
        if isinstance(out, str):
            return {"content": [{"type": "text", "text": out}]}
        text = json.dumps(out, ensure_ascii=False)
        res: dict[str, Any] = {"content": [{"type": "text", "text": text}]}
        if isinstance(out, dict):
            res["structuredContent"] = out
        return res

    def _extract_request_context(self, params: dict[str, Any]) -> dict[str, Any]:
        meta = params.get("_meta")
        ctx: dict[str, Any] = {}
        if isinstance(meta, dict):
            for key in _PUBLIC_CONTEXT_FIELDS:
                if key in meta:
                    ctx[key] = meta[key]
        for key in _PUBLIC_CONTEXT_FIELDS:
            if key not in ctx or ctx.get(key) is None:
                val = params.get(key)
                if val is not None:
                    ctx[key] = val
        return ctx

    def _handle_request(self, req_id: Any, method: str, params: dict[str, Any]) -> None:
        ctx_token = _REQUEST_CONTEXT.set(self._extract_request_context(params))
        secrets_token = _REQUEST_SECRETS.set([])
        try:
            if method == "initialize":
                result: Any = {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": self.name, "version": self.version},
                }
            elif method == "tools/list":
                public_tools = [
                    {
                        "name": spec["name"],
                        "description": spec["description"],
                        "inputSchema": spec["inputSchema"],
                    }
                    for spec in self._tools.values()
                    if not spec["uiOnly"] and not spec["name"].startswith("kiko/")
                ]
                result = {"tools": public_tools}
            elif method == "tools/call":
                tname = str(params.get("name") or "")
                spec = self._tools.get(tname)
                if spec is None:
                    raise KeyError(f"未知的插件工具: {tname}")
                args = params.get("arguments")
                call_args = args if isinstance(args, dict) else {}
                try:
                    raw_out = spec["handler"](call_args)
                    result = self._format_tool_output(raw_out)
                except Exception as tool_err:
                    safe_msg = _sanitize_error_text(str(tool_err))
                    sys.stderr.write(
                        f"[tool:{tname}] {type(tool_err).__name__}: {safe_msg}\n"
                    )
                    sys.stderr.flush()
                    result = {
                        "isError": True,
                        "content": [{"type": "text", "text": safe_msg}],
                    }
            elif method == "kiko/context.query":
                pid = str(params.get("providerId") or "")
                fn = self._context_queries.get(pid)
                if fn is None:
                    result = {"items": []}
                else:
                    out = fn(params)
                    result = {"items": out} if isinstance(out, list) else (out or {"items": []})
            elif method == "kiko/context.resolve":
                pid = str(params.get("providerId") or "")
                fn = self._context_resolvers.get(pid)
                if fn is None:
                    result = {"content": ""}
                else:
                    out = fn(params)
                    result = {"content": out} if isinstance(out, str) else (out or {"content": ""})
            elif method == "kiko/command.execute":
                cid = str(params.get("commandId") or "")
                fn = self._commands.get(cid)
                if fn is None:
                    result = {}
                else:
                    out = fn(params)
                    result = {"additionalContext": out} if isinstance(out, str) else (out or {})
            elif method.startswith("kiko/hook."):
                ev = method[len("kiko/hook.") :]
                fn = self._hooks.get(ev)
                result = (fn(params) or {}) if fn is not None else {}
            else:
                self._send(
                    {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "error": {"code": -32601, "message": f"Method not found: {method}"},
                    }
                )
                return

            self._send({"jsonrpc": "2.0", "id": req_id, "result": result})
        except Exception as exc:
            safe_msg = _sanitize_error_text(str(exc))
            sys.stderr.write(f"[rpc:{method}] {type(exc).__name__}: {safe_msg}\n")
            sys.stderr.flush()
            self._send(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32000, "message": safe_msg},
                }
            )
        finally:
            _REQUEST_SECRETS.reset(secrets_token)
            _REQUEST_CONTEXT.reset(ctx_token)

    def run(self) -> None:
        try:
            for raw_line in sys.stdin:
                line = raw_line.strip()
                if not line:
                    continue
                try:
                    msg = json.loads(line)
                except Exception:
                    continue
                if not isinstance(msg, dict):
                    continue

                method = msg.get("method")
                msg_id = msg.get("id")

                if method is None and msg_id is not None:
                    key = str(msg_id)
                    with self._pending_lock:
                        waiter = self._pending_calls.get(key)
                    if waiter is not None:
                        waiter.put_nowait(msg)
                    continue

                if isinstance(method, str) and msg_id is not None:
                    raw_params = msg.get("params")
                    params = raw_params if isinstance(raw_params, dict) else {}
                    self._pool.submit(self._handle_request, msg_id, method, params)
        finally:
            self._pool.shutdown(wait=False, cancel_futures=True)
