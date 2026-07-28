<div align="center">

# How to use PleumRouter

**ఒకే API కీ ద్వారా 480+ AI మోడల్‌లు — OpenAI-అనుకూలమైనది, కొరియన్ వాన్ (KRW)‌లో బిల్ చేయబడుతుంది.**

[వెబ్‌సైట్](https://pleum.ai) · [డాక్యుమెంటేషన్](https://pleum.ai/docs) · [మోడల్‌లు](https://pleum.ai/models) · [ప్లేగ్రౌండ్](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter అనేది కొరియన్ మార్కెట్ కోసం నిర్మించిన AI గేట్‌వే: ఒకే కీ (`plm_…`), ఒకే బేస్ URL, మరియు 65 ప్రొవైడర్‌ల నుండి 480+ మోడల్‌లు — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE మరియు మరిన్ని. ఇది **OpenAI Chat Completions**, **Anthropic Messages**, మరియు **OpenAI Responses** మాట్లాడుతుంది, కాబట్టి దాదాపు ప్రతి కోడింగ్ ఏజెంట్, IDE ప్లగిన్ మరియు SDK ఒకే లైన్ కాన్ఫిగరేషన్ మార్పుతో అనుసంధానం అవుతాయి. టెక్స్ట్, embeddings, ఇమేజ్, స్పీచ్ మరియు వీడియో — అన్నీ ఒకే కీ ద్వారా నడుస్తాయి.

**PleumRouter ఎందుకు?** ప్రతి ప్రొవైడర్ కోసం విడివిడిగా విదేశీ క్రెడిట్ కార్డులు మరియు USD ఇన్వాయిస్‌లతో సతమతమవకుండా, మీరు **ఒకేసారి KRW క్రెడిట్‌ను టాప్-అప్ చేస్తారు** మరియు ప్రతి మోడల్ — OpenAI, Anthropic, Google మరియు 62 ఇతరులు — అదే బ్యాలెన్స్ నుండి తీసుకుంటాయి, కొరియన్ పన్ను ఇన్వాయిస్ (세금계산서 / కొరియన్ VAT ఇన్వాయిస్) అందుబాటులో ఉంది. సైన్ అప్ చేసినప్పుడు **₩1,000 ఉచిత క్రెడిట్** లభిస్తుంది; మీ మొదటి టాప్-అప్ **₩5,000 బోనస్**‌ను అన్‌లాక్ చేస్తుంది. కొరియన్ గోప్యతా చట్టం PIPA (కొరియా వ్యక్తిగత డేటా రక్షణ చట్టం) అంతర్గతంగా నిర్మించబడింది.

ఈ రెపో **ధృవీకరించబడిన ఇంటిగ్రేషన్ రెసిపీలను** సేకరిస్తుంది. కింద ఉన్న ప్రతి స్నిప్పెట్ లైవ్ గేట్‌వేపై పరీక్షించబడింది.

## ప్రారంభం

1. [సైన్ అప్ చేయండి](https://pleum.ai/signup) → డాష్‌బోర్డ్ → **API Keys** → ఒక కీని జారీ చేయండి (`plm_`‌తో ప్రారంభమవుతుంది).
2. మీ టూల్‌ను బేస్ URL‌కు పాయింట్ చేయండి:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# కొన్ని ఏజెంట్‌లు (OpenCode, Crush) PLEUM_API_KEY‌ను చదువుతాయి — అదే కీ, రెండింటినీ సెట్ చేయండి.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. స్మోక్ టెస్ట్:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

సైన్ అప్‌పై ₩1,000 ఉచిత క్రెడిట్ మరియు మొదటి టాప్-అప్‌పై ₩5,000 బోనస్ లభిస్తుంది.

## ఇంటిగ్రేషన్‌లు

| వర్గం | టూల్స్ |
|---|---|
| [⚡ వన్-కమాండ్ లాంచర్](#-pleum-cli--వేగవంతమైన-మార్గం) | `pleum` CLI |
| [🤖 టెర్మినల్ కోడింగ్ ఏజెంట్‌లు](#-టెర్మినల్--cli-ఏజెంట్‌లు) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI ఏజెంట్‌లు](#-ide--gui-ఏజెంట్‌లు) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKలు](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 మల్టీమోడల్ API](#-మల్టీమోడల్--ఇమేజ్--ఆడియో--వీడియో) | Images, TTS, STT, Video, Embeddings |
| [🔌 మిగిలిన అన్నీ](#-మరిన్ని-ఏజెంట్‌లు) | OpenRouter-శైలి IDs, LiteLLM ప్రాక్సీ, 15+ అదనపు ఏజెంట్‌లు |

---

## ⚡ pleum CLI — వేగవంతమైన మార్గం

అధికారిక CLI మీకు ఇష్టమైన ఏజెంట్‌ను ఇప్పటికే PleumRouterకు వైర్డ్ చేసి లాంచ్ చేస్తుంది. ఏ కాన్ఫిగ్ ఫైల్‌లు తాకబడవు.

```bash
npm install -g pleumrouter        # లేదా: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # బ్రౌజర్ లాగిన్, కీ ఆటో-ఇష్యూ మరియు సేవ్ అవుతుంది
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # టెర్మినల్ చాట్ REPL
pleum models                      # ధరలతో అన్ని మోడల్‌ల జాబితా
```

ఆటో-లాంచ్‌కు మద్దతు: `claude` · `aider` · `codex` · `goose` · `openhands` (అలాగే `opencode` · `crush` కోసం కాన్ఫిగ్ స్నిప్పెట్‌లు). మీ ఇప్పటికే ఉన్న టూల్ కాన్ఫిగ్‌లు ఎప్పటికీ సవరించబడవు.

---

## 🤖 టెర్మినల్ / CLI ఏజెంట్‌లు

### Claude Code (Anthropic-అనుకూలమైనది)

Claude Code మరియు Claude Agent SDK టూల్‌లు Anthropic-అనుకూల `/v1/messages` ఎండ్‌పాయింట్ ద్వారా అనుసంధానం అవుతాయి.

```bash
# ANTHROPIC_BASE_URL రూట్ (/v1 లేదు) — CLI స్వయంగా /v1/messages జోడిస్తుంది.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# అధికారిక CLI ANTHROPIC_API_KEY‌ను ఇష్టపడుతుంది; జాగ్రత్తకోసం రెండింటినీ సెట్ చేయండి.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL`‌లో `/v1`‌ను **పెట్టవద్దు** — అది `/v1/v1/messages` అవుతుంది మరియు విఫలమవుతుంది. టూల్ కాల్‌లు మరియు స్ట్రీమింగ్ ఎండ్-టు-ఎండ్ పనిచేస్తాయి, OpenAI-అనుకూల మోడల్‌లకు రూట్ చేసినప్పటికీ.

### Codex CLI (Responses API)

Codex అనేది OpenAI Responses API (`/v1/responses`) ద్వారా అనుసంధానం అవుతుంది; ఫిబ్రవరి 2026లో Codex నుండి Chat Completions పాత్ తొలగించబడింది.

```toml
# ~/.codex/config.toml
# model / model_provider డాక్యుమెంట్-రూట్ కీలు ([table] పైన ఉండాలి).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex /responses → /v1/responses జోడిస్తుంది
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex Responses API మాత్రమే సపోర్ట్ చేస్తుంది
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
// opencode.json   (లేదా: /connect → Other)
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

# Goose / OpenHands: మోడల్ id ముందు openai/ ప్రిఫిక్స్ జోడించండి
#   model = openai/gpt-4.1
```

### Gemini CLI

అప్‌స్ట్రీమ్ Gemini CLIకి బాహ్య OpenAI-అనుకూల ఎండ్‌పాయింట్‌లకు బలహీనమైన మద్దతు ఉంది; మీకు OpenAI-అనుకూల wrapper లేదా fork అవసరం కావచ్చు.

---

## 🖥 IDE / GUI ఏజెంట్‌లు

### Cline · Roo Code · Kilo Code · Cursor

ప్రొవైడర్‌గా **OpenAI Compatible** (లేదా **Custom OpenAI**) ఎంచుకుని పేస్ట్ చేయండి:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ ఎల్లప్పుడూ **OpenAI Compatible స్లాట్** ఉపయోగించండి — ప్రత్యేక OpenRouter ఎంట్రీ openrouter.aiకి హార్డ్‌కోడ్ చేయబడింది మరియు విఫలమవుతుంది. **Cursor**కు బేస్ URL‌లో `/v1` మరియు ఖాళీ కాని కీ ఫీల్డ్ అవసరం. **Kilo Code**లో ఒక తెలిసిన సమస్య (#681) ఉంది — కస్టమ్ బేస్ URL మోడల్ లిస్టింగ్‌కు పంపబడదు — మోడల్ ID మాన్యువల్‌గా నమోదు చేయండి.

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

`model: AUTODETECT`తో Continue మోడల్ జాబితాను స్వయంచాలకంగా లాగుతుంది.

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

ఫీల్డ్ పేర్లు Zed వర్షన్ ప్రకారం మారవచ్చు — Zed డాక్యుమెంటేషన్ తనిఖీ చేయండి.

---

## 📦 SDKలు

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
    base_url="https://router.pleum.ai",   # రూట్, /v1 లేదు — SDK /v1/messages జోడిస్తుంది
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # ఏ PleumRouter మోడల్ అయినా పనిచేస్తుంది
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 మల్టీమోడల్ — ఇమేజ్ · ఆడియో · వీడియో

అన్ని మోడాలిటీలు ఒకే కీపై OpenAI-అనుకూల HTTP ఎండ్‌పాయింట్‌లు. [`GET /v1/models`](https://pleum.ai/models) నుండి మోడాలిటీని సపోర్ట్ చేసే మోడల్‌ను ఎంచుకోండి.

```bash
# ఇమేజ్ జనరేషన్
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# టెక్స్ట్-టు-స్పీచ్ (ఆడియో బైట్‌లను అందిస్తుంది; ఖర్చు X-Cost-Krw హెడర్‌లో)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# స్పీచ్-టు-టెక్స్ట్ (మల్టీపార్ట్ అప్‌లోడ్)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# వీడియో జనరేషన్ అసింక్: POST job_id అందిస్తుంది, తర్వాత GET /v1/jobs/{job_id} పోల్ చేయండి
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API ఉపరితలం

| ఎండ్‌పాయింట్ | ప్రొటోకాల్ |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (స్ట్రీమింగ్, టూల్స్, విజన్) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | ఇమేజ్ జనరేషన్ |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | అసింక్ వీడియో |
| `GET /v1/models` | మోడల్ కేటలాగ్ (పబ్లిక్) |
| `GET /v1/credits` | బ్యాలెన్స్ |

---

## 🔌 మరిన్ని ఏజెంట్‌లు

ఇక్కడ జాబితా చేయని చాలా ఏజెంట్‌లు అదే విధంగా పనిచేస్తాయి — OpenAI-అనుకూల బేస్ URL సెట్ చేయండి:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** మరియు మరిన్ని.

Anthropic-అనుకూల `/v1/messages` ద్వారా: **claude-code-router** కూడా `ANTHROPIC_BASE_URL`‌తో అనుసంధానం అవుతుంది.

**మోడల్ IDs**: వాటిని `GET /v1/models` వద్ద లేదా [మోడల్‌ల పేజీ](https://pleum.ai/models)లో కనుగొనండి. Cline, Continue, OpenCode మరియు ఇతరులు జాబితాను స్వయంచాలకంగా లాగుతాయి. OpenRouter-ఫార్మాట్ IDs (`openai/gpt-4.1`) స్వయంచాలకంగా మార్చబడతాయి.

**LiteLLM ప్రాక్సీ** (Aider, OpenHands, Open Interpreter, SWE-agent మరియు gptme LiteLLM-ఆధారితమైనవి మరియు నేరుగా అనుసంధానం అవుతాయి — కానీ మీరు LiteLLM ప్రాక్సీని ఉంచుకుంటే):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ ప్రిఫిక్స్ → OpenAI-అనుకూల రూట్
      api_base: https://router.pleum.ai/v1           # /chat/completions జోడించవద్దు
      api_key: os.environ/PLEUM_API_KEY
```

---

## సహకారం

ఇక్కడ జాబితా చేయని టూల్‌తో PleumRouter పని చేసేలా చేశారా? PRలు స్వాగతం — **టెస్ట్ చేసిన** కాన్ఫిగ్ స్నిప్పెట్‌తో (బేస్ URL, కీ env, మోడల్ ID ఫార్మాట్, మరియు ఏ గాట్చాలు) ఒక విభాగాన్ని జోడించండి.

## లైసెన్స్

[MIT](LICENSE)
