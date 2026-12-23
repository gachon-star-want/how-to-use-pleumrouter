<div align="center">

# Cara menggunakan PleumRouter

**Satu kunci API untuk 350+ model AI — serasi OpenAI, dibil dalam KRW.**

[Laman sesawang](https://router.pleum.ai) · [Dokumen](https://router.pleum.ai/docs) · [Model](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter ialah gateway AI yang dibina untuk pasaran Korea: satu kunci (`plm_…`), satu base URL, 350+ model — GPT, Claude, Gemini, DeepSeek, Qwen, Solar dan banyak lagi. Ia menyokong **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** dan **Google Gemini**, jadi hampir semua ejen pengekodan, plugin IDE dan SDK boleh disambungkan dengan sedikit perubahan konfigurasi. Teks, embedding, imej, pertuturan, muzik, video dan 3D semuanya melalui kunci yang sama.

**Mengapa PleumRouter?** Daripada menguruskan kad kredit luar negara dan invois USD bagi setiap penyedia, anda **menambah nilai kredit KRW sekali** dan setiap model menolak daripada baki yang sama. Tiada tokokan pada harga model dan tiada yuran bulanan; yuran platform dikenakan apabila anda menambah nilai. Invois cukai Korea (세금계산서) dikeluarkan atas permintaan selepas pengesahan perniagaan, dan penyamaran PII boleh dihidupkan bagi setiap kunci API.

Repo ini mengumpulkan resipi integrasi yang mengikut [cookbook rasmi](https://router.pleum.ai/docs/cookbook). Kali terakhir disemak dengan dokumentasi dan katalog model semasa: 2026-12-22.

> ⚠️ Hos API ialah `apirouter.pleum.ai`. Jika anda pernah menyediakan alat dengan base URL lama `router.pleum.ai/v1`, tukarkannya.

## Bermula

1. [Daftar](https://router.pleum.ai/signup) → Papan pemuka → **API Keys** → keluarkan kekunci (bermula `plm_`).
2. Halakan alat anda ke base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Sesetengah alat membaca OPENAI_BASE_URL — nilai yang sama, tetapkan kedua-duanya.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Uji asap:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Yuran semasa dan bonus pendaftaran ada di [halaman harga](https://router.pleum.ai/docs/pricing).

## Integrasi

| Kategori | Alat |
|---|---|
| [⚡ Pelancar satu arahan](#cli) | `pleum` CLI |
| [🤖 Ejen pengekodan terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Ejen IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API multimodal](#multimodal) | Imej, TTS, STT, Video, Embedding |
| [🔌 Selebihnya](#more) | ID gaya OpenRouter, proksi LiteLLM, 15+ ejen lagi |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

CLI rasmi melancarkan ejen kegemaran anda yang sudah disambungkan ke PleumRouter.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # log masuk melalui pelayar (SSH/CI: pleum login --device)
pleum claude                      # juga: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL sembang di terminal
pleum models                      # list all models with pricing
```

Disokong untuk pelancaran automatik: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` menggunakan tetapannya untuk larian itu sahaja. Satu-satunya pengecualian ialah Antigravity (`agy`): `settings.json`-nya diubah semasa larian dan dipulihkan apabila keluar.

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (serasi-Anthropic)

Claude Code dan alat Claude Agent SDK disambung menerusi endpoint `/v1/messages` yang serasi-Anthropic.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # mesti dikosongkan secara jelas

claude --model claude-sonnet-5
```

Jika anda pernah log masuk ke Claude Code sebelum ini, jalankan `/logout` sekali, mulakan semula, dan semak base URL dengan `/status`.

> ⚠️ Jangan letak `/v1` dalam `ANTHROPIC_BASE_URL` — ia menjadi `/v1/v1/messages` dan gagal. Panggilan alat dan penstriman berfungsi hujung-ke-hujung, walaupun apabila dihala ke model serasi-OpenAI.

### Codex CLI (Responses API)

Codex disambung menerusi OpenAI Responses API (`/v1/responses`); laluan Chat Completions dialih keluar daripada Codex pada Februari 2026.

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

# untuk Goose sahaja
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Kedua-duanya menggunakan format `/v1beta` asli Google, jadi base URL ialah root tanpa `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity mengabaikan kunci melainkan `~/.gemini/antigravity-cli/settings.json` mengandungi `"modelProvider": "gemini"`. `pleum agy` menguruskannya untuk anda.

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Pilih **OpenAI Compatible** (atau **Custom OpenAI**) sebagai penyedia dan tampal:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Sentiasa gunakan **slot OpenAI Compatible** — entri khas OpenRouter dikodkan tetap ke openrouter.ai dan akan gagal. **Cursor** memerlukan `/v1` dalam base URL dan medan kunci yang tidak kosong. **Kilo Code**: jika senarai model kekal kosong, masukkan ID model secara manual.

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

Dengan `model: AUTODETECT` Continue menarik senarai model secara automatik.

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

Nama medan boleh berbeza mengikut versi Zed — semak dokumen Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: jalankan `pleum wire codex`. Ia menulis kunci khas dan penyedia PleumRouter ke dalam `~/.codex/config.toml`, dan penggunaan Codex kemudiannya dibil kepada kredit PleumRouter anda sehingga anda menjalankan `pleum unwire codex`.

**Claude Desktop**: hidupkan Developer Mode (Help → Troubleshooting → Enable Developer Mode), buka Developer → Configure Third-Party Inference, dan masukkan:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Panduan penuh: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # root, tanpa /v1 — SDK menambah /v1/messages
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

Endpoint ini menggunakan kunci yang sama. Laluan mengikut OpenAI jika wujud padanannya, tetapi parameter yang diterima bergantung pada model — lihat [rujukan API](https://router.pleum.ai/docs/api). Untuk mencari model lain bagi setiap modaliti, gunakan [`GET /v1/models`](https://router.pleum.ai/models).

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
| `POST /v1/images/generations` · `POST /v1/images/edits` | Penjanaan · penyuntingan imej |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Muzik tak segerak |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D tak segerak |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

Kebanyakan ejen yang tidak disenaraikan di sini berfungsi dengan cara yang sama — tetapkan base URL serasi-OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** dan lain-lain.

Menerusi `/v1/messages` yang serasi-Anthropic: **claude-code-router** juga bersambung dengan `ANTHROPIC_BASE_URL`.

**ID model**: cari di `GET /v1/models` atau di [halaman model](https://router.pleum.ai/models). Continue mengambil senarai secara automatik; OpenCode dan beberapa yang lain memerlukan model ditulis dalam fail konfigurasinya. ID format OpenRouter (`openai/gpt-5.5`) ditukar secara automatik.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent dan gptme berasaskan LiteLLM dan bersambung terus — tetapi jika anda mengekalkan proksi LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # JANGAN tambah /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

Berjaya menjalankan PleumRouter dengan alat yang tidak disenaraikan di sini? Dialu-alukan PR — tambah bahagian dengan potongan config yang **telah diuji** (base URL, kekunci env, format model ID, dan sebarang gotcha).

## License

[MIT](LICENSE)
