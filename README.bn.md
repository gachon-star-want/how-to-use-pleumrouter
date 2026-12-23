<div align="center">

# How to use PleumRouter

**একটি API কী-তে ৩৫০+ এআই মডেল — OpenAI-সামঞ্জস্যপূর্ণ, পেমেন্ট কোরিয়ান ওন (KRW)-এ।**

[ওয়েবসাইট](https://router.pleum.ai) · [ডকুমেন্টেশন](https://router.pleum.ai/docs) · [মডেল](https://router.pleum.ai/models) · [প্লেগ্রাউন্ড](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברিপ](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter হলো কোরিয়ান বাজারের জন্য তৈরি একটি এআই গেটওয়ে: একটি কী (`plm_…`), একটি বেস URL, এবং ৩৫০+ মডেল — GPT, Claude, Gemini, DeepSeek, Qwen, Solar এবং আরও। এটি **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, ও **Google Gemini** বলে, তাই প্রায় প্রতিটি কোডিং এজেন্ট, IDE প্লাগইন ও SDK কনফিগে ছোট একটি পরিবর্তনেই যুক্ত হয়। টেক্সট, embeddings, ছবি, স্পিচ, মিউজিক, ভিডিও ও 3D সবই একই কী দিয়ে চলে।

**কেন PleumRouter?** প্রতিটি প্রদানকারীর জন্য আলাদা বিদেশি ক্রেডিট কার্ড ও USD চালানের ঝামেলা না নিয়ে, আপনি **একবার KRW ক্রেডিট টপ-আপ** করেন এবং প্রতিটি মডেল একই ব্যালেন্স থেকে খরচ নেয়। মডেলের দামের উপর কোনো মার্কআপ নেই এবং কোনো মাসিক ফি নেই; টপ-আপের সময় প্ল্যাটফর্ম ফি প্রযোজ্য। কোরিয়ান ট্যাক্স ইনভয়েস (세금계산서) ব্যবসা যাচাইয়ের পর অনুরোধে ইস্যু করা হয়, এবং প্রতিটি API কী-র জন্য PII মাস্কিং চালু করা যায়।

এই রেপো [অফিসিয়াল কুকবুক](https://router.pleum.ai/docs/cookbook) অনুসরণ করে ইন্টিগ্রেশন রেসিপি সংগ্রহ করে। ডকুমেন্টেশন ও লাইভ মডেল ক্যাটালগের সাথে সর্বশেষ যাচাই: 2026-12-22।

> ⚠️ API হোস্ট হলো `apirouter.pleum.ai`। আপনি যদি পুরোনো `router.pleum.ai/v1` বেস URL দিয়ে কোনো টুল সেট করে থাকেন, তা বদলান।

## শুরু করা

1. [সাইন আপ করুন](https://router.pleum.ai/signup) → ড্যাশবোর্ড → **API Keys** → একটি কী ইস্যু করুন (`plm_` দিয়ে শুরু)।
2. আপনার টুলকে বেস URL-এ নির্দেশ করুন:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# কিছু টুল এর বদলে OPENAI_BASE_URL পড়ে — মান একই, উভয়ই সেট করুন।
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. স্মোক টেস্ট:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

বর্তমান ফি ও সাইনআপ বোনাস [মূল্য তালিকা পেজে](https://router.pleum.ai/docs/pricing) আছে।

## ইন্টিগ্রেশন

| বিভাগ | টুল |
|---|---|
| [⚡ ওয়ান-কমান্ড লঞ্চার](#cli) | `pleum` CLI |
| [🤖 টার্মিনাল কোডিং এজেন্ট](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI এজেন্ট](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 মাল্টিমোডাল API](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 বাকি সবকিছু](#more) | OpenRouter-স্টাইল ID, LiteLLM প্রক্সি, ১৫+ অন্যান্য এজেন্ট |

---

## <a id="cli"></a>⚡ pleum CLI — সবচেয়ে দ্রুত পথ

অফিসিয়াল CLI আপনার প্রিয় এজেন্টকে পূর্বেই PleumRouter-এর সাথে যুক্ত করে লঞ্চ করে।

```bash
npm install -g pleumrouter        # অথবা: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ব্রাউজার লগইন (SSH/CI: pleum login --device)
pleum claude                      # আরও: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # টার্মিনাল চ্যাট REPL
pleum models                      # দাম সহ সব মডেলের তালিকা
```

অটো-লঞ্চ সমর্থিত: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` তার সেটিংস শুধু সেই রানেই প্রয়োগ করে। একমাত্র ব্যতিক্রম Antigravity (`agy`): রান চলাকালে এর `settings.json` পরিবর্তন করা হয় এবং বের হওয়ার সময় আগের অবস্থায় ফেরানো হয়।

---

## <a id="terminal"></a>🤖 টার্মিনাল / CLI এজেন্ট

### Claude Code (Anthropic-সামঞ্জস্যপূর্ণ)

Claude Code ও Claude Agent SDK টুল Anthropic-সামঞ্জস্যপূর্ণ `/v1/messages` এন্ডপয়েন্টের মাধ্যমে যুক্ত হয়।

```bash
# ANTHROPIC_BASE_URL হলো রুট (কোনো /v1 নেই) — CLI নিজে /v1/messages যোগ করে।
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # অবশ্যই স্পষ্টভাবে খালি রাখতে হবে

claude --model claude-sonnet-5
```

আপনি যদি আগে Claude Code-এ সাইন ইন করে থাকেন, তাহলে একবার `/logout` চালান, এটি রিস্টার্ট করুন এবং `/status` দিয়ে বেস URL যাচাই করুন।

> ⚠️ `ANTHROPIC_BASE_URL`-এ `/v1` **রাখবেন না** — এটি `/v1/v1/messages` হয়ে যায় ও ব্যর্থ হয়। টুল কল ও স্ট্রিমিং পুরোপুরি কাজ করে, এমনকি OpenAI-সামঞ্জস্যপূর্ণ মডেলে রাউট করলেও।

### Codex CLI (Responses API)

Codex OpenAI Responses API (`/v1/responses`)-এর মাধ্যমে যুক্ত হয়; ফেব্রুয়ারি ২০২৬-এ Codex থেকে Chat Completions পাথ সরানো হয়েছে।

```toml
# ~/.codex/config.toml
# model / model_provider ডকুমেন্ট-রুট কী ([table]-এর উপরে থাকতে হবে)।
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex /responses → /v1/responses যোগ করে
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex শুধুমাত্র Responses API সমর্থন করে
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
// opencode.json   (অথবা: /connect → Other)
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

# শুধু Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: মডেল id-তে openai/ প্রিফিক্স যোগ করুন
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

উভয়ই Google-এর নেটিভ `/v1beta` ফরম্যাট ব্যবহার করে, তাই বেস URL হলো `/v1beta` ছাড়া রুট।

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ `~/.gemini/antigravity-cli/settings.json`-এ `"modelProvider": "gemini"` না থাকলে Antigravity কী-টি উপেক্ষা করে। `pleum agy` আপনার হয়ে এটি সামলায়।

---

## <a id="ide"></a>🖥 IDE / GUI এজেন্ট

### Cline · Roo Code · Kilo Code · Cursor

প্রদানকারী হিসেবে **OpenAI Compatible** (বা **Custom OpenAI**) বেছে পেস্ট করুন:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ সবসময় **OpenAI Compatible স্লট** ব্যবহার করুন — ডেডিকেটেড OpenRouter এন্ট্রি openrouter.ai-এ হার্ডকোডেড এবং ব্যর্থ হবে। **Cursor**-এর বেস URL-এ `/v1` এবং অ-খালি কী ফিল্ড দরকার। **Kilo Code**: মডেল তালিকা খালি থেকে গেলে মডেল ID ম্যানুয়ালি লিখুন।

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

`model: AUTODETECT` থাকলে Continue মডেল তালিকা স্বয়ংক্রিয়ভাবে টানে।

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

ফিল্ড নাম Zed সংস্করণ অনুযায়ী ভিন্ন হতে পারে — Zed ডকুমেন্টেশন দেখুন।

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex` চালান। এটি একটি ডেডিকেটেড কী ও PleumRouter প্রোভাইডার `~/.codex/config.toml`-এ লেখে, এবং এরপর `pleum unwire codex` না চালানো পর্যন্ত Codex-এর ব্যবহার আপনার PleumRouter ক্রেডিট থেকে বিল হয়।

**Claude Desktop**: ডেভেলপার মোড চালু করুন (Help → Troubleshooting → Enable Developer Mode), Developer → Configure Third-Party Inference খুলুন, এবং লিখুন:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

পূর্ণ গাইড: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # রুট, কোনো /v1 নেই — SDK /v1/messages যোগ করে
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

## <a id="multimodal"></a>🎨 মাল্টিমোডাল — ছবি · অডিও · ভিডিও

এই এন্ডপয়েন্টগুলো একই কী ব্যবহার করে। যেখানে OpenAI-এর সমতুল্য আছে সেখানে পাথ সেটিই অনুসরণ করে, তবে গৃহীত প্যারামিটার মডেলের উপর নির্ভর করে — [API রেফারেন্স](https://router.pleum.ai/docs/api) দেখুন। প্রতিটি মোডালিটির অন্য মডেল খুঁজতে [`GET /v1/models`](https://router.pleum.ai/models) ব্যবহার করুন।

```bash
# ছবি তৈরি
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# টেক্সট-টু-স্পিচ (অডিও বাইট ফেরত দেয়; খরচ X-Cost-Krw হেডারে)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# স্পিচ-টু-টেক্সট (মাল্টিপার্ট আপলোড)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# ভিডিও তৈরি অ্যাসিঙ্ক: POST একটি job_id ফেরত দেয়, তারপর GET /v1/jobs/{job_id} পোল করুন
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API সারফেস

| এন্ডপয়েন্ট | প্রোটোকল |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (স্ট্রিমিং, টুল, ভিশন) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | ছবি তৈরি · সম্পাদনা |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | অ্যাসিঙ্ক মিউজিক |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | অ্যাসিঙ্ক ভিডিও |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | অ্যাসিঙ্ক 3D |
| `GET /v1/models` | মডেল ক্যাটালগ (পাবলিক) |
| `GET /v1/credits` | ব্যালেন্স |

---

## <a id="more"></a>🔌 আরও এজেন্ট

এখানে তালিকাভুক্ত নয় এমন বেশিরভাগ এজেন্ট একইভাবে কাজ করে — OpenAI-সামঞ্জস্যপূর্ণ বেস URL সেট করুন:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** এবং আরও।

Anthropic-সামঞ্জস্যপূর্ণ `/v1/messages`-এর মাধ্যমে: **claude-code-router**-ও `ANTHROPIC_BASE_URL` দিয়ে যুক্ত হয়।

**মডেল ID**: এগুলো `GET /v1/models`-এ বা [মডেল পেজে](https://router.pleum.ai/models) পান। Continue তালিকা স্বয়ংক্রিয়ভাবে আনে; OpenCode ও আরও কিছু টুলে মডেলগুলো তাদের কনফিগ ফাইলে লিখে দিতে হয়। OpenRouter-ফরম্যাট ID (`openai/gpt-5.5`) স্বয়ংক্রিয়ভাবে রূপান্তরিত হয়।

**LiteLLM প্রক্সি** (Aider, OpenHands, Open Interpreter, SWE-agent ও gptme LiteLLM-ভিত্তিক এবং সরাসরি যুক্ত হয় — কিন্তু আপনি যদি LiteLLM প্রক্সি রাখেন):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ প্রিফিক্স → OpenAI-সামঞ্জস্যপূর্ণ রুট
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions যোগ করবেন না
      api_key: os.environ/PLEUM_API_KEY
```

---

## অবদান

এখানে তালিকাভুক্ত নয় এমন কোনো টুলের সাথে PleumRouter চালাতে পারলেন? PR স্বাগত — একটি **টেস্ট করা** কনফিগ স্নিপেট (বেস URL, কী env, মডেল ID ফরম্যাট, এবং কোনো গটচা) সহ সেকশন যোগ করুন।

## লাইসেন্স

[MIT](LICENSE)
