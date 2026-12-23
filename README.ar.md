<div align="center">

# How to use PleumRouter

**مفتاح API واحد لأكثر من 350 نموذج ذكاء اصطناعي — متوافق مع OpenAI، يُفوتر بالوون الكوري (KRW).**

[الموقع](https://router.pleum.ai) · [التوثيق](https://router.pleum.ai/docs) · [النماذج](https://router.pleum.ai/models) · [ساحة التجربة](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter هو بوابة ذكاء اصطناعي بُنيت للسوق الكوري: مفتاح واحد (`plm_…`)، ورابط أساسي واحد، وأكثر من 350 نموذجًا — GPT وClaude وGemini وDeepSeek وQwen وSolar وغيرها. تتحدث البوابة **OpenAI Chat Completions** و**OpenAI Responses** و**Anthropic Messages** و**Google Gemini**، لذا يتصل بها تقريبًا كل وكيل برمجة وإضافة IDE وSDK بتغيير بسيط في الإعدادات. النص والتضمينات والصور والكلام والموسيقى والفيديو والنماذج ثلاثية الأبعاد كلها تعمل عبر المفتاح نفسه.

**لماذا PleumRouter؟** بدلًا من معاناة إدارة بطاقات ائتمان أجنبية وفواتير بالدولار لكل مزوّد على حدة، تُعبّئ **رصيدًا بالوون الكوري (KRW) مرة واحدة**، وكل نموذج يسحب من الرصيد ذاته. لا توجد زيادة على أسعار النماذج ولا رسوم شهرية؛ وتُطبَّق رسوم منصة عند الشحن. تُصدَر الفواتير الضريبية الكورية (세금계산서) عند الطلب بعد التحقق من المنشأة التجارية، ويمكن تفعيل إخفاء بيانات PII لكل مفتاح API.

يجمع هذا المستودع وصفات تكامل تتبع [دليل الوصفات الرسمي](https://router.pleum.ai/docs/cookbook). آخر مراجعة مقابل التوثيق وكتالوج النماذج الحي: 2026-12-22.

> ⚠️ مضيف API هو `apirouter.pleum.ai`. إذا كنت قد أعددت أداة بالرابط الأساسي القديم `router.pleum.ai/v1` فغيّره.

## البداية

1. [أنشئ حسابًا](https://router.pleum.ai/signup) → لوحة التحكم → **API Keys** → أصدر مفتاحًا (يبدأ بـ `plm_`).
2. وجّه أداتك إلى الرابط الأساسي:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# بعض الأدوات تقرأ OPENAI_BASE_URL بدلًا من ذلك — نفس القيمة، اضبط كليهما.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. اختبار سريع:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

الرسوم الحالية ومكافآت التسجيل موجودة في [صفحة الأسعار](https://router.pleum.ai/docs/pricing).

## قائمة التكاملات

| الفئة | الأدوات |
|---|---|
| [⚡ المُطلِق بأمر واحد](#cli) | `pleum` CLI |
| [🤖 وكلاء البرمجة في الطرفية](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 وكلاء IDE / الواجهات الرسومية](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 حزم SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 واجهة متعددة الوسائط](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 كل ما سواها](#more) | معرّفات بنمط OpenRouter، LiteLLM proxy، أكثر من 15 وكيلًا إضافيًا |

---

## <a id="cli"></a>⚡ pleum CLI — أسرع طريق

أداة CLI الرسمية تُطلِق وكيلك المفضّل وهو مُهيّأ مسبقًا للاتصال بـ PleumRouter.

```bash
npm install -g pleumrouter        # أو: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # تسجيل دخول عبر المتصفح (SSH/CI: pleum login --device)
pleum claude                      # أيضًا: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # محادثة تفاعلية في الطرفية
pleum models                      # عرض كل النماذج مع الأسعار
```

الإطلاق التلقائي مدعوم لـ: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

يطبّق `pleum launch` إعداداته على ذلك التشغيل فقط. الاستثناء الوحيد هو Antigravity (`agy`): يُعدَّل ملف `settings.json` الخاص به أثناء التشغيل ويُستعاد عند الخروج.

---

## <a id="terminal"></a>🤖 وكلاء الطرفية / CLI

### Claude Code (متوافق مع Anthropic)

تتصل Claude Code وأدوات Claude Agent SDK عبر نقطة النهاية المتوافقة مع Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL هو الجذر (بدون /v1) — تُلحق أداة CLI بـ /v1/messages بنفسها.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # يجب أن يكون فارغًا بشكل صريح

claude --model claude-sonnet-5
```

إذا كنت قد سجّلت الدخول إلى Claude Code من قبل، فنفّذ `/logout` مرة واحدة، ثم أعد تشغيله، وتحقق من الرابط الأساسي عبر `/status`.

> ⚠️ **لا** تضع `/v1` في `ANTHROPIC_BASE_URL` — فسيصبح `/v1/v1/messages` ويفشل. استدعاءات الأدوات والبث يعملان من الطرف إلى الطرف، حتى عند التوجيه إلى نماذج متوافقة مع OpenAI.

### Codex CLI (Responses API)

يتصل Codex عبر واجهة OpenAI Responses API (`/v1/responses`)؛ وقد أُزيل مسار Chat Completions من Codex في فبراير 2026.

```toml
# ~/.codex/config.toml
# المفتاحان model و model_provider هما مفاتيح على جذر المستند (يجب أن تكون أعلى من [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # يُلحق Codex بـ /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # يدعم Codex واجهة Responses API فقط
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
// opencode.json   (أو: /connect → Other)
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

# لـ Goose فقط
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: أضف بادئة openai/ قبل معرّف النموذج
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

كلاهما يستخدم تنسيق `/v1beta` الأصلي من Google، لذا يكون الرابط الأساسي هو الجذر بدون `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ يتجاهل Antigravity المفتاح ما لم يحتوِ `~/.gemini/antigravity-cli/settings.json` على `"modelProvider": "gemini"`. يتولى `pleum agy` ذلك عنك.

---

## <a id="ide"></a>🖥 وكلاء IDE / الواجهات الرسومية

### Cline · Roo Code · Kilo Code · Cursor

اختر **OpenAI Compatible** (أو **Custom OpenAI**) كمزوّد، ثم الصق:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ استخدم دائمًا **خانة OpenAI Compatible** — فمدخل OpenRouter المخصص مُبرمج على openrouter.ai وسيفشل. **Cursor** يتطلب `/v1` في الرابط الأساسي وحقل مفتاح غير فارغ. **Kilo Code**: إذا ظلت قائمة النماذج فارغة، فأدخل معرّف النموذج يدويًا.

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

مع `model: AUTODETECT` يسحب Continue قائمة النماذج تلقائيًا.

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

قد تختلف أسماء الحقول حسب إصدار Zed — راجع توثيق Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: نفّذ `pleum wire codex`. يكتب مفتاحًا مخصصًا ومزوّد PleumRouter في `~/.codex/config.toml`، ثم يُحاسَب استخدام Codex من رصيدك في PleumRouter إلى أن تنفّذ `pleum unwire codex`.

**Claude Desktop**: فعّل وضع المطوّر (Help → Troubleshooting → Enable Developer Mode)، وافتح Developer → Configure Third-Party Inference، ثم أدخل:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

الأدلة الكاملة: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 حزم SDK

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
    base_url="https://apirouter.pleum.ai",   # الجذر، بدون /v1 — تُلحق SDK المسار /v1/messages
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

## <a id="multimodal"></a>🎨 متعدد الوسائط — صورة · صوت · فيديو

تستخدم نقاط النهاية هذه المفتاح نفسه. تتبع المسارات OpenAI حيثما وُجد مقابل، لكن المعاملات المقبولة تعتمد على النموذج — راجع [مرجع API](https://router.pleum.ai/docs/api). للعثور على نماذج أخرى لكل وسيط، استخدم [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# توليد الصور
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# تحويل النص إلى كلام (يُرجع بايتات صوتية؛ التكلفة في ترويسة X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# تحويل الكلام إلى نص (رفع متعدد الأجزاء)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# توليد الفيديو غير متزامن: يُرجِع POST معرّف مهمة job_id، ثم استطلِع GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### سطح واجهة API

| نقطة النهاية | البروتوكول |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (بث، أدوات، رؤية) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | توليد الصور · تعديلها |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | موسيقى غير متزامنة |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | فيديو غير متزامن |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | ثلاثي الأبعاد غير متزامن |
| `GET /v1/models` | كتالوج النماذج (عام) |
| `GET /v1/credits` | الرصيد |

---

## <a id="more"></a>🔌 مزيد من الوكلاء

معظم الوكلاء غير المذكورين هنا يعملون بالطريقة نفسها — اضبط الرابط الأساسي المتوافق مع OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** وغيرها.

عبر `/v1/messages` المتوافقة مع Anthropic: **claude-code-router** يتصل أيضًا عبر `ANTHROPIC_BASE_URL`.

**معرّفات النماذج**: اعثر عليها في `GET /v1/models` أو على [صفحة النماذج](https://router.pleum.ai/models). Continue يجلب القائمة تلقائيًا؛ أما OpenCode وبعض الأدوات الأخرى فتحتاج إلى كتابة النماذج في ملف إعداداتها. تُحوَّل المعرّفات بصيغة OpenRouter (`openai/gpt-5.5`) تلقائيًا.

**بروكسي LiteLLM** (Aider وOpenHands وOpen Interpreter وSWE-agent وgptme مبنون على LiteLLM ويتصلون مباشرة — لكن إن أبقيت بروكسي LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # بادئة openai/ → مسار متوافق مع OpenAI
      api_base: https://apirouter.pleum.ai/v1        # لا تُلحق /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## المساهمة

هل نجحت في تشغيل PleumRouter مع أداة غير مذكورة هنا؟ نرحّب بطلبات السحب (PRs) — أضِف قسمًا مع مقطع إعدادات **مُختبر** (الرابط الأساسي، متغيّر المفتاح، صيغة معرّف النموذج، وأي تنبيهات).

## الترخيص

[MIT](LICENSE)
