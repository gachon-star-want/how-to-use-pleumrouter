<div align="center">

# Как да използваме PleumRouter

**Един API ключ за 480+ AI модела — съвместим с OpenAI, плащане в KRW.**

[Сайт](https://pleum.ai) · [Документация](https://pleum.ai/docs) · [Модели](https://pleum.ai/models) · [Пясъчник](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter е AI шлюз, създаден за корейския пазар: един ключ (`plm_…`), един базов URL, 480+ модела от 65 доставчика — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE и други. Той поддържа **OpenAI Chat Completions**, **Anthropic Messages** и **OpenAI Responses**, така че почти всеки кодинг-агент, плъгин за IDE и SDK се свързват с едноредова промяна на конфигурацията. Текст, ембединг, изображения, реч и видео — всичко минава през същия ключ.

**Защо PleumRouter?** Вместо да жонглирате с чуждестранни кредитни карти и доларови фактури за всеки доставчик, вие зареждате **KRW кредит веднъж** и всеки модел — OpenAI, Anthropic, Google и още 62 — се разплаща от един и същ баланс. Налични са корейски данъчни фактури (세금계산서). При регистрация получавате **₩1,000 безплатен кредит**, а първото зареждане отключва **бонус ₩5,000**. Съответствието с корейския закон PIPA (южнокорейски закон за защита на личните данни) е вградено.

Това хранилище събира **проверени рецепти за интеграция**. Всеки снипет по-долу е тестван срещу живия шлюз.

## Как да започнете

1. [Регистрирайте се](https://pleum.ai/signup) → Табло → **API Keys** → издайте ключ (започва с `plm_`).
2. Насочете инструмента си към базовия URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Някои агенти (OpenCode, Crush) четат PLEUM_API_KEY — същият ключ, задайте и двете.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Тест за връзка:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

При регистрация получавате ₩1,000 безплатен кредит и бонус ₩5,000 при първото зареждане.

## Интеграции

| Категория | Инструменти |
|---|---|
| [⚡ Стартиране с една команда](#-pleum-cli--най-бързият-път) | `pleum` CLI |
| [🤖 Терминални кодинг-агенти](#-терминални--cli-агенти) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI агенти](#-ide--gui-агенти) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Мултимодален API](#-мултимодалност--изображения--аудио--видео) | Изображения, TTS, STT, видео, ембединг |
| [🔌 Всичко останало](#-други-агенти) | ID в стил OpenRouter, LiteLLM proxy, още 15+ агента |

---

## ⚡ pleum CLI — най-бързият път

Официалният CLI стартира любимия ви агент вече свързан към PleumRouter. Без допир до конфигурационни файлове.

```bash
npm install -g pleumrouter        # или: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # вход през браузъра, ключът се издава и запазва автоматично
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # терминален чат-REPL
pleum models                      # списък на всички модели с цени
```

Поддръжка за авто-стартиране: `claude` · `aider` · `codex` · `goose` · `openhands` (плюс конфиг-снипети за `opencode` · `crush`). Съществуващите конфигурации на вашите инструменти не се променят.

---

## 🤖 Терминални / CLI агенти

### Claude Code (Anthropic-съвместим)

Claude Code и инструментите на Claude Agent SDK се свързват чрез Anthropic-съвместимия ендпойнт `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL е ROOT (без /v1) — CLI сам добавя /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Официалният CLI предпочита ANTHROPIC_API_KEY; задайте и двете за сигурност.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Не** слагайте `/v1` в `ANTHROPIC_BASE_URL` — става `/v1/v1/messages` и заявката пропада. Tool calls и стрийминг работят цялостно, дори при маршрутизиране към OpenAI-съвместими модели.

### Codex CLI (Responses API)

Codex се свързва чрез OpenAI Responses API (`/v1/responses`); пътят Chat Completions беше премахнат от Codex през февруари 2026 г.

```toml
# ~/.codex/config.toml
# model / model_provider са ключове на коренно ниво на документа (трябва да са над [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex добавя /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex поддържа само Responses API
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

# Goose / OpenHands: добавете префикса openai/ към id на модела
#   model = openai/gpt-4.1
```

### Gemini CLI

Ъпстрийм Gemini CLI има слаба поддръжка за външни OpenAI-съвместими ендпойнти; може да ви трябва OpenAI-съвместима обвивка или форк.

---

## 🖥 IDE / GUI агенти

### Cline · Roo Code · Kilo Code · Cursor

Изберете **OpenAI Compatible** (или **Custom OpenAI**) като доставчик и поставете:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Винаги използвайте слота **OpenAI Compatible** — специалното поле OpenRouter е хардкоднато към openrouter.ai и ще пропадне. **Cursor** изисква `/v1` в базовия URL и непразно поле за ключ. **Kilo Code** има известен бъг (#681): персонализираният базов URL не се подава при извличане на списъка с модели — въвеждайте ID на модела ръчно.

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

С `model: AUTODETECT` Continue автоматично изтегля списъка с модели.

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

Имената на полетата могат да варират според версията на Zed — проверете документацията на Zed.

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
    base_url="https://router.pleum.ai",   # корен, без /v1 — SDK добавя /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # работи всеки PleumRouter модел
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Мултимодалност — изображения · аудио · видео

Всички модалности са OpenAI-съвместими HTTP ендпойнти на същия ключ. Изберете модел, който поддържа желаната модалност, от [`GET /v1/models`](https://pleum.ai/models).

```bash
# Генериране на изображения
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Синтез на реч (връща аудио байтове; цена в заглавката X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Разпознаване на реч (multipart качване)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Генерирането на видео е асинхронно: POST връща job_id, след което анкетирате GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API повърхнина

| Ендпойнт | Протокол |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (стрийминг, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Генериране на изображения |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Асинхронно видео |
| `GET /v1/models` | Каталог с модели (публичен) |
| `GET /v1/credits` | Баланс |

---

## 🔌 Други агенти

Повечето агенти, които не са изброени тук, работят по същия начин — задайте OpenAI-съвместимия базов URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** и други.

Чрез Anthropic-съвместимия `/v1/messages`: **claude-code-router** също се свързва чрез `ANTHROPIC_BASE_URL`.

**ID на модели**: намерете ги в `GET /v1/models` или на [страницата с модели](https://pleum.ai/models). Cline, Continue, OpenCode и други извличат списъка автоматично. ID във формат OpenRouter (`openai/gpt-4.1`) се конвертират автоматично.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent и gptme са базирани на LiteLLM и се свързват директно — но ако държите LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # префиксът openai/ → OpenAI-compat маршрут
      api_base: https://router.pleum.ai/v1           # НЕ добавяйте /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Принос

PleumRouter заработи с инструмент, който не е в списъка? PR са добре дошли — добавете раздел с **тестван** конфиг-снипет (базов URL, env на ключа, формат на ID на модела и всяки уловки).

## Лиценз

[MIT](LICENSE)
