<div align="center">

# PleumRouter verwenden

**Ein API-Key für 480+ KI-Modelle — OpenAI-kompatibel, abgerechnet in KRW.**

[Website](https://pleum.ai) · [Docs](https://pleum.ai/docs) · [Modelle](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter ist ein KI-Gateway, das für den koreanischen Markt gebaut wurde: ein Key (`plm__…`), eine Base-URL, 480+ Modelle von 65 Anbietern — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE und mehr. Es spricht **OpenAI Chat Completions**, **Anthropic Messages** und **OpenAI Responses**, sodass fast jeder Coding-Agent, jedes IDE-Plugin und jedes SDK mit einer einzeiligen Config-Änderung verbunden wird. Text, Embeddings, Bild, Sprache und Video laufen alle über denselben Key.

**Warum PleumRouter?** Statt pro Anbieter ausländische Kreditkarten und USD-Rechnungen zu verwalten, lädst du **KRW-Guthaben einmal** auf und jedes Modell — OpenAI, Anthropic, Google und 62 weitere — zieht vom selben Kontostand, mit koreanischer Steuerrechnung (세금계산서) verfügbar. Bei der Registrierung erhältst du **₩1,000 Freiguthaben**; deine erste Aufladung schaltet einen **₩5,000 Bonus** frei. PIPA (koreanisches Datenschutzgesetz)-Compliance ist eingebaut.

Dieses Repo sammelt **verifizierte Integrations-Rezepte**. Jedes Snippet unten wurde gegen das Live-Gateway getestet.

## Erste Schritte

1. [Registrieren](https://pleum.ai/signup) → Dashboard → **API Keys** → einen Key ausstellen (beginnt mit `plm_`).
2. Richte dein Tool auf die Base-URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Smoke-Test:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Du erhältst ₩1,000 Freiguthaben bei der Registrierung und einen ₩5,000 Bonus bei der ersten Aufladung.

## Integrationen

| Kategorie | Tools |
|---|---|
| [⚡ Ein-Befehl-Starter](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 Terminal-Coding-Agenten](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE-/GUI-Agenten](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodal-API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 Alles weitere](#-more-agents) | OpenRouter-ID-Format, LiteLLM-Proxy, 15+ weitere Agenten |

---

## ⚡ pleum CLI — the fast path

Die offizielle CLI startet deinen Lieblings-Agenten bereits mit PleumRouter verbunden. Keine Config-Dateien angefasst.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

Unterstützt für Auto-Launch: `claude` · `aider` · `codex` · `goose` · `openhands` (plus Config-Snippets für `opencode` · `crush`). Deine bestehenden Tool-Configs werden nie verändert.

---

## 🤖 Terminal / CLI agents

### Claude Code (Anthropic-kompatibel)

Claude Code und Claude Agent SDK-Tools verbinden sich über den Anthropic-kompatiblen Endpunkt `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ Setze **kein** `/v1` in die `ANTHROPIC_BASE_URL` — daraus wird `/v1/v1/messages` und es schlägt fehl. Tool-Aufrufe und Streaming funktionieren end-to-end, auch wenn zu OpenAI-kompatiblen Modellen geroutet wird.

### Codex CLI (Responses API)

Codex verbindet sich über die OpenAI Responses API (`/v1/responses`); der Chat-Completions-Pfad wurde im Februar 2026 aus Codex entfernt.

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

Das Upstream-Gemini-CLI bietet schwache Unterstützung für externe OpenAI-kompatible Endpunkte; du brauchst eventuell einen OpenAI-kompatiblen Wrapper oder Fork.

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Wähle **OpenAI Compatible** (oder **Custom OpenAI**) als Anbieter und füge ein:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Verwende immer den **OpenAI-Compatible-Slot** — der dedizierte OpenRouter-Eintrag ist auf openrouter.ai gehardet und schlägt fehl. **Cursor** benötigt `/v1` in der Base-URL und ein nicht-leeres Key-Feld. **Kilo Code** hat ein bekanntes Problem (#681), bei dem die Custom-Base-URL nicht an die Modellliste weitergereicht wird — Model-ID manuell eingeben.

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

Mit `model: AUTODETECT` zieht Continue die Modellliste automatisch.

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

Feldnamen können je nach Zed-Version variieren — sieh in den Zed-Docs nach.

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

Alle Modalitäten sind OpenAI-kompatible HTTP-Endpunkte auf demselben Key. Wähle ein Modell, das die Modalität unterstützt, aus [`GET /v1/models`](https://pleum.ai/models).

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

Die meisten hier nicht gelisteten Agenten funktionieren genauso — setze die OpenAI-kompatible Base-URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** und mehr.

Über das Anthropic-kompatible `/v1/messages`: **claude-code-router** verbindet sich ebenfalls mit `ANTHROPIC_BASE_URL`.

**Model-IDs**: Finde sie unter `GET /v1/models` oder auf der [Modelle-Seite](https://pleum.ai/models). Cline, Continue, OpenCode und andere rufen die Liste automatisch ab. OpenRouter-formatierte IDs (`openai/gpt-4.1`) werden automatisch konvertiert.

**LiteLLM-Proxy** (Aider, OpenHands, Open Interpreter, SWE-agent und gptme sind LiteLLM-basiert und verbinden sich direkt — aber falls du einen LiteLLM-Proxy betreibst):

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

PleumRouter mit einem hier nicht gelisteten Tool zum Laufen gebracht? PRs willkommen — füge einen Abschnitt mit einem **getesteten** Config-Snippet hinzu (Base-URL, Key-Env, Modell-ID-Format und eventuelle Gotchas).

## License

[MIT](LICENSE)
