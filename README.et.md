<div align="center">

# Kuidas kasutada PleumRouterit

**Üks API võti 480+ tehisintellekti mudeli jaoks — OpenAI-ühilduv, arveldus KRW-s.**

[Veebisait](https://pleum.ai) · [Dokumentatsioon](https://pleum.ai/docs) · [Mudelid](https://pleum.ai/models) · [Liivakast](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter on Korea turule ehitatud tehisintellekti lüüs: üks võti (`plm_…`), üks baas-URL, 480+ mudelit 65 pakkujalt — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE ja palju muud. See räägib **OpenAI Chat Completions**, **Anthropic Messages** ja **OpenAI Responses** keeles, nii et peaaegu iga koodimisagent, IDE plugin ja SDK ühenduvad üherealise konfiguratsioonimuudatusega. Tekst, embeddingud, pilt, kõne ja video kõik töötavad sama võtmega.

**Miks PleumRouter?** Selle asemel, et iga pakija juures voselda võõra krediitkaartide ja USD arvetega, laadite **KRW krediiti üks kord** ja iga mudel — OpenAI, Anthropic, Google ja veel 62 — võtab samast saldost, saadaval on Korea maksuarved (세금계산서). Registreerudes saate **₩1,000 tasuta krediiti**; esimene laadimine avab **₩5,000 boonuse**. Vastavus Korea PIPA seadusele (Lõuna-Korea privaatsusseadus) on sisseehitatud.

See repositoorium kogub **kontrollitud integratsiooniretsepte**. Iga allpool olev katkend on testitud lüüsi vastu.

## Alustamine

1. [Registreeruge](https://pleum.ai/signup) → Töölaud → **API Keys** → väljastage võti (algab `plm_`-ga).
2. Suunake oma tööriist baas-URL-ile:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Mõned agendid (OpenCode, Crush) loevad PLEUM_API_KEY — sama võti, määrake mõlemad.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Ühenduse test:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Registreerumisel saate ₩1,000 tasuta krediiti ja ₩5,000 boonuse esimesel laadimisel.

## Integratsioonid

| Kategooria | Tööriistad |
|---|---|
| [⚡ Käivitamine ühe käsuga](#-pleum-cli--kiireim-teekond) | `pleum` CLI |
| [🤖 Terminali koodimisagendid](#-terminali--cli-agendid) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI agendid](#-ide--gui-agendid) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodaalne API](#-multimodaalsus--pilt--heli--video) | Pildid, TTS, STT, video, embeddingud |
| [🔧 Kõik muu](#-rohkem-agente) | OpenRouter-stiilis ID-d, LiteLLM proxy, veel 15+ agenti |

---

## ⚡ pleum CLI — kiireim teekond

Ametlik CLI käivitab teie lemmikagenti juba PleumRouteriga ühendatult. Konfiguratsioonifaile ei puudutata.

```bash
npm install -g pleumrouter        # või: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # brauserisisselogimine, võti väljastatakse ja salvestatakse automaatselt
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminali vestlus-REPL
pleum models                      # kõikide mudelite loend hindadega
```

Automaatkäivitust toetatakse: `claude` · `aider` · `codex` · `goose` · `openhands` (pluss konfiguratsioonikatkeendid `opencode` · `crush` jaoks). Teie olemasolevaid tööriistade konfiguratsioone ei muudeta kunagi.

---

## 🤖 Terminali / CLI agendid

### Claude Code (Anthropic-ühilduv)

Claude Code ja Claude Agent SDK tööriistad ühenduvad Anthropic-ühilduva `/v1/messages` lõpp-punkti kaudu.

```bash
# ANTHROPIC_BASE_URL on ROOT (ilma /v1-ta) — CLI lisab /v1/messages ise.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Ametlik CLI eelistab ANTHROPIC_API_KEY; määrake turvalisuse mõlemad.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Ärge** pange `/v1` `ANTHROPIC_BASE_URL` sisse — saate `/v1/v1/messages` ja päringud nurjuvad. Tool calls ja voogedastus töötavad läbivalt, isegi OpenAI-ühilduvatele mudelitele suunamisel.

### Codex CLI (Responses API)

Codex ühendub OpenAI Responses API kaudu (`/v1/responses`); Chat Completions tee eemaldati Codexist 2026. aasta veebruaris.

```toml
# ~/.codex/config.toml
# model / model_provider on dokumendi juursõlmed (peavad olema [table]-ist kõrgemal).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex lisab /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex toetab ainult Responses API-t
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
// opencode.json   (või: /connect → Other)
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

# Goose / OpenHands: lisage mudeli id-le openai/ eesliide
#   model = openai/gpt-4.1
```

### Gemini CLI

Ülemvoo Gemini CLI toetab nõrgalt väliseid OpenAI-ühilduvaid lõpp-punkte; teil võib vaja minna OpenAI-ühilduvat mähist või fork-i.

---

## 🖥 IDE / GUI agendid

### Cline · Roo Code · Kilo Code · Cursor

Valige pakujaks **OpenAI Compatible** (või **Custom OpenAI**) ja kleepige:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Alati kasutage **OpenAI Compatible** pesa — spetsiaalne OpenRouter kirje on kõvakooditud openrouter.ai-le ja nurjub. **Cursor** nõuab `/v1` baas-URL-is ja mittetühja võtmevälja. **Kilo Code**-il on teadaolev probleem (#681): kohandatud baas-URL-i ei edastata mudelite loendi laadimisel — sisestage mudeli ID käsitsi.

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

`model: AUTODETECT` korral Continue tõmbab mudelite loendi automaatselt.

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

Väljade nimetused võivad Zedi versiooniti erineda — kontrollige Zedi dokumentatsiooni.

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
    base_url="https://router.pleum.ai",   # juur, ilma /v1-ta — SDK lisab /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # sobib iga PleumRouteri mudel
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodaalsus — pilt · heli · video

Kõik modaalused on OpenAI-ühilduvad HTTP lõpp-punktid samal võtmel. Valige modaalust toetav mudel [`GET /v1/models`](https://pleum.ai/models) loendist.

```bash
# Pildi genereerimine
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Tekst-kõneks (tagastab helibaitid; maksumus — X-Cost-Krw päises)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Kõne-tekstiks (multipart üleslaadimine)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Video genereerimine on asünkroonne: POST tagastab job_id, seejärel küsitlete GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API pind

| Lõpp-punkt | Protokoll |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (voogedastus, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Pildi genereerimine |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asünkroonne video |
| `GET /v1/models` | Mudelite kataloog (avalik) |
| `GET /v1/credits` | Saldo |

---

## 🔌 Rohkem agente

Enamik siin loetlemata agente töötavad samamoodi — määrake OpenAI-ühilduv baas-URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ja palju muud.

Anthropic-ühilduva `/v1/messages` kaudu: **claude-code-router** ühendub samuti `ANTHROPIC_BASE_URL` kaudu.

**Mudelite ID-d**: leiate need `GET /v1/models`-ist või [mudelite lehelt](https://pleum.ai/models). Cline, Continue, OpenCode ja teised tõmbavad loendi automaatselt. OpenRouter-vormingus ID-d (`openai/gpt-4.1`) teisendatakse automaatselt.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent ja gptme põhinevad LiteLLM-il ja ühenduvad otse — aga kui hoiate LiteLLM proxy-t):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ eesliide → OpenAI-compt marsruut
      api_base: https://router.pleum.ai/v1           # ÄRGE lisage /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Kaastöö

PleumRouter töötab tööriistaga, mida siin pole? PR-id on teretulnud — lisage jaotis **testitud** konfiguratsioonikatkendiga (baas-URL, võtme env, mudeli ID vorming ja kõik lõksud).

## Litsents

[MIT](LICENSE)
