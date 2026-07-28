<div align="center">

# PleumRouter-ийг хэрхэн ашиглах вэ

**AI-ийн 480+ загварт зориулсан нэг API түлхүүр — OpenAI-тай нийцтэй, KRW-ээр төлнө.**

[Цахим хуудас](https://pleum.ai) · [Баримт бичиг](https://pleum.ai/docs) · [Загварууд](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter нь Солонгосын зах зээлд зориулж бүтээсэн AI gateway юм: нэг түлхүүр (`plm_…`), нэг үндсэн URL, 65 provider-ээс 480+ загвар — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE гэх мэт. Энэ нь **OpenAI Chat Completions**, **Anthropic Messages**, **OpenAI Responses**-ийг дэмждэг тул код бичих agent, IDE plugin болон SDK-ийн бараг бүгд нэг мөр config-аа өөрчлөхөд холбогдоно. Text, embeddings, image, speech, video бүгд нэг түлхүүрээр дамждаг.

**Яагаад PleumRouter?** Provider бүрд гадаад кредит карт болон USD нэхэмжлэх зохицуулахаасаа өмнө та **KRW кредитийг нэг удаа** цэнэглэхэд хангалттай бөгөөд OpenAI, Anthropic, Google болон бусад 62 загвар бүгд нэгэн зэрэг үлдэгдлээс суулгана, Солонгосын татварын нэхэмжлэх (세금계산서)-ийг авах боломжтой. Бүртгүүлэхэд **₩1,000 үнэгүй кредит** авна; анхны цэнэглэлт нь **₩5,000 урамшуулал**-ыг нээж өгнө. PIPA (Солонгосын хувийн нууцын хууль)-ийн нийцлийг системдээ шингээсэн.

Энэхүү repo нь **баталгаажуулсан холболтын жоруудыг** цуглуулсан. Доорх кодын хэсэг бүрийг шууд gateway дээр туршсан.

## Эхлэх

1. [Бүртгүүлэх](https://pleum.ai/signup) → Dashboard → **API Keys** → түлхүүр гаргах (`plm_`-аар эхэлнэ).
2. Багажаа үндсэн URL рүү чиглүүлэх:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Туршилт:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Бүртгүүлэхэд ₩1,000 үнэгүй кредит болон анхны цэнэглэлтэд ₩5,000 урамшуулал авна.

## Холболтууд

| Ангилал | Багажууд |
|---|---|
| [⚡ Нэг тушаалт ажиллуулагч](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 Терминал код бичих агентууд](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI агентууд](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodal API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 Бусад бүхэн](#-more-agents) | OpenRouter-style IDs, LiteLLM proxy, 15+ илүү агент |

---

## ⚡ pleum CLI — the fast path

Албан ёсны CLI нь PleumRouter-тэй холбогдсон дуртай агентаа ажиллуулна. Ямар ч config файл өөрчлөгдөхгүй.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

Автомат ажиллуулахад дэмжигдсэн: `claude` · `aider` · `codex` · `goose` · `openhands` (мөн `opencode` · `crush`-ийн config хэсэг). Таны одоо байгаа багаж config хэзээ ч өөрчлөгдөхгүй.

---

## 🤖 Terminal / CLI agents

### Claude Code (Anthropic-тай нийцтэй)

Claude Code болон Claude Agent SDK багажууд нь Anthropic-тай нийцтэй `/v1/messages` endpoint-оор холбогдоно.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL`-д `/v1` бүү оруул — энэ нь `/v1/v1/messages` болж бүтэлгүйтнэ. Tool calls болон streaming end-to-end ажилладаг, OpenAI-тай нийцтэй загварт чиглүүлсэн ч гэсэн.

### Codex CLI (Responses API)

Codex нь OpenAI Responses API (`/v1/responses`)-аар холбогддог; Chat Completions зам нь Codex-аас 2026 оны 2-р сард хасагдсан.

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

Upstream Gemini CLI нь гадаад OpenAI-тай нийцтэй endpoint-ийг сул дэмждэг; OpenAI-тай нийцтэй wrapper эсвэл fork хэрэгтэй болно.

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Provider-ийн **OpenAI Compatible** (эсвэл **Custom OpenAI**)-г сонгоод оруул:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Үргэлж **OpenAI Compatible slot**-ыг ашигла — OpenRouter-ийн тусгай entry нь openrouter.ai рүү хатуу кодлогдсон тул бүтэлгүйтнэ. **Cursor** нь үндсэн URL-д `/v1`, хоосон биш түлхүүр талбарыг шаардана. **Kilo Code** нь custom үндсэн URL-ыг загварын жагсаалт руу дамжуулдаггүй (#681) гэсэн мэдэгдэж буй асуудалтай — model ID-г гараар оруул.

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

`model: AUTODETECT` үед Continue нь загварын жагсаалтыг автоматаар татна.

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

Талбарын нэрс Zed-ийн хувилбараас хамаарч өөрчлөгдөж болно — Zed баримтаа шалгана уу.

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

Бүх горим нь нэг түлхүүр дээрх OpenAI-тай нийцтэй HTTP endpoint юм. [`GET /v1/models`](https://pleum.ai/models)-аас уг горимыг дэмждэг загвар сонгоно уу.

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

Энд жагсаагдаагүй ихэнх agent нь ижилхэн ажилладаг — OpenAI-тай нийцтэй үндсэн URL-ийг тохируул:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** гэх мэт.

Anthropic-тай нийцтэй `/v1/messages`-ээр: **claude-code-router** нь мөн `ANTHROPIC_BASE_URL`-аар холбогдоно.

**Model IDs**: `GET /v1/models` эсвэл [загварын хуудас](https://pleum.ai/models)-аас ол. Cline, Continue, OpenCode нар жагсаалтыг автоматаар татна. OpenRouter-ийн форматын ID (`openai/gpt-4.1`) автоматаар хөрвүүлэгдэнэ.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent, gptme нь LiteLLM дээр тулгуурладаг бөгөөд шууд холбогдоно — харин та LiteLLM proxy-оо хадгалж байгаа бол):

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

Энд жагсаагаагүй багажтай PleumRouter-ийг ажиллуулж чадсан уу? PR хүлээж байна — **туршигдсан** config хэсэг (үндсэн URL, түлхүүр env, загварын ID формат, аливаа gotcha)-ийн хамт нэмж оруул.

## License

[MIT](LICENSE)
