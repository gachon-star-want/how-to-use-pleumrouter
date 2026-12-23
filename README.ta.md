<div align="center">

# How to use PleumRouter

**350+ AI மாதிரிகளுக்கு ஒரே API விசை — OpenAI-இணக்கமானது, கொரிய வோன் (KRW)-ல் பில் செய்யப்படுகிறது.**

[வலைத்தளம்](https://router.pleum.ai) · [ஆவணங்கள்](https://router.pleum.ai/docs) · [மாதிரிகள்](https://router.pleum.ai/models) · [விளையாட்டுக்களம்](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերேն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter என்பது கொரிய சந்தைக்காக கட்டப்பட்ட ஒரு AI நுழைவாயில்: ஒரே விசை (`plm_…`), ஒரே அடிப்படை URL, 350+ மாதிரிகள் — GPT, Claude, Gemini, DeepSeek, Qwen, Solar மற்றும் பல. இது **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, மற்றும் **Google Gemini** பேசுகிறது, எனவே ஏறக்குறைய ஒவ்வொரு குறியீட்டு முகவர், IDE செருகுநிரல், மற்றும் SDK-ம் ஒரு சிறிய உள்ளமைவு மாற்றத்துடன் இணைகிறது. உரை, embeddings, படம், பேச்சு, இசை, வீடியோ மற்றும் 3D அனைத்தும் ஒரே விசை வழியாக இயங்குகின்றன.

**PleumRouter ஏன்?** ஒவ்வொரு வழங்குநருக்கும் தனித்தனியாக வெளிநாட்டு கிரெடிட் கார்டுகள் மற்றும் USD பில்களை சமாளிப்பதற்கு பதிலாக, நீங்கள் **ஒருமுறை KRW கிரெடிட்டை நிரப்புகிறீர்கள்**, ஒவ்வொரு மாதிரியும் அதே இருப்பிலிருந்து எடுக்கிறது. மாதிரி விலைகளில் கூடுதல் விலையேற்றம் இல்லை, மாதக் கட்டணமும் இல்லை; நிரப்பும்போது ஒரு தளக் கட்டணம் விதிக்கப்படுகிறது. வணிகச் சரிபார்ப்புக்குப் பிறகு கோரிக்கையின் பேரில் கொரிய வரி பில்கள் (세금계산서) வழங்கப்படுகின்றன, மேலும் ஒவ்வொரு API விசைக்கும் PII மறைப்பை இயக்கலாம்.

இந்த ரெப்போ [அதிகாரப்பூர்வ cookbook](https://router.pleum.ai/docs/cookbook)-ஐப் பின்பற்றும் ஒருங்கிணைப்பு செய்முறைகளை சேகரிக்கிறது. ஆவணங்கள் மற்றும் நேரடி மாதிரிப் பட்டியலுடன் கடைசியாகச் சரிபார்க்கப்பட்டது: 2026-12-22.

> ⚠️ API ஹோஸ்ட் `apirouter.pleum.ai` ஆகும். பழைய `router.pleum.ai/v1` அடிப்படை URL-உடன் ஒரு கருவியை அமைத்திருந்தால், அதை மாற்றவும்.

## தொடக்கம்

1. [பதிவு செய்க](https://router.pleum.ai/signup) → டாஷ்போர்டு → **API Keys** → ஒரு விசையை வெளியிடுங்கள் (`plm_` உடன் தொடங்குகிறது).
2. உங்கள் கருவியை அடிப்படை URL-க்கு சுட்டி:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# சில கருவிகள் அதற்கு பதிலாக OPENAI_BASE_URL-ஐ வாசிக்கின்றன — அதே மதிப்பு, இரண்டையும் அமைக்கவும்.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. புகை சோதனை:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

தற்போதைய கட்டணங்களும் பதிவு போனஸ்களும் [விலைப் பக்கத்தில்](https://router.pleum.ai/docs/pricing) உள்ளன.

## ஒருங்கிணைப்புகள்

| பிரிவு | கருவிகள் |
|---|---|
| [⚡ ஒரு-கட்டளை தொடக்கி](#cli) | `pleum` CLI |
| [🤖 முனைய குறியீட்டு முகவர்கள்](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI முகவர்கள்](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK-கள்](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 பல்பயன் API](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 மீதமுள்ள அனைத்தும்](#more) | OpenRouter-பாணி IDs, LiteLLM ப்ராக்ஸி, 15+ கூடுதல் முகவர்கள் |

---

## <a id="cli"></a>⚡ pleum CLI — விரைவான பாதை

அதிகாரப்பூர்வ CLI உங்களுக்கு பிடித்த முகவரை ஏற்கனவே PleumRouter உடன் இணைக்கப்பட்டதாக தொடங்குகிறது.

```bash
npm install -g pleumrouter        # அல்லது: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # உலாவி உள்நுழைவு (SSH/CI: pleum login --device)
pleum claude                      # இவையும்: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # முனைய அரட்டை REPL
pleum models                      # விலைகளுடன் அனைத்து மாதிரிகளின் பட்டியல்
```

தானியக்க தொடக்கத்திற்கு ஆதரவு: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` அதன் அமைப்புகளை அந்த இயக்கத்திற்கு மட்டுமே பயன்படுத்துகிறது. ஒரே விதிவிலக்கு Antigravity (`agy`): அதன் `settings.json` இயக்கத்தின்போது மாற்றப்பட்டு வெளியேறும்போது மீட்டமைக்கப்படுகிறது.

---

## <a id="terminal"></a>🤖 முனைய / CLI முகவர்கள்

### Claude Code (Anthropic-இணக்கமானது)

Claude Code மற்றும் Claude Agent SDK கருவிகள் Anthropic-இணக்கமான `/v1/messages` முனைப்புப்புள்ளி வழியாக இணைகின்றன.

```bash
# ANTHROPIC_BASE_URL ரூட் ஆகும் (/v1 இல்லை) — CLI தானாக /v1/messages-ஐ சேர்க்கிறது.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # வெளிப்படையாக காலியாக இருக்க வேண்டும்

claude --model claude-sonnet-5
```

நீங்கள் முன்பு Claude Code-ல் உள்நுழைந்திருந்தால், `/logout`-ஐ ஒருமுறை இயக்கி, அதை மறுதொடக்கம் செய்து, `/status` மூலம் அடிப்படை URL-ஐச் சரிபார்க்கவும்.

> ⚠️ `ANTHROPIC_BASE_URL`-ல் `/v1`-ஐ **வைக்க வேண்டாம்** — அது `/v1/v1/messages` ஆகி தோல்வியடையும். கருவி அழைப்புகள் மற்றும் ஸ்ட்ரீமிங் முழுமையாக வேலை செய்கின்றன, OpenAI-இணக்கமான மாதிரிகளுக்கு திசைதிருப்பினாலும் கூட.

### Codex CLI (Responses API)

Codex என்பது OpenAI Responses API (`/v1/responses`) வழியாக இணைகிறது; பிப்ரவரி 2026-ல் Codex-லிருந்து Chat Completions பாதை அகற்றப்பட்டது.

```toml
# ~/.codex/config.toml
# model / model_provider ஆவண-ரூட் விசைகள் ([table]-க்கு மேலே இருக்க வேண்டும்).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex /responses → /v1/responses-ஐ சேர்க்கிறது
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex Responses API-ஐ மட்டுமே ஆதரிக்கிறது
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
// opencode.json   (அல்லது: /connect → Other)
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

# Goose மட்டும்
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: மாதிரி id-க்கு முன் openai/ முன்னொட்டை சேர்க்கவும்
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

இரண்டும் Google-இன் சொந்த `/v1beta` வடிவத்தைப் பயன்படுத்துகின்றன, எனவே அடிப்படை URL என்பது `/v1beta` இல்லாத ரூட் ஆகும்.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ `~/.gemini/antigravity-cli/settings.json`-ல் `"modelProvider": "gemini"` இல்லையென்றால் Antigravity விசையைப் புறக்கணிக்கும். `pleum agy` இதை உங்களுக்காகக் கையாளுகிறது.

---

## <a id="ide"></a>🖥 IDE / GUI முகவர்கள்

### Cline · Roo Code · Kilo Code · Cursor

வழங்குநராக **OpenAI Compatible** (அல்லது **Custom OpenAI**)-ஐ தேர்ந்தெடுத்து ஒட்டவும்:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ எப்போதும் **OpenAI Compatible ஸ்லாட்டை** பயன்படுத்துங்கள் — பிரத்யேக OpenRouter உள்ளீடு openrouter.ai-க்கு கடினக்குறியீடு செய்யப்பட்டுள்ளது மற்றும் தோல்வியடையும். **Cursor**-க்கு அடிப்படை URL-ல் `/v1` மற்றும் காலியற்ற விசை புலம் தேவை. **Kilo Code**: மாதிரி பட்டியல் காலியாகவே இருந்தால், மாதிரி ID-ஐ கைமுறையாக உள்ளிடவும்.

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

`model: AUTODETECT` உடன் Continue மாதிரி பட்டியலை தானாக இழுக்கிறது.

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

புலப் பெயர்கள் Zed பதிப்பின் அடிப்படையில் வேறுபடலாம் — Zed ஆவணங்களை சரிபார்க்கவும்.

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex`-ஐ இயக்கவும். இது ஒரு பிரத்யேக விசையையும் PleumRouter வழங்குநரையும் `~/.codex/config.toml`-ல் எழுதுகிறது, பின்னர் நீங்கள் `pleum unwire codex` இயக்கும் வரை Codex பயன்பாடு உங்கள் PleumRouter கிரெடிட்டில் பில் செய்யப்படும்.

**Claude Desktop**: Developer Mode-ஐ இயக்கவும் (Help → Troubleshooting → Enable Developer Mode), Developer → Configure Third-Party Inference-ஐத் திறந்து, பின்வருவனவற்றை உள்ளிடவும்:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

முழு வழிகாட்டிகள்: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK-கள்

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
    base_url="https://apirouter.pleum.ai",   # ரூட், /v1 இல்லை — SDK /v1/messages-ஐ சேர்க்கிறது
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

## <a id="multimodal"></a>🎨 பல்பயன் — படம் · ஆடியோ · வீடியோ

இந்த எண்ட்பாயிண்ட்கள் அதே விசையைப் பயன்படுத்துகின்றன. OpenAI-ல் இணையான பாதை இருக்கும் இடங்களில் பாதைகள் அதைப் பின்பற்றுகின்றன, ஆனால் ஏற்கப்படும் அளவுருக்கள் மாதிரியைப் பொறுத்தவை — [API குறிப்பைப்](https://router.pleum.ai/docs/api) பார்க்கவும். ஒவ்வொரு வகைமைக்கும் மற்ற மாதிரிகளைக் கண்டறிய, [`GET /v1/models`](https://router.pleum.ai/models)-ஐப் பயன்படுத்தவும்.

```bash
# பட உருவாக்கம்
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# உரை-இருந்து-பேச்சு (ஆடியோ பைட்டுகளை திருப்பி அளிக்கிறது; செலவு X-Cost-Krw தலைப்பில்)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# பேச்சு-இருந்து-உரை (பல பகுதி பதிவேற்றம்)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# வீடியோ உருவாக்கம் ஒத்திசைவற்றது: POST ஒரு job_id-ஐ திருப்பி அளிக்கிறது, பிறகு GET /v1/jobs/{job_id}-ஐ வாக்களிக்கவும்
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API மேற்பரப்பு

| முனைப்புப்புள்ளி | நெறிமுறை |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (ஸ்ட்ரீமிங், கருவிகள், பார்வை) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | பட உருவாக்கம் · திருத்தம் |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | ஒத்திசைவற்ற இசை |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | ஒத்திசைவற்ற வீடியோ |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | ஒத்திசைவற்ற 3D |
| `GET /v1/models` | மாதிரி அட்டவணை (பொது) |
| `GET /v1/credits` | இருப்பு |

---

## <a id="more"></a>🔌 மேலும் முகவர்கள்

இங்கே பட்டியலிடப்படாத பெரும்பாலான முகவர்கள் அதேபோல் வேலை செய்கின்றன — OpenAI-இணக்கமான அடிப்படை URL-ஐ அமைக்கவும்:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** மற்றும் பல.

Anthropic-இணக்கமான `/v1/messages` வழியாக: **claude-code-router**-ம் `ANTHROPIC_BASE_URL` உடன் இணைகிறது.

**மாதிரி IDs**: அவற்றை `GET /v1/models`-ல் அல்லது [மாதிரிகள் பக்கத்தில்](https://router.pleum.ai/models) கண்டுபிடிக்கவும். Continue பட்டியலை தானாக இழுக்கிறது; OpenCode மற்றும் வேறு சிலவற்றுக்கு மாதிரிகளை அவற்றின் உள்ளமைவு கோப்பில் எழுத வேண்டும். OpenRouter-வடிவ IDs (`openai/gpt-5.5`) தானாக மாற்றப்படுகின்றன.

**LiteLLM ப்ராக்ஸி** (Aider, OpenHands, Open Interpreter, SWE-agent மற்றும் gptme ஆகியவை LiteLLM-அடிப்படையிலானவை மற்றும் நேரடியாக இணைகின்றன — ஆனால் நீங்கள் LiteLLM ப்ராக்ஸியை வைத்திருந்தால்):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ முன்னொட்டு → OpenAI-இணக்கமான வழி
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions-ஐ சேர்க்க வேண்டாம்
      api_key: os.environ/PLEUM_API_KEY
```

---

## பங்களிப்பு

இங்கே பட்டியலிடப்படாத ஒரு கருவியுடன் PleumRouter-ஐ வேலை செய்ய வைத்தீர்களா? PR-கள் வரவேற்கப்படுகின்றன — ஒரு **சோதிக்கப்பட்ட** உள்ளமைவு ஸ்னிப்பெட்டுடன் (அடிப்படை URL, விசை env, மாதிரி ID வடிவம், மற்றும் ஏதேனும் gotcha) ஒரு பிரிவைச் சேர்க்கவும்.

## உரிமம்

[MIT](LICENSE)
