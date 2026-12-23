<div align="center">

# How to use PleumRouter

**350+ AI మోడల్‌ల కోసం ఒకే API కీ — OpenAI-అనుకూలమైనది, కొరియన్ వాన్ (KRW)‌లో బిల్ చేయబడుతుంది.**

[వెబ్‌సైట్](https://router.pleum.ai) · [డాక్యుమెంటేషన్](https://router.pleum.ai/docs) · [మోడల్‌లు](https://router.pleum.ai/models) · [ప్లేగ్రౌండ్](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter అనేది కొరియన్ మార్కెట్ కోసం నిర్మించిన AI గేట్‌వే: ఒకే కీ (`plm_…`), ఒకే బేస్ URL, 350+ మోడల్‌లు — GPT, Claude, Gemini, DeepSeek, Qwen, Solar మరియు మరిన్ని. ఇది **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, మరియు **Google Gemini** మాట్లాడుతుంది, కాబట్టి దాదాపు ప్రతి కోడింగ్ ఏజెంట్, IDE ప్లగిన్ మరియు SDK ఒక చిన్న కాన్ఫిగరేషన్ మార్పుతో అనుసంధానం అవుతాయి. టెక్స్ట్, embeddings, ఇమేజ్, స్పీచ్, మ్యూజిక్, వీడియో మరియు 3D — అన్నీ ఒకే కీ ద్వారా నడుస్తాయి.

**PleumRouter ఎందుకు?** ప్రతి ప్రొవైడర్ కోసం విడివిడిగా విదేశీ క్రెడిట్ కార్డులు మరియు USD ఇన్వాయిస్‌లతో సతమతమవకుండా, మీరు **ఒకేసారి KRW క్రెడిట్‌ను టాప్-అప్ చేస్తారు** మరియు ప్రతి మోడల్ అదే బ్యాలెన్స్ నుండి తీసుకుంటుంది. మోడల్ ధరలపై ఎలాంటి మార్కప్ లేదు, నెలవారీ రుసుము లేదు; టాప్-అప్ చేసేటప్పుడు ప్లాట్‌ఫారమ్ రుసుము వర్తిస్తుంది. వ్యాపార ధృవీకరణ తర్వాత అభ్యర్థనపై కొరియన్ పన్ను ఇన్వాయిస్‌లు (세금계산서) జారీ చేయబడతాయి, మరియు ప్రతి API కీకి PII మాస్కింగ్‌ను ఆన్ చేయవచ్చు.

ఈ రెపో [అధికారిక cookbook](https://router.pleum.ai/docs/cookbook)‌ను అనుసరించే ఇంటిగ్రేషన్ రెసిపీలను సేకరిస్తుంది. డాక్యుమెంటేషన్ మరియు లైవ్ మోడల్ కేటలాగ్‌తో చివరిగా తనిఖీ చేసినది: 2026-12-22.

> ⚠️ API హోస్ట్ `apirouter.pleum.ai`. మీరు ఏదైనా టూల్‌ను పాత `router.pleum.ai/v1` బేస్ URL‌తో సెటప్ చేసి ఉంటే, దాన్ని మార్చండి.

## ప్రారంభం

1. [సైన్ అప్ చేయండి](https://router.pleum.ai/signup) → డాష్‌బోర్డ్ → **API Keys** → ఒక కీని జారీ చేయండి (`plm_`‌తో ప్రారంభమవుతుంది).
2. మీ టూల్‌ను బేస్ URL‌కు పాయింట్ చేయండి:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# కొన్ని టూల్స్ బదులుగా OPENAI_BASE_URL‌ను చదువుతాయి — అదే విలువ, రెండింటినీ సెట్ చేయండి.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. స్మోక్ టెస్ట్:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

ప్రస్తుత రుసుములు మరియు సైన్అప్ బోనస్‌లు [ధరల పేజీ](https://router.pleum.ai/docs/pricing)లో ఉన్నాయి.

## ఇంటిగ్రేషన్‌లు

| వర్గం | టూల్స్ |
|---|---|
| [⚡ వన్-కమాండ్ లాంచర్](#cli) | `pleum` CLI |
| [🤖 టెర్మినల్ కోడింగ్ ఏజెంట్‌లు](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI ఏజెంట్‌లు](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDKలు](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 మల్టీమోడల్ API](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 మిగిలిన అన్నీ](#more) | OpenRouter-శైలి IDs, LiteLLM ప్రాక్సీ, 15+ అదనపు ఏజెంట్‌లు |

---

## <a id="cli"></a>⚡ pleum CLI — వేగవంతమైన మార్గం

అధికారిక CLI మీకు ఇష్టమైన ఏజెంట్‌ను ఇప్పటికే PleumRouterకు వైర్డ్ చేసి లాంచ్ చేస్తుంది.

```bash
npm install -g pleumrouter        # లేదా: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # బ్రౌజర్ లాగిన్ (SSH/CI: pleum login --device)
pleum claude                      # ఇవి కూడా: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # టెర్మినల్ చాట్ REPL
pleum models                      # ధరలతో అన్ని మోడల్‌ల జాబితా
```

ఆటో-లాంచ్‌కు మద్దతు: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` తన సెట్టింగ్‌లను ఆ రన్‌కు మాత్రమే వర్తింపజేస్తుంది. ఏకైక మినహాయింపు Antigravity (`agy`): దాని `settings.json` రన్ సమయంలో మార్చబడి, నిష్క్రమించేటప్పుడు పునరుద్ధరించబడుతుంది.

---

## <a id="terminal"></a>🤖 టెర్మినల్ / CLI ఏజెంట్‌లు

### Claude Code (Anthropic-అనుకూలమైనది)

Claude Code మరియు Claude Agent SDK టూల్‌లు Anthropic-అనుకూల `/v1/messages` ఎండ్‌పాయింట్ ద్వారా అనుసంధానం అవుతాయి.

```bash
# ANTHROPIC_BASE_URL రూట్ (/v1 లేదు) — CLI స్వయంగా /v1/messages జోడిస్తుంది.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # స్పష్టంగా ఖాళీగా ఉండాలి

claude --model claude-sonnet-5
```

మీరు ఇంతకు ముందు Claude Code‌లో సైన్ ఇన్ చేసి ఉంటే, `/logout`‌ను ఒకసారి రన్ చేసి, దాన్ని రీస్టార్ట్ చేసి, `/status`‌తో బేస్ URL‌ను తనిఖీ చేయండి.

> ⚠️ `ANTHROPIC_BASE_URL`‌లో `/v1`‌ను **పెట్టవద్దు** — అది `/v1/v1/messages` అవుతుంది మరియు విఫలమవుతుంది. టూల్ కాల్‌లు మరియు స్ట్రీమింగ్ ఎండ్-టు-ఎండ్ పనిచేస్తాయి, OpenAI-అనుకూల మోడల్‌లకు రూట్ చేసినప్పటికీ.

### Codex CLI (Responses API)

Codex అనేది OpenAI Responses API (`/v1/responses`) ద్వారా అనుసంధానం అవుతుంది; ఫిబ్రవరి 2026లో Codex నుండి Chat Completions పాత్ తొలగించబడింది.

```toml
# ~/.codex/config.toml
# model / model_provider డాక్యుమెంట్-రూట్ కీలు ([table] పైన ఉండాలి).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex /responses → /v1/responses జోడిస్తుంది
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex Responses API మాత్రమే సపోర్ట్ చేస్తుంది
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
// opencode.json   (లేదా: /connect → Other)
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

# Goose మాత్రమే
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: మోడల్ id ముందు openai/ ప్రిఫిక్స్ జోడించండి
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

రెండూ Google యొక్క నేటివ్ `/v1beta` ఫార్మాట్‌ను ఉపయోగిస్తాయి, కాబట్టి బేస్ URL అనేది `/v1beta` లేని రూట్.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ `~/.gemini/antigravity-cli/settings.json`‌లో `"modelProvider": "gemini"` లేకపోతే Antigravity కీని విస్మరిస్తుంది. `pleum agy` దీన్ని మీ కోసం చూసుకుంటుంది.

---

## <a id="ide"></a>🖥 IDE / GUI ఏజెంట్‌లు

### Cline · Roo Code · Kilo Code · Cursor

ప్రొవైడర్‌గా **OpenAI Compatible** (లేదా **Custom OpenAI**) ఎంచుకుని పేస్ట్ చేయండి:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ ఎల్లప్పుడూ **OpenAI Compatible స్లాట్** ఉపయోగించండి — ప్రత్యేక OpenRouter ఎంట్రీ openrouter.aiకి హార్డ్‌కోడ్ చేయబడింది మరియు విఫలమవుతుంది. **Cursor**కు బేస్ URL‌లో `/v1` మరియు ఖాళీ కాని కీ ఫీల్డ్ అవసరం. **Kilo Code**: మోడల్ జాబితా ఖాళీగానే ఉంటే, మోడల్ ID మాన్యువల్‌గా నమోదు చేయండి.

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

`model: AUTODETECT`తో Continue మోడల్ జాబితాను స్వయంచాలకంగా లాగుతుంది.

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

ఫీల్డ్ పేర్లు Zed వర్షన్ ప్రకారం మారవచ్చు — Zed డాక్యుమెంటేషన్ తనిఖీ చేయండి.

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex` రన్ చేయండి. ఇది ఒక ప్రత్యేక కీని మరియు PleumRouter ప్రొవైడర్‌ను `~/.codex/config.toml`‌లో రాస్తుంది, ఆ తర్వాత మీరు `pleum unwire codex` రన్ చేసే వరకు Codex వినియోగం మీ PleumRouter క్రెడిట్‌కు బిల్ చేయబడుతుంది.

**Claude Desktop**: Developer Mode‌ను ఆన్ చేయండి (Help → Troubleshooting → Enable Developer Mode), Developer → Configure Third-Party Inference తెరిచి, ఇవి నమోదు చేయండి:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

పూర్తి గైడ్‌లు: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDKలు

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
    base_url="https://apirouter.pleum.ai",   # రూట్, /v1 లేదు — SDK /v1/messages జోడిస్తుంది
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

## <a id="multimodal"></a>🎨 మల్టీమోడల్ — ఇమేజ్ · ఆడియో · వీడియో

ఈ ఎండ్‌పాయింట్‌లు అదే కీని ఉపయోగిస్తాయి. OpenAIలో సమానమైన పాత్ ఉన్నచోట పాత్‌లు దాన్ని అనుసరిస్తాయి, కానీ ఆమోదించబడే పారామీటర్‌లు మోడల్‌పై ఆధారపడి ఉంటాయి — [API రిఫరెన్స్](https://router.pleum.ai/docs/api) చూడండి. ప్రతి మోడాలిటీకి ఇతర మోడల్‌లను కనుగొనడానికి, [`GET /v1/models`](https://router.pleum.ai/models) ఉపయోగించండి.

```bash
# ఇమేజ్ జనరేషన్
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# టెక్స్ట్-టు-స్పీచ్ (ఆడియో బైట్‌లను అందిస్తుంది; ఖర్చు X-Cost-Krw హెడర్‌లో)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# స్పీచ్-టు-టెక్స్ట్ (మల్టీపార్ట్ అప్‌లోడ్)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# వీడియో జనరేషన్ అసింక్: POST job_id అందిస్తుంది, తర్వాత GET /v1/jobs/{job_id} పోల్ చేయండి
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API ఉపరితలం

| ఎండ్‌పాయింట్ | ప్రొటోకాల్ |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (స్ట్రీమింగ్, టూల్స్, విజన్) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | ఇమేజ్ జనరేషన్ · ఎడిటింగ్ |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | అసింక్ మ్యూజిక్ |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | అసింక్ వీడియో |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | అసింక్ 3D |
| `GET /v1/models` | మోడల్ కేటలాగ్ (పబ్లిక్) |
| `GET /v1/credits` | బ్యాలెన్స్ |

---

## <a id="more"></a>🔌 మరిన్ని ఏజెంట్‌లు

ఇక్కడ జాబితా చేయని చాలా ఏజెంట్‌లు అదే విధంగా పనిచేస్తాయి — OpenAI-అనుకూల బేస్ URL సెట్ చేయండి:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** మరియు మరిన్ని.

Anthropic-అనుకూల `/v1/messages` ద్వారా: **claude-code-router** కూడా `ANTHROPIC_BASE_URL`‌తో అనుసంధానం అవుతుంది.

**మోడల్ IDs**: వాటిని `GET /v1/models` వద్ద లేదా [మోడల్‌ల పేజీ](https://router.pleum.ai/models)లో కనుగొనండి. Continue జాబితాను స్వయంచాలకంగా తెచ్చుకుంటుంది; OpenCode మరియు మరికొన్నింటికి మోడల్‌లను వాటి కాన్ఫిగ్ ఫైల్‌లో రాయాలి. OpenRouter-ఫార్మాట్ IDs (`openai/gpt-5.5`) స్వయంచాలకంగా మార్చబడతాయి.

**LiteLLM ప్రాక్సీ** (Aider, OpenHands, Open Interpreter, SWE-agent మరియు gptme LiteLLM-ఆధారితమైనవి మరియు నేరుగా అనుసంధానం అవుతాయి — కానీ మీరు LiteLLM ప్రాక్సీని ఉంచుకుంటే):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ ప్రిఫిక్స్ → OpenAI-అనుకూల రూట్
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions జోడించవద్దు
      api_key: os.environ/PLEUM_API_KEY
```

---

## సహకారం

ఇక్కడ జాబితా చేయని టూల్‌తో PleumRouter పని చేసేలా చేశారా? PRలు స్వాగతం — **టెస్ట్ చేసిన** కాన్ఫిగ్ స్నిప్పెట్‌తో (బేస్ URL, కీ env, మోడల్ ID ఫార్మాట్, మరియు ఏ గాట్చాలు) ఒక విభాగాన్ని జోడించండి.

## లైసెన్స్

[MIT](LICENSE)
