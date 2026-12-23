<div align="center">

# How to use PleumRouter

**एक ही API कुंजी, 350+ एआई मॉडलों के लिए — OpenAI-संगत, भुगतान कोरियाई वोन (KRW) में।**

[वेबसाइट](https://router.pleum.ai) · [दस्तावेज़](https://router.pleum.ai/docs) · [मॉडल](https://router.pleum.ai/models) · [प्लेग्राउंड](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [बांग्ला](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter कोरियाई बाज़ार के लिए बनाया गया एक एआई गेटवे है: एक ही कुंजी (`plm_…`), एक बेस URL, और 350+ मॉडल — GPT, Claude, Gemini, DeepSeek, Qwen, Solar और भी। यह **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, और **Google Gemini** बोलता है, इसलिए लगभग हर कोडिंग एजेंट, IDE प्लगइन और SDK कॉन्फ़िग में एक छोटे बदलाव से जुड़ जाता है। टेक्स्ट, embeddings, छवि, स्पीच, संगीत, वीडियो और 3D सब उसी कुंजी से चलते हैं।

**PleumRouter क्यों?** हर प्रदाता के लिए अलग-अलग विदेशी क्रेडिट कार्ड और USD चालान के झंझट के बजाय, आप **एक बार KRW क्रेडिट टॉप-अप** करते हैं और हर मॉडल उसी बैलेंस से खर्च लेता है। मॉडल की कीमतों पर कोई मार्कअप नहीं और कोई मासिक शुल्क नहीं; टॉप-अप करते समय प्लेटफ़ॉर्म शुल्क लगता है। कोरियाई टैक्स इनवॉइस (세금계산서) व्यवसाय सत्यापन के बाद अनुरोध पर जारी होते हैं, और PII मास्किंग हर API कुंजी के लिए चालू की जा सकती है।

यह रेपो [आधिकारिक कुकबुक](https://router.pleum.ai/docs/cookbook) के अनुसार एकीकरण रेसिपी इकट्ठा करता है। दस्तावेज़ और लाइव मॉडल कैटलॉग से आखिरी बार मिलान: 2026-12-22।

> ⚠️ API होस्ट `apirouter.pleum.ai` है। यदि आपने किसी टूल को पुराने `router.pleum.ai/v1` बेस URL से सेट किया था, तो उसे बदलें।

## शुरूआत

1. [साइन अप करें](https://router.pleum.ai/signup) → डैशबोर्ड → **API Keys** → एक कुंजी जारी करें (`plm_` से शुरू)।
2. अपने टूल को बेस URL पर निर्देशित करें:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# कुछ टूल इसके बजाय OPENAI_BASE_URL पढ़ते हैं — मान वही है, दोनों सेट करें।
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. स्मोक टेस्ट:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

मौजूदा शुल्क और साइनअप बोनस [मूल्य निर्धारण पेज](https://router.pleum.ai/docs/pricing) पर हैं।

## एकीकरण

| श्रेणी | टूल्स |
|---|---|
| [⚡ वन-कमांड लॉन्चर](#cli) | `pleum` CLI |
| [🤖 टर्मिनल कोडिंग एजेंट](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI एजेंट](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 मल्टीमॉडल API](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 बाकी सब कुछ](#more) | OpenRouter-शैली ID, LiteLLM प्रॉक्सी, 15+ अन्य एजेंट |

---

## <a id="cli"></a>⚡ pleum CLI — सबसे तेज़ रास्ता

आधिकारिक CLI आपके पसंदीदा एजेंट को पहले से PleumRouter से जुड़ा हुआ लॉन्च करता है।

```bash
npm install -g pleumrouter        # या: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ब्राउज़र लॉगिन (SSH/CI: pleum login --device)
pleum claude                      # यह भी: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # टर्मिनल चैट REPL
pleum models                      # कीमत सहित सभी मॉडलों की सूची
```

ऑटो-लॉन्च समर्थित: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` अपनी सेटिंग्स केवल उसी रन पर लागू करता है। एकमात्र अपवाद Antigravity (`agy`) है: रन के दौरान उसकी `settings.json` बदली जाती है और बाहर निकलने पर बहाल कर दी जाती है।

---

## <a id="terminal"></a>🤖 टर्मिनल / CLI एजेंट

### Claude Code (Anthropic-संगत)

Claude Code और Claude Agent SDK टूल Anthropic-संगत `/v1/messages` एंडपॉइंट से जुड़ते हैं।

```bash
# ANTHROPIC_BASE_URL रूट है (कोई /v1 नहीं) — CLI स्वयं /v1/messages जोड़ता है।
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # स्पष्ट रूप से खाली होना ज़रूरी है

claude --model claude-sonnet-5
```

यदि आप पहले Claude Code में साइन इन थे, तो एक बार `/logout` चलाएँ, उसे पुनः शुरू करें, और `/status` से बेस URL जाँचें।

> ⚠️ `ANTHROPIC_BASE_URL` में `/v1` **न डालें** — वह `/v1/v1/messages` बन जाता है और असफल होता है। टूल कॉल और स्ट्रीमिंग पूरी तरह काम करते हैं, तब भी जब OpenAI-संगत मॉडलों पर रूट किया जाए।

### Codex CLI (Responses API)

Codex OpenAI Responses API (`/v1/responses`) से जुड़ता है; फ़रवरी 2026 में Codex से Chat Completions पाथ हटा दिया गया।

```toml
# ~/.codex/config.toml
# model / model_provider डॉक्यूमेंट-रूट कुंजी हैं ([table] के ऊपर होनी चाहिए)।
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex /responses → /v1/responses जोड़ता है
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex सिर्फ़ Responses API को समर्थन देता है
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
// opencode.json   (या: /connect → Other)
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

# केवल Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: मॉडल id में openai/ प्रीफ़िक्स लगाएँ
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

दोनों Google के नेटिव `/v1beta` फ़ॉर्मेट का उपयोग करते हैं, इसलिए बेस URL `/v1beta` के बिना रूट होता है।

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity कुंजी को अनदेखा करता है जब तक `~/.gemini/antigravity-cli/settings.json` में `"modelProvider": "gemini"` न हो। `pleum agy` यह आपके लिए संभाल लेता है।

---

## <a id="ide"></a>🖥 IDE / GUI एजेंट

### Cline · Roo Code · Kilo Code · Cursor

प्रदाता के रूप में **OpenAI Compatible** (या **Custom OpenAI**) चुनें और पेस्ट करें:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ हमेशा **OpenAI Compatible स्लॉट** का इस्तेमाल करें — समर्पित OpenRouter एंट्री openrouter.ai पर हार्डकोडेड है और असफल होगी। **Cursor** को बेस URL में `/v1` और एक गैर-खाली कुंजी फ़ील्ड चाहिए। **Kilo Code**: यदि मॉडल सूची खाली रहे, तो मॉडल ID मैन्युअल रूप से दर्ज करें।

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

`model: AUTODETECT` से Continue मॉडल सूची स्वतः खींचता है।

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

फ़ील्ड नाम Zed संस्करण के अनुसार भिन्न हो सकते हैं — Zed दस्तावेज़ देखें।

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex` चलाएँ। यह एक समर्पित कुंजी और PleumRouter प्रदाता को `~/.codex/config.toml` में लिखता है, और इसके बाद जब तक आप `pleum unwire codex` न चलाएँ, Codex का उपयोग आपके PleumRouter क्रेडिट से बिल होता है।

**Claude Desktop**: डेवलपर मोड चालू करें (Help → Troubleshooting → Enable Developer Mode), Developer → Configure Third-Party Inference खोलें, और दर्ज करें:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

पूरी गाइड: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # रूट, कोई /v1 नहीं — SDK /v1/messages जोड़ता है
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

## <a id="multimodal"></a>🎨 मल्टीमॉडल — छवि · ऑडियो · वीडियो

ये एंडपॉइंट उसी कुंजी का उपयोग करते हैं। जहाँ OpenAI का समकक्ष मौजूद है वहाँ पाथ उसी के अनुसार हैं, पर स्वीकार किए जाने वाले पैरामीटर मॉडल पर निर्भर करते हैं — [API रेफ़रेंस](https://router.pleum.ai/docs/api) देखें। हर मोडैलिटी के अन्य मॉडल खोजने के लिए [`GET /v1/models`](https://router.pleum.ai/models) का उपयोग करें।

```bash
# छवि निर्माण
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# टेक्स्ट-टू-स्पीच (ऑडियो बाइट्स लौटाता है; लागत X-Cost-Krw हेडर में)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# स्पीच-टू-टेक्स्ट (मल्टीपार्ट अपलोड)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# वीडियो निर्माण एसिंक है: POST job_id लौटाता है, फिर GET /v1/jobs/{job_id} पर पोल करें
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API सतह

| एंडपॉइंट | प्रोटोकॉल |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (स्ट्रीमिंग, टूल, विज़न) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | छवि निर्माण · संपादन |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | एसिंक संगीत |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | एसिंक वीडियो |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | एसिंक 3D |
| `GET /v1/models` | मॉडल कैटलॉग (सार्वजनिक) |
| `GET /v1/credits` | बैलेंस |

---

## <a id="more"></a>🔌 अधिक एजेंट

यहाँ सूचीबद्ध नहीं ज़्यादातर एजेंट इसी तरह काम करते हैं — OpenAI-संगत बेस URL सेट करें:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** और भी।

Anthropic-संगत `/v1/messages` के ज़रिए: **claude-code-router** भी `ANTHROPIC_BASE_URL` से जुड़ता है।

**मॉडल ID**: इन्हें `GET /v1/models` पर या [मॉडल पेज](https://router.pleum.ai/models) पर पाएँ। Continue सूची स्वतः लाता है; OpenCode और कुछ अन्य टूल में मॉडल उनकी कॉन्फ़िग फ़ाइल में लिखने पड़ते हैं। OpenRouter-फ़ॉर्मेट ID (`openai/gpt-5.5`) स्वतः रूपांतरित होते हैं।

**LiteLLM प्रॉक्सी** (Aider, OpenHands, Open Interpreter, SWE-agent और gptme LiteLLM-आधारित हैं और सीधे जुड़ते हैं — लेकिन यदि आप LiteLLM प्रॉक्सी रखते हैं):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ प्रीफ़िक्स → OpenAI-संगत रूट
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions न जोड़ें
      api_key: os.environ/PLEUM_API_KEY
```

---

## योगदान

PleumRouter किसी ऐसे टूल के साथ चलाया जो यहाँ सूचीबद्ध नहीं है? PR स्वागत हैं — एक **टेस्ट किए हुए** कॉन्फ़िग स्निपेट (बेस URL, कुंजी env, मॉडल ID फ़ॉर्मेट, और कोई गॉचा) के साथ सेक्शन जोड़ें।

## लाइसेंस

[MIT](LICENSE)
