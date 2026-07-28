<div align="center">

# How to use PleumRouter

**Један API кључ за 480+ AI модела — OpenAI-компатибилан, наплаћује се у KRW.**

[Веб](https://pleum.ai) · [Документација](https://pleum.ai/docs) · [Модели](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter је AI gateway изграђен за корејско тржиште: један кључ (`plm_…`), један основни URL, 480+ модела од 65 пружалаца — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE и више. Говори протоколима **OpenAI Chat Completions**, **Anthropic Messages** и **OpenAI Responses**, тако да се готово сваки агент за кодирање, IDE додатак и SDK повезују променом једне линије конфигурације. Текст, уграђивања, слика, говор и видео пролазе кроз исти кључ.

**Зашто PleumRouter?** Уместо да жонглирате страним кредитним картицама и USD рачунима по пружаоцу, једном **допуните KRW кредит**, а сваки модел — OpenAI, Anthropic, Google и још 62 — вуче из истог салда, уз доступне корејске пореске фактуре (세금계산서, корејски порески рачун). При регистрацији добијате **₩1,000 бесплатног кредита**; ваша прва допуна откључава **бонус од ₩5,000**. Корејска PIPA усклађеност (јужнокорејски закон о приватности) уграђена је унапред.

Овај репозиторијум прикупља **потврђене рецепте за интеграцију**. Сваки исечак у наставку тестiran је на живом gateway-у.

## Почетак

1. [Региструјте се](https://pleum.ai/signup) → Контролна табла → **API Keys** → издајте кључ (почиње са `plm_`).
2. Усмерите свој алат на основни URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Неки агенти (OpenCode, Crush) читају PLEUM_API_KEY — исти кључ, поставите оба.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Испитни тест:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

При регистрацији добијате ₩1,000 бесплатног кредита и ₩5,000 бонуса при првој допуни.

## Интеграције

| Категорија | Алати |
|---|---|
| [⚡ Покретач једном наредбом](#-pleum-cli--најбржи-пут) | `pleum` CLI |
| [🤖 Терминални агенти за кодирање](#-терминал--cli-агенти) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI агенти](#-ide--gui-агенти) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK-ови](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Мултимодални API](#-мултимодно--слика--аудио--видео) | Слике, TTS, STT, Видео, Уграђивања |
| [🔌 Све остало](#-више-агената) | ID-јеви у OpenRouter формату, LiteLLM проки, 15+ додатних агената |

---

## ⚡ pleum CLI — најбржи пут

Званични CLI покреће вашег омиљеног агента већ повезаног са PleumRouter-ом. Без дирања конфигурационих датотека.

```bash
npm install -g pleumrouter        # или: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # пријава кроз прегледач, кључ аутоматски издат и сачуван
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # терминални чет REPL
pleum models                      # испиши све моделе са ценама
```

Подржано за ауто-покретање: `claude` · `aider` · `codex` · `goose` · `openhands` (плус исечци конфигурације за `opencode` · `crush`). Ваше постојеће конфигурације алата се никада не мењају.

---

## 🤖 Терминал / CLI агенти

### Claude Code (Anthropic-компатибилан)

Claude Code и алати Claude Agent SDK повезују се преко Anthropic-компатибилне `/v1/messages` крајње тачке.

```bash
# ANTHROPIC_BASE_URL је ROOT (без /v1) — CLI сам додаје /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Званични CLI преферира ANTHROPIC_API_KEY; поставите оба ради сигурности.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Немојте** стављати `/v1` у `ANTHROPIC_BASE_URL` — постаће `/v1/v1/messages` и неће успети. Позиви алата и streaming раде од кра до кра, чак и када се усмеравају на OpenAI-компатибилне моделе.

### Codex CLI (Responses API)

Codex се повезује преко OpenAI Responses API-ја (`/v1/responses`); путања Chat Completions уклоњена је из Codex-а у фебруару 2026.

```toml
# ~/.codex/config.toml
# model / model_provider су кључеви на нивоу document-root (мора бити изнад [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex додаје /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex подржава само Responses API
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
// opencode.json   (или: /connect → Other)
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

# Goose / OpenHands: префиксирајте id модела са openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

Узводни Gemini CLI има слабу подршку за спољне OpenAI-компатибилне крајње тачке; можда ће вам требати OpenAI-компатибилни омотач или fork.

---

## 🖥 IDE / GUI агенти

### Cline · Roo Code · Kilo Code · Cursor

Изаберите **OpenAI Compatible** (или **Custom OpenAI**) као пружаоца и налепите:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Увек користите **OpenAI Compatible утор** — наменски OpenRouter унос тврдо је кодиран на openrouter.ai и неће успети. **Cursor** захтева `/v1` у основном URL-у и непразно поље кључа. **Kilo Code** има познати проблем (#681) где се прилагођени основни URL не прослеђује у листу модела — унесите ID модела ручно.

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

Са `model: AUTODETECT` Continue аутоматски повлачи листу модела.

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

Називи поља могу се разликовати у зависности од верзије Zed-а — проверите Zed документацију.

---

## 📦 SDK-ови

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
    base_url="https://router.pleum.ai",   # root, без /v1 — SDK додаје /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # било који PleumRouter модел ради
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Мултимодно — слика · аудио · видео

Све модалитете су OpenAI-компатибилне HTTP крајње тачке на истом кључу. Изаберите модел који подржава модалитет са [`GET /v1/models`](https://pleum.ai/models).

```bash
# Генерисање слике
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Текст-у-говор (враћа аудио бајтове; трошак у X-Cost-Krw заглављу)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Говор-у-текст (multipart учитавање)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Генерисање видеа је асинхроно: POST враћа job_id, затим анкетирајте GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Површина API-ја

| Крајња тачка | Протокол |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, алати, вид) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Генерисање слика |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Асинхрони видео |
| `GET /v1/models` | Каталог модела (јавни) |
| `GET /v1/credits` | Салдо |

---

## 🔌 Више агената

Већина агената који овде нису наведени ради исто — поставите OpenAI-компатибилни основни URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** и више.

Преко Anthropic-компатибилног `/v1/messages`: **claude-code-router** се такође повезује помоћу `ANTHROPIC_BASE_URL`.

**ID-јеви модела**: пронађите их на `GET /v1/models` или на [страници модела](https://pleum.ai/models). Cline, Continue, OpenCode и други аутоматски повлаче листу. ID-јеви у OpenRouter формату (`openai/gpt-4.1`) аутоматски се претварају.

**LiteLLM проки** (Aider, OpenHands, Open Interpreter, SWE-agent и gptme темеље се на LiteLLM-у и повезују се директно — али ако задржите LiteLLM проки):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ префикс → OpenAI-компатибилна рута
      api_base: https://router.pleum.ai/v1           # НЕМОЈТЕ додати /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Допринос

Да ли сте покренули PleumRouter са алатом који није овде наведен? PR су добродошли — додајте одељак са **тестираним** конфигурационим исечком (основни URL, env променљива кључа, формат ID-ја модела и све замке).

## Лиценца

[MIT](LICENSE)
