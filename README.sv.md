<div align="center">

# How to use PleumRouter

**En API-nyckel för 350+ AI-modeller — OpenAI-kompatibel, fakturerad i KRW.**

[Webbplats](https://router.pleum.ai) · [Dokumentation](https://router.pleum.ai/docs) · [Modeller](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter är en AI-gateway byggd för den koreanska marknaden: en nyckel (`plm_…`), en bas-URL, 350+ modeller — GPT, Claude, Gemini, DeepSeek, Qwen, Solar och fler. Den talar **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** och **Google Gemini**, så nästan varje kodningsagent, IDE-plugin och SDK ansluter med en liten konfigurationsändring. Text, embeddings, bild, tal, musik, video och 3D körs alla genom samma nyckel.

**Varför PleumRouter?** Istället för att jonglera utländska kreditkort och USD-fakturor per leverantör fyller du på **KRW-kredit en gång** och varje modell drar från samma saldo. Det finns inget påslag på modellpriserna och ingen månadsavgift; en plattformsavgift tas ut när du fyller på. Koreanska skattefakturor (세금계산서) utfärdas på begäran efter företagsverifiering, och PII-maskering kan slås på per API-nyckel.

Det här repot samlar integrationsrecept som följer den [officiella cookbooken](https://router.pleum.ai/docs/cookbook). Senast kontrollerat mot dokumentationen och den live modellkatalogen: 2026-12-22.

> ⚠️ API-värden är `apirouter.pleum.ai`. Om du har konfigurerat ett verktyg med den gamla bas-URL:en `router.pleum.ai/v1`, ändra den.

## Kom igång

1. [Registrera dig](https://router.pleum.ai/signup) → Dashboard → **API Keys** → utfärda en nyckel (börjar med `plm_`).
2. Peka ditt verktyg mot bas-URL:en:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Vissa verktyg läser OPENAI_BASE_URL istället — samma värde, sätt båda.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Röktest:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Aktuella avgifter och registreringsbonusar finns på [prissidan](https://router.pleum.ai/docs/pricing).

## Integrationer

| Kategori | Verktyg |
|---|---|
| [⚡ Startare med ett kommando](#cli) | `pleum` CLI |
| [🤖 Terminalbaserade kodningsagenter](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI-agenter](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK:er](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodalt API](#multimodal) | Bilder, TTS, STT, Video, Embeddings |
| [🔌 Allt annat](#more) | OpenRouter-format-ID:n, LiteLLM-proxy, 15+ fler agenter |

---

## <a id="cli"></a>⚡ pleum CLI — den snabba vägen

Den officiella CLI:n startar din favoritagent redan kopplad till PleumRouter.

```bash
npm install -g pleumrouter        # eller: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # webbläsarinloggning (SSH/CI: pleum login --device)
pleum claude                      # även: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminal-chatt-REPL
pleum models                      # lista alla modeller med priser
```

Stöd för auto-start: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` tillämpar sina inställningar endast på den körningen. Det enda undantaget är Antigravity (`agy`): dess `settings.json` ändras under körningen och återställs vid avslut.

---

## <a id="terminal"></a>🤖 Terminal / CLI-agenter

### Claude Code (Anthropic-kompatibel)

Claude Code och Claude Agent SDK-verktyg ansluter via den Anthropic-kompatibla `/v1/messages`-endpointen.

```bash
# ANTHROPIC_BASE_URL är ROOT (utan /v1) — CLI lägger till /v1/messages själv.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # måste uttryckligen vara tom

claude --model claude-sonnet-5
```

Om du tidigare var inloggad i Claude Code, kör `/logout` en gång, starta om det och kontrollera bas-URL:en med `/status`.

> ⚠️ Lägg **inte** `/v1` i `ANTHROPIC_BASE_URL` — det blir `/v1/v1/messages` och misslyckas. Verktygsanrop och streaming fungerar hela vägen, även när de dirigeras till OpenAI-kompatibla modeller.

### Codex CLI (Responses API)

Codex ansluter via OpenAI Responses API (`/v1/responses`); Chat Completions-sökvägen togs bort från Codex i februari 2026.

```toml
# ~/.codex/config.toml
# model / model_provider är document-root-nycklar (måste ligga ovanför [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex lägger till /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex stöder bara Responses API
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

# Endast Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefixa modell-id med openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Båda använder Googles inbyggda `/v1beta`-format, så bas-URL:en är roten utan `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignorerar nyckeln om inte `~/.gemini/antigravity-cli/settings.json` innehåller `"modelProvider": "gemini"`. `pleum agy` sköter detta åt dig.

---

## <a id="ide"></a>🖥 IDE / GUI-agenter

### Cline · Roo Code · Kilo Code · Cursor

Välj **OpenAI Compatible** (eller **Custom OpenAI**) som leverantör och klistra in:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Använd alltid **OpenAI Compatible-sloten** — den dedikerade OpenRouter-posten är hårdkodad till openrouter.ai och kommer att misslyckas. **Cursor** kräver `/v1` i bas-URL:en och ett icke-tomt nyckelfält. **Kilo Code**: om modellistan förblir tom, ange modell-ID:t manuellt.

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

Med `model: AUTODETECT` hämtar Continue modellistan automatiskt.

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

Fältnamn kan variera mellan Zed-versioner — kolla Zeds dokumentation.

### Claude Desktop · Codex Desktop

**Codex Desktop**: kör `pleum wire codex`. Det skriver en dedikerad nyckel och PleumRouter-leverantören till `~/.codex/config.toml`, och Codex-användningen debiteras sedan din PleumRouter-kredit tills du kör `pleum unwire codex`.

**Claude Desktop**: slå på Developer Mode (Help → Troubleshooting → Enable Developer Mode), öppna Developer → Configure Third-Party Inference och ange:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Fullständiga guider: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK:er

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
    base_url="https://apirouter.pleum.ai",   # root, utan /v1 — SDK lägger till /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodalt — bild · ljud · video

Dessa endpoints använder samma nyckel. Sökvägarna följer OpenAI där en motsvarighet finns, men vilka parametrar som accepteras beror på modellen — se [API-referensen](https://router.pleum.ai/docs/api). För att hitta andra modeller för varje modalitet, använd [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Bildgenerering
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Text-till-tal (returnerar ljudbyte; kostnad i X-Cost-Krw-headern)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Tal-till-text (multipart-uppladdning)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Videogenerering är asynkront: POST returnerar ett job_id, sedan pollar GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API-yta

| Endpoint | Protokoll |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, verktyg, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Bildgenerering · redigering |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asynkron musik |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynkron video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asynkron 3D |
| `GET /v1/models` | Modellkatalog (publik) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Fler agenter

De flesta agenter som inte listas här fungerar på samma sätt — ange den OpenAI-kompatibla bas-URL:en:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** och fler.

Via Anthropic-kompatibla `/v1/messages`: **claude-code-router** ansluter också med `ANTHROPIC_BASE_URL`.

**Modell-ID:n**: hitta dem på `GET /v1/models` eller på [modellsidan](https://router.pleum.ai/models). Continue hämtar listan automatiskt; OpenCode och några andra kräver att modellerna skrivs in i deras konfigurationsfil. OpenRouter-format-ID:n (`openai/gpt-5.5`) konverteras automatiskt.

**LiteLLM-proxy** (Aider, OpenHands, Open Interpreter, SWE-agent och gptme är LiteLLM-baserade och ansluter direkt — men om du behåller en LiteLLM-proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/-prefix → OpenAI-kompatibel rutt
      api_base: https://apirouter.pleum.ai/v1        # lägg INTE till /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Bidra

Har du fått PleumRouter att fungera med ett verktyg som inte listas här? Välkomna PR — lägg till ett avsnitt med ett **testat** konfigurationsavsnitt (bas-URL, nyckel-miljövariabel, modell-ID-format och eventuella gotchas).

## Licens

[MIT](LICENSE)
