<div align="center">

# Paano gamitin ang PleumRouter

**Isang API key para sa 350+ AI model — OpenAI-compatible, sinisingil sa KRW.**

[Website](https://router.pleum.ai) · [Docs](https://router.pleum.ai/docs) · [Models](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

Ang PleumRouter ay isang AI gateway na ginawa para sa merkado ng Korea: isang key (`plm_…`), isang base URL, 350+ model — GPT, Claude, Gemini, DeepSeek, Qwen, Solar at iba pa. Sinusuportahan nito ang **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, at **Google Gemini**, kaya halos lahat ng coding agent, IDE plugin, at SDK ay kumokonekta sa kaunting pagbabago ng config. Ang text, embeddings, larawan, pananalita, musika, video at 3D ay lahat dumadaan sa iisang key.

**Bakit PleumRouter?** Sa halip na pagsabay-sabayin ang mga dayuhang credit card at USD invoice sa bawat provider, mag-top up ka ng **KRW credit nang isang beses** at sa iisang balanse kumukuha ang bawat model. Walang patong sa presyo ng model at walang buwanang bayad; may platform fee kapag nag-top up ka. Ang mga Korean tax invoice (세금계산서) ay ibinibigay kapag hiniling pagkatapos ng beripikasyon ng negosyo, at maaaring i-on ang PII masking kada API key.

Tinitipon ng repo na ito ang mga integration recipe na sumusunod sa [opisyal na cookbook](https://router.pleum.ai/docs/cookbook). Huling sinuri laban sa docs at sa live na model catalog: 2026-12-22.

> ⚠️ Ang API host ay `apirouter.pleum.ai`. Kung nag-set up ka ng tool gamit ang lumang base URL na `router.pleum.ai/v1`, palitan ito.

## Pagsisimula

1. [Mag-sign up](https://router.pleum.ai/signup) → Dashboard → **API Keys** → mag-issue ng key (nagsisimula sa `plm_`).
2. Ituro ang tool mo sa base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# May ilang tool na OPENAI_BASE_URL ang binabasa — parehong value, itakda pareho.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Smoke test:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Ang kasalukuyang mga bayarin at signup bonus ay nasa [pahina ng presyo](https://router.pleum.ai/docs/pricing).

## Mga Integration

| Kategorya | Mga Tool |
|---|---|
| [⚡ One-command launcher](#cli) | `pleum` CLI |
| [🤖 Mga coding agent sa terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Mga IDE / GUI agent](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 Mga SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodal API](#multimodal) | Larawan, TTS, STT, Video, Embeddings |
| [🔌 Lahat ng iba pa](#more) | Mga ID na istilong OpenRouter, LiteLLM proxy, 15+ pang agent |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

Inilulunsad ng opisyal na CLI ang paborito mong agent na nakakabit na sa PleumRouter.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # login sa browser (SSH/CI: pleum login --device)
pleum claude                      # pati: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminal chat REPL
pleum models                      # list all models with pricing
```

Sinusuportahan sa auto-launch: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

Inilalapat ng `pleum launch` ang mga setting nito sa takbong iyon lamang. Ang tanging eksepsiyon ay ang Antigravity (`agy`): binabago ang `settings.json` nito habang tumatakbo at ibinabalik paglabas.

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (Anthropic-compatible)

Konektado ang Claude Code at Claude Agent SDK tools sa pamamagitan ng Anthropic-compatible na endpoint na `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # dapat tahasang walang laman

claude --model claude-sonnet-5
```

Kung naka-sign in ka na dati sa Claude Code, patakbuhin ang `/logout` nang isang beses, i-restart ito, at suriin ang base URL gamit ang `/status`.

> ⚠️ Huwag ilagay ang `/v1` sa `ANTHROPIC_BASE_URL` — magiging `/v1/v1/messages` ito at mabibigo. Gumagana ang Tool calls at streaming nang end-to-end, kahit na i-route sa OpenAI-compatible model.

### Codex CLI (Responses API)

Konektado ang Codex sa pamamagitan ng OpenAI Responses API (`/v1/responses`); tinanggal ang Chat Completions path mula sa Codex noong Pebrero 2026.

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

# para sa Goose lang
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Parehong gumagamit ang mga ito ng native na `/v1beta` format ng Google, kaya ang base URL ay ang root na walang `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Binabalewala ng Antigravity ang key maliban kung may `"modelProvider": "gemini"` ang `~/.gemini/antigravity-cli/settings.json`. Inaasikaso ito ng `pleum agy` para sa iyo.

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Piliin ang **OpenAI Compatible** (o **Custom OpenAI**) bilang provider at i-paste:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Laging gamitin ang **OpenAI Compatible slot** — naka-hardcode sa openrouter.ai ang nakalaang OpenRouter entry at papalya ito. Kailangan ng **Cursor** ang `/v1` sa base URL at key field na may laman. **Kilo Code**: kung nananatiling walang laman ang listahan ng model, ilagay nang mano-mano ang model ID.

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

Sa `model: AUTODETECT` awtomatikong hinahatak ng Continue ang listahan ng model.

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

Maaaring mag-iba ang pangalan ng field bawat bersyon ng Zed — tingnan ang docs ng Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: patakbuhin ang `pleum wire codex`. Isinusulat nito ang isang nakalaang key at ang PleumRouter provider sa `~/.codex/config.toml`, at pagkatapos ay sinisingil ang paggamit ng Codex sa iyong PleumRouter credit hanggang patakbuhin mo ang `pleum unwire codex`.

**Claude Desktop**: i-on ang Developer Mode (Help → Troubleshooting → Enable Developer Mode), buksan ang Developer → Configure Third-Party Inference, at ilagay ang:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Buong gabay: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # root, walang /v1 — idinadagdag ng SDK ang /v1/messages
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

Iisang key ang gamit ng mga endpoint na ito. Sumusunod sa OpenAI ang mga path kung mayroon nito, pero nakadepende sa model ang mga tinatanggap na parameter — tingnan ang [API reference](https://router.pleum.ai/docs/api). Para makahanap ng ibang model sa bawat modality, gamitin ang [`GET /v1/models`](https://router.pleum.ai/models).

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
| `POST /v1/images/generations` · `POST /v1/images/edits` | Paggawa · pag-edit ng larawan |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Async na musika |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Async na 3D |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

Karamihan ng agent na hindi nakalista dito ay gumagana ng pareho — itakda ang OpenAI-compatible base URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** at iba pa.

Sa pamamagitan ng Anthropic-compatible na `/v1/messages`: **claude-code-router** ay konektado rin gamit ang `ANTHROPIC_BASE_URL`.

**Mga model ID**: hanapin sa `GET /v1/models` o sa [pahina ng mga model](https://router.pleum.ai/models). Awtomatikong kinukuha ng Continue ang listahan; kailangan ng OpenCode at ilang iba pa na nakasulat ang mga model sa kanilang config file. Awtomatikong kino-convert ang mga ID na nasa OpenRouter format (`openai/gpt-5.5`).

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent at gptme ay LiteLLM-based at direktang konektado — ngunit kung pinapanatili mo ang LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # HUWAG idagdag ang /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

Nagawa mong gumana ang PleumRouter sa tool na hindi nakalista dito? Welcome ang PR — magdagdag ng section na may **tested** na config snippet (base URL, key env, model ID format, at anumang gotcha).

## License

[MIT](LICENSE)
