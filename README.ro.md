<div align="center">

# Cum se folosește PleumRouter

**O singură cheie API pentru 480+ modele de IA — compatibil OpenAI, facturat în KRW.**

[Site](https://pleum.ai) · [Docs](https://pleum.ai/docs) · [Modele](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter este un gateway de IA construit pentru piața coreeană: o singură cheie (`plm_…`), un singur URL de bază, 480+ modele de la 65 furnizori — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE și altele. Vorbește **OpenAI Chat Completions**, **Anthropic Messages** și **OpenAI Responses**, deci aproape orice agent de cod, plugin de IDE și SDK se conectează cu o singură modificare de configurare. Text, embeddings, imagine, voce și video trec toate prin aceeași cheie.

**De ce PleumRouter?** În loc să te lupți cu carduri de credit străine și facturi în USD per furnizor, încarci **credit în KRW o singură dată** și fiecare model — OpenAI, Anthropic, Google și încă 62 — consumă din același sold, cu facturi fiscale coreene (세금계산서) disponibile. La înregistrare primești **₩1.000 credit gratuit**; prima ta încărcare deblochează un **bonus de ₩5.000**. Conformitatea cu PIPA coreeană (legea de confidențialitate a Coreei) este inclusă.

Acest repo adună **rețete de integrare verificate**. Fiecare fragment de mai jos este testat împotriva gateway-ului în producție.

## Pentru început

1. [Înregistrează-te](https://pleum.ai/signup) → Dashboard → **API Keys** → emite o cheie (începe cu `plm_`).
2. Păstrează-ți tool-ul spre URL-ul de bază:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Unii agenți (OpenCode, Crush) citesc PLEUM_API_KEY — aceeași cheie, setează ambele.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Smoke test:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Primești ₩1.000 credit gratuit la înregistrare și un bonus de ₩5.000 la prima încărcare.

## Integrări

| Categorie | Tool-uri |
|---|---|
| [⚡ Launcher cu o singură comandă](#-pleum-cli--calea-cea-mai-rapidă) | `pleum` CLI |
| [🤖 Agenți de cod în terminal](#-agenți-de-terminal--cli) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 Agenți IDE / GUI](#-agenți-ide--gui) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK-uri](#-sdk-uri) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 API multimodal](#-multimodal--imagine--audio--video) | Imagini, TTS, STT, Video, Embeddings |
| [🔌 Tot restul](#-mai-mulți-agenți) | ID-uri stil OpenRouter, proxy LiteLLM, încă 15+ agenți |

---

## ⚡ pleum CLI — calea cea mai rapidă

CLI-ul oficial îți lansează agentul preferat deja conectat la PleumRouter. Niciun fișier de configurare atins.

```bash
npm install -g pleumrouter        # sau: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # autentificare în browser, cheia este emisă și salvată automat
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # REPL de chat în terminal
pleum models                      # listează toate modelele cu prețuri
```

Suportați pentru lansare automată: `claude` · `aider` · `codex` · `goose` · `openhands` (plus fragmente de configurare pentru `opencode` · `crush`). Configurările tale existente nu sunt niciodată modificate.

---

## 🤖 Agenți de terminal / CLI

### Claude Code (compatibil Anthropic)

Claude Code și tool-urile Claude Agent SDK se conectează prin endpoint-ul compatibil Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL este RĂDĂCINA (fără /v1) — CLI-ul adaugă singur /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# CLI-ul oficial preferă ANTHROPIC_API_KEY; setează ambele pentru siguranță.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Nu** pune `/v1` în `ANTHROPIC_BASE_URL` — devine `/v1/v1/messages` și eșuează. Tool calls și streaming-ul funcționează end-to-end, chiar și când sunt rutate către modele compatibile OpenAI.

### Codex CLI (Responses API)

Codex se conectează prin OpenAI Responses API (`/v1/responses`); calea Chat Completions a fost eliminată din Codex în februarie 2026.

```toml
# ~/.codex/config.toml
# model / model_provider sunt chei rădăcină ale documentului (trebuie să fie deasupra [tabelului]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex adaugă /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex suportă doar Responses API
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
// opencode.json   (sau: /connect → Other)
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

# Goose / OpenHands: prefixează id-ul modelului cu openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

Gemini CLI-ul upstream are suport slab pentru endpoint-uri extern compatibile OpenAI; s-ar putea să ai nevoie de un wrapper sau un fork compatibil OpenAI.

---

## 🖥 Agenți IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Alege **OpenAI Compatible** (sau **Custom OpenAI**) ca furnizor și lipește:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Folosește mereu **slotul OpenAI Compatible** — intrarea dedicată OpenRouter este hardcodată pe openrouter.ai și va eșua. **Cursor** cere `/v1` în URL-ul de bază și un câmp de cheie nevid. **Kilo Code** are o problemă cunoscută (#681) prin care URL-ul de bază personalizat nu este transmis către listarea modelelor — introdu ID-ul modelului manual.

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

Cu `model: AUTODETECT` Continue trage lista de modele automat.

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

Numele câmpurilor pot varia în funcție de versiunea Zed — verifică documentația Zed.

---

## 📦 SDK-uri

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
    base_url="https://router.pleum.ai",   # rădăcină, fără /v1 — SDK-ul adaugă /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # orice model PleumRouter funcționează
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodal — imagine · audio · video

Toate modalitățile sunt endpoint-uri HTTP compatibile OpenAI sub aceeași cheie. Alege un model care suportă modalitatea din [`GET /v1/models`](https://pleum.ai/models).

```bash
# Generare imagini
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Text-la-voce (returnează bytes audio; costul e în header-ul X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Voce-la-text (upload multipart)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Generarea video este asincronă: POST returnează un job_id, apoi interoghează GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Suprafața API

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Generare imagini |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Video asincron |
| `GET /v1/models` | Catalog de modele (public) |
| `GET /v1/credits` | Sold |

---

## 🔌 Mai mulți agenți

Majoritatea agenților nelistați aici funcționează la fel — setează URL-ul de bază compatibil OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** și altele.

Via `/v1/messages` compatibil Anthropic: **claude-code-router** se conectează și el cu `ANTHROPIC_BASE_URL`.

**ID-urile modelelor**: găsește-le la `GET /v1/models` sau pe [pagina de modele](https://pleum.ai/models). Cline, Continue, OpenCode și alții trag lista automat. ID-urile în format OpenRouter (`openai/gpt-4.1`) sunt convertite automat.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent și gptme sunt bazate pe LiteLLM și se conectează direct — dar dacă păstrezi un proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # prefixul openai/ → rută OpenAI-compat
      api_base: https://router.pleum.ai/v1           # NU adăuga /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuie

Ai făcut PleumRouter să meargă cu un tool nelistat aici? PR-urile sunt binevenite — adaugă o secțiune cu un fragment de configurare **testat** (URL de bază, env pentru cheie, formatul ID-ului de model și orice capcană).

## Licență

[MIT](LICENSE)
