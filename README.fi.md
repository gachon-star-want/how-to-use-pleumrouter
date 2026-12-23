<div align="center">

# How to use PleumRouter

**Yksi API-avain 350+ tekoälymalliin — OpenAI-yhteensopiva, laskutetaan KRW:ssä.**

[Verkkosivusto](https://router.pleum.ai) · [Dokumentaatio](https://router.pleum.ai/docs) · [Mallit](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter on korealaiselle markkinalle rakennettu tekoäly-yhdyskäytävä: yksi avain (`plm_…`), yksi perus-URL, 350+ mallia — GPT, Claude, Gemini, DeepSeek, Qwen, Solar ja paljon muuta. Se puhuu **OpenAI Chat Completions**-, **OpenAI Responses**-, **Anthropic Messages**- ja **Google Gemini** -rajapintoja, joten melkein mikä tahansa koodausagentti, IDE-liitännäinen tai SDK yhdistää pienellä asetusmuutoksella. Teksti, embeddings, kuva, puhe, musiikki, video ja 3D kulkevat kaikki saman avaimen läpi.

**Miksi PleumRouter?** Sen sijaan, että jongleroisit ulkomaisia luottokortteja ja USD-laskuja per tarjoaja, lataat **KRW-krediitin kerran**, ja jokainen malli vetää samasta saldosta. Mallien hinnoissa ei ole lisäkatetta eikä kuukausimaksua ole; alustamaksu veloitetaan latauksen yhteydessä. Korealaiset verolaskut (세금계산서) myönnetään pyynnöstä yritysvarmennuksen jälkeen, ja PII-peittäminen voidaan ottaa käyttöön API-avainkohtaisesti.

Tämä repo kokoaa integraatio-ohjeita, jotka noudattavat [virallista cookbookia](https://router.pleum.ai/docs/cookbook). Viimeksi tarkistettu dokumentaatiota ja ajantasaista malliluetteloa vastaan: 2026-12-22.

> ⚠️ API-isäntä on `apirouter.pleum.ai`. Jos olet määrittänyt työkalun vanhalla perus-URL:llä `router.pleum.ai/v1`, vaihda se.

## Käynnistys

1. [Rekisteröidy](https://router.pleum.ai/signup) → Hallintapaneeli → **API Keys** → luo avain (alkaa `plm_`).
2. Osoita työkalusi perus-URL:ään:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Jotkin työkalut lukevat sen sijaan OPENAI_BASE_URL — sama arvo, aseta molemmat.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Savutesti:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Voimassa olevat maksut ja rekisteröitymisbonukset löytyvät [hinnoittelusivulta](https://router.pleum.ai/docs/pricing).

## Integraatiot

| Luokka | Työkalut |
|---|---|
| [⚡ Yhden komennon käynnistin](#cli) | `pleum` CLI |
| [🤖 Päätteen koodausagentit](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI-agentit](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK:t](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodaalinen API](#multimodal) | Kuvat, TTS, STT, Video, Embeddings |
| [🔌 Kaikki muu](#more) | OpenRouter-muotoiset ID:t, LiteLLM-proxy, 15+ lisää agentteja |

---

## <a id="cli"></a>⚡ pleum CLI — nopein tie

Virallinen CLI käynnistää suosikkiagenttisi jo yhdistettynä PleumRouteriin.

```bash
npm install -g pleumrouter        # tai: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # selainkirjautuminen (SSH/CI: pleum login --device)
pleum claude                      # myös: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # päätteen chat-REPL
pleum models                      # listaa kaikki mallit hinnoilla
```

Tukea automaattiseen käynnistykseen: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` käyttää asetuksiaan vain kyseisessä ajossa. Ainoa poikkeus on Antigravity (`agy`): sen `settings.json` muutetaan ajon ajaksi ja palautetaan lopetettaessa.

---

## <a id="terminal"></a>🤖 Pääte / CLI-agentit

### Claude Code (Anthropic-yhteensopiva)

Claude Code ja Claude Agent SDK -työkalut yhdistävät Anthropic-yhteensopivan `/v1/messages`-päätepisteen kautta.

```bash
# ANTHROPIC_BASE_URL on ROOT (ilman /v1) — CLI lisää /v1/messages itse.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # on oltava nimenomaisesti tyhjä

claude --model claude-sonnet-5
```

Jos olit aiemmin kirjautunut Claude Codeen, suorita `/logout` kerran, käynnistä se uudelleen ja tarkista perus-URL komennolla `/status`.

> ⚠️ **Älä** laita `/v1`:tä `ANTHROPIC_BASE_URL`:een — siitä tulee `/v1/v1/messages` ja se epäonnistuu. Työkalukutsut ja striimaus toimivat päästä päähän, silloinkin kun reititetään OpenAI-yhteensopiviin malleihin.

### Codex CLI (Responses API)

Codex yhdistää OpenAI Responses -rajapinnan (`/v1/responses`) kautta; Chat Completions -polku poistettiin Codexista helmikuussa 2026.

```toml
# ~/.codex/config.toml
# model / model_provider ovat document-root-avaimia (täytyy olla [table]:n yläpuolella).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex lisää /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex tukee vain Responses API:a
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
// opencode.json   (tai: /connect → Other)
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

# Vain Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: etuliitä mallin id openai/-alkuiseksi
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Molemmat käyttävät Googlen natiivia `/v1beta`-muotoa, joten perus-URL on juuri ilman `/v1beta`-osaa.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ohittaa avaimen, ellei `~/.gemini/antigravity-cli/settings.json` sisällä `"modelProvider": "gemini"`. `pleum agy` hoitaa tämän puolestasi.

---

## <a id="ide"></a>🖥 IDE / GUI-agentit

### Cline · Roo Code · Kilo Code · Cursor

Valitse **OpenAI Compatible** (tai **Custom OpenAI**) tarjoajaksi ja liitä:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Käytä aina **OpenAI Compatible -paikkaa** — erillinen OpenRouter-kohta on kovakoodattu openrouter.ai:hin ja se epäonnistuu. **Cursor** vaatii `/v1`:n perus-URL:iin ja ei-tyhjän avainkentän. **Kilo Code**: jos malliluettelo pysyy tyhjänä, syötä mallin ID manuaalisesti.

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

Asetuksella `model: AUTODETECT` Continue hakee malliluettelon automaattisesti.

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

Kenttien nimet voivat vaihdella Zed-version mukaan — tarkista Zedin dokumentaatio.

### Claude Desktop · Codex Desktop

**Codex Desktop**: suorita `pleum wire codex`. Se kirjoittaa erillisen avaimen ja PleumRouter-tarjoajan tiedostoon `~/.codex/config.toml`, minkä jälkeen Codexin käyttö veloitetaan PleumRouter-krediitistäsi, kunnes suoritat `pleum unwire codex`.

**Claude Desktop**: ota Developer Mode käyttöön (Help → Troubleshooting → Enable Developer Mode), avaa Developer → Configure Third-Party Inference ja syötä:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Täydet oppaat: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK:t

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
    base_url="https://apirouter.pleum.ai",   # root, ilman /v1 — SDK lisää /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodaalinen — kuva · ääni · video

Nämä päätepisteet käyttävät samaa avainta. Polut noudattavat OpenAI:ta silloin, kun vastaava on olemassa, mutta hyväksytyt parametrit riippuvat mallista — katso [API-viite](https://router.pleum.ai/docs/api). Muita malleja kuhunkin modaliteettiin löydät kohdasta [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Kuvanluonti
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Tekstistä puheeksi (palauttaa äänibytem; hinta X-Cost-Krw-otsakkeessa)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Puheesta tekstiksi (multipart-lataus)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Videonluonti on asynkronista: POST palauttaa job_id:n, sen jälkeen kysyt GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API-pinta

| Päätepiste | Protokolla |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (striimaus, työkalut, visio) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Kuvanluonti · muokkaus |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asynkroninen musiikki |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynkroninen video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asynkroninen 3D |
| `GET /v1/models` | Malliluettelo (julkinen) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Lisää agentteja

Useimmat tässä listaamattomat agentit toimivat samalla tavalla — aseta OpenAI-yhteensopiva perus-URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ja paljon muuta.

Anthropic-yhteensopivan `/v1/messages`-päätepisteen kautta: **claude-code-router** yhdistää myös `ANTHROPIC_BASE_URL`-muuttujalla.

**Mallien ID:t**: löydät ne `GET /v1/models` -päätepisteestä tai [mallisivulta](https://router.pleum.ai/models). Continue hakee luettelon automaattisesti; OpenCode ja jotkin muut vaativat, että mallit kirjoitetaan niiden asetustiedostoon. OpenRouter-muotoiset ID:t (`openai/gpt-5.5`) muunnetaan automaattisesti.

**LiteLLM-proxy** (Aider, OpenHands, Open Interpreter, SWE-agent ja gptme ovat LiteLLM-pohjaisia ja yhdistävät suoraan — mutta jos pidät LiteLLM-proxyn):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/-etuliite → OpenAI-yhteensopiva reitti
      api_base: https://apirouter.pleum.ai/v1        # ÄLÄ lisää /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Osallistu

Saiko PleumRouter toimimaan työkalun kanssa, jota ei ole listattu täällä? PR:t tervetulleita — lisää osio **testatulla** asetussnipellä (perus-URL, avain-ympäristömuuttuja, mallin ID -muoto ja mahdolliset sudenkuopat).

## Lisenssi

[MIT](LICENSE)
