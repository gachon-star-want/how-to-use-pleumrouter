<div align="center">

# How to use PleumRouter

**Један API кључ за 350+ AI модела — OpenAI-компатибилан, наплаћује се у KRW.**

[Веб](https://router.pleum.ai) · [Документација](https://router.pleum.ai/docs) · [Модели](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter је AI gateway изграђен за корејско тржиште: један кључ (`plm_…`), један основни URL, 350+ модела — GPT, Claude, Gemini, DeepSeek, Qwen, Solar и више. Говори протоколима **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** и **Google Gemini**, тако да се готово сваки агент за кодирање, IDE додатак и SDK повезују малом изменом конфигурације. Текст, уграђивања, слика, говор, музика, видео и 3D пролазе кроз исти кључ.

**Зашто PleumRouter?** Уместо да жонглирате страним кредитним картицама и USD рачунима по пружаоцу, једном **допуните KRW кредит**, а сваки модел вуче из истог салда. Нема марже на цене модела нити месечне претплате; приликом допуне наплаћује се накнада платформе. Корејске пореске фактуре (세금계산서) издају се на захтев након верификације фирме, а маскирање PII може се укључити за сваки API кључ.

Овај репозиторијум прикупља рецепте за интеграцију који прате [званични cookbook](https://router.pleum.ai/docs/cookbook). Последња провера према документацији и актуелном каталогу модела: 2026-12-22.

> ⚠️ API хост је `apirouter.pleum.ai`. Ако сте неки алат подесили са старим основним URL-ом `router.pleum.ai/v1`, промените га.

## Почетак

1. [Региструјте се](https://router.pleum.ai/signup) → Контролна табла → **API Keys** → издајте кључ (почиње са `plm_`).
2. Усмерите свој алат на основни URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Неки алати уместо тога читају OPENAI_BASE_URL — иста вредност, поставите оба.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Испитни тест:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Актуелне накнаде и бонуси при регистрацији налазе се на [страници са ценама](https://router.pleum.ai/docs/pricing).

## Интеграције

| Категорија | Алати |
|---|---|
| [⚡ Покретач једном наредбом](#cli) | `pleum` CLI |
| [🤖 Терминалски агенти за кодирање](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI агенти](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK-ови](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Мултимодални API](#multimodal) | Слике, TTS, STT, Видео, Уграђивања |
| [🔌 Све остало](#more) | ID-јеви у OpenRouter формату, LiteLLM proxy, 15+ додатних агената |

---

## <a id="cli"></a>⚡ pleum CLI — најбржи пут

Званични CLI покреће вашег омиљеног агента већ повезаног са PleumRouter-ом.

```bash
npm install -g pleumrouter        # или: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # пријава кроз прегледач (SSH/CI: pleum login --device)
pleum claude                      # такође: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # терминални чет REPL
pleum models                      # испиши све моделе са ценама
```

Аутоматско покретање подржано је за: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` примењује своја подешавања само на то покретање. Једини изузетак је Antigravity (`agy`): његов `settings.json` мења се током рада и враћа по изласку.

---

## <a id="terminal"></a>🤖 Терминал / CLI агенти

### Claude Code (Anthropic-компатибилан)

Claude Code и алати Claude Agent SDK повезују се преко Anthropic-компатибилне `/v1/messages` крајње тачке.

```bash
# ANTHROPIC_BASE_URL је ROOT (без /v1) — CLI сам додаје /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # мора бити изричито празно

claude --model claude-sonnet-5
```

Ако сте раније били пријављени у Claude Code, једном покрените `/logout`, поново га покрените и проверите основни URL помоћу `/status`.

> ⚠️ **Немојте** стављати `/v1` у `ANTHROPIC_BASE_URL` — постаће `/v1/v1/messages` и неће успети. Позиви алата и streaming раде од кра до кра, чак и када се усмеравају на OpenAI-компатибилне моделе.

### Codex CLI (Responses API)

Codex се повезује преко OpenAI Responses API-ја (`/v1/responses`); путања Chat Completions уклоњена је из Codex-а у фебруару 2026.

```toml
# ~/.codex/config.toml
# model / model_provider су кључеви на нивоу document-root (мора бити изнад [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex додаје /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex подржава само Responses API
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
// opencode.json   (или: /connect → Other)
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

# Само за Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: префиксирајте id модела са openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Оба користе Google-ов изворни `/v1beta` формат, па је основни URL корен без `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity занемарује кључ осим ако `~/.gemini/antigravity-cli/settings.json` не садржи `"modelProvider": "gemini"`. `pleum agy` то ради уместо вас.

---

## <a id="ide"></a>🖥 IDE / GUI агенти

### Cline · Roo Code · Kilo Code · Cursor

Изаберите **OpenAI Compatible** (или **Custom OpenAI**) као пружаоца и налепите:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Увек користите **OpenAI Compatible утор** — наменски OpenRouter унос тврдо је кодиран на openrouter.ai и неће успети. **Cursor** захтева `/v1` у основном URL-у и непразно поље кључа. **Kilo Code**: ако листа модела остане празна, унесите ID модела ручно.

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

Са `model: AUTODETECT` Continue аутоматски повлачи листу модела.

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

Називи поља могу се разликовати у зависности од верзије Zed-а — проверите Zed документацију.

### Claude Desktop · Codex Desktop

**Codex Desktop**: покрените `pleum wire codex`. Наредба уписује наменски кључ и пружаоца PleumRouter у `~/.codex/config.toml`, након чега се коришћење Codex-а наплаћује из вашег PleumRouter кредита док не покренете `pleum unwire codex`.

**Claude Desktop**: укључите програмерски режим (Help → Troubleshooting → Enable Developer Mode), отворите Developer → Configure Third-Party Inference и унесите:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Комплетна упутства: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK-ови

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
    base_url="https://apirouter.pleum.ai",   # root, без /v1 — SDK додаје /v1/messages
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

## <a id="multimodal"></a>🎨 Мултимодно — слика · аудио · видео

Ове крајње тачке користе исти кључ. Путање прате OpenAI тамо где постоји пандан, али прихваћени параметри зависе од модела — погледајте [API референцу](https://router.pleum.ai/docs/api). Да бисте пронашли друге моделе за сваку модалност, користите [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Генерисање слике
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Текст-у-говор (враћа аудио бајтове; трошак у X-Cost-Krw заглављу)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Говор-у-текст (multipart учитавање)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Генерисање видеа је асинхроно: POST враћа job_id, затим анкетирајте GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Површина API-ја

| Крајња тачка | Протокол |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, алати, вид) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Генерисање · уређивање слика |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Асинхрона музика |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Асинхрони видео |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Асинхрони 3D |
| `GET /v1/models` | Каталог модела (јавни) |
| `GET /v1/credits` | Салдо |

---

## <a id="more"></a>🔌 Више агената

Већина агената који овде нису наведени ради исто — поставите OpenAI-компатибилни основни URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** и више.

Преко Anthropic-компатибилног `/v1/messages`: **claude-code-router** се такође повезује помоћу `ANTHROPIC_BASE_URL`.

**ID-јеви модела**: пронађите их на `GET /v1/models` или на [страници модела](https://router.pleum.ai/models). Continue аутоматски повлачи листу; за OpenCode и неке друге модели морају бити уписани у њихову конфигурациону датотеку. ID-јеви у OpenRouter формату (`openai/gpt-5.5`) аутоматски се претварају.

**LiteLLM проки** (Aider, OpenHands, Open Interpreter, SWE-agent и gptme темеље се на LiteLLM-у и повезују се директно — али ако задржите LiteLLM проки):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ префикс → OpenAI-компатибилна рута
      api_base: https://apirouter.pleum.ai/v1        # НЕ додајте /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Допринос

Да ли сте покренули PleumRouter са алатом који није овде наведен? PR су добродошли — додајте одељак са **тестираним** конфигурационим исечком (основни URL, env променљива кључа, формат ID-ја модела и све замке).

## Лиценца

[MIT](LICENSE)
