<div align="center">

# როგორ გამოვიყენოთ PleumRouter

**ერთი API გასაღები 350+ AI მოდელისთვის — OpenAI-თან თავსებადი, გადახდა KRW-ით.**

[ვებსაიტი](https://router.pleum.ai) · [დოკუმენტაცია](https://router.pleum.ai/docs) · [მოდელები](https://router.pleum.ai/models) · [საცდელი გარემო](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter არის AI კარიბჭე, აგებული კორეული ბაზრისთვის: ერთი გასაღები (`plm_…`), ერთი საბაზისო URL, 350+ მოდელი — GPT, Claude, Gemini, DeepSeek, Qwen, Solar და სხვა. ის ლაპარაკობს **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** და **Google Gemini** პროტოკოლებზე, ასე რომ თითქმის ნებისმიერი კოდირების აგენტი, IDE პლაგინი და SDK უკავშირდება კონფიგურაციის მცირე ცვლილებით. ტექსტი, ემბედინგები, გამოსახულება, მეტყველება, მუსიკა, ვიდეო და 3D ყველაფერი მუშაობს ერთი და იმავე გასაღებით.

**რატომ PleumRouter?** იმის მაგიერ, რომ თითოეული მომწოდებლისთვის უცხოურ საკრედიტო ბარათებსა და USD ინვოისებს აწონასწორებდეთ, თქვენ **KRW კრედიტს ერთხელ ტვირთავთ** და ყოველი მოდელი იღებს იმავე ბალანსიდან. მოდელების ფასებზე ფასნამატი არ არის და არც ყოველთვიური გადასახადია; შეტვირთვისას მოქმედებს პლატფორმის საკომისიო. კორეული საგადასახადო ინვოისები (세금계산서) გაიცემა მოთხოვნით, ბიზნესის ვერიფიკაციის შემდეგ, ხოლო PII-ის შენიღბვა შეგიძლიათ ჩართოთ თითოეული API გასაღებისთვის.

ეს რეპოზიტორია აგროვებს ინტეგრაციის რეცეპტებს, რომლებიც მიჰყვება [ოფიციალურ cookbook-ს](https://router.pleum.ai/docs/cookbook). ბოლოს შემოწმდა დოკუმენტაციასთან და მოქმედ მოდელების კატალოგთან: 2026-12-22.

> ⚠️ API ჰოსტია `apirouter.pleum.ai`. თუ ხელსაწყო ძველი `router.pleum.ai/v1` საბაზისო URL-ით გაქვთ გამართული, შეცვალეთ იგი.

## დაწყება

1. [დარეგისტრირდით](https://router.pleum.ai/signup) → დაფა → **API Keys** → გამოსცით გასაღები (იწყება `plm_`-ით).
2. მიუთითეთ თქვენს ხელსაწყოს საბაზისო URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# ზოგიერთი ხელსაწყო ამის ნაცვლად OPENAI_BASE_URL-ს კითხულობს — იგივე მნიშვნელობაა, დააყენეთ ორივე.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. კავშირის შემოწმება:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

მოქმედი საკომისიოები და რეგისტრაციის ბონუსები მითითებულია [ფასების გვერდზე](https://router.pleum.ai/docs/pricing).

## ინტეგრაციები

| კატეგორია | ხელსაწყოები |
|---|---|
| [⚡ ერთი ბრძანებით გაშვება](#cli) | `pleum` CLI |
| [🤖 ტერმინალის კოდირების აგენტები](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI აგენტები](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 მულტიმოდალური API](#multimodal) | გამოსახულებები, TTS, STT, ვიდეო, ემბედინგები |
| [🔌 სხვა ყველაფერი](#more) | OpenRouter-სტილის ID-ები, LiteLLM proxy, კიდევ 15+ აგენტი |

---

## <a id="cli"></a>⚡ pleum CLI — სწრაფი გზა

ოფიციალური CLI უშვებს თქვენს საყვარელ აგენტს უკვე PleumRouter-ზე მიერთებულს.

```bash
npm install -g pleumrouter        # ან: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ბრაუზერით შესვლა (SSH/CI: pleum login --device)
pleum claude                      # ასევე: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # ტერმინალის ჩატი REPL
pleum models                      # ყველა მოდელის სია ფასებით
```

ავტო-გაშვების მხარდაჭერა: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` თავის პარამეტრებს მხოლოდ ამ გაშვებაზე იყენებს. ერთადერთი გამონაკლისია Antigravity (`agy`): მისი `settings.json` იცვლება გაშვების დროს და აღდგება გამოსვლისას.

---

## <a id="terminal"></a>🤖 ტერმინალის / CLI აგენტები

### Claude Code (Anthropic-თავსებადი)

Claude Code და Claude Agent SDK ხელსაწყოები უკავშირდება Anthropic-თავსებადი `/v1/messages` ბოლოწერტილით.

```bash
# ANTHROPIC_BASE_URL არის ROOT (/v1-ის გარეშე) — CLI თვითონ ამატებს /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # აშკარად ცარიელი უნდა იყოს

claude --model claude-sonnet-5
```

თუ ადრე Claude Code-ში შესული იყავით, ერთხელ გაუშვით `/logout`, გადატვირთეთ და შეამოწმეთ საბაზისო URL `/status`-ით.

> ⚠️ **არ** ჩასვათ `/v1` `ANTHROPIC_BASE_URL`-ში — მიიღებთ `/v1/v1/messages` და ვერ იმუშავებს. Tool calls და streaming მუშაობს ბოლომდე, მაშინაც კი, როცა OpenAI-თავსებად მოდელებზეა მიმართული.

### Codex CLI (Responses API)

Codex უკავშირდება OpenAI Responses API-ით (`/v1/responses`); Chat Completions გზა ამოღებულია Codex-დან 2026 წლის თებერვალში.

```toml
# ~/.codex/config.toml
# model / model_provider არის დოკუმენტის ძირითადი გასაღებები (უნდა იყოს [table]-ის ზემოთ).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex ამატებს /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex მხარს უჭერს მხოლოდ Responses API-ს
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
// opencode.json   (ან: /connect → Other)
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

# მხოლოდ Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: მიუწვდით მოდელის id-ს openai/ პრეფიქსით
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

ორივე იყენებს Google-ის მშობლიურ `/v1beta` ფორმატს, ამიტომ საბაზისო URL არის ძირი `/v1beta`-ს გარეშე.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity უგულებელყოფს გასაღებს, თუ `~/.gemini/antigravity-cli/settings.json` არ შეიცავს `"modelProvider": "gemini"`-ს. `pleum agy` ამას თქვენ ნაცვლად აგვარებს.

---

## <a id="ide"></a>🖥 IDE / GUI აგენტები

### Cline · Roo Code · Kilo Code · Cursor

აირჩიეთ **OpenAI Compatible** (ან **Custom OpenAI**) როგორც მომწოდებელი და ჩასვით:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ ყოველთვის გამოიყენეთ **OpenAI Compatible** სლოტი — ცალკე OpenRouter ველი ამყარებულია openrouter.ai-ზე და ვერ იმუშავებს. **Cursor**-ს სჭირდება `/v1` საბაზისო URL-ში და არაცარიელი გასაღების ველი. **Kilo Code**: თუ მოდელების სია ცარიელი რჩება, შეიყვანეთ მოდელის ID ხელით.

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

`model: AUTODETECT`-ით Continue ავტომატურად იღებს მოდელების სიას.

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

ველების სახელები შეიძლება განსხვავდებოდეს Zed-ის ვერსიის მიხედვით — შეამოწმეთ Zed-ის დოკუმენტაცია.

### Claude Desktop · Codex Desktop

**Codex Desktop**: გაუშვით `pleum wire codex`. ის ცალკე გასაღებსა და PleumRouter მომწოდებელს წერს `~/.codex/config.toml`-ში, რის შემდეგაც Codex-ის მოხმარება თქვენი PleumRouter კრედიტიდან ჩამოიჭრება, სანამ არ გაუშვებთ `pleum unwire codex`-ს.

**Claude Desktop**: ჩართეთ Developer Mode (Help → Troubleshooting → Enable Developer Mode), გახსენით Developer → Configure Third-Party Inference და შეიყვანეთ:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

სრული სახელმძღვანელოები: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # ძირი, /v1-ის გარეშე — SDK ამატებს /v1/messages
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

## <a id="multimodal"></a>🎨 მულტიმოდალური — გამოსახულება · აუდიო · ვიდეო

ეს ენდპოინტები იმავე გასაღებს იყენებს. ბილიკები მიჰყვება OpenAI-ს იქ, სადაც შესაბამისი არსებობს, მაგრამ მისაღები პარამეტრები მოდელზეა დამოკიდებული — იხილეთ [API ცნობარი](https://router.pleum.ai/docs/api). თითოეული მოდალობის სხვა მოდელების საპოვნელად გამოიყენეთ [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# გამოსახულების გენერაცია
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# ტექსტიდან მეტყველება (აბრუნებს აუდიო ბაიტებს; ღირებულება — X-Cost-Krw თავსართში)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# მეტყველებიდან ტექსტი (multipart ატვირთვა)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# ვიდეოს გენერაცია ასინქრონულია: POST აბრუნებს job_id, შემდეგ ამოწმებთ GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API ზედაპირი

| ბოლოწერტილი | პროტოკოლი |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | გამოსახულების გენერაცია · რედაქტირება |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | ასინქრონული მუსიკა |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | ასინქრონული ვიდეო |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | ასინქრონული 3D |
| `GET /v1/models` | მოდელების კატალოგი (საჯარო) |
| `GET /v1/credits` | ბალანსი |

---

## <a id="more"></a>🔌 მეტი აგენტები

აქ არ ჩამოთვლილი აგენტების უმრავლესობა მუშაობს ისევე — დააყენეთ OpenAI-თავსებადი საბაზისო URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** და სხვა.

Anthropic-თავსებადი `/v1/messages`-ით: **claude-code-router** ასევე უკავშირდება `ANTHROPIC_BASE_URL`-ით.

**მოდელის ID-ები**: იპოვეთ ისინი `GET /v1/models`-ში ან [მოდელების გვერდზე](https://router.pleum.ai/models). Continue სიას ავტომატურად იღებს; OpenCode-სა და ზოგიერთ სხვას მოდელების კონფიგურაციის ფაილში ჩაწერა სჭირდება. OpenRouter-ფორმატის ID-ები (`openai/gpt-5.5`) ავტომატურად გარდაიქმნება.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent და gptme დაფუძნებულია LiteLLM-ზე და პირდაპირ უკავშირდება — მაგრამ თუ ინარჩუნებთ LiteLLM proxy-ს):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ პრეფიქსი → OpenAI-compat მარშრუტი
      api_base: https://apirouter.pleum.ai/v1        # არ დაამატოთ /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## წვლილი

PleumRouter მუშაობს ისეთ ხელსაწყოსთან, რომელიც სიაში არ არის? PR-ები მისასალმებელია — დაამატეთ სექცია **გამოცდილი** კონფიგ-ფრაგმენტით (საბაზისო URL, გასაღების env, მოდელის ID-ის ფორმატი და ნებისმიერი სირთულე).

## ლიცენზია

[MIT](LICENSE)
