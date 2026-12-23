<div align="center">

# How to use PleumRouter

**350+ AI ماڈلز کے لیے ایک ہی API کلید — OpenAI-متوافق، ادائیگی کوریائی وون (KRW) میں۔**

[ویب سائٹ](https://router.pleum.ai) · [دستاویزات](https://router.pleum.ai/docs) · [ماڈلز](https://router.pleum.ai/models) · [پلے گراؤنڈ](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter کوریائی بازار کے لیے بنا ایک AI گیٹ وے ہے: ایک کلید (`plm_…`)، ایک بیس URL، اور 350+ ماڈلز — GPT، Claude، Gemini، DeepSeek، Qwen، Solar اور مزید۔ یہ **OpenAI Chat Completions**، **OpenAI Responses**، **Anthropic Messages**، اور **Google Gemini** بولتا ہے، اس لیے تقریباً ہر کوڈنگ ایجنٹ، IDE پلگ ان، اور SDK کنفیگریشن کی ایک چھوٹی سی تبدیلی سے جڑ جاتا ہے۔ ٹیکسٹ، embeddings، تصویر، تقریر، موسیقی، ویڈیو اور 3D سب اسی کلید سے چلتے ہیں۔

**PleumRouter کیوں؟** ہر فراہم کنندہ کے لیے علیحدہ غیر ملکی کریڈٹ کارڈز اور USD رسیدوں کی الجھن کے بجائے، آپ **ایک بار KRW کریڈٹ ٹاپ اپ** کرتے ہیں اور ہر ماڈل اسی بیلنس سے ادائیگی لیتا ہے۔ ماڈل کی قیمتوں پر کوئی اضافی منافع نہیں اور کوئی ماہانہ فیس نہیں؛ ٹاپ اپ کرتے وقت پلیٹ فارم فیس لگتی ہے۔ کوریائی ٹیکس رسیدیں (세금계산서) کاروباری تصدیق کے بعد درخواست پر جاری ہوتی ہیں، اور PII ماسکنگ ہر API کلید کے لیے الگ سے آن کی جا سکتی ہے۔

یہ ریپو [سرکاری کک بک](https://router.pleum.ai/docs/cookbook) کے مطابق انٹیگریشن ریسپیاں اکٹھا کرتا ہے۔ دستاویزات اور لائیو ماڈل کیٹلاگ کے ساتھ آخری جانچ: 2026-12-22۔

> ⚠️ API ہوسٹ `apirouter.pleum.ai` ہے۔ اگر آپ نے کوئی ٹول پرانے `router.pleum.ai/v1` بیس URL کے ساتھ سیٹ کیا تھا تو اسے بدل دیں۔

## آغاز

1. [سائن اپ کریں](https://router.pleum.ai/signup) → ڈیش بورڈ → **API Keys** → ایک کلید جاری کریں (`plm_` سے شروع)۔
2. اپنے ٹول کو بیس URL پر اشارہ کریں:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# کچھ ٹولز اس کی جگہ OPENAI_BASE_URL پڑھتے ہیں — ویلیو وہی ہے، دونوں سیٹ کریں۔
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. اسموک ٹیسٹ:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

موجودہ فیس اور سائن اپ بونس [قیمتوں کے صفحے](https://router.pleum.ai/docs/pricing) پر ہیں۔

## انٹیگریشنز

| زمرہ | ٹولز |
|---|---|
| [⚡ ون-کمانڈ لانچر](#cli) | `pleum` CLI |
| [🤖 ٹرمینل کوڈنگ ایجنٹس](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI ایجنٹس](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 ملٹی موڈل API](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 باقی سب کچھ](#more) | OpenRouter-اسٹائل IDs، LiteLLM پراکسی، 15+ مزید ایجنٹس |

---

## <a id="cli"></a>⚡ pleum CLI — تیز ترین راستہ

سرکاری CLI آپ کے پسندیدہ ایجنٹ کو پہلے سے PleumRouter سے جڑا ہوا لانچ کرتا ہے۔

```bash
npm install -g pleumrouter        # یا: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # براؤزر لاگ ان (SSH/CI: pleum login --device)
pleum claude                      # یہ بھی: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # ٹرمینل چیٹ REPL
pleum models                      # قیمتوں سمیت تمام ماڈلز کی فہرست
```

آٹو-لانچ معاون: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` اپنی سیٹنگز صرف اسی رن پر لاگو کرتا ہے۔ واحد استثنا Antigravity (`agy`) ہے: رن کے دوران اس کی `settings.json` بدلی جاتی ہے اور باہر نکلنے پر بحال کر دی جاتی ہے۔

---

## <a id="terminal"></a>🤖 ٹرمینل / CLI ایجنٹس

### Claude Code (Anthropic-متوافق)

Claude Code اور Claude Agent SDK ٹولز Anthropic-متوافق `/v1/messages` اینڈ پوائنٹ کے ذریعے جڑتے ہیں۔

```bash
# ANTHROPIC_BASE_URL روٹ ہے (کوئی /v1 نہیں) — CLI خود /v1/messages جوڑتا ہے۔
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # صراحتاً خالی ہونا لازمی ہے

claude --model claude-sonnet-5
```

اگر آپ پہلے Claude Code میں سائن ان تھے تو ایک بار `/logout` چلائیں، اسے دوبارہ شروع کریں، اور `/status` سے بیس URL چیک کریں۔

> ⚠️ `ANTHROPIC_BASE_URL` میں `/v1` **نہ رکھیں** — یہ `/v1/v1/messages` بن جاتا ہے اور ناکام ہوتا ہے۔ ٹول کالز اور سٹریمنگ سر تا سر کام کرتے ہیں، یہاں تک کہ OpenAI-متوافق ماڈلز پر روٹ کریں۔

### Codex CLI (Responses API)

Codex OpenAI Responses API (`/v1/responses`) کے ذریعے جڑتا ہے؛ فروری 2026 میں Codex سے Chat Completions پاتھ ہٹا دیا گیا۔

```toml
# ~/.codex/config.toml
# model / model_provider ڈاکومنٹ-روٹ کلیدیں ہیں ([table] کے اوپر ہونی چاہئیں)۔
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex /responses → /v1/responses جوڑتا ہے
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex صرف Responses API معاون کرتا ہے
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
// opencode.json   (یا: /connect → Other)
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

# صرف Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: ماڈل id میں openai/ پری فکس لگائیں
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

دونوں Google کا مقامی `/v1beta` فارمیٹ استعمال کرتے ہیں، اس لیے بیس URL، `/v1beta` کے بغیر روٹ ہے۔

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity کلید کو نظر انداز کرتا ہے جب تک `~/.gemini/antigravity-cli/settings.json` میں `"modelProvider": "gemini"` موجود نہ ہو۔ `pleum agy` یہ کام آپ کے لیے سنبھال لیتا ہے۔

---

## <a id="ide"></a>🖥 IDE / GUI ایجنٹس

### Cline · Roo Code · Kilo Code · Cursor

فراہم کنندہ کے طور پر **OpenAI Compatible** (یا **Custom OpenAI**) منتخب کریں اور پیسٹ کریں:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ ہمیشہ **OpenAI Compatible سلاٹ** استعمال کریں — مخصوص OpenRouter انٹری openrouter.ai پر ہارڈ کوڈڈ ہے اور ناکام ہوگی۔ **Cursor** کو بیس URL میں `/v1` اور غیر خالی کلید فیلڈ درکار ہے۔ **Kilo Code**: اگر ماڈل لسٹ خالی رہے تو ماڈل ID دستی طور پر درج کریں۔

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

`model: AUTODETECT` سے Continue ماڈل فہرست خود کار کھینچتا ہے۔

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

فیلڈ نام Zed ورژن کے لحاظ سے مختلف ہو سکتے ہیں — Zed دستاویزات دیکھیں۔

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex` چلائیں۔ یہ ایک مخصوص کلید اور PleumRouter فراہم کنندہ کو `~/.codex/config.toml` میں لکھتا ہے، اور پھر جب تک آپ `pleum unwire codex` نہ چلائیں، Codex کا استعمال آپ کے PleumRouter کریڈٹ سے بل ہوتا ہے۔

**Claude Desktop**: ڈیولپر موڈ آن کریں (Help → Troubleshooting → Enable Developer Mode)، Developer → Configure Third-Party Inference کھولیں، اور درج کریں:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

مکمل گائیڈز: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # روٹ، کوئی /v1 نہیں — SDK /v1/messages جوڑتا ہے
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

## <a id="multimodal"></a>🎨 ملٹی موڈل — تصویر · آڈیو · ویڈیو

یہ اینڈ پوائنٹس وہی کلید استعمال کرتے ہیں۔ جہاں OpenAI کا متبادل موجود ہو وہاں راستے اسی کے مطابق ہیں، لیکن قبول ہونے والے پیرامیٹرز ماڈل پر منحصر ہیں — [API حوالہ](https://router.pleum.ai/docs/api) دیکھیں۔ ہر موڈیلٹی کے دوسرے ماڈلز تلاش کرنے کے لیے [`GET /v1/models`](https://router.pleum.ai/models) استعمال کریں۔

```bash
# تصویر بنانا
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# ٹیکسٹ ٹو اسپیکچ (آڈیو بائٹس لوٹاتا ہے؛ لاگت X-Cost-Krw ہیڈر میں)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# اسپیکچ ٹو ٹیکسٹ (ملٹی پارٹ اپ لوڈ)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# ویڈیو بنانا ایسینک ہے: POST ایک job_id لوٹاتا ہے، پھر GET /v1/jobs/{job_id} پول کریں
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API سطح

| اینڈ پوائنٹ | پروٹوکول |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (سٹریمنگ، ٹولز، وژن) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | تصویر بنانا · ترمیم |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | ایسینک موسیقی |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | ایسینک ویڈیو |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | ایسینک 3D |
| `GET /v1/models` | ماڈل کیٹلاگ (عوامی) |
| `GET /v1/credits` | بیلنس |

---

## <a id="more"></a>🔌 مزید ایجنٹس

یہاں فہرست نہ کیے گئے زیادہ تر ایجنٹس اسی طرح کام کرتے ہیں — OpenAI-متوافق بیس URL سیٹ کریں:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** اور مزیدہ۔

Anthropic-متوافق `/v1/messages` کے ذریعے: **claude-code-router** بھی `ANTHROPIC_BASE_URL` سے جڑتا ہے۔

**ماڈل IDs**: انہیں `GET /v1/models` پر یا [ماڈلز پیج](https://router.pleum.ai/models) پر تلاش کریں۔ Continue فہرست خود کار حاصل کرتا ہے؛ OpenCode اور کچھ دیگر کو ماڈلز اپنی کنفیگ فائل میں لکھے ہوئے چاہییں۔ OpenRouter-فارمیٹ IDs (`openai/gpt-5.5`) خود کار تبدیل ہوتے ہیں۔

**LiteLLM پراکسی** (Aider، OpenHands، Open Interpreter، SWE-agent اور gptme LiteLLM-پایہ کے ہیں اور براہ راست جڑتے ہیں — لیکن اگر آپ LiteLLM پراکسی رکھتے ہیں):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ پری فکس → OpenAI-متوافق روٹ
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions نہ جوڑیں
      api_key: os.environ/PLEUM_API_KEY
```

---

## حصہ ڈالیں

PleumRouter کو ایسے ٹول کے ساتھ چلایا جو یہاں فہرست نہیں؟ PRs کا خیر مقدم ہے — ایک **ٹیسٹ شدہ** کنفیگ اسنیپٹ (بیس URL، کلید env، ماڈل ID فارمیٹ، اور کوئی گوچا) کے ساتھ سیکشن شامل کریں۔

## لائسنس

[MIT](LICENSE)
