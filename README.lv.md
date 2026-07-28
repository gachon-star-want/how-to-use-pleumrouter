<div align="center">

# Kā izmantot PleumRouter

**Viens API atslēga 480+ AI modeļiem — savietojama ar OpenAI, maksājumi KRW.**

[Tīmekļa vietne](https://pleum.ai) · [Dokumentācija](https://pleum.ai/docs) · [Modeļi](https://pleum.ai/models) · [Testēšanas vide](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter ir AI vārteja, veidota Korejas tirgum: viena atslēga (`plm_…`), viens bāzes URL, 480+ modeļi no 65 piegādātājiem — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE un vairāk. Tā runā **OpenAI Chat Completions**, **Anthropic Messages** un **OpenAI Responses** protokolos, tāpēc gandrīz jebkurš kodošanas aģents, IDE spraudnis un SDK pievienojas ar vienas konfigurācijas rindas maiņu. Teksts, embeddingi, attēls, runa un video — viss darbojas caur vienu un to pašu atslēgu.

**Kāpēc PleumRouter?** Tā vietā, lai līdzsvarotu ārvalstu kredītkartes un USD rēķinus katram piegādātājam, jūs **KRW kredītu uzlādējat vienreiz** un katrs modelis — OpenAI, Anthropic, Google un vēl 62 — iztērē no viena un tā paša bilances, pieejami korejiešu nodokļu rēķini (세금계산서). Reģistrējoties jūs saņemat **₩1,000 bezmaksas kredītu**; pirmā uzlāde atver **₩5,000 bonusu**. Atbilstība korejiešu PIPA likumam (Dienvidkorejas privātuma likumam) ir iebūvēta.

Šī krātuve apkopo **pārbaudītas integrācijas receptes**. Katrs fragments zemāk ir pārbaudīts pret dzīvo vārteju.

## Sākšana

1. [Reģistrējieties](https://pleum.ai/signup) → Panelis → **API Keys** → izsniedziet atslēgu (sākas ar `plm_`).
2. Novirziet savu rīku uz bāzes URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Daži aģenti (OpenCode, Crush) nolasa PLEUM_API_KEY — tā pati atslēga, iestatiet abus.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Savienojuma tests:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Reģistrējoties saņemat ₩1,000 bezmaksas kredītu un ₩5,000 bonusu par pirmo uzlādi.

## Integrācijas

| Kategorija | Rīki |
|---|---|
| [⚡ Palaišana ar vienu komandu](#-pleum-cli--ātrākais-ceļš) | `pleum` CLI |
| [🤖 Termināļa kodošanas aģenti](#-termināļa--cli-aģenti) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI aģenti](#-ide--gui-aģenti) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodāls API](#-multimodalitāte--attēls--audio--video) | Attēli, TTS, STT, video, embeddingi |
| [🔌 Viss pārējais](#-vairāk-aģentu) | OpenRouter stila ID, LiteLLM proxy, vēl 15+ aģenti |

---

## ⚡ pleum CLI — ātrākais ceļš

Oficiālais CLI palaiž jūsu iecienīto aģentu jau pievienotu PleumRouter. Konfigurācijas faili netiek aizskarti.

```bash
npm install -g pleumrouter        # vai: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # pieteikšanās caur pārlūkprogrammu, atslēga automātiski izsniegta un saglabāta
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # termināļa čata REPL
pleum models                      # visu modeļu saraksts ar cenām
```

Auto-palaišana tiek atbalstīta: `claude` · `aider` · `codex` · `goose` · `openhands` (plus konfigurācijas fragmenti `opencode` · `crush`). Jūsu esošās rīku konfigurācijas nekad netiek mainītas.

---

## 🤖 Termināļa / CLI aģenti

### Claude Code (savietojams ar Anthropic)

Claude Code un Claude Agent SDK rīki pievienojas caur ar Anthropic savietojamo `/v1/messages` galapunktu.

```bash
# ANTHROPIC_BASE_URL ir ROOT (bez /v1) — CLI pats pievieno /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Oficiālais CLI dod priekšroku ANTHROPIC_API_KEY; drošības labad iestatiet abus.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Nelieciet** `/v1` `ANTHROPIC_BASE_URL` — sanāks `/v1/v1/messages` un pieprasījumi neizdosies. Tool calls un streaming darbojas no viena gala līdz otram, pat novirzot uz ar OpenAI savietojamiem modeļiem.

### Codex CLI (Responses API)

Codex pievienojas caur OpenAI Responses API (`/v1/responses`); Chat Completions ceļš tika noņemts no Codex 2026. gada februārī.

```toml
# ~/.codex/config.toml
# model / model_provider ir dokumenta saknes atslēgas (jābūt virs [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex pievieno /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex atbalsta tikai Responses API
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
// opencode.json   (vai: /connect → Other)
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

# Goose / OpenHands: modeļa id pievienojiet openai/ priedēkli
#   model = openai/gpt-4.1
```

### Gemini CLI

Augšupielādes Gemini CLI vāji atbalsta ārējus ar OpenAI savietojamus galapunktus; jums var būt vajadzīgs ar OpenAI savietojams wrapperis vai forks.

---

## 🖥 IDE / GUI aģenti

### Cline · Roo Code · Kilo Code · Cursor

Izvēlieties **OpenAI Compatible** (vai **Custom OpenAI**) kā piegādātāju un ielīmējiet:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Vienmēr izmantojiet **OpenAI Compatible** spraudni — atsevišķais OpenRouter ieraksts ir stingri piesaistīts openrouter.ai un neizdosies. **Cursor** pieprasa `/v1` bāzes URL un ne-tukšu atslēgas lauku. **Kilo Code** ir zināma problēma (#681): pielāgotais bāzes URL netiek nodots modeļu saraksta iegūšanai — ievadiet modeļa ID manuāli.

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

Ar `model: AUTODETECT` Continue automātiski izvelk modeļu sarakstu.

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

Lauku nosaukumi var atšķirties atkarībā no Zed versijas — pārbaudiet Zed dokumentāciju.

---

## 📦 SDK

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
    base_url="https://router.pleum.ai",   # sakne, bez /v1 — SDK pievieno /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # der jebkurš PleumRouter modelis
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodalitāte — attēls · audio · video

Visas modalitātes ir ar OpenAI savietojami HTTP galapunkti ar vienu un to pašu atslēgu. Izvēlieties modeli, kas atbalsta vēlamo modalitāti, no [`GET /v1/models`](https://pleum.ai/models).

```bash
# Attēlu ģenerēšana
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Teksts-uz-runu (atgriež audio baitus; izmaksas — X-Cost-Krw virsrakstā)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Runa-uz-tekstu (multipart augšupielāde)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Video ģenerēšana ir asinhrona: POST atgriež job_id, pēc tam vaicājat GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API virsma

| Galapunkts | Protokols |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Attēlu ģenerēšana |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asinhrons video |
| `GET /v1/models` | Modeļu katalogs (publisks) |
| `GET /v1/credits` | Bilance |

---

## 🔌 Vairāk aģentu

Lielākā daļa aģentu, kas šeit nav uzskaitīti, darbojas tāpat — iestatiet ar OpenAI savietojamo bāzes URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** un vairāk.

Caur ar Anthropic savietojamo `/v1/messages`: **claude-code-router** arī pievienojas caur `ANTHROPIC_BASE_URL`.

**Modeļu ID**: atrodiet tos `GET /v1/models` vai [modeļu lapā](https://pleum.ai/models). Cline, Continue, OpenCode un citi izvelk sarakstu automātiski. OpenRouter formāta ID (`openai/gpt-4.1`) tiek konvertēti automātiski.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent un gptme ir balstīti uz LiteLLM un pievienojas tieši — bet, ja jūs turat LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ priedēklis → OpenAI-compat maršruts
      api_base: https://router.pleum.ai/v1           # NEPIEVIENOJIET /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Ieguldījums

PleumRouter strādā ar rīku, kas nav sarakstā? PR ir laipni gaidīti — pievienojiet sadaļu ar **pārbaudītu** konfigurācijas fragmentu (bāzes URL, atslēgas env, modeļa ID formāts un jebkādi āķi).

## Licence

[MIT](LICENSE)
