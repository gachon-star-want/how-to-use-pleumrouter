<div align="center">

# How to use PleumRouter

**Einn API-lykill fyrir 350+ AI-líkön — OpenAI-samhæft, reikningsfært í KRW.**

[Vefsíða](https://router.pleum.ai) · [Skjöl](https://router.pleum.ai/docs) · [Líkön](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter er AI-gátt byggð fyrir kóreska markaðinn: einn lykill (`plm_…`), ein grunnslóð, 350+ líkön — GPT, Claude, Gemini, DeepSeek, Qwen, Solar og fleira. Hún talar **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** og **Google Gemini**, svo næstum hver kóðunarfulltrúi, IDE-viðbót og SDK tengist með lítilli stillingabreytingu. Texti, ígræðsla, mynd, tal, tónlist, myndskeið og þrívídd keyra öll í gegnum sama lykil.

**Hvers vegna PleumRouter?** Í stað þess að halda utan um erlend kreditkort og USD-reikninga hjá hverri veitu fyllir þú **KRW-kredit upp einu sinni**, og hvert líkan dregur af sömu inneign. Ekkert er lagt ofan á verð líkana og ekkert mánaðargjald er innheimt; þjónustugjald bætist við þegar þú fyllir á. Kóreskir skattareikningar (세금계산서) eru gefnir út sé þess óskað eftir fyrirtækjastaðfestingu, og hægt er að kveikja á PII-hulningu fyrir hvern API-lykil.

Þessi safngátt safnar samþættingaruppskriftum sem fylgja [opinberu uppskriftabókinni](https://router.pleum.ai/docs/cookbook). Síðast borið saman við skjölin og líkanaskrána í rauntíma: 2026-12-22.

> ⚠️ API-hýsillinn er `apirouter.pleum.ai`. Ef þú settir upp tól með gömlu grunnslóðinni `router.pleum.ai/v1` skaltu breyta henni.

## Hafðu byrjað

1. [Skráðu þig](https://router.pleum.ai/signup) → Mælaborð → **API Keys** → gefðu út lykil (byrjar á `plm_`).
2. Bendu tólinu þínu á grunnslóðina:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Sum tól lesa OPENAI_BASE_URL í staðinn — sama gildi, stilltu bæði.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Reykhjúparpróf:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Gildandi gjöld og skráningarbónusa má finna á [verðsíðunni](https://router.pleum.ai/docs/pricing).

## Samþættingar

| Flokkur | Tól |
|---|---|
| [⚡ Ræsir með einni skipun](#cli) | `pleum` CLI |
| [🤖 Kóðunarfulltrúar í skjáhermi](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI-fulltrúar](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Fjölhætt API](#multimodal) | Myndir, TTS, STT, Myndskeið, Ígræðsla |
| [🔌 Annað allt](#more) | OpenRouter-snið-auðkenni, LiteLLM-milliþjónn, 15+ fleiri fulltrúar |

---

## <a id="cli"></a>⚡ pleum CLI — hraðasta leiðin

Opinbera CLI-ið ræsir uppáhaldsfulltrúann þinn þegar tengdan við PleumRouter.

```bash
npm install -g pleumrouter        # eða: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # vafrainnskráning (SSH/CI: pleum login --device)
pleum claude                      # einnig: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # spjall-REPL í skjáhermi
pleum models                      # telja öll líkön með verðlagningu
```

Stutt fyrir sjálfvirka ræsingu: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` beitir stillingum sínum aðeins á þá einu keyrslu. Eina undantekningin er Antigravity (`agy`): `settings.json` þess er breytt á meðan keyrslu stendur og endurheimt við lok.

---

## <a id="terminal"></a>🤖 Skjáhermir / CLI-gáttir

### Claude Code (Anthropic-samhæft)

Claude Code og Claude Agent SDK-tól tengjast í gegnum Anthropic-samhæfa `/v1/messages`-endirpunktinn.

```bash
# ANTHROPIC_BASE_URL er RÓTIN (án /v1) — CLI-ið bætir /v1/messages sjálft við.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # verður að vera beinlínis tómt

claude --model claude-sonnet-5
```

Ef þú varst áður innskráð(ur) í Claude Code skaltu keyra `/logout` einu sinni, endurræsa það og athuga grunnslóðina með `/status`.

> ⚠️ Ekki setja `/v1` í `ANTHROPIC_BASE_URL` — það verður `/v1/v1/messages` og mistekst. Verkfæraköll og straumningur virka enda-til-enda, jafnvel þegar beint er til OpenAI-samhæfra líkana.

### Codex CLI (Responses API)

Codex tengist í gegnum OpenAI Responses API (`/v1/responses`); Chat Completions-slóðin var fjarlægð úr Codex í febrúar 2026.

```toml
# ~/.codex/config.toml
# model / model_provider eru document-root-lyklar (verða að vera fyrir ofan [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex bætir /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex styður aðeins Responses API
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
// opencode.json   (eða: /connect → Other)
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

# Aðeins Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: forskeyti líkana-auðkennis með openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Bæði nota eigið `/v1beta`-snið Google, svo grunnslóðin er rótin án `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity hunsar lykilinn nema `~/.gemini/antigravity-cli/settings.json` innihaldi `"modelProvider": "gemini"`. `pleum agy` sér um þetta fyrir þig.

---

## <a id="ide"></a>🖥 IDE / GUI-gáttir

### Cline · Roo Code · Kilo Code · Cursor

Veldu **OpenAI Compatible** (eða **Custom OpenAI**) sem veitu og límdu:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Notaðu alltaf **OpenAI Compatible-hólfið** — sérstaka OpenRouter-færslan er harðtengd openrouter.ai og mun mistakast. **Cursor** krefst `/v1` í grunnslóð og lykilsvæðis sem er ekki tómt. **Kilo Code**: ef líkanalistinn helst tómur skaltu slá inn líkana-auðkennið handvirkt.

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

Með `model: AUTODETECT` dregur Continue líkanalistann sjálfvirkt.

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

Svæðaheiti geta verið breytileg eftir Zed-útgáfu — athugaðu skjöl Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: keyrðu `pleum wire codex`. Það skrifar sérstakan lykil og PleumRouter-veituna í `~/.codex/config.toml`, og Codex-notkun er þá gjaldfærð af PleumRouter-inneigninni þinni þar til þú keyrir `pleum unwire codex`.

**Claude Desktop**: kveiktu á Developer Mode (Help → Troubleshooting → Enable Developer Mode), opnaðu Developer → Configure Third-Party Inference og sláðu inn:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Heildarleiðbeiningar: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # rót, án /v1 — SDK bætir við /v1/messages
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

## <a id="multimodal"></a>🎨 Fjölhætt — mynd · hljóð · myndskeið

Þessir endapunktar nota sama lykil. Slóðirnar fylgja OpenAI þar sem samsvörun er til, en samþykktar færibreytur fara eftir líkaninu — sjá [API-tilvísunina](https://router.pleum.ai/docs/api). Til að finna önnur líkön fyrir hverja miðlunargerð skaltu nota [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Myndamyndun
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Texti-í-tal (skilar hljóðbætum; kostnaður í X-Cost-Krw-haus)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Tal-í-texta (marghluti-upphal)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Myndskeiðamyndun er ósamstillt: POST skilar job_id, síðan kölluð GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API-yfirborð

| Endirpunktur | Samskiptamáti |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (straumningur, verkfæri, sjón) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Myndamyndun · myndvinnsla |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Ósamstillt tónlist |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Ósamstillt myndskeið |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Ósamstillt þrívídd |
| `GET /v1/models` | Líkanaskrá (opinber) |
| `GET /v1/credits` | Inneign |

---

## <a id="more"></a>🔌 Fleiri gáttir

Flestar gáttir sem ekki eru taldar upp hér virka á sama hátt — stilltu OpenAI-samhæfta grunnslóð:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** og fleira.

Í gegnum Anthropic-samhæfan `/v1/messages`: **claude-code-router** tengist einnig með `ANTHROPIC_BASE_URL`.

**Líkana-auðkenni**: finndu þau á `GET /v1/models` eða á [líkanasíðunni](https://router.pleum.ai/models). Continue sækir listann sjálfvirkt; OpenCode og nokkur önnur þurfa að fá líkönin skráð í stillingaskrá sína. OpenRouter-snið-auðkennum (`openai/gpt-5.5`) er umbreytt sjálfvirkt.

**LiteLLM-millistýrður** (Aider, OpenHands, Open Interpreter, SWE-agent og gptme eru LiteLLM-byggð og tengjast beint — en ef þú heldur LiteLLM-millistýrðum):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/-forskeyti → OpenAI-samhæf beining
      api_base: https://apirouter.pleum.ai/v1        # EKKI bæta /chat/completions við
      api_key: os.environ/PLEUM_API_KEY
```

---

## Leggðu til

Fékkst PleumRouter til að virka með tóli sem ekki er taldar upp hér? PR þiggjast — bættu við hluta með **prófaðri** stillingabút (grunnslóð, lykil-umhverfisbreyta, líkana-auðkenni-snið og allar gildrur).

## Leyfi

[MIT](LICENSE)
