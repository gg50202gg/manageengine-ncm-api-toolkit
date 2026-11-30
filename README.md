# ManageEngine NCM REST API Toolkit

讓 AI（Claude、本地 LLM、Open WebUI、MCP 用戶端、自建 agent）能查詢並使用 ManageEngine Network Configuration Manager 的全部 492 支 REST API。文件全部內含，可在離線環境使用。

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html （2026-11-30 抓取）

## 下載使用

到 [Releases](../../releases) 下載：

| 檔案 | 用途 |
|---|---|
| `ncm-api-portable.zip` | **通用版**：任何 AI 平台（MCP、Open WebUI、OpenAI 相容 function calling、知識庫 RAG）。匯入方式見裡面的 README.md |
| `manageengine-ncm-api-skill.zip` | **Claude skill 版**：Claude Code（解壓到 `~/.claude/skills/`）或 claude.ai（Settings → Skills 上傳） |

## 資料夾

| 資料夾 / 檔案 | 內容 |
|---|---|
| [`ncm-api-portable/`](ncm-api-portable/README.md) | 通用版工具包原始檔：system prompt、工具定義、MCP server、Open WebUI tool、知識庫切片 |
| [`manageengine-ncm-api/`](manageengine-ncm-api/SKILL.md) | Claude skill 原始檔，含 `evals/` 測試案例 |
| [`ncm-api-reference/`](ncm-api-reference/README.md) | 從官網解析出的完整 API 文件（各分類 .md + 完整 JSON） |
| `ncm-api-urls.md` / `.json` | 全部 API 的 URL 清單 |

## 快速測試

```bash
export NCM_BASE_URL="https://ncm.corp.local:8060"
export NCM_API_KEY="你的key"
export NCM_INSECURE=1        # 自簽憑證
export NCM_READ_ONLY=1       # 封鎖會改資料的 API
python3 ncm-api-portable/tools/ncm_tools.py ncm_search '{"keywords": "backup failure"}'
python3 ncm-api-portable/tools/ncm_tools.py ncm_call '{"api": "getdevicecount"}'
```

只需要 Python 3.8+，不需要安裝任何套件。

## 注意

- 文件對應 2026-11 官網最新版 NCM；舊版可能缺少部分 API 或參數。
- 尚未在真實 NCM 伺服器上驗證呼叫，請先用唯讀 API 測試。
- 會改資料的 API 預設擋下，需要明確確認；正式環境建議設 `NCM_READ_ONLY=1` 或使用唯讀權限的 API key。
- API 文件內容版權屬於 ManageEngine / Zoho Corp.
