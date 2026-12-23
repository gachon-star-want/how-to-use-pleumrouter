<div align="center">

# PleumRouter gebruiken

**Eén API-sleutel voor 350+ AI-modellen — OpenAI-compatibel, gefactureerd in KRW.**

[Website](https://router.pleum.ai) · [Docs](https://router.pleum.ai/docs) · [Modellen](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter is een AI-gateway gebouwd voor de Koreaanse markt: één sleutel (`plm_…`), één base URL, 350+ modellen — GPT, Claude, Gemini, DeepSeek, Qwen, Solar en meer. Het spreekt **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** en **Google Gemini**, zodat bijna elke coding-agent, IDE-plugin en SDK verbinding maakt met een kleine configuratiewijziging. Tekst, embeddings, beeld, spraak, muziek, video en 3D lopen allemaal via dezelfde sleutel.

**Waarom PleumRouter?** In plaats van per provider te goochelen met buitenlandse creditcards en USD-facturen, waardeer je **één keer KRW-tegoed** op en elk model put uit hetzelfde saldo. Er is geen opslag op de modelprijzen en geen maandbedrag; bij het opwaarderen geldt een platformvergoeding. Koreaanse belastingfacturen (세금계산서) worden op verzoek uitgereikt na bedrijfsverificatie, en PII-maskering kan per API-sleutel worden ingeschakeld.

Deze repo verzamelt integratierecepten die het [officiële cookbook](https://router.pleum.ai/docs/cookbook) volgen. Laatst gecontroleerd aan de hand van de documentatie en de live modelcatalogus: 2026-12-22.

> ⚠️ De API-host is `apirouter.pleum.ai`. Heb je een tool ingesteld met de oude base URL `router.pleum.ai/v1`, pas die dan aan.

## Aan de slag

1. [Aanmelden](https://router.pleum.ai/signup) → Dashboard → **API Keys** → geef een key uit (begint met `plm_`).
2. Wijs je tool naar de base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Sommige tools lezen in plaats daarvan OPENAI_BASE_URL — zelfde waarde, stel beide in.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Smoke-test:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

De actuele vergoedingen en aanmeldbonussen staan op de [prijzenpagina](https://router.pleum.ai/docs/pricing).

## Integraties

| Categorie | Tools |
|---|---|
| [⚡ Launcher met één commando](#cli) | `pleum` CLI |
| [🤖 Coding-agents in de terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE-/GUI-agents](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK's](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodale API](#multimodal) | Afbeeldingen, TTS, STT, Video, Embeddings |
| [🔌 Al het overige](#more) | ID's in OpenRouter-stijl, LiteLLM-proxy, 15+ extra agents |

---

## <a id="cli"></a>⚡ pleum CLI — de snelste route

De officiële CLI start je favoriete agent al verbonden met PleumRouter.

```bash
npm install -g pleumrouter        # of: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # inloggen via de browser (SSH/CI: pleum login --device)
pleum claude                      # ook: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # chat-REPL in de terminal
pleum models                      # toon alle modellen met prijzen
```

Ondersteund voor automatisch starten: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` past de instellingen alleen op die ene run toe. De enige uitzondering is Antigravity (`agy`): de `settings.json` daarvan wordt tijdens de run gewijzigd en bij afsluiten hersteld.

---

## <a id="terminal"></a>🤖 Terminal / CLI-agents

### Claude Code (Anthropic-compatibel)

Claude Code en de Claude Agent SDK-tools verbinden via het Anthropic-compatibele `/v1/messages`-endpoint.

```bash
# ANTHROPIC_BASE_URL is de ROOT (zonder /v1) — de CLI voegt zelf /v1/messages toe.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # moet expliciet leeg zijn

claude --model claude-sonnet-5
```

Was je eerder al ingelogd bij Claude Code, voer dan één keer `/logout` uit, start het opnieuw en controleer de base URL met `/status`.

> ⚠️ Zet **geen** `/v1` in `ANTHROPIC_BASE_URL` — het wordt `/v1/v1/messages` en faalt. Tool calls en streaming werken end-to-end, ook wanneer ze gerouteerd worden naar OpenAI-compatibele modellen.

### Codex CLI (Responses API)

Codex verbindt via de OpenAI Responses API (`/v1/responses`); het Chat Completions-pad werd uit Codex verwijderd in februari 2026.

```toml
# ~/.codex/config.toml
# model / model_provider zijn document-root keys (moeten boven de [tabel] staan).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex voegt /responses toe → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex ondersteunt alleen de Responses API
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
// opencode.json   (of: /connect → Other)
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

# Alleen Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: voorvoeg het model-id met openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Beide gebruiken het native `/v1beta`-formaat van Google, dus de base URL is de root zonder `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity negeert de sleutel tenzij `~/.gemini/antigravity-cli/settings.json` `"modelProvider": "gemini"` bevat. `pleum agy` regelt dit voor je.

---

## <a id="ide"></a>🖥 IDE / GUI-agents

### Cline · Roo Code · Kilo Code · Cursor

Kies **OpenAI Compatible** (of **Custom OpenAI**) als provider en plak:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Gebruik altijd het **OpenAI Compatible-slot** — de speciale OpenRouter-optie is hardgecodeerd naar openrouter.ai en zal mislukken. **Cursor** vereist `/v1` in de base URL en een niet-leeg sleutelveld. **Kilo Code**: blijft de modellijst leeg, voer dan de model-ID handmatig in.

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

Met `model: AUTODETECT` haalt Continue de modellenlijst automatisch op.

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

Veldnamen kunnen per Zed-versie variëren — raadpleeg de Zed-documentatie.

### Claude Desktop · Codex Desktop

**Codex Desktop**: voer `pleum wire codex` uit. Dit schrijft een aparte sleutel en de PleumRouter-provider naar `~/.codex/config.toml`, waarna het Codex-gebruik van je PleumRouter-tegoed wordt afgeschreven totdat je `pleum unwire codex` uitvoert.

**Claude Desktop**: zet Developer Mode aan (Help → Troubleshooting → Enable Developer Mode), open Developer → Configure Third-Party Inference en voer in:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Volledige handleidingen: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK's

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
    base_url="https://apirouter.pleum.ai",   # root, zonder /v1 — de SDK voegt /v1/messages toe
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

## <a id="multimodal"></a>🎨 Multimodaal — beeld · audio · video

Deze endpoints gebruiken dezelfde sleutel. De paden volgen die van OpenAI waar die bestaan, maar de geaccepteerde parameters hangen af van het model — zie de [API-referentie](https://router.pleum.ai/docs/api). Gebruik [`GET /v1/models`](https://router.pleum.ai/models) om andere modellen voor elke modaliteit te vinden.

```bash
# Beeldgeneratie
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Tekst-naar-spraak (geeft audiobytes terug; kosten in de X-Cost-Krw-header)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Spraak-naar-tekst (multipart-upload)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Videogeneratie is asynchroon: POST geeft een job_id terug, poll daarna GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API-oppervlak

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Afbeeldingen genereren · bewerken |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asynchrone muziek |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynchrone video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asynchrone 3D |
| `GET /v1/models` | Modelcatalogus (openbaar) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Meer agents

De meeste hier niet genoemde agents werken hetzelfde — stel de OpenAI-compatibele base URL in:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** en meer.

Via Anthropic-compatibele `/v1/messages`: **claude-code-router** verbindt ook met `ANTHROPIC_BASE_URL`.

**Model-ID's**: je vindt ze via `GET /v1/models` of op de [modellenpagina](https://router.pleum.ai/models). Continue haalt de lijst automatisch op; bij OpenCode en enkele andere moeten de modellen in het configuratiebestand worden gezet. ID's in OpenRouter-formaat (`openai/gpt-5.5`) worden automatisch omgezet.

**LiteLLM-proxy** (Aider, OpenHands, Open Interpreter, SWE-agent en gptme zijn LiteLLM-gebaseerd en verbinden direct — maar als je een LiteLLM-proxy houdt):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/-voorvoegsel → OpenAI-compat-route
      api_base: https://apirouter.pleum.ai/v1        # voeg /chat/completions NIET toe
      api_key: os.environ/PLEUM_API_KEY
```

---

## Bijdragen

Heb je PleumRouter werkend gekregen met een tool die hier niet staat? PR's zijn welkom — voeg een sectie toe met een **getest** config-fragment (base URL, key-env, model-ID-formaat en eventuele gotchas).

## Licentie

[MIT](LICENSE)
