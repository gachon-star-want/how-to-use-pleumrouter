<div align="center">

# PleumRouter-ийг хэрхэн ашиглах вэ

**AI-ийн 350+ загварт зориулсан нэг API түлхүүр — OpenAI-тай нийцтэй, KRW-ээр төлнө.**

[Цахим хуудас](https://router.pleum.ai) · [Баримт бичиг](https://router.pleum.ai/docs) · [Загварууд](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter нь Солонгосын зах зээлд зориулж бүтээсэн AI gateway юм: нэг түлхүүр (`plm_…`), нэг үндсэн URL, 350+ загвар — GPT, Claude, Gemini, DeepSeek, Qwen, Solar гэх мэт. Энэ нь **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, **Google Gemini**-г дэмждэг тул код бичих agent, IDE plugin болон SDK-ийн бараг бүгд config-д бага зэрэг өөрчлөлт оруулахад холбогдоно. Text, embeddings, image, speech, music, video, 3D бүгд нэг түлхүүрээр ажиллана.

**Яагаад PleumRouter?** Provider бүрийн гадаад кредит карт болон USD нэхэмжлэхийг зохицуулахын оронд та **KRW кредитийг нэг удаа** цэнэглэхэд бүх загвар нэг үлдэгдлээс зарцуулна. Загварын үнэд нэмэгдэл байхгүй, сарын төлбөр ч байхгүй; цэнэглэх үед платформын шимтгэл авна. Солонгосын татварын нэхэмжлэхийг (세금계산서) бизнесийн баталгаажуулалтын дараа хүсэлтээр олгох бөгөөд PII масклалтыг API түлхүүр бүрд асааж болно.

Энэхүү repo нь [албан ёсны cookbook](https://router.pleum.ai/docs/cookbook)-ийг дагасан холболтын жоруудыг цуглуулсан. Баримт бичиг болон идэвхтэй загварын каталогтой хамгийн сүүлд тулгасан: 2026-12-22.

> ⚠️ API хост нь `apirouter.pleum.ai`. Хэрэв та багажаа хуучин `router.pleum.ai/v1` үндсэн URL-аар тохируулсан бол өөрчил.

## Эхлэх

1. [Бүртгүүлэх](https://router.pleum.ai/signup) → Dashboard → **API Keys** → түлхүүр гаргах (`plm_`-аар эхэлнэ).
2. Багажаа үндсэн URL рүү чиглүүлэх:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Зарим багаж оронд нь OPENAI_BASE_URL-ийг уншдаг — утга нь адил, хоёуланг нь тохируул.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Туршилт:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Одоогийн шимтгэл болон бүртгэлийн урамшууллыг [үнийн хуудаснаас](https://router.pleum.ai/docs/pricing) үзнэ үү.

## Холболтууд

| Ангилал | Багажууд |
|---|---|
| [⚡ Нэг тушаалт ажиллуулагч](#cli) | `pleum` CLI |
| [🤖 Терминал код бичих агентууд](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI агентууд](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK-ууд](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodal API](#multimodal) | Зураг, TTS, STT, видео, Embeddings |
| [🔌 Бусад бүхэн](#more) | OpenRouter-style IDs, LiteLLM proxy, 15+ илүү агент |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

Албан ёсны CLI нь PleumRouter-тэй холбогдсон дуртай агентаа ажиллуулна.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # браузераар нэвтрэх (SSH/CI: pleum login --device)
pleum claude                      # мөн: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # терминал чат REPL
pleum models                      # list all models with pricing
```

Автомат ажиллуулахад дэмжигдсэн: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` тохиргоогоо зөвхөн тухайн ажиллуулалтад хэрэглэнэ. Цорын ганц үл хамаарах зүйл нь Antigravity (`agy`): түүний `settings.json`-ийг ажиллах явцад өөрчилж, гарахад сэргээнэ.

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (Anthropic-тай нийцтэй)

Claude Code болон Claude Agent SDK багажууд нь Anthropic-тай нийцтэй `/v1/messages` endpoint-оор холбогдоно.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # заавал хоосон байх ёстой

claude --model claude-sonnet-5
```

Хэрэв та өмнө нь Claude Code-д нэвтэрсэн байсан бол `/logout`-ыг нэг удаа ажиллуулж, дахин эхлүүлээд `/status`-аар үндсэн URL-ыг шалга.

> ⚠️ `ANTHROPIC_BASE_URL`-д `/v1` бүү оруул — энэ нь `/v1/v1/messages` болж бүтэлгүйтнэ. Tool calls болон streaming end-to-end ажилладаг, OpenAI-тай нийцтэй загварт чиглүүлсэн ч гэсэн.

### Codex CLI (Responses API)

Codex нь OpenAI Responses API (`/v1/responses`)-аар холбогддог; Chat Completions зам нь Codex-аас 2026 оны 2-р сард хасагдсан.

```toml
# ~/.codex/config.toml
# model / model_provider are document-root keys (must be above the [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex appends /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex supports only the Responses API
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
// opencode.json   (or: /connect → Other)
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

# Зөвхөн Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Хоёулаа Google-ийн уугуул `/v1beta` форматыг ашигладаг тул үндсэн URL нь `/v1beta`-гүй root байна.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ `~/.gemini/antigravity-cli/settings.json` файлд `"modelProvider": "gemini"` байхгүй бол Antigravity түлхүүрийг үл тооно. `pleum agy` үүнийг таны өмнөөс зохицуулна.

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Provider-ийн **OpenAI Compatible** (эсвэл **Custom OpenAI**)-г сонгоод оруул:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Үргэлж **OpenAI Compatible slot**-ыг ашигла — OpenRouter-ийн тусгай entry нь openrouter.ai рүү хатуу кодлогдсон тул бүтэлгүйтнэ. **Cursor** нь үндсэн URL-д `/v1`, хоосон биш түлхүүр талбарыг шаардана. **Kilo Code**: загварын жагсаалт хоосон хэвээр байвал model ID-г гараар оруул.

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

`model: AUTODETECT` үед Continue нь загварын жагсаалтыг автоматаар татна.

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

Талбарын нэрс Zed-ийн хувилбараас хамаарч өөрчлөгдөж болно — Zed баримтаа шалгана уу.

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex`-ийг ажиллуул. Энэ нь тусгай түлхүүр болон PleumRouter provider-ийг `~/.codex/config.toml`-д бичих бөгөөд `pleum unwire codex`-ийг ажиллуулах хүртэл Codex-ийн хэрэглээ таны PleumRouter кредитээс тооцогдоно.

**Claude Desktop**: Developer Mode-ийг асааж (Help → Troubleshooting → Enable Developer Mode), Developer → Configure Third-Party Inference-ийг нээгээд дараахыг оруул:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Бүрэн заавар: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDKs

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
    base_url="https://apirouter.pleum.ai",   # root, /v1-гүй — SDK нь /v1/messages-ийг нэмнэ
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

## <a id="multimodal"></a>🎨 Multimodal — image · audio · video

Эдгээр endpoint мөн адил түлхүүрийг ашиглана. OpenAI-д байгаа тохиолдолд зам нь OpenAI-г дагах боловч хүлээн авах параметрүүд загвараас хамаарна — [API лавлахыг](https://router.pleum.ai/docs/api) үз. Төрөл тус бүрийн бусад загварыг олохдоо [`GET /v1/models`](https://router.pleum.ai/models)-ийг ашигла.

```bash
# Image generation
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Text-to-speech (returns audio bytes; cost in X-Cost-Krw header)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Speech-to-text (multipart upload)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Video generation is async: POST returns a job_id, then poll GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API surface

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Зураг үүсгэх · засварлах |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Асинхрон хөгжим |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Асинхрон 3D |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

Энд жагсаагдаагүй ихэнх agent нь ижилхэн ажилладаг — OpenAI-тай нийцтэй үндсэн URL-ийг тохируул:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** гэх мэт.

Anthropic-тай нийцтэй `/v1/messages`-ээр: **claude-code-router** нь мөн `ANTHROPIC_BASE_URL`-аар холбогдоно.

**Model IDs**: `GET /v1/models` эсвэл [загварын хуудас](https://router.pleum.ai/models)-аас ол. Continue жагсаалтыг автоматаар татна; OpenCode болон бусад зарим нь загваруудыг config файлдаа бичсэн байхыг шаардана. OpenRouter-ийн форматын ID (`openai/gpt-5.5`) автоматаар хөрвүүлэгдэнэ.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent, gptme нь LiteLLM дээр тулгуурладаг бөгөөд шууд холбогдоно — харин та LiteLLM proxy-оо хадгалж байгаа бол):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions-ийг БҮҮ нэм
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

Энд жагсаагаагүй багажтай PleumRouter-ийг ажиллуулж чадсан уу? PR хүлээж байна — **туршигдсан** config хэсэг (үндсэн URL, түлхүүр env, загварын ID формат, аливаа gotcha)-ийн хамт нэмж оруул.

## License

[MIT](LICENSE)
