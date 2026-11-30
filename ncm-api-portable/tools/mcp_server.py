#!/usr/bin/env python3
"""Minimal MCP (Model Context Protocol) server over stdio — Python standard library only.

Exposes ncm_search, ncm_show, ncm_call to any MCP client (Claude Desktop/Code, LM Studio,
Open WebUI via mcpo, Continue, Cline, Cherry Studio, LibreChat, ...).

Example client config:
{
  "mcpServers": {
    "ncm": {
      "command": "python3",
      "args": ["/opt/ncm-api-portable/tools/mcp_server.py"],
      "env": {"NCM_BASE_URL": "https://ncm.corp.local:8060", "NCM_API_KEY": "...",
              "NCM_INSECURE": "1", "NCM_READ_ONLY": "1"}
    }
  }
}
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncm_tools import dispatch  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = json.load(open(os.path.join(HERE, "tool_schemas.json"), encoding="utf-8"))
PROMPT = open(os.path.join(HERE, "..", "SYSTEM_PROMPT.md"), encoding="utf-8").read()
PROTOCOL = "2024-11-05"


def send(msg):
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def result(mid, res):
    send({"jsonrpc": "2.0", "id": mid, "result": res})


def error(mid, code, message):
    send({"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}})


def handle(req):
    mid, method, params = req.get("id"), req.get("method"), req.get("params") or {}
    if method == "initialize":
        result(mid, {
            "protocolVersion": params.get("protocolVersion", PROTOCOL),
            "capabilities": {"tools": {}, "prompts": {}},
            "serverInfo": {"name": "manageengine-ncm-api", "version": "1.0.0"},
            "instructions": PROMPT,
        })
    elif method in ("notifications/initialized", "notifications/cancelled"):
        return
    elif method == "ping":
        result(mid, {})
    elif method == "tools/list":
        result(mid, {"tools": [{"name": t["name"], "description": t["description"],
                                "inputSchema": t["parameters"]} for t in TOOLS]})
    elif method == "tools/call":
        name = params.get("name")
        text = dispatch(name, params.get("arguments") or {})
        is_err = text.startswith(("[FAILED", "Unknown tool", "Bad arguments")) or text.endswith("timed out")
        result(mid, {"content": [{"type": "text", "text": text}], "isError": is_err})
    elif method == "prompts/list":
        result(mid, {"prompts": [{"name": "ncm-assistant", "description": "NCM REST API assistant instructions"}]})
    elif method == "prompts/get":
        result(mid, {"description": "NCM REST API assistant instructions",
                     "messages": [{"role": "user", "content": {"type": "text", "text": PROMPT}}]})
    elif mid is not None:
        error(mid, -32601, f"Method not found: {method}")


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except ValueError:
            error(None, -32700, "Parse error")
            continue
        try:
            handle(req)
        except Exception as e:  # keep the server alive
            if req.get("id") is not None:
                error(req["id"], -32603, f"Internal error: {e}")


if __name__ == "__main__":
    main()
