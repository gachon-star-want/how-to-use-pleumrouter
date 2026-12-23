<div align="center">

# PleumRouterን እንዴት መጠቀም እንደሚቻል

**350+ AI ሞዴሎች ለመጠቀም አንድ API ቁልፍ — ከOpenAI ጋር ተኳኋኝ፣ በKRW ይከፈላል።**

[ድረ-ገጽ](https://router.pleum.ai) · [ሰነዶች](https://router.pleum.ai/docs) · [ሞዴሎች](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter ለኮሪያ ገበያ የተሰራ AI መውጫ መንገድ (gateway) ነው፦ አንድ ቁልፍ (`plm_…`)፣ አንድ መሠረት URL፣ 350+ ሞዴሎች — GPT, Claude, Gemini, DeepSeek, Qwen, Solar እና ሌሎች። ይህ **OpenAI Chat Completions**፣ **OpenAI Responses**፣ **Anthropic Messages** እና **Google Gemini** ይናገራል፣ ስለዚህ ማለት ይቻላል እያንዳንዱ የኮዲንግ ወኪል፣ IDE ተሰኪ እና SDK በትንሽ የconfig ለውጥ ይገናኛል። ጽሑፍ፣ embeddings፣ ምስል፣ ንግግር፣ ሙዚቃ፣ ቪዲዮ እና 3D ሁሉ በዚያው ቁልፍ ይሰራሉ።

**ለምን PleumRouter?** በእያንዳንዱ አቅራቢ የውጭ ክሬዲት ካርድና የUSD ሂሳብ ለማስተዳደር ከመቸገር ይልቅ አንድ ጊዜ **KRW ክሬዲት ይሙሉ**፣ እያንዳንዱ ሞዴልም ከተመሳሳዩ ቀሪ ሂሳብ ይወስዳል። በሞዴል ዋጋዎች ላይ ምንም ጭማሪ የለም፣ ወርሃዊ ክፍያም የለም፤ ሲሞሉ የመድረክ ክፍያ ይከፈላል። የኮሪያ ግብር ሂሳብ (세금계산서) ከንግድ ማረጋገጫ በኋላ ሲጠየቅ ይሰጣል፣ PII መሸፈንም ለእያንዳንዱ API ቁልፍ ማብራት ይቻላል።

ይህ ማከማቻ [ይፋዊውን cookbook](https://router.pleum.ai/docs/cookbook) የሚከተሉ የመገናኛ መንገዶችን ይሰበስባል። ከሰነዶቹና ከቀጥታ የሞዴል ዝርዝር ጋር ለመጨረሻ ጊዜ የተመሳከረው፦ 2026-12-22።

> ⚠️ የAPI አስተናጋጁ `apirouter.pleum.ai` ነው። መሣሪያን በቀድሞው `router.pleum.ai/v1` መሠረት URL አዘጋጅተው ከሆነ ይቀይሩት።

## ማስጀመር

1. [ይመዝገቡ](https://router.pleum.ai/signup) → Dashboard → **API Keys** → ቁልፍ ያውጡ (በ`plm_` ይጀምራል)።
2. መሣሪያዎን ወደ መሠረት URL ያዞሩ፦

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# አንዳንድ መሣሪያዎች በምትኩ OPENAI_BASE_URL ያነባሉ — እሴቱ አንድ ነው፣ ሁለቱንም ያዘጋጁ።
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. የጭስ ሙከራ፦

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

የአሁኑ ክፍያዎችና የምዝገባ ሽልማቶች በ[ዋጋ ገጹ](https://router.pleum.ai/docs/pricing) ላይ አሉ።

## አንድምታዎች

| ምድብ | መሣሪያዎች |
|---|---|
| [⚡ አንድ-ትዕዛዝ አስነሺ](#cli) | `pleum` CLI |
| [🤖 የተርሚናል ኮዲንግ ወኪሎች](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI ወኪሎች](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDKዎች](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 የብዙ-ዘዴ API](#multimodal) | ምስሎች, TTS, STT, ቪዲዮ, Embeddings |
| [🔌 ሌሎች ሁሉ](#more) | OpenRouter-style IDs, LiteLLM proxy, 15+ ተጨማሪ ወኪሎች |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

ይፋዊ CLI ለPleumRouter አስቀድሞ የተገናኘ የሚወዷትን ወኪል ያስጀምራል።

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # በአሳሽ መግባት (SSH/CI: pleum login --device)
pleum claude                      # እንዲሁም፦ pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # የተርሚናል ውይይት REPL
pleum models                      # list all models with pricing
```

ለራስ-ሰር ማስጀመር የሚደገፉ፦ `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`።

`pleum launch` ቅንብሮቹን ለዚያ አንድ ማስኬጃ ብቻ ይተገብራል። ብቸኛው ልዩ ሁኔታ Antigravity (`agy`) ነው፦ የእሱ `settings.json` በማስኬጃው ወቅት ይቀየራል፣ ሲወጣም ይመለሳል።

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (ከAnthropic ጋር ተኳኋኝ)

Claude Code እና የClaude Agent SDK መሣሪያዎች በAnthropic-ተኳኋኝ የ`/v1/messages` መውጫ መንገድ ይገናኛሉ።

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # በግልጽ ባዶ መሆን አለበት

claude --model claude-sonnet-5
```

ከዚህ በፊት ወደ Claude Code ገብተው ከነበር፣ `/logout` አንድ ጊዜ ያስኪዱ፣ እንደገና ያስጀምሩት እና መሠረት URLን በ`/status` ያረጋግጡ።

> ⚠️ በ`ANTHROPIC_BASE_URL` ውስጥ `/v1` አይጨምሩ — `/v1/v1/messages` ይሆናል እና ይወድቃል። Tool calls እና streaming ከጅማሬ እስከ ፍጻሜ ይሰራሉ፣ ወደ OpenAI-ተኳኋኝ ሞዴሎች ቢመራም ቢሆን።

### Codex CLI (Responses API)

Codex በOpenAI Responses API (`/v1/responses`) ይገናኛል፤ የChat Completions መንገድ ከCodex የተወገደው በፌብሩወሪ 2026 ነው።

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

# ለGoose ብቻ
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

ሁለቱም የGoogleን የራሱን `/v1beta` ቅርጽ ይጠቀማሉ፣ ስለዚህ መሠረት URL ያለ `/v1beta` ያለው ስር ነው።

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ `~/.gemini/antigravity-cli/settings.json` `"modelProvider": "gemini"` ካልያዘ Antigravity ቁልፉን ችላ ይላል። `pleum agy` ይህን ለእርስዎ ያከናውናል።

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

አቅራቢ ሆኖ **OpenAI Compatible** (ወይም **Custom OpenAI**) ይምረጡ እና ይለጥፉ፦

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ ሁሌም **የOpenAI Compatible ማስታወቂያ (slot)** ይጠቀሙ — ልዩ የOpenRouter ማስገቢያ ወደ openrouter.ai ጠንካራ ኮድ ስለሆነ ይወድቃል። **Cursor** በመሠረት URL ውስጥ `/v1` እና ባዶ ያልሆነ የቁልፍ ሜዳ ይፈልጋል። **Kilo Code**፦ የሞዴል ዝርዝሩ ባዶ ሆኖ ከቀረ የሞዴል ID በእጅ ያስገቡ።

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

በ`model: AUTODETECT` Continue የሞዴል ዝርዝርን በራስ-ሰር ይስበዋል።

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

የሜዳ ስሞች በZed እትም ሊለያዩ ይችላሉ — የZed ሰነዶችን ያረጋግጡ።

### Claude Desktop · Codex Desktop

**Codex Desktop**፦ `pleum wire codex` ያስኪዱ። ራሱን የቻለ ቁልፍና የPleumRouter አቅራቢን በ`~/.codex/config.toml` ውስጥ ይጽፋል፣ ከዚያም `pleum unwire codex` እስኪያስኬዱ ድረስ የCodex አጠቃቀም ከPleumRouter ክሬዲትዎ ይከፈላል።

**Claude Desktop**፦ Developer Modeን ያብሩ (Help → Troubleshooting → Enable Developer Mode)፣ Developer → Configure Third-Party Inferenceን ይክፈቱ እና የሚከተሉትን ያስገቡ፦

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

ሙሉ መመሪያዎች፦ [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # ስር፣ ያለ /v1 — SDK /v1/messages ይጨምራል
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

እነዚህ endpoints ያንኑ ቁልፍ ይጠቀማሉ። OpenAI ተመጣጣኝ ባለበት ቦታ መንገዶቹ OpenAIን ይከተላሉ፣ ነገር ግን ተቀባይነት ያላቸው መለኪያዎች በሞዴሉ ላይ ይወሰናሉ — [የAPI ማጣቀሻውን](https://router.pleum.ai/docs/api) ይመልከቱ። ለእያንዳንዱ ዓይነት ሌሎች ሞዴሎችን ለማግኘት [`GET /v1/models`](https://router.pleum.ai/models) ይጠቀሙ።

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
| `POST /v1/images/generations` · `POST /v1/images/edits` | ምስል ማመንጨት · ማረም |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | ያልተመሳሰለ ሙዚቃ |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | ያልተመሳሰለ 3D |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

እዚህ ያልተዘረዘሩ አብዛኞቹ ወኪሎች በተመሳሳይ ሁኔታ ይሰራሉ — OpenAI-ተኳኋኝ መሠረት URL ያዘጋጁ፦

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** እና ሌሎች።

በAnthropic-ተኳኋኝ የ`/v1/messages` መንገድ፦ **claude-code-router** እንዲሁም በ`ANTHROPIC_BASE_URL` ይገናኛል።

**Model IDs**፦ በ`GET /v1/models` ወይም በ[ሞዴሎች ገጽ](https://router.pleum.ai/models) ይፈልጉ። Continue ዝርዝሩን በራስ-ሰር ያመጣል፤ OpenCode እና ሌሎች አንዳንዶቹ ሞዴሎቹ በconfig ፋይላቸው ውስጥ እንዲጻፉ ይፈልጋሉ። OpenRouter-ቅርጽ ያላቸው IDዎች (`openai/gpt-5.5`) በራስ-ሰር ይቀየራሉ።

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent እና gptme በLiteLLM ላይ የተመሠረቱ ናቸው እና በቀጥታ ይገናኛሉ — ነገር ግን LiteLLM proxy ካቆዩ):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions አይጨምሩ
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

እዚህ ካልተዘረዘረ መሣሪያ ጋር PleumRouterን ሰርተው አስተናገዱት? PRዎች እንኳን ደህና መጡ — **የተሞከረ** config ቅንጥብ (መሠረት URL፣ ቁልፍ env፣ የሞዴል ID ቅርጽ፣ እና ማንኛውም ልዩ ነጥብ) ካለው ክፍል ይጨምሩ።

## License

[MIT](LICENSE)
