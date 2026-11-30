# NCM REST API 參考（給 skill 用）

從 ManageEngine NCM 線上文件解析而來（2026-11-30）。共 492 個 API 段落。

- `ncm-api-full.json`：完整結構化資料（每個 API 的 title / endpoint / method / path / url / description / params / sample_response 完整內容 / NCM Grid Column Index）
- 各分類 `.md`：人可讀版本，範例回應超過 60 行會截斷（完整版在 JSON）

| 分類 | 檔案 | API 數 | GET | POST |
|---|---|---|---|---|
| Device | [device.md](device.md) | 58 | 44 | 14 |
| Backup | [backup.md](backup.md) | 3 | 2 | 1 |
| Change Management | [change-management.md](change-management.md) | 17 | 5 | 12 |
| Client | [client.md](client.md) | 1 | 1 | 0 |
| Compliance | [compliance.md](compliance.md) | 89 | 72 | 17 |
| Config | [config.md](config.md) | 19 | 14 | 5 |
| Configlets | [configlets.md](configlets.md) | 27 | 14 | 13 |
| Controllers | [controllers.md](controllers.md) | 7 | 4 | 3 |
| Dashboard | [dashboard.md](dashboard.md) | 3 | 3 | 0 |
| Enterprise | [enterprise.md](enterprise.md) | 2 | 2 | 0 |
| EOL | [eol.md](eol.md) | 14 | 12 | 2 |
| PAM | [pam.md](pam.md) | 15 | 8 | 7 |
| Reports | [reports.md](reports.md) | 141 | 131 | 10 |
| Settings | [settings.md](settings.md) | 76 | 53 | 23 |
| Tags | [tags.md](tags.md) | 20 | 17 | 3 |

## 共通規則

- Base URL 預設 `http://localhost:8060`（Client 分類範例為 `https://localhost:8066`）
- 認證：query 參數 `apiKey`
- Rate limit：100 requests / 分鐘，超過會封鎖 1 分鐘
- Central server 呼叫時需帶 `ncmProbeId` 或 `eeProbeId`（見 enterprise.md 的 listProbes）
- Grid 類 API 支援 jqGrid 參數：`rows`、`page`、`sidx`、`sort`、`_search`、`searchField`、`searchOper`、`searchString`、`filters`；可用欄位見各 API 的 NCM Grid Column Index
- 錯誤碼：https://www.manageengine.com/network-monitoring/help/common-json-errors.html
