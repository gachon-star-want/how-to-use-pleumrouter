<div align="center">

# How to use PleumRouter

**ஒரே API விசையில் 480+ AI மாதிரிகள் — OpenAI-இணக்கமானது, கொரிய வோன் (KRW)-ல் பில் செய்யப்படுகிறது.**

[வலைத்தளம்](https://pleum.ai) · [ஆவணங்கள்](https://pleum.ai/docs) · [மாதிரிகள்](https://pleum.ai/models) · [விளையாட்டுக்களம்](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերேն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter என்பது கொரிய சந்தைக்காக கட்டப்பட்ட ஒரு AI நுழைவாயில்: ஒரே விசை (`plm_…`), ஒரே அடிப்படை URL, மற்றும் 65 வழங்குநர்களிடமிருந்து 480+ மாதிரிகள் — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE மற்றும் பல. இது **OpenAI Chat Completions**, **Anthropic Messages**, மற்றும் **OpenAI Responses** பேசுகிறது, எனவே ஏறக்குறைய ஒவ்வொரு குறியீட்டு முகவர், IDE செருகுநிரல், மற்றும் SDK-ம் ஒரே வரி உள்ளமைவு மாற்றத்துடன் இணைகிறது. உரை, embeddings, படம், பேச்சு மற்றும் வீடியோ அனைத்தும் ஒரே விசை வழியாகச் செல்கின்றன.

**PleumRouter ஏன்?** ஒவ்வொரு வழங்குநருக்கும் தனித்தனியாக வெளிநாட்டு கிரெடிட் கார்டுகள் மற்றும் USD பில்களை சமாளிப்பதற்கு பதிலாக, நீங்கள் **ஒருமுறை KRW கிரெடிட்டை நிரப்புகிறீர்கள்**, ஒவ்வொரு மாதிரியும் — OpenAI, Anthropic, Google மற்றும் 62 மற்றவை — அதே இருப்பிலிருந்து எடுக்கின்றன, கொரிய வரி பில் (세금계산서 / கொரிய VAT பில்) கிடைக்கிறது. பதிவு செய்தால் **₩1,000 இலவச கிரெடிட்** கிடைக்கிறது; உங்கள் முதல் நிரப்பல் **₩5,000 போனஸை** திறக்கிறது. கொரிய தனியுரிமைச் சட்டம் PIPA (கொரியாவின் தனிப்பட்ட தரவு பாதுகாப்புச் சட்டம்) உள்ளமைக்கப்பட்டுள்ளது.

இந்த ரெப்போ **சரிபார்க்கப்பட்ட ஒருங்கிணைப்பு செய்முறைகளை** சேகரிக்கிறது. கீழே உள்ள ஒவ்வொரு ஸ்னிப்பெட்டும் நேரடி நுழைவாயிலில் சோதிக்கப்பட்டது.

## தொடக்கம்

1. [பதிவு செய்க](https://pleum.ai/signup) → டாஷ்போர்டு → **API Keys** → ஒரு விசையை வெளியிடுங்கள் (`plm_` உடன் தொடங்குகிறது).
2. உங்கள் கருவியை அடிப்படை URL-க்கு சுட்டி:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# சில முகவர்கள் (OpenCode, Crush) PLEUM_API_KEY-ஐ வாசிக்கின்றன — அதே விசை, இரண்டையும் அமைக்கவும்.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. புகை சோதனை:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

பதிவு செய்தால் ₩1,000 இலவச கிரெடிட் மற்றும் முதல் நிரப்பலில் ₩5,000 போனஸ் கிடைக்கிறது.

## ஒருங்கிணைப்புகள்

| பிரிவு | கருவிகள் |
|---|---|
| [⚡ ஒரு-கட்டளை தொடக்கி](#-pleum-cli--விரைவான-பாதை) | `pleum` CLI |
| [🤖 முனைய குறியீட்டு முகவர்கள்](#-முனைய--cli-முகவர்கள்) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI முகவர்கள்](#-ide--gui-முகவர்கள்) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK-கள்](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 பல்பயன் API](#-பல்பயன்--படம்--ஆடியோ--வீடியோ) | Images, TTS, STT, Video, Embeddings |
| [🔌 மீதமுள்ள அனைத்தும்](#-மேலும்-முகவர்கள்) | OpenRouter-பாணி IDs, LiteLLM ப்ராக்ஸி, 15+ கூடுதல் முகவர்கள் |

---

## ⚡ pleum CLI — விரைவான பாதை

அதிகாரப்பூர்வ CLI உங்களுக்கு பிடித்த முகவரை ஏற்கனவே PleumRouter உடன் இணைக்கப்பட்டதாக தொடங்குகிறது. எந்த உள்ளமைவு கோப்புகளும் தொடப்படவில்லை.

```bash
npm install -g pleumrouter        # அல்லது: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # உலாவி உள்நுழைவு, விசை தானாக வெளியிடப்பட்டு சேமிக்கப்படுகிறது
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # முனைய அரட்டை REPL
pleum models                      # விலைகளுடன் அனைத்து மாதிரிகளின் பட்டியல்
```

தானியக்க தொடக்கத்திற்கு ஆதரவு: `claude` · `aider` · `codex` · `goose` · `openhands` (`opencode` · `crush`-க்கு உள்ளமைவு ஸ்னிப்பெட்டுகளும்). உங்கள் தற்போதைய கருவி உள்ளமைவுகள் ஒருபோதும் மாற்றப்படாது.

---

## 🤖 முனைய / CLI முகவர்கள்

### Claude Code (Anthropic-இணக்கமானது)

Claude Code மற்றும் Claude Agent SDK கருவிகள் Anthropic-இணக்கமான `/v1/messages` முனைப்புப்புள்ளி வழியாக இணைகின்றன.

```bash
# ANTHROPIC_BASE_URL ரூட் ஆகும் (/v1 இல்லை) — CLI தானாக /v1/messages-ஐ சேர்க்கிறது.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# அதிகாரப்பூர்வ CLI ANTHROPIC_API_KEY-ஐ விரும்புகிறது; பாதுகாப்பிற்கு இரண்டையும் அமைக்கவும்.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL`-ல் `/v1`-ஐ **வைக்க வேண்டாம்** — அது `/v1/v1/messages` ஆகி தோல்வியடையும். கருவி அழைப்புகள் மற்றும் ஸ்ட்ரீமிங் முழுமையாக வேலை செய்கின்றன, OpenAI-இணக்கமான மாதிரிகளுக்கு திசைதிருப்பினாலும் கூட.

### Codex CLI (Responses API)

Codex என்பது OpenAI Responses API (`/v1/responses`) வழியாக இணைகிறது; பிப்ரவரி 2026-ல் Codex-லிருந்து Chat Completions பாதை அகற்றப்பட்டது.

```toml
# ~/.codex/config.toml
# model / model_provider ஆவண-ரூட் விசைகள் ([table]-க்கு மேலே இருக்க வேண்டும்).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex /responses → /v1/responses-ஐ சேர்க்கிறது
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex Responses API-ஐ மட்டுமே ஆதரிக்கிறது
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
// opencode.json   (அல்லது: /connect → Other)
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

# Goose / OpenHands: மாதிரி id-க்கு முன் openai/ முன்னொட்டை சேர்க்கவும்
#   model = openai/gpt-4.1
```

### Gemini CLI

மேலோடை Gemini CLI-க்கு வெளிப்புற OpenAI-இணக்கமான முனைப்புப்புள்ளிகளுக்கு பலவீனமான ஆதரவு உள்ளது; உங்களுக்கு OpenAI-இணக்கமான wrapper அல்லது fork தேவைப்படலாம்.

---

## 🖥 IDE / GUI முகவர்கள்

### Cline · Roo Code · Kilo Code · Cursor

வழங்குநராக **OpenAI Compatible** (அல்லது **Custom OpenAI**)-ஐ தேர்ந்தெடுத்து ஒட்டவும்:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ எப்போதும் **OpenAI Compatible ஸ்லாட்டை** பயன்படுத்துங்கள் — பிரத்யேக OpenRouter உள்ளீடு openrouter.ai-க்கு கடினக்குறியீடு செய்யப்பட்டுள்ளது மற்றும் தோல்வியடையும். **Cursor**-க்கு அடிப்படை URL-ல் `/v1` மற்றும் காலியற்ற விசை புலம் தேவை. **Kilo Code**-ல் ஒரு அறியப்பட்ட பிரச்சினை (#681) உள்ளது — தனிப்பயன் அடிப்படை URL மாதிரி பட்டியலிடலுக்கு அனுப்பப்படாது — மாதிரி ID-ஐ கைமுறையாக உள்ளிடவும்.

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

`model: AUTODETECT` உடன் Continue மாதிரி பட்டியலை தானாக இழுக்கிறது.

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

புலப் பெயர்கள் Zed பதிப்பின் அடிப்படையில் வேறுபடலாம் — Zed ஆவணங்களை சரிபார்க்கவும்.

---

## 📦 SDK-கள்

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
    base_url="https://router.pleum.ai",   # ரூட், /v1 இல்லை — SDK /v1/messages-ஐ சேர்க்கிறது
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # எந்த PleumRouter மாதிரியும் வேலை செய்யும்
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 பல்பயன் — படம் · ஆடியோ · வீடியோ

அனைத்து முறைமைகளும் ஒரே விசையில் OpenAI-இணக்கமான HTTP முனைப்புப்புள்ளிகள். [`GET /v1/models`](https://pleum.ai/models)-லிருந்து முறைமையை ஆதரிக்கும் மாதிரியைத் தேர்ந்தெடுக்கவும்.

```bash
# பட உருவாக்கம்
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# உரை-இருந்து-பேச்சு (ஆடியோ பைட்டுகளை திருப்பி அளிக்கிறது; செலவு X-Cost-Krw தலைப்பில்)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# பேச்சு-இருந்து-உரை (பல பகுதி பதிவேற்றம்)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# வீடியோ உருவாக்கம் ஒத்திசைவற்றது: POST ஒரு job_id-ஐ திருப்பி அளிக்கிறது, பிறகு GET /v1/jobs/{job_id}-ஐ வாக்களிக்கவும்
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API மேற்பரப்பு

| முனைப்புப்புள்ளி | நெறிமுறை |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (ஸ்ட்ரீமிங், கருவிகள், பார்வை) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | பட உருவாக்கம் |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | ஒத்திசைவற்ற வீடியோ |
| `GET /v1/models` | மாதிரி அட்டவணை (பொது) |
| `GET /v1/credits` | இருப்பு |

---

## 🔌 மேலும் முகவர்கள்

இங்கே பட்டியலிடப்படாத பெரும்பாலான முகவர்கள் அதேபோல் வேலை செய்கின்றன — OpenAI-இணக்கமான அடிப்படை URL-ஐ அமைக்கவும்:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** மற்றும் பல.

Anthropic-இணக்கமான `/v1/messages` வழியாக: **claude-code-router**-ம் `ANTHROPIC_BASE_URL` உடன் இணைகிறது.

**மாதிரி IDs**: அவற்றை `GET /v1/models`-ல் அல்லது [மாதிரிகள் பக்கத்தில்](https://pleum.ai/models) கண்டுபிடிக்கவும். Cline, Continue, OpenCode மற்றும் பலர் பட்டியலை தானாக இழுக்கின்றன. OpenRouter-வடிவ IDs (`openai/gpt-4.1`) தானாக மாற்றப்படுகின்றன.

**LiteLLM ப்ராக்ஸி** (Aider, OpenHands, Open Interpreter, SWE-agent மற்றும் gptme ஆகியவை LiteLLM-அடிப்படையிலானவை மற்றும் நேரடியாக இணைகின்றன — ஆனால் நீங்கள் LiteLLM ப்ராக்ஸியை வைத்திருந்தால்):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ முன்னொட்டு → OpenAI-இணக்கமான வழி
      api_base: https://router.pleum.ai/v1           # /chat/completions-ஐ சேர்க்க வேண்டாம்
      api_key: os.environ/PLEUM_API_KEY
```

---

## பங்களிப்பு

இங்கே பட்டியலிடப்படாத ஒரு கருவியுடன் PleumRouter-ஐ வேலை செய்ய வைத்தீர்களா? PR-கள் வரவேற்கப்படுகின்றன — ஒரு **சோதிக்கப்பட்ட** உள்ளமைவு ஸ்னிப்பெட்டுடன் (அடிப்படை URL, விசை env, மாதிரி ID வடிவம், மற்றும் ஏதேனும் gotcha) ஒரு பிரிவைச் சேர்க்கவும்.

## உரிமம்

[MIT](LICENSE)
