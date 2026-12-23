<div align="center">

# Com utilitzar PleumRouter

**Una sola clau API per a 350+ models d'IA — compatible amb OpenAI, facturat en KRW.**

[Web](https://router.pleum.ai) · [Docs](https://router.pleum.ai/docs) · [Models](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter és una passarel·la d'IA creada per al mercat coreà: una sola clau (`plm_…`), una sola base URL, 350+ models — GPT, Claude, Gemini, DeepSeek, Qwen, Solar i més. Parla **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** i **Google Gemini**, de manera que gairebé qualsevol agent de codi, plugin d'IDE i SDK s'hi connecta amb un petit canvi de configuració. Text, embeddings, imatge, veu, música, vídeo i 3D passen tots per la mateixa clau.

**Per què PleumRouter?** En lloc de fer malabars amb targetes de crèdit estrangeres i factures en USD per cada proveïdor, recarregues **crèdit en KRW una sola vegada** i tots els models consumeixen del mateix saldo. No hi ha cap recàrrec sobre els preus dels models ni quota mensual; en recarregar s'aplica una comissió de plataforma. Les factures fiscals coreanes (세금계산서) s'emeten a petició després de la verificació d'empresa, i l'emmascarament de PII es pot activar per cada clau API.

Aquest repositori recull receptes d'integració que segueixen el [cookbook oficial](https://router.pleum.ai/docs/cookbook). Darrera comprovació amb la documentació i el catàleg de models en producció: 2026-12-22.

> ⚠️ L'amfitrió de l'API és `apirouter.pleum.ai`. Si vas configurar alguna eina amb l'antiga base URL `router.pleum.ai/v1`, canvia-la.

## Per començar

1. [Registra't](https://router.pleum.ai/signup) → Tauler → **API Keys** → emet una clau (comença amb `plm_`).
2. Apunta la teva eina a l'URL base:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Algunes eines llegeixen OPENAI_BASE_URL en el seu lloc — mateix valor, defineix-los tots dos.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Prova de fum:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Les comissions actuals i les bonificacions de registre són a la [pàgina de preus](https://router.pleum.ai/docs/pricing).

## Integracions

| Categoria | Eines |
|---|---|
| [⚡ Llançador amb una sola ordre](#cli) | `pleum` CLI |
| [🤖 Agents de codi al terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agents IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API multimodal](#multimodal) | Imatges, TTS, STT, Vídeo, Embeddings |
| [🔌 Tota la resta](#more) | IDs a l'estil OpenRouter, proxy LiteLLM, més de 15 agents |

---

## <a id="cli"></a>⚡ pleum CLI — el camí ràpid

La CLI oficial engega el teu agent preferit ja connectat a PleumRouter.

```bash
npm install -g pleumrouter        # o: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # inici de sessió al navegador (SSH/CI: pleum login --device)
pleum claude                      # també: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL de xat al terminal
pleum models                      # llista tots els models amb preus
```

Compatibles amb l'engegada automàtica: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` aplica la seva configuració només a aquella execució. L'única excepció és Antigravity (`agy`): el seu `settings.json` es modifica durant l'execució i es restaura en sortir.

---

## <a id="terminal"></a>🤖 Agents de terminal / CLI

### Claude Code (compatible amb Anthropic)

Claude Code i les eines del Claude Agent SDK es connecten via l'endpoint compatible amb Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL és l'ARREL (sense /v1) — la CLI hi afegeix /v1/messages ella mateixa.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # ha d'estar explícitament buida

claude --model claude-sonnet-5
```

Si ja havies iniciat sessió a Claude Code, executa `/logout` una vegada, reinicia'l i comprova la base URL amb `/status`.

> ⚠️ **No** posis `/v1` a `ANTHROPIC_BASE_URL` — es converteix en `/v1/v1/messages` i falla. Les tool calls i l'streaming funcionen de punta a punta, fins i tot quan s'encaminen a models compatibles amb OpenAI.

### Codex CLI (Responses API)

Codex es connecta via l'OpenAI Responses API (`/v1/responses`); el camí de Chat Completions es va eliminar de Codex al febrer de 2026.

```toml
# ~/.codex/config.toml
# model / model_provider són claus arrel del document (han d'anar per sobre de la [taula]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex hi afegeix /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex només suporta la Responses API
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
// opencode.json   (o: /connect → Other)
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

# Només Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: afegeix el prefix openai/ a l'id del model
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Tots dos fan servir el format natiu `/v1beta` de Google, així que la base URL és l'arrel sense `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignora la clau tret que `~/.gemini/antigravity-cli/settings.json` contingui `"modelProvider": "gemini"`. `pleum agy` se n'encarrega per tu.

---

## <a id="ide"></a>🖥 Agents IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Tria **OpenAI Compatible** (o **Custom OpenAI**) com a proveïdor i enganxa:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Fes servir sempre l'**espai OpenAI Compatible** — l'entrada dedicada d'OpenRouter té openrouter.ai fixat al codi i fallarà. **Cursor** requereix `/v1` a la base URL i un camp de clau no buit. **Kilo Code**: si la llista de models continua buida, introdueix l'ID del model manualment.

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

Amb `model: AUTODETECT` Continue obté la llista de models automàticament.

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

Els noms dels camps poden variar segons la versió de Zed — consulta la documentació de Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: executa `pleum wire codex`. Escriu una clau dedicada i el proveïdor PleumRouter a `~/.codex/config.toml`, i l'ús de Codex es factura llavors al teu crèdit de PleumRouter fins que executis `pleum unwire codex`.

**Claude Desktop**: activa Developer Mode (Help → Troubleshooting → Enable Developer Mode), obre Developer → Configure Third-Party Inference i introdueix:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Guies completes: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # arrel, sense /v1 — l'SDK hi afegeix /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodal — imatge · àudio · vídeo

Aquests endpoints fan servir la mateixa clau. Els camins segueixen els d'OpenAI quan n'hi ha, però els paràmetres acceptats depenen del model — consulta la [referència de l'API](https://router.pleum.ai/docs/api). Per trobar altres models per a cada modalitat, fes servir [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Generació d'imatges
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Text a veu (retorna bytes d'àudio; cost a la capçalera X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Veu a text (pujada multipart)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# La generació de vídeo és asíncrona: POST retorna un job_id, després fes poll a GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Superfície de l'API

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Generació · edició d'imatges |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Música asíncrona |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Vídeo asíncron |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D asíncron |
| `GET /v1/models` | Catàleg de models (públic) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Més agents

La majoria dels agents que no es llisten aquí funcionen igual — defineix l'URL base compatible amb OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** i més.

Via `/v1/messages` compatible amb Anthropic: **claude-code-router** també es connecta amb `ANTHROPIC_BASE_URL`.

**IDs de models**: els trobaràs a `GET /v1/models` o a la [pàgina de models](https://router.pleum.ai/models). Continue obté la llista automàticament; OpenCode i alguns altres necessiten que els models s'escriguin al seu fitxer de configuració. Els IDs en format OpenRouter (`openai/gpt-5.5`) es converteixen automàticament.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent i gptme estan basats en LiteLLM i es connecten directament — però si mantens un proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # prefix openai/ → ruta OpenAI-compat
      api_base: https://apirouter.pleum.ai/v1        # NO hi afegeixis /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuir

Has fet funcionar PleumRouter amb una eina que no es llista aquí? Les PR són benvingudes — afegeix una secció amb un fragment de configuració **provat** (URL base, env de la clau, format de l'ID del model i qualsevol trampa).

## Llicència

[MIT](LICENSE)
