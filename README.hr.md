<div align="center">

# How to use PleumRouter

**Jedan API ključ za 480+ AI modela — OpenAI-kompatibilan, naplaćuje se u KRW.**

[Web](https://pleum.ai) · [Dokumentacija](https://pleum.ai/docs) · [Modeli](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter je AI gateway izgrađen za korejsko tržište: jedan ključ (`plm_…`), jedan osnovni URL, 480+ modela od 65 pružatelja — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE i više. Govori protokolima **OpenAI Chat Completions**, **Anthropic Messages** i **OpenAI Responses**, tako da se gotovo svaki agent za kodiranje, IDE plugin i SDK povezuju promjenom jedne linije konfiguracije. Tekst, ugrađivanja, slika, govor i video prolaze kroz isti ključ.

**Zašto PleumRouter?** Umjesto da žonglirate stranim kreditnim karticama i USD računima po pružatelju, jednom **dopunite KRW kredit**, a svaki model — OpenAI, Anthropic, Google i još 62 — vuče iz istog salda, uz dostupne korejske porezne fakture (세금계산서, korejski porezni račun). Pri registraciji dobivate **₩1,000 besplatnog kredita**; vaša prva dopuna otključava **bonus od ₩5,000**. Korejska PIPA usklađenost (južnokorejski zakon o privatnosti) ugrađena je unaprijed.

Ovaj repozitorij prikuplja **potvrđene recepte za integraciju**. Svaki isječak u nastavku testiran je na živu gateway.

## Početak

1. [Registrirajte se](https://pleum.ai/signup) → Nadzorna ploča → **API Keys** → izdajte ključ (počinje s `plm_`).
2. Usmjerite svoj alat na osnovni URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Neki agenti (OpenCode, Crush) čitaju PLEUM_API_KEY — isti ključ, postavite oba.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Ispitni test:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Pri registraciji dobivate ₩1,000 besplatnog kredita i ₩5,000 bonusa pri prvoj dopuni.

## Integracije

| Kategorija | Alati |
|---|---|
| [⚡ Pokretač jednom naredbom](#-pleum-cli--najbrži-put) | `pleum` CLI |
| [🤖 Terminalni agenti za kodiranje](#-terminal--cli-agenti) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI agenti](#-ide--gui-agenti) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK-ovi](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodalni API](#-multimodalno--slika--audio--video) | Slike, TTS, STT, Video, Ugrađivanja |
| [🔌 Sve ostalo](#-više-agenata) | ID-jevi u OpenRouter formatu, LiteLLM proxy, 15+ dodatnih agenata |

---

## ⚡ pleum CLI — najbrži put

Službeni CLI pokreće vašeg omiljenog agenta već povezanog s PleumRouterom. Bez diranja konfiguracijskih datoteka.

```bash
npm install -g pleumrouter        # ili: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # prijava kroz preglednik, ključ automatski izdan i spremljen
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminalni chat REPL
pleum models                      # ispiši sve modele s cijenama
```

Podržano za auto-pokretanje: `claude` · `aider` · `codex` · `goose` · `openhands` (plus isječci konfiguracije za `opencode` · `crush`). Vaše postojeće konfiguracije alata se nikada ne mijenjaju.

---

## 🤖 Terminal / CLI agenti

### Claude Code (Anthropic-kompatibilan)

Claude Code i alati Claude Agent SDK povezuju se preko Anthropic-kompatibilnog `/v1/messages` krajnje točke.

```bash
# ANTHROPIC_BASE_URL je ROOT (bez /v1) — CLI sam dodaje /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Službeni CLI preferira ANTHROPIC_API_KEY; postavite oba radi sigurnosti.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Nemojte** stavljati `/v1` u `ANTHROPIC_BASE_URL` — postat će `/v1/v1/messages` i neće uspjeti. Pozivi alata i streaming rade od kra do kra, čak i kada se usmjeravaju na OpenAI-kompatibilne modele.

### Codex CLI (Responses API)

Codex se povezuje preko OpenAI Responses API-ja (`/v1/responses`); putanja Chat Completions uklonjena je iz Codexa u veljači 2026.

```toml
# ~/.codex/config.toml
# model / model_provider su ključevi na razini document-root (mora biti iznad [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex dodaje /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex podržava samo Responses API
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
// opencode.json   (ili: /connect → Other)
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

# Goose / OpenHands: prefiksirajte id modela s openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

Uzvodni Gemini CLI ima slabu podršku za vanjske OpenAI-kompatibilne krajnje točke; možda će vam trebati OpenAI-kompatibilni omotač ili fork.

---

## 🖥 IDE / GUI agenti

### Cline · Roo Code · Kilo Code · Cursor

Odaberite **OpenAI Compatible** (ili **Custom OpenAI**) kao pružatelja i zalijepite:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Uvijek koristite **OpenAI Compatible utor** — namjenski OpenRouter unos tvrdo je kodiran na openrouter.ai i neće uspjeti. **Cursor** zahtijeva `/v1` u osnovnom URL-u i neprazno polje ključa. **Kilo Code** ima poznati problem (#681) gdje se prilagođeni osnovni URL ne prosljeđuje u popis modela — unesite ID modela ručno.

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

Sa `model: AUTODETECT` Continue automatski povlači popis modela.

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

Nazivi polja mogu se razlikovati ovisno o verziji Zeda — provjerite Zed dokumentaciju.

---

## 📦 SDK-ovi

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
    base_url="https://router.pleum.ai",   # root, bez /v1 — SDK dodaje /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # bilo koji PleumRouter model radi
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodalno — slika · audio · video

Sve modalitete su OpenAI-kompatibilne HTTP krajnje točke na istom ključu. Odaberite model koji podržava modalitet s [`GET /v1/models`](https://pleum.ai/models).

```bash
# Generiranje slike
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Tekst-u-govor (vraća audio bajtove; trošak u X-Cost-Krw zaglavlju)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Govor-u-tekst (multipart učitavanje)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Generiranje videa je asinkrono: POST vraća job_id, zatim anketirajte GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Površina API-ja

| Krajnja točka | Protokol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, alati, vid) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Generiranje slika |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asinkroni video |
| `GET /v1/models` | Katalog modela (javni) |
| `GET /v1/credits` | Saldo |

---

## 🔌 Više agenata

Većina agenata koji ovdje nisu navedeni radi isto — postavite OpenAI-kompatibilni osnovni URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** i više.

Preko Anthropic-kompatibilnog `/v1/messages`: **claude-code-router** se također povezuje pomoću `ANTHROPIC_BASE_URL`.

**ID-jevi modela**: pronađite ih na `GET /v1/models` ili na [stranici modela](https://pleum.ai/models). Cline, Continue, OpenCode i drugi automatski povlače popis. ID-jevi u OpenRouter formatu (`openai/gpt-4.1`) automatski se pretvaraju.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent i gptme temelje se na LiteLLM-u i povezuju se izravno — ali ako zadržite LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ prefiks → OpenAI-kompatibilna ruta
      api_base: https://router.pleum.ai/v1           # NEMOJTE dodati /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Doprinos

Jeste li pokrenuli PleumRouter s alatom koji nije ovdje naveden? PR su dobrodošli — dodajte odjeljak s **testiranim** konfiguracijskim isječkom (osnovni URL, env varijabla ključa, format ID-ja modela i sve zamke).

## Licenca

[MIT](LICENSE)
