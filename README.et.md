<div align="center">

# Kuidas kasutada PleumRouterit

**Üks API võti 350+ tehisintellekti mudeli jaoks — OpenAI-ühilduv, arveldus KRW-s.**

[Veebisait](https://router.pleum.ai) · [Dokumentatsioon](https://router.pleum.ai/docs) · [Mudelid](https://router.pleum.ai/models) · [Liivakast](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter on Korea turule ehitatud tehisintellekti lüüs: üks võti (`plm_…`), üks baas-URL, 350+ mudelit — GPT, Claude, Gemini, DeepSeek, Qwen, Solar ja palju muud. See räägib **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** ja **Google Gemini** keeles, nii et peaaegu iga koodimisagent, IDE plugin ja SDK ühenduvad väikese konfiguratsioonimuudatusega. Tekst, embeddingud, pilt, kõne, muusika, video ja 3D töötavad kõik sama võtmega.

**Miks PleumRouter?** Selle asemel, et iga pakkuja juures žongleerida välismaiste krediitkaartide ja USD arvetega, laadite **KRW krediiti üks kord** ja iga mudel võtab samast saldost. Mudelite hindadele ei lisata juurdehindlust ega ole kuutasu; platvormitasu rakendub laadimisel. Korea maksuarved (세금계산서) väljastatakse taotluse korral pärast ettevõtte kinnitamist ning PII maskeerimise saab sisse lülitada iga API võtme kohta eraldi.

See repositoorium kogub integratsiooniretsepte, mis järgivad [ametlikku cookbook'i](https://router.pleum.ai/docs/cookbook). Viimati kontrollitud dokumentatsiooni ja reaalajas mudelikataloogi vastu: 2026-12-22.

> ⚠️ API host on `apirouter.pleum.ai`. Kui seadistasite mõne tööriista vana baas-URL-iga `router.pleum.ai/v1`, muutke see ära.

## Alustamine

1. [Registreeruge](https://router.pleum.ai/signup) → Töölaud → **API Keys** → väljastage võti (algab `plm_`-ga).
2. Suunake oma tööriist baas-URL-ile:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Mõned tööriistad loevad hoopis OPENAI_BASE_URL — sama väärtus, määrake mõlemad.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Ühenduse test:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Kehtivad tasud ja registreerumisboonused leiate [hinnakirja lehelt](https://router.pleum.ai/docs/pricing).

## Integratsioonid

| Kategooria | Tööriistad |
|---|---|
| [⚡ Käivitamine ühe käsuga](#cli) | `pleum` CLI |
| [🤖 Terminali koodimisagendid](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI agendid](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodaalne API](#multimodal) | Pildid, TTS, STT, video, embeddingud |
| [🔧 Kõik muu](#more) | OpenRouter-stiilis ID-d, LiteLLM proxy, veel 15+ agenti |

---

## <a id="cli"></a>⚡ pleum CLI — kiireim teekond

Ametlik CLI käivitab teie lemmikagendi juba PleumRouteriga ühendatult.

```bash
npm install -g pleumrouter        # või: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # brauserisisselogimine (SSH/CI: pleum login --device)
pleum claude                      # samuti: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminali vestlus-REPL
pleum models                      # kõikide mudelite loend hindadega
```

Automaatkäivitust toetatakse: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` rakendab oma seaded ainult sellele käivitusele. Ainus erand on Antigravity (`agy`): selle `settings.json` muudetakse käivituse ajaks ja taastatakse väljumisel.

---

## <a id="terminal"></a>🤖 Terminali / CLI agendid

### Claude Code (Anthropic-ühilduv)

Claude Code ja Claude Agent SDK tööriistad ühenduvad Anthropic-ühilduva `/v1/messages` lõpp-punkti kaudu.

```bash
# ANTHROPIC_BASE_URL on ROOT (ilma /v1-ta) — CLI lisab /v1/messages ise.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # peab olema selgesõnaliselt tühi

claude --model claude-sonnet-5
```

Kui olite Claude Code'i varem sisse logitud, käivitage üks kord `/logout`, taaskäivitage see ja kontrollige baas-URL-i käsuga `/status`.

> ⚠️ **Ärge** pange `/v1` `ANTHROPIC_BASE_URL` sisse — saate `/v1/v1/messages` ja päringud nurjuvad. Tool calls ja voogedastus töötavad läbivalt, isegi OpenAI-ühilduvatele mudelitele suunamisel.

### Codex CLI (Responses API)

Codex ühendub OpenAI Responses API kaudu (`/v1/responses`); Chat Completions tee eemaldati Codexist 2026. aasta veebruaris.

```toml
# ~/.codex/config.toml
# model / model_provider on dokumendi juursõlmed (peavad olema [table]-ist kõrgemal).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex lisab /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex toetab ainult Responses API-t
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
// opencode.json   (või: /connect → Other)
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

# Ainult Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: lisage mudeli id-le openai/ eesliide
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Mõlemad kasutavad Google'i natiivset `/v1beta` vormingut, seega on baas-URL juur ilma `/v1beta`-ta.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity eirab võtit, kui `~/.gemini/antigravity-cli/settings.json` ei sisalda `"modelProvider": "gemini"`. `pleum agy` hoolitseb selle eest teie eest.

---

## <a id="ide"></a>🖥 IDE / GUI agendid

### Cline · Roo Code · Kilo Code · Cursor

Valige pakujaks **OpenAI Compatible** (või **Custom OpenAI**) ja kleepige:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Alati kasutage **OpenAI Compatible** pesa — spetsiaalne OpenRouter kirje on kõvakooditud openrouter.ai-le ja nurjub. **Cursor** nõuab `/v1` baas-URL-is ja mittetühja võtmevälja. **Kilo Code**: kui mudelite loend jääb tühjaks, sisestage mudeli ID käsitsi.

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

`model: AUTODETECT` korral Continue tõmbab mudelite loendi automaatselt.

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

Väljade nimetused võivad Zedi versiooniti erineda — kontrollige Zedi dokumentatsiooni.

### Claude Desktop · Codex Desktop

**Codex Desktop**: käivitage `pleum wire codex`. See kirjutab eraldi võtme ja PleumRouteri pakkuja faili `~/.codex/config.toml` ning Codexi kasutus arveldatakse seejärel teie PleumRouteri krediidist, kuni käivitate `pleum unwire codex`.

**Claude Desktop**: lülitage sisse Developer Mode (Help → Troubleshooting → Enable Developer Mode), avage Developer → Configure Third-Party Inference ja sisestage:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Täisjuhendid: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # juur, ilma /v1-ta — SDK lisab /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodaalsus — pilt · heli · video

Need otspunktid kasutavad sama võtit. Rajad järgivad OpenAI-d seal, kus vaste on olemas, kuid aktsepteeritavad parameetrid sõltuvad mudelist — vaadake [API viidet](https://router.pleum.ai/docs/api). Iga modaalsuse teiste mudelite leidmiseks kasutage [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Pildi genereerimine
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Tekst-kõneks (tagastab helibaitid; maksumus — X-Cost-Krw päises)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Kõne-tekstiks (multipart üleslaadimine)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Video genereerimine on asünkroonne: POST tagastab job_id, seejärel küsitlete GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API pind

| Lõpp-punkt | Protokoll |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (voogedastus, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Pildi genereerimine · redigeerimine |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asünkroonne muusika |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asünkroonne video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asünkroonne 3D |
| `GET /v1/models` | Mudelite kataloog (avalik) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Rohkem agente

Enamik siin loetlemata agente töötavad samamoodi — määrake OpenAI-ühilduv baas-URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ja palju muud.

Anthropic-ühilduva `/v1/messages` kaudu: **claude-code-router** ühendub samuti `ANTHROPIC_BASE_URL` kaudu.

**Mudelite ID-d**: leiate need `GET /v1/models`-ist või [mudelite lehelt](https://router.pleum.ai/models). Continue tõmbab loendi automaatselt; OpenCode ja mõned teised vajavad, et mudelid oleksid kirjutatud nende konfiguratsioonifaili. OpenRouter-vormingus ID-d (`openai/gpt-5.5`) teisendatakse automaatselt.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent ja gptme põhinevad LiteLLM-il ja ühenduvad otse — aga kui hoiate LiteLLM proxy-t):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ eesliide → OpenAI-compt marsruut
      api_base: https://apirouter.pleum.ai/v1        # ÄRGE lisage /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Kaastöö

PleumRouter töötab tööriistaga, mida siin pole? PR-id on teretulnud — lisage jaotis **testitud** konfiguratsioonikatkendiga (baas-URL, võtme env, mudeli ID vorming ja kõik lõksud).

## Litsents

[MIT](LICENSE)
