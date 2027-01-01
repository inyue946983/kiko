// Zero-dependency Kiko Plugin stdio MCP & Host Extension Bus micro-SDK (Node.js 20+ ESM stdlib).
import { AsyncLocalStorage } from "node:async_hooks";
import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";

const DEFAULT_VAULT_TIMEOUT_MS = 240_000;
const MIN_REDACTED_SECRET_LEN = 6;
const PUBLIC_CONTEXT_FIELDS = ["projectId", "projectRootPath", "workspaceId", "cwd", "callToken"];
// Private per-request secret redaction store completely isolated from public `currentContext`.
const REQUEST_SECRETS_ALS = new AsyncLocalStorage();

function extractArrayPayload(res, key) {
  if (Array.isArray(res?.[key])) return res[key];
  return Array.isArray(res) ? res : [];
}

function resolveVaultExecTimeout(rawExecMs, fallbackTimeoutMs) {
  const baseMs = Number(fallbackTimeoutMs) || DEFAULT_VAULT_TIMEOUT_MS;
  if (rawExecMs === undefined) return baseMs;
  const execMs = Number(rawExecMs);
  if (Number.isFinite(execMs) && execMs > 0) {
    return Math.max(baseMs, 180_000 + execMs + 30_000);
  }
  return baseMs;
}

function buildVaultExecParams(callToken, src) {
  const params = {
    callToken,
    command: String(src.command || ""),
    args: Array.isArray(src.args) ? src.args : [],
    envRefs: src.envRefs && typeof src.envRefs === "object" ? src.envRefs : {},
  };
  if (src.cwd !== undefined) params.cwd = src.cwd;
  if (src.env && typeof src.env === "object") params.env = src.env;
  if (src.stdin !== undefined) params.stdin = src.stdin;
  if (src.timeoutMs !== undefined) params.timeoutMs = Number(src.timeoutMs);
  return params;
}

export class KikoPluginServer {
  constructor(nameOrOpts = {}, maybeVersion = "0.1.0") {
    const opts =
      typeof nameOrOpts === "string"
        ? { name: nameOrOpts, version: maybeVersion }
        : nameOrOpts || {};
    this.pluginId = process.env.KIKO_PLUGIN_ID || opts.name || "kiko-plugin";
    this.name = opts.name || this.pluginId;
    this.version = opts.version || "0.1.0";
    this.pluginDir = path.resolve(process.env.KIKO_PLUGIN_DIR || process.cwd());
    this.dataDir = process.env.KIKO_PLUGIN_DATA_DIR
      ? path.resolve(process.env.KIKO_PLUGIN_DATA_DIR)
      : path.join(this.pluginDir, ".data");

    this._seq = 0;
    this._pending = new Map();
    this._tools = new Map();
    this._contextProviders = new Map();
    this._commands = new Map();
    this._hooks = new Map();
    this._reqContext = new AsyncLocalStorage();

    this.codeIntel = {
      workspaceSymbols: (query, { limit = 50, cwd } = {}) =>
        this.callHost("kiko/host/code_intel.workspaceSymbols", {
          query,
          limit,
          ...(cwd ? { cwd } : {}),
        }),
      documentSymbols: (filePath, { cwd } = {}) =>
        this.callHost("kiko/host/code_intel.documentSymbols", {
          path: filePath,
          ...(cwd ? { cwd } : {}),
        }),
      definition: (filePath, line, column, { cwd } = {}) =>
        this.callHost("kiko/host/code_intel.definition", {
          path: filePath,
          line,
          column,
          ...(cwd ? { cwd } : {}),
        }),
      references: (filePath, line, column, { cwd } = {}) =>
        this.callHost("kiko/host/code_intel.references", {
          path: filePath,
          line,
          column,
          ...(cwd ? { cwd } : {}),
        }),
      hover: (filePath, line, column, { cwd } = {}) =>
        this.callHost("kiko/host/code_intel.hover", {
          path: filePath,
          line,
          column,
          ...(cwd ? { cwd } : {}),
        }),
    };

    const requireCallToken = (explicit) => {
      const tok = String(explicit || this.currentCallToken || "").trim();
      if (!tok) {
        throw new Error("缺少在途 callToken，无法访问宿主扩展桥接接口");
      }
      return tok;
    };

    this.vault = {
      list: async (queryOpts = {}, { timeoutMs = DEFAULT_VAULT_TIMEOUT_MS } = {}) => {
        const src = queryOpts || {};
        const callToken = requireCallToken(src.callToken);
        const params = { callToken };
        if (src.kind) params.kind = src.kind;
        if (src.tag) params.tag = src.tag;
        if (src.query) params.query = src.query;
        const res = await this.callHost("kiko/host/vault.list", params, { timeoutMs });
        return extractArrayPayload(res, "entries");
      },
      exec: async (execOpts = {}, { timeoutMs = DEFAULT_VAULT_TIMEOUT_MS } = {}) => {
        const src = execOpts || {};
        const callToken = requireCallToken(src.callToken);
        const params = buildVaultExecParams(callToken, src);
        const effectiveTimeoutMs = resolveVaultExecTimeout(src.timeoutMs, timeoutMs);
        return this.callHost("kiko/host/vault.exec", params, { timeoutMs: effectiveTimeoutMs });
      },
      resolve: async (
        refs = [],
        { callToken: explicitToken, timeoutMs = DEFAULT_VAULT_TIMEOUT_MS } = {},
      ) => {
        const callToken = requireCallToken(explicitToken);
        const res = await this.callHost(
          "kiko/host/vault.resolve",
          { callToken, refs: Array.isArray(refs) ? refs : [] },
          { timeoutMs },
        );
        const values = res?.values && typeof res.values === "object" ? res.values : {};
        this._recordRequestSecrets(values);
        return values;
      },
    };

    this.project = {
      getResources: async ({ callToken: explicitToken, timeoutMs = 10_000 } = {}) => {
        const callToken = requireCallToken(explicitToken);
        const res = await this.callHost(
          "kiko/host/project.getResources",
          { callToken },
          { timeoutMs },
        );
        return extractArrayPayload(res, "resources");
      },
      setResources: async (items = [], { callToken: explicitToken, timeoutMs = 10_000 } = {}) => {
        const callToken = requireCallToken(explicitToken);
        const res = await this.callHost(
          "kiko/host/project.setResources",
          { callToken, items: Array.isArray(items) ? items : [] },
          { timeoutMs },
        );
        return extractArrayPayload(res, "resources");
      },
    };
  }

  get currentContext() {
    const store = this._reqContext.getStore();
    if (!store || typeof store !== "object") return {};
    const out = {};
    for (const key of PUBLIC_CONTEXT_FIELDS) {
      if (Object.prototype.hasOwnProperty.call(store, key)) {
        out[key] = store[key];
      }
    }
    return out;
  }

  get currentCallToken() {
    const tok = this._reqContext.getStore()?.callToken;
    return typeof tok === "string" && tok.trim() ? tok.trim() : null;
  }

  get settings() {
    try {
      const parsed = JSON.parse(process.env.KIKO_PLUGIN_SETTINGS_JSON || "{}");
      return parsed && typeof parsed === "object" && !Array.isArray(parsed) ? parsed : {};
    } catch {
      return {};
    }
  }

  resolveCwd(params = {}) {
    const raw = params?.cwd || params?._kikoCwd || process.cwd();
    return fs.realpathSync(String(raw));
  }

  resolveCwdPath(params, relOrAbs, { allowMissing = false } = {}) {
    if (!relOrAbs || typeof relOrAbs !== "string") {
      throw new Error("缺少有效路径参数");
    }
    const cwd = this.resolveCwd(params);
    const candidate = path.resolve(cwd, relOrAbs.trim());
    let target = null;
    if (fs.existsSync(candidate)) {
      target = fs.realpathSync(candidate);
    } else if (allowMissing) {
      target = path.join(fs.realpathSync(path.dirname(candidate)), path.basename(candidate));
    }
    if (!target) {
      throw new Error(`目标路径不存在: ${relOrAbs}`);
    }
    const rel = path.relative(cwd, target);
    if (rel.startsWith("..") || path.isAbsolute(rel)) {
      throw new Error(`路径越出当前工作区边界: ${relOrAbs}`);
    }
    return target;
  }

  _send(payload) {
    process.stdout.write(`${JSON.stringify(payload)}\n`);
  }

  log(...parts) {
    process.stderr.write(
      `${parts.map((p) => (typeof p === "string" ? p : JSON.stringify(p))).join(" ")}\n`,
    );
  }

  emitUiEvent(eventType, payload = {}) {
    const params = { eventType, payload: payload ?? {} };
    const callToken = this.currentCallToken;
    if (callToken) {
      params._callToken = callToken;
    }
    this._send({
      jsonrpc: "2.0",
      method: "notifications/kiko/ui_event",
      params,
    });
  }

  setBadge(badge) {
    if (badge === null || badge === undefined || badge === false || badge === 0) {
      this.emitUiEvent("clear_badge", {});
    } else {
      this.emitUiEvent("set_badge", { badge });
    }
  }

  callHost(method, params = {}, { timeoutMs = 5000 } = {}) {
    const reqId = `krev_${++this._seq}`;
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        this._pending.delete(reqId);
        reject(new Error(`宿主反向查询超时 (${timeoutMs}ms): ${method}`));
      }, timeoutMs);
      this._pending.set(reqId, { resolve, reject, timer });
      this._send({ jsonrpc: "2.0", id: reqId, method, params });
    });
  }

  tool(name, optsOrFn, maybeFn) {
    const fn = typeof optsOrFn === "function" ? optsOrFn : maybeFn;
    const opts = typeof optsOrFn === "object" && optsOrFn ? optsOrFn : {};
    this._tools.set(name, {
      name,
      description: opts.description || name,
      inputSchema: opts.schema || { type: "object", properties: {} },
      uiOnly: Boolean(opts.uiOnly),
      handler: fn,
    });
    return this;
  }

  contextProvider(providerId, { query, resolve } = {}) {
    const prev = this._contextProviders.get(providerId) || {};
    this._contextProviders.set(providerId, {
      query: query || prev.query,
      resolve: resolve || prev.resolve,
    });
    return this;
  }

  contextQuery(providerId, query) {
    return this.contextProvider(providerId, { query });
  }

  contextResolve(providerId, resolve) {
    return this.contextProvider(providerId, { resolve });
  }

  command(commandId, fn) {
    this._commands.set(commandId, fn);
    return this;
  }

  hook(event, fn) {
    this._hooks.set(event, fn);
    return this;
  }

  _formatToolOutput(out) {
    if (out && typeof out === "object" && Array.isArray(out.content)) return out;
    if (typeof out === "string") return { content: [{ type: "text", text: out }] };
    const text = JSON.stringify(out ?? null);
    const res = { content: [{ type: "text", text }] };
    if (out && typeof out === "object" && !Array.isArray(out)) {
      res.structuredContent = out;
    }
    return res;
  }

  _listPublicTools() {
    const tools = [];
    for (const spec of this._tools.values()) {
      if (!spec.uiOnly && !spec.name.startsWith("kiko/")) {
        tools.push({
          name: spec.name,
          description: spec.description,
          inputSchema: spec.inputSchema,
        });
      }
    }
    return { tools };
  }

  _recordRequestSecrets(values) {
    const bag = REQUEST_SECRETS_ALS.getStore();
    if (!Array.isArray(bag)) return;
    for (const val of Object.values(values || {})) {
      if (typeof val === "string" && val.length >= MIN_REDACTED_SECRET_LEN && !bag.includes(val)) {
        bag.push(val);
      }
    }
  }

  _sanitizeErrorText(text) {
    let out = String(text ?? "");
    if (!out) return out;
    const bag = REQUEST_SECRETS_ALS.getStore();
    if (!Array.isArray(bag) || bag.length === 0) return out;
    const ordered = [...bag].sort((a, b) => b.length - a.length);
    for (const secret of ordered) {
      if (
        typeof secret === "string" &&
        secret.length >= MIN_REDACTED_SECRET_LEN &&
        out.includes(secret)
      ) {
        out = out.split(secret).join("[REDACTED]");
      }
    }
    return out;
  }

  async _callTool(params) {
    const tname = String(params?.name || "");
    const spec = this._tools.get(tname);
    if (!spec) throw new Error(`未知的插件工具: ${tname}`);
    try {
      const out = await spec.handler(params?.arguments || {});
      return this._formatToolOutput(out);
    } catch (err) {
      const name = err instanceof Error ? err.name : "Error";
      const rawMsg = err instanceof Error ? err.message : String(err);
      const safeMsg = this._sanitizeErrorText(rawMsg);
      process.stderr.write(`[tool:${tname}] ${name}: ${safeMsg}\n`);
      return { isError: true, content: [{ type: "text", text: safeMsg }] };
    }
  }

  async _runContextQuery(params) {
    const entry = this._contextProviders.get(String(params?.providerId || ""));
    const out = entry?.query ? await entry.query(params) : [];
    return Array.isArray(out) ? { items: out } : out || { items: [] };
  }

  async _runContextResolve(params) {
    const entry = this._contextProviders.get(String(params?.providerId || ""));
    const out = entry?.resolve ? await entry.resolve(params) : "";
    return typeof out === "string" ? { content: out } : out || { content: "" };
  }

  async _runCommand(params) {
    const fn = this._commands.get(String(params?.commandId || ""));
    const out = fn ? await fn(params) : {};
    return typeof out === "string" ? { additionalContext: out } : out || {};
  }

  async _dispatchBusMethod(method, params) {
    if (method === "kiko/context.query") return this._runContextQuery(params);
    if (method === "kiko/context.resolve") return this._runContextResolve(params);
    if (method === "kiko/command.execute") return this._runCommand(params);
    if (method.startsWith("kiko/hook.")) {
      const fn = this._hooks.get(method.slice("kiko/hook.".length));
      return fn ? (await fn(params)) || {} : {};
    }
    return undefined;
  }

  async _dispatchMethod(method, params) {
    if (method === "initialize") {
      return {
        protocolVersion: "2024-11-05",
        capabilities: { tools: {} },
        serverInfo: { name: this.name, version: this.version },
      };
    }
    if (method === "tools/list") return this._listPublicTools();
    if (method === "tools/call") return this._callTool(params);
    return this._dispatchBusMethod(method, params);
  }

  _extractRequestContext(params) {
    const srcMeta = params && typeof params._meta === "object" && params._meta ? params._meta : {};
    const out = {};
    for (const key of PUBLIC_CONTEXT_FIELDS) {
      if (Object.prototype.hasOwnProperty.call(srcMeta, key)) {
        out[key] = srcMeta[key];
      }
    }
    for (const key of PUBLIC_CONTEXT_FIELDS) {
      if (
        (out[key] === undefined || out[key] === null) &&
        params &&
        params[key] !== undefined &&
        params[key] !== null
      ) {
        out[key] = params[key];
      }
    }
    return out;
  }

  async _handleRequest(id, method, params) {
    const reqCtx = this._extractRequestContext(params);
    const secretBag = [];
    try {
      const result = await REQUEST_SECRETS_ALS.run(secretBag, () =>
        this._reqContext.run(reqCtx, () => this._dispatchMethod(method, params)),
      );
      if (result === undefined) {
        this._send({
          jsonrpc: "2.0",
          id,
          error: { code: -32601, message: `Method not found: ${method}` },
        });
        return;
      }
      this._send({ jsonrpc: "2.0", id, result });
    } catch (err) {
      const name = err instanceof Error ? err.name : "Error";
      const rawMsg = err instanceof Error ? err.message : String(err);
      const safeMsg = REQUEST_SECRETS_ALS.run(secretBag, () => this._sanitizeErrorText(rawMsg));
      process.stderr.write(`[rpc:${method}] ${name}: ${safeMsg}\n`);
      this._send({
        jsonrpc: "2.0",
        id,
        error: { code: -32000, message: safeMsg },
      });
    }
  }

  _handleResponse(msg) {
    const entry = this._pending.get(String(msg.id));
    if (!entry) return;
    clearTimeout(entry.timer);
    this._pending.delete(String(msg.id));
    if (msg.error) {
      entry.reject(new Error(msg.error?.message || JSON.stringify(msg.error)));
    } else {
      entry.resolve(msg.result);
    }
  }

  run() {
    const rl = readline.createInterface({ input: process.stdin, terminal: false });
    rl.on("line", (raw) => {
      const line = raw.trim();
      if (!line) return;
      let msg;
      try {
        msg = JSON.parse(line);
      } catch {
        return;
      }
      if (!msg || typeof msg !== "object") return;
      if (msg.method === undefined && msg.id !== undefined && msg.id !== null) {
        this._handleResponse(msg);
      } else if (typeof msg.method === "string" && msg.id !== undefined && msg.id !== null) {
        void this._handleRequest(msg.id, msg.method, msg.params || {});
      }
    });
  }
}
