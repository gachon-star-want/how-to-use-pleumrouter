<div align="center">

# PleumRouter nasıl kullanılır

**480+ AI modeli için tek bir API anahtarı — OpenAI uyumlu, KRW olarak faturalandırılır.**

[Web sitesi](https://pleum.ai) · [Dokümanlar](https://pleum.ai/docs) · [Modeller](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter, Kore pazarı için üretilmiş bir AI ağ geçididir: tek bir anahtar (`plm_…`), tek bir base URL, 65 sağlayıcıdan 480+ model — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE ve dahası. **OpenAI Chat Completions**, **Anthropic Messages** ve **OpenAI Responses** protokollerini konuşur, böylece neredeyse her kodlama aracısı, IDE eklentisi ve SDK, tek satırlık bir config değişikliğiyle bağlanır. Metin, embeddings, görüntü, konuşma ve video aynı anahtardan geçer.

**Neden PleumRouter?** Her sağlayıcı için yabancı kredi kartı ve USD faturalarıyla uğraşmak yerine **KRW kredisini bir kez** doldurursunuz ve her model — OpenAI, Anthropic, Google ve diğer 62'si — aynı bakiyeden çeker; Kore vergi faturası (세금계산서) mevcuttur. Kayıt olunca **₩1,000 ücretsiz kredi** alırsınız; ilk yüklemeniz **₩5,000 bonus**'u açar. PIPA (Güney Kore gizlilik yasası) uyumluluğu yerleşiktir.

Bu repo **doğrulanmış entegrasyon tariflerini** toplar. Aşağıdaki her kod parçası canlı ağ geçidine karşı test edilmiştir.

## Başlarken

1. [Kayıt olun](https://pleum.ai/signup) → Panel → **API Keys** → bir anahtar çıkarın (`plm_` ile başlar).
2. Aracınızı base URL'ye yönlendirin:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Duman testi:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Kayıtta ₩1,000 ücretsiz kredi ve ilk yüklemede ₩5,000 bonus kazanırsınız.

## Entegrasyonlar

| Kategori | Araçlar |
|---|---|
| [⚡ Tek komut başlatıcı](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 Terminal kodlama aracıları](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI araçları](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK'lar](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Çok modlu API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 Geri kalan her şey](#-more-agents) | OpenRouter tarzı ID'ler, LiteLLM proxy, 15+ ek araç |

---

## ⚡ pleum CLI — the fast path

Resmi CLI, favori aracınızı PleumRouter'a bağlı halde başlatır. Hiçbir config dosyasına dokunulmaz.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

Otomatik başlatma için desteklenen: `claude` · `aider` · `codex` · `goose` · `openhands` (ayrıca `opencode` · `crush` için config parçaları). Mevcut araç config'leriniz asla değiştirilmez.

---

## 🤖 Terminal / CLI agents

### Claude Code (Anthropic uyumlu)

Claude Code ve Claude Agent SDK araçları, Anthropic uyumlu `/v1/messages` uç noktası üzerinden bağlanır.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL`'ye `/v1` koymayın — `/v1/v1/messages` olur ve başarısız olur. Araç çağrıları ve akış uçtan uca çalışır, OpenAI uyumlu modellere yönlendirildiğinde bile.

### Codex CLI (Responses API)

Codex, OpenAI Responses API (`/v1/responses`) ile bağlanır; Chat Completions yolu Şubat 2026'da Codex'ten kaldırıldı.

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

Akış yukarısı Gemini CLI, harici OpenAI uyumlu uç noktalar için zayıf destek sunar; OpenAI uyumlu bir sarmalayıcı veya çatallanmış sürüm gerekebilir.

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Sağlayıcı olarak **OpenAI Compatible** (veya **Custom OpenAI**) seçin ve şunu yapıştırın:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Her zaman **OpenAI Compatible yuvasını** kullanın — özel OpenRouter girişi openrouter.ai'ye sabit kodlanmıştır ve başarısız olur. **Cursor**, base URL'de `/v1` ve boş olmayan bir anahtar alanı gerektirir. **Kilo Code**, özel base URL'nin model listelemeye iletilmemesiyle ilgili bilinen bir soruna (#681) sahiptir — model ID'sini elle girin.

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

`model: AUTODETECT` ile Continue model listesini otomatik olarak çeker.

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

Alan adları Zed sürümüne göre değişebilir — Zed dokümanlarına bakın.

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

Tüm modaliteler aynı anahtarda OpenAI uyumlu HTTP uç noktalarıdır. [`GET /v1/models`](https://pleum.ai/models) üzerinden o modaliteyi destekleyen bir model seçin.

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

Burada listelenmeyen çoğu araç aynı şekilde çalışır — OpenAI uyumlu base URL'yi ayarlayın:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ve dahası.

Anthropic uyumlu `/v1/messages` üzerinden: **claude-code-router** da `ANTHROPIC_BASE_URL` ile bağlanır.

**Model ID'leri**: `GET /v1/models`'de veya [modeller sayfasında](https://pleum.ai/models) bulun. Cline, Continue, OpenCode ve diğerleri listeyi otomatik çeker. OpenRouter formatındaki ID'ler (`openai/gpt-4.1`) otomatik dönüştürülür.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent ve gptme LiteLLM tabanlıdır ve doğrudan bağlanır — ama bir LiteLLM proxy tutarsanız):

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

PleumRouter'ı burada listelenmemiş bir araçla çalıştırdınız mı? PR'lar memnuniyetle karşılanır — **test edilmiş** bir config parçasıyla bir bölüm ekleyin (base URL, anahtar env'i, model ID formatı ve varsa gotcha'lar).

## License

[MIT](LICENSE)
