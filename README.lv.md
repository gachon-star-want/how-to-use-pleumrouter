<div align="center">

# Kā izmantot PleumRouter

**Viena API atslēga 350+ AI modeļiem — savietojama ar OpenAI, maksājumi KRW.**

[Tīmekļa vietne](https://router.pleum.ai) · [Dokumentācija](https://router.pleum.ai/docs) · [Modeļi](https://router.pleum.ai/models) · [Testēšanas vide](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter ir AI vārteja, veidota Korejas tirgum: viena atslēga (`plm_…`), viens bāzes URL, 350+ modeļi — GPT, Claude, Gemini, DeepSeek, Qwen, Solar un vairāk. Tā runā **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** un **Google Gemini** protokolos, tāpēc gandrīz jebkurš kodošanas aģents, IDE spraudnis un SDK pievienojas ar nelielu konfigurācijas maiņu. Teksts, embeddingi, attēls, runa, mūzika, video un 3D — viss darbojas caur vienu un to pašu atslēgu.

**Kāpēc PleumRouter?** Tā vietā, lai žonglētu ar ārvalstu kredītkartēm un USD rēķiniem katram piegādātājam, jūs **KRW kredītu uzlādējat vienreiz** un katrs modelis tērē no tās pašas bilances. Modeļu cenām nav uzcenojuma un nav mēneša maksas; uzlādējot tiek piemērota platformas maksa. Korejiešu nodokļu rēķini (세금계산서) tiek izsniegti pēc pieprasījuma pēc uzņēmuma verifikācijas, un PII maskēšanu var ieslēgt katrai API atslēgai atsevišķi.

Šī krātuve apkopo integrācijas receptes, kas seko [oficiālajai cookbook](https://router.pleum.ai/docs/cookbook). Pēdējoreiz pārbaudīts pret dokumentāciju un aktuālo modeļu katalogu: 2026-12-22.

> ⚠️ API resursdators ir `apirouter.pleum.ai`. Ja esat iestatījis rīku ar veco bāzes URL `router.pleum.ai/v1`, nomainiet to.

## Sākšana

1. [Reģistrējieties](https://router.pleum.ai/signup) → Panelis → **API Keys** → izsniedziet atslēgu (sākas ar `plm_`).
2. Novirziet savu rīku uz bāzes URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Daži rīki tā vietā nolasa OPENAI_BASE_URL — tā pati vērtība, iestatiet abus.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Savienojuma tests:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Pašreizējās maksas un reģistrēšanās bonusi ir atrodami [cenu lapā](https://router.pleum.ai/docs/pricing).

## Integrācijas

| Kategorija | Rīki |
|---|---|
| [⚡ Palaišana ar vienu komandu](#cli) | `pleum` CLI |
| [🤖 Termināļa kodošanas aģenti](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI aģenti](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodāls API](#multimodal) | Attēli, TTS, STT, video, embeddingi |
| [🔌 Viss pārējais](#more) | OpenRouter stila ID, LiteLLM proxy, vēl 15+ aģenti |

---

## <a id="cli"></a>⚡ pleum CLI — ātrākais ceļš

Oficiālais CLI palaiž jūsu iecienīto aģentu jau pievienotu PleumRouter.

```bash
npm install -g pleumrouter        # vai: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # pieteikšanās caur pārlūkprogrammu (SSH/CI: pleum login --device)
pleum claude                      # arī: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # termināļa čata REPL
pleum models                      # visu modeļu saraksts ar cenām
```

Auto-palaišana tiek atbalstīta: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` piemēro savus iestatījumus tikai šai palaišanas reizei. Vienīgais izņēmums ir Antigravity (`agy`): tā `settings.json` darbības laikā tiek mainīts un izejot atjaunots.

---

## <a id="terminal"></a>🤖 Termināļa / CLI aģenti

### Claude Code (savietojams ar Anthropic)

Claude Code un Claude Agent SDK rīki pievienojas caur ar Anthropic savietojamo `/v1/messages` galapunktu.

```bash
# ANTHROPIC_BASE_URL ir ROOT (bez /v1) — CLI pats pievieno /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # jābūt skaidri norādītam kā tukšam

claude --model claude-sonnet-5
```

Ja iepriekš bijāt pierakstījies Claude Code, vienreiz palaidiet `/logout`, restartējiet to un pārbaudiet bāzes URL ar `/status`.

> ⚠️ **Nelieciet** `/v1` `ANTHROPIC_BASE_URL` — sanāks `/v1/v1/messages` un pieprasījumi neizdosies. Tool calls un streaming darbojas no viena gala līdz otram, pat novirzot uz ar OpenAI savietojamiem modeļiem.

### Codex CLI (Responses API)

Codex pievienojas caur OpenAI Responses API (`/v1/responses`); Chat Completions ceļš tika noņemts no Codex 2026. gada februārī.

```toml
# ~/.codex/config.toml
# model / model_provider ir dokumenta saknes atslēgas (jābūt virs [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex pievieno /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex atbalsta tikai Responses API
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
// opencode.json   (vai: /connect → Other)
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

# Tikai Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: modeļa id pievienojiet openai/ priedēkli
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Abi izmanto Google vietējo `/v1beta` formātu, tāpēc bāzes URL ir sakne bez `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignorē atslēgu, ja `~/.gemini/antigravity-cli/settings.json` nesatur `"modelProvider": "gemini"`. `pleum agy` to nokārto jūsu vietā.

---

## <a id="ide"></a>🖥 IDE / GUI aģenti

### Cline · Roo Code · Kilo Code · Cursor

Izvēlieties **OpenAI Compatible** (vai **Custom OpenAI**) kā piegādātāju un ielīmējiet:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Vienmēr izmantojiet **OpenAI Compatible** spraudni — atsevišķais OpenRouter ieraksts ir stingri piesaistīts openrouter.ai un neizdosies. **Cursor** pieprasa `/v1` bāzes URL un netukšu atslēgas lauku. **Kilo Code**: ja modeļu saraksts paliek tukšs, ievadiet modeļa ID manuāli.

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

Ar `model: AUTODETECT` Continue automātiski izvelk modeļu sarakstu.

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

Lauku nosaukumi var atšķirties atkarībā no Zed versijas — pārbaudiet Zed dokumentāciju.

### Claude Desktop · Codex Desktop

**Codex Desktop**: palaidiet `pleum wire codex`. Tas ieraksta atsevišķu atslēgu un PleumRouter piegādātāju failā `~/.codex/config.toml`, un pēc tam Codex lietojums tiek ieturēts no jūsu PleumRouter kredīta, līdz palaižat `pleum unwire codex`.

**Claude Desktop**: ieslēdziet Developer Mode (Help → Troubleshooting → Enable Developer Mode), atveriet Developer → Configure Third-Party Inference un ievadiet:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Pilnas pamācības: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # sakne, bez /v1 — SDK pievieno /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodalitāte — attēls · audio · video

Šie galapunkti izmanto to pašu atslēgu. Ceļi atbilst OpenAI, kur tāds pastāv, taču pieņemtie parametri ir atkarīgi no modeļa — skatiet [API atsauci](https://router.pleum.ai/docs/api). Lai atrastu citus modeļus katrai modalitātei, izmantojiet [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Attēlu ģenerēšana
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Teksts-uz-runu (atgriež audio baitus; izmaksas — X-Cost-Krw virsrakstā)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Runa-uz-tekstu (multipart augšupielāde)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Video ģenerēšana ir asinhrona: POST atgriež job_id, pēc tam vaicājat GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API virsma

| Galapunkts | Protokols |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Attēlu ģenerēšana · rediģēšana |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asinhrona mūzika |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asinhrons video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asinhrons 3D |
| `GET /v1/models` | Modeļu katalogs (publisks) |
| `GET /v1/credits` | Bilance |

---

## <a id="more"></a>🔌 Vairāk aģentu

Lielākā daļa aģentu, kas šeit nav uzskaitīti, darbojas tāpat — iestatiet ar OpenAI savietojamo bāzes URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** un vairāk.

Caur ar Anthropic savietojamo `/v1/messages`: **claude-code-router** arī pievienojas caur `ANTHROPIC_BASE_URL`.

**Modeļu ID**: atrodiet tos `GET /v1/models` vai [modeļu lapā](https://router.pleum.ai/models). Continue sarakstu izgūst automātiski; OpenCode un dažiem citiem modeļi jāieraksta to konfigurācijas failā. OpenRouter formāta ID (`openai/gpt-5.5`) tiek konvertēti automātiski.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent un gptme ir balstīti uz LiteLLM un pievienojas tieši — bet, ja jūs turat LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ priedēklis → OpenAI-compat maršruts
      api_base: https://apirouter.pleum.ai/v1        # NEPIEVIENOJIET /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Ieguldījums

PleumRouter strādā ar rīku, kas nav sarakstā? PR ir laipni gaidīti — pievienojiet sadaļu ar **pārbaudītu** konfigurācijas fragmentu (bāzes URL, atslēgas env, modeļa ID formāts un jebkādi āķi).

## Licence

[MIT](LICENSE)
