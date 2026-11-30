#!/usr/bin/env python3
"""ManageEngine Network Configuration Manager (NCM) REST API helper.

Subcommands
  search <keywords...>   Find APIs by keyword (title, endpoint, path, description, param names)
  show <endpoint|anchor> Print full spec: description, params, example URL, grid columns, sample response
  call <endpoint|anchor> [KEY=VALUE ...]  Call the NCM server

Environment
  NCM_BASE_URL   e.g. https://ncm.example.local:8060  (default http://localhost:8060)
  NCM_API_KEY    the NCM REST API key (Settings > General > REST API, or user profile)
  NCM_READ_ONLY  set to 1 to block every API that changes data, even with --yes

Only Python standard library is used.
"""
import argparse
import json
import os
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "ncm-api-full.json")

# GET endpoints that nonetheless change server state
MUTATING_GET = {"stopCveSearchTool", "saveandTestResult"}


def load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def is_mutating(api):
    return api["method"] != "GET" or api["endpoint"] in MUTATING_GET


def param_names(api):
    return [p.get("Param Name", "") for p in api["params"] if isinstance(p, dict)]


def resolve(apis, key, path=None):
    """Match by anchor (unique), endpoint name, or path. Returns list of candidates."""
    k = key.strip().lstrip("#")
    hits = [a for a in apis if a["anchor"].lower() == k.lower()]
    if hits:
        return hits
    hits = [a for a in apis if a["endpoint"].lower() == k.lower() or a["path"].lower() == k.lower()
            or a["path"].lower().endswith("/" + k.lower())]
    if path:
        hits = [a for a in hits if a["path"] == path]
    return hits


def cmd_search(args):
    apis = load()
    terms = [t.lower() for t in args.keywords]
    scored = []
    for a in apis:
        title, ep = a["title"].lower(), a["endpoint"].lower()
        hay_strong = f"{title} {ep} {a['path'].lower()}"
        hay_weak = f"{a['description'].lower()} {' '.join(param_names(a)).lower()} {a['category'].lower()}"
        score = 0
        for t in terms:
            if t in hay_strong:
                score += 3
            elif t in hay_weak:
                score += 1
            else:
                score -= 2
        if args.category and args.category.lower() not in a["category"].lower():
            continue
        if score > 0:
            scored.append((score, a))
    scored.sort(key=lambda x: -x[0])
    if not scored:
        print("No match. Try other keywords (English, e.g. backup, compliance, unmanaged, configlet).")
        return
    for s, a in scored[: args.limit]:
        flag = " [CHANGES DATA]" if is_mutating(a) else ""
        dep = " [DEPRECATED]" if a.get("deprecated") else ""
        print(f"{a['anchor']:<40} {a['method']:<5} {a['path']}{flag}{dep}")
        print(f"    {a['category']} / {a['title']} — {a['description'][:140].replace(chr(10), ' ')}")


def cmd_show(args):
    apis = load()
    hits = resolve(apis, args.api)
    if not hits:
        sys.exit(f"Unknown API '{args.api}'. Use: search <keywords>")
    for a in hits[: 1 if args.first else len(hits)]:
        print(f"# {a['title']}  ({a['category']})")
        print(f"anchor: {a['anchor']}\nendpoint: {a['endpoint']}\nmethod: {a['method']}\npath: {a['path']}")
        print(f"changes data: {'YES' if is_mutating(a) else 'no'}{'   DEPRECATED' if a.get('deprecated') else ''}")
        print(f"doc: {a['doc']}\n\n{a['description']}\n\nexample: {a['url']}\n\nparams:")
        for p in a["params"]:
            if isinstance(p, dict):
                desc = p.get("Description", "").replace("\n", " ")
                if not args.full and len(desc) > 220:
                    desc = desc[:220] + "..."
                print(f"  - {p.get('Param Name')} [{p.get('Data Type')}] required={p.get('Is Mandatory')}: {desc}")
        for k, v in a["extra"].items():
            print(f"\n{k}:")
            if isinstance(v, list):
                for row in v:
                    print("  - " + (", ".join(f"{x}={y}" for x, y in row.items()) if isinstance(row, dict) else str(row)))
            else:
                print(v)
        lines = a["sample_response"].splitlines()
        lim = None if args.full else 40
        print(f"\nsample response (HTTP {a['response_code']}):")
        print("\n".join(lines[:lim]))
        if lim and len(lines) > lim:
            print(f"... ({len(lines)} lines total; use --full)")
        print()
    if len(hits) > 1 and not args.first:
        print(f"NOTE: {len(hits)} doc sections share this endpoint (different usages). "
              f"Anchors: {', '.join(h['anchor'] for h in hits)}")


def cmd_call(args):
    apis = load()
    hits = resolve(apis, args.api)
    if hits:
        api = hits[0]
        path, method = api["path"], (args.method or api["method"])
        mutating = is_mutating(api) or method != "GET"
        known = set(param_names(api))
    else:
        if not args.api.startswith("/api/"):
            sys.exit(f"Unknown API '{args.api}'. Use search, or pass a raw path like /api/json/...")
        path, method, mutating, known = args.api, (args.method or "GET"), (args.method or "GET") != "GET", set()

    if mutating and os.environ.get("NCM_READ_ONLY", "").lower() in ("1", "true", "yes"):
        sys.exit(f"REFUSED: {method} {path} changes data and NCM_READ_ONLY is set. "
                 f"Only read-only APIs are allowed in this environment.")
    if mutating and not args.yes:
        sys.exit(f"REFUSED: {method} {path} changes data on the NCM server. "
                 f"Confirm with the user, then re-run with --yes.")

    base = (args.base_url or os.environ.get("NCM_BASE_URL") or "http://localhost:8060").rstrip("/")
    key = args.api_key or os.environ.get("NCM_API_KEY")
    if not key:
        sys.exit("NCM_API_KEY is not set. export NCM_API_KEY=... (and NCM_BASE_URL) first.")

    params = []
    for kv in args.params:
        if "=" not in kv:
            sys.exit(f"Bad param '{kv}', expected KEY=VALUE")
        k, v = kv.split("=", 1)
        params.append((k, v))
    unknown = [k for k, _ in params if known and k not in known
               and not any(k in n for n in known)]
    if unknown:
        print(f"warning: params not in the doc for this API: {unknown}", file=sys.stderr)
    params.append(("apiKey", key))

    qs = urllib.parse.urlencode(params)
    url = f"{base}{path}"
    data = None
    if method == "GET" or not args.form:
        url = f"{url}?{qs}"
    else:
        data = qs.encode()
    shown = re.sub(r"apiKey=[^&]*", "apiKey=****", url)
    print(f"{method} {shown}", file=sys.stderr)

    req = urllib.request.Request(url, data=data, method=method)
    if data is not None:
        req.add_header("Content-Type", "application/x-www-form-urlencoded")
    ctx = ssl._create_unverified_context() if args.insecure else None
    try:
        with urllib.request.urlopen(req, timeout=args.timeout, context=ctx) as r:
            body, status = r.read(), r.status
    except urllib.error.HTTPError as e:
        body, status = e.read(), e.code
    except urllib.error.URLError as e:
        sys.exit(f"Connection failed: {e.reason}. Check NCM_BASE_URL / network"
                 f"{' / try --insecure for self-signed TLS' if 'CERTIFICATE' in str(e.reason).upper() else ''}.")
    text = body.decode("utf-8", errors="replace")
    api_error = None
    try:
        parsed = json.loads(text)
        out = json.dumps(parsed, ensure_ascii=False, indent=2)
        # NCM reports most errors as HTTP 200 with {"error": {"errorcode", "message"}}
        if isinstance(parsed, dict) and isinstance(parsed.get("error"), dict):
            e = parsed["error"]
            api_error = f"{e.get('errorcode', '?')}: {e.get('message', '')}"
    except ValueError:
        out = text
    if api_error:
        print(f"API ERROR {api_error}  (see errors.md)", file=sys.stderr)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"HTTP {status}; saved {len(out)} chars to {args.out}", file=sys.stderr)
    else:
        print(f"HTTP {status}", file=sys.stderr)
        print(out)
    if status >= 400:
        sys.exit(1)
    if api_error:
        sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search")
    s.add_argument("keywords", nargs="+")
    s.add_argument("--category")
    s.add_argument("--limit", type=int, default=15)
    s.set_defaults(fn=cmd_search)

    s = sub.add_parser("show")
    s.add_argument("api", help="anchor (unique), endpoint name, or path")
    s.add_argument("--full", action="store_true", help="no truncation")
    s.add_argument("--first", action="store_true", help="only the first matching doc section")
    s.set_defaults(fn=cmd_show)

    s = sub.add_parser("call")
    s.add_argument("api", help="anchor, endpoint name, or raw /api/... path")
    s.add_argument("params", nargs="*", help="KEY=VALUE (apiKey is added automatically)")
    s.add_argument("--method", choices=["GET", "POST", "PUT", "DELETE"])
    s.add_argument("--yes", action="store_true", help="required for APIs that change data")
    s.add_argument("--form", action="store_true", help="send POST params as form body instead of query string")
    s.add_argument("--base-url")
    s.add_argument("--api-key")
    s.add_argument("--insecure", action="store_true", help="skip TLS verification (self-signed certs)")
    s.add_argument("--timeout", type=int, default=60)
    s.add_argument("--out", help="write response to file instead of stdout")
    s.set_defaults(fn=cmd_call)

    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
