"""zongyuan-root-sync MCP stdio 服务（JSON-RPC 2.0，零外部依赖）。

工具（全部只读，除 push_diff 外不写任何数据）：
- push_diff      内核差量算子 rootsync.push_diff.v1
- catalog_query  读取道统算子目录 JSON（默认取本机部署路径，可用参数/环境变量覆盖）
- truth_read     列出或读取真值缓存 JSON 文件（默认取本机部署路径，可用参数/环境变量覆盖）

启动：python3 mcp_server.py（仓库内薄包装）或 zongyuan-root-sync（PyPI 安装后）
协议：initialize / tools/list / tools/call
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

SERVER_INFO = {"name": "zongyuan_root_sync", "version": "0.2.0"}

DEFAULT_CATALOG = "/www/wwwroot/huodouai.com/daotong/daotong-catalog.json"
DEFAULT_TRUTH_DIR = "/root/zongyuan-yuanji/var/truth-cache/var/truth"
MAX_READ_CHARS = 60000


def _reply(req_id, result):
    return json.dumps({"jsonrpc": "2.0", "id": req_id, "result": result}, ensure_ascii=False)


def _error(req_id, code, message):
    return json.dumps({"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}, ensure_ascii=False)


def _tool_push_diff(args: dict):
    from .core import push_diff

    return push_diff(args.get("local") or {}, args.get("remote") or {})


def _tool_catalog_query(args: dict):
    path = args.get("path") or os.environ.get("DAOTONG_CATALOG_PATH") or DEFAULT_CATALOG
    p = Path(path)
    if not p.is_file():
        return {"ok": False, "error": f"catalog not found: {path}"}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": f"catalog parse failed: {exc}"}
    keyword = args.get("keyword")
    if keyword and isinstance(data, dict):
        needle = str(keyword).lower()
        hits = {}
        for key, value in data.items():
            text = json.dumps(value, ensure_ascii=False).lower() if not isinstance(value, str) else value.lower()
            if needle in key.lower() or needle in text:
                hits[key] = value
        data = hits
    return {"ok": True, "path": str(p), "data": data}


def _tool_truth_read(args: dict):
    base = args.get("base_dir") or os.environ.get("TRUTH_CACHE_PATH") or DEFAULT_TRUTH_DIR
    basep = Path(base)
    if not basep.is_dir():
        return {"ok": False, "error": f"truth dir not found: {base}"}
    name = args.get("name")
    if not name:
        files = sorted(f.name for f in basep.glob("*.json"))
        return {"ok": True, "base_dir": str(basep), "files": files}
    if "/" in name or ".." in name or name.startswith("."):
        return {"ok": False, "error": "invalid file name"}
    p = basep / name
    if not p.is_file():
        return {"ok": False, "error": f"file not found: {name}"}
    text = p.read_text(encoding="utf-8")
    truncated = len(text) > MAX_READ_CHARS
    if truncated:
        text = text[:MAX_READ_CHARS]
    try:
        content = json.loads(text)
    except Exception:  # noqa: BLE001
        return {"ok": True, "name": name, "content": text, "truncated": truncated}
    return {"ok": True, "name": name, "content": content, "truncated": truncated}


TOOLS_META = {
    "push_diff": {
        "desc": "计算内核差量（rootsync.push_diff.v1）",
        "schema": {
            "type": "object",
            "properties": {"local": {"type": "object"}, "remote": {"type": "object"}},
            "required": ["local", "remote"],
        },
    },
    "catalog_query": {
        "desc": "读取道统算子目录（只读；可用 keyword 过滤）",
        "schema": {
            "type": "object",
            "properties": {"path": {"type": "string"}, "keyword": {"type": "string"}},
        },
    },
    "truth_read": {
        "desc": "列出或读取真值缓存 JSON（只读；不带 name 时列出文件清单）",
        "schema": {
            "type": "object",
            "properties": {"name": {"type": "string"}, "base_dir": {"type": "string"}},
        },
    },
}

DISPATCH = {
    "push_diff": _tool_push_diff,
    "catalog_query": _tool_catalog_query,
    "truth_read": _tool_truth_read,
}


def handle(req: dict) -> str:
    method = req.get("method", "")
    req_id = req.get("id")
    if method == "initialize":
        return _reply(req_id, {
            "protocolVersion": req.get("params", {}).get("protocolVersion", "2024-11-05"),
            "capabilities": {"tools": {}},
            "serverInfo": SERVER_INFO,
        })
    if method == "notifications/initialized":
        return ""
    if method == "tools/list":
        tools = [
            {"name": name, "description": meta["desc"], "inputSchema": meta["schema"]}
            for name, meta in TOOLS_META.items()
        ]
        return _reply(req_id, {"tools": tools})
    if method == "tools/call":
        params = req.get("params") or {}
        name = params.get("name", "")
        args = params.get("arguments") or {}
        fn = DISPATCH.get(name)
        if fn is None:
            return _error(req_id, -32601, f"unknown tool: {name}")
        try:
            result = fn(args)
        except Exception as exc:  # noqa: BLE001
            return _reply(req_id, {"content": [{"type": "text", "text": f"tool error: {exc}"}], "isError": True})
        return _reply(req_id, {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False)}]})
    if method == "ping":
        return _reply(req_id, {})
    return _error(req_id, -32601, f"unknown method: {method}")


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:  # noqa: BLE001
            continue
        out = handle(req)
        if out:
            sys.stdout.write(out + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
