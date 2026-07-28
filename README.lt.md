<div align="center">

# Kaip naudotis PleumRouter

**Vienas API raktas 480+ AI modelių — suderinama su OpenAI, apmokama KRW.**

[Svetainė](https://pleum.ai) · [Dokumentacija](https://pleum.ai/docs) · [Modeliai](https://pleum.ai/models) · [Testų aplinka](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter yra AI šliuzas, sukurtas Korėjos rinkai: vienas raktas (`plm_…`), vienas bazinis URL, 480+ modelių iš 65 tiekėjų — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE ir daugiau. Jis kalba **OpenAI Chat Completions**, **Anthropic Messages** ir **OpenAI Responses** protokolais, todėl beveik bet kuris programavimo agentas, IDE papildinys ir SDK prisijungia pakeitus vieną konfigūracijos eilutę. Tekstas, embedding'ai, vaizdas, kalba ir vaizdo įrašas — visi eina per tą patį raktą.

**Kodėl PleumRouter?** Užuot balansavę užsienio kredito korteles ir USD sąskaitas kiekvienam tiekėjui, **KRW kreditą papildote vieną kartą** ir kiekvienas modelis — OpenAI, Anthropic, Google ir dar 62 — išleidžia iš to paties balanso, prieinami Korėjos mokesčių sąskaitos (세금계산서). Užsiregistruodami gaunate **₩1,000 nemokamo kredito**; pirmas papildymas atrakina **₩5,000 premiją**. Atitiktis Korėjos PIPA įstatymui (Pietų Korėjos privatumo įstatymas) įtvirtinta.

Ši saugykla renka **patikrintus integracijos receptus**. Kiekvienas žemiau esantis fragmentas išbandytas prieš gyvą šliuzą.

## Pradžia

1. [Užsiregistruokite](https://pleum.ai/signup) → Skydelis → **API Keys** → išduokite raktą (prasideda `plm_`).
2. Nukreipkite savo įrankį į bazinį URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Kai kurie agentai (OpenCode, Crush) skaito PLEUM_API_KEY — tas pats raktas, nustatykite abu.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Ryšio testas:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Užsiregistravę gaunate ₩1,000 nemokamo kredito ir ₩5,000 premiją už pirmą papildymą.

## Integracijos

| Kategorija | Įrankiai |
|---|---|
| [⚡ Paleidimas viena komanda](#-pleum-cli--greičiausias-kelias) | `pleum` CLI |
| [🤖 Terminalo programavimo agentai](#-terminalo--cli-agentai) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI agentai](#-ide--gui-agentai) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodalinis API](#-multimodalumas--vaizdas--garsas--vaizdo-įrašas) | Vaizdai, TTS, STT, vaizdo įrašas, embedding'ai |
| [🔌 Viskas kitkas](#-daugiau-agentų) | OpenRouter stiliaus ID, LiteLLM proxy, dar 15+ agentų |

---

## ⚡ pleum CLI — greičiausias kelias

Oficialus CLI paleidžia jūsų mėgstamą agentą jau prijungtą prie PleumRouter. Konfigūracijos failai neliečiami.

```bash
npm install -g pleumrouter        # arba: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # prisijungimas per naršyklę, raktas išduodamas ir išsaugomas automatiškai
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminalo pokalbių REPL
pleum models                      # visų modelių sąrašas su kainomis
```

Automatinis paleidimas palaikomas: `claude` · `aider` · `codex` · `goose` · `openhands` (plius konfigūracijos fragmentai `opencode` · `crush`). Jūsų esami įrankių konfigūracijos niekada nėra modifikuojami.

---

## 🤖 Terminalo / CLI agentai

### Claude Code (su Anthropic suderinamas)

Claude Code ir Claude Agent SDK įrankiai prisijungia per su Anthropic suderinamą `/v1/messages` galutinį tašką.

```bash
# ANTHROPIC_BASE_URL yra ROOT (be /v1) — CLI pats prideda /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Oficialus CLI teikia pirmenybę ANTHROPIC_API_KEY; saugumo dėlei nustatykite abu.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Ne**dėkite `/v1` į `ANTHROPIC_BASE_URL` — gausis `/v1/v1/messages` ir užklausos žlugs. Tool calls ir streaming veikia iki galo, net nukreipiant į su OpenAI suderinamus modelius.

### Codex CLI (Responses API)

Codex prisijungia per OpenAI Responses API (`/v1/responses`); Chat Completions kelias buvo pašalintas iš Codex 2026 m. vasarį.

```toml
# ~/.codex/config.toml
# model / model_provider yra dokumento šakniniai raktai (privalo būti aukščiau už [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex prideda /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex palaiko tik Responses API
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
// opencode.json   (arba: /connect → Other)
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

# Goose / OpenHands: modelio id pridėkite openai/ priešdėlį
#   model = openai/gpt-4.1
```

### Gemini CLI

Aukštupio Gemini CLI silpnai palaiko išorinius su OpenAI suderinamus galutinius taškus; jums gali prireikti su OpenAI suderinamo wrapperio arba forko.

---

## 🖥 IDE / GUI agentai

### Cline · Roo Code · Kilo Code · Cursor

Pasirinkite **OpenAI Compatible** (arba **Custom OpenAI**) kaip tiekėją ir įklijuokite:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Visada naudokite **OpenAI Compatible** lizdą — atskiras OpenRouter įrašas yra sukietuotas į openrouter.ai ir žlugs. **Cursor** reikalauja `/v1` baziniame URL ir ne tuščio rakto lauko. **Kilo Code** turi žinomą problemą (#681): pasirinktinis bazinis URL nepersiunčiamas modelių sąrašui — įveskite modelio ID rankiniu būdu.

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

Su `model: AUTODETECT` Continue automatiškai parenka modelių sąrašą.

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

Laukų pavadinimai gali skirtis priklausomai nuo Zed versijos — patikrinkite Zed dokumentaciją.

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
    base_url="https://router.pleum.ai",   # šaknis, be /v1 — SDK prideda /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # tinka bet kuris PleumRouter modelis
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodalumas — vaizdas · garsas · vaizdo įrašas

Visos modalybės yra su OpenAI suderinami HTTP galutiniai taškai su tuo pačiu raktu. Pasirinkite modelį, palaikantį norimą modalybę, iš [`GET /v1/models`](https://pleum.ai/models).

```bash
# Vaizdų generavimas
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Tekstas-į-kalbą (grąžina garso baitus; kaina — X-Cost-Krw antraštėje)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Kalba-į-tekstą (multipart įkėlimas)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Vaizdo įrašo generavimas asinchroninis: POST grąžina job_id, tada skimbrate GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API paviršius

| Galutinis taškas | Protokolas |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Vaizdų generavimas |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asinchroninis vaizdo įrašas |
| `GET /v1/models` | Modelių katalogas (viešas) |
| `GET /v1/credits` | Balansas |

---

## 🔌 Daugiau agentų

Dauguma čia neišvardintų agentų veikia taip pat — nustatykite su OpenAI suderinamą bazinį URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ir daugiau.

Per su Anthropic suderinamą `/v1/messages`: **claude-code-router** taip pat prisijungia per `ANTHROPIC_BASE_URL`.

**Modelių ID**: raskite juos `GET /v1/models` arba [modelių puslapyje](https://pleum.ai/models). Cline, Continue, OpenCode ir kiti parengo sąrašą automatiškai. OpenRouter formato ID (`openai/gpt-4.1`) konvertuojami automatiškai.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent ir gptme yra paremti LiteLLM ir prisijungia tiesiogiai — bet jei laikote LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ priešdėlis → OpenAI-compat maršrutas
      api_base: https://router.pleum.ai/v1           # NEPRIDĖKITE /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Indėlis

PleumRouter veikia su įrankiu, kurio nėra sąraše? PR laukiami — pridėkite skyrių su **išbandytu** konfigūracijos fragmentu (bazinis URL, rakto env, modelio ID formatas ir bet kokios ypatybės).

## Licencija

[MIT](LICENSE)
