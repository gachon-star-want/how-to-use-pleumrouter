<div align="center">

# How to use PleumRouter

**En API-ključ za 480+ AI-modelov — združljiv z OpenAI, zaračunava se v KRW.**

[Spletišče](https://pleum.ai) · [Dokumentacija](https://pleum.ai/docs) · [Modeli](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter je AI prehod, zgrajen za korejski trg: en ključ (`plm_…`), en osnovni URL, 480+ modelov od 65 ponudnikov — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE in več. Govori protokole **OpenAI Chat Completions**, **Anthropic Messages** in **OpenAI Responses**, tako da se skoraj vsak agent za kodiranje, vtičnik IDE in SDK poveže s spremembo ene vrstice konfiguracije. Besedilo, vdelave, slika, govor in video tečejo skozi isti ključ.

**Zakaj PleumRouter?** Namesto da žonglirate s tujimi kreditnimi karticami in računi v USD pri vsakem ponudniku, **enkrat napolnite KRW-kredit**, vsak model — OpenAI, Anthropic, Google in še 62 drugih — pa črpa iz istega stanja, pri čemer so na voljo korejski davčni računi (세금계산서, korejski davčni dokument). Ob registraciji prejmete **₩1,000 brezplačnega kredita**; vaša prva polnitev odklene **bonus ₩5,000**. Korejska skladnost s PIPA (južnokorejski zakon o varstvu zasebnosti) je vgrajena.

Ta shramba zbira **preverjene recepte za integracijo**. Vsak izrezek spodaj je preizkušen na živem prehodu.

## Začetek

1. [Registrirajte se](https://pleum.ai/signup) → Nadzorna plošča → **API Keys** → izstavite ključ (začne se z `plm_`).
2. Usmerite svoje orodje na osnovni URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Nekateri agenti (OpenCode, Crush) berejo PLEUM_API_KEY — isti ključ, nastavite oba.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Preizkusni klic:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Ob registraciji prejmete ₩1,000 brezplačnega kredita in ₩5,000 bonusa ob prvi polnitvi.

## Integracije

| Kategorija | Orodja |
|---|---|
| [⚡ Zaganjalnik z enim ukazom](#-pleum-cli--najhitrejša-pot) | `pleum` CLI |
| [🤖 Terminalni agenti za kodiranje](#-terminal--cli-agenti) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI agenti](#-ide--gui-agenti) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK-ji](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodalni API](#-multimodalno--slika--zvok--video) | Slike, TTS, STT, Video, Vdelave |
| [🔌 Vse ostalo](#-več-agentov) | ID-ji v obliki OpenRouter, LiteLLM proxy, 15+ dodatnih agentov |

---

## ⚡ pleum CLI — najhitrejša pot

Uradni CLI zažene vašega najljubšega agenta, ki je že povezan s PleumRouterjem. Brez poseganja v konfiguracijske datoteke.

```bash
npm install -g pleumrouter        # ali: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # prijava prek brskalnika, ključ samodejno izstavljen in shranjen
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminalni klepet REPL
pleum models                      # izpiši vse modele s cenami
```

Podprto za samodejni zagon: `claude` · `aider` · `codex` · `goose` · `openhands` (ter konfiguracijski izrezki za `opencode` · `crush`). Vaše obstoječe konfiguracije orodij se nikoli ne spremenijo.

---

## 🤖 Terminal / CLI agenti

### Claude Code (združljiv z Anthropic)

Claude Code in orodja Claude Agent SDK se povezujejo prek končne točke, združljive z Anthropic: `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL je ROOT (brez /v1) — CLI sam doda /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Uradni CLI daje prednost ANTHROPIC_API_KEY; za varnost nastavite oba.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Ne** dajajte `/v1` v `ANTHROPIC_BASE_URL` — nastalo bo `/v1/v1/messages` in klic bo spodletel. Klici orodij in pretočnost delujejo od konca do konca, tudi ko usmerjate na modele, združljive z OpenAI.

### Codex CLI (Responses API)

Codex se povezuje prek OpenAI Responses API (`/v1/responses`); pot Chat Completions je bila iz Codexa odstranjena februarja 2026.

```toml
# ~/.codex/config.toml
# model / model_provider sta ključa na ravni document-root (morata biti nad [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex doda /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex podpira samo Responses API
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
// opencode.json   (ali: /connect → Other)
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

# Goose / OpenHands: dodajte predpono openai/ ID-ju modela
#   model = openai/gpt-4.1
```

### Gemini CLI

Izvirni Gemini CLI ima šibko podporo za zunanje končne točke, združljive z OpenAI; morda boste potrebovali ovojnico, združljivo z OpenAI, ali razcep (fork).

---

## 🖥 IDE / GUI agenti

### Cline · Roo Code · Kilo Code · Cursor

Izberite **OpenAI Compatible** (ali **Custom OpenAI**) kot ponudnika in prilepite:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Vedno uporabite **režo OpenAI Compatible** — namenski vnos OpenRouter je trdo kodiran na openrouter.ai in bo spodletel. **Cursor** zahteva `/v1` v osnovnem URL-ju in neprazno polje ključa. **Kilo Code** ima znano težavo (#681), pri kateri se lastni osnovni URL ne posreduje v seznam modelov — ročno vnesite ID modela.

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

Z `model: AUTODETECT` Continue samodejno pridobi seznam modelov.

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

Imena polj se lahko razlikujejo glede na različico Zed — preverite dokumentacijo Zed.

---

## 📦 SDK-ji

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
    base_url="https://router.pleum.ai",   # root, brez /v1 — SDK doda /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # deluje vsak model PleumRouter
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodalno — slika · zvok · video

Vse modalitete so končne točke HTTP, združljive z OpenAI, na istem ključu. Izberite model, ki podpira modaliteto, s seznama [`GET /v1/models`](https://pleum.ai/models).

```bash
# Ustvarjanje slike
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Besedilo-v-govor (vrne zvočne bajte; strošek v glavi X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Govor-v-besedilo (prenos več delov / multipart)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Ustvarjanje videa je asinhrono: POST vrne job_id, nato anketirajte GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Površina API

| Končna točka | Protokol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (pretočnost, orodja, vid) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Ustvarjanje slik |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asinhroni video |
| `GET /v1/models` | Katalog modelov (javni) |
| `GET /v1/credits` | Stanje |

---

## 🔌 Več agentov

Večina agentov, ki tukaj niso navedeni, deluje enako — nastavite osnovni URL, združljiv z OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** in več.

Prek končne točke, združljive z Anthropic `/v1/messages`: **claude-code-router** se poveže tudi z `ANTHROPIC_BASE_URL`.

**ID-ji modelov**: poiščite jih na `GET /v1/models` ali na [strani modelov](https://pleum.ai/models). Cline, Continue, OpenCode in drugi samodejno pridobijo seznam. ID-ji v obliki OpenRouter (`openai/gpt-4.1`) se samodejno pretvorijo.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent in gptme temeljijo na LiteLLM in se povezujejo neposredno — toda če obdržite proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # predpona openai/ → OpenAI-združljiva pot
      api_base: https://router.pleum.ai/v1           # NE dodajajte /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Prispevanje

Ali ste zagnali PleumRouter z orodjem, ki tukaj ni navedeno? PR so dobrodošli — dodajte razdelek z **preizkušenim** konfiguracijskim izrezkom (osnovni URL, env spremenljivka ključa, oblika ID-ja modela in morebitne pasti).

## Licenca

[MIT](LICENSE)
