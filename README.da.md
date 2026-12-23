<div align="center">

# How to use PleumRouter

**Én API-nøgle til 350+ AI-modeller — OpenAI-kompatibel, faktureret i KRW.**

[Hjemmeside](https://router.pleum.ai) · [Dokumentation](https://router.pleum.ai/docs) · [Modeller](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter er en AI-gateway bygget til det koreanske marked: én nøgle (`plm_…`), én base-URL, 350+ modeller — GPT, Claude, Gemini, DeepSeek, Qwen, Solar og flere. Den taler **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** og **Google Gemini**, så næsten enhver kode-agent, IDE-plugin og SDK forbinder med en lille konfigurationsændring. Tekst, embeddings, billede, tale, musik, video og 3D kører alle gennem den samme nøgle.

**Hvorfor PleumRouter?** I stedet for at jonglere udenlandske kreditkort og USD-fakturaer pr. udbyder fylder du **KRW-kredit op én gang**, og hver model trækker fra samme saldo. Der er intet tillæg på modelpriserne og intet månedligt gebyr; et platformsgebyr opkræves, når du fylder op. Koreanske skattefakturaer (세금계산서) udstedes på anmodning efter virksomhedsverifikation, og PII-maskering kan slås til pr. API-nøgle.

Dette repo samler integrationsopskrifter, der følger den [officielle cookbook](https://router.pleum.ai/docs/cookbook). Senest tjekket mod dokumentationen og det live modelkatalog: 2026-12-22.

> ⚠️ API-værten er `apirouter.pleum.ai`. Hvis du har sat et værktøj op med den gamle base-URL `router.pleum.ai/v1`, så ret den.

## Kom i gang

1. [Tilmeld dig](https://router.pleum.ai/signup) → Dashboard → **API Keys** → udsted en nøgle (starter med `plm_`).
2. Peg dit værktøj på base-URL'en:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Nogle værktøjer læser OPENAI_BASE_URL i stedet — samme værdi, sæt begge.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Røgtest:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Aktuelle gebyrer og tilmeldingsbonusser findes på [prissiden](https://router.pleum.ai/docs/pricing).

## Integrationer

| Kategori | Værktøjer |
|---|---|
| [⚡ Starter med én kommando](#cli) | `pleum` CLI |
| [🤖 Terminal-baserede kode-agenter](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI-agenter](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK'er](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodalt API](#multimodal) | Billeder, TTS, STT, Video, Embeddings |
| [🔌 Alt andet](#more) | OpenRouter-format-ID'er, LiteLLM-proxy, 15+ flere agenter |

---

## <a id="cli"></a>⚡ pleum CLI — den hurtige vej

Den officielle CLI starter din yndlingsagent allerede forbundet til PleumRouter.

```bash
npm install -g pleumrouter        # eller: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser-login (SSH/CI: pleum login --device)
pleum claude                      # også: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminal-chat-REPL
pleum models                      # vis alle modeller med priser
```

Understøttet til auto-start: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` anvender kun sine indstillinger på den pågældende kørsel. Den eneste undtagelse er Antigravity (`agy`): dens `settings.json` ændres under kørslen og gendannes ved afslutning.

---

## <a id="terminal"></a>🤖 Terminal / CLI-agenter

### Claude Code (Anthropic-kompatibel)

Claude Code og Claude Agent SDK-værktøjer forbinder via den Anthropic-kompatible `/v1/messages`-endpoint.

```bash
# ANTHROPIC_BASE_URL er ROOT (uden /v1) — CLI tilføjer /v1/messages selv.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # skal udtrykkeligt være tom

claude --model claude-sonnet-5
```

Hvis du tidligere var logget ind i Claude Code, så kør `/logout` én gang, genstart det og tjek base-URL'en med `/status`.

> ⚠️ Læg **ikke** `/v1` i `ANTHROPIC_BASE_URL` — det bliver `/v1/v1/messages` og fejler. Værktøjskald og streaming fungerer hele vejen, selv når de rutes til OpenAI-kompatible modeller.

### Codex CLI (Responses API)

Codex forbinder via OpenAI Responses API (`/v1/responses`); Chat Completions-stien blev fjernet fra Codex i februar 2026.

```toml
# ~/.codex/config.toml
# model / model_provider er document-root-nøgler (skal ligge over [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex tilføjer /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex understøtter kun Responses API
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
// opencode.json   (eller: /connect → Other)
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

# Kun Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: præfiks model-id med openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Begge bruger Googles native `/v1beta`-format, så base-URL'en er roden uden `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignorerer nøglen, medmindre `~/.gemini/antigravity-cli/settings.json` indeholder `"modelProvider": "gemini"`. `pleum agy` klarer det for dig.

---

## <a id="ide"></a>🖥 IDE / GUI-agenter

### Cline · Roo Code · Kilo Code · Cursor

Vælg **OpenAI Compatible** (eller **Custom OpenAI**) som udbyder og indsæt:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Brug altid **OpenAI Compatible-slot** — den dedikerede OpenRouter-post er hardcodet til openrouter.ai og vil fejle. **Cursor** kræver `/v1` i base-URL'en og et ikke-tomt nøglefelt. **Kilo Code**: hvis modellisten forbliver tom, så indtast model-ID'et manuelt.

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

Med `model: AUTODETECT` henter Continue modellisten automatisk.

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

Feltnavne kan variere mellem Zed-versioner — tjek Zeds dokumentation.

### Claude Desktop · Codex Desktop

**Codex Desktop**: kør `pleum wire codex`. Den skriver en dedikeret nøgle og PleumRouter-udbyderen ind i `~/.codex/config.toml`, og Codex-forbruget faktureres derefter på din PleumRouter-kredit, indtil du kører `pleum unwire codex`.

**Claude Desktop**: slå Developer Mode til (Help → Troubleshooting → Enable Developer Mode), åbn Developer → Configure Third-Party Inference, og indtast:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Fulde vejledninger: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK'er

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
    base_url="https://apirouter.pleum.ai",   # root, uden /v1 — SDK tilføjer /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodalt — billede · lyd · video

Disse endpoints bruger den samme nøgle. Stierne følger OpenAI, hvor der findes en, men de accepterede parametre afhænger af modellen — se [API-referencen](https://router.pleum.ai/docs/api). For at finde andre modeller til hver modalitet, brug [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Billedgenerering
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Tekst-til-tale (returnerer lydbyte; omkostning i X-Cost-Krw-header)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Tale-til-tekst (multipart-upload)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Videogenerering er asynkron: POST returnerer et job_id, derefter poller GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API-overflade

| Endpoint | Protokol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, værktøjer, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Billedgenerering · redigering |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asynkron musik |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynkron video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asynkron 3D |
| `GET /v1/models` | Modellkatalog (offentlig) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Flere agenter

De fleste agenter, der ikke er oplistet her, fungerer på samme måde — sæt den OpenAI-kompatible base-URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** og flere.

Via Anthropic-kompatibel `/v1/messages`: **claude-code-router** forbinder også med `ANTHROPIC_BASE_URL`.

**Model-ID'er**: find dem på `GET /v1/models` eller på [modelsiden](https://router.pleum.ai/models). Continue henter listen automatisk; OpenCode og nogle andre kræver, at modellerne skrives ind i deres konfigurationsfil. OpenRouter-format-ID'er (`openai/gpt-5.5`) konverteres automatisk.

**LiteLLM-proxy** (Aider, OpenHands, Open Interpreter, SWE-agent og gptme er LiteLLM-baserede og forbinder direkte — men hvis du beholder en LiteLLM-proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/-præfiks → OpenAI-kompatibel rute
      api_base: https://apirouter.pleum.ai/v1        # tilføj IKKE /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Bidrag

Har du fået PleumRouter til at virke med et værktøj, der ikke er oplistet her? Velkommen til PR — tilføj et afsnit med et **testet** konfigurationssnip (base-URL, nøgle-miljøvariabel, model-ID-format og eventuelle gotchas).

## Licens

[MIT](LICENSE)
