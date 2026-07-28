<div align="center">

# PleumRouter ကို ဘယ်လိုအသုံးပြုရမလဲ

**AI မော်ဒယ် 480+ အတွက် API key တစ်ခုတည်း — OpenAI နှင့် ကိုက်ညီပြီး KRW ဖြင့် ငွေတောင်းခံသည်။**

[ဝက်ဘ်ဆိုက်](https://pleum.ai) · [စာရွက်စာတမ်း](https://pleum.ai/docs) · [မော်ဒယ်များ](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter သည် ကိုရီးယားစျေးကွက်အတွက် တည်ဆောက်ထားသော AI gateway ဖြစ်သည် — key တစ်ခု (`plm_…`)၊ base URL တစ်ခု၊ provider 65 ခုမှ မော်ဒယ် 480+ — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE အစရှိသဖြင့်။ ၎င်းသည် **OpenAI Chat Completions**၊ **Anthropic Messages** နှင့် **OpenAI Responses** ကို ပြောဆိုသဖြင့် coding agent, IDE plugin နှင့် SDK အများစုသည် config တစ်ကြောင်းပြောင်းလိုက်ရုံဖြင့် ဆက်သွယ်နိုင်သည်။ Text, embeddings, image, speech နှင့် video အားလုံးသည် အကောင်းတူ key တစ်ခုတည်းဖြင့် လည်ပတ်သည်။

**PleumRouter ဘာကြောင့်လဲ။** provider တစ်ခုချင်းစီအတွက် နိုင်ငံခြား ခရက်ဒစ်ကတ်နှင့် USD ငွေတောင်းခံလွှာများကို စီမံခန့်ခွဲရန်အစား **KRW ခရက်ဒစ်ကို တစ်ကြိမ်တည်း** ဖြည့်ပြီး OpenAI, Anthropic, Google နှင့် နောက်ထပ် 62 ခုအပါအဝင် မော်ဒယ်အားလုံးသည် လက်ကျန်တူညီသော ငွေမှ ဖြတ်သွားမည်ဖြစ်ပြီး ကိုရီးယားအခွန်ငွေတောင်းခံလွှာ (세금계산서) ရယူနိုင်သည်။ စာရင်းသွင်းလိုက်လျှင် **₩1,000 အခမဲ့ ခရက်ဒစ်** ရမည်။ ပထမဆုံး ဖြည့်သွင်းမှုသည် **₩5,000 ဆုကြေး** ကို ဖွင့်ပေးမည်။ PIPA (ကိုရီးယား၏ ကိုယ်ရေးအချက်အလက် ကာကွယ်ရေး ဥပဒေ) လိုက်နာမှု ပါဝင်သည်။

ဤ repo သည် **စစ်ဆေးပြီး ပေါင်းစပ်အသုံးပြုနည်းများကို** စုစည်းထားသည်။ အောက်ပါ code snippet တိုင်းကို တက်ကြွသော gateway ပေါ်တွင် စမ်းသပ်ထားသည်။

## စတင်အသုံးပြုခြင်း

1. [စာရင်းသွင်းရန်](https://pleum.ai/signup) → Dashboard → **API Keys** → key တစ်ခုထုတ်ပေး (`plm_` ဖြင့် စတင်)။
2. သင့် tool ကို base URL သို့ ဦးတည်ပါ -

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. မီးခိုက်စမ်းသပ်ခြင်း -

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

စာရင်းသွင်းလျှင် ₩1,000 အခမဲ့ ခရက်ဒစ်နှင့် ပထမဆုံး ဖြည့်သွင်းမှုတွင် ₩5,000 ဆုကြေး ရမည်။

## ပေါင်းစပ်အသုံးပြုမှုများ

| အမျိုးအစား | Tools |
|---|---|
| [⚡ ကြေညာချက်တစ်ခုတည်းဖြင့် ဖွင့်သူ](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 တာမီနယ် coding agents](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI agents](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodal API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 အခြားအရာများ](#-more-agents) | OpenRouter-style IDs, LiteLLM proxy, နောက်ထပ် agents 15+ |

---

## ⚡ pleum CLI — the fast path

တရားဝင် CLI သည် PleumRouter နှင့် ဆက်သွယ်ပြီးဖြစ်သော သင့်အကြိုက်ဆုံး agent ကို ဖွင့်ပေးမည်။ config ဖိုင်များကို မထိခိုက်ပါ။

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

အလိုအလျောက်ဖွင့်ရန် ပံ့ပိုးထားခြင်း - `claude` · `aider` · `codex` · `goose` · `openhands` (`opencode` · `crush` အတွက် config snippet များအပါအဝင်)။ သင့်တွင်ရှိပြီးသော tool config များကို ဘယ်သောအခါမျှ မပြင်ဆင်ပါ။

---

## 🤖 Terminal / CLI agents

### Claude Code (Anthropic-ကိုက်ညီ)

Claude Code နှင့် Claude Agent SDK tools များသည် Anthropic-ကိုက်ညီသော `/v1/messages` endpoint မှတဆင့် ဆက်သွယ်သည်။

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL` တွင် `/v1` မထည့်ပါနှင့် — ၎င်းသည် `/v1/v1/messages` ဖြစ်သွားပြီး မအောင်မြင်ပါ။ Tool calls နှင့် streaming သည် အဆုံးသတ်အထိ အလုပ်လုပ်သည်၊ OpenAI-ကိုက်ညီသော မော်ဒယ်သို့ လမ်းကြောင်းပြောင်းသည့်တိုင်းဖြစ်သည်။

### Codex CLI (Responses API)

Codex သည် OpenAI Responses API (`/v1/responses`) မှတဆင့် ဆက်သွယ်သည်; Chat Completions လမ်းကြောင်းကို ၂၀၂၆ ခုနှစ် ဖေဖော်ဝါရီတွင် Codex မှ ဖယ်ရှားခဲ့သည်။

```toml
# ~/.codex/config.toml
# model / model_provider are document-root keys (must be above the [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex appends /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex supports only the Responses API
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
// opencode.json   (or: /connect → Other)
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

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

မူရင်း Gemini CLI သည် ပြင်ပ OpenAI-ကိုက်ညီသော endpoints အတွက် အားနည်းသော ပံ့ပိုးမှုရှိသည်; OpenAI-ကိုက်ညီသော wrapper သို့မဟုတ် fork တစ်ခု လိုအပ်နိုင်သည်။

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

provider အဖြစ် **OpenAI Compatible** (သို့မဟုတ် **Custom OpenAI**) ကို ရွေးချယ်ပြီး ထည့်ပါ -

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ **OpenAI Compatible slot** ကို အမြဲတမ်း အသုံးပြုပါ — သီးခြား OpenRouter entry သည် openrouter.ai သို့ အတည်ပြုကုဒ်ထဲ သတ်မှတ်ထားပြီး မအောင်မြင်ပါ။ **Cursor** သည် base URL တွင် `/v1` နှင့် ဗလာမဟုတ်သော key field လိုအပ်သည်။ **Kilo Code** တွင် အသုံးပြုသူ၏ base URL ကို မော်ဒယ်စာရင်းသို့ မပေးပို့သည့် သိရှိထားသော ပြဿနာ (#681) ရှိသည် — model ID ကို ကိုယ်တိုင်ထည့်ပါ။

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

`model: AUTODETECT` ဖြင့် Continue သည် မော်ဒယ်စာရင်းကို အလိုအလျောက် ထုတ်ယူသည်။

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

field အမည်များသည် Zed မူကွဲအရ ကွဲပြားနိုင်သည် — Zed စာရွက်စာတမ်းများကို စစ်ဆေးပါ။

---

## 📦 SDKs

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
    base_url="https://router.pleum.ai",   # root, no /v1 — SDK appends /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # any PleumRouter model works
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodal — image · audio · video

မော်ဒယ်များအားလုံးသည် တူညီသော key ပေါ်ရှိ OpenAI-ကိုက်ညီသော HTTP endpoints များ ဖြစ်သည်။ [`GET /v1/models`](https://pleum.ai/models) မှ ထိုမော်ဒယ်ကို ပံ့ပိုးသော မော်ဒယ်ကို ရွေးချယ်ပါ။

```bash
# Image generation
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Text-to-speech (returns audio bytes; cost in X-Cost-Krw header)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Speech-to-text (multipart upload)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Video generation is async: POST returns a job_id, then poll GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API surface

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Image generation |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## 🔌 More agents

ဤနေရာတွင် မစာရင်းသွင်းထားသော agent အများစုသည် တူညီသောနည်းလမ်းဖြင့် အလုပ်လုပ်သည် — OpenAI-ကိုက်ညီသော base URL သတ်မှတ်ပါ -

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** အစရှိသဖြင့်။

Anthropic-ကိုက်ညီသော `/v1/messages` မှတဆင့် - **claude-code-router** သည်လည်း `ANTHROPIC_BASE_URL` ဖြင့် ဆက်သွယ်နိုင်သည်။

**Model IDs** - ၎င်းတို့ကို `GET /v1/models` တွင်သော်လည်းကောင်း [မော်ဒယ်စာမျက်နှာ](https://pleum.ai/models) တွင်သော်လည်းကောင်း ရှာဖွေပါ။ Cline, Continue, OpenCode အစရှိသဖြင့်သည် စာရင်းကို အလိုအလျောက် ထုတ်ယူသည်။ OpenRouter-ပုံစံ IDs (`openai/gpt-4.1`) များကို အလိုအလျောက် ပြောင်းလဲသည်။

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent နှင့် gptme သည် LiteLLM အခြေခံဖြစ်ပြီး တိုက်ရိုက်ဆက်သွယ်သည် — သို့သော် သင်သည် LiteLLM proxy တစ်ခု ထိန်းသိမ်းလျှင်):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ prefix → OpenAI-compat route
      api_base: https://router.pleum.ai/v1           # do NOT append /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

ဤနေရာတွင် မစာရင်းသွင်းထားသော tool တစ်ခုဖြင့် PleumRouter ကို အလုပ်လုပ်စေခဲ့ပြီလား။ PR များကို ကြိုဆိုသည် — **စမ်းသပ်ပြီးသော** config snippet (base URL, key env, model ID ပုံစံ, အခြားသော gotcha များ) ပါရှိသော ကဏ္ဍတစ်ခု ထည့်ပါ။

## License

[MIT](LICENSE)
