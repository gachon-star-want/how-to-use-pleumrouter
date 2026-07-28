<div align="center">

# Как пользоваться PleumRouter

**Один API-ключ для 480+ ИИ-моделей — совместимость с OpenAI, оплата в KRW.**

[Сайт](https://pleum.ai) · [Документация](https://pleum.ai/docs) · [Модели](https://pleum.ai/models) · [Песочница](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter — это ИИ-шлюз, созданный для корейского рынка: один ключ (`plm_…`), один базовый URL, 480+ моделей от 65 провайдеров — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE и другие. Он поддерживает **OpenAI Chat Completions**, **Anthropic Messages** и **OpenAI Responses**, поэтому практически любой кодинг-агент, плагин для IDE и SDK подключаются однострочной заменой конфига. Текст, эмбеддинги, изображения, речь и видео работают через один и тот же ключ.

**Зачем PleumRouter?** Вместо того чтобы жонглировать иностранными кредитками и счетами в долларах по каждому провайдеру, вы пополняете **кредит в KRW один раз** — и каждая модель (OpenAI, Anthropic, Google и ещё 62) списывает средства с общего баланса. Доступны корейские налоговые счета (세금계산서). При регистрации вы получаете **₩1,000 бесплатного кредита**, а первое пополнение открывает **бонус ₩5,000**. Соответствие корейскому закону PIPA (южнокорейский закон о конфиденциальности) встроено по умолчанию.

Этот репозиторий — коллекция **проверенных рецептов интеграции**. Каждый сниппет ниже протестирован на живом шлюзе.

## С чего начать

1. [Зарегистрируйтесь](https://pleum.ai/signup) → Панель управления → **API Keys** → выпустите ключ (начинается с `plm_`).
2. Укажите в инструменте базовый URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Некоторые агенты (OpenCode, Crush) читают PLEUM_API_KEY — тот же ключ, задайте обе переменные.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Проверка связи:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

При регистрации вы получаете ₩1,000 бесплатного кредита и бонус ₩5,000 за первое пополнение.

## Интеграции

| Категория | Инструменты |
|---|---|
| [⚡ Запуск одной командой](#-pleum-cli--самый-быстрый-путь) | `pleum` CLI |
| [🤖 Терминальные кодинг-агенты](#-терминальные--cli-агенты) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI-агенты](#-ide--gui-агенты) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Мультимодальный API](#-мультимодальность--изображения--аудио--видео) | Изображения, TTS, STT, видео, эмбеддинги |
| [🔌 Всё остальное](#-другие-агенты) | ID в стиле OpenRouter, LiteLLM proxy, ещё 15+ агентов |

---

## ⚡ pleum CLI — самый быстрый путь

Официальный CLI запускает ваш любимый агент уже подключённым к PleumRouter. Никаких правок конфигов.

```bash
npm install -g pleumrouter        # или: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # вход через браузер, ключ выпускается и сохраняется автоматически
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # терминальный чат-REPL
pleum models                      # список всех моделей с ценами
```

Автозапуск поддерживается для: `claude` · `aider` · `codex` · `goose` · `openhands` (плюс конфиг-сниппеты для `opencode` · `crush`). Существующие конфиги ваших инструментов не меняются.

---

## 🤖 Терминальные / CLI-агенты

### Claude Code (Anthropic-совместимый)

Claude Code и инструменты Claude Agent SDK подключаются через совместимый с Anthropic эндпоинт `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL — это ROOT (без /v1) — CLI сам добавляет /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Официальный CLI предпочитает ANTHROPIC_API_KEY; задайте обе переменные для надёжности.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Не** добавляйте `/v1` в `ANTHROPIC_BASE_URL` — получится `/v1/v1/messages`, и запрос упадёт. Tool calls и стриминг работают сквозным образом, даже при маршрутизации на OpenAI-совместимые модели.

### Codex CLI (Responses API)

Codex подключается через OpenAI Responses API (`/v1/responses`); путь Chat Completions был убран из Codex в феврале 2026 года.

```toml
# ~/.codex/config.toml
# model / model_provider — это ключи корневого уровня документа (должны быть выше [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex добавляет /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex поддерживает только Responses API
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

# Goose / OpenHands: добавьте префикс openai/ к id модели
#   model = openai/gpt-4.1
```

### Gemini CLI

У апстрим-версии Gemini CLI слабая поддержка внешних OpenAI-совместимых эндпоинтов; может понадобиться OpenAI-совместимая обёртка или форк.

---

## 🖥 IDE / GUI-агенты

### Cline · Roo Code · Kilo Code · Cursor

Выберите **OpenAI Compatible** (или **Custom OpenAI**) в качестве провайдера и вставьте:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Всегда используйте слот **OpenAI Compatible** — отдельное поле OpenRouter захардкожено на openrouter.ai и не сработает. Для **Cursor** нужен `/v1` в базовом URL и непустое поле ключа. В **Kilo Code** есть известный баг (#681): кастомный базовый URL не передаётся при получении списка моделей — вводите ID модели вручную.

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

С `model: AUTODETECT` Continue автоматически подтягивает список моделей.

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

Имена полей могут отличаться в зависимости от версии Zed — сверьтесь с документацией Zed.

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
    base_url="https://router.pleum.ai",   # корень, без /v1 — SDK добавляет /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # подойдёт любая модель PleumRouter
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Мультимодальность — изображения · аудио · видео

Все модальности — это OpenAI-совместимые HTTP-эндпоинты на том же ключе. Выберите модель, поддерживающую нужную модальность, из [`GET /v1/models`](https://pleum.ai/models).

```bash
# Генерация изображений
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Синтез речи (возвращает аудиобайты; стоимость — в заголовке X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Распознавание речи (multipart-загрузка)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Генерация видео асинхронна: POST возвращает job_id, затем опрашиваете GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API-поверхность

| Эндпоинт | Протокол |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (стриминг, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Генерация изображений |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Асинхронное видео |
| `GET /v1/models` | Каталог моделей (публичный) |
| `GET /v1/credits` | Баланс |

---

## 🔌 Другие агенты

Большинство агентов, не перечисленных здесь, работают так же — укажите OpenAI-совместимый базовый URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** и другие.

Через Anthropic-совместимый `/v1/messages`: **claude-code-router** также подключается через `ANTHROPIC_BASE_URL`.

**ID моделей**: ищите их в `GET /v1/models` или на [странице моделей](https://pleum.ai/models). Cline, Continue, OpenCode и другие подтягивают список автоматически. ID в формате OpenRouter (`openai/gpt-4.1`) конвертируются автоматически.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent и gptme основаны на LiteLLM и подключаются напрямую — но если вы держите LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # префикс openai/ → OpenAI-compat маршрут
      api_base: https://router.pleum.ai/v1           # НЕ добавляйте /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Участие в проекте

PleumRouter заработал с инструментом, которого нет в списке? PR приветствуются — добавьте раздел с **протестированным** конфиг-сниппетом (базовый URL, env ключа, формат ID модели и любые нюансы).

## Лицензия

[MIT](LICENSE)
