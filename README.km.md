<div align="center">

# របៀបប្រើ PleumRouter

**API key តែមួយសម្រាប់ម៉ូដែល AI ជាង 350 — ត្រូវគ្នាជាមួយ OpenAI គិតប្រាក់ជា KRW។**

[គេហទំព័រ](https://router.pleum.ai) · [ឯកសារ](https://router.pleum.ai/docs) · [ម៉ូដែល](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter គឺជា AI gateway ដែលបង្កើតឡើងសម្រាប់ទីផ្សារកូរ៉េ៖ key តែមួយ (`plm_…`) base URL តែមួយ ម៉ូដែលជាង 350 — GPT, Claude, Gemini, DeepSeek, Qwen, Solar និងច្រើនទៀត។ វាគាំទ្រ **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** និង **Google Gemini** ដូច្នេះ coding agent, ប្លុកអ៊ីន IDE និង SDK ស្ទើរតែទាំងអស់អាចភ្ជាប់បានដោយកែការកំណត់បន្តិចបន្តួច។ អត្ថបទ, embeddings, រូបភាព, សំឡេងនិយាយ, តន្ត្រី, វីដេអូ និង 3D ដំណើរការតាម key តែមួយទាំងអស់។

**ហេតុអ្វីជ្រើសរើស PleumRouter?** ជំនួសឱ្យការគ្រប់គ្រងកាតឥណទានបរទេស និងវិក្កយបត្រ USD តាមអ្នកផ្តល់សេវានីមួយៗ អ្នក**បញ្ចូលក្រេឌីត KRW តែម្តង** ហើយម៉ូដែលទាំងអស់កាត់ពីសមតុល្យតែមួយ។ គ្មានការបន្ថែមលើតម្លៃម៉ូដែល និងគ្មានថ្លៃប្រចាំខែទេ; ថ្លៃសេវាវេទិកាត្រូវបានគិតនៅពេលអ្នកបញ្ចូលប្រាក់។ វិក្កយបត្រពន្ធកូរ៉េ (세금계산서) ត្រូវបានចេញតាមការស្នើសុំ បន្ទាប់ពីផ្ទៀងផ្ទាត់អាជីវកម្ម ហើយការបិទបាំង PII អាចបើកបានតាម API key នីមួយៗ។

repo នេះប្រមូលរូបមន្តសមាហរណកម្មដែលអនុវត្តតាម [cookbook ផ្លូវការ](https://router.pleum.ai/docs/cookbook)។ ផ្ទៀងផ្ទាត់ជាមួយឯកសារ និងកាតាឡុកម៉ូដែលផ្ទាល់ចុងក្រោយ៖ 2026-12-22។

> ⚠️ ម៉ាស៊ីន API គឺ `apirouter.pleum.ai`។ ប្រសិនបើអ្នកបានរៀបចំឧបករណ៍ដោយប្រើ base URL ចាស់ `router.pleum.ai/v1` សូមផ្លាស់ប្តូរវា។

## ចាប់ផ្ដើម

1. [ចុះឈ្មោះ](https://router.pleum.ai/signup) → ផ្ទាំងគ្រប់គ្រង → **API Keys** → ចេញផ្សាយសោ (ចាប់ផ្ដើមដោយ `plm_`)។
2. ចង្អុរឧបករណ៍របស់អ្នកទៅគេហទំព័រ URL មូលដ្ឋាន៖

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# ឧបករណ៍ខ្លះអាន OPENAI_BASE_URL ជំនួសវិញ — តម្លៃដូចគ្នា សូមកំណត់ទាំងពីរ។
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. សាកល្បង៖

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

ថ្លៃសេវា និងប្រាក់រង្វាន់ចុះឈ្មោះបច្ចុប្បន្ន មាននៅលើ[ទំព័រតម្លៃ](https://router.pleum.ai/docs/pricing)។

## ការភ្ជាប់

| ប្រភេទ | ឧបករណ៍ |
|---|---|
| [⚡ កម្មវិធីបើកដោយពាក្យបញ្ជាតែមួយ](#cli) | `pleum` CLI |
| [🤖 coding agent លើ terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 agent ប្រភេទ IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodal API](#multimodal) | រូបភាព, TTS, STT, វីដេអូ, Embeddings |
| [🔌 អ្វីៗផ្សេងទៀត](#more) | ID ទម្រង់ OpenRouter, LiteLLM proxy, agent ជាង 15 ទៀត |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

CLI ផ្លូវការបើក agent ដែលអ្នកចូលចិត្ត ដោយភ្ជាប់ទៅ PleumRouter រួចជាស្រេច។

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ចូលគណនីតាមកម្មវិធីរុករក (SSH/CI: pleum login --device)
pleum claude                      # ផងដែរ៖ pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL ជជែកក្នុង terminal
pleum models                      # list all models with pricing
```

គាំទ្រការបើកស្វ័យប្រវត្តិ៖ `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`។

`pleum launch` អនុវត្តការកំណត់របស់វាសម្រាប់តែការដំណើរការលើកនោះប៉ុណ្ណោះ។ ករណីលើកលែងតែមួយគត់គឺ Antigravity (`agy`)៖ `settings.json` របស់វាត្រូវបានកែប្រែក្នុងពេលដំណើរការ ហើយស្ដារឡើងវិញពេលចេញ។

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (ឆបគ្នានឹង Anthropic)

Claude Code និងឧបករណ៍ Claude Agent SDK ភ្ជាប់តាមរយៈចំណុចចុង `/v1/messages` ដែលឆបគ្នានឹង Anthropic។

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # ត្រូវតែទុកឱ្យទទេដោយច្បាស់លាស់

claude --model claude-sonnet-5
```

ប្រសិនបើអ្នកធ្លាប់ចូលគណនី Claude Code ពីមុន សូមដំណើរការ `/logout` ម្តង ចាប់ផ្តើមវាឡើងវិញ ហើយពិនិត្យ base URL ដោយ `/status`។

> ⚠️ កុំដាក់ `/v1` ក្នុង `ANTHROPIC_BASE_URL` — វានឹងក្លាយជា `/v1/v1/messages` ហើយបរាជ័យ។ ការហៅឧបករណ៍ និងការស្ទ្រីមដំណើរការពីចុងដល់ចុង ទោះបីជាត្រូវបញ្ជូនទៅម៉ូដែលឆបគ្នានឹង OpenAI ក៏ដោយ។

### Codex CLI (Responses API)

Codex ភ្ជាប់តាមរយៈ OpenAI Responses API (`/v1/responses`); ផ្លូវ Chat Completions ត្រូវបានយកចេញពី Codex ក្នុងខែកុម្ភៈ 2026។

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

# សម្រាប់តែ Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

ទាំងពីរប្រើទម្រង់ `/v1beta` ដើមរបស់ Google ដូច្នេះ base URL គឺ root ដែលគ្មាន `/v1beta`។

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity មិនអើពើ key ទេ លុះត្រាតែ `~/.gemini/antigravity-cli/settings.json` មាន `"modelProvider": "gemini"`។ `pleum agy` ចាត់ចែងរឿងនេះឱ្យអ្នក។

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

ជ្រើសរើស **OpenAI Compatible** (ឬ **Custom OpenAI**) ជាក្រុមហ៊ុនផ្ដល់សេវា ហើយបិទភ្ជាប់៖

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ ត្រូវប្រើ **ប្រអប់ OpenAI Compatible** ជានិច្ច — ជម្រើស OpenRouter ដាច់ដោយឡែកត្រូវបានសរសេរកូដជាប់ទៅ openrouter.ai ហើយនឹងបរាជ័យ។ **Cursor** ទាមទារ `/v1` ក្នុង base URL និងប្រអប់ key ដែលមិនទទេ។ **Kilo Code**៖ ប្រសិនបើបញ្ជីម៉ូដែលនៅតែទទេ សូមបញ្ចូល model ID ដោយដៃ។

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

ជាមួយ `model: AUTODETECT` Continue ទាញបញ្ជីម៉ូដែលដោយស្វ័យប្រវត្តិ។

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

ឈ្មោះចន្លោះអាចខុសគ្នាតាមកំណែ Zed — ពិនិត្យមើលឯកសារ Zed។

### Claude Desktop · Codex Desktop

**Codex Desktop**៖ ដំណើរការ `pleum wire codex`។ វាសរសេរ key ដាច់ដោយឡែក និងអ្នកផ្តល់សេវា PleumRouter ទៅក្នុង `~/.codex/config.toml` ហើយបន្ទាប់មក ការប្រើប្រាស់ Codex ត្រូវបានគិតប្រាក់ពីក្រេឌីត PleumRouter របស់អ្នក រហូតដល់អ្នកដំណើរការ `pleum unwire codex`។

**Claude Desktop**៖ បើក Developer Mode (Help → Troubleshooting → Enable Developer Mode) បើក Developer → Configure Third-Party Inference ហើយបញ្ចូល៖

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

មគ្គុទ្ទេសក៍ពេញលេញ៖ [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # root គ្មាន /v1 — SDK បន្ថែម /v1/messages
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

endpoint ទាំងនេះប្រើ key តែមួយ។ path ធ្វើតាម OpenAI បើមាន ប៉ុន្តែ parameter ដែលទទួលយកអាស្រ័យលើម៉ូដែល — សូមមើល[ឯកសារយោង API](https://router.pleum.ai/docs/api)។ ដើម្បីស្វែងរកម៉ូដែលផ្សេងទៀតសម្រាប់ modality នីមួយៗ សូមប្រើ [`GET /v1/models`](https://router.pleum.ai/models)។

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
| `POST /v1/images/generations` · `POST /v1/images/edits` | បង្កើត · កែសម្រួលរូបភាព |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | តន្ត្រីអសមកាល |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D អសមកាល |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

ភាគច្រើននៃ agent ដែលមិនត្រូវបានរាយនៅទីនេះដំណើរការដូចគ្នា — កំណត់គេហទំព័រ URL មូលដ្ឋានឆបគ្នានឹង OpenAI៖

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** និងច្រើនទៀត។

តាមរយៈ `/v1/messages` ឆបគ្នានឹង Anthropic៖ **claude-code-router** ក៏ភ្ជាប់ជាមួយ `ANTHROPIC_BASE_URL` ដែរ។

**Model ID**៖ រកមើលតាម `GET /v1/models` ឬនៅលើ[ទំព័រម៉ូដែល](https://router.pleum.ai/models)។ Continue ទាញយកបញ្ជីដោយស្វ័យប្រវត្តិ; OpenCode និងឧបករណ៍ខ្លះទៀតត្រូវការសរសេរម៉ូដែលក្នុងឯកសារកំណត់របស់វា។ ID ទម្រង់ OpenRouter (`openai/gpt-5.5`) ត្រូវបានបំប្លែងដោយស្វ័យប្រវត្តិ។

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent និង gptme ផ្អែកលើ LiteLLM និងភ្ជាប់ដោយផ្ទាល់ — ប៉ុន្តែប្រសិនបើអ្នករក្សា proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # កុំបន្ថែម /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

បានធ្វើឱ្យ PleumRouter ដំណើរការជាមួយឧបករណ៍ដែលមិនត្រូវបានរាយនៅទីនេះហើយឬនៅ? ស្វាគមន៍ PRs — បន្ថែមផ្នែកជាមួយ snippet config **ដែលបានសាកល្បង** (គេហទំព័រ URL មូលដ្ឋាន, key env, ទ្រង់ទ្រាយ ID ម៉ូដែល, និងឧបសគ្គអ្វីមួយ)។

## License

[MIT](LICENSE)
