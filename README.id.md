<div align="center">

# Cara menggunakan PleumRouter

**Satu kunci API untuk 350+ model AI — kompatibel dengan OpenAI, ditagih dalam KRW.**

[Website](https://router.pleum.ai) · [Dokumen](https://router.pleum.ai/docs) · [Model](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter adalah gateway AI yang dibuat untuk pasar Korea: satu kunci (`plm_…`), satu base URL, 350+ model — GPT, Claude, Gemini, DeepSeek, Qwen, Solar, dan lainnya. Ia mendukung **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, dan **Google Gemini**, sehingga hampir semua agen coding, plugin IDE, dan SDK dapat terhubung dengan sedikit perubahan konfigurasi. Teks, embedding, gambar, suara, musik, video, dan 3D semuanya berjalan lewat kunci yang sama.

**Mengapa PleumRouter?** Alih-alih mengurus kartu kredit luar negeri dan tagihan USD per penyedia, Anda cukup **mengisi kredit KRW sekali** dan semua model mengambil dari saldo yang sama. Tidak ada markup pada harga model dan tidak ada biaya bulanan; biaya platform dikenakan saat Anda mengisi saldo. Faktur pajak Korea (세금계산서) diterbitkan atas permintaan setelah verifikasi bisnis, dan penyamaran PII dapat diaktifkan per kunci API.

Repo ini mengumpulkan resep integrasi yang mengikuti [cookbook resmi](https://router.pleum.ai/docs/cookbook). Terakhir dicocokkan dengan dokumentasi dan katalog model yang aktif: 2026-12-22.

> ⚠️ Host API adalah `apirouter.pleum.ai`. Jika Anda menyiapkan alat dengan base URL lama `router.pleum.ai/v1`, ubahlah.

## Memulai

1. [Daftar](https://router.pleum.ai/signup) → Dashboard → **API Keys** → terbitkan key (diawali `plm_`).
2. Arahkan tool Anda ke base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Sebagian alat membaca OPENAI_BASE_URL — nilainya sama, atur keduanya.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Uji coba:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Biaya dan bonus pendaftaran saat ini ada di [halaman harga](https://router.pleum.ai/docs/pricing).

## Integrasi

| Kategori | Tools |
|---|---|
| [⚡ Peluncur satu perintah](#cli) | `pleum` CLI |
| [🤖 Agen coding terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agen IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API multimodal](#multimodal) | Gambar, TTS, STT, Video, Embedding |
| [🔌 Lainnya](#more) | ID gaya OpenRouter, proxy LiteLLM, 15+ agen lainnya |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

CLI resmi meluncurkan agen favorit Anda yang sudah tersambung ke PleumRouter.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # login lewat browser (SSH/CI: pleum login --device)
pleum claude                      # juga: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL chat di terminal
pleum models                      # list all models with pricing
```

Didukung untuk peluncuran otomatis: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` menerapkan pengaturannya hanya untuk sekali jalan itu. Satu-satunya pengecualian adalah Antigravity (`agy`): `settings.json`-nya diubah selama berjalan dan dipulihkan saat keluar.

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (kompatibel-Anthropic)

Claude Code dan Claude Agent SDK tools terhubung melalui endpoint `/v1/messages` yang kompatibel-Anthropic.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # harus dikosongkan secara eksplisit

claude --model claude-sonnet-5
```

Jika sebelumnya Anda sudah masuk ke Claude Code, jalankan `/logout` sekali, mulai ulang, dan periksa base URL dengan `/status`.

> ⚠️ Jangan menempatkan `/v1` di `ANTHROPIC_BASE_URL` — akan menjadi `/v1/v1/messages` dan gagal. Tool calls dan streaming berfungsi ujung-ke-ujung, bahkan saat di-route ke model kompatibel-OpenAI.

### Codex CLI (Responses API)

Codex terhubung melalui OpenAI Responses API (`/v1/responses`); jalur Chat Completions dihapus dari Codex pada Februari 2026.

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

# hanya untuk Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Keduanya memakai format `/v1beta` asli Google, jadi base URL-nya adalah root tanpa `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity mengabaikan kunci kecuali `~/.gemini/antigravity-cli/settings.json` memuat `"modelProvider": "gemini"`. `pleum agy` menanganinya untuk Anda.

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Pilih **OpenAI Compatible** (atau **Custom OpenAI**) sebagai provider dan tempel:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Selalu gunakan **slot OpenAI Compatible** — entri khusus OpenRouter di-hardcode ke openrouter.ai dan akan gagal. **Cursor** mewajibkan `/v1` pada base URL dan kolom kunci yang tidak kosong. **Kilo Code**: jika daftar model tetap kosong, masukkan ID model secara manual.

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

Dengan `model: AUTODETECT` Continue menarik daftar model secara otomatis.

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

Nama field bisa berbeda per versi Zed — periksa dokumen Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: jalankan `pleum wire codex`. Perintah ini menulis kunci khusus dan penyedia PleumRouter ke `~/.codex/config.toml`, lalu pemakaian Codex ditagihkan ke kredit PleumRouter Anda sampai Anda menjalankan `pleum unwire codex`.

**Claude Desktop**: aktifkan Developer Mode (Help → Troubleshooting → Enable Developer Mode), buka Developer → Configure Third-Party Inference, lalu masukkan:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Panduan lengkap: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # root, tanpa /v1 — SDK menambahkan /v1/messages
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

Endpoint ini memakai kunci yang sama. Path mengikuti OpenAI jika ada padanannya, tetapi parameter yang diterima bergantung pada model — lihat [referensi API](https://router.pleum.ai/docs/api). Untuk menemukan model lain per modalitas, gunakan [`GET /v1/models`](https://router.pleum.ai/models).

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
| `POST /v1/images/generations` · `POST /v1/images/edits` | Pembuatan · penyuntingan gambar |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Musik asinkron |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D asinkron |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

Sebagian besar agent yang tidak tercantum di sini bekerja dengan cara yang sama — setel base URL kompatibel-OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** dan lainnya.

Melalui `/v1/messages` yang kompatibel-Anthropic: **claude-code-router** juga terhubung dengan `ANTHROPIC_BASE_URL`.

**ID model**: temukan di `GET /v1/models` atau di [halaman model](https://router.pleum.ai/models). Continue mengambil daftarnya secara otomatis; OpenCode dan beberapa lainnya memerlukan model ditulis di file konfigurasinya. ID format OpenRouter (`openai/gpt-5.5`) dikonversi otomatis.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent dan gptme berbasis LiteLLM dan terhubung langsung — tapi jika Anda mempertahankan proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # JANGAN tambahkan /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

Sudah membuat PleumRouter bekerja dengan tool yang tidak tercantum di sini? PR disambut — tambahkan bagian dengan cuplikan config yang **sudah diuji** (base URL, key env, format model ID, dan gotcha apa pun).

## License

[MIT](LICENSE)
