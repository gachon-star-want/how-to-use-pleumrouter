<div align="center">

# How to use PleumRouter

**480+ AI ماڈلز کے لیے ایک ہی API کلید — OpenAI-متوافق، ادائیگی کوریائی وون (KRW) میں۔**

[ویب سائٹ](https://pleum.ai) · [دستاویزات](https://pleum.ai/docs) · [ماڈلز](https://pleum.ai/models) · [پلے گراؤنڈ](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter کوریائی بازار کے لیے بنا ایک AI گیٹ وے ہے: ایک کلید (`plm_…`)، ایک بیس URL، اور 65 فراہم کنندگان کے 480+ ماڈلز — GPT، Claude، Gemini، DeepSeek، Qwen، EXAONE اور مزیدہ۔ یہ **OpenAI Chat Completions**، **Anthropic Messages**، اور **OpenAI Responses** بولتا ہے، اس لیے تقریباً ہر کوڈنگ ایجنٹ، IDE پلگ ان، اور SDK صرف کنفیگریشن کی ایک لائن بدل کر جڑ جاتا ہے۔ ٹیکسٹ، embeddings، تصویر، گفتار، اور ویڈیو — سب اسی کلید سے چلتے ہیں۔

**PleumRouter کیوں؟** ہر فراہم کنندہ کے لیے علیحدہ غیر ملکی کریڈٹ کارڈز اور USD رسیدوں کی الجھن کے بجائے، آپ **ایک بار KRW کریڈٹ ٹاپ اپ** کرتے ہیں اور ہر ماڈل — OpenAI، Anthropic، Google اور 62 دیگر — اسی بیلنس سے کھینچتا ہے، ساتھ ہی کوریائی ٹیکس رسید (세금계산서 / کوریائی ویٹ رسید) دستیاب ہے۔ سائن اپ پر آپ کو **₩1,000 مفت کریڈٹ** ملتا ہے؛ آپ کے پہلے ٹاپ اپ پر **₩5,000 بونس** ان لاک ہوتا ہے۔ کوریائی پرائیویسی قانون PIPA (کوریا کا ذاتی ڈیٹا تحفظ قانون) بلٹ ان ہے۔

یہ ریپو **تصدیک شدہ انٹیگریشن ریسپیاں** اکٹھا کرتا ہے۔ نیچے ہر اسنیپٹ کو لائیو گیٹ وے پر ٹیسٹ کیا گیا ہے۔

## آغاز

1. [سائن اپ کریں](https://pleum.ai/signup) → ڈیش بورڈ → **API Keys** → ایک کلید جاری کریں (`plm_` سے شروع)۔
2. اپنے ٹول کو بیس URL پر اشارہ کریں:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# کچھ ایجنٹ (OpenCode، Crush) PLEUM_API_KEY پڑھتے ہیں — یہی کلید ہے، دونوں سیٹ کریں۔
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. اسموک ٹیسٹ:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

سائن اپ پر آپ کو ₩1,000 مفت کریڈٹ اور پہلے ٹاپ اپ پر ₩5,000 بونس ملتا ہے۔

## انٹیگریشنز

| زمرہ | ٹولز |
|---|---|
| [⚡ ون-کمانڈ لانچر](#-pleum-cli--تیز-ترین-راستہ) | `pleum` CLI |
| [🤖 ٹرمینل کوڈنگ ایجنٹس](#-ٹرمینل--cli-ایجنٹس) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI ایجنٹس](#-ide--gui-ایجنٹس) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 ملٹی موڈل API](#-ملٹی-موڈل--تصویر--آڈیو--ویڈیو) | Images, TTS, STT, Video, Embeddings |
| [🔌 باقی سب کچھ](#-مزید-ایجنٹس) | OpenRouter-اسٹائل IDs، LiteLLM پراکسی، 15+ مزید ایجنٹس |

---

## ⚡ pleum CLI — تیز ترین راستہ

سرکاری CLI آپ کے پسندیدہ ایجنٹ کو پہلے سے PleumRouter سے جڑا ہوا لانچ کرتا ہے۔ کوئی کنفیگ فائل چھیڑی نہیں جاتی۔

```bash
npm install -g pleumrouter        # یا: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # براؤزر لاگ ان، کلید خودکار جاری اور محفوظ
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # ٹرمینل چیٹ REPL
pleum models                      # قیمتوں سمیت تمام ماڈلز کی فہرست
```

آٹو-لانچ معاون: `claude` · `aider` · `codex` · `goose` · `openhands` (اس کے علاوہ `opencode` · `crush` کے لیے کنفیگ اسنیپٹس)۔ آپ کے موجودہ ٹول کنفیگز کبھی نہیں بدلے جاتے۔

---

## 🤖 ٹرمینل / CLI ایجنٹس

### Claude Code (Anthropic-متوافق)

Claude Code اور Claude Agent SDK ٹولز Anthropic-متوافق `/v1/messages` اینڈ پوائنٹ کے ذریعے جڑتے ہیں۔

```bash
# ANTHROPIC_BASE_URL روٹ ہے (کوئی /v1 نہیں) — CLI خود /v1/messages جوڑتا ہے۔
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# سرکاری CLI ANTHROPIC_API_KEY کو ترجیح دیتا ہے؛ احتیاط کے لیے دونوں سیٹ کریں۔
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL` میں `/v1` **نہ رکھیں** — یہ `/v1/v1/messages` بن جاتا ہے اور ناکام ہوتا ہے۔ ٹول کالز اور سٹریمنگ سر تا سر کام کرتے ہیں، یہاں تک کہ OpenAI-متوافق ماڈلز پر روٹ کریں۔

### Codex CLI (Responses API)

Codex OpenAI Responses API (`/v1/responses`) کے ذریعے جڑتا ہے؛ فروری 2026 میں Codex سے Chat Completions پاتھ ہٹا دیا گیا۔

```toml
# ~/.codex/config.toml
# model / model_provider ڈاکومنٹ-روٹ کلیدیں ہیں ([table] کے اوپر ہونی چاہئیں)۔
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex /responses → /v1/responses جوڑتا ہے
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex صرف Responses API معاون کرتا ہے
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
// opencode.json   (یا: /connect → Other)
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

# Goose / OpenHands: ماڈل id میں openai/ پری فکس لگائیں
#   model = openai/gpt-4.1
```

### Gemini CLI

اپ اسٹریم Gemini CLI کا خارجی OpenAI-متوافق اینڈ پوائنٹس معاونت کمزور ہے؛ آپ کو OpenAI-متوافق wrapper یا فورک درکار ہو سکتا ہے۔

---

## 🖥 IDE / GUI ایجنٹس

### Cline · Roo Code · Kilo Code · Cursor

فراہم کنندہ کے طور پر **OpenAI Compatible** (یا **Custom OpenAI**) منتخب کریں اور پیسٹ کریں:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ ہمیشہ **OpenAI Compatible سلاٹ** استعمال کریں — مخصوص OpenConsole انٹری openrouter.ai پر ہارڈ کوڈڈ ہے اور ناکام ہوگی۔ **Cursor** کو بیس URL میں `/v1` اور غیر خالی کلید فیلڈ درکار ہے۔ **Kilo Code** میں ایک معروف مسئلہ (#681) ہے جہاں کسٹم بیس URL ماڈل لسٹنگ تک نہیں پہنچتا — ماڈل ID دستی طور پر درج کریں۔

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

`model: AUTODETECT` سے Continue ماڈل فہرست خود کار کھینچتا ہے۔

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

فیلڈ نام Zed ورژن کے لحاظ سے مختلف ہو سکتے ہیں — Zed دستاویزات دیکھیں۔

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
    base_url="https://router.pleum.ai",   # روٹ، کوئی /v1 نہیں — SDK /v1/messages جوڑتا ہے
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # کوئی بھی PleumRouter ماڈل چلے گا
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 ملٹی موڈل — تصویر · آڈیو · ویڈیو

تمام موڈلٹیز اسی کلید پر OpenAI-متوافق HTTP اینڈ پوائنٹس ہیں۔ [`GET /v1/models`](https://pleum.ai/models) سے موڈلٹی معاون ماڈل منتخب کریں۔

```bash
# تصویر بنانا
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# ٹیکسٹ ٹو اسپیکچ (آڈیو بائٹس لوٹاتا ہے؛ لاگت X-Cost-Krw ہیڈر میں)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# اسپیکچ ٹو ٹیکسٹ (ملٹی پارٹ اپ لوڈ)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# ویڈیو بنانا ایسینک ہے: POST ایک job_id لوٹاتا ہے، پھر GET /v1/jobs/{job_id} پول کریں
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API سطح

| اینڈ پوائنٹ | پروٹوکول |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (سٹریمنگ، ٹولز، وژن) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | تصویر بنانا |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | ایسینک ویڈیو |
| `GET /v1/models` | ماڈل کیٹلاگ (عوامی) |
| `GET /v1/credits` | بیلنس |

---

## 🔌 مزید ایجنٹس

یہاں فہرست نہ کیے گئے زیادہ تر ایجنٹس اسی طرح کام کرتے ہیں — OpenAI-متوافق بیس URL سیٹ کریں:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** اور مزیدہ۔

Anthropic-متوافق `/v1/messages` کے ذریعے: **claude-code-router** بھی `ANTHROPIC_BASE_URL` سے جڑتا ہے۔

**ماڈل IDs**: انہیں `GET /v1/models` پر یا [ماڈلز پیج](https://pleum.ai/models) پر تلاش کریں۔ Cline، Continue، OpenCode اور دیگر فہرست خود کار کھینچتے ہیں۔ OpenRouter-فارمیٹ IDs (`openai/gpt-4.1`) خود کار تبدیل ہوتے ہیں۔

**LiteLLM پراکسی** (Aider، OpenHands، Open Interpreter، SWE-agent اور gptme LiteLLM-پایہ کے ہیں اور براہ راست جڑتے ہیں — لیکن اگر آپ LiteLLM پراکسی رکھتے ہیں):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ پری فکس → OpenAI-متوافق روٹ
      api_base: https://router.pleum.ai/v1           # /chat/completions نہ جوڑیں
      api_key: os.environ/PLEUM_API_KEY
```

---

## حصہ ڈالیں

PleumRouter کو ایسے ٹول کے ساتھ چلایا جو یہاں فہرست نہیں؟ PRs کا خیر مقدم ہے — ایک **ٹیسٹ شدہ** کنفیگ اسنیپٹ (بیس URL، کلید env، ماڈل ID فارمیٹ، اور کوئی گوچا) کے ساتھ سیکشن شامل کریں۔

## لائسنس

[MIT](LICENSE)
