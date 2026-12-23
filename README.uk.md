<div align="center">

# Як користуватися PleumRouter

**Один API-ключ для 350+ ШІ-моделей — сумісність із OpenAI, оплата в KRW.**

[Сайт](https://router.pleum.ai) · [Документація](https://router.pleum.ai/docs) · [Моделі](https://router.pleum.ai/models) · [Пісочниця](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter — це ШІ-шлюз, створений для корейського ринку: один ключ (`plm_…`), один базовий URL, 350+ моделей — GPT, Claude, Gemini, DeepSeek, Qwen, Solar та інші. Він підтримує **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** і **Google Gemini**, тому майже будь-який кодинг-агент, плагін для IDE та SDK підключаються невеликою зміною конфігу. Текст, ембеддинги, зображення, мовлення, музика, відео та 3D працюють через той самий ключ.

**Навіщо PleumRouter?** Замість того, щоб жонглювати іноземними картками та рахунками в доларах по кожному провайдеру, ви поповнюєте **кредит у KRW один раз** — і всі моделі списують кошти зі спільного балансу. Націнки на ціни моделей і щомісячної плати немає; під час поповнення стягується комісія платформи. Корейські податкові рахунки (세금계산서) виставляються на запит після верифікації бізнесу, а маскування PII можна ввімкнути для кожного API-ключа.

У цьому репозиторії зібрано рецепти інтеграції, що відповідають [офіційному cookbook](https://router.pleum.ai/docs/cookbook). Востаннє звірено з документацією та актуальним каталогом моделей: 2026-12-22.

> ⚠️ Хост API — `apirouter.pleum.ai`. Якщо ви налаштовували інструмент зі старим базовим URL `router.pleum.ai/v1`, змініть його.

## З чого почати

1. [Зареєструйтесь](https://router.pleum.ai/signup) → Панель керування → **API Keys** → випустіть ключ (починається з `plm_`).
2. Вкажіть у інструменті базовий URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Деякі інструменти читають OPENAI_BASE_URL — те саме значення, задайте обидві змінні.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Перевірка зв'язку:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Актуальні комісії та бонуси за реєстрацію наведено на [сторінці цін](https://router.pleum.ai/docs/pricing).

## Інтеграції

| Категорія | Інструменти |
|---|---|
| [⚡ Запуск однією командою](#cli) | `pleum` CLI |
| [🤖 Термінальні кодинг-агенти](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI-агенти](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Мультимодальний API](#multimodal) | Зображення, TTS, STT, відео, ембеддинги |
| [🔌 Усе інше](#more) | ID у стилі OpenRouter, LiteLLM proxy, ще 15+ агентів |

---

## <a id="cli"></a>⚡ pleum CLI — найшвидший шлях

Офіційний CLI запускає ваш улюблений агент вже підключеним до PleumRouter.

```bash
npm install -g pleumrouter        # або: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # вхід через браузер (SSH/CI: pleum login --device)
pleum claude                      # також: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # термінальний чат-REPL
pleum models                      # список усіх моделей з цінами
```

Автозапуск підтримується для: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` застосовує свої налаштування лише до цього запуску. Єдиний виняток — Antigravity (`agy`): його `settings.json` змінюється на час запуску та відновлюється під час виходу.

---

## <a id="terminal"></a>🤖 Термінальні / CLI-агенти

### Claude Code (Anthropic-сумісний)

Claude Code та інструменти Claude Agent SDK підключаються через сумісний з Anthropic ендпоінт `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL — це ROOT (без /v1) — CLI сам додає /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # має бути явно порожнім

claude --model claude-sonnet-5
```

Якщо ви раніше входили в Claude Code, один раз виконайте `/logout`, перезапустіть його та перевірте базовий URL командою `/status`.

> ⚠️ **Не** додавайте `/v1` у `ANTHROPIC_BASE_URL` — вийде `/v1/v1/messages`, і запит впаде. Tool calls та стрімінг працюють наскрізь, навіть при маршрутизації на OpenAI-сумісні моделі.

### Codex CLI (Responses API)

Codex підключається через OpenAI Responses API (`/v1/responses`); шлях Chat Completions було прибрано з Codex у лютому 2026 року.

```toml
# ~/.codex/config.toml
# model / model_provider — це ключі кореневого рівня документа (мають бути вище [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex додає /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex підтримує лише Responses API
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
// opencode.json   (або: /connect → Other)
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

# Лише для Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: додайте префікс openai/ до id моделі
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Обидва використовують нативний формат Google `/v1beta`, тому базовий URL — це корінь без `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ігнорує ключ, якщо в `~/.gemini/antigravity-cli/settings.json` немає `"modelProvider": "gemini"`. `pleum agy` робить це за вас.

---

## <a id="ide"></a>🖥 IDE / GUI-агенти

### Cline · Roo Code · Kilo Code · Cursor

Оберіть **OpenAI Compatible** (або **Custom OpenAI**) як провайдера та вставте:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Завжди використовуйте слот **OpenAI Compatible** — окреме поле OpenRouter захардкоджене на openrouter.ai і не спрацює. Для **Cursor** потрібен `/v1` у базовому URL та непорожнє поле ключа. **Kilo Code**: якщо список моделей залишається порожнім, введіть ID моделі вручну.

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

З `model: AUTODETECT` Continue автоматично підтягує список моделей.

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

Імена полів можуть відрізнятися залежно від версії Zed — звірьтесь із документацією Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: виконайте `pleum wire codex`. Команда записує окремий ключ і провайдера PleumRouter у `~/.codex/config.toml`, після чого використання Codex списується з вашого кредиту PleumRouter, доки ви не виконаєте `pleum unwire codex`.

**Claude Desktop**: увімкніть режим розробника (Help → Troubleshooting → Enable Developer Mode), відкрийте Developer → Configure Third-Party Inference і введіть:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Повні посібники: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # корінь, без /v1 — SDK додає /v1/messages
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

## <a id="multimodal"></a>🎨 Мультимодальність — зображення · аудіо · відео

Ці ендпоінти використовують той самий ключ. Шляхи повторюють OpenAI там, де є відповідник, але набір прийнятних параметрів залежить від моделі — див. [довідник API](https://router.pleum.ai/docs/api). Щоб знайти інші моделі для кожної модальності, скористайтеся [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Генерація зображень
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Синтез мовлення (повертає аудіобайти; вартість — у заголовку X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Розпізнавання мовлення (multipart-завантаження)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Генерація відео асинхронна: POST повертає job_id, потім опитуєте GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API-поверхня

| Ендпоінт | Протокол |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (стрімінг, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Генерація · редагування зображень |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Асинхронна музика |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Асинхронне відео |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Асинхронне 3D |
| `GET /v1/models` | Каталог моделей (публічний) |
| `GET /v1/credits` | Баланс |

---

## <a id="more"></a>🔌 Інші агенти

Більшість агентів, не перелічених тут, працюють так само — вкажіть OpenAI-сумісний базовий URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** та інші.

Через Anthropic-сумісний `/v1/messages`: **claude-code-router** також підключається через `ANTHROPIC_BASE_URL`.

**ID моделей**: шукайте їх у `GET /v1/models` або на [сторінці моделей](https://router.pleum.ai/models). Continue підтягує список автоматично; для OpenCode та деяких інших моделі треба прописати в їхньому конфіг-файлі. ID у форматі OpenRouter (`openai/gpt-5.5`) конвертуються автоматично.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent та gptme засновані на LiteLLM і підключаються напряму — але якщо ви тримаєте LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # префікс openai/ → OpenAI-compat маршрут
      api_base: https://apirouter.pleum.ai/v1        # НЕ додавайте /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Участь у проєкті

PleumRouter запрацював з інструментом, якого немає в списку? PR вітаються — додайте розділ із **протестованим** конфіг-сніпетом (базовий URL, env ключа, формат ID моделі та будь-які нюанси).

## Ліцензія

[MIT](LICENSE)
