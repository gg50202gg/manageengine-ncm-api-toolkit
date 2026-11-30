#!/usr/bin/env python3
"""Interactive terminal chat that connects any OpenAI-compatible LLM endpoint to the NCM tools.

Works with Ollama, vLLM, LM Studio, LocalAI, llama.cpp server, Azure/OpenAI — anything that
implements /v1/chat/completions with tool calling. Standard library only.

    export LLM_BASE_URL=http://localhost:11434/v1      # Ollama example
    export LLM_MODEL=qwen2.5:32b                       # any model that supports tool calling
    export LLM_API_KEY=none                            # if your endpoint needs one
    export NCM_BASE_URL=https://ncm.corp.local:8060
    export NCM_API_KEY=...                             # NCM key (never typed into the chat)
    export NCM_INSECURE=1                              # self-signed cert
    export NCM_READ_ONLY=1                             # recommended to start with
    python3 openai_agent_example.py
"""
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ncm_tools import dispatch  # noqa: E402

BASE = os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1").rstrip("/")
MODEL = os.environ.get("LLM_MODEL", "qwen2.5:32b")
KEY = os.environ.get("LLM_API_KEY", "none")
TOOLS = json.load(open(os.path.join(HERE, "openai-tools.json"), encoding="utf-8"))
SYSTEM = open(os.path.join(HERE, "..", "SYSTEM_PROMPT.md"), encoding="utf-8").read()


def chat(messages):
    body = json.dumps({"model": MODEL, "messages": messages, "tools": TOOLS, "temperature": 0.2}).encode()
    req = urllib.request.Request(f"{BASE}/chat/completions", data=body,
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {KEY}"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read())["choices"][0]["message"]


def main():
    messages = [{"role": "system", "content": SYSTEM}]
    print(f"NCM assistant using {MODEL} @ {BASE}. Ctrl-D to quit.")
    while True:
        try:
            user = input("\nyou> ").strip()
        except EOFError:
            break
        if not user:
            continue
        messages.append({"role": "user", "content": user})
        for _ in range(12):  # max tool rounds per user turn
            msg = chat(messages)
            messages.append(msg)
            calls = msg.get("tool_calls") or []
            if not calls:
                print(f"\nassistant> {msg.get('content', '')}")
                break
            for c in calls:
                name, args = c["function"]["name"], c["function"].get("arguments") or "{}"
                print(f"  [tool] {name} {args}")
                out = dispatch(name, args)
                messages.append({"role": "tool", "tool_call_id": c.get("id", name), "content": out})


if __name__ == "__main__":
    main()
