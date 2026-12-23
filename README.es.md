<div align="center">

# Cómo usar PleumRouter

**Una sola API key para 350+ modelos de IA — compatible con OpenAI, facturado en KRW.**

[Sitio web](https://router.pleum.ai) · [Docs](https://router.pleum.ai/docs) · [Modelos](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter es un gateway de IA construido para el mercado coreano: una sola clave (`plm_…`), una sola base URL, 350+ modelos — GPT, Claude, Gemini, DeepSeek, Qwen, Solar y más. Habla **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** y **Google Gemini**, así que casi cualquier agente de código, plugin de IDE y SDK se conecta con un pequeño cambio de configuración. Texto, embeddings, imagen, voz, música, video y 3D pasan todos por la misma clave.

**¿Por qué PleumRouter?** En vez de lidiar con tarjetas de crédito extranjeras y facturas en USD por cada proveedor, recargas **crédito en KRW una sola vez** y todos los modelos consumen del mismo saldo. No hay recargo sobre los precios de los modelos ni cuota mensual; se aplica una comisión de plataforma al recargar. Las facturas fiscales coreanas (세금계산서) se emiten previa solicitud tras la verificación empresarial, y el enmascaramiento de PII se puede activar por cada API key.

Este repositorio reúne recetas de integración que siguen el [cookbook oficial](https://router.pleum.ai/docs/cookbook). Última comprobación contra la documentación y el catálogo de modelos en producción: 2026-12-22.

> ⚠️ El host de la API es `apirouter.pleum.ai`. Si configuraste alguna herramienta con la antigua base URL `router.pleum.ai/v1`, cámbiala.

## Empezando

1. [Regístrate](https://router.pleum.ai/signup) → Panel → **API Keys** → emite una clave (empieza con `plm_`).
2. Apunta tu herramienta a la base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Algunas herramientas leen OPENAI_BASE_URL en su lugar — mismo valor, define ambos.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Prueba de humo:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Las comisiones actuales y los bonos de registro están en la [página de precios](https://router.pleum.ai/docs/pricing).

## Integraciones

| Categoría | Herramientas |
|---|---|
| [⚡ Lanzador con un comando](#cli) | `pleum` CLI |
| [🤖 Agentes de código en terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agentes IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API multimodal](#multimodal) | Imágenes, TTS, STT, Video, Embeddings |
| [🔌 Todo lo demás](#more) | IDs estilo OpenRouter, proxy LiteLLM, más de 15 agentes |

---

## <a id="cli"></a>⚡ pleum CLI — el camino rápido

La CLI oficial lanza tu agente favorito ya conectado a PleumRouter.

```bash
npm install -g pleumrouter        # o: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # login en el navegador (SSH/CI: pleum login --device)
pleum claude                      # también: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL de chat en terminal
pleum models                      # lista todos los modelos con precios
```

Soportados para auto-lanzamiento: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` aplica sus ajustes solo a esa ejecución. La única excepción es Antigravity (`agy`): su `settings.json` se modifica durante la ejecución y se restaura al salir.

---

## <a id="terminal"></a>🤖 Agentes de terminal / CLI

### Claude Code (compatible con Anthropic)

Claude Code y las herramientas del Claude Agent SDK se conectan vía el endpoint compatible con Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL es la RAÍZ (sin /v1) — la CLI añade /v1/messages ella misma.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # debe estar explícitamente vacía

claude --model claude-sonnet-5
```

Si ya habías iniciado sesión en Claude Code, ejecuta `/logout` una vez, reinícialo y comprueba la base URL con `/status`.

> ⚠️ **No** pongas `/v1` en `ANTHROPIC_BASE_URL` — se convierte en `/v1/v1/messages` y falla. Las tool calls y el streaming funcionan de extremo a extremo, incluso cuando se enrutan a modelos compatibles con OpenAI.

### Codex CLI (Responses API)

Codex se conecta vía la OpenAI Responses API (`/v1/responses`); la ruta de Chat Completions se eliminó de Codex en febrero de 2026.

```toml
# ~/.codex/config.toml
# model / model_provider son claves de raíz del documento (deben ir arriba de la [tabla]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex añade /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex solo soporta la Responses API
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

# Solo Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: añade el prefijo openai/ al id del modelo
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Ambos usan el formato nativo `/v1beta` de Google, así que la base URL es la raíz sin `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignora la clave a menos que `~/.gemini/antigravity-cli/settings.json` contenga `"modelProvider": "gemini"`. `pleum agy` se encarga de esto por ti.

---

## <a id="ide"></a>🖥 Agentes IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Elige **OpenAI Compatible** (o **Custom OpenAI**) como proveedor y pega:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Usa siempre el **slot de OpenAI Compatible** — la entrada dedicada de OpenRouter está hardcodeada a openrouter.ai y fallará. **Cursor** requiere `/v1` en la base URL y un campo de clave no vacío. **Kilo Code**: si la lista de modelos sigue vacía, introduce el ID del modelo manualmente.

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

Con `model: AUTODETECT` Continue obtiene la lista de modelos automáticamente.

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

Los nombres de los campos pueden variar según la versión de Zed — revisa la documentación de Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: ejecuta `pleum wire codex`. Escribe una clave dedicada y el proveedor PleumRouter en `~/.codex/config.toml`, y el uso de Codex se factura entonces a tu crédito de PleumRouter hasta que ejecutes `pleum unwire codex`.

**Claude Desktop**: activa Developer Mode (Help → Troubleshooting → Enable Developer Mode), abre Developer → Configure Third-Party Inference e introduce:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Guías completas: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # raíz, sin /v1 — el SDK añade /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodal — imagen · audio · video

Estos endpoints usan la misma clave. Las rutas siguen las de OpenAI cuando existen, pero los parámetros aceptados dependen del modelo — consulta la [referencia de la API](https://router.pleum.ai/docs/api). Para encontrar otros modelos para cada modalidad, usa [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Generación de imágenes
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Texto a voz (devuelve bytes de audio; el costo va en la cabecera X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Voz a texto (subida multipart)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# La generación de video es asíncrona: POST devuelve un job_id, luego sondea GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Superficie de la API

| Endpoint | Protocolo |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Generación · edición de imágenes |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Música asíncrona |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Video asíncrono |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D asíncrono |
| `GET /v1/models` | Catálogo de modelos (público) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Más agentes

La mayoría de los agentes que no aparecen aquí funcionan igual — define la base URL compatible con OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** y más.

Vía `/v1/messages` compatible con Anthropic: **claude-code-router** también se conecta con `ANTHROPIC_BASE_URL`.

**IDs de modelos**: encuéntralos en `GET /v1/models` o en la [página de modelos](https://router.pleum.ai/models). Continue obtiene la lista automáticamente; OpenCode y algunos otros necesitan que los modelos estén escritos en su archivo de configuración. Los IDs en formato OpenRouter (`openai/gpt-5.5`) se convierten automáticamente.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent y gptme están basados en LiteLLM y se conectan directamente — pero si mantienes un proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # prefijo openai/ → ruta OpenAI-compat
      api_base: https://apirouter.pleum.ai/v1        # NO añadas /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuir

¿Hiciste funcionar PleumRouter con una herramienta que no aparece aquí? Las PRs son bienvenidas — añade una sección con un fragmento de configuración **probado** (base URL, env de clave, formato del ID del modelo y cualquier gotcha).

## Licencia

[MIT](LICENSE)
