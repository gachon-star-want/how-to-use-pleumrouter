<div align="center">

# Cara menggunakan PleumRouter

**Satu API key untuk 480+ model AI — kompatibel OpenAI, ditagih dalam KRW.**

[Website](https://pleum.ai) · [Dokumen](https://pleum.ai/docs) · [Model](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter adalah AI gateway yang dibuat untuk pasar Korea: satu key (`plm_…`), satu base URL, 480+ model dari 65 provider — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE dan lainnya. Gateway ini berbicara **OpenAI Chat Completions**, **Anthropic Messages**, dan **OpenAI Responses**, sehingga hampir setiap coding agent, plugin IDE, dan SDK terhubung hanya dengan mengubah satu baris config. Teks, embeddings, gambar, suara, dan video semuanya berjalan melalui key yang sama.

**Kenapa PleumRouter?** Daripada repot mengurus kartu kredit asing dan faktur USD untuk setiap provider, Anda cukup top up **kredit KRW sekali** dan setiap model — OpenAI, Anthropic, Google dan 62 lainnya — mengambil dari saldo yang sama, dengan faktur pajak Korea (세금계산서) tersedia. Saat mendaftar Anda mendapat **kredit gratis ₩1,000**; top up pertama Anda membuka **bonus ₩5,000**. Kepatuhan PIPA (hukum privasi Korea) sudah dibangun ke dalam sistem.

Repo ini mengumpulkan **resep integrasi yang sudah terverifikasi**. Setiap cuplikan di bawah telah diuji terhadap gateway live.

## Memulai

1. [Daftar](https://pleum.ai/signup) → Dashboard → **API Keys** → terbitkan key (diawali `plm_`).
2. Arahkan tool Anda ke base URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Uji coba:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Anda mendapat kredit gratis ₩1,000 saat mendaftar dan bonus ₩5,000 pada top up pertama.

## Integrasi

| Kategori | Tools |
|---|---|
| [⚡ Peluncur satu perintah](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 Terminal coding agents](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI agents](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodal API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 Lainnya](#-more-agents) | OpenRouter-style IDs, LiteLLM proxy, 15+ agents lainnya |

---

## ⚡ pleum CLI — the fast path

CLI resmi meluncurkan agent favorit Anda yang sudah dikonfigurasi ke PleumRouter. Tanpa menyentuh file config.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

Didukung untuk auto-launch: `claude` · `aider` · `codex` · `goose` · `openhands` (plus cuplikan config untuk `opencode` · `crush`). Config tool Anda yang ada tidak pernah diubah.

---

## 🤖 Terminal / CLI agents

### Claude Code (kompatibel-Anthropic)

Claude Code dan Claude Agent SDK tools terhubung melalui endpoint `/v1/messages` yang kompatibel-Anthropic.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ Jangan menempatkan `/v1` di `ANTHROPIC_BASE_URL` — akan menjadi `/v1/v1/messages` dan gagal. Tool calls dan streaming berfungsi ujung-ke-ujung, bahkan saat di-route ke model kompatibel-OpenAI.

### Codex CLI (Responses API)

Codex terhubung melalui OpenAI Responses API (`/v1/responses`); jalur Chat Completions dihapus dari Codex pada Februari 2026.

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

Gemini CLI hulu memiliki dukungan lemah untuk endpoint kompatibel-OpenAI eksternal; Anda mungkin memerlukan wrapper atau fork yang kompatibel-OpenAI.

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Pilih **OpenAI Compatible** (atau **Custom OpenAI**) sebagai provider dan tempel:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Selalu gunakan **slot OpenAI Compatible** — entri OpenRouter khusus di-hardcode ke openrouter.ai dan akan gagal. **Cursor** memerlukan `/v1` di base URL dan field key yang tidak kosong. **Kilo Code** punya masalah yang diketahui (#681) di mana base URL kustom tidak diteruskan ke listing model — masukkan model ID secara manual.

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

Dengan `model: AUTODETECT` Continue menarik daftar model secara otomatis.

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

Nama field bisa berbeda per versi Zed — periksa dokumen Zed.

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

Semua modalitas adalah endpoint HTTP kompatibel-OpenAI pada key yang sama. Pilih model yang mendukung modalitas tersebut dari [`GET /v1/models`](https://pleum.ai/models).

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

Sebagian besar agent yang tidak tercantum di sini bekerja dengan cara yang sama — setel base URL kompatibel-OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** dan lainnya.

Melalui `/v1/messages` yang kompatibel-Anthropic: **claude-code-router** juga terhubung dengan `ANTHROPIC_BASE_URL`.

**Model IDs**: temukan di `GET /v1/models` atau di [halaman model](https://pleum.ai/models). Cline, Continue, OpenCode dan lainnya mengambil daftar secara otomatis. ID format-OpenRouter (`openai/gpt-4.1`) dikonversi otomatis.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent dan gptme berbasis LiteLLM dan terhubung langsung — tapi jika Anda mempertahankan proxy LiteLLM):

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

Sudah membuat PleumRouter bekerja dengan tool yang tidak tercantum di sini? PR disambut — tambahkan bagian dengan cuplikan config yang **sudah diuji** (base URL, key env, format model ID, dan gotcha apa pun).

## License

[MIT](LICENSE)
