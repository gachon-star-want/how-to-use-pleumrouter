<div align="center">

# How to use PleumRouter

**Én API-nøkkel for 350+ AI-modeller — OpenAI-kompatibel, fakturert i KRW.**

[Nettside](https://router.pleum.ai) · [Dokumentasjon](https://router.pleum.ai/docs) · [Modeller](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter er en AI-gateway bygget for det koreanske markedet: én nøkkel (`plm_…`), én base-URL, 350+ modeller — GPT, Claude, Gemini, DeepSeek, Qwen, Solar og flere. Den snakker **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** og **Google Gemini**, så nesten alle kodeagenter, IDE-plugins og SDK-er kobler seg til med en liten konfigurasjonsendring. Tekst, embeddings, bilde, tale, musikk, video og 3D kjører alle gjennom samme nøkkel.

**Hvorfor PleumRouter?** I stedet for å jonglere utenlandske kredittkort og USD-fakturaer per leverandør, fyller du på **KRW-kreditt én gang**, og hver modell trekker fra samme saldo. Det er ikke noe påslag på modellprisene og ingen månedsavgift; en plattformavgift påløper når du fyller på. Koreanske skattefakturaer (세금계산서) utstedes på forespørsel etter bedriftsverifisering, og PII-maskering kan slås på per API-nøkkel.

Dette repoet samler integrasjonsoppskrifter som følger den [offisielle cookbooken](https://router.pleum.ai/docs/cookbook). Sist kontrollert mot dokumentasjonen og den live modellkatalogen: 2026-12-22.

> ⚠️ API-verten er `apirouter.pleum.ai`. Hvis du har satt opp et verktøy med den gamle base-URL-en `router.pleum.ai/v1`, må du endre den.

## Kom i gang

1. [Registrer deg](https://router.pleum.ai/signup) → Dashboard → **API Keys** → utsted en nøkkel (starter med `plm_`).
2. Pek verktøyet ditt mot base-URL-en:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Noen verktøy leser OPENAI_BASE_URL i stedet — samme verdi, sett begge.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Røyktest:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Gjeldende avgifter og registreringsbonuser finnes på [prissiden](https://router.pleum.ai/docs/pricing).

## Integrasjoner

| Kategori | Verktøy |
|---|---|
| [⚡ Starter med én kommando](#cli) | `pleum` CLI |
| [🤖 Terminalbaserte kodeagenter](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI-agenter](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK-er](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodalt API](#multimodal) | Bilder, TTS, STT, Video, Embeddings |
| [🔌 Alt annet](#more) | OpenRouter-format-ID-er, LiteLLM-proxy, 15+ flere agenter |

---

## <a id="cli"></a>⚡ pleum CLI — den hurtige veien

Den offisielle CLI-en starter favorittagenten din allerede koblet til PleumRouter.

```bash
npm install -g pleumrouter        # eller: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # nettleserinnlogging (SSH/CI: pleum login --device)
pleum claude                      # også: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminal-chat-REPL
pleum models                      # vis alle modeller med priser
```

Støttet for auto-start: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` bruker innstillingene sine bare på den ene kjøringen. Det eneste unntaket er Antigravity (`agy`): `settings.json`-filen endres under kjøringen og gjenopprettes ved avslutning.

---

## <a id="terminal"></a>🤖 Terminal / CLI-agenter

### Claude Code (Anthropic-kompatibel)

Claude Code og Claude Agent SDK-verktøy kobler til via den Anthropic-kompatible `/v1/messages`-endepunktet.

```bash
# ANTHROPIC_BASE_URL er ROOT (uten /v1) — CLI-en legger til /v1/messages selv.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # må eksplisitt være tom

claude --model claude-sonnet-5
```

Hvis du var logget inn i Claude Code fra før, kjør `/logout` én gang, start det på nytt og sjekk base-URL-en med `/status`.

> ⚠️ Legg **ikke** `/v1` i `ANTHROPIC_BASE_URL` — det blir `/v1/v1/messages` og feiler. Verktøykall og streaming fungerer ende-til-ende, selv når de rutes til OpenAI-kompatible modeller.

### Codex CLI (Responses API)

Codex kobler til via OpenAI Responses API (`/v1/responses`); Chat Completions-stien ble fjernet fra Codex i februar 2026.

```toml
# ~/.codex/config.toml
# model / model_provider er document-root-nøkler (må ligge over [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex legger til /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex støtter kun Responses API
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

# Goose / OpenHands: prefiks modell-id med openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Begge bruker Googles native `/v1beta`-format, så base-URL-en er roten uten `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignorerer nøkkelen med mindre `~/.gemini/antigravity-cli/settings.json` inneholder `"modelProvider": "gemini"`. `pleum agy` ordner dette for deg.

---

## <a id="ide"></a>🖥 IDE / GUI-agenter

### Cline · Roo Code · Kilo Code · Cursor

Velg **OpenAI Compatible** (eller **Custom OpenAI**) som leverandør og lim inn:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Bruk alltid **OpenAI Compatible-slot** — den dedikerte OpenRouter-posten er hardkodet til openrouter.ai og vil feile. **Cursor** krever `/v1` i base-URL-en og et ikke-tomt nøkkelfelt. **Kilo Code**: hvis modellisten forblir tom, oppgi modell-ID-en manuelt.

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

Feltnavn kan variere mellom Zed-versjoner — sjekk Zeds dokumentasjon.

### Claude Desktop · Codex Desktop

**Codex Desktop**: kjør `pleum wire codex`. Den skriver en dedikert nøkkel og PleumRouter-leverandøren til `~/.codex/config.toml`, og Codex-bruken belastes deretter PleumRouter-kreditten din til du kjører `pleum unwire codex`.

**Claude Desktop**: slå på Developer Mode (Help → Troubleshooting → Enable Developer Mode), åpne Developer → Configure Third-Party Inference, og skriv inn:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Fullstendige veiledninger: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK-er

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
    base_url="https://apirouter.pleum.ai",   # root, uten /v1 — SDK-en legger til /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodalt — bilde · lyd · video

Disse endepunktene bruker samme nøkkel. Stiene følger OpenAI der det finnes en, men hvilke parametere som godtas avhenger av modellen — se [API-referansen](https://router.pleum.ai/docs/api). For å finne andre modeller for hver modalitet, bruk [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Bildegenerering
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Tekst-til-tale (returnerer lydbyte; kostnad i X-Cost-Krw-header)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Tale-til-tekst (multipart-opplasting)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Videogenerering er asynkron: POST returnerer en job_id, deretter poller GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API-overflate

| Endepunkt | Protokoll |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, verktøy, visjon) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Bildegenerering · redigering |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asynkron musikk |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynkron video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asynkron 3D |
| `GET /v1/models` | Modellkatalog (offentlig) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Flere agenter

De fleste agenter som ikke er listet her, fungerer på samme måte — sett den OpenAI-kompatible base-URL-en:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** og flere.

Via Anthropic-kompatibel `/v1/messages`: **claude-code-router** kobler også til med `ANTHROPIC_BASE_URL`.

**Modell-ID-er**: finn dem på `GET /v1/models` eller på [modellsiden](https://router.pleum.ai/models). Continue henter listen automatisk; OpenCode og noen andre krever at modellene skrives inn i konfigurasjonsfilen deres. OpenRouter-format-ID-er (`openai/gpt-5.5`) konverteres automatisk.

**LiteLLM-proxy** (Aider, OpenHands, Open Interpreter, SWE-agent og gptme er LiteLLM-baserte og kobler til direkte — men hvis du beholder en LiteLLM-proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/-prefiks → OpenAI-kompatibel rute
      api_base: https://apirouter.pleum.ai/v1        # IKKE legg til /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Bidra

Får du PleumRouter til å virke med et verktøy som ikke er listet her? Velkommen til PR — legg til en seksjon med et **testet** konfigurasjonssnutte (base-URL, nøkkel-miljøvariabel, modell-ID-format og eventuelle gotchas).

## Lisens

[MIT](LICENSE)
