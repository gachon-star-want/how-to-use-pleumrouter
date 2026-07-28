<div align="center">

# Як користуватися PleumRouter

**Один API-ключ для 480+ ШІ-моделей — сумісність із OpenAI, оплата в KRW.**

[Сайт](https://pleum.ai) · [Документація](https://pleum.ai/docs) · [Моделі](https://pleum.ai/models) · [Пісочниця](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter — це ШІ-шлюз, створений для корейського ринку: один ключ (`plm_…`), один базовий URL, 480+ моделей від 65 провайдерів — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE та інші. Він підтримує **OpenAI Chat Completions**, **Anthropic Messages** і **OpenAI Responses**, тому майже будь-який кодинг-агент, плагін для IDE та SDK підключаються заміною одного рядка конфігу. Текст, ембеддинги, зображення, мовлення та відео працюють через той самий ключ.

**Навіщо PleumRouter?** Замість того, щоб жонглювати іноземними картками та рахунками в доларах по кожному провайдеру, ви поповнюєте **кредит у KRW один раз** — і кожна модель (OpenAI, Anthropic, Google та ще 62) списує кошти із спільного балансу. Доступні корейські податкові рахунки (세금계산서). Після реєстрації ви отримуєте **₩1,000 безкоштовного кредиту**, а перше поповнення відкриває **бонус ₩5,000**. Відповідність корейському закону PIPA (південнокорейський закон про конфіденційність) вбудована за замовчуванням.

Цей репозиторій — колекція **перевірених рецептів інтеграції**. Кожен сніпет нижче протестовано на живому шлюзі.

## З чого почати

1. [Зареєструйтесь](https://pleum.ai/signup) → Панель керування → **API Keys** → випустіть ключ (починається з `plm_`).
2. Вкажіть у інструменті базовий URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Деякі агенти (OpenCode, Crush) читають PLEUM_API_KEY — той самий ключ, задайте обидві змінні.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Перевірка зв'язку:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Після реєстрації ви отримуєте ₩1,000 безкоштовного кредиту та бонус ₩5,000 за перше поповнення.

## Інтеграції

| Категорія | Інструменти |
|---|---|
| [⚡ Запуск однією командою](#-pleum-cli--найшвидший-шлях) | `pleum` CLI |
| [🤖 Термінальні кодинг-агенти](#-термінальні--cli-агенти) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI-агенти](#-ide--gui-агенти) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Мультимодальний API](#-мультимодальність--зображення--аудіо--відео) | Зображення, TTS, STT, відео, ембеддинги |
| [🔌 Усе інше](#-інші-агенти) | ID у стилі OpenRouter, LiteLLM proxy, ще 15+ агентів |

---

## ⚡ pleum CLI — найшвидший шлях

Офіційний CLI запускає ваш улюблений агент вже підключеним до PleumRouter. Без жодних правок конфігів.

```bash
npm install -g pleumrouter        # або: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # вхід через браузер, ключ випускається та зберігається автоматично
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # термінальний чат-REPL
pleum models                      # список усіх моделей з цінами
```

Автозапуск підтримується для: `claude` · `aider` · `codex` · `goose` · `openhands` (плюс конфіг-сніпети для `opencode` · `crush`). Існуючі конфіги ваших інструментів не змінюються.

---

## 🤖 Термінальні / CLI-агенти

### Claude Code (Anthropic-сумісний)

Claude Code та інструменти Claude Agent SDK підключаються через сумісний з Anthropic ендпоінт `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL — це ROOT (без /v1) — CLI сам додає /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Офіційний CLI віддає перевагу ANTHROPIC_API_KEY; задайте обидві змінні для надійності.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Не** додавайте `/v1` у `ANTHROPIC_BASE_URL` — вийде `/v1/v1/messages`, і запит впаде. Tool calls та стрімінг працюють наскрізь, навіть при маршрутизації на OpenAI-сумісні моделі.

### Codex CLI (Responses API)

Codex підключається через OpenAI Responses API (`/v1/responses`); шлях Chat Completions було прибрано з Codex у лютому 2026 року.

```toml
# ~/.codex/config.toml
# model / model_provider — це ключі кореневого рівня документа (мають бути вище [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex додає /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex підтримує лише Responses API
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
// opencode.json   (або: /connect → Other)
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

# Goose / OpenHands: додайте префікс openai/ до id моделі
#   model = openai/gpt-4.1
```

### Gemini CLI

У апстрім-версії Gemini CLI слабка підтримка зовнішніх OpenAI-сумісних ендпоінтів; може знадобитися OpenAI-сумісна обгортка або форк.

---

## 🖥 IDE / GUI-агенти

### Cline · Roo Code · Kilo Code · Cursor

Оберіть **OpenAI Compatible** (або **Custom OpenAI**) як провайдера та вставте:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Завжди використовуйте слот **OpenAI Compatible** — окреме поле OpenRouter захардкоджене на openrouter.ai і не спрацює. Для **Cursor** потрібен `/v1` у базовому URL та непорожнє поле ключа. У **Kilo Code** є відомий баг (#681): кастомний базовий URL не передається під час отримання списку моделей — вводьте ID моделі вручну.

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

З `model: AUTODETECT` Continue автоматично підтягує список моделей.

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

Імена полів можуть відрізнятися залежно від версії Zed — звірьтесь із документацією Zed.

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
    base_url="https://router.pleum.ai",   # корінь, без /v1 — SDK додає /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # підійде будь-яка модель PleumRouter
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Мультимодальність — зображення · аудіо · відео

Усі модальності — це OpenAI-сумісні HTTP-ендпоінти на тому самому ключі. Оберіть модель, що підтримує потрібну модальність, із [`GET /v1/models`](https://pleum.ai/models).

```bash
# Генерація зображень
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Синтез мовлення (повертає аудіобайти; вартість — у заголовку X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Розпізнавання мовлення (multipart-завантаження)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Генерація відео асинхронна: POST повертає job_id, потім опитуєте GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API-поверхня

| Ендпоінт | Протокол |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (стрімінг, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Генерація зображень |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Асинхронне відео |
| `GET /v1/models` | Каталог моделей (публічний) |
| `GET /v1/credits` | Баланс |

---

## 🔌 Інші агенти

Більшість агентів, не перелічених тут, працюють так само — вкажіть OpenAI-сумісний базовий URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** та інші.

Через Anthropic-сумісний `/v1/messages`: **claude-code-router** також підключається через `ANTHROPIC_BASE_URL`.

**ID моделей**: шукайте їх у `GET /v1/models` або на [сторінці моделей](https://pleum.ai/models). Cline, Continue, OpenCode та інші підтягують список автоматично. ID у форматі OpenRouter (`openai/gpt-4.1`) конвертуються автоматично.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent та gptme засновані на LiteLLM і підключаються напряму — але якщо ви тримаєте LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # префікс openai/ → OpenAI-compat маршрут
      api_base: https://router.pleum.ai/v1           # НЕ додавайте /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Участь у проєкті

PleumRouter запрацював з інструментом, якого немає в списку? PR вітаються — додайте розділ із **протестованим** конфіг-сніпетом (базовий URL, env ключа, формат ID моделі та будь-які нюанси).

## Ліцензія

[MIT](LICENSE)
