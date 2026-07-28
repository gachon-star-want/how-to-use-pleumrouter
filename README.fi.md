<div align="center">

# How to use PleumRouter

**Yksi API-avain 480+ tekoälymalliin — OpenAI-yhteensopiva, laskutetaan KRW:ssä.**

[Verkkosivusto](https://pleum.ai) · [Dokumentaatio](https://pleum.ai/docs) · [Mallit](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter on korealaiselle markkinalle rakennettu tekoäly-yhdyskäytävä: yksi avain (`plm_…`), yksi perus-URL, 480+ mallia 65 tarjoajalta — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE ja paljon muuta. Se puhuu **OpenAI Chat Completions**-, **Anthropic Messages**- ja **OpenAI Responses** -rajapintoja, joten melkein mikä tahansa koodausagentti, IDE-liitännäinen tai SDK yhdistää yhden rivin asetusmuutoksella. Teksti, embeddings, kuva, puhe ja video kulkevat kaikki saman avaimen läpi.

**Miksi PleumRouter?** Sen sijaan, että jongleroisit ulkomaisia luottokortteja ja USD-laskuja per tarjoaja, lataat **KRW-krediitin kerran**, ja jokainen malli — OpenAI, Anthropic, Google ja 62 muuta — vetää samasta saldosta, korealaiset verolaskut (세금계산서, korealainen verokuitti) saatavilla. Rekisteröityessäsi saat **₩1,000 ilmaista krediittiä**; ensimmäinen latauksesi avaa **₩5,000-bonuksen**. Korean PIPA-vaatimustenmukaisuus (eteläkorealainen yksityisyydensuojalaki) on sisäänrakennettu.

Tämä repo kokoaa **todennettuja integraatio-ohjeita**. Jokainen alla oleva koodinpätkä on testattu tuotantoyhdyskäytävää vastaan.

## Käynnistys

1. [Rekisteröidy](https://pleum.ai/signup) → Hallintapaneeli → **API Keys** → luo avain (alkaa `plm_`).
2. Osoita työkalusi perus-URL:ään:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Jotkin agentit (OpenCode, Crush) lukevat PLEUM_API_KEY — sama avain, aseta molemmat.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Savutesti:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Saat ₩1,000 ilmaista krediittiä rekisteröityessäsi ja ₩5,000-bonuksen ensimmäisestä latauksestasi.

## Integraatiot

| Luokka | Työkalut |
|---|---|
| [⚡ Yhden komennon käynnistin](#-pleum-cli--nopein-tie) | `pleum` CLI |
| [🤖 Päätteen koodausagentit](#-terminal--cli-agentit) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI-agentit](#-ide--gui-agentit) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK:t](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodaalinen API](#-multimodaalinen--kuva--ääni--video) | Kuvat, TTS, STT, Video, Embeddings |
| [🔌 Kaikki muu](#-lisää-agentteja) | OpenRouter-muotoiset ID:t, LiteLLM-proxy, 15+ lisää agentteja |

---

## ⚡ pleum CLI — nopein tie

Virallinen CLI käynnistää suosikkiagenttisi jo yhdistettynä PleumRouteriin. Yhtään asetustiedostoa ei kosketa.

```bash
npm install -g pleumrouter        # tai: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # selainkirjautuminen, avain luodaan & tallennetaan automaattisesti
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # päätteen chat-REPL
pleum models                      # listaa kaikki mallit hinnoilla
```

Tukea automaattiseen käynnistykseen: `claude` · `aider` · `codex` · `goose` · `openhands` (sekä asetukset `opencode` · `crush`). Nykyisiä työkaluasetuksiasi ei muuteta koskaan.

---

## 🤖 Pääte / CLI-agentit

### Claude Code (Anthropic-yhteensopiva)

Claude Code ja Claude Agent SDK -työkalut yhdistävät Anthropic-yhteensopivan `/v1/messages`-päätepisteen kautta.

```bash
# ANTHROPIC_BASE_URL on ROOT (ilman /v1) — CLI lisää /v1/messages itse.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Virallinen CLI suosii ANTHROPIC_API_KEY; aseta molemmat varmuuden vuoksi.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Älä** laita `/v1`:tä `ANTHROPIC_BASE_URL`:een — siitä tulee `/v1/v1/messages` ja se epäonnistuu. Työkalukutsut ja striimaus toimivat päästä päähän, silloinkin kun reititetään OpenAI-yhteensopiviin malleihin.

### Codex CLI (Responses API)

Codex yhdistää OpenAI Responses -rajapinnan (`/v1/responses`) kautta; Chat Completions -polku poistettiin Codexista helmikuussa 2026.

```toml
# ~/.codex/config.toml
# model / model_provider ovat document-root-avaimia (täytyy olla [table]:n yläpuolella).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex lisää /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex tukee vain Responses API:a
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
// opencode.json   (tai: /connect → Other)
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

# Goose / OpenHands: etuliitä mallin id openai/-alkuiseksi
#   model = openai/gpt-4.1
```

### Gemini CLI

Ylävirran Gemini CLI tukee ulkoisia OpenAI-yhteensopivia päätepisteitä heikosti; saatat tarvita OpenAI-yhteensopivan kääreen tai fork-kopion.

---

## 🖥 IDE / GUI-agentit

### Cline · Roo Code · Kilo Code · Cursor

Valitse **OpenAI Compatible** (tai **Custom OpenAI**) tarjoajaksi ja liitä:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Käytä aina **OpenAI Compatible -paikkaa** — varatun OpenRouter-kohdan on kovakoodattu openrouter.ai:hin ja se epäonnistuu. **Cursor** vaatii `/v1`:n perus-URL:iin ja ei-tyhjän avainkentän. **Kilo Code**:ssa on tunnettu ongelma (#681), jossa mukautettua perus-URL:ää ei välitetä malliluetteloon — syötä mallin ID manuaalisesti.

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

Asetuksella `model: AUTODETECT` Continue hakee malliluettelon automaattisesti.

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

Kenttien nimet voivat vaihdella Zed-version mukaan — tarkista Zedin dokumentaatio.

---

## 📦 SDK:t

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
    base_url="https://router.pleum.ai",   # root, ilman /v1 — SDK lisää /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # mikä tahansa PleumRouter-malli toimii
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodaalinen — kuva · ääni · video

Kaikki modaalisuudet ovat OpenAI-yhteensopivia HTTP-päätepisteitä samalla avaimella. Valitse modaalisuutta tukeva malli [`GET /v1/models`](https://pleum.ai/models) -luettelosta.

```bash
# Kuvanluonti
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Tekstistä puheeksi (palauttaa äänibytem; hinta X-Cost-Krw-otsakkeessa)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Puheesta tekstiksi (multipart-lataus)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Videonluonti on asynkronista: POST palauttaa job_id:n, sen jälkeen kysyt GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API-pinta

| Päätepiste | Protokolla |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (striimaus, työkalut, visio) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Kuvanluonti |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynkroninen video |
| `GET /v1/models` | Malliluettelo (julkinen) |
| `GET /v1/credits` | Saldo |

---

## 🔌 Lisää agentteja

Useimmat tässä listaamattomat agentit toimivat samalla tavalla — aseta OpenAI-yhteensopiva perus-URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ja paljon muuta.

Anthropic-yhteensopivan `/v1/messages`-päätepisteen kautta: **claude-code-router** yhdistää myös `ANTHROPIC_BASE_URL`-muuttujalla.

**Mallien ID:t**: löydät ne `GET /v1/models` -päätepisteestä tai [mallisivulta](https://pleum.ai/models). Cline, Continue, OpenCode ja muut hakavat luettelon automaattisesti. OpenRouter-muotoiset ID:t (`openai/gpt-4.1`) muunnetaan automaattisesti.

**LiteLLM-proxy** (Aider, OpenHands, Open Interpreter, SWE-agent ja gptme ovat LiteLLM-pohjaisia ja yhdistävät suoraan — mutta jos pidät LiteLLM-proxyn):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/-etuliite → OpenAI-yhteensopiva reitti
      api_base: https://router.pleum.ai/v1           # ÄLÄ lisää /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Osallistu

Saiko PleumRouter toimimaan työkalun kanssa, jota ei ole listattu täällä? PR:t tervetulleita — lisää osio **testatulla** asetussnipellä (perus-URL, avain-ympäristömuuttuja, mallin ID -muoto ja mahdolliset sudenkuopat).

## Lisenssi

[MIT](LICENSE)
