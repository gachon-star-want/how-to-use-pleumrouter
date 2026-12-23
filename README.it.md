<div align="center">

# Come usare PleumRouter

**Una sola API key per 350+ modelli di IA — compatibile con OpenAI, fatturata in KRW.**

[Sito](https://router.pleum.ai) · [Docs](https://router.pleum.ai/docs) · [Modelli](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter è un gateway di IA pensato per il mercato coreano: una sola chiave (`plm_…`), una sola base URL, 350+ modelli — GPT, Claude, Gemini, DeepSeek, Qwen, Solar e altri. Parla **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** e **Google Gemini**, quindi quasi ogni agente di coding, plugin IDE e SDK si collega con una piccola modifica alla configurazione. Testo, embeddings, immagini, voce, musica, video e 3D passano tutti dalla stessa chiave.

**Perché PleumRouter?** Invece di destreggiarti tra carte di credito estere e fatture in USD per ogni provider, ricarichi **credito in KRW una sola volta** e ogni modello attinge dallo stesso saldo. Non c'è alcun ricarico sui prezzi dei modelli né un canone mensile; al momento della ricarica si applica una commissione di piattaforma. Le fatture fiscali coreane (세금계산서) vengono emesse su richiesta dopo la verifica aziendale, e il mascheramento dei dati personali (PII) può essere attivato per ogni API key.

Questo repository raccoglie ricette di integrazione che seguono il [cookbook ufficiale](https://router.pleum.ai/docs/cookbook). Ultima verifica rispetto alla documentazione e al catalogo modelli in produzione: 2026-12-22.

> ⚠️ L'host dell'API è `apirouter.pleum.ai`. Se hai configurato uno strumento con la vecchia base URL `router.pleum.ai/v1`, cambiala.

## Per iniziare

1. [Iscriviti](https://router.pleum.ai/signup) → Dashboard → **API Keys** → emetti una chiave (inizia con `plm_`).
2. Punta il tuo tool alla base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Alcuni strumenti leggono invece OPENAI_BASE_URL — stesso valore, impostali entrambi.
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

Le commissioni attuali e i bonus di iscrizione sono nella [pagina dei prezzi](https://router.pleum.ai/docs/pricing).

## Integrazioni

| Categoria | Strumenti |
|---|---|
| [⚡ Avvio con un solo comando](#cli) | `pleum` CLI |
| [🤖 Agenti di coding da terminale](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agenti IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API multimodale](#multimodal) | Immagini, TTS, STT, Video, Embeddings |
| [🔌 Tutto il resto](#more) | ID in stile OpenRouter, proxy LiteLLM, oltre 15 agenti in più |

---

## <a id="cli"></a>⚡ pleum CLI — la via più rapida

La CLI ufficiale avvia il tuo agente preferito già collegato a PleumRouter.

```bash
npm install -g pleumrouter        # oppure: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # login dal browser (SSH/CI: pleum login --device)
pleum claude                      # anche: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL di chat nel terminale
pleum models                      # elenca tutti i modelli con i prezzi
```

Supportati per l'avvio automatico: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` applica le sue impostazioni solo a quella esecuzione. L'unica eccezione è Antigravity (`agy`): il suo `settings.json` viene modificato durante l'esecuzione e ripristinato all'uscita.

---

## <a id="terminal"></a>🤖 Agent da terminale / CLI

### Claude Code (compatibile con Anthropic)

Claude Code e gli strumenti del Claude Agent SDK si collegano tramite l'endpoint compatibile con Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL è la RADICE (senza /v1) — la CLI aggiunge /v1/messages da sola.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # deve essere esplicitamente vuota

claude --model claude-sonnet-5
```

Se avevi già effettuato l'accesso a Claude Code, esegui `/logout` una volta, riavvialo e controlla la base URL con `/status`.

> ⚠️ **Non** mettere `/v1` in `ANTHROPIC_BASE_URL` — diventa `/v1/v1/messages` e fallisce. Le tool call e lo streaming funzionano end-to-end, anche quando vengono instradati a modelli compatibili con OpenAI.

### Codex CLI (Responses API)

Codex si collega tramite l'OpenAI Responses API (`/v1/responses`); il percorso Chat Completions è stato rimosso da Codex a febbraio 2026.

```toml
# ~/.codex/config.toml
# model / model_provider sono chiavi di root del documento (devono stare sopra la [tabella]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex aggiunge /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex supporta solo la Responses API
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
// opencode.json   (oppure: /connect → Other)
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

# Solo Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: aggiungi il prefisso openai/ all'id del modello
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Entrambi usano il formato nativo `/v1beta` di Google, quindi la base URL è la radice senza `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignora la chiave a meno che `~/.gemini/antigravity-cli/settings.json` non contenga `"modelProvider": "gemini"`. `pleum agy` se ne occupa per te.

---

## <a id="ide"></a>🖥 Agent IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Scegli **OpenAI Compatible** (o **Custom OpenAI**) come provider e incolla:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Usa sempre lo **slot OpenAI Compatible** — la voce dedicata OpenRouter è hardcoded su openrouter.ai e fallirà. **Cursor** richiede `/v1` nella base URL e un campo chiave non vuoto. **Kilo Code**: se l'elenco dei modelli resta vuoto, inserisci manualmente l'ID del modello.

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

Con `model: AUTODETECT` Continue recupera la lista dei modelli automaticamente.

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

I nomi dei campi possono variare a seconda della versione di Zed — consulta la documentazione di Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: esegui `pleum wire codex`. Scrive una chiave dedicata e il provider PleumRouter in `~/.codex/config.toml`, e l'uso di Codex viene poi addebitato sul tuo credito PleumRouter finché non esegui `pleum unwire codex`.

**Claude Desktop**: attiva Developer Mode (Help → Troubleshooting → Enable Developer Mode), apri Developer → Configure Third-Party Inference e inserisci:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Guide complete: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK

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
    base_url="https://apirouter.pleum.ai",   # radice, senza /v1 — l'SDK aggiunge /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodale — immagine · audio · video

Questi endpoint usano la stessa chiave. I percorsi seguono quelli di OpenAI dove esistono, ma i parametri accettati dipendono dal modello — consulta il [riferimento API](https://router.pleum.ai/docs/api). Per trovare altri modelli per ogni modalità, usa [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Generazione immagini
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Da testo a voce (restituisce byte audio; costo nell'header X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Da voce a testo (upload multipart)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# La generazione video è asincrona: POST restituisce un job_id, poi fai polling su GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Superficie dell'API

| Endpoint | Protocollo |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Generazione · modifica di immagini |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Musica asincrona |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Video asincrono |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D asincrono |
| `GET /v1/models` | Catalogo modelli (pubblico) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Altri agent

Gran parte degli agent non elencati qui funziona allo stesso modo — imposta la base URL compatibile con OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** e altri.

Tramite `/v1/messages` compatibile con Anthropic: **claude-code-router** si collega anch'esso con `ANTHROPIC_BASE_URL`.

**ID dei modelli**: li trovi su `GET /v1/models` o nella [pagina dei modelli](https://router.pleum.ai/models). Continue recupera l'elenco automaticamente; OpenCode e alcuni altri richiedono che i modelli siano scritti nel loro file di configurazione. Gli ID in formato OpenRouter (`openai/gpt-5.5`) vengono convertiti automaticamente.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent e gptme sono basati su LiteLLM e si collegano direttamente — ma se mantieni un proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # prefisso openai/ → rotta OpenAI-compat
      api_base: https://apirouter.pleum.ai/v1        # NON aggiungere /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuire

Hai fatto funzionare PleumRouter con uno strumento non elencato qui? Le PR sono benvenute — aggiungi una sezione con uno snippet di config **testato** (base URL, env della chiave, formato dell'ID del modello ed eventuali insidie).

## Licenza

[MIT](LICENSE)
