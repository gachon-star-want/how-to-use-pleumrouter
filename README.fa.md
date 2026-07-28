<div align="center">

# How to use PleumRouter

**یک کلید API برای بیش از ۴۸۰ مدل هوش مصنوعی — سازگار با OpenAI، به وون کره (KRW) صورتحساب می‌شود.**

[وب‌سایت](https://pleum.ai) · [مستندات](https://pleum.ai/docs) · [مدل‌ها](https://pleum.ai/models) · [زمین بازی](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter یک دروازه هوش مصنوعی است که برای بازار کره ساخته شده: یک کلید (`plm_…`)، یک آدرس پایه، و بیش از ۴۸۰ مدل از ۶۵ ارائه‌دهنده — شامل GPT و Claude و Gemini و DeepSeek و Qwen و EXAONE و بیشتر. این دروازه به زبان‌های **OpenAI Chat Completions** و **Anthropic Messages** و **OpenAI Responses** صحبت می‌کند، بنابراین تقریباً هر عامل کدنویسی، افزونه IDE و SDK با یک خط تغییر پیکربندی متصل می‌شود. متن، تعبیه‌ها، تصویر، گفتار و ویدئو همگی از همان کلید عبور می‌کنند.

**چرا PleumRouter؟** به‌جای دست‌وپا زدن با کارت‌های اعتباری خارجی و فاکتورهای دلاری برای هر ارائه‌دهنده، **یک‌بار اعتبار وون کره (KRW) شارژ می‌کنید** و هر مدل — OpenAI، Anthropic، Google و ۶۲ مورد دیگر — از همان موجودی می‌کشد، همراه با فاکتور مالیاتی کره‌ای (세금계산서 / فاکتور مالیات بر ارزش افزوده کره‌ای). با ثبت‌نام **₩۱,۰۰۰ اعتبار رایگان** می‌گیرید؛ اولین شارژ جایزه **₩۵,۰۰۰** را فعال می‌کند. انطباق با قانون حریم خصوصی کره PIPA (قانون حفاظت از داده‌های شخصی کره) به‌صورت پیش‌فرض تعبیه شده است.

این مخزن **دستورپختهای یکپارچگی تأییدشده** را گردآوری می‌کند. هر قطعه کد زیر روی دروازه زنده آزمایش شده است.

## شروع کار

1. [ثبت‌نام کنید](https://pleum.ai/signup) → داشبورد → **API Keys** → یک کلید صادر کنید (با `plm_` آغاز می‌شود).
2. ابزارتان را به آدرس پایه نشانی دهید:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# برخی عوامل (OpenCode، Crush) مقدار PLEUM_API_KEY را می‌خوانند — همان کلید است، هر دو را تنظیم کنید.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. تست سریع:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

با ثبت‌نام اعتبار رایگان ₩۱,۰۰۰ و با اولین شارژ جایزه ₩۵,۰۰۰ دریافت می‌کنید.

## یکپارچه‌سازی‌ها

| دسته | ابزارها |
|---|---|
| [⚡ راه‌انداز یک‌فرمانی](#-pleum-cli--سریعترین-مسیر) | `pleum` CLI |
| [🤖 عوامل کدنویسی در ترمینال](#-عوامل-ترمینال--cli) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 عوامل IDE / رابط گرافیکی](#-عوامل-ide--gui) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKها](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 API چندوجهی](#-چندوجهی--تصویر--صوت--ویدئو) | Images, TTS, STT, Video, Embeddings |
| [🔌 سایر ابزارها](#-عوامل-بیشتر) | شناسه‌های قالب OpenRouter، پروکسی LiteLLM، بیش از ۱۵ عامل دیگر |

---

## ⚡ pleum CLI — سریع‌ترین مسیر

CLI رسمی عامل محبوب شما را از پیش متصل به PleumRouter اجرا می‌کند. هیچ فایل پیکربندی دست نمی‌خورد.

```bash
npm install -g pleumrouter        # یا: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ورود از مرورگر، کلید خودکار صادر و ذخیره می‌شود
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # REPL گفت‌وگوی ترمینالی
pleum models                      # فهرست همه مدل‌ها با قیمت
```

اجراهای خودکار پشتیبانی می‌شوند برای: `claude` · `aider` · `codex` · `goose` · `openhands` (به‌علاوه قطعات پیکربندی برای `opencode` · `crush`). پیکربندی‌های موجود ابزار شما هرگز تغییر نمی‌کنند.

---

## 🤖 عوامل ترمینال / CLI

### Claude Code (سازگار با Anthropic)

ابزار Claude Code و SDK عامل Claude از طریق نقطه پایانی سازگار با Anthropic یعنی `/v1/messages` متصل می‌شوند.

```bash
# ANTHROPIC_BASE_URL باید ریشه باشد (بدون /v1) — خود CLI مسیر /v1/messages را اضافه می‌کند.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# CLI رسمی ANTHROPIC_API_KEY را ترجیح می‌دهد؛ برای اطمینان هر دو را تنظیم کنید.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `/v1` را در `ANTHROPIC_BASE_URL` **نگذارید** — چون به `/v1/v1/messages` تبدیل می‌شود و شکست می‌خورد. فراخوانی ابزار و استریمming از ابتدا تا انتها کار می‌کنند، حتی هنگام مسیریابی به مدل‌های سازگار با OpenAI.

### Codex CLI (Responses API)

Codex از طریق OpenAI Responses API (`/v1/responses`) متصل می‌شود؛ مسیر Chat Completions در فوریه ۲۰۲۶ از Codex حذف شد.

```toml
# ~/.codex/config.toml
# کلیدهای model و model_provider در ریشه سند هستند (باید بالاتر از [table] باشند).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex مسیر /responses → /v1/responses را اضافه می‌کند
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex فقط Responses API را پشتیبانی می‌کند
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

# Goose / OpenHands: پیشوند openai/ را پیش از شناسه مدل بیفزایید
#   model = openai/gpt-4.1
```

### Gemini CLI

دستگاه بالادستی Gemini CLI از نقاط پایانی خارجی سازگار با OpenAI پشتیبانی ضعیفی دارد؛ ممکن است به یک پوشش سازگار با OpenAI یا انشعاب (fork) نیاز داشته باشید.

---

## 🖥 عوامل IDE / رابط گرافیکی

### Cline · Roo Code · Kilo Code · Cursor

گزینه **OpenAI Compatible** (یا **Custom OpenAI**) را به‌عنوان ارائه‌دهنده انتخاب کنید و چسبانید:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ همیشه از **خانه OpenAI Compatible** استفاده کنید — مدخل اختصاصی OpenRouter به openrouter.ai سخت‌کد شده و شکست می‌خورد. **Cursor** نیازمند `/v1` در آدرس پایه و یک فیلد کلید غیرخالی است. و **Kilo Code** مشکلی شناخته‌شده (#681) دارد که در آن آدرس پایه سفارشی به فهرست مدل‌ها ارسال نمی‌شود — شناسه مدل را دستی وارد کنید.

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

با `model: AUTODETECT` سرویس Continue فهرست مدل‌ها را خودکار می‌کشد.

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

نام فیلدها ممکن است بسته به نسخه Zed متفاوت باشد — مستندات Zed را بررسی کنید.

---

## 📦 SDKها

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
    base_url="https://router.pleum.ai",   # ریشه، بدون /v1 — SDK مسیر /v1/messages را اضافه می‌کند
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # هر مدل PleumRouter کار می‌کند
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 چندوجهی — تصویر · صوت · ویدئو

همه وجه‌ها نقاط پایانی HTTP سازگار با OpenAI روی همان کلید هستند. مدلی را انتخاب کنید که آن وجه را پشتیبانی می‌کند، از [`GET /v1/models`](https://pleum.ai/models).

```bash
# تولید تصویر
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# تبدیل متن به گفتار (بایت‌های صوتی برمی‌گرداند؛ هزینه در هدر X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# تبدیل گفتار به متن (آپلود چندبخشی)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# تولید ویدئو ناهمگام است: POST یک job_id برمی‌گرداند، سپس GET /v1/jobs/{job_id} را نظارت کنید
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### سطح API

| نقطه پایانی | پروتکل |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (استریم، ابزارها، بینایی) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | تولید تصویر |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | ویدئوی ناهمگام |
| `GET /v1/models` | فهرست مدل‌ها (عمومی) |
| `GET /v1/credits` | موجودی |

---

## 🔌 عوامل بیشتر

بیشتر عواملی که اینجا فهرست نشده‌اند همین‌طور کار می‌کنند — آدرس پایه سازگار با OpenAI را تنظیم کنید:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** و بیشتر.

از طریق `/v1/messages` سازگار با Anthropic: **claude-code-router** نیز با `ANTHROPIC_BASE_URL` متصل می‌شود.

**شناسه مدل‌ها**: آن‌ها را در `GET /v1/models` یا در [صفحه مدل‌ها](https://pleum.ai/models) پیدا کنید. Cline، Continue، OpenCode و دیگران فهرست را خودکار می‌کشند. شناسه‌های قالب OpenRouter (`openai/gpt-4.1`) به‌طور خودکار تبدیل می‌شوند.

**پروکسی LiteLLM** (Aider، OpenHands، Open Interpreter، SWE-agent و gptme مبتنی بر LiteLLM‌اند و مستقیم متصل می‌شوند — اما اگر پروکسی LiteLLM نگه می‌دارید):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # پیشوند openai/ → مسیر سازگار با OpenAI
      api_base: https://router.pleum.ai/v1           # مسیر /chat/completions را اضافه نکنید
      api_key: os.environ/PLEUM_API_KEY
```

---

## مشارکت

PleumRouter را با ابزاری که اینجا فهرست نشده به‌کار گرفتید؟ PRها welcomed هستند — بخشی با قطعه پیکربندی **آزمایش‌شده** بیفزایید (آدرس پایه، متغیر کلید، قالب شناسه مدل و هر نکته‌ای).

## پروانه

[MIT](LICENSE)
