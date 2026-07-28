<div align="center">

# Cara menggunakan PleumRouter

**Satu kekunci API untuk 480+ model AI — serasi OpenAI, dibil dalam KRW.**

[Laman sesawang](https://pleum.ai) · [Dokumen](https://pleum.ai/docs) · [Model](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter ialah gateway AI yang dibina untuk pasaran Korea: satu kekunci (`plm_…`), satu base URL, 480+ model daripada 65 penyedia — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE dan lain-lain. Ia bertutur **OpenAI Chat Completions**, **Anthropic Messages**, dan **OpenAI Responses**, jadi hampir setiap ejen pengekodan, plugin IDE dan SDK disambung dengan menukar satu baris config. Teks, embeddings, imej, suara dan video semuanya berjalan menerusi kekunci yang sama.

**Kenapa PleumRouter?** Daripada bersusah payah mengurus kad kredit asing dan invois USD bagi setiap penyedia, anda cuma perlu tambah nilai **kredit KRW sekali** dan setiap model — OpenAI, Anthropic, Google dan 62 yang lain — diambil daripada baki yang sama, dengan invois cukai Korea (세금계산서) tersedia. Daftar dan anda mendapat **kredit percuma ₩1,000**; tambah nilai pertama anda membuka **bonus ₩5,000**. Pematuhan PIPA (undang-undang privasi Korea) dibina ke dalam sistem.

Repo ini mengumpul **resipi integrasi yang disahkan**. Setiap potongan di bawah diuji terhadap gateway langsung.

## Bermula

1. [Daftar](https://pleum.ai/signup) → Papan pemuka → **API Keys** → keluarkan kekunci (bermula `plm_`).
2. Halakan alat anda ke base URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Some agents (OpenCode, Crush) read PLEUM_API_KEY — same key, set both.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Uji asap:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Anda mendapat kredit percuma ₩1,000 semasa mendaftar dan bonus ₩5,000 pada tambah nilai pertama.

## Integrasi

| Kategori | Alat |
|---|---|
| [⚡ Pelancar satu arahan](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 Ejen pengekodan terminal](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 Ejen IDE / GUI](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodal API](#-multimodal--image--audio--video) | Images, TTS, STT, Video, Embeddings |
| [🔌 Lain-lain](#-more-agents) | OpenRouter-style IDs, LiteLLM proxy, 15+ ejen lagi |

---

## ⚡ pleum CLI — the fast path

CLI rasmi melancarkan ejen kegemaran anda yang sudah disambung ke PleumRouter. Tanpa menyentuh fail config.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # browser login, key auto-issued & saved
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminal chat REPL
pleum models                      # list all models with pricing
```

Disokong untuk auto-launch: `claude` · `aider` · `codex` · `goose` · `openhands` (serta potongan config untuk `opencode` · `crush`). Config alat sedia ada anda tidak pernah diubah suai.

---

## 🤖 Terminal / CLI agents

### Claude Code (serasi-Anthropic)

Claude Code dan alat Claude Agent SDK disambung menerusi endpoint `/v1/messages` yang serasi-Anthropic.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# The official CLI prefers ANTHROPIC_API_KEY; set both to be safe.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ Jangan letak `/v1` dalam `ANTHROPIC_BASE_URL` — ia menjadi `/v1/v1/messages` dan gagal. Panggilan alat dan penstriman berfungsi hujung-ke-hujung, walaupun apabila dihala ke model serasi-OpenAI.

### Codex CLI (Responses API)

Codex disambung menerusi OpenAI Responses API (`/v1/responses`); laluan Chat Completions dialih keluar daripada Codex pada Februari 2026.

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

Gemini CLI hulu mempunyai sokongan lemah untuk endpoint serasi-OpenAI luaran; anda mungkin memerlukan pembungkus atau cabang serasi-OpenAI.

---

## 🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Pilih **OpenAI Compatible** (atau **Custom OpenAI**) sebagai penyedia dan tampal:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Sentiasa gunakan **slot OpenAI Compatible** — entri OpenRouter khusus di-hardcode ke openrouter.ai dan akan gagal. **Cursor** memerlukan `/v1` dalam base URL dan medan kekunci yang tidak kosong. **Kilo Code** mempunyai isu diketahui (#681) di mana base URL tersuai tidak dihantar ke penyenaraian model — masukkan model ID secara manual.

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

Dengan `model: AUTODETECT` Continue menarik senarai model secara automatik.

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

Nama medan boleh berbeza mengikut versi Zed — semak dokumen Zed.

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

Semua modaliti ialah endpoint HTTP serasi-OpenAI pada kekunci yang sama. Pilih model yang menyokong modaliti tersebut daripada [`GET /v1/models`](https://pleum.ai/models).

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

Kebanyakan ejen yang tidak disenaraikan di sini berfungsi dengan cara yang sama — tetapkan base URL serasi-OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** dan lain-lain.

Menerusi `/v1/messages` yang serasi-Anthropic: **claude-code-router** juga bersambung dengan `ANTHROPIC_BASE_URL`.

**Model IDs**: cari di `GET /v1/models` atau di [halaman model](https://pleum.ai/models). Cline, Continue, OpenCode dan lain-lain mengambil senarai secara automatik. ID format-OpenRouter (`openai/gpt-4.1`) ditukar secara automatik.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent dan gptme berasaskan LiteLLM dan bersambung terus — tetapi jika anda mengekalkan proksi LiteLLM):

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

Berjaya menjalankan PleumRouter dengan alat yang tidak disenaraikan di sini? Dialu-alukan PR — tambah bahagian dengan potongan config yang **telah diuji** (base URL, kekunci env, format model ID, dan sebarang gotcha).

## License

[MIT](LICENSE)
