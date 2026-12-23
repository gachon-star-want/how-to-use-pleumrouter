<div align="center">

# วิธีใช้งาน PleumRouter

**API key เดียวสำหรับโมเดล AI กว่า 350 รุ่น — รองรับรูปแบบ OpenAI คิดค่าบริการเป็น KRW**

[เว็บไซต์](https://router.pleum.ai) · [เอกสาร](https://router.pleum.ai/docs) · [โมเดล](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter คือ AI gateway ที่สร้างมาสำหรับตลาดเกาหลี: คีย์เดียว (`plm_…`) base URL เดียว โมเดลกว่า 350 รุ่น — GPT, Claude, Gemini, DeepSeek, Qwen, Solar และอื่น ๆ รองรับ **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** และ **Google Gemini** ทำให้ coding agent, ปลั๊กอิน IDE และ SDK แทบทุกตัวเชื่อมต่อได้ด้วยการแก้ค่าตั้งค่าเพียงเล็กน้อย ข้อความ, embeddings, ภาพ, เสียงพูด, เพลง, วิดีโอ และ 3D ใช้งานผ่านคีย์เดียวกันทั้งหมด

**ทำไมต้อง PleumRouter?** แทนที่จะต้องจัดการบัตรเครดิตต่างประเทศและใบแจ้งหนี้ USD ของผู้ให้บริการแต่ละราย คุณ**เติมเครดิต KRW ครั้งเดียว** แล้วทุกโมเดลจะหักจากยอดคงเหลือเดียวกัน ไม่มีการบวกราคาเพิ่มจากราคาโมเดลและไม่มีค่ารายเดือน โดยจะคิดค่าธรรมเนียมแพลตฟอร์มเมื่อเติมเงิน ใบกำกับภาษีเกาหลี (세금계산서) ออกให้เมื่อร้องขอหลังยืนยันธุรกิจ และเปิดการปิดบัง PII ได้แยกตาม API key

repo นี้รวบรวมสูตรการเชื่อมต่อตาม[คู่มือ cookbook อย่างเป็นทางการ](https://router.pleum.ai/docs/cookbook) ตรวจสอบกับเอกสารและแคตตาล็อกโมเดลที่ใช้งานจริงล่าสุดเมื่อ: 2026-12-22

> ⚠️ โฮสต์ของ API คือ `apirouter.pleum.ai` หากคุณเคยตั้งค่าเครื่องมือด้วย base URL เดิม `router.pleum.ai/v1` โปรดเปลี่ยน

## เริ่มต้นใช้งาน

1. [สมัคร](https://router.pleum.ai/signup) → Dashboard → **API Keys** → ออก key (ขึ้นต้นด้วย `plm_`)
2. ชี้ tool ของคุณไปที่ base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# บางเครื่องมืออ่าน OPENAI_BASE_URL แทน — ค่าเดียวกัน ให้ตั้งทั้งสองตัว
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. ทดสอบ:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

ค่าธรรมเนียมปัจจุบันและโบนัสสมัครสมาชิกดูได้ที่[หน้าราคา](https://router.pleum.ai/docs/pricing)

## การเชื่อมต่อ

| หมวดหมู่ | เครื่องมือ |
|---|---|
| [⚡ ตัวเปิดใช้งานด้วยคำสั่งเดียว](#cli) | `pleum` CLI |
| [🤖 coding agent บนเทอร์มินัล](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 agent แบบ IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodal API](#multimodal) | ภาพ, TTS, STT, วิดีโอ, Embeddings |
| [🔌 อื่น ๆ ทั้งหมด](#more) | ID แบบ OpenRouter, LiteLLM proxy, agent อื่นอีกกว่า 15 ตัว |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

CLI อย่างเป็นทางการจะเปิด agent ตัวโปรดของคุณโดยเชื่อมต่อกับ PleumRouter ไว้แล้ว

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ล็อกอินผ่านเบราว์เซอร์ (SSH/CI: pleum login --device)
pleum claude                      # ใช้ได้ด้วย: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL สำหรับแชตในเทอร์มินัล
pleum models                      # list all models with pricing
```

รองรับการเปิดอัตโนมัติ: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`

`pleum launch` ใช้การตั้งค่ากับการรันครั้งนั้นเท่านั้น ข้อยกเว้นเดียวคือ Antigravity (`agy`): ไฟล์ `settings.json` จะถูกแก้ระหว่างรันและคืนค่าเมื่อออก

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (รองรับ Anthropic-compatible)

Claude Code และ Claude Agent SDK tools เชื่อมต่อผ่าน endpoint `/v1/messages` ที่รองรับ Anthropic-compatible

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # ต้องตั้งเป็นค่าว่างอย่างชัดเจน

claude --model claude-sonnet-5
```

หากเคยลงชื่อเข้าใช้ Claude Code มาก่อน ให้รัน `/logout` หนึ่งครั้ง รีสตาร์ต แล้วตรวจสอบ base URL ด้วย `/status`

> ⚠️ อย่าใส่ `/v1` ใน `ANTHROPIC_BASE_URL` — มันจะกลายเป็น `/v1/v1/messages` แล้วล้มเหลว Tool calls และ streaming ทำงานได้ครบทุกส่วน แม้กระทั่งเมื่อ route ไปยังโมเดลที่รองรับ OpenAI-compatible

### Codex CLI (Responses API)

Codex เชื่อมต่อผ่าน OpenAI Responses API (`/v1/responses`); เส้นทาง Chat Completions ถูกลบออกจาก Codex ในเดือนกุมภาพันธ์ 2026

```toml
# ~/.codex/config.toml
# model / model_provider are document-root keys (must be above the [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex appends /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex supports only the Responses API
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
// opencode.json   (or: /connect → Other)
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

# สำหรับ Goose เท่านั้น
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

ทั้งสองใช้รูปแบบ `/v1beta` ดั้งเดิมของ Google ดังนั้น base URL คือ root ที่ไม่มี `/v1beta`

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity จะไม่สนใจคีย์ เว้นแต่ `~/.gemini/antigravity-cli/settings.json` จะมี `"modelProvider": "gemini"` โดย `pleum agy` จัดการเรื่องนี้ให้คุณ

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

เลือก **OpenAI Compatible** (หรือ **Custom OpenAI**) เป็น provider แล้ววาง:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ ใช้**ช่อง OpenAI Compatible** เสมอ — รายการ OpenRouter โดยเฉพาะถูกฮาร์ดโค้ดไปที่ openrouter.ai และจะล้มเหลว **Cursor** ต้องมี `/v1` ใน base URL และช่องคีย์ห้ามว่าง **Kilo Code**: หากรายการโมเดลยังว่างอยู่ ให้ป้อน model ID เอง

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

เมื่อใช้ `model: AUTODETECT` Continue จะดึงรายการโมเดลมาให้อัตโนมัติ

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

ชื่อฟิลด์อาจแตกต่างกันไปตามเวอร์ชันของ Zed — ดูเอกสาร Zed ประกอบ

### Claude Desktop · Codex Desktop

**Codex Desktop**: รัน `pleum wire codex` คำสั่งนี้จะเขียนคีย์เฉพาะและผู้ให้บริการ PleumRouter ลงใน `~/.codex/config.toml` จากนั้นการใช้งาน Codex จะหักจากเครดิต PleumRouter ของคุณจนกว่าจะรัน `pleum unwire codex`

**Claude Desktop**: เปิด Developer Mode (Help → Troubleshooting → Enable Developer Mode) เปิด Developer → Configure Third-Party Inference แล้วป้อน:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

คู่มือฉบับเต็ม: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # root ไม่มี /v1 — SDK จะต่อ /v1/messages ให้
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

## <a id="multimodal"></a>🎨 Multimodal — image · audio · video

endpoint เหล่านี้ใช้คีย์เดียวกัน พาธเป็นไปตาม OpenAI ในกรณีที่มี แต่พารามิเตอร์ที่รับได้ขึ้นอยู่กับโมเดล — ดู[เอกสารอ้างอิง API](https://router.pleum.ai/docs/api) หากต้องการหาโมเดลอื่นของแต่ละรูปแบบข้อมูล ให้ใช้ [`GET /v1/models`](https://router.pleum.ai/models)

```bash
# Image generation
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Text-to-speech (returns audio bytes; cost in X-Cost-Krw header)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Speech-to-text (multipart upload)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Video generation is async: POST returns a job_id, then poll GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API surface

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | สร้าง · แก้ไขภาพ |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | สร้างเพลงแบบอะซิงโครนัส |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | สร้าง 3D แบบอะซิงโครนัส |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

agent ส่วนใหญ่ที่ไม่ได้แสดงในนี้ก็ทำงานเหมือนกัน — ตั้งค่า OpenAI-compatible base URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** และอีกมากมาย

ผ่าน `/v1/messages` ที่รองรับ Anthropic-compatible: **claude-code-router** ก็เชื่อมต่อด้วย `ANTHROPIC_BASE_URL` ได้เช่นกัน

**Model ID**: ดูได้ที่ `GET /v1/models` หรือ[หน้าโมเดล](https://router.pleum.ai/models) Continue ดึงรายการอัตโนมัติ ส่วน OpenCode และบางเครื่องมือต้องเขียนชื่อโมเดลในไฟล์ตั้งค่า ID รูปแบบ OpenRouter (`openai/gpt-5.5`) จะถูกแปลงโดยอัตโนมัติ

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent และ gptme สร้างบน LiteLLM และเชื่อมต่อโดยตรง — แต่ถ้าคุณใช้ LiteLLM proxy อยู่):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # ห้ามต่อท้ายด้วย /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

ทำให้ PleumRouter ทำงานกับ tool ที่ยังไม่ได้แสดงในนี้แล้ว? ยินดีรับ PR — เพิ่ม section พร้อม config snippet ที่**ผ่านการทดสอบ** (base URL, key env, รูปแบบ model ID และ gotcha ต่าง ๆ)

## License

[MIT](LICENSE)
