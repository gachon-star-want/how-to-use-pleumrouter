<div align="center">

# How to use PleumRouter

**یک کلید API برای بیش از ۳۵۰ مدل هوش مصنوعی — سازگار با OpenAI، به وون کره (KRW) صورتحساب می‌شود.**

[وب‌سایت](https://router.pleum.ai) · [مستندات](https://router.pleum.ai/docs) · [مدل‌ها](https://router.pleum.ai/models) · [زمین بازی](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter یک دروازه هوش مصنوعی است که برای بازار کره ساخته شده: یک کلید (`plm_…`)، یک آدرس پایه، و بیش از ۳۵۰ مدل — GPT، Claude، Gemini، DeepSeek، Qwen، Solar و بیشتر. این دروازه به زبان‌های **OpenAI Chat Completions**، **OpenAI Responses**، **Anthropic Messages** و **Google Gemini** صحبت می‌کند، بنابراین تقریباً هر عامل کدنویسی، افزونه IDE و SDK با تغییری کوچک در پیکربندی متصل می‌شود. متن، تعبیه‌ها، تصویر، گفتار، موسیقی، ویدئو و سه‌بعدی همگی از همان کلید عبور می‌کنند.

**چرا PleumRouter؟** به‌جای دست‌وپا زدن با کارت‌های اعتباری خارجی و فاکتورهای دلاری برای هر ارائه‌دهنده، **یک‌بار اعتبار وون کره (KRW) شارژ می‌کنید** و هر مدل از همان موجودی برداشت می‌کند. روی قیمت مدل‌ها هیچ مبلغ اضافه‌ای نیست و هزینه ماهانه‌ای هم وجود ندارد؛ هنگام شارژ، کارمزد پلتفرم اعمال می‌شود. فاکتور مالیاتی کره‌ای (세금계산서) پس از احراز کسب‌وکار و در صورت درخواست صادر می‌شود، و پوشاندن PII را می‌توان برای هر کلید API فعال کرد.

این مخزن دستورالعمل‌های یکپارچه‌سازی را بر پایه [راهنمای رسمی](https://router.pleum.ai/docs/cookbook) گردآوری می‌کند. آخرین بررسی با مستندات و فهرست زنده مدل‌ها: 2026-12-22.

> ⚠️ میزبان API برابر `apirouter.pleum.ai` است. اگر ابزاری را با آدرس پایه قدیمی `router.pleum.ai/v1` تنظیم کرده‌اید، آن را تغییر دهید.

## شروع کار

1. [ثبت‌نام کنید](https://router.pleum.ai/signup) → داشبورد → **API Keys** → یک کلید صادر کنید (با `plm_` آغاز می‌شود).
2. ابزارتان را به آدرس پایه نشانی دهید:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# برخی ابزارها به‌جای آن OPENAI_BASE_URL را می‌خوانند — همان مقدار است، هر دو را تنظیم کنید.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. تست سریع:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

کارمزدهای فعلی و جایزه‌های ثبت‌نام در [صفحه قیمت‌گذاری](https://router.pleum.ai/docs/pricing) آمده است.

## یکپارچه‌سازی‌ها

| دسته | ابزارها |
|---|---|
| [⚡ راه‌انداز یک‌فرمانی](#cli) | `pleum` CLI |
| [🤖 عوامل کدنویسی در ترمینال](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 عوامل IDE / رابط گرافیکی](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDKها](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API چندوجهی](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 سایر ابزارها](#more) | شناسه‌های قالب OpenRouter، پروکسی LiteLLM، بیش از ۱۵ عامل دیگر |

---

## <a id="cli"></a>⚡ pleum CLI — سریع‌ترین مسیر

CLI رسمی عامل محبوب شما را از پیش متصل به PleumRouter اجرا می‌کند.

```bash
npm install -g pleumrouter        # یا: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ورود از مرورگر (SSH/CI: pleum login --device)
pleum claude                      # همچنین: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL گفت‌وگوی ترمینالی
pleum models                      # فهرست همه مدل‌ها با قیمت
```

اجرای خودکار پشتیبانی می‌شود برای: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` تنظیمات خود را فقط روی همان اجرا اعمال می‌کند. تنها استثنا Antigravity (`agy`) است: فایل `settings.json` آن در طول اجرا تغییر می‌کند و هنگام خروج بازگردانده می‌شود.

---

## <a id="terminal"></a>🤖 عوامل ترمینال / CLI

### Claude Code (سازگار با Anthropic)

ابزار Claude Code و SDK عامل Claude از طریق نقطه پایانی سازگار با Anthropic یعنی `/v1/messages` متصل می‌شوند.

```bash
# ANTHROPIC_BASE_URL باید ریشه باشد (بدون /v1) — خود CLI مسیر /v1/messages را اضافه می‌کند.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # باید صریحاً خالی باشد

claude --model claude-sonnet-5
```

اگر قبلاً وارد Claude Code شده بودید، یک بار `/logout` را اجرا کنید، آن را دوباره راه‌اندازی کنید و آدرس پایه را با `/status` بررسی کنید.

> ⚠️ `/v1` را در `ANTHROPIC_BASE_URL` **نگذارید** — چون به `/v1/v1/messages` تبدیل می‌شود و شکست می‌خورد. فراخوانی ابزار و استریمming از ابتدا تا انتها کار می‌کنند، حتی هنگام مسیریابی به مدل‌های سازگار با OpenAI.

### Codex CLI (Responses API)

Codex از طریق OpenAI Responses API (`/v1/responses`) متصل می‌شود؛ مسیر Chat Completions در فوریه ۲۰۲۶ از Codex حذف شد.

```toml
# ~/.codex/config.toml
# کلیدهای model و model_provider در ریشه سند هستند (باید بالاتر از [table] باشند).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex مسیر /responses → /v1/responses را اضافه می‌کند
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex فقط Responses API را پشتیبانی می‌کند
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

# فقط Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: پیشوند openai/ را پیش از شناسه مدل بیفزایید
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

هر دو از قالب بومی `/v1beta` گوگل استفاده می‌کنند، پس آدرس پایه همان ریشه بدون `/v1beta` است.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity کلید را نادیده می‌گیرد مگر اینکه `~/.gemini/antigravity-cli/settings.json` شامل `"modelProvider": "gemini"` باشد. `pleum agy` این کار را برای شما انجام می‌دهد.

---

## <a id="ide"></a>🖥 عوامل IDE / رابط گرافیکی

### Cline · Roo Code · Kilo Code · Cursor

گزینه **OpenAI Compatible** (یا **Custom OpenAI**) را به‌عنوان ارائه‌دهنده انتخاب کنید و چسبانید:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ همیشه از **خانه OpenAI Compatible** استفاده کنید — مدخل اختصاصی OpenRouter به openrouter.ai سخت‌کد شده و شکست می‌خورد. **Cursor** نیازمند `/v1` در آدرس پایه و یک فیلد کلید غیرخالی است. **Kilo Code**: اگر فهرست مدل‌ها خالی ماند، شناسه مدل را دستی وارد کنید.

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

با `model: AUTODETECT` سرویس Continue فهرست مدل‌ها را خودکار می‌کشد.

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

نام فیلدها ممکن است بسته به نسخه Zed متفاوت باشد — مستندات Zed را بررسی کنید.

### Claude Desktop · Codex Desktop

**Codex Desktop**: دستور `pleum wire codex` را اجرا کنید. این دستور یک کلید اختصاصی و ارائه‌دهنده PleumRouter را در `~/.codex/config.toml` می‌نویسد و از آن پس مصرف Codex از اعتبار PleumRouter شما حساب می‌شود تا زمانی که `pleum unwire codex` را اجرا کنید.

**Claude Desktop**: حالت توسعه‌دهنده را روشن کنید (Help → Troubleshooting → Enable Developer Mode)، به Developer → Configure Third-Party Inference بروید و این مقادیر را وارد کنید:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

راهنماهای کامل: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDKها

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
    base_url="https://apirouter.pleum.ai",   # ریشه، بدون /v1 — SDK مسیر /v1/messages را اضافه می‌کند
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

## <a id="multimodal"></a>🎨 چندوجهی — تصویر · صوت · ویدئو

این نقاط پایانی از همان کلید استفاده می‌کنند. مسیرها هر جا معادلی در OpenAI وجود داشته باشد از آن پیروی می‌کنند، اما پارامترهای پذیرفته‌شده به مدل بستگی دارد — [مرجع API](https://router.pleum.ai/docs/api) را ببینید. برای یافتن مدل‌های دیگر هر وجه، از [`GET /v1/models`](https://router.pleum.ai/models) استفاده کنید.

```bash
# تولید تصویر
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# تبدیل متن به گفتار (بایت‌های صوتی برمی‌گرداند؛ هزینه در هدر X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# تبدیل گفتار به متن (آپلود چندبخشی)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# تولید ویدئو ناهمگام است: POST یک job_id برمی‌گرداند، سپس GET /v1/jobs/{job_id} را نظارت کنید
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### سطح API

| نقطه پایانی | پروتکل |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (استریم، ابزارها، بینایی) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | تولید تصویر · ویرایش تصویر |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | موسیقی ناهمگام |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | ویدئوی ناهمگام |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | سه‌بعدی ناهمگام |
| `GET /v1/models` | فهرست مدل‌ها (عمومی) |
| `GET /v1/credits` | موجودی |

---

## <a id="more"></a>🔌 عوامل بیشتر

بیشتر عواملی که اینجا فهرست نشده‌اند همین‌طور کار می‌کنند — آدرس پایه سازگار با OpenAI را تنظیم کنید:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** و بیشتر.

از طریق `/v1/messages` سازگار با Anthropic: **claude-code-router** نیز با `ANTHROPIC_BASE_URL` متصل می‌شود.

**شناسه مدل‌ها**: آن‌ها را در `GET /v1/models` یا در [صفحه مدل‌ها](https://router.pleum.ai/models) پیدا کنید. Continue فهرست را خودکار دریافت می‌کند؛ OpenCode و برخی دیگر لازم دارند مدل‌ها در فایل پیکربندی‌شان نوشته شوند. شناسه‌های قالب OpenRouter (`openai/gpt-5.5`) به‌طور خودکار تبدیل می‌شوند.

**پروکسی LiteLLM** (Aider، OpenHands، Open Interpreter، SWE-agent و gptme مبتنی بر LiteLLM‌اند و مستقیم متصل می‌شوند — اما اگر پروکسی LiteLLM نگه می‌دارید):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # پیشوند openai/ → مسیر سازگار با OpenAI
      api_base: https://apirouter.pleum.ai/v1        # مسیر /chat/completions را اضافه نکنید
      api_key: os.environ/PLEUM_API_KEY
```

---

## مشارکت

PleumRouter را با ابزاری که اینجا فهرست نشده به‌کار گرفتید؟ PRها welcomed هستند — بخشی با قطعه پیکربندی **آزمایش‌شده** بیفزایید (آدرس پایه، متغیر کلید، قالب شناسه مدل و هر نکته‌ای).

## پروانه

[MIT](LICENSE)
