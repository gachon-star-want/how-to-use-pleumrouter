<div align="center">

# PleumRouter 使用指南

**一個 API 金鑰,解鎖 480+ AI 模型 — 相容 OpenAI,以 KRW(韓元)計費.**

[官網](https://pleum.ai) · [文件](https://pleum.ai/docs) · [模型](https://pleum.ai/models) · [試用場](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter 是為韓國市場打造的 AI 閘道:一個金鑰(`plm_…`)、一個 base URL、匯聚 65 家供應商的 480+ 模型 — GPT、Claude、Gemini、DeepSeek、Qwen、EXAONE 等一應俱全。它同時支援 **OpenAI Chat Completions**、**Anthropic Messages** 與 **OpenAI Responses** 三種協定,幾乎所有 coding agent、IDE 外掛與 SDK 只要改一行設定即可接上。文字、嵌入、影像、語音、影片全部走同一把金鑰。

**為什麼選 PleumRouter?** 與其逐家供應商去申請外幣信用卡、處理美元帳單,不如一次充值 **KRW 額度** — OpenAI、Anthropic、Google 等 65 家的模型全部從同一餘額扣費,並可開立韓國稅務發票(세금계산서,即韓國版加值稅發票)。註冊即送 **₩1,000 免費額度**,首次儲值再解鎖 **₩5,000 獎勵。韓國 PIPA(個人資訊保護法)合規已內建。

本倉庫收錄的是**經過實測的接入住方**。下方每段程式碼都已在真實閘道上驗證通過。

## 快速開始

1. [註冊](https://pleum.ai/signup) → 控制台 → **API Keys** → 簽發金鑰(以 `plm_` 開頭).
2. 把工具的 base URL 指向:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# 部分代理(OpenCode、Crush)讀取的是 PLEUM_API_KEY — 同一把金鑰,兩個都設上。
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. 冒煙測試:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

註冊即得 ₩1,000 免費額度,首次儲值再送 ₩5,000 獎勵。

## 接入清單

| 分類 | 工具 |
|---|---|
| [⚡ 一行指令啟動器](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 終端 coding agent](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI 代理](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 多模態 API](#-multimodal--image--audio--video) | 影像, TTS, STT, 影片, 嵌入 |
| [🔌 其餘全部](#-more-agents) | OpenRouter 風格 ID, LiteLLM 代理, 15+ 個代理 |

---

## ⚡ pleum CLI — 最快路徑

官方 CLI 會把你慣用的代理直接以已接入 PleumRouter 的狀態啟動。設定檔一個都不用動。

```bash
npm install -g pleumrouter        # 或: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # 瀏覽器登入,自動簽發並儲存金鑰
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # 終端聊天 REPL
pleum models                      # 列出全部模型及定價
```

支援自動啟動: `claude` · `aider` · `codex` · `goose` · `openhands`(並為 `opencode` · `crush` 提供設定片段)。你原有的工具設定永遠不會被改動。

---

## 🤖 終端 / CLI 代理

### Claude Code (相容 Anthropic)

Claude Code 與 Claude Agent SDK 工具透過相容 Anthropic 的 `/v1/messages` 端點接入。

```bash
# ANTHROPIC_BASE_URL 是 ROOT(不含 /v1) — CLI 會自己補上 /v1/messages。
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# 官方 CLI 優先讀取 ANTHROPIC_API_KEY — 為保險起見兩個都設上。
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ 不要在 `ANTHROPIC_BASE_URL` 裡加 `/v1` — 否則路徑會變成 `/v1/v1/messages` 而失敗。工具呼叫與串流輸出即使路由到 OpenAI 相容模型也能端對端正常運作。

### Codex CLI (Responses API)

Codex 透過 OpenAI Responses API(`/v1/responses`)接入;Chat Completions 路徑已於 2026 年 2 月從 Codex 中移除。

```toml
# ~/.codex/config.toml
# model / model_provider 是 document-root 鍵(必須放在 [table] 之上)。
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex 會補上 /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex 僅支援 Responses API
```

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx && codex
```

### Aider

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

aider --model openai/gpt-4.1
```

### OpenCode

```jsonc
// opencode.json   (或: /connect → Other)
{
  "provider": {
    "pleum": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "PleumRouter",
      "options": {
        "baseURL": "https://router.pleum.ai/v1",
        "apiKey": "{env:PLEUM_API_KEY}"
      },
      "models": { "gpt-4.1": {} }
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
      "base_url": "https://router.pleum.ai/v1",
      "api_key": "$PLEUM_API_KEY",
      "models": [{ "id": "gpt-4.1", "name": "gpt-4.1" }]
    }
  }
}
```

### Goose · OpenHands

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

# Goose / OpenHands: 在模型 id 前加 openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

上游 Gemini CLI 對外部 OpenAI 相容端點的支援較弱;你可能需要一個 OpenAI 相容的封裝或 fork。

---

## 🖥 IDE / GUI 代理

### Cline · Roo Code · Kilo Code · Cursor

把供應商選為 **OpenAI Compatible**(或 **Custom OpenAI**),然後貼上:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ 務必使用 **OpenAI Compatible 欄位** — 那個專用的 OpenRouter 項目被硬編碼到 openrouter.ai,會失敗。**Cursor** 的 base URL 必須含 `/v1`,且金鑰欄位不能為空。**Kilo Code** 存在已知問題(#681):自訂 base URL 不會傳給模型列表請求,請手動填寫模型 ID。

### Continue.dev

```yaml
# ~/.continue/config.yaml
models:
  - name: PleumRouter
    provider: openai
    apiBase: https://router.pleum.ai/v1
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
        "api_url": "https://router.pleum.ai/v1",
        "available_models": [
          { "name": "gpt-4.1", "max_tokens": 128000 }
        ]
      }
    }
  }
}
```

欄位名稱可能隨 Zed 版本不同而變化 — 請查閱 Zed 文件。

---

## 📦 SDK

### OpenAI SDK (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://router.pleum.ai/v1",
    api_key="plm_xxxxxxxxxxxxxxxx",
)

resp = client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(resp.choices[0].message.content)
```

### OpenAI SDK (JavaScript / TypeScript)

```ts
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://router.pleum.ai/v1",
  apiKey: "plm_xxxxxxxxxxxxxxxx",
});

const resp = await client.chat.completions.create({
  model: "gpt-4.1",
  messages: [{ role: "user", content: "Hello!" }],
});
console.log(resp.choices[0].message.content);
```

### Anthropic SDK

```python
import anthropic

client = anthropic.Anthropic(
    base_url="https://router.pleum.ai",   # root,不含 /v1 — SDK 會補上 /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # PleumRouter 的任意模型皆可
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 多模態 — 影像 · 語音 · 影片

所有模態都是同一把金鑰下的 OpenAI 相容 HTTP 端點。請在 [`GET /v1/models`](https://pleum.ai/models) 中挑選支援該模態的模型。

```bash
# 影像生成
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# 文字轉語音(回傳音訊位元組;費用見 X-Cost-Krw 回應標頭)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# 語音轉文字(multipart 上傳)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# 影片生成為非同步:POST 回傳 job_id,接著用 GET /v1/jobs/{job_id} 輪詢
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API 一覽

| 端點 | 協定 |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (串流, 工具, 視覺) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | 影像生成 |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | 非同步影片 |
| `GET /v1/models` | 模型目錄(公開) |
| `GET /v1/credits` | 餘額 |

---

## 🔌 更多代理

這裡沒列出的大部分代理都是同樣的接法 — 設好 OpenAI 相容 base URL 即可:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** 等等。

經 Anthropic 相容的 `/v1/messages`: **claude-code-router** 也可以用 `ANTHROPIC_BASE_URL` 接入。

**模型 ID**: 在 `GET /v1/models` 或[模型頁面](https://pleum.ai/models)查看。Cline、Continue、OpenCode 等會自動拉取列表。OpenRouter 格式的 ID(`openai/gpt-4.1`)會被自動轉換。

**LiteLLM 代理** (Aider、OpenHands、Open Interpreter、SWE-agent、gptme 基於 LiteLLM,可直接接入 — 但若你仍保留 LiteLLM 代理):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ 前綴 → OpenAI 相容路由
      api_base: https://router.pleum.ai/v1           # 請勿追加 /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## 參與貢獻

用 PleumRouter 跑通了這裡沒提到的工具?歡迎 PR — 請附上**已實測的**設定片段(base URL、金鑰環境變數、模型 ID 格式,以及任何坑點)。

## 授權

[MIT](LICENSE)
