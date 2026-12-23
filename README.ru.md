<div align="center">

# Как пользоваться PleumRouter

**Один API-ключ для 350+ ИИ-моделей — совместимость с OpenAI, оплата в KRW.**

[Сайт](https://router.pleum.ai) · [Документация](https://router.pleum.ai/docs) · [Модели](https://router.pleum.ai/models) · [Песочница](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter — это ИИ-шлюз, созданный для корейского рынка: один ключ (`plm_…`), один базовый URL, 350+ моделей — GPT, Claude, Gemini, DeepSeek, Qwen, Solar и другие. Он поддерживает **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** и **Google Gemini**, поэтому практически любой кодинг-агент, плагин для IDE и SDK подключаются небольшой правкой конфига. Текст, эмбеддинги, изображения, речь, музыка, видео и 3D работают через один и тот же ключ.

**Зачем PleumRouter?** Вместо того чтобы жонглировать иностранными кредитками и счетами в долларах по каждому провайдеру, вы пополняете **кредит в KRW один раз** — и все модели списывают средства с общего баланса. Наценки на цены моделей и ежемесячной платы нет; при пополнении взимается комиссия платформы. Корейские налоговые счета (세금계산서) выставляются по запросу после верификации бизнеса, а маскирование PII можно включить для каждого API-ключа.

В этом репозитории собраны рецепты интеграции, следующие [официальному cookbook](https://router.pleum.ai/docs/cookbook). Последняя сверка с документацией и актуальным каталогом моделей: 2026-12-22.

> ⚠️ Хост API — `apirouter.pleum.ai`. Если вы настраивали инструмент со старым базовым URL `router.pleum.ai/v1`, измените его.

## С чего начать

1. [Зарегистрируйтесь](https://router.pleum.ai/signup) → Панель управления → **API Keys** → выпустите ключ (начинается с `plm_`).
2. Укажите в инструменте базовый URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Некоторые инструменты читают OPENAI_BASE_URL — то же значение, задайте обе переменные.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Проверка связи:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Актуальные комиссии и бонусы за регистрацию указаны на [странице цен](https://router.pleum.ai/docs/pricing).

## Интеграции

| Категория | Инструменты |
|---|---|
| [⚡ Запуск одной командой](#cli) | `pleum` CLI |
| [🤖 Терминальные кодинг-агенты](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI-агенты](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Мультимодальный API](#multimodal) | Изображения, TTS, STT, видео, эмбеддинги |
| [🔌 Всё остальное](#more) | ID в стиле OpenRouter, LiteLLM proxy, ещё 15+ агентов |

---

## <a id="cli"></a>⚡ pleum CLI — самый быстрый путь

Официальный CLI запускает ваш любимый агент уже подключённым к PleumRouter.

```bash
npm install -g pleumrouter        # или: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # вход через браузер (SSH/CI: pleum login --device)
pleum claude                      # также: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # терминальный чат-REPL
pleum models                      # список всех моделей с ценами
```

Автозапуск поддерживается для: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` применяет свои настройки только к этому запуску. Единственное исключение — Antigravity (`agy`): его `settings.json` изменяется на время запуска и восстанавливается при выходе.

---

## <a id="terminal"></a>🤖 Терминальные / CLI-агенты

### Claude Code (Anthropic-совместимый)

Claude Code и инструменты Claude Agent SDK подключаются через совместимый с Anthropic эндпоинт `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL — это ROOT (без /v1) — CLI сам добавляет /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # должен быть явно пустым

claude --model claude-sonnet-5
```

Если вы раньше входили в Claude Code, один раз выполните `/logout`, перезапустите его и проверьте базовый URL командой `/status`.

> ⚠️ **Не** добавляйте `/v1` в `ANTHROPIC_BASE_URL` — получится `/v1/v1/messages`, и запрос упадёт. Tool calls и стриминг работают сквозным образом, даже при маршрутизации на OpenAI-совместимые модели.

### Codex CLI (Responses API)

Codex подключается через OpenAI Responses API (`/v1/responses`); путь Chat Completions был убран из Codex в феврале 2026 года.

```toml
# ~/.codex/config.toml
# model / model_provider — это ключи корневого уровня документа (должны быть выше [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex добавляет /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex поддерживает только Responses API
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

# Только для Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: добавьте префикс openai/ к id модели
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Оба используют нативный формат Google `/v1beta`, поэтому базовый URL — это корень без `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity игнорирует ключ, если в `~/.gemini/antigravity-cli/settings.json` нет `"modelProvider": "gemini"`. `pleum agy` делает это за вас.

---

## <a id="ide"></a>🖥 IDE / GUI-агенты

### Cline · Roo Code · Kilo Code · Cursor

Выберите **OpenAI Compatible** (или **Custom OpenAI**) в качестве провайдера и вставьте:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Всегда используйте слот **OpenAI Compatible** — отдельное поле OpenRouter захардкожено на openrouter.ai и не сработает. Для **Cursor** нужен `/v1` в базовом URL и непустое поле ключа. **Kilo Code**: если список моделей остаётся пустым, введите ID модели вручную.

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

С `model: AUTODETECT` Continue автоматически подтягивает список моделей.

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

Имена полей могут отличаться в зависимости от версии Zed — сверьтесь с документацией Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: выполните `pleum wire codex`. Команда записывает отдельный ключ и провайдера PleumRouter в `~/.codex/config.toml`, после чего использование Codex списывается с вашего кредита PleumRouter, пока вы не выполните `pleum unwire codex`.

**Claude Desktop**: включите режим разработчика (Help → Troubleshooting → Enable Developer Mode), откройте Developer → Configure Third-Party Inference и введите:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Полные руководства: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # корень, без /v1 — SDK добавляет /v1/messages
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

## <a id="multimodal"></a>🎨 Мультимодальность — изображения · аудио · видео

Эти эндпоинты используют тот же ключ. Пути повторяют OpenAI там, где есть аналог, но набор принимаемых параметров зависит от модели — см. [справочник API](https://router.pleum.ai/docs/api). Чтобы найти другие модели для каждой модальности, используйте [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Генерация изображений
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Синтез речи (возвращает аудиобайты; стоимость — в заголовке X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Распознавание речи (multipart-загрузка)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Генерация видео асинхронна: POST возвращает job_id, затем опрашиваете GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API-поверхность

| Эндпоинт | Протокол |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (стриминг, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Генерация · редактирование изображений |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Асинхронная музыка |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Асинхронное видео |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Асинхронное 3D |
| `GET /v1/models` | Каталог моделей (публичный) |
| `GET /v1/credits` | Баланс |

---

## <a id="more"></a>🔌 Другие агенты

Большинство агентов, не перечисленных здесь, работают так же — укажите OpenAI-совместимый базовый URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** и другие.

Через Anthropic-совместимый `/v1/messages`: **claude-code-router** также подключается через `ANTHROPIC_BASE_URL`.

**ID моделей**: ищите их в `GET /v1/models` или на [странице моделей](https://router.pleum.ai/models). Continue подтягивает список автоматически; для OpenCode и некоторых других модели нужно прописать в их конфиг-файле. ID в формате OpenRouter (`openai/gpt-5.5`) конвертируются автоматически.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent и gptme основаны на LiteLLM и подключаются напрямую — но если вы держите LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # префикс openai/ → OpenAI-compat маршрут
      api_base: https://apirouter.pleum.ai/v1        # НЕ добавляйте /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Участие в проекте

PleumRouter заработал с инструментом, которого нет в списке? PR приветствуются — добавьте раздел с **протестированным** конфиг-сниппетом (базовый URL, env ключа, формат ID модели и любые нюансы).

## Лицензия

[MIT](LICENSE)
