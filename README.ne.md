<div align="center">

# PleumRouter कसरी प्रयोग गर्ने

**350+ AI मोडेलहरूका लागि एउटै API कुञ्जी — OpenAI-संगत, KRW मा बिल गरिन्छ।**

[वेबसाइट](https://router.pleum.ai) · [कागजात](https://router.pleum.ai/docs) · [मोडेलहरू](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברिप](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter कोरियन बजारका लागि निर्मित AI गेटवे हो: एउटै कुञ्जी (`plm_…`), एउटै आधार URL, 350+ मोडेलहरू — GPT, Claude, Gemini, DeepSeek, Qwen, Solar र थप। यसले **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, र **Google Gemini** बोल्छ, त्यसैले लगभग हरेक कोडिङ एजेन्ट, IDE प्लगइन र SDK config मा सानो परिवर्तन गरेरै जोडिन्छ। टेक्स्ट, embeddings, छवि, बोली, संगीत, भिडियो र 3D सबै उही कुञ्जीबाट चल्छन्।

**किन PleumRouter?** हरेक प्रदायकका लागि विदेशी क्रेडिट कार्ड र USD बिल व्यवस्थापन गर्नुको साटो तपाईं **KRW क्रेडिट एकपटक** टपअप गर्नुहोस् र हरेक मोडेल उही ब्यालेन्सबाट खर्च हुन्छ। मोडेलको मूल्यमा कुनै मार्कअप छैन र मासिक शुल्क पनि छैन; टपअप गर्दा प्लेटफर्म शुल्क लाग्छ। कोरियन कर बिजक (세금계산서) व्यवसाय प्रमाणीकरणपछि अनुरोधमा जारी गरिन्छ, र PII मास्किङ प्रत्येक API कुञ्जीका लागि सक्रिय गर्न सकिन्छ।

यो रिपोले [आधिकारिक कुकबुक](https://router.pleum.ai/docs/cookbook) अनुसारका एकीकरण नुस्खाहरू संकलन गर्छ। कागजात र लाइभ मोडेल क्याटलगसँग अन्तिम पटक जाँचिएको: 2026-12-22।

> ⚠️ API होस्ट `apirouter.pleum.ai` हो। यदि तपाईंले कुनै उपकरण पुरानो `router.pleum.ai/v1` आधार URL बाट सेट गर्नुभएको छ भने, त्यसलाई बदल्नुहोस्।

## सुरु गर्दै

1. [साइन अप](https://router.pleum.ai/signup) → ड्यासबोर्ड → **API Keys** → एउटा कुञ्जी जारी गर्नुहोस् (`plm_` ले सुरु हुने)।
2. आफ्नो उपकरण आधार URL तर्फ निर्देश गर्नुहोस्:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# केही उपकरणले यसको साटो OPENAI_BASE_URL पढ्छन् — मान उही हो, दुवै सेट गर्नुहोस्।
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. स्मोक परीक्षण:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

हालका शुल्क र साइनअप बोनस [मूल्य पृष्ठ](https://router.pleum.ai/docs/pricing) मा छन्।

## एकीकरणहरू

| वर्ग | उपकरणहरू |
|---|---|
| [⚡ एक-कमान्ड लन्चर](#cli) | `pleum` CLI |
| [🤖 टर्मिनल कोडिङ एजेन्टहरू](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI एजेन्टहरू](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 मल्टिमोडल API](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 अन्य सबै](#more) | OpenRouter-शैलीका ID, LiteLLM proxy, 15+ थप एजेन्टहरू |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

आधिकारिक CLI ले PleumRouterसँग पहिल्यै जोडिएको तपाईंको मनपर्ने एजेन्ट लन्च गर्छ।

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ब्राउजर लगइन (SSH/CI: pleum login --device)
pleum claude                      # यी पनि: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # टर्मिनल च्याट REPL
pleum models                      # list all models with pricing
```

अटो-लन्चका लागि समर्थित: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` ले आफ्ना सेटिङहरू त्यही रनमा मात्र लागू गर्छ। एउटै अपवाद Antigravity (`agy`) हो: रनका बेला यसको `settings.json` परिवर्तन गरिन्छ र बाहिरिँदा पुनर्स्थापना गरिन्छ।

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (Anthropic-संगत)

Claude Code र Claude Agent SDK उपकरणहरू Anthropic-संगत `/v1/messages` एन्डपोइन्ट मार्फत जोडिन्छन्।

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # स्पष्ट रूपमा खाली हुनैपर्छ

claude --model claude-sonnet-5
```

यदि तपाईं पहिले Claude Code मा साइन इन हुनुहुन्थ्यो भने, एकपटक `/logout` चलाउनुहोस्, यसलाई पुनः सुरु गर्नुहोस्, र `/status` बाट आधार URL जाँच्नुहोस्।

> ⚠️ `ANTHROPIC_BASE_URL` मा `/v1` नराख्नुहोस् — यो `/v1/v1/messages` हुन्छ र असफल हुन्छ। Tool calls र स्ट्रिमिङ अन्त्यदेशित काम गर्छन्, OpenAI-संगत मोडेलतर्फ रूट गरिए पनि।

### Codex CLI (Responses API)

Codex ले OpenAI Responses API (`/v1/responses`) मार्फत जोडिन्छ; Chat Completions बाटो फेब्रुअरी 2026 मा Codexबाट हटाइएको थियो।

```toml
# ~/.codex/config.toml
# model / model_provider are document-root keys (must be above the [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex appends /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex supports only the Responses API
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
// opencode.json   (or: /connect → Other)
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

# Goose का लागि मात्र
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

दुवैले Google को नेटिभ `/v1beta` ढाँचा प्रयोग गर्छन्, त्यसैले आधार URL `/v1beta` बिनाको रुट हो।

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ `~/.gemini/antigravity-cli/settings.json` मा `"modelProvider": "gemini"` नभएसम्म Antigravity ले कुञ्जीलाई बेवास्ता गर्छ। `pleum agy` ले यो तपाईंका लागि मिलाइदिन्छ।

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

प्रदायकको रूपमा **OpenAI Compatible** (वा **Custom OpenAI**) छान्नुहोस् र टाँस्नुहोस्:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ सधैं **OpenAI Compatible स्लट** प्रयोग गर्नुहोस् — समर्पित OpenRouter इन्ट्री openrouter.aiमा हार्डकोड गरिएको हुन्छ र असफल हुन्छ। **Cursor** लाई आधार URLमा `/v1` र खाली नभएको कुञ्जी फिल्ड चाहिन्छ। **Kilo Code**: मोडेल सूची खाली नै रह्यो भने, मोडेल ID म्यानुअल रूपमा प्रविष्ट गर्नुहोस्।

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

`model: AUTODETECT` सँग Continue ले मोडेल सूची स्वतः तान्छ।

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

फिल्ड नामहरू Zed संस्करणअनुसार फरक हुन सक्छ — Zed कागजात हेर्नुहोस्।

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex` चलाउनुहोस्। यसले समर्पित कुञ्जी र PleumRouter प्रदायकलाई `~/.codex/config.toml` मा लेख्छ, र त्यसपछि तपाईंले `pleum unwire codex` नचलाएसम्म Codex को प्रयोग तपाईंको PleumRouter क्रेडिटबाट बिल हुन्छ।

**Claude Desktop**: डेभलपर मोड अन गर्नुहोस् (Help → Troubleshooting → Enable Developer Mode), Developer → Configure Third-Party Inference खोल्नुहोस्, र प्रविष्ट गर्नुहोस्:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

पूर्ण गाइड: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDKs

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
    base_url="https://apirouter.pleum.ai",   # रुट, /v1 छैन — SDK ले /v1/messages थप्छ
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

## <a id="multimodal"></a>🎨 Multimodal — image · audio · video

यी एन्डपोइन्टहरूले उही कुञ्जी प्रयोग गर्छन्। OpenAI मा समकक्ष भएका ठाउँमा पाथ त्यसैअनुसार हुन्छन्, तर स्वीकार गरिने प्यारामिटर मोडेलमा भर पर्छन् — [API सन्दर्भ](https://router.pleum.ai/docs/api) हेर्नुहोस्। प्रत्येक मोडालिटीका अन्य मोडेल खोज्न [`GET /v1/models`](https://router.pleum.ai/models) प्रयोग गर्नुहोस्।

```bash
# Image generation
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Text-to-speech (returns audio bytes; cost in X-Cost-Krw header)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Speech-to-text (multipart upload)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Video generation is async: POST returns a job_id, then poll GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API surface

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | छवि निर्माण · सम्पादन |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | एसिंक संगीत |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | एसिंक 3D |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

यहाँ सूचीबद्ध नगरिएका अधिकांश एजेन्टहरू उसैगरी काम गर्छन् — OpenAI-संगत आधार URL सेट गर्नुहोस्:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** र थप।

Anthropic-संगत `/v1/messages` मार्फत: **claude-code-router** पनि `ANTHROPIC_BASE_URL`सँग जोडिन्छ।

**मोडेल ID**: तिनीहरूलाई `GET /v1/models` वा [मोडेल पृष्ठ](https://router.pleum.ai/models)मा फेला पार्नुहोस्। Continue ले सूची स्वतः तान्छ; OpenCode र केही अन्यमा मोडेलहरू तिनको config फाइलमा लेख्नुपर्छ। OpenRouter-ढाँचाका ID (`openai/gpt-5.5`) स्वतः रूपान्तरण हुन्छन्।

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent र gptme LiteLLM-आधारित छन् र सीधै जोडिन्छन् — तर तपाईं LiteLLM proxy राख्नुहुन्छ भने):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions नथप्नुहोस्
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

यहाँ सूचीबद्ध नभएको उपकरणसँग PleumRouter काम गराउनुभयो? PR स्वागत छ — **परीक्षण गरिएको** config स्निपेट (आधार URL, कुञ्जी env, मोडेल ID ढाँचा, र कुनै gotcha) सहित खण्ड थप्नुहोस्।

## License

[MIT](LICENSE)
