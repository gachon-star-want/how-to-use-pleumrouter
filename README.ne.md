<div align="center">

# PleumRouter कसरी प्रयोग गर्ने

**480+ AI मोडेलहरूका लागि एउटै API कुञ्जी — OpenAI-संगत, KRW मा बिल गरिन्छ।**

[वेबसाइट](https://pleum.ai) · [कागजात](https://pleum.ai/docs) · [मोडेलहरू](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברिप](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter कोरियन बजारका लागि निर्मित AI गेटवे हो: एउटै कुञ्जी (`plm_…`), एउटै आधार URL, 65 प्रदायकबाट 480+ मोडेलहरू — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE र थप। यसले **OpenAI Chat Completions**, **Anthropic Messages**, र **OpenAI Responses** बोल्छ, त्यसैले लगभग हरेक कोडिङ एजेन्ट, IDE प्लगइन, र SDK config परिवर्तनको एक लाइनमा जोडिन्छ। Text, embeddings, तस्बिर, बोली र भिडियो सबै उही कुञ्जीबाट चल्छन्।

**किन PleumRouter?** हरेक प्रदायकका लागि विदेशी क्रेडिट कार्ड र USD बिल व्यवस्थापन गर्नुको साटो तपाईं **KRW क्रेडिट एकपटक** टपअप गर्नुहोस् र हरेक मोडेल — OpenAI, Anthropic, Google र 62 अन्य — उही ब्यालेन्सबाट खर्च हुन्छ, कोरियन कर बिल (세금계산서) उपलब्ध हुन्छ। साइन अप गर्दा तपाईंले **₩1,000 निःशुल्क क्रेडिट** पाउनुहुन्छ; तपाईंको पहिलो टपअपले **₩5,000 बोनस** खोल्छ। PIPA (कोरियाको गोपनीयता कानून) अनुपालन निर्माणमा समावेश छ।

यो रिपोले **प्रमाणित एकीकरण नुस्खाहरू** संकलन गर्छ। तलका हरेक स्निपेट लाइभ गेटवे विरुद्ध परीक्षण गरिएको छ।

## सुरु गर्दै

1. [साइन अप](https://pleum.ai/signup) → ड्यासबोर्ड → **API Keys** → एउटा कुञ्जी जारी गर्नुहोस् (`plm_` ले सुरु हुने)।
2. आफ्नो उपकरण आधार URL तर्फ निर्देश गर्नुहोस्:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. स्मोक परीक्षण:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

साइन अपमा तपाईंले ₩1,000 निःशुल्क क्रेडिट र पहिलो टपअपमा ₩5,000 बोनस पाउनुहुन्छ।

## एकीकरणहरू

| वर्ग | उपकरणहरू |
|---|---|
| [⚡ एक-कमान्ड लन्चर](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 टर्मिनल कोडिङ एजेन्टहरू](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI एजेन्टहरू](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodal API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 अन्य सबै](#-more-agents) | OpenRouter-style IDs, LiteLLM proxy, 15+ थप एजेन्टहरू |

---

## ⚡ pleum CLI — the fast path

आधिकारिक CLI ले PleumRouterसँग जोडिएको तपाईंको मनपर्ने एजेन्ट लन्च गर्छ। कुनै config फाइल छुइएन।

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

अटो-लन्चका लागि समर्थित: `claude` · `aider` · `codex` · `goose` · `openhands` (साथै `opencode` · `crush` का लागि config स्निपेटहरू)। तपाईंको अवस्थित उपकरण config कहिल्यै परिमार्जन गरिँदैन।

---

## 🤖 Terminal / CLI agents

### Claude Code (Anthropic-संगत)

Claude Code र Claude Agent SDK उपकरणहरू Anthropic-संगत `/v1/messages` एन्डपोइन्ट मार्फत जोडिन्छन्।

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL` मा `/v1` नराख्नुहोस् — यो `/v1/v1/messages` हुन्छ र असफल हुन्छ। Tool calls र स्ट्रिमिङ अन्त्यदेशित काम गर्छन्, OpenAI-संगत मोडेलतर्फ रूट गरिए पनि।

### Codex CLI (Responses API)

Codex ले OpenAI Responses API (`/v1/responses`) मार्फत जोडिन्छ; Chat Completions बाटो फेब्रुअरी 2026 मा Codexबाट हटाइएको थियो।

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

अपस्ट्रिम Gemini CLI को बाह्य OpenAI-संगत एन्डपोइन्टका लागि कमजोर समर्थन छ; तपाईंलाई OpenAI-संगत wrapper वा fork चाहिन्छ होला।

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

प्रदायकको रूपमा **OpenAI Compatible** (वा **Custom OpenAI**) छान्नुहोस् र टाँस्नुहोस्:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ सधैं **OpenAI Compatible स्लट** प्रयोग गर्नुहोस् — समर्पित OpenRouter इन्ट्री openrouter.aiमा हार्डकोड गरिएको हुन्छ र असफल हुन्छ। **Cursor** लाई आधार URLमा `/v1` र खाली नभएको कुञ्जी फिल्ड चाहिन्छ। **Kilo Code** मा अध्यावधिक आधार URL मोडेल सूचीकरणमा पठाइँदैन भन्ने ज्ञात समस्या (#681) छ — मोडेल ID म्यानुअली हाल्नुहोस्।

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

`model: AUTODETECT` सँग Continue ले मोडेल सूची स्वतः तान्छ।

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

फिल्ड नामहरू Zed संस्करणअनुसार फरक हुन सक्छ — Zed कागजात हेर्नुहोस्।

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

सबै मोडालिटीहरू उही कुञ्जीमा OpenAI-संगत HTTP एन्डपोइन्ट हुन्। [`GET /v1/models`](https://pleum.ai/models) बाट त्यो मोडालिटी समर्थन गर्ने मोडेल छान्नुहोस्।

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

यहाँ सूचीबद्ध नगरिएका अधिकांश एजेन्टहरू उसैगरी काम गर्छन् — OpenAI-संगत आधार URL सेट गर्नुहोस्:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** र थप।

Anthropic-संगत `/v1/messages` मार्फत: **claude-code-router** पनि `ANTHROPIC_BASE_URL`सँग जोडिन्छ।

**Model IDs**: तिनीहरूलाई `GET /v1/models` वा [मोडेल पृष्ठ](https://pleum.ai/models)मा फेला पार्नुहोस्। Cline, Continue, OpenCode र अन्यले सूची स्वतः तान्छन्। OpenRouter-ढाँचा IDहरू (`openai/gpt-4.1`) स्वतः रूपान्तरण हुन्छन्।

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent र gptme LiteLLM-आधारित छन् र सीधै जोडिन्छन् — तर तपाईं LiteLLM proxy राख्नुहुन्छ भने):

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

यहाँ सूचीबद्ध नभएको उपकरणसँग PleumRouter काम गराउनुभयो? PR स्वागत छ — **परीक्षण गरिएको** config स्निपेट (आधार URL, कुञ्जी env, मोडेल ID ढाँचा, र कुनै gotcha) सहित खण्ड थप्नुहोस्।

## License

[MIT](LICENSE)
