<div align="center">

# PleumRouter 使用指南

**一組 API 金鑰呼叫 350+ 個 AI 模型 — 相容 OpenAI,以 KRW 計費。**

[官網](https://router.pleum.ai) · [文件](https://router.pleum.ai/docs) · [模型](https://router.pleum.ai/models) · [試用場](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter 是專為韓國市場打造的 AI 閘道:一組金鑰(`plm_…`)、一個基礎 URL、350+ 個模型 — GPT、Claude、Gemini、DeepSeek、Qwen、Solar 等。它支援 **OpenAI Chat Completions**、**OpenAI Responses**、**Anthropic Messages** 與 **Google Gemini**,因此幾乎所有程式代理、IDE 外掛與 SDK 只要稍微修改設定即可接上。文字、向量嵌入、圖像、語音、音樂、影片和 3D 全部使用同一組金鑰。

**為什麼選擇 PleumRouter?** 不必為每家供應商分別應付境外信用卡與美元帳單,只要**儲值一次 KRW 點數**,所有模型都從同一筆餘額扣款。模型價格不加價,也沒有月費;儲值時收取平台手續費。韓國稅務發票(세금계산서)在完成企業驗證後可依申請開立,PII 遮罩可依 API 金鑰啟用。

本儲存庫收錄遵循[官方 cookbook](https://router.pleum.ai/docs/cookbook) 的整合範例。最近一次對照文件與線上模型目錄查核:2026-12-22。

> ⚠️ API 主機為 `apirouter.pleum.ai`。如果您曾用舊的 `router.pleum.ai/v1` 基礎 URL 設定工具,請加以修改。

## 快速開始

1. [註冊](https://router.pleum.ai/signup) → 控制台 → **API Keys** → 簽發金鑰(以 `plm_` 開頭).
2. 把工具的 base URL 指向:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# 部分工具改讀取 OPENAI_BASE_URL — 值相同,兩個都設定。
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. 冒煙測試:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

目前的費用與註冊獎勵請見[價格頁面](https://router.pleum.ai/docs/pricing)。

## 接入清單

| 分類 | 工具 |
|---|---|
| [⚡ 一鍵啟動器](#cli) | `pleum` CLI |
| [🤖 終端機程式代理](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI 代理](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 多模態 API](#multimodal) | 圖像, TTS, STT, 影片, 向量嵌入 |
| [🔌 其他一切](#more) | OpenRouter 風格 ID, LiteLLM 代理, 另有 15+ 個代理 |

---

## <a id="cli"></a>⚡ pleum CLI — 最快路徑

官方 CLI 啟動您慣用的代理時,已預先接好 PleumRouter。

```bash
npm install -g pleumrouter        # 或: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # 瀏覽器登入(SSH/CI:pleum login --device)
pleum claude                      # 另有:pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # 終端機聊天 REPL
pleum models                      # 列出全部模型及定價
```

支援自動啟動:`claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`。

`pleum launch` 的設定僅套用於該次執行。唯一的例外是 Antigravity(`agy`):其 `settings.json` 會在執行期間被修改,並於結束時還原。

---

## <a id="terminal"></a>🤖 終端 / CLI 代理

### Claude Code (相容 Anthropic)

Claude Code 與 Claude Agent SDK 工具透過相容 Anthropic 的 `/v1/messages` 端點接入。

```bash
# ANTHROPIC_BASE_URL 是 ROOT(不含 /v1) — CLI 會自己補上 /v1/messages。
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # 必須明確設為空值

claude --model claude-sonnet-5
```

如果您先前登入過 Claude Code,請執行一次 `/logout`,重新啟動後用 `/status` 檢查基礎 URL。

> ⚠️ 不要在 `ANTHROPIC_BASE_URL` 裡加 `/v1` — 否則路徑會變成 `/v1/v1/messages` 而失敗。工具呼叫與串流輸出即使路由到 OpenAI 相容模型也能端對端正常運作。

### Codex CLI (Responses API)

Codex 透過 OpenAI Responses API(`/v1/responses`)接入;Chat Completions 路徑已於 2026 年 2 月從 Codex 中移除。

```toml
# ~/.codex/config.toml
# model / model_provider 是 document-root 鍵(必須放在 [table] 之上)。
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex 會補上 /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex 僅支援 Responses API
supports_websockets = false
```

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx && codex
```

### Aider

```bash
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

aider --model openai/gpt-5.5
```

### OpenCode

```jsonc
// opencode.json   (或: /connect → Other)
{
  "$schema": "https://opencode.ai/config.json",
  "model": "pleum/gpt-6-sol",
  "provider": {
    "pleum": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "PleumRouter",
      "options": {
        "baseURL": "https://apirouter.pleum.ai/v1",
        "apiKey": "{env:PLEUM_API_KEY}"
      },
      "models": { "gpt-6-sol": {}, "claude-sonnet-5": {} }
    }
  }
}
```

### Crush

```jsonc
// crush.json
{
  "providers": {
    "pleum": {
      "type": "openai-compat",
      "base_url": "https://apirouter.pleum.ai/v1",
      "api_key": "$PLEUM_API_KEY",
      "models": [{ "id": "gpt-5.5", "name": "gpt-5.5" }]
    }
  }
}
```

### Goose · OpenHands

```bash
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

# 僅 Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: 在模型 id 前加 openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

兩者都使用 Google 原生的 `/v1beta` 格式,因此基礎 URL 是不含 `/v1beta` 的根位址。

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ 除非 `~/.gemini/antigravity-cli/settings.json` 包含 `"modelProvider": "gemini"`,否則 Antigravity 會忽略金鑰。`pleum agy` 會替您處理好。

---

## <a id="ide"></a>🖥 IDE / GUI 代理

### Cline · Roo Code · Kilo Code · Cursor

把供應商選為 **OpenAI Compatible**(或 **Custom OpenAI**),然後貼上:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ 務必使用 **OpenAI Compatible 欄位** — 專用的 OpenRouter 項目寫死指向 openrouter.ai,會呼叫失敗。**Cursor** 要求基礎 URL 含 `/v1`,且金鑰欄位不可空白。**Kilo Code**:如果模型清單一直是空的,請手動輸入模型 ID。

### Continue.dev

```yaml
# ~/.continue/config.yaml
models:
  - name: PleumRouter
    provider: openai
    apiBase: https://apirouter.pleum.ai/v1
    apiKey: plm_xxxxxxxxxxxxxxxx
    model: AUTODETECT
```

設為 `model: AUTODETECT` 時,Continue 會自動拉取模型列表。

### Zed

```jsonc
// Zed settings.json
{
  "language_models": {
    "openai_compatible": {
      "PleumRouter": {
        "api_url": "https://apirouter.pleum.ai/v1",
        "available_models": [
          { "name": "gpt-5.5", "max_tokens": 1050000 }
        ]
      }
    }
  }
}
```

欄位名稱可能隨 Zed 版本不同而變化 — 請查閱 Zed 文件。

### Claude Desktop · Codex Desktop

**Codex Desktop**:執行 `pleum wire codex`。它會將專用金鑰與 PleumRouter 供應商寫入 `~/.codex/config.toml`,之後 Codex 的用量會從您的 PleumRouter 點數扣款,直到您執行 `pleum unwire codex`。

**Claude Desktop**:開啟 Developer Mode(Help → Troubleshooting → Enable Developer Mode),開啟 Developer → Configure Third-Party Inference,然後輸入:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

完整指南:[Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK

### OpenAI SDK (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://apirouter.pleum.ai/v1",
    api_key="plm_xxxxxxxxxxxxxxxx",
)

resp = client.chat.completions.create(
    model="gpt-5.5",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(resp.choices[0].message.content)
```

### OpenAI SDK (JavaScript / TypeScript)

```ts
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://apirouter.pleum.ai/v1",
  apiKey: "plm_xxxxxxxxxxxxxxxx",
});

const resp = await client.chat.completions.create({
  model: "gpt-5.5",
  messages: [{ role: "user", content: "Hello!" }],
});
console.log(resp.choices[0].message.content);
```

### Anthropic SDK

```python
import anthropic

client = anthropic.Anthropic(
    base_url="https://apirouter.pleum.ai",   # 根位址,不含 /v1 — SDK 會附加 /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

### Google Gen AI SDK

```python
from google import genai

client = genai.Client(
    api_key="plm_xxxxxxxxxxxxxxxx",
    http_options=genai.types.HttpOptions(
        base_url="https://apirouter.pleum.ai", api_version="v1beta"
    ),
)

resp = client.models.generate_content(model="gemini-3.8-flash", contents="Hello!")
print(resp.text)
```

---

## <a id="multimodal"></a>🎨 多模態 — 影像 · 語音 · 影片

這些端點使用同一組金鑰。有 OpenAI 對應介面者,路徑與其一致,但可接受的參數依模型而定 — 請參閱 [API 參考](https://router.pleum.ai/docs/api)。要尋找各模態的其他模型,請使用 [`GET /v1/models`](https://router.pleum.ai/models)。

```bash
# 影像生成
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# 文字轉語音(回傳音訊位元組;費用見 X-Cost-Krw 回應標頭)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# 語音轉文字(multipart 上傳)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# 影片生成為非同步:POST 回傳 job_id,接著用 GET /v1/jobs/{job_id} 輪詢
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API 一覽

| 端點 | 協定 |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (串流, 工具, 視覺) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | 圖像生成 · 編輯 |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | 非同步音樂 |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | 非同步影片 |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 非同步 3D |
| `GET /v1/models` | 模型目錄(公開) |
| `GET /v1/credits` | 餘額 |

---

## <a id="more"></a>🔌 更多代理

這裡沒列出的大部分代理都是同樣的接法 — 設好 OpenAI 相容 base URL 即可:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** 等等。

經 Anthropic 相容的 `/v1/messages`: **claude-code-router** 也可以用 `ANTHROPIC_BASE_URL` 接入。

**模型 ID**:可透過 `GET /v1/models` 或[模型頁面](https://router.pleum.ai/models)查詢。Continue 會自動取得清單;OpenCode 等部分工具需要在其設定檔中寫入模型。OpenRouter 格式的 ID(`openai/gpt-5.5`)會自動轉換。

**LiteLLM 代理** (Aider、OpenHands、Open Interpreter、SWE-agent、gptme 基於 LiteLLM,可直接接入 — 但若你仍保留 LiteLLM 代理):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ 前綴 → OpenAI 相容路由
      api_base: https://apirouter.pleum.ai/v1        # 請勿附加 /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## 參與貢獻

用 PleumRouter 跑通了這裡沒提到的工具?歡迎 PR — 請附上**已實測的**設定片段(base URL、金鑰環境變數、模型 ID 格式,以及任何坑點)。

## 授權

[MIT](LICENSE)
