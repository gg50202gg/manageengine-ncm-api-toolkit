#!/usr/bin/env python3
"""Tool functions for any LLM platform (OpenAI-style function calling, MCP, Open WebUI, custom agents).

Each function returns a plain string to hand back to the model. They wrap scripts/ncm_api.py,
so behaviour (search ranking, safety checks, error detection) is identical everywhere.

Python use:
    from ncm_tools import dispatch
    result_text = dispatch("ncm_search", {"keywords": "backup failure"})

CLI use (handy for wiring into other systems or testing):
    python3 ncm_tools.py ncm_search '{"keywords": "unmanaged devices"}'
    python3 ncm_tools.py ncm_show   '{"api": "backupstatus"}'
    python3 ncm_tools.py ncm_call   '{"api": "getdevicecount"}'

Environment (set on the machine that runs the tools, never in the chat):
    NCM_BASE_URL   e.g. https://ncm.corp.local:8060
    NCM_API_KEY    NCM REST API key
    NCM_INSECURE   1 = skip TLS verification (self-signed cert)
    NCM_READ_ONLY  1 = block every API that changes data
    NCM_MAX_CHARS  cap on text returned to the model (default 12000)
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "ncm_api.py")


def _max_chars():
    try:
        return int(os.environ.get("NCM_MAX_CHARS", "12000"))
    except ValueError:
        return 12000


def _run(argv, timeout=120):
    p = subprocess.run([sys.executable, "-I", SCRIPT] + argv, capture_output=True, text=True, timeout=timeout)
    out = (p.stdout or "").strip()
    err = (p.stderr or "").strip()
    text = out
    if err:
        text = f"{err}\n{out}" if out else err
    return p.returncode, text


def _cap(text, limit=None):
    limit = limit or _max_chars()
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n... [truncated: {len(text)} chars total. Narrow the query (rows/page/filters) or ask for a summary.]"


def ncm_search(keywords, category=None, limit=10):
    if isinstance(keywords, str):
        keywords = keywords.split()
    argv = ["search", *keywords, "--limit", str(int(limit))]
    if category:
        argv += ["--category", category]
    return _run(argv)[1]


def ncm_show(api, full=False):
    argv = ["show", api]
    if full:
        argv.append("--full")
    return _cap(_run(argv)[1])


def ncm_call(api, params=None, confirm=False, method=None):
    argv = ["call", api]
    if isinstance(params, str):
        try:
            params = json.loads(params) if params.strip() else {}
        except ValueError:
            return "params must be a JSON object like {\"rows\": 100, \"page\": 1}"
    for k, v in (params or {}).items():
        if isinstance(v, (list, dict)):
            v = json.dumps(v, ensure_ascii=False, separators=(",", ":"))
        elif isinstance(v, bool):
            v = "true" if v else "false"
        argv.append(f"{k}={v}")
    if confirm:
        argv.append("--yes")
    if method:
        argv += ["--method", method]
    if os.environ.get("NCM_INSECURE", "").lower() in ("1", "true", "yes"):
        argv.append("--insecure")
    code, text = _run(argv)
    if code != 0:
        text = f"[FAILED exit {code}]\n{text}"
    return _cap(text)


FUNCS = {"ncm_search": ncm_search, "ncm_show": ncm_show, "ncm_call": ncm_call}


def dispatch(name, args):
    """Run a tool call. `args` may be a dict or a JSON string. Always returns a string."""
    if name not in FUNCS:
        return f"Unknown tool {name}. Available: {', '.join(FUNCS)}"
    if isinstance(args, str):
        args = json.loads(args or "{}")
    try:
        return FUNCS[name](**(args or {}))
    except TypeError as e:
        return f"Bad arguments for {name}: {e}"
    except subprocess.TimeoutExpired:
        return f"{name} timed out"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    print(dispatch(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "{}"))
