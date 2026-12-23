<div align="center">

# PleumRouter nasıl kullanılır

**350+ AI modeli için tek bir API anahtarı — OpenAI uyumlu, KRW olarak faturalandırılır.**

[Web sitesi](https://router.pleum.ai) · [Dokümanlar](https://router.pleum.ai/docs) · [Modeller](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter, Kore pazarı için üretilmiş bir AI ağ geçididir: tek bir anahtar (`plm_…`), tek bir base URL, 350+ model — GPT, Claude, Gemini, DeepSeek, Qwen, Solar ve dahası. **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** ve **Google Gemini** protokollerini konuşur, böylece neredeyse her kodlama aracısı, IDE eklentisi ve SDK küçük bir config değişikliğiyle bağlanır. Metin, embeddings, görüntü, konuşma, müzik, video ve 3D aynı anahtardan geçer.

**Neden PleumRouter?** Her sağlayıcı için yabancı kredi kartı ve USD faturalarıyla uğraşmak yerine **KRW kredisini bir kez** doldurursunuz ve her model aynı bakiyeden çeker. Model fiyatlarına ek kâr payı eklenmez ve aylık ücret yoktur; yükleme yaparken platform ücreti uygulanır. Kore vergi faturaları (세금계산서) işletme doğrulamasından sonra talep üzerine düzenlenir ve PII maskeleme API anahtarı bazında açılabilir.

Bu repo, [resmi cookbook](https://router.pleum.ai/docs/cookbook) ile uyumlu entegrasyon tariflerini toplar. Dokümanlar ve canlı model kataloğuyla son kontrol: 2026-12-22.

> ⚠️ API sunucusu `apirouter.pleum.ai` adresidir. Bir aracı eski `router.pleum.ai/v1` base URL'siyle ayarladıysanız değiştirin.

## Başlarken

1. [Kayıt olun](https://router.pleum.ai/signup) → Panel → **API Keys** → bir anahtar çıkarın (`plm_` ile başlar).
2. Aracınızı base URL'ye yönlendirin:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Bazı araçlar bunun yerine OPENAI_BASE_URL okur — değer aynı, ikisini de ayarlayın.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Duman testi:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Güncel ücretler ve kayıt bonusları [fiyatlandırma sayfasında](https://router.pleum.ai/docs/pricing) yer alır.

## Entegrasyonlar

| Kategori | Araçlar |
|---|---|
| [⚡ Tek komut başlatıcı](#cli) | `pleum` CLI |
| [🤖 Terminal kodlama aracıları](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI aracıları](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK'ler](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Çok modlu API](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 Geri kalan her şey](#more) | OpenRouter tarzı ID'ler, LiteLLM proxy, 15+ ek araç |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

Resmi CLI, favori aracınızı PleumRouter'a bağlı halde başlatır.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # tarayıcıyla giriş (SSH/CI: pleum login --device)
pleum claude                      # ayrıca: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminalde sohbet REPL'i
pleum models                      # list all models with pricing
```

Otomatik başlatma için desteklenen: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch`, ayarlarını yalnızca o çalıştırmaya uygular. Tek istisna Antigravity'dir (`agy`): `settings.json` dosyası çalışma sırasında değiştirilir ve çıkışta geri yüklenir.

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (Anthropic uyumlu)

Claude Code ve Claude Agent SDK araçları, Anthropic uyumlu `/v1/messages` uç noktası üzerinden bağlanır.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # açıkça boş olmalı

claude --model claude-sonnet-5
```

Daha önce Claude Code'da oturum açtıysanız bir kez `/logout` çalıştırın, yeniden başlatın ve base URL'yi `/status` ile kontrol edin.

> ⚠️ `ANTHROPIC_BASE_URL`'ye `/v1` koymayın — `/v1/v1/messages` olur ve başarısız olur. Araç çağrıları ve akış uçtan uca çalışır, OpenAI uyumlu modellere yönlendirildiğinde bile.

### Codex CLI (Responses API)

Codex, OpenAI Responses API (`/v1/responses`) ile bağlanır; Chat Completions yolu Şubat 2026'da Codex'ten kaldırıldı.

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

# Yalnızca Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

İkisi de Google'ın yerel `/v1beta` biçimini kullanır, bu yüzden base URL `/v1beta` olmadan kök adrestir.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ `~/.gemini/antigravity-cli/settings.json` dosyası `"modelProvider": "gemini"` içermedikçe Antigravity anahtarı yok sayar. `pleum agy` bunu sizin için halleder.

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Sağlayıcı olarak **OpenAI Compatible** (veya **Custom OpenAI**) seçin ve şunu yapıştırın:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Her zaman **OpenAI Compatible yuvasını** kullanın — özel OpenRouter girişi openrouter.ai'ye sabit kodlanmıştır ve başarısız olur. **Cursor**, base URL'de `/v1` ve boş olmayan bir anahtar alanı gerektirir. **Kilo Code**: model listesi boş kalırsa model ID'sini elle girin.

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

`model: AUTODETECT` ile Continue model listesini otomatik olarak çeker.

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

Alan adları Zed sürümüne göre değişebilir — Zed dokümanlarına bakın.

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex` çalıştırın. Bu komut `~/.codex/config.toml` dosyasına özel bir anahtar ve PleumRouter sağlayıcısını yazar; ardından siz `pleum unwire codex` çalıştırana kadar Codex kullanımı PleumRouter kredinizden faturalandırılır.

**Claude Desktop**: Geliştirici modunu açın (Help → Troubleshooting → Enable Developer Mode), Developer → Configure Third-Party Inference bölümünü açın ve şunları girin:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Tam kılavuzlar: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # kök adres, /v1 yok — SDK /v1/messages ekler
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

Bu uç noktalar aynı anahtarı kullanır. OpenAI'da karşılığı olan yerlerde yollar onu izler, ancak kabul edilen parametreler modele bağlıdır — [API referansına](https://router.pleum.ai/docs/api) bakın. Her modalite için başka modeller bulmak üzere [`GET /v1/models`](https://router.pleum.ai/models) kullanın.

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
| `POST /v1/images/generations` · `POST /v1/images/edits` | Görüntü oluşturma · düzenleme |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asenkron müzik |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asenkron 3D |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

Burada listelenmeyen çoğu araç aynı şekilde çalışır — OpenAI uyumlu base URL'yi ayarlayın:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ve dahası.

Anthropic uyumlu `/v1/messages` üzerinden: **claude-code-router** da `ANTHROPIC_BASE_URL` ile bağlanır.

**Model ID'leri**: `GET /v1/models`'de veya [modeller sayfasında](https://router.pleum.ai/models) bulun. Continue listeyi otomatik çeker; OpenCode ve bazı diğer araçlarda modellerin config dosyasına yazılması gerekir. OpenRouter formatındaki ID'ler (`openai/gpt-5.5`) otomatik dönüştürülür.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent ve gptme LiteLLM tabanlıdır ve doğrudan bağlanır — ama bir LiteLLM proxy tutarsanız):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions eklemeyin
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

PleumRouter'ı burada listelenmemiş bir araçla çalıştırdınız mı? PR'lar memnuniyetle karşılanır — **test edilmiş** bir config parçasıyla bir bölüm ekleyin (base URL, anahtar env'i, model ID formatı ve varsa gotcha'lar).

## License

[MIT](LICENSE)
