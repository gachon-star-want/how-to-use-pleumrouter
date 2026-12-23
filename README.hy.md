<div align="center">

# Ինչպես օգտագործել PleumRouter-ը

**Մեկ API բանալի 350+ AI մոդելների համար — համատեղելի OpenAI-ի հետ, վճարում KRW-ով։**

[Կայք](https://router.pleum.ai) · [Փաստաթղտեր](https://router.pleum.ai/docs) · [Մոդելներ](https://router.pleum.ai/models) · [Ստուգման միջավայր](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter-ը AI դարպաս է՝ ստեղծված կորեական շուկայի համար. մեկ բանալի (`plm_…`), մեկ բազային URL, 350+ մոդել — GPT, Claude, Gemini, DeepSeek, Qwen, Solar և ավելին։ Այն խոսում է **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** և **Google Gemini** լեզուներով, այնպես որ գրեթե ցանկացած կոդավորման գործակալ, IDE փլագին և SDK միանում է կարգավորման փոքր փոփոխությամբ։ Տեքստը, էմբեդինգները, պատկերը, խոսքը, երաժշտությունը, տեսանյութն ու 3D-ն բոլորը աշխատում են նույն բանալիով։

**Ինչու՞ PleumRouter։** Փոխարենը՝ ամեն մատակարարի համար օտարերկրյա բանկային քարտեր և USD հաշիվ-ապրանքագրեր փոխանակելու, դուք **KRW կրեդիտ եք լիցքավորում մեկ անգամ**, և յուրաքանչյուր մոդել ծախսում է նույն մնացորդից։ Մոդելների գների վրա հավելագին չկա, ամսավճար նույնպես չկա. լիցքավորելիս գանձվում է հարթակի վճար։ Կորեական հարկային հաշիվ-ապրանքագրերը (세금계산서) տրամադրվում են հարցմամբ՝ բիզնեսի հաստատումից հետո, իսկ PII-ի քողարկումը կարելի է միացնել յուրաքանչյուր API բանալու համար։

Այս պահեստարանը հավաքում է ինտեգրման բաղադրատոմսեր, որոնք հետևում են [պաշտոնական cookbook-ին](https://router.pleum.ai/docs/cookbook)։ Վերջին անգամ ստուգվել է փաստաթղթերի և գործող մոդելների կատալոգի հետ՝ 2026-12-22։

> ⚠️ API հոսթը `apirouter.pleum.ai`-ն է։ Եթե որևէ գործիք կարգավորել եք հին `router.pleum.ai/v1` բազային URL-ով, փոխեք այն։

## Ինչպես սկսել

1. [Գրանցվեք](https://router.pleum.ai/signup) → Վահանակ → **API Keys** → թողարկեք բանալի (սկսվում է `plm_`-ով)։
2. Ուղղեք ձեր գործիքը դեպի բազային URL.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Որոշ գործիքներ փոխարենը կարդում են OPENAI_BASE_URL — նույն արժեքն է, սահմանեք երկուսն էլ։
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Ստուգման զանգ.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Գործող վճարներն ու գրանցման բոնուսները տե՛ս [գների էջում](https://router.pleum.ai/docs/pricing)։

## Ինտեգրումներ

| Կատեգորիա | Գործիքներ |
|---|---|
| [⚡ Մեկ հրամանով գործարկում](#cli) | `pleum` CLI |
| [🤖 Տերմինալային կոդավորման գործակալներ](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI գործակալներ](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Բազմմոդալ API](#multimodal) | Պատկերներ, TTS, STT, տեսանյութ, էմբեդինգներ |
| [🔌 Մնացած ամենը](#more) | OpenRouter-ոճի ID-ներ, LiteLLM proxy, ևս 15+ գործակալներ |

---

## <a id="cli"></a>⚡ pleum CLI — արագ ուղին

Պաշտոնական CLI-ը գործարկում է ձեր սիրելի գործակալն արդեն միացված PleumRouter-ին։

```bash
npm install -g pleumrouter        # կամ՝ curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # զննարչի միջոցով մուտք (SSH/CI: pleum login --device)
pleum claude                      # նաև՝ pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # տերմինալային զրույցի REPL
pleum models                      # բոլոր մոդելների ցանկը գներով
```

Ավտոմատ գործարկման աջակցություն. `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`։

`pleum launch`-ն իր կարգավորումները կիրառում է միայն տվյալ գործարկման համար։ Միակ բացառությունը Antigravity-ն է (`agy`). դրա `settings.json`-ը փոփոխվում է գործարկման ընթացքում և վերականգնվում ելքի ժամանակ։

---

## <a id="terminal"></a>🤖 Տերմինալային / CLI գործակալներ

### Claude Code (Anthropic-համատեղելի)

Claude Code-ը և Claude Agent SDK գործիքները միանում են Anthropic-համատեղելի `/v1/messages` վերջնակետի միջոցով։

```bash
# ANTHROPIC_BASE_URL-ը ROOT է (առանց /v1) — CLI-ն ինքն է ավելացնում /v1/messages։
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # պետք է բացահայտորեն դատարկ լինի

claude --model claude-sonnet-5
```

Եթե նախկինում մուտք եք գործել Claude Code, մեկ անգամ կատարեք `/logout`, վերագործարկեք այն և ստուգեք բազային URL-ը `/status`-ով։

> ⚠️ **Մի՛** դնեք `/v1` `ANTHROPIC_BASE_URL`-ում — կստացվի `/v1/v1/messages` և կձախողվի։ Tool calls-ը և սթրիմինգը աշխատում են ծայրից ծայր, նույնիսկ OpenAI-համատեղելի մոդելներ ուղղորդելիս։

### Codex CLI (Responses API)

Codex-ը միանում է OpenAI Responses API-ի (`/v1/responses`) միջոցով. Chat Completions ուղին հեռացվել է Codex-ից 2026 թվականի փետրվարին։

```toml
# ~/.codex/config.toml
# model / model_provider-ը փաստաթղթի արմատային բանալիներ են (պետք է լինեն [table]-ից վերև)։
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex-ը ավելացնում է /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex-ը աջակցում է միայն Responses API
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
// opencode.json   (կամ՝ /connect → Other)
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

# Միայն Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands. ավելացրեք openai/ նախածանցը մոդելի id-ին
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Երկուսն էլ օգտագործում են Google-ի սեփական `/v1beta` ձևաչափը, ուստի բազային URL-ը արմատն է՝ առանց `/v1beta`-ի։

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity-ն անտեսում է բանալին, եթե `~/.gemini/antigravity-cli/settings.json`-ը չի պարունակում `"modelProvider": "gemini"`։ `pleum agy`-ն դա անում է ձեր փոխարեն։

---

## <a id="ide"></a>🖥 IDE / GUI գործակալներ

### Cline · Roo Code · Kilo Code · Cursor

Ընտրեք **OpenAI Compatible** (կամ **Custom OpenAI**) որպես մատակարար և տեղադրեք.

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Միշտ օգտագործեք **OpenAI Compatible** դաշտը — հատուկ OpenRouter մուտքագրումը հարկադրված է openrouter.ai-ի վրա և կձախողվի։ **Cursor**-ը պահանջում է `/v1` բազային URL-ում և չդատարկված բանալիի դաշտ։ **Kilo Code**. եթե մոդելների ցանկը մնում է դատարկ, մոդելի ID-ն մուտքագրեք ձեռքով։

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

`model: AUTODETECT`-ի դեպքում Continue-ը ավտոմատ կերպով ստանում է մոդելների ցանկը։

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

Դաշտերի անունները կարող են տարբերվել՝ կախված Zed-ի տարբերակից — ստուգեք Zed-ի փաստաթղտերը։

### Claude Desktop · Codex Desktop

**Codex Desktop**. կատարեք `pleum wire codex`։ Այն առանձին բանալի և PleumRouter մատակարարը գրում է `~/.codex/config.toml`-ում, որից հետո Codex-ի օգտագործումը գանձվում է ձեր PleumRouter կրեդիտից, մինչև կատարեք `pleum unwire codex`։

**Claude Desktop**. միացրեք Developer Mode-ը (Help → Troubleshooting → Enable Developer Mode), բացեք Developer → Configure Third-Party Inference և մուտքագրեք՝

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Ամբողջական ուղեցույցներ՝ [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # արմատ, առանց /v1 — SDK-ն ավելացնում է /v1/messages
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

## <a id="multimodal"></a>🎨 Բազմմոդալություն — պատկեր · ձայն · տեսանյութ

Այս վերջնակետերն օգտագործում են նույն բանալին։ Ուղիները հետևում են OpenAI-ին, որտեղ համարժեքը կա, բայց ընդունվող պարամետրերը կախված են մոդելից — տե՛ս [API տեղեկատուն](https://router.pleum.ai/docs/api)։ Յուրաքանչյուր մոդալության այլ մոդելներ գտնելու համար օգտագործեք [`GET /v1/models`](https://router.pleum.ai/models)։

```bash
# Պատկերի գեներացում
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Տեքստից խոսք (վերադարձնում է աուդիո բայթեր; արժեքը՝ X-Cost-Krw վերնագրում)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Խոսքից տեքստ (multipart վերբեռնում)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Տեսանյութի գեներացումը ասինխրոն է. POST-ը վերադարձնում է job_id, այնուհետև հարցում եք GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API մակերես

| Վերջնակետ | Պրոտոկոլ |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (սթրիմինգ, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Պատկերի գեներացում · խմբագրում |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Ասինխրոն երաժշտություն |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Ասինխրոն տեսանյութ |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Ասինխրոն 3D |
| `GET /v1/models` | Մոդելների կատալոգ (հանրային) |
| `GET /v1/credits` | Մնացորդ |

---

## <a id="more"></a>🔌 Ավելի շատ գործակալներ

Այստեղ չթվարկված գործակալների մեծ մասն աշխատում է նույն կերպ՝ սահմանեք OpenAI-համատեղելի բազային URL-ը.

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** և ավելին։

Anthropic-համատեղելի `/v1/messages`-ի միջոցով. **claude-code-router**-ը նույնպես միանում է `ANTHROPIC_BASE_URL`-ով։

**Մոդելների ID-ներ**. գտեք դրանք `GET /v1/models`-ում կամ [մոդելների էջում](https://router.pleum.ai/models)։ Continue-ը ցանկն ավտոմատ կերպով ստանում է. OpenCode-ի և որոշ այլ գործիքների դեպքում մոդելները պետք է գրել դրանց կարգավորման ֆայլում։ OpenRouter-ի ձևաչափով ID-ները (`openai/gpt-5.5`) ավտոմատ կերպով փոխարկվում են։

**LiteLLM proxy** (Aider-ը, OpenHands-ը, Open Interpreter-ը, SWE-agent-ը և gptme-ը հիմնված են LiteLLM-ի վրա և միանում են անմիջապես — բայց եթե պահում եք LiteLLM proxy).

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ նախածանց → OpenAI-compat երթուղի
      api_base: https://apirouter.pleum.ai/v1        # ՄԻ ավելացրեք /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Ներդրում

PleumRouter-ը աշխատում է ցանկում չեղած գործիքի հետ։ Ողջույն PR-ներին — ավելացրեք բաժին **փորձարկված** կարգավորման հատվածով (բազային URL, բանալիի env, մոդելի ID-ի ձևաչափ և որևէ հնարավոր խորամանկություն)։

## Լիցենզիա

[MIT](LICENSE)
