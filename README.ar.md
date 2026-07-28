<div align="center">

# How to use PleumRouter

**مفتاح API واحد لأكثر من 480 نموذج ذكاء اصطناعي — متوافق مع OpenAI، يُفوتر بالوون الكوري (KRW).**

[الموقع](https://pleum.ai) · [التوثيق](https://pleum.ai/docs) · [النماذج](https://pleum.ai/models) · [ساحة التجربة](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter هو بوابة ذكاء اصطناعي بُنيت للسوق الكوري: مفتاح واحد (`plm_…`)، ورابط أساسي واحد، وأكثر من 480 نموذجًا من 65 مزوّدًا — GPT وClaude وGemini وDeepSeek وQwen وEXAONE وغيرها. يتحدث البوابة لغة **OpenAI Chat Completions** و**Anthropic Messages** و**OpenAI Responses**، لذا تتصل تقريبًا كل وكيل برمجة وإضافة IDE وSDK بتعديل سطر واحد في الإعدادات. النص والتضمينات والصور والكلام والفيديو كلها تعمل عبر المفتاح نفسه.

**لماذا PleumRouter؟** بدلًا من معاناة إدارة بطاقات ائتمان أجنبية وفواتير بالدولار لكل مزوّد على حدة، تُعبّئ **رصيدًا بالوون الكوري (KRW) مرة واحدة**، وكل نموذج — OpenAI وAnthropic وGoogle و62 آخرين — يسحب من الرصيد ذاته، مع توفّر فواتير ضريبية كورية (세금계산서 / فاتورة ضريبة القيمة المضافة الكورية). عند الاشتراك تحصل على **رصيد مجاني بقيمة ₩1,000**؛ وأول شحن يفتح لك **مكافأة ₩5,000**. والامتثال للقانون الكوري لحماية البيانات الشخصية PIPA (قانون الخصوصية الكوري) مدمج بالكامل.

هذا المستودع يجمع **وصفات تكامل مُختبرة ومُتحقَّق منها**. كل مقطع برمجي أدناه تم اختباره على البوابة الحية.

## البداية

1. [أنشئ حسابًا](https://pleum.ai/signup) → لوحة التحكم → **API Keys** → أصدر مفتاحًا (يبدأ بـ `plm_`).
2. وجّه أداتك إلى الرابط الأساسي:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# بعض الوكلاء (OpenCode، Crush) يقرؤون PLEUM_API_KEY — نفس المفتاح، اضبط كليهما.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. اختبار سريع:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

عند الاشتراك تحصل على رصيد مجاني ₩1,000، وعند أول شحن تحصل على مكافأة ₩5,000.

## قائمة التكاملات

| الفئة | الأدوات |
|---|---|
| [⚡ المُطلِق بأمر واحد](#-pleum-cli--أسرع-طريق) | `pleum` CLI |
| [🤖 وكلاء البرمجة في الطرفية](#-وكلاء-الطرفية--cli) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 وكلاء IDE / الواجهات الرسومية](#-وكلاء-ide--gui) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 حزم SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 واجهة متعددة الوسائط](#-متعدد-الوسائط--صورة--صوت--فيديو) | Images, TTS, STT, Video, Embeddings |
| [🔌 كل ما سواها](#-مزيد-من-الوكلاء) | معرّفات بنمط OpenRouter، LiteLLM proxy، أكثر من 15 وكيلًا إضافيًا |

---

## ⚡ pleum CLI — أسرع طريق

أداة CLI الرسمية تُطلِق وكيلك المفضّل وهو مُهيّأ مسبقًا للاتصال بـ PleumRouter. دون لمس أي ملف إعدادات.

```bash
npm install -g pleumrouter        # أو: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # تسجيل دخول عبر المتصفح، يُصدَّر المفتاح ويُحفظ تلقائيًا
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # محادثة تفاعلية في الطرفية
pleum models                      # عرض كل النماذج مع الأسعار
```

الإطلاق التلقائي مدعوم لـ: `claude` · `aider` · `codex` · `goose` · `openhands` (بالإضافة إلى مقاطع إعدادات لـ `opencode` · `crush`). لا يتم تعديل إعدادات أدواتك الحالية إطلاقًا.

---

## 🤖 وكلاء الطرفية / CLI

### Claude Code (متوافق مع Anthropic)

تتصل Claude Code وأدوات Claude Agent SDK عبر نقطة النهاية المتوافقة مع Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL هو الجذر (بدون /v1) — تُلحق أداة CLI بـ /v1/messages بنفسها.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# أداة CLI الرسمية تُفضّل ANTHROPIC_API_KEY؛ اضبط كليهما احتياطًا.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **لا** تضع `/v1` في `ANTHROPIC_BASE_URL` — فسيصبح `/v1/v1/messages` ويفشل. استدعاءات الأدوات والبث يعملان من الطرف إلى الطرف، حتى عند التوجيه إلى نماذج متوافقة مع OpenAI.

### Codex CLI (Responses API)

يتصل Codex عبر واجهة OpenAI Responses API (`/v1/responses`)؛ وقد أُزيل مسار Chat Completions من Codex في فبراير 2026.

```toml
# ~/.codex/config.toml
# المفتاحان model و model_provider هما مفاتيح على جذر المستند (يجب أن تكون أعلى من [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # يُلحق Codex بـ /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # يدعم Codex واجهة Responses API فقط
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
// opencode.json   (أو: /connect → Other)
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

# Goose / OpenHands: أضف بادئة openai/ قبل معرّف النموذج
#   model = openai/gpt-4.1
```

### Gemini CLI

أداة Gemini CLI الرسمية دعمها ضعيف لنقاط النهاية الخارجية المتوافقة مع OpenAI؛ قد تحتاج إلى غلاف (wrapper) متوافق مع OpenAI أو نسخة معدّلة (fork).

---

## 🖥 وكلاء IDE / الواجهات الرسومية

### Cline · Roo Code · Kilo Code · Cursor

اختر **OpenAI Compatible** (أو **Custom OpenAI**) كمزوّد، ثم الصق:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ استخدم دائمًا **خانة OpenAI Compatible** — فمدخل OpenRouter المخصص مُبرمج على openrouter.ai وسيفشل. **Cursor** يتطلب `/v1` في الرابط الأساسي وحقل مفتاح غير فارغ. و**Kilo Code** يعاني من مشكلة معروفة (#681) حيث لا يُمرَّر الرابط المخصص إلى قائمة النماذج — أدخل معرّف النموذج يدويًا.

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

مع `model: AUTODETECT` يسحب Continue قائمة النماذج تلقائيًا.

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

قد تختلف أسماء الحقول حسب إصدار Zed — راجع توثيق Zed.

---

## 📦 حزم SDK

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
    base_url="https://router.pleum.ai",   # الجذر، بدون /v1 — تُلحق SDK بـ /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # أي نموذج من PleumRouter يعمل
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 متعدد الوسائط — صورة · صوت · فيديو

جميع الوسائط هي نقاط نهاية HTTP متوافقة مع OpenAI تعمل بالمفتاح نفسه. اختر نموذجًا يدعم الوسيلة من [`GET /v1/models`](https://pleum.ai/models).

```bash
# توليد الصور
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# تحويل النص إلى كلام (يُرجع بايتات صوتية؛ التكلفة في ترويسة X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# تحويل الكلام إلى نص (رفع متعدد الأجزاء)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# توليد الفيديو غير متزامن: يُرجِع POST معرّف مهمة job_id، ثم استطلِع GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### سطح واجهة API

| نقطة النهاية | البروتوكول |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (بث، أدوات، رؤية) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | توليد الصور |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | فيديو غير متزامن |
| `GET /v1/models` | كتالوج النماذج (عام) |
| `GET /v1/credits` | الرصيد |

---

## 🔌 مزيد من الوكلاء

معظم الوكلاء غير المذكورين هنا يعملون بالطريقة نفسها — اضبط الرابط الأساسي المتوافق مع OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** وغيرها.

عبر `/v1/messages` المتوافقة مع Anthropic: **claude-code-router** يتصل أيضًا عبر `ANTHROPIC_BASE_URL`.

**معرّفات النماذج**: اعثر عليها في `GET /v1/models` أو على [صفحة النماذج](https://pleum.ai/models). Cline وContinue وOpenCode وغيرها تسحب القائمة تلقائيًا. تُحوَّل المعرّفات بنمط OpenRouter (`openai/gpt-4.1`) تلقائيًا.

**بروكسي LiteLLM** (Aider وOpenHands وOpen Interpreter وSWE-agent وgptme مبنون على LiteLLM ويتصلون مباشرة — لكن إن أبقيت بروكسي LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # بادئة openai/ → مسار متوافق مع OpenAI
      api_base: https://router.pleum.ai/v1           # لا تُلحق /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## المساهمة

هل نجحت في تشغيل PleumRouter مع أداة غير مذكورة هنا؟ نرحّب بطلبات السحب (PRs) — أضِف قسمًا مع مقطع إعدادات **مُختبر** (الرابط الأساسي، متغيّر المفتاح، صيغة معرّف النموذج، وأي تنبيهات).

## الترخيص

[MIT](LICENSE)
