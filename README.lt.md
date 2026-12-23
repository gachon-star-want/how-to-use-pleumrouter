<div align="center">

# Kaip naudotis PleumRouter

**Vienas API raktas 350+ AI modelių — suderinama su OpenAI, apmokama KRW.**

[Svetainė](https://router.pleum.ai) · [Dokumentacija](https://router.pleum.ai/docs) · [Modeliai](https://router.pleum.ai/models) · [Testų aplinka](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter yra AI šliuzas, sukurtas Korėjos rinkai: vienas raktas (`plm_…`), vienas bazinis URL, 350+ modelių — GPT, Claude, Gemini, DeepSeek, Qwen, Solar ir daugiau. Jis kalba **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** ir **Google Gemini** protokolais, todėl beveik bet kuris programavimo agentas, IDE papildinys ir SDK prisijungia nedaug pakeitus konfigūraciją. Tekstas, embedding'ai, vaizdas, kalba, muzika, vaizdo įrašai ir 3D — visi eina per tą patį raktą.

**Kodėl PleumRouter?** Užuot žongliravę užsienio kredito kortelėmis ir USD sąskaitomis kiekvienam tiekėjui, **KRW kreditą papildote vieną kartą** ir kiekvienas modelis naudoja tą patį balansą. Modelių kainoms netaikomas antkainis ir nėra mėnesinio mokesčio; platformos mokestis taikomas papildant. Korėjos mokesčių sąskaitos (세금계산서) išrašomos paprašius po įmonės patvirtinimo, o PII maskavimą galima įjungti kiekvienam API raktui atskirai.

Ši saugykla renka integracijos receptus, atitinkančius [oficialų cookbook](https://router.pleum.ai/docs/cookbook). Paskutinį kartą patikrinta pagal dokumentaciją ir gyvą modelių katalogą: 2026-12-22.

> ⚠️ API serveris yra `apirouter.pleum.ai`. Jei įrankį nustatėte su senu baziniu URL `router.pleum.ai/v1`, pakeiskite jį.

## Pradžia

1. [Užsiregistruokite](https://router.pleum.ai/signup) → Skydelis → **API Keys** → išduokite raktą (prasideda `plm_`).
2. Nukreipkite savo įrankį į bazinį URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Kai kurie įrankiai vietoj to skaito OPENAI_BASE_URL — ta pati reikšmė, nustatykite abu.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Ryšio testas:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Dabartinius mokesčius ir registracijos premijas rasite [kainų puslapyje](https://router.pleum.ai/docs/pricing).

## Integracijos

| Kategorija | Įrankiai |
|---|---|
| [⚡ Paleidimas viena komanda](#cli) | `pleum` CLI |
| [🤖 Terminalo programavimo agentai](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI agentai](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodalinis API](#multimodal) | Vaizdai, TTS, STT, vaizdo įrašas, embedding'ai |
| [🔌 Viskas kita](#more) | OpenRouter stiliaus ID, LiteLLM proxy, dar 15+ agentų |

---

## <a id="cli"></a>⚡ pleum CLI — greičiausias kelias

Oficialus CLI paleidžia jūsų mėgstamą agentą jau prijungtą prie PleumRouter.

```bash
npm install -g pleumrouter        # arba: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # prisijungimas per naršyklę (SSH/CI: pleum login --device)
pleum claude                      # taip pat: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminalo pokalbių REPL
pleum models                      # visų modelių sąrašas su kainomis
```

Automatinis paleidimas palaikomas: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` savo nustatymus taiko tik tam vienam paleidimui. Vienintelė išimtis – Antigravity (`agy`): jo `settings.json` vykdymo metu pakeičiamas ir išeinant atkuriamas.

---

## <a id="terminal"></a>🤖 Terminalo / CLI agentai

### Claude Code (su Anthropic suderinamas)

Claude Code ir Claude Agent SDK įrankiai prisijungia per su Anthropic suderinamą `/v1/messages` galutinį tašką.

```bash
# ANTHROPIC_BASE_URL yra ROOT (be /v1) — CLI pats prideda /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # turi būti aiškiai tuščias

claude --model claude-sonnet-5
```

Jei anksčiau buvote prisijungę prie Claude Code, vieną kartą paleiskite `/logout`, paleiskite jį iš naujo ir patikrinkite bazinį URL su `/status`.

> ⚠️ **Ne**dėkite `/v1` į `ANTHROPIC_BASE_URL` — gausis `/v1/v1/messages` ir užklausos žlugs. Tool calls ir streaming veikia iki galo, net nukreipiant į su OpenAI suderinamus modelius.

### Codex CLI (Responses API)

Codex prisijungia per OpenAI Responses API (`/v1/responses`); Chat Completions kelias buvo pašalintas iš Codex 2026 m. vasarį.

```toml
# ~/.codex/config.toml
# model / model_provider yra dokumento šakniniai raktai (privalo būti aukščiau už [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex prideda /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex palaiko tik Responses API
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
// opencode.json   (arba: /connect → Other)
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

# Tik Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: modelio id pridėkite openai/ priešdėlį
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Abu naudoja savąjį Google `/v1beta` formatą, todėl bazinis URL yra šaknis be `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignoruoja raktą, jei `~/.gemini/antigravity-cli/settings.json` nėra `"modelProvider": "gemini"`. `pleum agy` tuo pasirūpina už jus.

---

## <a id="ide"></a>🖥 IDE / GUI agentai

### Cline · Roo Code · Kilo Code · Cursor

Pasirinkite **OpenAI Compatible** (arba **Custom OpenAI**) kaip tiekėją ir įklijuokite:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Visada naudokite **OpenAI Compatible** lizdą — atskiras OpenRouter įrašas yra standžiai susietas su openrouter.ai ir neveiks. **Cursor** reikalauja `/v1` baziniame URL ir netuščio rakto lauko. **Kilo Code**: jei modelių sąrašas lieka tuščias, įveskite modelio ID rankiniu būdu.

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

Su `model: AUTODETECT` Continue automatiškai parenka modelių sąrašą.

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

Laukų pavadinimai gali skirtis priklausomai nuo Zed versijos — patikrinkite Zed dokumentaciją.

### Claude Desktop · Codex Desktop

**Codex Desktop**: paleiskite `pleum wire codex`. Jis įrašo atskirą raktą ir PleumRouter tiekėją į `~/.codex/config.toml`, ir tada Codex naudojimas apmokestinamas iš jūsų PleumRouter kredito, kol paleisite `pleum unwire codex`.

**Claude Desktop**: įjunkite Developer Mode (Help → Troubleshooting → Enable Developer Mode), atidarykite Developer → Configure Third-Party Inference ir įveskite:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Išsamūs vadovai: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK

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
    base_url="https://apirouter.pleum.ai",   # šaknis, be /v1 — SDK prideda /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodalumas — vaizdas · garsas · vaizdo įrašas

Šie galiniai taškai naudoja tą patį raktą. Keliai atitinka OpenAI, kur toks yra, tačiau priimami parametrai priklauso nuo modelio — žr. [API nuorodą](https://router.pleum.ai/docs/api). Norėdami rasti kitus kiekvieno modalumo modelius, naudokite [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Vaizdų generavimas
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Tekstas-į-kalbą (grąžina garso baitus; kaina — X-Cost-Krw antraštėje)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Kalba-į-tekstą (multipart įkėlimas)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Vaizdo įrašo generavimas asinchroninis: POST grąžina job_id, tada skimbrate GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API paviršius

| Galutinis taškas | Protokolas |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Vaizdų generavimas · redagavimas |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asinchroninė muzika |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asinchroninis vaizdo įrašas |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asinchroninis 3D |
| `GET /v1/models` | Modelių katalogas (viešas) |
| `GET /v1/credits` | Balansas |

---

## <a id="more"></a>🔌 Daugiau agentų

Dauguma čia neišvardintų agentų veikia taip pat — nustatykite su OpenAI suderinamą bazinį URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ir daugiau.

Per su Anthropic suderinamą `/v1/messages`: **claude-code-router** taip pat prisijungia per `ANTHROPIC_BASE_URL`.

**Modelių ID**: raskite juos `GET /v1/models` arba [modelių puslapyje](https://router.pleum.ai/models). Continue sąrašą gauna automatiškai; OpenCode ir kai kuriems kitiems modelius reikia įrašyti į jų konfigūracijos failą. OpenRouter formato ID (`openai/gpt-5.5`) konvertuojami automatiškai.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent ir gptme yra paremti LiteLLM ir prisijungia tiesiogiai — bet jei laikote LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ priešdėlis → OpenAI-compat maršrutas
      api_base: https://apirouter.pleum.ai/v1        # NEPRIDĖKITE /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Indėlis

PleumRouter veikia su įrankiu, kurio nėra sąraše? PR laukiami — pridėkite skyrių su **išbandytu** konfigūracijos fragmentu (bazinis URL, rakto env, modelio ID formatas ir bet kokios ypatybės).

## Licencija

[MIT](LICENSE)
