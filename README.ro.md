<div align="center">

# Cum se folosește PleumRouter

**O singură cheie API pentru 350+ modele AI — compatibilă cu OpenAI, facturată în KRW.**

[Site](https://router.pleum.ai) · [Docs](https://router.pleum.ai/docs) · [Modele](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter este un gateway AI construit pentru piața coreeană: o singură cheie (`plm_…`), un singur base URL, 350+ modele — GPT, Claude, Gemini, DeepSeek, Qwen, Solar și altele. Vorbește **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** și **Google Gemini**, așa că aproape orice agent de programare, plugin de IDE și SDK se conectează cu o mică modificare de configurare. Textul, embeddings, imaginile, vocea, muzica, video și 3D trec toate prin aceeași cheie.

**De ce PleumRouter?** În loc să jonglezi cu carduri de credit străine și facturi în USD pentru fiecare furnizor, reîncarci **o singură dată credit în KRW** și toate modelele consumă din același sold. Nu există adaos la prețurile modelelor și nici abonament lunar; la reîncărcare se aplică un comision de platformă. Facturile fiscale coreene (세금계산서) se emit la cerere după verificarea firmei, iar mascarea PII poate fi activată pentru fiecare cheie API.

Acest depozit adună rețete de integrare care urmează [cookbook-ul oficial](https://router.pleum.ai/docs/cookbook). Ultima verificare față de documentație și catalogul de modele din producție: 2026-12-22.

> ⚠️ Gazda API este `apirouter.pleum.ai`. Dacă ai configurat un instrument cu vechiul base URL `router.pleum.ai/v1`, schimbă-l.

## Pentru început

1. [Înregistrează-te](https://router.pleum.ai/signup) → Dashboard → **API Keys** → emite o cheie (începe cu `plm_`).
2. Păstrează-ți tool-ul spre URL-ul de bază:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Unele instrumente citesc în schimb OPENAI_BASE_URL — aceeași valoare, setează-le pe ambele.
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

Comisioanele actuale și bonusurile de înregistrare sunt pe [pagina de prețuri](https://router.pleum.ai/docs/pricing).

## Integrări

| Categorie | Tool-uri |
|---|---|
| [⚡ Lansator dintr-o singură comandă](#cli) | `pleum` CLI |
| [🤖 Agenți de programare în terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agenți IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK-uri](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API multimodal](#multimodal) | Imagini, TTS, STT, Video, Embeddings |
| [🔌 Tot restul](#more) | ID-uri în stil OpenRouter, proxy LiteLLM, peste 15 agenți în plus |

---

## <a id="cli"></a>⚡ pleum CLI — calea cea mai rapidă

CLI-ul oficial îți lansează agentul preferat deja conectat la PleumRouter.

```bash
npm install -g pleumrouter        # sau: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # autentificare în browser (SSH/CI: pleum login --device)
pleum claude                      # de asemenea: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL de chat în terminal
pleum models                      # listează toate modelele cu prețuri
```

Acceptate pentru lansare automată: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` își aplică setările doar la rularea respectivă. Singura excepție este Antigravity (`agy`): fișierul său `settings.json` este modificat în timpul rulării și restaurat la ieșire.

---

## <a id="terminal"></a>🤖 Agenți de terminal / CLI

### Claude Code (compatibil Anthropic)

Claude Code și tool-urile Claude Agent SDK se conectează prin endpoint-ul compatibil Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL este RĂDĂCINA (fără /v1) — CLI-ul adaugă singur /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # trebuie să fie explicit goală

claude --model claude-sonnet-5
```

Dacă erai deja autentificat în Claude Code, rulează `/logout` o dată, repornește-l și verifică base URL-ul cu `/status`.

> ⚠️ **Nu** pune `/v1` în `ANTHROPIC_BASE_URL` — devine `/v1/v1/messages` și eșuează. Tool calls și streaming-ul funcționează end-to-end, chiar și când sunt rutate către modele compatibile OpenAI.

### Codex CLI (Responses API)

Codex se conectează prin OpenAI Responses API (`/v1/responses`); calea Chat Completions a fost eliminată din Codex în februarie 2026.

```toml
# ~/.codex/config.toml
# model / model_provider sunt chei rădăcină ale documentului (trebuie să fie deasupra [tabelului]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex adaugă /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex suportă doar Responses API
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
// opencode.json   (sau: /connect → Other)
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

# Doar Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefixează id-ul modelului cu openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Ambele folosesc formatul nativ `/v1beta` de la Google, deci base URL-ul este rădăcina fără `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignoră cheia dacă `~/.gemini/antigravity-cli/settings.json` nu conține `"modelProvider": "gemini"`. `pleum agy` se ocupă de asta în locul tău.

---

## <a id="ide"></a>🖥 Agenți IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Alege **OpenAI Compatible** (sau **Custom OpenAI**) ca furnizor și lipește:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Folosește întotdeauna **slotul OpenAI Compatible** — intrarea dedicată OpenRouter are openrouter.ai fixat în cod și va eșua. **Cursor** cere `/v1` în base URL și un câmp de cheie care să nu fie gol. **Kilo Code**: dacă lista de modele rămâne goală, introdu manual ID-ul modelului.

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

Cu `model: AUTODETECT` Continue trage lista de modele automat.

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

Numele câmpurilor pot varia în funcție de versiunea Zed — verifică documentația Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: rulează `pleum wire codex`. Scrie o cheie dedicată și furnizorul PleumRouter în `~/.codex/config.toml`, iar utilizarea Codex este apoi taxată din creditul tău PleumRouter până când rulezi `pleum unwire codex`.

**Claude Desktop**: activează Developer Mode (Help → Troubleshooting → Enable Developer Mode), deschide Developer → Configure Third-Party Inference și introdu:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Ghiduri complete: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK-uri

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
    base_url="https://apirouter.pleum.ai",   # rădăcină, fără /v1 — SDK-ul adaugă /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodal — imagine · audio · video

Aceste endpoint-uri folosesc aceeași cheie. Căile le urmează pe cele OpenAI acolo unde există, dar parametrii acceptați depind de model — vezi [referința API](https://router.pleum.ai/docs/api). Pentru a găsi alte modele pentru fiecare modalitate, folosește [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Generare imagini
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Text-la-voce (returnează bytes audio; costul e în header-ul X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Voce-la-text (upload multipart)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Generarea video este asincronă: POST returnează un job_id, apoi interoghează GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Suprafața API

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Generare · editare de imagini |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Muzică asincronă |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Video asincron |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D asincron |
| `GET /v1/models` | Catalog de modele (public) |
| `GET /v1/credits` | Sold |

---

## <a id="more"></a>🔌 Mai mulți agenți

Majoritatea agenților nelistați aici funcționează la fel — setează URL-ul de bază compatibil OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** și altele.

Via `/v1/messages` compatibil Anthropic: **claude-code-router** se conectează și el cu `ANTHROPIC_BASE_URL`.

**ID-urile modelelor**: le găsești la `GET /v1/models` sau pe [pagina de modele](https://router.pleum.ai/models). Continue preia lista automat; OpenCode și alte câteva au nevoie ca modelele să fie scrise în fișierul lor de configurare. ID-urile în format OpenRouter (`openai/gpt-5.5`) sunt convertite automat.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent și gptme sunt bazate pe LiteLLM și se conectează direct — dar dacă păstrezi un proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # prefixul openai/ → rută OpenAI-compat
      api_base: https://apirouter.pleum.ai/v1        # NU adăuga /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuie

Ai făcut PleumRouter să meargă cu un tool nelistat aici? PR-urile sunt binevenite — adaugă o secțiune cu un fragment de configurare **testat** (URL de bază, env pentru cheie, formatul ID-ului de model și orice capcană).

## Licență

[MIT](LICENSE)
