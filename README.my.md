<div align="center">

# PleumRouter ကို ဘယ်လိုအသုံးပြုရမလဲ

**AI မော်ဒယ် 350+ အတွက် API key တစ်ခုတည်း — OpenAI နှင့် ကိုက်ညီပြီး KRW ဖြင့် ငွေတောင်းခံသည်။**

[ဝက်ဘ်ဆိုက်](https://router.pleum.ai) · [စာရွက်စာတမ်း](https://router.pleum.ai/docs) · [မော်ဒယ်များ](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter သည် ကိုရီးယားစျေးကွက်အတွက် တည်ဆောက်ထားသော AI gateway ဖြစ်သည် — key တစ်ခု (`plm_…`)၊ base URL တစ်ခု၊ မော်ဒယ် 350+ — GPT, Claude, Gemini, DeepSeek, Qwen, Solar အစရှိသဖြင့်။ ၎င်းသည် **OpenAI Chat Completions**၊ **OpenAI Responses**၊ **Anthropic Messages** နှင့် **Google Gemini** ကို ပြောဆိုသဖြင့် coding agent, IDE plugin နှင့် SDK အများစုသည် config အနည်းငယ်ပြောင်းလိုက်ရုံဖြင့် ဆက်သွယ်နိုင်သည်။ Text, embeddings, image, speech, music, video နှင့် 3D အားလုံးသည် key တစ်ခုတည်းဖြင့် လည်ပတ်သည်။

**PleumRouter ဘာကြောင့်လဲ။** provider တစ်ခုချင်းစီအတွက် နိုင်ငံခြား ခရက်ဒစ်ကတ်နှင့် USD ငွေတောင်းခံလွှာများကို စီမံခန့်ခွဲရန်အစား **KRW ခရက်ဒစ်ကို တစ်ကြိမ်တည်း** ဖြည့်ပြီး မော်ဒယ်တိုင်းသည် တူညီသော လက်ကျန်ငွေမှ ဖြတ်သွားသည်။ မော်ဒယ်စျေးနှုန်းများပေါ်တွင် အပိုတင်ခြင်း မရှိ၊ လစဉ်ကြေး မရှိပါ။ ငွေဖြည့်သည့်အခါ platform ကြေး ကောက်ခံသည်။ ကိုရီးယားအခွန်ငွေတောင်းခံလွှာ (세금계산서) ကို လုပ်ငန်းအတည်ပြုပြီးနောက် တောင်းဆိုမှုအရ ထုတ်ပေးပြီး၊ PII masking ကို API key တစ်ခုချင်းစီအလိုက် ဖွင့်နိုင်သည်။

ဤ repo သည် [တရားဝင် cookbook](https://router.pleum.ai/docs/cookbook) ကို လိုက်နာသော ပေါင်းစပ်အသုံးပြုနည်းများကို စုစည်းထားသည်။ စာရွက်စာတမ်းများနှင့် လက်ရှိ မော်ဒယ်စာရင်းတို့နှင့် နောက်ဆုံးစစ်ဆေးသည့်ရက် - 2026-12-22။

> ⚠️ API host သည် `apirouter.pleum.ai` ဖြစ်သည်။ base URL အဟောင်း `router.pleum.ai/v1` ဖြင့် tool ကို စနစ်ထည့်ထားပါက ပြောင်းလဲပါ။

## စတင်အသုံးပြုခြင်း

1. [စာရင်းသွင်းရန်](https://router.pleum.ai/signup) → Dashboard → **API Keys** → key တစ်ခုထုတ်ပေး (`plm_` ဖြင့် စတင်)။
2. သင့် tool ကို base URL သို့ ဦးတည်ပါ -

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# အချို့ tool များသည် ၎င်းအစား OPENAI_BASE_URL ကို ဖတ်သည် — တန်ဖိုးတူဖြစ်ပြီး နှစ်ခုလုံး သတ်မှတ်ပါ။
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. မီးခိုက်စမ်းသပ်ခြင်း -

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

လက်ရှိ ကြေးနှုန်းများနှင့် စာရင်းသွင်းဆုကြေးများကို [စျေးနှုန်းစာမျက်နှာ](https://router.pleum.ai/docs/pricing) တွင် ကြည့်ပါ။

## ပေါင်းစပ်အသုံးပြုမှုများ

| အမျိုးအစား | Tools |
|---|---|
| [⚡ ကြေညာချက်တစ်ခုတည်းဖြင့် ဖွင့်သူ](#cli) | `pleum` CLI |
| [🤖 တာမီနယ် coding agents](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI agent များ](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK များ](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodal API](#multimodal) | ပုံများ, TTS, STT, ဗီဒီယို, Embeddings |
| [🔌 အခြားအရာများ](#more) | OpenRouter-style IDs, LiteLLM proxy, နောက်ထပ် agents 15+ |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

တရားဝင် CLI သည် PleumRouter နှင့် ဆက်သွယ်ပြီးဖြစ်သော သင့်အကြိုက်ဆုံး agent ကို ဖွင့်ပေးမည်။

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser ဖြင့် ဝင်ရောက်ခြင်း (SSH/CI: pleum login --device)
pleum claude                      # ဤအရာများလည်း ရသည်: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # တာမီနယ် chat REPL
pleum models                      # list all models with pricing
```

အလိုအလျောက်ဖွင့်ရန် ပံ့ပိုးထားခြင်း - `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`။

`pleum launch` သည် ၎င်း၏ ဆက်တင်များကို ထိုတစ်ကြိမ် run ခြင်းအတွက်သာ အသုံးပြုသည်။ ခြွင်းချက်တစ်ခုမှာ Antigravity (`agy`) ဖြစ်သည် — ၎င်း၏ `settings.json` ကို run နေစဉ် ပြောင်းလဲပြီး ထွက်သည့်အခါ ပြန်လည်ထားရှိသည်။

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (Anthropic-ကိုက်ညီ)

Claude Code နှင့် Claude Agent SDK tools များသည် Anthropic-ကိုက်ညီသော `/v1/messages` endpoint မှတဆင့် ဆက်သွယ်သည်။

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # ရှင်းလင်းစွာ ဗလာထားရမည်

claude --model claude-sonnet-5
```

ယခင်က Claude Code တွင် ဝင်ရောက်ထားဖူးပါက `/logout` ကို တစ်ကြိမ် run ပြီး ပြန်လည်စတင်ကာ `/status` ဖြင့် base URL ကို စစ်ဆေးပါ။

> ⚠️ `ANTHROPIC_BASE_URL` တွင် `/v1` မထည့်ပါနှင့် — ၎င်းသည် `/v1/v1/messages` ဖြစ်သွားပြီး မအောင်မြင်ပါ။ Tool calls နှင့် streaming သည် အဆုံးသတ်အထိ အလုပ်လုပ်သည်၊ OpenAI-ကိုက်ညီသော မော်ဒယ်သို့ လမ်းကြောင်းပြောင်းသည့်တိုင်းဖြစ်သည်။

### Codex CLI (Responses API)

Codex သည် OpenAI Responses API (`/v1/responses`) မှတဆင့် ဆက်သွယ်သည်; Chat Completions လမ်းကြောင်းကို ၂၀၂၆ ခုနှစ် ဖေဖော်ဝါရီတွင် Codex မှ ဖယ်ရှားခဲ့သည်။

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

# Goose အတွက်သာ
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

နှစ်ခုလုံးသည် Google ၏ မူရင်း `/v1beta` ပုံစံကို သုံးသဖြင့် base URL သည် `/v1beta` မပါသော root ဖြစ်သည်။

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ `~/.gemini/antigravity-cli/settings.json` တွင် `"modelProvider": "gemini"` မပါပါက Antigravity သည် key ကို လျစ်လျူရှုသည်။ `pleum agy` က ၎င်းကို သင့်အတွက် ဆောင်ရွက်ပေးသည်။

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

provider အဖြစ် **OpenAI Compatible** (သို့မဟုတ် **Custom OpenAI**) ကို ရွေးချယ်ပြီး ထည့်ပါ -

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ **OpenAI Compatible slot** ကို အမြဲတမ်း အသုံးပြုပါ — သီးခြား OpenRouter entry သည် openrouter.ai သို့ အတည်ပြုကုဒ်ထဲ သတ်မှတ်ထားပြီး မအောင်မြင်ပါ။ **Cursor** သည် base URL တွင် `/v1` နှင့် ဗလာမဟုတ်သော key field လိုအပ်သည်။ **Kilo Code**: မော်ဒယ်စာရင်း ဗလာဖြစ်နေပါက model ID ကို ကိုယ်တိုင်ထည့်ပါ။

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

`model: AUTODETECT` ဖြင့် Continue သည် မော်ဒယ်စာရင်းကို အလိုအလျောက် ထုတ်ယူသည်။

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

field အမည်များသည် Zed မူကွဲအရ ကွဲပြားနိုင်သည် — Zed စာရွက်စာတမ်းများကို စစ်ဆေးပါ။

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex` ကို run ပါ။ ၎င်းသည် သီးသန့် key နှင့် PleumRouter provider ကို `~/.codex/config.toml` ထဲ ရေးသွင်းပြီး၊ `pleum unwire codex` ကို run သည်အထိ Codex အသုံးပြုမှုကို သင့် PleumRouter ခရက်ဒစ်မှ ကောက်ခံသည်။

**Claude Desktop**: Developer Mode ကို ဖွင့်ပါ (Help → Troubleshooting → Enable Developer Mode)၊ Developer → Configure Third-Party Inference ကို ဖွင့်ပြီး အောက်ပါတို့ကို ထည့်ပါ:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

လမ်းညွှန်အပြည့်အစုံ: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # root၊ /v1 မပါ — SDK က /v1/messages ကို ထပ်ထည့်သည်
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

ဤ endpoint များသည် key တူတစ်ခုတည်းကို သုံးသည်။ OpenAI တွင် ရှိသည့်နေရာများ၌ path များသည် OpenAI အတိုင်းဖြစ်သော်လည်း လက်ခံသော parameter များမှာ မော်ဒယ်ပေါ် မူတည်သည် — [API reference](https://router.pleum.ai/docs/api) ကို ကြည့်ပါ။ modality တစ်ခုစီအတွက် အခြားမော်ဒယ်များ ရှာရန် [`GET /v1/models`](https://router.pleum.ai/models) ကို သုံးပါ။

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
| `POST /v1/images/generations` · `POST /v1/images/edits` | ပုံထုတ်လုပ်ခြင်း · တည်းဖြတ်ခြင်း |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Async တေးဂီတ |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Async 3D ထုတ်လုပ်ခြင်း |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

ဤနေရာတွင် မစာရင်းသွင်းထားသော agent အများစုသည် တူညီသောနည်းလမ်းဖြင့် အလုပ်လုပ်သည် — OpenAI-ကိုက်ညီသော base URL သတ်မှတ်ပါ -

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** အစရှိသဖြင့်။

Anthropic-ကိုက်ညီသော `/v1/messages` မှတဆင့် - **claude-code-router** သည်လည်း `ANTHROPIC_BASE_URL` ဖြင့် ဆက်သွယ်နိုင်သည်။

**Model IDs** - ၎င်းတို့ကို `GET /v1/models` တွင်သော်လည်းကောင်း [မော်ဒယ်စာမျက်နှာ](https://router.pleum.ai/models) တွင်သော်လည်းကောင်း ရှာဖွေပါ။ Continue သည် စာရင်းကို အလိုအလျောက် ထုတ်ယူသည်။ OpenCode နှင့် အခြားအချို့အတွက်မူ မော်ဒယ်များကို ၎င်းတို့၏ config ဖိုင်တွင် ရေးထည့်ရန် လိုသည်။ OpenRouter-ပုံစံ IDs (`openai/gpt-5.5`) များကို အလိုအလျောက် ပြောင်းလဲသည်။

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent နှင့် gptme သည် LiteLLM အခြေခံဖြစ်ပြီး တိုက်ရိုက်ဆက်သွယ်သည် — သို့သော် သင်သည် LiteLLM proxy တစ်ခု ထိန်းသိမ်းလျှင်):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions ကို ထပ်မထည့်ပါနှင့်
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

ဤနေရာတွင် မစာရင်းသွင်းထားသော tool တစ်ခုဖြင့် PleumRouter ကို အလုပ်လုပ်စေခဲ့ပြီလား။ PR များကို ကြိုဆိုသည် — **စမ်းသပ်ပြီးသော** config snippet (base URL, key env, model ID ပုံစံ, အခြားသော gotcha များ) ပါရှိသော ကဏ္ဍတစ်ခု ထည့်ပါ။

## License

[MIT](LICENSE)
