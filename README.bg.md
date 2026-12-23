<div align="center">

# Как да използваме PleumRouter

**Един API ключ за 350+ AI модела — съвместим с OpenAI, плащане в KRW.**

[Сайт](https://router.pleum.ai) · [Документация](https://router.pleum.ai/docs) · [Модели](https://router.pleum.ai/models) · [Пясъчник](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter е AI шлюз, създаден за корейския пазар: един ключ (`plm_…`), един базов URL, 350+ модела — GPT, Claude, Gemini, DeepSeek, Qwen, Solar и други. Той поддържа **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** и **Google Gemini**, така че почти всеки кодинг-агент, плъгин за IDE и SDK се свързват с малка промяна в конфигурацията. Текст, ембединг, изображения, реч, музика, видео и 3D — всичко минава през същия ключ.

**Защо PleumRouter?** Вместо да жонглирате с чуждестранни кредитни карти и доларови фактури за всеки доставчик, вие зареждате **KRW кредит веднъж** и всеки модел се разплаща от един и същ баланс. Няма надценка върху цените на моделите и няма месечна такса; при зареждане се начислява такса на платформата. Корейски данъчни фактури (세금계산서) се издават по заявка след потвърждаване на бизнеса, а маскирането на PII може да се включи за всеки API ключ.

Това хранилище събира рецепти за интеграция, които следват [официалния cookbook](https://router.pleum.ai/docs/cookbook). Последна проверка спрямо документацията и актуалния каталог с модели: 2026-12-22.

> ⚠️ API хостът е `apirouter.pleum.ai`. Ако сте настроили инструмент със стария базов URL `router.pleum.ai/v1`, сменете го.

## Как да започнете

1. [Регистрирайте се](https://router.pleum.ai/signup) → Табло → **API Keys** → издайте ключ (започва с `plm_`).
2. Насочете инструмента си към базовия URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Някои инструменти четат вместо това OPENAI_BASE_URL — същата стойност, задайте и двете.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Тест за връзка:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Актуалните такси и бонусите при регистрация са на [страницата с цени](https://router.pleum.ai/docs/pricing).

## Интеграции

| Категория | Инструменти |
|---|---|
| [⚡ Стартиране с една команда](#cli) | `pleum` CLI |
| [🤖 Терминални кодинг-агенти](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI агенти](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Мултимодален API](#multimodal) | Изображения, TTS, STT, видео, ембединг |
| [🔌 Всичко останало](#more) | ID в стил OpenRouter, LiteLLM proxy, още 15+ агента |

---

## <a id="cli"></a>⚡ pleum CLI — най-бързият път

Официалният CLI стартира любимия ви агент вече свързан към PleumRouter.

```bash
npm install -g pleumrouter        # или: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # вход през браузъра (SSH/CI: pleum login --device)
pleum claude                      # също: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # терминален чат-REPL
pleum models                      # списък на всички модели с цени
```

Автоматично стартиране се поддържа за: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` прилага настройките си само за това изпълнение. Единственото изключение е Antigravity (`agy`): неговият `settings.json` се променя по време на изпълнението и се възстановява при изход.

---

## <a id="terminal"></a>🤖 Терминални / CLI агенти

### Claude Code (Anthropic-съвместим)

Claude Code и инструментите на Claude Agent SDK се свързват чрез Anthropic-съвместимия ендпойнт `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL е ROOT (без /v1) — CLI сам добавя /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # трябва да е изрично празно

claude --model claude-sonnet-5
```

Ако преди сте били влезли в Claude Code, изпълнете веднъж `/logout`, рестартирайте го и проверете базовия URL с `/status`.

> ⚠️ **Не** слагайте `/v1` в `ANTHROPIC_BASE_URL` — става `/v1/v1/messages` и заявката пропада. Tool calls и стрийминг работят цялостно, дори при маршрутизиране към OpenAI-съвместими модели.

### Codex CLI (Responses API)

Codex се свързва чрез OpenAI Responses API (`/v1/responses`); пътят Chat Completions беше премахнат от Codex през февруари 2026 г.

```toml
# ~/.codex/config.toml
# model / model_provider са ключове на коренно ниво на документа (трябва да са над [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex добавя /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex поддържа само Responses API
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

# Goose / OpenHands: добавете префикса openai/ към id на модела
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

И двата използват нативния формат `/v1beta` на Google, затова базовият URL е коренът без `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity игнорира ключа, освен ако `~/.gemini/antigravity-cli/settings.json` не съдържа `"modelProvider": "gemini"`. `pleum agy` прави това вместо вас.

---

## <a id="ide"></a>🖥 IDE / GUI агенти

### Cline · Roo Code · Kilo Code · Cursor

Изберете **OpenAI Compatible** (или **Custom OpenAI**) като доставчик и поставете:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Винаги използвайте слота **OpenAI Compatible** — специалното поле OpenRouter е хардкоднато към openrouter.ai и ще пропадне. **Cursor** изисква `/v1` в базовия URL и непразно поле за ключ. **Kilo Code**: ако списъкът с модели остане празен, въведете ID на модела ръчно.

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

С `model: AUTODETECT` Continue автоматично изтегля списъка с модели.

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

Имената на полетата могат да варират според версията на Zed — проверете документацията на Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: изпълнете `pleum wire codex`. Командата записва отделен ключ и доставчика PleumRouter в `~/.codex/config.toml`, след което употребата на Codex се таксува от вашия PleumRouter кредит, докато не изпълните `pleum unwire codex`.

**Claude Desktop**: включете режима за разработчици (Help → Troubleshooting → Enable Developer Mode), отворете Developer → Configure Third-Party Inference и въведете:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Пълни ръководства: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # корен, без /v1 — SDK добавя /v1/messages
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

## <a id="multimodal"></a>🎨 Мултимодалност — изображения · аудио · видео

Тези крайни точки използват същия ключ. Пътищата следват OpenAI, където има съответствие, но приеманите параметри зависят от модела — вижте [API справочника](https://router.pleum.ai/docs/api). За да намерите други модели за всяка модалност, използвайте [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Генериране на изображения
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Синтез на реч (връща аудио байтове; цена в заглавката X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Разпознаване на реч (multipart качване)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Генерирането на видео е асинхронно: POST връща job_id, след което анкетирате GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API повърхнина

| Ендпойнт | Протокол |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (стрийминг, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Генериране · редактиране на изображения |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Асинхронна музика |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Асинхронно видео |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Асинхронно 3D |
| `GET /v1/models` | Каталог с модели (публичен) |
| `GET /v1/credits` | Баланс |

---

## <a id="more"></a>🔌 Други агенти

Повечето агенти, които не са изброени тук, работят по същия начин — задайте OpenAI-съвместимия базов URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** и други.

Чрез Anthropic-съвместимия `/v1/messages`: **claude-code-router** също се свързва чрез `ANTHROPIC_BASE_URL`.

**ID на модели**: намерете ги в `GET /v1/models` или на [страницата с модели](https://router.pleum.ai/models). Continue извлича списъка автоматично; за OpenCode и някои други моделите трябва да се впишат в конфигурационния им файл. ID във формат OpenRouter (`openai/gpt-5.5`) се конвертират автоматично.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent и gptme са базирани на LiteLLM и се свързват директно — но ако държите LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # префиксът openai/ → OpenAI-compat маршрут
      api_base: https://apirouter.pleum.ai/v1        # НЕ добавяйте /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Принос

PleumRouter заработи с инструмент, който не е в списъка? PR са добре дошли — добавете раздел с **тестван** конфиг-снипет (базов URL, env на ключа, формат на ID на модела и всяки уловки).

## Лиценз

[MIT](LICENSE)
