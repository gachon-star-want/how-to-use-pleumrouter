<div align="center">

# How to use PleumRouter

**Jeden API kľúč pre 480+ AI modelov — kompatibilný s OpenAI, fakturované v KRW.**

[Web](https://pleum.ai) · [Dokumentácia](https://pleum.ai/docs) · [Modely](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter je AI brána postavená pre kórejský trh: jeden kľúč (`plm_…`), jedna základná URL, 480+ modelov od 65 poskytovateľov — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE a ďalšie. Hovorí protokolmi **OpenAI Chat Completions**, **Anthropic Messages** a **OpenAI Responses**, takže takmer každý kódovací agent, IDE plugin a SDK sa pripojí zmenou jedného riadku konfigurácie. Text, embeddingy, obrázky, reč aj video idú cez rovnaký kľúč.

**Prečo PleumRouter?** Namiesto žonglovania so zahraničnými kreditnými kartami a USD faktúrami pri každom poskytovateľovi si **raz dobijete KRW kredit** a každý model — OpenAI, Anthropic, Google a 62 ďalších — čerpá z rovnakého zostatku, pričom sú k dispozícii kórejské daňové faktúry (세금계산서, kórejský daňový doklad). Pri registrácii dostanete **₩1,000 zadarmo**; vaše prvé dobitie odomkne **bonus ₩5,000**. Kórejská zhoda s PIPA (juhokórejský zákon o ochrane osobných údajov) je zabudovaná.

Tento repozitár zhromažďuje **overené integračné recepty**. Každý úryvok nižšie je otestovaný voči živej bráne.

## Začíname

1. [Registrácia](https://pleum.ai/signup) → Nástenka → **API Keys** → vystavte kľúč (začína `plm_`).
2. Nasmerujte svoj nástroj na základnú URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Niektorí agenti (OpenCode, Crush) čítajú PLEUM_API_KEY — rovnaký kľúč, nastavte oba.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Skúšobné volanie:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Pri registrácii dostanete ₩1,000 zadarmo a bonus ₩5,000 pri prvom dobití.

## Integrácie

| Kategória | Nástroje |
|---|---|
| [⚡ Spúšťač jedným príkazom](#-pleum-cli--najrýchlejšia-cesta) | `pleum` CLI |
| [🤖 Termináloví kódovací agenti](#-terminál--cli-agenti) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI agenti](#-ide--gui-agenti) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodálne API](#-multimodálne--obrázok--zvuk--video) | Obrázky, TTS, STT, Video, Embeddingy |
| [🔌 Všetko ostatné](#-viac-agentov) | ID vo formáte OpenRouter, LiteLLM proxy, 15+ ďalších agentov |

---

## ⚡ pleum CLI — najrýchlejšia cesta

Oficiálne CLI spustí vášho obľúbeného agenta už prepojeného s PleumRouter. Žiadne zásahy do konfiguračných súborov.

```bash
npm install -g pleumrouter        # alebo: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # prihlásenie cez prehliadač, kľúč automaticky vydaný a uložený
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminálový chat REPL
pleum models                      # výpis všetkých modelov vrátane cien
```

Podporované pre auto-spúšťanie: `claude` · `aider` · `codex` · `goose` · `openhands` (plus konfiguračné úryvky pre `opencode` · `crush`). Vaše súčasné konfigurácie nástrojov sa nikdy nemenia.

---

## 🤖 Terminál / CLI agenti

### Claude Code (kompatibilný s Anthropic)

Claude Code a nástroje Claude Agent SDK sa pripájajú cez Anthropic-kompatibilný endpoint `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL je ROOT (bez /v1) — CLI si samo pridá /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Oficiálne CLI preferuje ANTHROPIC_API_KEY; nastavte obe pre istotu.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Nedávajte** `/v1` do `ANTHROPIC_BASE_URL` — vznikne `/v1/v1/messages` a volanie zlyhá. Volania nástrojov a streamovanie fungujú celú cestu, aj pri smerovaní na modely kompatibilné s OpenAI.

### Codex CLI (Responses API)

Codex sa pripája cez OpenAI Responses API (`/v1/responses`); cesta Chat Completions bola z Codexu odstránená vo februári 2026.

```toml
# ~/.codex/config.toml
# model / model_provider sú kľúče na úrovni document-root (musia byť nad [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex pridá /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex podporuje iba Responses API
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
// opencode.json   (alebo: /connect → Other)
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

# Goose / OpenHands: pridajte k ID modelu prefix openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

Pôvodné Gemini CLI má slabú podporu externých OpenAI-kompatibilných endpointov; možno budete potrebovať OpenAI-kompatibilný obal alebo fork.

---

## 🖥 IDE / GUI agenti

### Cline · Roo Code · Kilo Code · Cursor

Vyberte **OpenAI Compatible** (alebo **Custom OpenAI**) ako poskytovateľa a vložte:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Vždy použite **OpenAI Compatible slot** — vyhradená položka OpenRouter je natvrdo previazaná s openrouter.ai a zlyhá. **Cursor** vyžaduje `/v1` v základnej URL a neprázdne pole kľúča. **Kilo Code** má známy problém (#681), kedy sa vlastná základná URL neprenáša do výpisu modelov — zadajte ID modelu ručne.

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

S `model: AUTODETECT` Continue stiahne zoznam modelov automaticky.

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

Názvy polí sa môžu líšiť podľa verzie Zed — skontrolujte dokumentáciu Zed.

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
    base_url="https://router.pleum.ai",   # root, bez /v1 — SDK pridá /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # funguje akýkoľvek model PleumRouter
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodálne — obrázok · zvuk · video

Všetky modalit y sú OpenAI-kompatibilné HTTP endpointy s rovnakým kľúčom. Vyberte model, ktorý modalitu podporuje, z [`GET /v1/models`](https://pleum.ai/models).

```bash
# Generovanie obrázka
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Prevod textu na reč (vráti zvukové bajty; cena v hlavičke X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Prevod reči na text (multipart upload)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Generovanie videa je asynchrónne: POST vráti job_id, potom sa dotazujete GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Povrch API

| Endpoint | Protokol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streamovanie, nástroje, videnie) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Generovanie obrázkov |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynchrónne video |
| `GET /v1/models` | Katalóg modelov (verejný) |
| `GET /v1/credits` | Zostatok |

---

## 🔌 Viac agentov

Väčšina agentov, ktorí tu nie sú vymenovaní, funguje rovnako — nastavte OpenAI-kompatibilnú základnú URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** a ďalší.

Cez Anthropic-kompatibilný `/v1/messages`: **claude-code-router** sa pripojí tiež pomocou `ANTHROPIC_BASE_URL`.

**ID modelov**: nájdete ich v `GET /v1/models` alebo na [stránke modelov](https://pleum.ai/models). Cline, Continue, OpenCode a ďalšie stiahnu zoznam automaticky. ID vo formáte OpenRouter (`openai/gpt-4.1`) sa konvertujú automaticky.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent a gptme sú postavení na LiteLLM a pripájajú sa priamo — ale ak používate proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # prefix openai/ → OpenAI-kompatibilná cesta
      api_base: https://router.pleum.ai/v1           # NEpridávajte /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Prispievanie

Rozchodili ste PleumRouter s nástrojom, ktorý tu nie je vymenovaný? PR vítame — pridajte sekciu s **otestovaným** konfiguračným úryvkom (základná URL, premenná s kľúčom, formát ID modelu a prípadné úskalia).

## Licencia

[MIT](LICENSE)
