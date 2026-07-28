<div align="center">

# របៀបប្រើ PleumRouter

**សោ API តែមួយ សម្រាប់ម៉ូដែល AI 480+ — ឆបគ្នានឹង OpenAI វិក្កយបត្រជា KRW។**

[គេហទំព័រ](https://pleum.ai) · [ឯកសារ](https://pleum.ai/docs) · [ម៉ូដែល](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter គឺជា gateway AI ដែលបង្កើតឡើងសម្រាប់ទីផ្សារកូរ៉េ៖ សោតែមួយ (`plm_…`) គេហទំព័រ URL មូលដ្ឋានតែមួយ ម៉ូដែល 480+ ពីក្រុមហ៊ុនផ្ដល់សេវា 65 — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE និងច្រើនទៀត។ វាអនុវត្ត **OpenAI Chat Completions**, **Anthropic Messages** និង **OpenAI Responses** ដូច្នេះភាគច្រើននៃ agent សរសេរកូដ plugin IDE និង SDK ភ្ជាប់ដោយការផ្លាស់ប្ដូរ config មួយជួរ។ អត្ថបទ embeddings រូបភាព សំឡេង និងវីដេអូទាំងអស់ដំណើរការតាមសោដូចគ្នា។

**ហេតុអ្វីជាមួយ PleumRouter?** ជំនួសឱ្យការពិបាកជាមួយកាតឥណទានបរទេស និងវិក្កយបត្រ USD ក្នុងមួយក្រុមហ៊ុនផ្ដល់សេវា អ្នកគ្រាន់តែបញ្ចូល **ឥណទាន KRW ម្ដង** ហើយម៉ូដែលនីមួយៗ — OpenAI, Anthropic, Google និងច្រើនទៀត 62 — គឺជំរុញពីសមតុល្យដូចគ្នា ដោយមានវិក្កយបត្រពន្ធកូរ៉េ (세금계산서) ដែលមាន។ ពេលចុះឈ្មោះ អ្នកនឹងទទួលបាន **ឥណទានឥតគិតថ្លៃ ₩1,000**; ការបញ្ចូលលើកដំបូងរបស់អ្នកនឹងបើក **ប្រាក់រង្វាន់ ₩5,000**។ ការអនុវត្ត PIPA (ច្បាប់ភក្ដិភាពផ្ទាល់ខ្លួនរបស់កូរ៉េ) ត្រូវបានបញ្ចូល។

ឃ្លាំងនេះប្រមូល **វិធីសាស្ត្របញ្ចូលគ្នាដែលបានផ្ទៀងផ្ទាត់**។ ឃ្លាខ្លីនីមួយៗខាងក្រោមត្រូវបានសាកល្បងជាមួយ gateway ផ្ទាល់។

## ចាប់ផ្ដើម

1. [ចុះឈ្មោះ](https://pleum.ai/signup) → ផ្ទាំងគ្រប់គ្រង → **API Keys** → ចេញផ្សាយសោ (ចាប់ផ្ដើមដោយ `plm_`)។
2. ចង្អុរឧបករណ៍របស់អ្នកទៅគេហទំព័រ URL មូលដ្ឋាន៖

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. សាកល្បង៖

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

អ្នកនឹងទទួលបានឥណទានឥតគិតថ្លៃ ₩1,000 ពេលចុះឈ្មោះ និងប្រាក់រង្វាន់ ₩5,000 លើការបញ្ចូលលើកដំបូង។

## ការភ្ជាប់

| ប្រភេទ | ឧបករណ៍ |
|---|---|
| [⚡ កម្មវិធីបើកដោយពាក្យបញ្ជាតែមួយ](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 Terminal coding agents](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI agents](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodal API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 អ្វីផ្សេងទៀត](#-more-agents) | OpenRouter-style IDs, LiteLLM proxy, agent 15+ ទៀត |

---

## ⚡ pleum CLI — the fast path

CLI ផ្លូវការនឹងបើក agent ដែលអ្នកចូលចិត្តឱ្យភ្ជាប់ជាមួយ PleumRouter រួចរាល់ហើយ។ គ្មានការប៉ះផ្ទាល់ឯកសារ config ឡើយ។

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

គាំទ្រសម្រាប់បើកដោយស្វ័យប្រវត្តិ៖ `claude` · `aider` · `codex` · `goose` · `openhands` (បូកជាមួយ snippet config សម្រាប់ `opencode` · `crush`)។ config ឧបករណ៍ដែលមានស្រាប់របស់អ្នកមិនដែលត្រូវបានកែប្រែទេ។

---

## 🤖 Terminal / CLI agents

### Claude Code (ឆបគ្នានឹង Anthropic)

Claude Code និងឧបករណ៍ Claude Agent SDK ភ្ជាប់តាមរយៈចំណុចចុង `/v1/messages` ដែលឆបគ្នានឹង Anthropic។

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ កុំដាក់ `/v1` ក្នុង `ANTHROPIC_BASE_URL` — វានឹងក្លាយជា `/v1/v1/messages` ហើយបរាជ័យ។ ការហៅឧបករណ៍ និងការស្ទ្រីមដំណើរការពីចុងដល់ចុង ទោះបីជាត្រូវបញ្ជូនទៅម៉ូដែលឆបគ្នានឹង OpenAI ក៏ដោយ។

### Codex CLI (Responses API)

Codex ភ្ជាប់តាមរយៈ OpenAI Responses API (`/v1/responses`); ផ្លូវ Chat Completions ត្រូវបានយកចេញពី Codex ក្នុងខែកុម្ភៈ 2026។

```toml
# ~/.codex/config.toml
# model / model_provider are document-root keys (must be above the [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex appends /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex supports only the Responses API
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
// opencode.json   (or: /connect → Other)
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

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

Gemini CLI កំណែដើមមានការគាំទ្រខ្សោយសម្រាប់ចំណុចចុងឆបគ្នានឹង OpenAI ខាងក្រៅ; អ្នកប្រហែលជាត្រូវការ wrapper ឬ fork ឆបគ្នានឹង OpenAI។

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

ជ្រើសរើស **OpenAI Compatible** (ឬ **Custom OpenAI**) ជាក្រុមហ៊ុនផ្ដល់សេវា ហើយបិទភ្ជាប់៖

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ ជានិច្ចប្រើ **ទីតាំង OpenAI Compatible** — ធាតុ OpenRouter ដាច់ដោយឡែកត្រូវបានកូដរឹងទៅ openrouter.ai ហើយនឹងបរាជ័យ។ **Cursor** ទាមទារ `/v1` ក្នុងគេហទំព័រ URL មូលដ្ឋាន និងចន្លោះសោមិនទទេ។ **Kilo Code** មានបញ្ហាដែលបានស្គាល់ (#681) ដែលគេហទំព័រ URL មូលដ្ឋានផ្ទាល់ខ្លួនមិនត្រូវបានបញ្ជូនទៅកាន់ការរាយបញ្ជីម៉ូដែល — បញ្ចូល ID ម៉ូដែលដោយដៃ។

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

ជាមួយ `model: AUTODETECT` Continue ទាញបញ្ជីម៉ូដែលដោយស្វ័យប្រវត្តិ។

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

ឈ្មោះចន្លោះអាចខុសគ្នាតាមកំណែ Zed — ពិនិត្យមើលឯកសារ Zed។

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
    base_url="https://router.pleum.ai",   # root, no /v1 — SDK appends /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # any PleumRouter model works
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodal — image · audio · video

រូបរាងទាំងអស់គឺជាចំណុចចុង HTTP ឆបគ្នានឹង OpenAI នៅលើសោដូចគ្នា។ ជ្រើសរើសម៉ូដែលដែលគាំទ្ររូបរាងនោះពី [`GET /v1/models`](https://pleum.ai/models)។

```bash
# Image generation
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Text-to-speech (returns audio bytes; cost in X-Cost-Krw header)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Speech-to-text (multipart upload)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Video generation is async: POST returns a job_id, then poll GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API surface

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Image generation |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## 🔌 More agents

ភាគច្រើននៃ agent ដែលមិនត្រូវបានរាយនៅទីនេះដំណើរការដូចគ្នា — កំណត់គេហទំព័រ URL មូលដ្ឋានឆបគ្នានឹង OpenAI៖

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** និងច្រើនទៀត។

តាមរយៈ `/v1/messages` ឆបគ្នានឹង Anthropic៖ **claude-code-router** ក៏ភ្ជាប់ជាមួយ `ANTHROPIC_BASE_URL` ដែរ។

**Model IDs**៖ រកឃើញនៅ `GET /v1/models` ឬនៅលើ[ទំព័រម៉ូដែល](https://pleum.ai/models)។ Cline, Continue, OpenCode និងផ្សេងៗទៀតទាញបញ្ជីដោយស្វ័យប្រវត្តិ។ ID ទ្រង់ទ្រាយ OpenRouter (`openai/gpt-4.1`) ត្រូវបានបំលែងដោយស្វ័យប្រវត្តិ។

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent និង gptme ផ្អែកលើ LiteLLM និងភ្ជាប់ដោយផ្ទាល់ — ប៉ុន្តែប្រសិនបើអ្នករក្សា proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ prefix → OpenAI-compat route
      api_base: https://router.pleum.ai/v1           # do NOT append /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

បានធ្វើឱ្យ PleumRouter ដំណើរការជាមួយឧបករណ៍ដែលមិនត្រូវបានរាយនៅទីនេះហើយឬនៅ? ស្វាគមន៍ PRs — បន្ថែមផ្នែកជាមួយ snippet config **ដែលបានសាកល្បង** (គេហទំព័រ URL មូលដ្ឋាន, key env, ទ្រង់ទ្រាយ ID ម៉ូដែល, និងឧបសគ្គអ្វីមួយ)។

## License

[MIT](LICENSE)
