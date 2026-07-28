<div align="center">

# PleumRouter gebruiken

**Eén API-key voor 480+ AI-modellen — OpenAI-compatibel, gefactureerd in KRW.**

[Website](https://pleum.ai) · [Docs](https://pleum.ai/docs) · [Modellen](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter is een AI-gateway gebouwd voor de Koreaanse markt: één key (`plm_…`), één base URL, 480+ modellen van 65 providers — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE en meer. Hij spreekt **OpenAI Chat Completions**, **Anthropic Messages** en **OpenAI Responses**, dus bijna elke coding-agent, IDE-plug-in en SDK verbindt met een one-line config-wijziging. Tekst, embeddings, beeld, spraak en video lopen allemaal via dezelfde key.

**Waarom PleumRouter?** In plaats van te jongleren met buitenlandse creditcards en USD-facturen per provider, laad je **eenmaal KRW-tegoed op** en elk model — OpenAI, Anthropic, Google en 62 andere — trekt van dezelfde balans, met Koreaanse belastingfacturen (세금계산서) beschikbaar. Bij aanmelding krijg je **₩1.000 gratis tegoed**; je eerste opwaardering ontgrendelt een **bonus van ₩5.000**. Compliance met de Koreaanse PIPA (Koreaanse privacywet) is ingebouwd.

Deze repo verzamelt **geverifieerde integratierecepten**. Elk fragment hieronder is getest tegen de live gateway.

## Aan de slag

1. [Aanmelden](https://pleum.ai/signup) → Dashboard → **API Keys** → geef een key uit (begint met `plm_`).
2. Wijs je tool naar de base URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Sommige agents (OpenCode, Crush) lezen PLEUM_API_KEY — zelfde key, stel beide in.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Smoke-test:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Je krijgt ₩1.000 gratis tegoed bij aanmelding en een bonus van ₩5.000 bij je eerste opwaardering.

## Integraties

| Categorie | Tools |
|---|---|
| [⚡ One-command launcher](#-pleum-cli--de-snelste-route) | `pleum` CLI |
| [🤖 Terminal-coding-agents](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI-agents](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK's](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodale API](#-multimodaal--beeld--audio--video) | Afbeeldingen, TTS, STT, Video, Embeddings |
| [🔌 Verder al het andere](#-meer-agents) | OpenRouter-style ID's, LiteLLM-proxy, 15+ extra agents |

---

## ⚡ pleum CLI — de snelste route

De officiële CLI lanceert je favoriete agent al verbinden met PleumRouter. Geen config-bestanden aangeraakt.

```bash
npm install -g pleumrouter        # of: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser-login, key automatisch uitgegeven en opgeslagen
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat-REPL
pleum models                      # toon alle modellen met prijzen
```

Ondersteund voor auto-launch: `claude` · `aider` · `codex` · `goose` · `openhands` (plus config-fragmenten voor `opencode` · `crush`). Je bestaande tool-configs worden nooit gewijzigd.

---

## 🤖 Terminal / CLI-agents

### Claude Code (Anthropic-compatibel)

Claude Code en de Claude Agent SDK-tools verbinden via het Anthropic-compatibele `/v1/messages`-endpoint.

```bash
# ANTHROPIC_BASE_URL is de ROOT (zonder /v1) — de CLI voegt zelf /v1/messages toe.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# De officiële CLI geeft de voorkeur aan ANTHROPIC_API_KEY; stel beide in voor de zekerheid.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ Zet **geen** `/v1` in `ANTHROPIC_BASE_URL` — het wordt `/v1/v1/messages` en faalt. Tool calls en streaming werken end-to-end, ook wanneer ze gerouteerd worden naar OpenAI-compatibele modellen.

### Codex CLI (Responses API)

Codex verbindt via de OpenAI Responses API (`/v1/responses`); het Chat Completions-pad werd uit Codex verwijderd in februari 2026.

```toml
# ~/.codex/config.toml
# model / model_provider zijn document-root keys (moeten boven de [tabel] staan).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex voegt /responses toe → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex ondersteunt alleen de Responses API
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
// opencode.json   (of: /connect → Other)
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

# Goose / OpenHands: voorvoeg het model-id met openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

Upstream Gemini CLI heeft zwakke ondersteuning voor externe OpenAI-compatibele endpoints; mogelijk heb je een OpenAI-compatibele wrapper of fork nodig.

---

## 🖥 IDE / GUI-agents

### Cline · Roo Code · Kilo Code · Cursor

Kies **OpenAI Compatible** (of **Custom OpenAI**) als provider en plak:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Gebruik altijd het **OpenAI Compatible-slot** — de speciale OpenRouter-ingang is hardcoded naar openrouter.ai en faalt. **Cursor** vereist `/v1` in de base URL en een niet-leeg key-veld. **Kilo Code** heeft een bekend probleem (#681) waarbij de custom base URL niet wordt doorgegeven aan de modellenlijst — voer het model-id handmatig in.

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

Met `model: AUTODETECT` haalt Continue de modellenlijst automatisch op.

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

Veldnamen kunnen per Zed-versie variëren — raadpleeg de Zed-documentatie.

---

## 📦 SDK's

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
    base_url="https://router.pleum.ai",   # root, zonder /v1 — de SDK voegt /v1/messages toe
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # elk PleumRouter-model werkt
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodaal — beeld · audio · video

Alle modaliteiten zijn OpenAI-compatibele HTTP-endpoints onder dezelfde key. Kies een model dat de modaliteit ondersteunt via [`GET /v1/models`](https://pleum.ai/models).

```bash
# Beeldgeneratie
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Tekst-naar-spraak (geeft audiobytes terug; kosten in de X-Cost-Krw-header)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Spraak-naar-tekst (multipart-upload)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Videogeneratie is asynchroon: POST geeft een job_id terug, poll daarna GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API-oppervlak

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Beeldgeneratie |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynchrone video |
| `GET /v1/models` | Modelcatalogus (openbaar) |
| `GET /v1/credits` | Saldo |

---

## 🔌 Meer agents

De meeste hier niet genoemde agents werken hetzelfde — stel de OpenAI-compatibele base URL in:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** en meer.

Via Anthropic-compatibele `/v1/messages`: **claude-code-router** verbindt ook met `ANTHROPIC_BASE_URL`.

**Model-ID's**: vind ze op `GET /v1/models` of op de [modellenpagina](https://pleum.ai/models). Cline, Continue, OpenCode en anderen halen de lijst automatisch op. OpenRouter-formaat ID's (`openai/gpt-4.1`) worden automatisch geconverteerd.

**LiteLLM-proxy** (Aider, OpenHands, Open Interpreter, SWE-agent en gptme zijn LiteLLM-gebaseerd en verbinden direct — maar als je een LiteLLM-proxy houdt):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/-voorvoegsel → OpenAI-compat-route
      api_base: https://router.pleum.ai/v1           # voeg GEEN /chat/completions toe
      api_key: os.environ/PLEUM_API_KEY
```

---

## Bijdragen

Heb je PleumRouter werkend gekregen met een tool die hier niet staat? PR's zijn welkom — voeg een sectie toe met een **getest** config-fragment (base URL, key-env, model-ID-formaat en eventuele gotchas).

## Licentie

[MIT](LICENSE)
