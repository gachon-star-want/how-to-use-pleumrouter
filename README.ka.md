<div align="center">

# როგორ გამოვიყენოთ PleumRouter

**ერთი API გასაღები 480+ AI მოდელისთვის — OpenAI-თან თავსებადი, გადახდა KRW-ით.**

[ვებსაიტი](https://pleum.ai) · [დოკუმენტაცია](https://pleum.ai/docs) · [მოდელები](https://pleum.ai/models) · [საცდელი გარემო](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter არის AI კარიბჭე, აგებული კორეული ბაზრისთვის: ერთი გასაღები (`plm_…`), ერთი საბაზისო URL, 480+ მოდელი 65 მომწოდებლისგან — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE და სხვა. ის ლაპარაკობს **OpenAI Chat Completions**, **Anthropic Messages** და **OpenAI Responses** პროტოკოლებზე, ასე რომ თითქმის ნებისმიერი კოდირების აგენტი, IDE პლაგინი და SDK უკავშირდება კონფიგურაციის ერთი ხაზის შეცვლით. ტექსტი, ემბედინგები, გამოსახულება, მეტყველება და ვიდეო ყველაფერი მუშაობს ერთი და იმავე გასაღებით.

**რატომ PleumRouter?** იმის მაგიერ, რომ თითოეული მომწოდებლისთვის უცხოურ საკრედიტო ბარათებსა და USD ინვოისებს აწონასწორებდეთ, თქვენ **KRW კრედიტს ერთხელ ტვირთავთ** და ყოველი მოდელი — OpenAI, Anthropic, Google და კიდევ 62 — იღებს იმავე ბალანსიდან, ხელმისაწვდომია კორეული საგადასახადო ინვოისები (세금계산서). რეგისტრაციისას იღებთ **₩1,000 უფასო კრედიტს**; პირველი შეტვირთვა ხსნის **₩5,000 ბონუსს**. კორეულ PIPA კანონთან (სამხრეთ კორეის პერსონალურ მონაცემთა დაცვის შესახებ კანონი) შესაბამისობა ჩაშენებულია.

ეს რეპოზიტორია აგროვებს **გადამოწმებულ ინტეგრაციის რეცეპტებს**. ქვემოთ მოცემული თითოეული ფრაგმენტი გამოცდილია ცოცხალ კარიბჭესთან.

## დაწყება

1. [დარეგისტრირდით](https://pleum.ai/signup) → დაფა → **API Keys** → გამოსცით გასაღები (იწყება `plm_`-ით).
2. მიუთითეთ თქვენს ხელსაწყოს საბაზისო URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# ზოგიერთი აგენტი (OpenCode, Crush) კითხულობს PLEUM_API_KEY — იგივე გასაღებია, დააყენეთ ორივე.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. კავშირის შემოწმება:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

რეგისტრაციისას იღებთ ₩1,000 უფასო კრედიტს და ₩5,000 ბონუსს პირველი შეტვირთვისას.

## ინტეგრაციები

| კატეგორია | ხელსაწყოები |
|---|---|
| [⚡ ერთი ბრძანებით გაშვება](#-pleum-cli--სწრაფი-გზა) | `pleum` CLI |
| [🤖 ტერმინალის კოდირების აგენტები](#-ტერმინალის--cli-აგენტები) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI აგენტები](#-ide--gui-აგენტები) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 მულტიმოდალური API](#-მულტიმოდალური--გამოსახულება--აუდიო--ვიდეო) | გამოსახულებები, TTS, STT, ვიდეო, ემბედინგები |
| [🔌 სხვა ყველაფერი](#-მეტი-აგენტები) | OpenRouter-სტილის ID-ები, LiteLLM proxy, კიდევ 15+ აგენტი |

---

## ⚡ pleum CLI — სწრაფი გზა

ოფიციალური CLI უშვებს თქვენს საყვარელ აგენტს უკვე PleumRouter-ზე მიერთებულს. კონფიგურაციის ფაილები არ შეიცვლება.

```bash
npm install -g pleumrouter        # ან: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ბრაუზერით შესვლა, გასაღები ავტომატურად გამოიცემა და ინახება
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # ტერმინალის ჩატი REPL
pleum models                      # ყველა მოდელის სია ფასებით
```

ავტო-გაშვების მხარდაჭერა: `claude` · `aider` · `codex` · `goose` · `openhands` (პლუს კონფიგ-ფრაგმენტები `opencode` · `crush`-სთვის). თქვენი არსებული ხელსაწყოების კონფიგურაცია არასოდეს შეიცვლება.

---

## 🤖 ტერმინალის / CLI აგენტები

### Claude Code (Anthropic-თავსებადი)

Claude Code და Claude Agent SDK ხელსაწყოები უკავშირდება Anthropic-თავსებადი `/v1/messages` ბოლოწერტილით.

```bash
# ANTHROPIC_BASE_URL არის ROOT (/v1-ის გარეშე) — CLI თვითონ ამატებს /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# ოფიციალური CLI ამჯობინებს ANTHROPIC_API_KEY-ს; უსაფრთხოებისთვის ორივე დააყენეთ.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **არ** ჩასვათ `/v1` `ANTHROPIC_BASE_URL`-ში — მიიღებთ `/v1/v1/messages` და ვერ იმუშავებს. Tool calls და streaming მუშაობს ბოლომდე, მაშინაც კი, როცა OpenAI-თავსებად მოდელებზეა მიმართული.

### Codex CLI (Responses API)

Codex უკავშირდება OpenAI Responses API-ით (`/v1/responses`); Chat Completions გზა ამოღებულია Codex-დან 2026 წლის თებერვალში.

```toml
# ~/.codex/config.toml
# model / model_provider არის დოკუმენტის ძირითადი გასაღებები (უნდა იყოს [table]-ის ზემოთ).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex ამატებს /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex მხარს უჭერს მხოლოდ Responses API-ს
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
// opencode.json   (ან: /connect → Other)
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

# Goose / OpenHands: მიუწვდით მოდელის id-ს openai/ პრეფიქსით
#   model = openai/gpt-4.1
```

### Gemini CLI

ზედა ნაკადის Gemini CLI-ს სუსტი მხარდაჭერა აქვს გარე OpenAI-თავსებადი ბოლოწერტილებისთვის; შეიძლება დაგჭირდეთ OpenAI-თავსებადი გარსი ან fork.

---

## 🖥 IDE / GUI აგენტები

### Cline · Roo Code · Kilo Code · Cursor

აირჩიეთ **OpenAI Compatible** (ან **Custom OpenAI**) როგორც მომწოდებელი და ჩასვით:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ ყოველთვის გამოიყენეთ **OpenAI Compatible** სლოტი — ცალკე OpenRouter ველი ამყარებულია openrouter.ai-ზე და ვერ იმუშავებს. **Cursor**-ს სჭირდება `/v1` საბაზისო URL-ში და არაცარიელი გასაღების ველი. **Kilo Code**-ს აქვს ცნობილი ხარვეზი (#681), რომლის დროსაც საბაზისო URL არ გადაეცემა მოდელების სიის მიღებისას — შეიყვანეთ მოდელის ID ხელით.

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

`model: AUTODETECT`-ით Continue ავტომატურად იღებს მოდელების სიას.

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

ველების სახელები შეიძლება განსხვავდებოდეს Zed-ის ვერსიის მიხედვით — შეამოწმეთ Zed-ის დოკუმენტაცია.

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
    base_url="https://router.pleum.ai",   # ძირი, /v1-ის გარეშე — SDK ამატებს /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # მუშაობს ნებისმიერი PleumRouter მოდელი
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 მულტიმოდალური — გამოსახულება · აუდიო · ვიდეო

ყველა მოდალობა არის OpenAI-თავსებადი HTTP ბოლოწერტილები იმავე გასაღებზე. აირჩიეთ მოდელი, რომელიც უჭერს მხარს სასურველ მოდალობას, [`GET /v1/models`](https://pleum.ai/models)-დან.

```bash
# გამოსახულების გენერაცია
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# ტექსტიდან მეტყველება (აბრუნებს აუდიო ბაიტებს; ღირებულება — X-Cost-Krw თავსართში)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# მეტყველებიდან ტექსტი (multipart ატვირთვა)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# ვიდეოს გენერაცია ასინქრონულია: POST აბრუნებს job_id, შემდეგ ამოწმებთ GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API ზედაპირი

| ბოლოწერტილი | პროტოკოლი |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | გამოსახულების გენერაცია |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | ასინქრონული ვიდეო |
| `GET /v1/models` | მოდელების კატალოგი (საჯარო) |
| `GET /v1/credits` | ბალანსი |

---

## 🔌 მეტი აგენტები

აქ არ ჩამოთვლილი აგენტების უმრავლესობა მუშაობს ისევე — დააყენეთ OpenAI-თავსებადი საბაზისო URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** და სხვა.

Anthropic-თავსებადი `/v1/messages`-ით: **claude-code-router** ასევე უკავშირდება `ANTHROPIC_BASE_URL`-ით.

**მოდელის ID-ები**: იპოვეთ ისინი `GET /v1/models`-ში ან [მოდელების გვერდზე](https://pleum.ai/models). Cline, Continue, OpenCode და სხვები ავტომატურად იღებენ სიას. OpenRouter-ფორმატის ID-ები (`openai/gpt-4.1`) ავტომატურად გარდაიქმნება.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent და gptme დაფუძნებულია LiteLLM-ზე და პირდაპირ უკავშირდება — მაგრამ თუ ინარჩუნებთ LiteLLM proxy-ს):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ პრეფიქსი → OpenAI-compat მარშრუტი
      api_base: https://router.pleum.ai/v1           # არ დაამატოთ /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## წვლილი

PleumRouter მუშაობს ისეთ ხელსაწყოსთან, რომელიც სიაში არ არის? PR-ები მისასალმებელია — დაამატეთ სექცია **გამოცდილი** კონფიგ-ფრაგმენტით (საბაზისო URL, გასაღების env, მოდელის ID-ის ფორმატი და ნებისმიერი სირთულე).

## ლიცენზია

[MIT](LICENSE)
