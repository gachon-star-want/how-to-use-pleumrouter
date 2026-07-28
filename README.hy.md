<div align="center">

# Ինչպես օգտագործել PleumRouter-ը

**Մեկ API բանալի 480+ AI մոդելների համար — համատեղելի OpenAI-ի հետ, վճարում KRW-ով։**

[Կայք](https://pleum.ai) · [Փաստաթղտեր](https://pleum.ai/docs) · [Մոդելներ](https://pleum.ai/models) · [Ստուգման միջավայր](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter-ը AI դարպաս է՝ ստեղծված կորեական շուկայի համար. մեկ բանալի (`plm_…`), մեկ բազային URL, 480+ մոդել 65 մատակարարից — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE և ավելին։ Այն խոսում է **OpenAI Chat Completions**, **Anthropic Messages** և **OpenAI Responses** լեզուներով, այնպես որ գրեթե ցանկացած կոդավորման գործակալ, IDE փլագին և SDK միանում է կարգավորման մեկ տողի փոփոխությամբ։ Տեքստը, էմբեդինգները, պատկերը, խոսքն ու տեսանյութը բոլորը աշխատում են նույն բանալիով։

**Ինչու՞ PleumRouter։** Փոխարենը՝ ամեն մատակարարի համար օտարերկրյա բանկային քարտեր և USD հաշիվ-ապրանքագրեր փոխանակելու, դուք **KRW կրեդիտ եք լիցքավորում մեկ անգամ**, և յուրաքանչյուր մոդել՝ OpenAI, Anthropic, Google և ևս 62-ը, ծախսում է նույն մնացորդից, հասանելի են կորեական հարկային հաշիվ-ապրանքագրեր (세금계산서)։ Գրանցվելիս ստանում եք **₩1,000 անվճար կրեդիտ**. առաջին լիցքավորումը բացում է **₩5,000 բոնուս**։ Կորեական PIPA օրենքին (Հարավային Կորեայի անձնական տվյալների պաշտպանության մասին օրենք) համապատասխանությունը ներկառուցված է։

Այս պահեստարանը հավաքում է **ստուգված ինտեգրման բաղադրատոմսեր**։ Ստորև յուրաքանչյուր հատված փորձարկված է կենդանի դարպասի վրա։

## Ինչպես սկսել

1. [Գրանցվեք](https://pleum.ai/signup) → Վահանակ → **API Keys** → թողարկեք բանալի (սկսվում է `plm_`-ով)։
2. Ուղղեք ձեր գործիքը դեպի բազային URL.

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Որոշ գործակալներ (OpenCode, Crush) կարդում են PLEUM_API_KEY — նույն բանալին է, սահմանեք երկուսն էլ։
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Ստուգման զանգ.

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Գրանցվելիս ստանում եք ₩1,000 անվճար կրեդիտ և ₩5,000 բոնուս առաջին լիցքավորման ժամանակ։

## Ինտեգրումներ

| Կատեգորիա | Գործիքներ |
|---|---|
| [⚡ Մեկ հրամանով գործարկում](#-pleum-cli--արագ-ուղին) | `pleum` CLI |
| [🤖 Տերմինալային կոդավորման գործակալներ](#-տերմինալային--cli-գործակալներ) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI գործակալներ](#-ide--gui-գործակալներ) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Բազմմոդալ API](#-բազմմոդալություն--պատկեր--ձայն--տեսանյուտ) | Պատկերներ, TTS, STT, տեսանյութ, էմբեդինգներ |
| [🔌 Մնացած ամենը](#-ավելի-շատ-գործակալներ) | OpenRouter-ոճի ID-ներ, LiteLLM proxy, ևս 15+ գործակալներ |

---

## ⚡ pleum CLI — արագ ուղին

Պաշտոնական CLI-ը գործարկում է ձեր սիրելի գործակալն արդեն միացված PleumRouter-ին։ Կարգավորման ֆայլերը չեն խախտվում։

```bash
npm install -g pleumrouter        # կամ՝ curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # զննարչի միջոցով մուտք, բանալին թողարկվում և պահպանվում է ավտոմատ
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # տերմինալային զրույցի REPL
pleum models                      # բոլոր մոդելների ցանկը գներով
```

Ավտոմատ գործարկման աջակցություն. `claude` · `aider` · `codex` · `goose` · `openhands` (գումարած կարգավորման հատվածներ `opencode` · `crush`-ի համար)։ Ձեր առկա գործիքների կարգավորումները երբեք չեն փոփոխվում։

---

## 🤖 Տերմինալային / CLI գործակալներ

### Claude Code (Anthropic-համատեղելի)

Claude Code-ը և Claude Agent SDK գործիքները միանում են Anthropic-համատեղելի `/v1/messages` վերջնակետի միջոցով։

```bash
# ANTHROPIC_BASE_URL-ը ROOT է (առանց /v1) — CLI-ն ինքն է ավելացնում /v1/messages։
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Պաշտոնական CLI-ը նախընտրում է ANTHROPIC_API_KEY; սահմանեք երկուսն էլ՝ ապահովության համար։
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Մի՛** դնեք `/v1` `ANTHROPIC_BASE_URL`-ում — կստացվի `/v1/v1/messages` և կձախողվի։ Tool calls-ը և սթրիմինգը աշխատում են ծայրից ծայր, նույնիսկ OpenAI-համատեղելի մոդելներ ուղղորդելիս։

### Codex CLI (Responses API)

Codex-ը միանում է OpenAI Responses API-ի (`/v1/responses`) միջոցով. Chat Completions ուղին հեռացվել է Codex-ից 2026 թվականի փետրվարին։

```toml
# ~/.codex/config.toml
# model / model_provider-ը փաստաթղթի արմատային բանալիներ են (պետք է լինեն [table]-ից վերև)։
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex-ը ավելացնում է /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex-ը աջակցում է միայն Responses API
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
// opencode.json   (կամ՝ /connect → Other)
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

# Goose / OpenHands. ավելացրեք openai/ նախածանցը մոդելի id-ին
#   model = openai/gpt-4.1
```

### Gemini CLI

Վերին Gemini CLI-ը թույլ է աջակցում արտաքին OpenAI-համատեղելի վերջնակետերին. հնարավոր է՝ ձեզ անհրաժեշտ լինի OpenAI-համատեղելի փաթեթավորող կամ fork։

---

## 🖥 IDE / GUI գործակալներ

### Cline · Roo Code · Kilo Code · Cursor

Ընտրեք **OpenAI Compatible** (կամ **Custom OpenAI**) որպես մատակարար և տեղադրեք.

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Միշտ օգտագործեք **OpenAI Compatible** դաշտը — հատուկ OpenRouter մուտքագրումը հարկադրված է openrouter.ai-ի վրա և կձախողվի։ **Cursor**-ը պահանջում է `/v1` բազային URL-ում և չդատարկված բանալիի դաշտ։ **Kilo Code**-ում հայտնի խնդիր կա (#681). սովորական բազային URL-ը չի փոխանցվում մոդելների ցանկի ստացման ժամանակ — մոդելի ID-ն մուտքագրեք ձեռքով։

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

`model: AUTODETECT`-ի դեպքում Continue-ը ավտոմատ կերպով ստանում է մոդելների ցանկը։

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

Դաշտերի անունները կարող են տարբերվել՝ կախված Zed-ի տարբերակից — ստուգեք Zed-ի փաստաթղտերը։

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
    base_url="https://router.pleum.ai",   # արմատ, առանց /v1 — SDK-ն ավելացնում է /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # աշխատում է ցանկացած PleumRouter մոդել
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Բազմմոդալություն — պատկեր · ձայն · տեսանյութ

Բոլոր մոդալությունները OpenAI-համատեղելի HTTP վերջնակետեր են նույն բանալիով։ Ընտրեք այն մոդելը, որն աջակցում է ցանկալի մոդալությանը, [`GET /v1/models`](https://pleum.ai/models)-ից։

```bash
# Պատկերի գեներացում
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Տեքստից խոսք (վերադարձնում է աուդիո բայթեր; արժեքը՝ X-Cost-Krw վերնագրում)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Խոսքից տեքստ (multipart վերբեռնում)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Տեսանյութի գեներացումը ասինխրոն է. POST-ը վերադարձնում է job_id, այնուհետև հարցում եք GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API մակերես

| Վերջնակետ | Պրոտոկոլ |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (սթրիմինգ, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Պատկերի գեներացում |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Ասինխրոն տեսանյութ |
| `GET /v1/models` | Մոդելների կատալոգ (հանրային) |
| `GET /v1/credits` | Մնացորդ |

---

## 🔌 Ավելի շատ գործակալներ

Այստեղ չթվարկված գործակալների մեծ մասն աշխատում է նույն կերպ՝ սահմանեք OpenAI-համատեղելի բազային URL-ը.

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** և ավելին։

Anthropic-համատեղելի `/v1/messages`-ի միջոցով. **claude-code-router**-ը նույնպես միանում է `ANTHROPIC_BASE_URL`-ով։

**Մոդելների ID-ներ**. գտեք դրանք `GET /v1/models`-ում կամ [մոդելների էջում](https://pleum.ai/models)։ Cline-ը, Continue-ը, OpenCode-ը և ուրիշները ավտոմատ կերպով ստանում են ցանկը։ OpenRouter-ի ձևաչափով ID-ները (`openai/gpt-4.1`) ավտոմատ կերպով փոխարկվում են։

**LiteLLM proxy** (Aider-ը, OpenHands-ը, Open Interpreter-ը, SWE-agent-ը և gptme-ը հիմնված են LiteLLM-ի վրա և միանում են անմիջապես — բայց եթե պահում եք LiteLLM proxy).

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ նախածանց → OpenAI-compat երթուղի
      api_base: https://router.pleum.ai/v1           # ՄԻ ավելացրեք /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Ներդրում

PleumRouter-ը աշխատում է ցանկում չեղած գործիքի հետ։ Ողջույն PR-ներին — ավելացրեք բաժին **փորձարկված** կարգավորման հատվածով (բազային URL, բանալիի env, մոդելի ID-ի ձևաչափ և որևէ հնարավոր խորամանկություն)։

## Լիցենզիա

[MIT](LICENSE)
