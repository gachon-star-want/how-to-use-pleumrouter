<div align="center">

# PleumRouterን እንዴት መጠቀም እንደሚቻል

**480+ AI ሞዴሎች ለመጠቀም አንድ API ቁልፍ — ከOpenAI ጋር ተኳኋኝ፣ በKRW ይከፈላል።**

[ድረ-ገጽ](https://pleum.ai) · [ሰነዶች](https://pleum.ai/docs) · [ሞዴሎች](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter ለኮሪያ ገበያ የተሰራ AI መውጫ መንገድ (gateway) ነው፦ አንድ ቁልፍ (`plm_…`)፣ አንድ መሠረት URL፣ ከ65 አቅራቢዎች 480+ ሞዴሎች — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE እና ሌሎች። ይህ **OpenAI Chat Completions**፣ **Anthropic Messages** እና **OpenAI Responses** ይናገራል፣ ስለዚህ ልማት ወኪሎች፣ IDE ተሰኪዎች እና SDKዎች ባክኤንፊግ አንድ መስመር ቀይሮ ይገናኛሉ። ጽሑፍ፣ embeddings፣ ምስል፣ ንግግር እና ቪዲዮ ሁሉ በዚያው ቁልፍ ይሰራሉ።

**ለምን PleumRouter?** በእያንዳንዱ አቅራቢ የውጭ ክሬዲት ካርድና የUSD ሂሳብ ለማስተዳደር ከመቸገር ይልቅ አንድ ጊዜ **KRW ክሬዲት ይሙሉ** እንጂ እያንዳንዱ ሞዴል — OpenAI, Anthropic, Google እና 62 ሌሎች — ከተመሳሳዩ ቀሪ ሂሳብ ይወስዳል፣ የኮሪያ ግብር ሂሳብ (세금계산서) ይገኛል። ሲመዘገቡ **₩1,000 ነፃ ክሬዲት** ያገኛሉ፤ የመጀመሪያ ሽግግርዎ **₩5,000 ሽልማት** ይከፍታል። የPIPA (የኮሪያ የግል መብት ሕግ) አገልግሎት ተካቷል።

ይህ ማከማቻ **የተረጋገጡ የመገናኛ ወይም አንድምታ መንገዶችን** ይሰበስባል። ከታች ያለው እያንዳንዱ ቅንጥብ በቀጥታ በgateway ላይ ተሞክሯል።

## ማስጀመር

1. [ይመዝገቡ](https://pleum.ai/signup) → Dashboard → **API Keys** → ቁልፍ ያውጡ (በ`plm_` ይጀምራል)።
2. መሣሪያዎን ወደ መሠረት URL ያዞሩ፦

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. የጭስ ሙከራ፦

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

ሲመዘገቡ ₩1,000 ነፃ ክሬዲት እና በመጀመሪያ ሽግግርዎ ₩5,000 ሽልማት ያገኛሉ።

## አንድምታዎች

| ምድብ | መሣሪያዎች |
|---|---|
| [⚡ አንድ-ትዕዛዝ አስነሺ](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 የተርሚናል ኮዲንግ ወኪሎች](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI ወኪሎች](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodal API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 ሌሎች ሁሉ](#-more-agents) | OpenRouter-style IDs, LiteLLM proxy, 15+ ተጨማሪ ወኪሎች |

---

## ⚡ pleum CLI — the fast path

ይፋዊ CLI ለPleumRouter አስቀድሞ የተገናኘ የሚወዷትን ወኪል ያስጀምራል። ምንም config ፋይል አይነካም።

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

ለራስ-ሰር ማስጀመር የሚደገፉ፦ `claude` · `aider` · `codex` · `goose` · `openhands` (እንዲሁም ለ`opencode` · `crush` የconfig ቅንጥቦች)። የነበረው የመሣሪያ config በጭራሽ አይተሻሽልም።

---

## 🤖 Terminal / CLI agents

### Claude Code (ከAnthropic ጋር ተኳኋኝ)

Claude Code እና የClaude Agent SDK መሣሪያዎች በAnthropic-ተኳኋኝ የ`/v1/messages` መውጫ መንገድ ይገናኛሉ።

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ በ`ANTHROPIC_BASE_URL` ውስጥ `/v1` አይጨምሩ — `/v1/v1/messages` ይሆናል እና ይወድቃል። Tool calls እና streaming ከጅማሬ እስከ ፍጻሜ ይሰራሉ፣ ወደ OpenAI-ተኳኋኝ ሞዴሎች ቢመራም ቢሆን።

### Codex CLI (Responses API)

Codex በOpenAI Responses API (`/v1/responses`) ይገናኛል፤ የChat Completions መንገድ ከCodex የተወገደው በፌብሩወሪ 2026 ነው።

```toml
# ~/.codex/config.toml
# model / model_provider are document-root keys (must be above the [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex appends /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex supports only the Responses API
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
// opencode.json   (or: /connect → Other)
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

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

የላይ-ፍሰት Gemini CLI ለውጪ OpenAI-ተኳኋኝ መውጫ መንገዶች ደካማ ድጋፍ አለው፤ OpenAI-ተኳኋኝ wrapper ወይም fork ሊያስፈልግዎት ይችላል።

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

አቅራቢ ሆኖ **OpenAI Compatible** (ወይም **Custom OpenAI**) ይምረጡ እና ይለጥፉ፦

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ ሁሌም **የOpenAI Compatible ማስታወቂያ (slot)** ይጠቀሙ — ልዩ የOpenRouter ማስገቢያ ወደ openrouter.ai ጠንካራ ኮድ ስለሆነ ይወድቃል። **Cursor** በመሠረት URL ውስጥ `/v1` እና ባዶ ያልሆነ የቁልፍ ሜዳ ይፈልጋል። **Kilo Code** ለሞዴል ዝርዝር ማስተላለፍ ለራሱ መሠረት URL እንደማይተላለፍ የታወቀ ችግር (#681) አለበት — የሞዴል ID በእጅ ያስገቡ።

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

በ`model: AUTODETECT` Continue የሞዴል ዝርዝርን በራስ-ሰር ይስበዋል።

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

የሜዳ ስሞች በZed እትም ሊለያዩ ይችላሉ — የZed ሰነዶችን ያረጋግጡ።

---

## 📦 SDKs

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
    base_url="https://router.pleum.ai",   # root, no /v1 — SDK appends /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # any PleumRouter model works
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodal — image · audio · video

ሁሉም ሁነታዎች በዚያው ቁልፍ ላይ OpenAI-ተኳኋኝ HTTP መውጫ መንገዶች ናቸው። ከ[`GET /v1/models`](https://pleum.ai/models) ያንን ሁነታ የሚደግፍ ሞዴል ይምረጡ።

```bash
# Image generation
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Text-to-speech (returns audio bytes; cost in X-Cost-Krw header)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Speech-to-text (multipart upload)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Video generation is async: POST returns a job_id, then poll GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API surface

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Image generation |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## 🔌 More agents

እዚህ ያልተዘረዘሩ አብዛኞቹ ወኪሎች በተመሳሳይ ሁኔታ ይሰራሉ — OpenAI-ተኳኋኝ መሠረት URL ያዘጋጁ፦

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** እና ሌሎች።

በAnthropic-ተኳኋኝ የ`/v1/messages` መንገድ፦ **claude-code-router** እንዲሁም በ`ANTHROPIC_BASE_URL` ይገናኛል።

**Model IDs**፦ በ`GET /v1/models` ወይም በ[ሞዴሎች ገጽ](https://pleum.ai/models) ይፈልጉ። Cline, Continue, OpenCode እና ሌሎች ዝርዝሩን በራስ-ሰር ይሠበስባሉ። OpenRouter-ቅርጽ ያላቸው IDዎች (`openai/gpt-4.1`) በራስ-ሰር ይቀየራሉ።

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent እና gptme በLiteLLM ላይ የተመሠረቱ ናቸው እና በቀጥታ ይገናኛሉ — ነገር ግን LiteLLM proxy ካቆዩ):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ prefix → OpenAI-compat route
      api_base: https://router.pleum.ai/v1           # do NOT append /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

እዚህ ካልተዘረዘረ መሣሪያ ጋር PleumRouterን ሰርተው አስተናገዱት? PRዎች እንኳን ደህና መጡ — **የተሞከረ** config ቅንጥብ (መሠረት URL፣ ቁልፍ env፣ የሞዴል ID ቅርጽ፣ እና ማንኛውም ልዩ ነጥብ) ካለው ክፍል ይጨምሩ።

## License

[MIT](LICENSE)
