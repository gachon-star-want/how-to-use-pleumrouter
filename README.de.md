<div align="center">

# PleumRouter verwenden

**Ein API-Schlüssel für 350+ KI-Modelle — OpenAI-kompatibel, Abrechnung in KRW.**

[Website](https://router.pleum.ai) · [Docs](https://router.pleum.ai/docs) · [Modelle](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter ist ein KI-Gateway für den koreanischen Markt: ein Schlüssel (`plm_…`), eine Base URL, 350+ Modelle — GPT, Claude, Gemini, DeepSeek, Qwen, Solar und mehr. Es spricht **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** und **Google Gemini**, sodass sich fast jeder Coding-Agent, jedes IDE-Plugin und jedes SDK mit einer kleinen Konfigurationsänderung verbindet. Text, Embeddings, Bild, Sprache, Musik, Video und 3D laufen alle über denselben Schlüssel.

**Warum PleumRouter?** Statt pro Anbieter mit ausländischen Kreditkarten und USD-Rechnungen zu jonglieren, laden Sie **einmal KRW-Guthaben** auf, und jedes Modell bedient sich aus demselben Kontostand. Es gibt keinen Aufschlag auf die Modellpreise und keine monatliche Gebühr; beim Aufladen fällt eine Plattformgebühr an. Koreanische Steuerrechnungen (세금계산서) werden auf Anfrage nach der Unternehmensverifizierung ausgestellt, und die PII-Maskierung kann pro API-Schlüssel aktiviert werden.

Dieses Repo sammelt Integrationsrezepte, die dem [offiziellen Cookbook](https://router.pleum.ai/docs/cookbook) folgen. Zuletzt mit der Dokumentation und dem Live-Modellkatalog abgeglichen: 2026-12-22.

> ⚠️ Der API-Host ist `apirouter.pleum.ai`. Wenn Sie ein Tool mit der alten Base URL `router.pleum.ai/v1` eingerichtet haben, ändern Sie sie.

## Erste Schritte

1. [Registrieren](https://router.pleum.ai/signup) → Dashboard → **API Keys** → einen Key ausstellen (beginnt mit `plm_`).
2. Richte dein Tool auf die Base-URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Manche Tools lesen stattdessen OPENAI_BASE_URL — gleicher Wert, beide setzen.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Smoke-Test:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Die aktuellen Gebühren und Anmeldeboni finden Sie auf der [Preisseite](https://router.pleum.ai/docs/pricing).

## Integrationen

| Kategorie | Tools |
|---|---|
| [⚡ Ein-Befehl-Launcher](#cli) | `pleum` CLI |
| [🤖 Terminal-Coding-Agenten](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE-/GUI-Agenten](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDKs](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodale API](#multimodal) | Bilder, TTS, STT, Video, Embeddings |
| [🔌 Alles Weitere](#more) | IDs im OpenRouter-Stil, LiteLLM-Proxy, 15+ weitere Agenten |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

Die offizielle CLI startet Ihren Lieblingsagenten bereits fertig mit PleumRouter verbunden.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # Login im Browser (SSH/CI: pleum login --device)
pleum claude                      # auch: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # Chat-REPL im Terminal
pleum models                      # list all models with pricing
```

Für den Auto-Start unterstützt: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` wendet seine Einstellungen nur auf diesen Lauf an. Die einzige Ausnahme ist Antigravity (`agy`): Dessen `settings.json` wird während des Laufs geändert und beim Beenden wiederhergestellt.

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (Anthropic-kompatibel)

Claude Code und Claude Agent SDK-Tools verbinden sich über den Anthropic-kompatiblen Endpunkt `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # muss explizit leer sein

claude --model claude-sonnet-5
```

Falls Sie zuvor in Claude Code angemeldet waren, führen Sie einmal `/logout` aus, starten Sie es neu und prüfen Sie die Base URL mit `/status`.

> ⚠️ Setze **kein** `/v1` in die `ANTHROPIC_BASE_URL` — daraus wird `/v1/v1/messages` und es schlägt fehl. Tool-Aufrufe und Streaming funktionieren end-to-end, auch wenn zu OpenAI-kompatiblen Modellen geroutet wird.

### Codex CLI (Responses API)

Codex verbindet sich über die OpenAI Responses API (`/v1/responses`); der Chat-Completions-Pfad wurde im Februar 2026 aus Codex entfernt.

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

# Nur Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Beide nutzen Googles natives `/v1beta`-Format, daher ist die Base URL das Stammverzeichnis ohne `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignoriert den Schlüssel, sofern `~/.gemini/antigravity-cli/settings.json` nicht `"modelProvider": "gemini"` enthält. `pleum agy` erledigt das für Sie.

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Wähle **OpenAI Compatible** (oder **Custom OpenAI**) als Anbieter und füge ein:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Verwenden Sie immer den **OpenAI-Compatible-Slot** — der dedizierte OpenRouter-Eintrag ist fest auf openrouter.ai verdrahtet und schlägt fehl. **Cursor** verlangt `/v1` in der Base URL und ein nicht leeres Schlüsselfeld. **Kilo Code**: Bleibt die Modellliste leer, geben Sie die Modell-ID manuell ein.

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

Mit `model: AUTODETECT` zieht Continue die Modellliste automatisch.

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

Feldnamen können je nach Zed-Version variieren — sieh in den Zed-Docs nach.

### Claude Desktop · Codex Desktop

**Codex Desktop**: Führen Sie `pleum wire codex` aus. Dabei werden ein eigener Schlüssel und der PleumRouter-Provider in `~/.codex/config.toml` geschrieben, und die Codex-Nutzung wird dann von Ihrem PleumRouter-Guthaben abgerechnet, bis Sie `pleum unwire codex` ausführen.

**Claude Desktop**: Aktivieren Sie Developer Mode (Help → Troubleshooting → Enable Developer Mode), öffnen Sie Developer → Configure Third-Party Inference und geben Sie Folgendes ein:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Vollständige Anleitungen: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # Root, ohne /v1 — das SDK hängt /v1/messages an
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

Diese Endpunkte verwenden denselben Schlüssel. Die Pfade folgen OpenAI, wo es eine Entsprechung gibt, aber die akzeptierten Parameter hängen vom Modell ab — siehe die [API-Referenz](https://router.pleum.ai/docs/api). Um weitere Modelle für jede Modalität zu finden, verwenden Sie [`GET /v1/models`](https://router.pleum.ai/models).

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
| `POST /v1/images/generations` · `POST /v1/images/edits` | Bildgenerierung · -bearbeitung |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asynchrone Musik |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asynchrones 3D |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

Die meisten hier nicht gelisteten Agenten funktionieren genauso — setze die OpenAI-kompatible Base-URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** und mehr.

Über das Anthropic-kompatible `/v1/messages`: **claude-code-router** verbindet sich ebenfalls mit `ANTHROPIC_BASE_URL`.

**Modell-IDs**: Sie finden sie unter `GET /v1/models` oder auf der [Modellseite](https://router.pleum.ai/models). Continue ruft die Liste automatisch ab; bei OpenCode und einigen anderen müssen die Modelle in die Konfigurationsdatei eingetragen werden. IDs im OpenRouter-Format (`openai/gpt-5.5`) werden automatisch konvertiert.

**LiteLLM-Proxy** (Aider, OpenHands, Open Interpreter, SWE-agent und gptme sind LiteLLM-basiert und verbinden sich direkt — aber falls du einen LiteLLM-Proxy betreibst):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions NICHT anhängen
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

PleumRouter mit einem hier nicht gelisteten Tool zum Laufen gebracht? PRs willkommen — füge einen Abschnitt mit einem **getesteten** Config-Snippet hinzu (Base-URL, Key-Env, Modell-ID-Format und eventuelle Gotchas).

## License

[MIT](LICENSE)
