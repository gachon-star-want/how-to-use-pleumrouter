<div align="center">

# Com utilitzar PleumRouter

**Una sola clau API per a 480+ models d'IA — compatible amb OpenAI, facturat en KRW.**

[Web](https://pleum.ai) · [Docs](https://pleum.ai/docs) · [Models](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter és una passarel·la d'IA construïda per al mercat coreà: una sola clau (`plm_…`), una sola URL base, 480+ models de 65 proveïdors — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE i més. Parla **OpenAI Chat Completions**, **Anthropic Messages** i **OpenAI Responses**, de manera que gairebé qualsevol agent de codi, plugin d'IDE i SDK es connecta canviant una sola línia de configuració. Text, embeddings, imatge, veu i vídeo passen tots per la mateixa clau.

**Per què PleumRouter?** En comptes de barallar-te amb targetes de crèdit estrangeres i factures en USD per proveïdor, recarregues **crèdit en KRW una sola vegada** i cada model — OpenAI, Anthropic, Google i 62 més — consumeix del mateix saldo, amb factures fiscals coreanes (세금계산서) disponibles. En registrar-te reps **₩1.000 de crèdit gratuït**; la teva primera recàrrega desbloqueja un **bonus de ₩5.000**. El compliment de la normativa coreana PIPA (llei de privadesa de Corea) és integrat.

Aquest repo recull **receptes d'integració verificades**. Cada fragment a sota està provat contra la passarel·la en producció.

## Per començar

1. [Registra't](https://pleum.ai/signup) → Tauler → **API Keys** → emet una clau (comença amb `plm_`).
2. Apunta la teva eina a l'URL base:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Alguns agents (OpenCode, Crush) llegeixen PLEUM_API_KEY — mateixa clau, defineix ambdós.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Prova de fum:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Reps ₩1.000 de crèdit gratuït en registrar-te i un bonus de ₩5.000 a la primera recàrrega.

## Integracions

| Categoria | Eines |
|---|---|
| [⚡ Llançador d'un sol comandament](#-pleum-cli--el-camí-ràpid) | `pleum` CLI |
| [🤖 Agents de codi al terminal](#-agents-de-terminal--cli) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 Agents IDE / GUI](#-agents-ide--gui) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 API multimodal](#-multimodal--imatge--audio--vídeo) | Imatges, TTS, STT, Vídeo, Embeddings |
| [🔌 Tota la resta](#-més-agents) | IDs estil OpenRouter, proxy LiteLLM, més de 15 agents |

---

## ⚡ pleum CLI — el camí ràpid

La CLI oficial llança el teu agent preferit ja connectat a PleumRouter. Sense tocar fitxers de configuració.

```bash
npm install -g pleumrouter        # o: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # inici de sessió al navegador, clau emesa i desada automàticament
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # REPL de xat al terminal
pleum models                      # llista tots els models amb preus
```

Amb suport per a auto-llançament: `claude` · `aider` · `codex` · `goose` · `openhands` (més fragments de configuració per a `opencode` · `crush`). Les teves configuracions existents mai no es modifiquen.

---

## 🤖 Agents de terminal / CLI

### Claude Code (compatible amb Anthropic)

Claude Code i les eines del Claude Agent SDK es connecten via l'endpoint compatible amb Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL és l'ARREL (sense /v1) — la CLI hi afegeix /v1/messages ella mateixa.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# La CLI oficial prefereix ANTHROPIC_API_KEY; defineix ambdós per seguretat.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **No** posis `/v1` a `ANTHROPIC_BASE_URL` — es converteix en `/v1/v1/messages` i falla. Les tool calls i l'streaming funcionen de punta a punta, fins i tot quan s'encaminen a models compatibles amb OpenAI.

### Codex CLI (Responses API)

Codex es connecta via l'OpenAI Responses API (`/v1/responses`); el camí de Chat Completions es va eliminar de Codex al febrer de 2026.

```toml
# ~/.codex/config.toml
# model / model_provider són claus arrel del document (han d'anar per sobre de la [taula]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex hi afegeix /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex només suporta la Responses API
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
// opencode.json   (o: /connect → Other)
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

# Goose / OpenHands: afegeix el prefix openai/ a l'id del model
#   model = openai/gpt-4.1
```

### Gemini CLI

El Gemini CLI upstream té suport feble per a endpoints externs compatibles amb OpenAI; potser necessites un wrapper o un fork compatible amb OpenAI.

---

## 🖥 Agents IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Tria **OpenAI Compatible** (o **Custom OpenAI**) com a proveïdor i enganxa:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Usa sempre la **ranura OpenAI Compatible** — l'entrada dedicada d'OpenRouter està hardcoded a openrouter.ai i fallarà. **Cursor** requereix `/v1` a l'URL base i un camp de clau no buit. **Kilo Code** té un problema conegut (#681) pel qual l'URL base personalitzat no es passa al llistat de models — introdueix l'ID del model manualment.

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

Amb `model: AUTODETECT` Continue obté la llista de models automàticament.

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

Els noms dels camps poden variar segons la versió de Zed — consulta la documentació de Zed.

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
    base_url="https://router.pleum.ai",   # arrel, sense /v1 — l'SDK hi afegeix /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # qualsevol model de PleumRouter funciona
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodal — imatge · àudio · vídeo

Totes les modalitats són endpoints HTTP compatibles amb OpenAI sota la mateixa clau. Tria un model que suporti la modalitat a [`GET /v1/models`](https://pleum.ai/models).

```bash
# Generació d'imatges
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Text a veu (retorna bytes d'àudio; cost a la capçalera X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Veu a text (pujada multipart)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# La generació de vídeo és asíncrona: POST retorna un job_id, després fes poll a GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Superfície de l'API

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Generació d'imatges |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Vídeo asíncron |
| `GET /v1/models` | Catàleg de models (públic) |
| `GET /v1/credits` | Saldo |

---

## 🔌 Més agents

La majoria dels agents que no es llisten aquí funcionen igual — defineix l'URL base compatible amb OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** i més.

Via `/v1/messages` compatible amb Anthropic: **claude-code-router** també es connecta amb `ANTHROPIC_BASE_URL`.

**IDs de models**: troba'ls a `GET /v1/models` o a la [pàgina de models](https://pleum.ai/models). Cline, Continue, OpenCode i d'altres obtenen la llista automàticament. Els IDs en format OpenRouter (`openai/gpt-4.1`) es converteixen automàticament.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent i gptme estan basats en LiteLLM i es connecten directament — però si mantens un proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # prefix openai/ → ruta OpenAI-compat
      api_base: https://router.pleum.ai/v1           # NO afegeixis /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuir

Has fet funcionar PleumRouter amb una eina que no es llista aquí? Les PR són benvingudes — afegeix una secció amb un fragment de configuració **provat** (URL base, env de la clau, format de l'ID del model i qualsevol trampa).

## Llicència

[MIT](LICENSE)
