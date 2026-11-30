# ManageEngine NCM REST API — 通用 AI 工具包（離線可用）

讓**任何 AI 平台**（本地 LLM、Open WebUI、MCP 用戶端、Claude、自建 agent）都能查詢並使用 ManageEngine Network Configuration Manager 的 492 支 REST API。

- 不需要網路：文件全部內含（2026-11-30 從官網抓取，對應最新版 NCM）
- 不需要安裝套件：只要 Python 3.8 以上（標準函式庫）
- 預設安全：會修改資料的 API 一律擋下，需要使用者確認；也能設成「完全唯讀」

---

## 1. 資料夾內容

```
ncm-api-portable/
├── README.md                 ← 本文件
├── SYSTEM_PROMPT.md          ← 貼到 AI 的 system prompt（英文版；部分小模型遵循英文指示較穩定）
├── SYSTEM_PROMPT.zh-TW.md    ← 同內容繁體中文版（中文模型如 Qwen 建議用這份）
├── tools/
│   ├── openai-tools.json     ← OpenAI 格式 function calling 工具定義（Ollama / vLLM / LM Studio 都吃這個）
│   ├── tool_schemas.json     ← 同上，中性格式
│   ├── ncm_tools.py          ← 工具實作：ncm_search / ncm_show / ncm_call（dispatch 函式 + CLI）
│   ├── mcp_server.py         ← MCP server（stdio），給支援 MCP 的用戶端
│   ├── openwebui_tool.py     ← Open WebUI 原生 Tool
│   └── openai_agent_example.py ← 終端機範例：任何 OpenAI 相容端點 + 工具
├── scripts/ncm_api.py        ← 核心 CLI（搜尋、看規格、呼叫 NCM）
├── data/ncm-api-full.json    ← 全部 API 的結構化資料（2 MB）
├── docs/                     ← 各分類完整文件 + errors.md（錯誤碼）
├── knowledge/                ← 給知識庫 / RAG 用：每支 API 一份 .md（492 份）+ 索引 + 使用說明 + 錯誤碼
│   └── ncm-api-knowledge.jsonl ← 同內容的 JSONL（id / title / text / metadata），給向量資料庫匯入
└── manageengine-ncm-api/     ← Claude 專用 skill 版本（Claude Code / claude.ai）；資料夾名稱必須與 SKILL.md 的 name 相同，請勿改名
```

## 2. 先設定連線（所有方式共用）

在**執行工具的那台機器**設定環境變數（不要把 key 貼進對話）：

| 變數 | 必填 | 說明 |
|---|---|---|
| `NCM_BASE_URL` | 是 | 例：`https://ncm.corp.local:8060` |
| `NCM_API_KEY` | 是 | NCM 網頁 → 個人設定 / Settings → REST API 取得 |
| `NCM_INSECURE` | 否 | `1` = 略過 TLS 憑證驗證（自簽憑證時） |
| `NCM_READ_ONLY` | 否 | `1` = 封鎖所有會改資料的 API（**建議初期開啟**） |
| `NCM_MAX_CHARS` | 否 | 回傳給 AI 的最大字數，預設 12000（小模型可調低） |

先手動測試連線：

```bash
export NCM_BASE_URL="https://ncm.corp.local:8060"
export NCM_API_KEY="你的key"
export NCM_INSECURE=1
python3 tools/ncm_tools.py ncm_call '{"api": "getdevicecount"}'
```

看到設備數量就代表通了。若回 `API ERROR AUTHENTICATION_FAILURE` 是 key 錯；連不上請檢查網路與 port。

## 3. 依你的 AI 平台選一種匯入方式

### A. 支援 MCP 的用戶端（最推薦，設定最少）
LM Studio、Claude Desktop / Claude Code、Cherry Studio、Continue、Cline、LibreChat 等。在 MCP 設定加入：

```json
{
  "mcpServers": {
    "ncm": {
      "command": "python3",
      "args": ["/opt/ncm-api-portable/tools/mcp_server.py"],
      "env": {
        "NCM_BASE_URL": "https://ncm.corp.local:8060",
        "NCM_API_KEY": "你的key",
        "NCM_INSECURE": "1",
        "NCM_READ_ONLY": "1"
      }
    }
  }
}
```

server 會自帶使用說明（MCP instructions + prompt `ncm-assistant`）。若用戶端不會自動套用，把 `SYSTEM_PROMPT.md` 貼到 system prompt。

### B. Open WebUI
1. 把整個資料夾放到 Open WebUI 伺服器看得到的位置（Docker 要掛載，例：`-v /opt/ncm-api-portable:/app/ncm-api-portable`）。
2. Workspace → Tools → ＋ → 貼上 `tools/openwebui_tool.py` 的內容 → 儲存。
3. 點齒輪設定 Valves：`TOOLKIT_DIR`、`NCM_BASE_URL`、`NCM_API_KEY`、`NCM_INSECURE`、`NCM_READ_ONLY`。
4. Workspace → Models → 選模型 → System Prompt 貼上 `SYSTEM_PROMPT.zh-TW.md`（或英文版 `SYSTEM_PROMPT.md`），勾選這個 Tool。模型的 Function Calling 建議設為 **Native**。
5. （選用）Workspace → Knowledge 上傳 `knowledge/` 資料夾，讓不呼叫工具的問答也查得到。

> 也可以改用 MCP：用 `mcpo` 包裝 `mcp_server.py` 後在 Open WebUI 加 OpenAPI 工具伺服器。

### C. 自建程式 / 其他 OpenAI 相容平台（Ollama、vLLM、LocalAI、Dify 自訂工具…）
- 工具定義：`tools/openai-tools.json`，直接放進 `/v1/chat/completions` 的 `tools` 參數。
- 執行工具：

  ```python
  import sys; sys.path.insert(0, "/opt/ncm-api-portable/tools")
  from ncm_tools import dispatch
  result_text = dispatch(tool_call.function.name, tool_call.function.arguments)
  ```

- 完整可跑的範例：`tools/openai_agent_example.py`（設定 `LLM_BASE_URL`、`LLM_MODEL` 後執行）。
- 非 Python 系統可用 CLI：`python3 tools/ncm_tools.py <工具名> '<JSON 參數>'`，stdout 就是要回傳給模型的內容。

### D. 只有知識庫問答（不能執行工具）
上傳 `knowledge/` 全部檔案（或把 `ncm-api-knowledge.jsonl` 匯入向量資料庫），System Prompt 貼 `SYSTEM_PROMPT.zh-TW.md`（或英文版）。AI 能回答「用哪支 API、參數怎麼帶」並產生 curl，但**不能自己呼叫**，要由人執行。
- 建議切片大小 ≥ 1500 tokens，或以「一個檔案一個 chunk」匯入，避免同一支 API 的參數表被切開。

### E. Claude（Claude Code / claude.ai）
用 `manageengine-ncm-api/` 資料夾（或另外附的 `manageengine-ncm-api-skill.zip`）。資料夾名稱要和 SKILL.md 裡的 `name: manageengine-ncm-api` 一樣，否則匯入時會報錯：
- Claude Code：整個資料夾複製到 `~/.claude/skills/`，變成 `~/.claude/skills/manageengine-ncm-api/SKILL.md`
- claude.ai：Settings → Capabilities → Skills → 上傳 `manageengine-ncm-api-skill.zip`（**不要**上傳整個 `ncm-api-portable.zip`）

## 4. 模型選擇建議

- 必須支援 **tool / function calling**（A、B、C 方式）。
- 建議 14B 以上的指令模型（例如 Qwen2.5 / Qwen3、Llama 3.1/3.3 70B、Mistral Small 等）；7B 以下常會亂填參數或忘記先查規格。
- Context 建議 ≥ 16K；工具回傳已自動截斷（`NCM_MAX_CHARS`）。

## 5. 安全機制

1. 會改資料的 API（所有 POST，以及 `stopCveSearchTool`、`saveandTestResult`）沒有 `confirm=true` 一律拒絕；SYSTEM_PROMPT 要求 AI 先說明要改什麼、等使用者明確同意。
2. **這只是指示，弱模型不一定遵守** → 正式環境請設 `NCM_READ_ONLY=1`，或發一把**只有唯讀權限的 NCM 使用者 API key** 給 AI 用。這兩個是硬性限制。
3. API key 只放在工具端的環境變數 / Valves，不會出現在對話裡；工具輸出中的 key 一律遮罩成 `****`。
4. Rate limit：NCM 每分鐘 100 次，超過封鎖 1 分鐘。

## 6. 已知限制

- 文件對應 2026-11 官網最新版。舊版 NCM 若回 `EXTRA_PARAM_FOUND` 或找不到 URL，代表該版本沒有這支 API 或參數不同。
- 所有範例回應都是官方文件的範例，實際欄位以你的伺服器為準。
- 本工具包未在真實 NCM 伺服器上驗證過呼叫，請先用唯讀 API 測試。
