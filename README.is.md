<div align="center">

# How to use PleumRouter

**Einn API-lykill fyrir 480+ AI-líkön — OpenAI-samhæft, reikningsfært í KRW.**

[Vefsíða](https://pleum.ai) · [Skjöl](https://pleum.ai/docs) · [Líkön](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter er AI-gátt byggð fyrir kóreska markaðinn: einn lykill (`plm_…`), einn grunnslóð, 480+ líkön frá 65 veitum — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE og fleira. Hún talar **OpenAI Chat Completions**, **Anthropic Messages** og **OpenAI Responses**, svo næstum hver kóðunargátt, IDE-viðbót og SDK tengist með eins línu stillingabreytingu. Texti, ígræðsla, mynd, tal og myndskeyti keyra öll í gegnum sama lykil.

**Hvers vegna PleumRouter?** Í stað þess að jafnvægisstjórna erlendum kreditkortum og USD-reikningum per veitu, fyllir þú **KRW-kredit upp einu sinni**, og hvert líkan — OpenAI, Anthropic, Google og 62 í viðbót — dregur úr sama inneign, með kóreska skattareikninga (세금계산서, kóresk skattkvittun) í boði. Þegar þú skráir þig færðu **₩1,000 ókeypis kredit**; fyrsta áfyllingin þín opnar **₩5,000-hlutverðlaun**. Kóresk PIPA-fylgni (suðurkóresk persónuverndarlög) er innbyggð.

Þessi safngátt safnar **sannprófuðum samþættingaruppskriftum**. Hver kóðabút hér að neðan er prófaður gagnvart lifandi gátt.

## Hafðu byrjað

1. [Skráðu þig](https://pleum.ai/signup) → Mælaborð → **API Keys** → gefðu út lykil (byrjar á `plm_`).
2. Bendu tólinu þínu á grunnslóðina:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Sumar gáttir (OpenCode, Crush) lesa PLEUM_API_KEY — sami lykill, stilltu báða.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Reykhjúparpróf:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Þú færð ₩1,000 ókeypis kredit við skráningu og ₩5,000-hlutverðlaun við fyrstu áfyllingu.

## Samþættingar

| Flokkur | Tól |
|---|---|
| [⚡ Ræsir með einni skipun](#-pleum-cli--hraðasta-leiðin) | `pleum` CLI |
| [🤖 Skjáhermir-kóðunargáttir](#-skjáhermir--cli-gáttir) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI-gáttir](#-ide--gui-gáttir) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Fjölhætt API](#-fjölhætt--mynd--hljóð--myndskeið) | Myndir, TTS, STT, Myndskeið, Ígræðsla |
| [🔌 Annað allt](#-fleiri-gáttir) | OpenRouter-snið-auðkenni, LiteLLM-millistýrður, 15+ fleiri gáttir |

---

## ⚡ pleum CLI — hraðasta leiðin

Opinbera CLI-ið ræsir uppáhaldsgáttina þína þegar tengda við PleumRouter. Engar stillingaskrár snertar.

```bash
npm install -g pleumrouter        # eða: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # vafrainnskráning, lykill sjálfvirkt gefinn út & vistaður
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # skjáherma-spjall-REPL
pleum models                      # telja öll líkön með verðlagningu
```

Stutt fyrir sjálfvirka ræsingu: `claude` · `aider` · `codex` · `goose` · `openhands` (auk stillingabútum fyrir `opencode` · `crush`). Fyrirliggjandi tólastillingum þínum er aldrei breytt.

---

## 🤖 Skjáhermir / CLI-gáttir

### Claude Code (Anthropic-samhæft)

Claude Code og Claude Agent SDK-tól tengjast í gegnum Anthropic-samhæfa `/v1/messages`-endirpunktinn.

```bash
# ANTHROPIC_BASE_URL er RÓTIN (án /v1) — CLI-ið bætir /v1/messages sjálft við.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Opinbera CLI-ið kýs ANTHROPIC_API_KEY; stilltu bæði til að vera örugg(ur).
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ Ekki setja `/v1` í `ANTHROPIC_BASE_URL` — það verður `/v1/v1/messages` og mistekst. Verkfæraköll og straumningur virka enda-til-enda, jafnvel þegar beint er til OpenAI-samhæfra líkana.

### Codex CLI (Responses API)

Codex tengist í gegnum OpenAI Responses API (`/v1/responses`); Chat Completions-slóðin var fjarlægð úr Codex í febrúar 2026.

```toml
# ~/.codex/config.toml
# model / model_provider eru document-root-lyklar (verða að vera fyrir ofan [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex bætir /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex styður aðeins Responses API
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
// opencode.json   (eða: /connect → Other)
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

# Goose / OpenHands: forskeyti líkana-auðkennis með openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

Uppstreymis Gemini CLI hefur veikan stuðning við utanaðkomandi OpenAI-samhæfa endirpunkta; þú gætir þurft OpenAI-samhæfan umbúðir eða grein.

---

## 🖥 IDE / GUI-gáttir

### Cline · Roo Code · Kilo Code · Cursor

Veldu **OpenAI Compatible** (eða **Custom OpenAI**) sem veitu og límdu:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Notaðu alltaf **OpenAI Compatible-hólfið** — sérstaka OpenRouter-færslan er hartengd openrouter.ai og mun mistakast. **Cursor** krefst `/v1` í grunnslóð og ekki-tómt lykilsvæði. **Kilo Code** hefur þekkt vandamál (#681) þar sem sérsniðin grunnslóð er ekki send í líkanalistann — sláðu inn líkana-auðkennið handvirkt.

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

Með `model: AUTODETECT` dregur Continue líkanalistann sjálfvirkt.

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

Svæðaheiti geta verið breytileg eftir Zed-útgáfu — athugaðu skjöl Zed.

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
    base_url="https://router.pleum.ai",   # rót, án /v1 — SDK bætir /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # hvert sem er PleumRouter-líkan virkar
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Fjölhætt — mynd · hljóð · myndskeið

Allar hamgerðir eru OpenAI-samhæfar HTTP-endirpunktar á sama lykli. Veldu líkan sem styður hamgerðina af [`GET /v1/models`](https://pleum.ai/models).

```bash
# Myndamyndun
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Texti-í-tal (skilar hljóðbætum; kostnaður í X-Cost-Krw-haus)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Tal-í-texta (marghluti-upphal)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Myndskeiðamyndun er ósamstillt: POST skilar job_id, síðan kölluð GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API-yfirborð

| Endirpunktur | Samskiptamáti |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (straumningur, verkfæri, sjón) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Myndamyndun |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Ósamstillt myndskeið |
| `GET /v1/models` | Líkanaskrá (opinber) |
| `GET /v1/credits` | Inneign |

---

## 🔌 Fleiri gáttir

Flestar gáttir sem ekki eru taldar upp hér virka á sama hátt — stilltu OpenAI-samhæfta grunnslóð:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** og fleira.

Í gegnum Anthropic-samhæfan `/v1/messages`: **claude-code-router** tengist einnig með `ANTHROPIC_BASE_URL`.

**Líkana-auðkenni**: finndu þau á `GET /v1/models` eða á [líkanasíðunni](https://pleum.ai/models). Cline, Continue, OpenCode og fleiri sækja listann sjálfvirkt. OpenRouter-snið-auðkenni (`openai/gpt-4.1`) eru umbreytt sjálfvirkt.

**LiteLLM-millistýrður** (Aider, OpenHands, Open Interpreter, SWE-agent og gptme eru LiteLLM-byggð og tengjast beint — en ef þú heldur LiteLLM-millistýrðum):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/-forskeyti → OpenAI-samhæf beining
      api_base: https://router.pleum.ai/v1           # EKKI bæta /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Leggðu til

Fékkst PleumRouter til að virka með tóli sem ekki er taldar upp hér? PR þiggjast — bættu við hluta með **prófaðri** stillingabút (grunnslóð, lykil-umhverfisbreyta, líkana-auðkenni-snið og allar gildrur).

## Leyfi

[MIT](LICENSE)
