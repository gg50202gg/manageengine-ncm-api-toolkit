---
name: manageengine-ncm-api
description: Look up, explain, script, and call the ManageEngine Network Configuration Manager (NCM / DeviceExpert) REST API — all 492 documented APIs across Device, Backup, Config, Configlets, Compliance, Change Management, Reports, Settings, Tags, EOL, PAM, Controllers, Dashboard, Enterprise (probes) and Client. Use this whenever the user mentions NCM, Network Configuration Manager, ManageEngine config backup/compliance/configlets, `/api/json/ncm...` endpoints, or wants to list devices, check backup status, find config conflicts, run compliance or configlets, pull NCM reports, or automate NCM with curl/Python — even if they don't say "API" or "skill" (e.g. "哪些設備備份失敗", "幫我寫腳本把 NCM 的設備清單匯出").
---

# ManageEngine NCM REST API

This skill bundles the full NCM REST API documentation (scraped 2026-11-30 from
manageengine.com/network-configuration-manager/help/restapi/) plus a helper script that searches it and calls a live server.

## Files

- `scripts/ncm_api.py` — the main tool (stdlib only). Subcommands `search`, `show`, `call`.
- `data/ncm-api-full.json` — every API: title, endpoint, method, path, example URL, description, params table, grid columns, full sample response. Large (2 MB) — query it via the script or `jq`, don't read it whole.
- `references/<category>.md` — human-readable docs per category (device, backup, change-management, client, compliance, config, configlets, controllers, dashboard, enterprise, eol, pam, reports, settings, tags). Each has a table of contents at top; grep for `<a id="anchor">` to jump to one API instead of reading the whole file (some are 300 KB+).

Run the script as `python3 <skill-dir>/scripts/ncm_api.py ...`.

## Workflow

1. **Find the API.** `ncm_api.py search <english keywords>` ranks APIs by title/endpoint/path, then description and param names. Translate the user's intent into English NCM vocabulary first (設備→device, 備份→backup, 未納管→unmanaged, 合規→compliance, 衝突→conflict, 停產→eol, 標籤→tag). Try 2–3 keyword variations if the first search is thin — the right API often uses product terms like "configlet", "baseline", "startup/running", "prerender".
2. **Read the spec.** `ncm_api.py show <anchor>` prints method, path, params (name, type, required), grid columns, and a sample response. Anchors are unique; endpoint names are not (e.g. `NCMReportPDFGenerator` backs ~25 report sections that differ only by params) — so prefer the anchor from search output.
3. **Answer, write code, or call.** Depending on what the user asked:
   - *Explaining*: give method, path, the params that matter, and a trimmed sample response. Link the `doc` URL.
   - *Writing code*: base URL and key come from env vars (`NCM_BASE_URL`, `NCM_API_KEY`), never hard-coded. Mask the key in anything printed.
   - *Calling*: see below.

## Calling a live server

```bash
export NCM_BASE_URL="https://ncm.example.local:8060"   # default http://localhost:8060
export NCM_API_KEY="..."                                # NCM web UI: user profile / Settings → REST API key
python3 scripts/ncm_api.py call getunmanageddevices 'rows=100' 'page=1'
```

- `apiKey` is appended automatically and masked in the echoed URL.
- **Quote every KEY=VALUE.** Many params are JSON arrays/objects (`'RESOURCEID=[301,302]'`, `'filters={"groupOp":"AND",...}'`) and zsh/bash will glob or split them otherwise.
- Self-signed HTTPS (very common on NCM appliances): add `--insecure`, and tell the user you did.
- Big responses: `--out result.json`, then summarize from the file rather than dumping it into the chat.
- If `NCM_API_KEY` isn't set, ask the user to export it in their own shell. Don't ask them to paste the key into the chat, and don't write it to files.

### Changes to the server need the user's OK

All POST APIs (manage/unmanage, deleteDevice, addDeviceGroup, uploadConfigDevices, configlet execution, compliance runs, settings updates, PAM configure/sync, tag edits…) and a couple of state-changing GETs are marked `[CHANGES DATA]`; the script refuses them unless you pass `--yes`. These act on production network gear and configs, so before adding `--yes`: tell the user exactly which API, which devices/IDs, and what will change, and wait for an explicit yes in the chat. Read-only GETs can be run freely. If `NCM_READ_ONLY=1` is set, the script blocks every data-changing API even with `--yes` — tell the user that's why, don't try to work around it.

Prefer to resolve names → IDs with a read call first (e.g. `getNCMDevicesList` / `v2 listAllDevices` → `RESOURCEID`, `getDeviceGroupsList` → `DEVICE_GROUP_ID`) and show the user what you resolved, instead of guessing IDs.

## Conventions that apply across the API

- Response format is JSON; success responses often carry `isSuccess` / `statusMsg`. **Errors usually come back as HTTP 200** with `{"error": {"errorcode": "...", "message": "..."}}` — the script prints `API ERROR ...` and exits 2 in that case. Error codes (e.g. `AUTHENTICATION_FAILURE`, `URL_ROLLING_THROTTLES_LIMIT_EXCEEDED`, `EXTRA_PARAM_FOUND`) are listed in `references/errors.md`.
- **Rate limit: 100 requests/minute**, exceeding it blocks for 1 minute. When looping over many devices, batch IDs into one call where the API accepts a JSON array, otherwise pace requests.
- All params travel in the query string, including for POST (that's how every doc example is written). If a POST endpoint rejects that, retry with `--form`.
- ID-list params are JSON arrays: `RESOURCEID=[101,102]`, `DEVICE_IDS=[301,302]`.
- **Grid (jqGrid) APIs** — most list/report endpoints — page with `rows` (25/50/100…/500) and `page`, sort with `sidx` + `sort=asc|desc`, filter with `_search=true` + `searchField/searchOper/searchString` or a JSON `filters` (`{"groupOp":"AND","rules":[{"field":"NCMResource__RESOURCENAME","op":"cn","data":"core"}]}`). Valid `sidx`/`field` values are the *Column Index* entries in that API's **NCM Grid Column Index** (`show` prints them). Response has `total` (pages), `records` (count), `page`, `rows`. To get everything, loop pages until `page >= total`.
- **Central / probe setups**: when calling the Central server for probe data, add `ncmProbeId=<name>` (NCM probes, see `enterprise.md#ncmlistprobes`) or `eeProbeId=<id>` (OpManager probes, `#opmanagerlistprobes`).
- **Deprecated**: old `/api/json/ncmdevice/listAllDevices` → use `/api/json/v2/ncmdevice/listAllDevices`. `search` marks deprecated APIs.
- Doc examples use `http://localhost:8060` (Client API shows `https://localhost:8066`); the real host/port is whatever the user's NCM runs on.

## Handy starting points

| Need | anchor (→ `show`) |
|---|---|
| All managed devices | `listalldevicesv2`, `getncmdeviceslist` |
| Unmanaged devices | `getunmanageddevices` |
| Device count / summary | `getdevicecount`, `devicesummary` |
| Device groups | `getdevicegrouplist`, `listdevicegroupdetails` |
| Backup status by group | `backupstatus`; history `getbackupoperationhistory`, latest `getrecentbackupoperationhistory` |
| Config conflicts / not backed up | `configurationconflicts`, `configurationnotbackedup`, `baselinerunningconflict` |
| Get a config file | `getconfigurationfiletypes` → `getconfigurationcontents` |
| Probes (Central) | `ncmlistprobes`, `opmanagerlistprobes` |

For anything else, `search` — the categories are large (Reports 141, Compliance 89, Settings 76).
