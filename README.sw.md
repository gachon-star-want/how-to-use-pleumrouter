<div align="center">

# Jinsi ya kutumia PleumRouter

**Ufunguo mmoja wa API kwa model 480+ za AI — inoana na OpenAI, inolipwa kwa KRW.**

[Tovuti](https://pleum.ai) · [Nyaraka](https://pleum.ai/docs) · [Model](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter ni lango la AI lililojengwa kwa soko la Korea: ufunguo mmoja (`plm_…`), base URL moja, model 480+ kutoka kwa watoa huduma 65 — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE na zaidi. Huongea **OpenAI Chat Completions**, **Anthropic Messages**, na **OpenAI Responses**, hivyo karibu kila wakala wa kuandika programu, programu-jalizi ya IDE, na SDK huunganishwa kwa mabadiliko ya config ya mstari mmoja tu. Maandishi, embeddings, picha, sauti na video zote zinapitia kwenye ufunguo ule ule.

**Kwa nini PleumRouter?** Badala ya kushughulikia kadi za mkopo za kigeni na ankara za USD kwa kila mtoa huduma, unajaza **kredi ya KRW mara moja** na kila model — OpenAI, Anthropic, Google na 62 nyingine — inachukuliwa kutoka kwa salio lile lile, huku ankara ya kodi ya Korea (세금계산서) ipo. Unapojiandikisha unapata **kredi ya bure ₩1,000**; kuongeza pesa kwa mara ya kwanza kufungua **bonasi ya ₩5,000**. Uzingatiaji wa PIPA (sheria ya faragha ya Korea) umejengwa ndani.

Hifadhi hii inakusanya **mapishi muhimbo ya kuunganishaji yaliyothibitishwa**. Kila kipande hapa chini kimejaribiwa dhidi ya lango halisi.

## Kuanza

1. [Jiandikishe](https://pleum.ai/signup) → Dashibodi → **API Keys** → toa ufunguo (unaanza na `plm_`).
2. Elekeza zana yako kwenye base URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Jaribio la moshi:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Unapata kredi ya bure ₩1,000 unapojiandikisha na bonasi ya ₩5,000 kwa kuongeza pesa mara ya kwanza.

## Uunganishaji

| Kategoria | Zana |
|---|---|
| [⚡ Kizindua amri-moja](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 Wakala wa kuandika programu wa kituo](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 Wakala wa IDE / GUI](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodal API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 Mambo mengine](#-more-agents) | OpenRouter-style IDs, LiteLLM proxy, wakala 15+ zaidi |

---

## ⚡ pleum CLI — the fast path

CLI rasmi huzindua wakala unayempenda tayari ameunganishwa na PleumRouter. Hakuna faili la config la kuguswa.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

Inakiliwa kwa uzinduzi-otomatiki: `claude` · `aider` · `codex` · `goose` · `openhands` (pamoja na vipande vya config vya `opencode` · `crush`). Config za zana zako zilizopo hazibadilishwi kamwe.

---

## 🤖 Terminal / CLI agents

### Claude Code (inoana na Anthropic)

Claude Code na zana za Claude Agent SDK huunganishwa kupitia kituo cha `/v1/messages` kinachofananana na Anthropic.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ Usiweke `/v1` kwenye `ANTHROPIC_BASE_URL` — inakuwa `/v1/v1/messages` na kushindikana. Wito wa zana na uchipukizi hufanya kazi kuanzia mwisho hadi mwisho, hata inapoongozwa kwa model inayofanana na OpenAI.

### Codex CLI (Responses API)

Codex huunganishwa kupitia OpenAI Responses API (`/v1/responses`); njia ya Chat Completions ilitolewa kwenye Codex mnamo Februari 2026.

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

Gemini CLI ya juza ina msaza dhaifu kwa viti vya kawaida vya OpenAI vya nje; huenda ukahitaji kifuniko au tawi kinachofanana na OpenAI.

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Chagua **OpenAI Compatible** (au **Custom OpenAI**) kama mtoa huduma na ubandike:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Daima tumia **nafasi ya OpenAI Compatible** — ingizo maalum la OpenRouter limeandikwa-kazi kwa openrouter.ai na litashindikana. **Cursor** inahitaji `/v1` kwenye base URL na uga wa ufunguo usio mtupu. **Kilo Code** ina tatizo lililojulikana (#681) ambapo base URL maalum hairitwi kwa orodha ya model — wekeza kitambulisho cha model kwa mikono.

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

Ukiwa na `model: AUTODETECT` Continue huvuta orodha ya model kiotomatiki.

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

Majina ya uga yanaweza kutofautiana kulingana na toleo la Zed — angalia nyaraka za Zed.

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

Modali zote ni viti vya HTTP vinavyofanana na OpenAI kwenye ufunguo ule ule. Chagua model inayounga mkono modali hiyo kutoka [`GET /v1/models`](https://pleum.ai/models).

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

Wengi wa wakala wasioorodheshwa hapa hufanya kazi kwa njia ile ile — weka base URL inayofanana na OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** na zaidi.

Kupitia `/v1/messages` inayofanana na Anthropic: **claude-code-router** pia huunganishwa kwa `ANTHROPIC_BASE_URL`.

**Model IDs**: zipate kwenye `GET /v1/models` au kwenye [ukurasa wa model](https://pleum.ai/models). Cline, Continue, OpenCode na wengine huvuta orodha kiotomatiki. Vitambulisho vya muundo-wa-OpenRouter (`openai/gpt-4.1`) hubadilishwa kiotomatiki.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent na gptme vimelingana na LiteLLM na huunganishwa moja kwa moja — lakini ukihifadhi proksi ya LiteLLM):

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

Umeifanya PleumRouter ifanye kazi na zana isiyoorodheshwa hapa? PRs zinakaribishwa — ongeza sehemu na kipande cha config **kilichojaribiwa** (base URL, env ya ufunguo, muundo wa kitambulisho cha model, na changamoto zozote).

## License

[MIT](LICENSE)
