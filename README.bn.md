<div align="center">

# How to use PleumRouter

**একটি API কী-তে ৪৮০+ এআই মডেল — OpenAI-সামঞ্জস্যপূর্ণ, পেমেন্ট কোরিয়ান ওন (KRW)-এ।**

[ওয়েবসাইট](https://pleum.ai) · [ডকুমেন্টেশন](https://pleum.ai/docs) · [মডেল](https://pleum.ai/models) · [প্লেগ্রাউন্ড](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברিপ](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter হলো কোরিয়ান বাজারের জন্য তৈরি একটি এআই গেটওয়ে: একটি কী (`plm_…`), একটি বেস URL, এবং ৬৫টি প্রদানকারীর ৪৮০+ মডেল — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE এবং আরও। এটি **OpenAI Chat Completions**, **Anthropic Messages**, ও **OpenAI Responses** বলে, তাই প্রায় প্রতিটি কোডিং এজেন্ট, IDE প্লাগইন ও SDK মাত্র এক লাইন কনফিগ পরিবর্তনে যুক্ত হয়ে যায়। টেক্সট, embeddings, ছবি, কথা ও ভিডিও — সব একই কী দিয়ে চলে।

**কেন PleumRouter?** প্রতিটি প্রদানকারীর জন্য আলাদা বিদেশি ক্রেডিট কার্ড ও USD চালানের ঝামেলা না নিয়ে, আপনি **একবার KRW ক্রেডিট টপ-আপ** করেন এবং প্রতিটি মডেল — OpenAI, Anthropic, Google ও আরও ৬২টি — একই ব্যালেন্স থেকে টানে, সাথে কোরিয়ান ট্যাক্স চালান (세금계산서 / কোরিয়ান ভ্যাট চালান) পাওয়া যায়। সাইন আপে আপনি **₩1,000 ফ্রি ক্রেডিট** পান; প্রথম টপ-আপে **₩5,000 বোনাস** আনলক হয়। কোরিয়ান গোপনীয়তা আইন PIPA (কোরিয়ার ব্যক্তিগত তথ্য সুরক্ষা আইন) বিল্ট-ইন।

এই রেপো **যাচাইকৃত ইন্টিগ্রেশন রেসিপি** সংগ্রহ করে। নিচের প্রতিটি স্নিপেট লাইভ গেটওয়েতে টেস্ট করা হয়েছে।

## শুরু করা

1. [সাইন আপ করুন](https://pleum.ai/signup) → ড্যাশবোর্ড → **API Keys** → একটি কী ইস্যু করুন (`plm_` দিয়ে শুরু)।
2. আপনার টুলকে বেস URL-এ নির্দেশ করুন:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# কিছু এজেন্ট (OpenCode, Crush) PLEUM_API_KEY পড়ে — এটি একই কী, উভয় সেট করুন।
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. স্মোক টেস্ট:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

সাইন আপে আপনি ₩1,000 ফ্রি ক্রেডিট এবং প্রথম টপ-আপে ₩5,000 বোনাস পাবেন।

## ইন্টিগ্রেশন

| বিভাগ | টুল |
|---|---|
| [⚡ ওয়ান-কমান্ড লঞ্চার](#-pleum-cli--সবচেয়ে-দ্রুত-পথ) | `pleum` CLI |
| [🤖 টার্মিনাল কোডিং এজেন্ট](#-টার্মিনাল--cli-এজেন্ট) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI এজেন্ট](#-ide--gui-এজেন্ট) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 মাল্টিমোডাল API](#-মাল্টিমোডাল--ছবি--অডিও--ভিডিও) | Images, TTS, STT, Video, Embeddings |
| [🔌 বাকি সবকিছু](#-আরও-এজেন্ট) | OpenRouter-স্টাইল ID, LiteLLM প্রক্সি, ১৫+ অন্যান্য এজেন্ট |

---

## ⚡ pleum CLI — সবচেয়ে দ্রুত পথ

অফিসিয়াল CLI আপনার প্রিয় এজেন্টকে পূর্বেই PleumRouter-এর সাথে যুক্ত করে লঞ্চ করে। কোনো কনফিগ ফাইল স্পর্শ করা হয় না।

```bash
npm install -g pleumrouter        # অথবা: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ব্রাউজার লগইন, কী স্বয়ংক্রিয়ভাবে ইস্যু ও সংরক্ষিত
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # টার্মিনাল চ্যাট REPL
pleum models                      # দাম সহ সব মডেলের তালিকা
```

অটো-লঞ্চ সমর্থিত: `claude` · `aider` · `codex` · `goose` · `openhands` (এবং `opencode` · `crush`-এর জন্য কনফিগ স্নিপেট)। আপনার বিদ্যমান টুল কনফিগ কখনো পরিবর্তিত হয় না।

---

## 🤖 টার্মিনাল / CLI এজেন্ট

### Claude Code (Anthropic-সামঞ্জস্যপূর্ণ)

Claude Code ও Claude Agent SDK টুল Anthropic-সামঞ্জস্যপূর্ণ `/v1/messages` এন্ডপয়েন্টের মাধ্যমে যুক্ত হয়।

```bash
# ANTHROPIC_BASE_URL হলো রুট (কোনো /v1 নেই) — CLI নিজে /v1/messages যোগ করে।
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# অফিসিয়াল CLI ANTHROPIC_API_KEY প্রাধান্য দেয়; নিরাপত্তার জন্য উভয় সেট করুন।
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL`-এ `/v1` **রাখবেন না** — এটি `/v1/v1/messages` হয়ে যায় ও ব্যর্থ হয়। টুল কল ও স্ট্রিমিং পুরোপুরি কাজ করে, এমনকি OpenAI-সামঞ্জস্যপূর্ণ মডেলে রাউট করলেও।

### Codex CLI (Responses API)

Codex OpenAI Responses API (`/v1/responses`)-এর মাধ্যমে যুক্ত হয়; ফেব্রুয়ারি ২০২৬-এ Codex থেকে Chat Completions পাথ সরানো হয়েছে।

```toml
# ~/.codex/config.toml
# model / model_provider ডকুমেন্ট-রুট কী ([table]-এর উপরে থাকতে হবে)।
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex /responses → /v1/responses যোগ করে
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex শুধুমাত্র Responses API সমর্থন করে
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
// opencode.json   (অথবা: /connect → Other)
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

# Goose / OpenHands: মডেল id-তে openai/ প্রিফিক্স যোগ করুন
#   model = openai/gpt-4.1
```

### Gemini CLI

আপস্ট্রিম Gemini CLI-এর বাইরের OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্ট সমর্থন দুর্বল; আপনার OpenAI-সামঞ্জস্যপূর্ণ wrapper বা ফোর্ক লাগতে পারে।

---

## 🖥 IDE / GUI এজেন্ট

### Cline · Roo Code · Kilo Code · Cursor

প্রদানকারী হিসেবে **OpenAI Compatible** (বা **Custom OpenAI**) বেছে পেস্ট করুন:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ সবসময় **OpenAI Compatible স্লট** ব্যবহার করুন — ডেডিকেটেড OpenRouter এন্ট্রি openrouter.ai-এ হার্ডকোডেড এবং ব্যর্থ হবে। **Cursor**-এর বেস URL-এ `/v1` এবং অ-খালি কী ফিল্ড দরকার। **Kilo Code**-এ একটি পরিচিত সমস্যা (#681) আছে যেখানে কাস্টম বেস URL মডেল লিস্টিংয়ে যায় না — মডেল ID ম্যানুয়ালি প্রবেশ করান।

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

`model: AUTODETECT` থাকলে Continue মডেল তালিকা স্বয়ংক্রিয়ভাবে টানে।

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

ফিল্ড নাম Zed সংস্করণ অনুযায়ী ভিন্ন হতে পারে — Zed ডকুমেন্টেশন দেখুন।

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
    base_url="https://router.pleum.ai",   # রুট, কোনো /v1 নেই — SDK /v1/messages যোগ করে
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # যেকোনো PleumRouter মডেল চলবে
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 মাল্টিমোডাল — ছবি · অডিও · ভিডিও

সব মোডালিটি একই কীতে OpenAI-সামঞ্জস্যপূর্ণ HTTP এন্ডপয়েন্ট। [`GET /v1/models`](https://pleum.ai/models) থেকে মোডালিটি সমর্থিত একটি মডেল বেছে নিন।

```bash
# ছবি তৈরি
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# টেক্সট-টু-স্পিচ (অডিও বাইট ফেরত দেয়; খরচ X-Cost-Krw হেডারে)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# স্পিচ-টু-টেক্সট (মাল্টিপার্ট আপলোড)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# ভিডিও তৈরি অ্যাসিঙ্ক: POST একটি job_id ফেরত দেয়, তারপর GET /v1/jobs/{job_id} পোল করুন
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API সারফেস

| এন্ডপয়েন্ট | প্রোটোকল |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (স্ট্রিমিং, টুল, ভিশন) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | ছবি তৈরি |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | অ্যাসিঙ্ক ভিডিও |
| `GET /v1/models` | মডেল ক্যাটালগ (পাবলিক) |
| `GET /v1/credits` | ব্যালেন্স |

---

## 🔌 আরও এজেন্ট

এখানে তালিকাভুক্ত নয় এমন বেশিরভাগ এজেন্ট একইভাবে কাজ করে — OpenAI-সামঞ্জস্যপূর্ণ বেস URL সেট করুন:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** এবং আরও।

Anthropic-সামঞ্জস্যপূর্ণ `/v1/messages`-এর মাধ্যমে: **claude-code-router**-ও `ANTHROPIC_BASE_URL` দিয়ে যুক্ত হয়।

**মডেল ID**: এগুলো `GET /v1/models`-এ বা [মডেল পেজে](https://pleum.ai/models) পান। Cline, Continue, OpenCode ও অন্যান্য তালিকা স্বয়ংক্রিয়ভাবে আনে। OpenRouter-ফরম্যাট ID (`openai/gpt-4.1`) স্বয়ংক্রিয়ভাবে রূপান্তরিত হয়।

**LiteLLM প্রক্সি** (Aider, OpenHands, Open Interpreter, SWE-agent ও gptme LiteLLM-ভিত্তিক এবং সরাসরি যুক্ত হয় — কিন্তু আপনি যদি LiteLLM প্রক্সি রাখেন):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ প্রিফিক্স → OpenAI-সামঞ্জস্যপূর্ণ রুট
      api_base: https://router.pleum.ai/v1           # /chat/completions যোগ করবেন না
      api_key: os.environ/PLEUM_API_KEY
```

---

## অবদান

এখানে তালিকাভুক্ত নয় এমন কোনো টুলের সাথে PleumRouter চালাতে পারলেন? PR স্বাগত — একটি **টেস্ট করা** কনফিগ স্নিপেট (বেস URL, কী env, মডেল ID ফরম্যাট, এবং কোনো গটচা) সহ সেকশন যোগ করুন।

## লাইসেন্স

[MIT](LICENSE)
