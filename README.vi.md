<div align="center">

# Hướng dẫn sử dụng PleumRouter

**Một khóa API cho hơn 350 mô hình AI — tương thích OpenAI, tính phí bằng KRW.**

[Website](https://router.pleum.ai) · [Tài liệu](https://router.pleum.ai/docs) · [Mô hình](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter là cổng AI được xây dựng cho thị trường Hàn Quốc: một khóa (`plm_…`), một base URL, hơn 350 mô hình — GPT, Claude, Gemini, DeepSeek, Qwen, Solar và nhiều hơn nữa. Nó hỗ trợ **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** và **Google Gemini**, nên hầu hết các tác nhân lập trình, plugin IDE và SDK đều kết nối được chỉ với một thay đổi cấu hình nhỏ. Văn bản, embedding, hình ảnh, giọng nói, âm nhạc, video và 3D đều chạy qua cùng một khóa.

**Vì sao chọn PleumRouter?** Thay vì phải xoay xở với thẻ tín dụng nước ngoài và hóa đơn USD cho từng nhà cung cấp, bạn **nạp tín dụng KRW một lần** và mọi mô hình đều trừ vào cùng một số dư. Không cộng thêm vào giá mô hình và không có phí hằng tháng; phí nền tảng được áp dụng khi bạn nạp tiền. Hóa đơn thuế Hàn Quốc (세금계산서) được xuất theo yêu cầu sau khi xác minh doanh nghiệp, và có thể bật che PII theo từng khóa API.

Kho này tập hợp các công thức tích hợp theo [cookbook chính thức](https://router.pleum.ai/docs/cookbook). Lần đối chiếu gần nhất với tài liệu và danh mục mô hình đang hoạt động: 2026-12-22.

> ⚠️ Máy chủ API là `apirouter.pleum.ai`. Nếu bạn đã thiết lập công cụ bằng base URL cũ `router.pleum.ai/v1`, hãy đổi lại.

## Bắt đầu

1. [Đăng ký](https://router.pleum.ai/signup) → Dashboard → **API Keys** → cấp một key (bắt đầu bằng `plm_`).
2. Trỏ base URL của công cụ tới:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Một số công cụ đọc OPENAI_BASE_URL thay thế — cùng giá trị, hãy đặt cả hai.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Thử nhanh:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Mức phí hiện tại và thưởng đăng ký có trên [trang giá](https://router.pleum.ai/docs/pricing).

## Tích hợp

| Danh mục | Công cụ |
|---|---|
| [⚡ Trình khởi chạy một lệnh](#cli) | `pleum` CLI |
| [🤖 Tác nhân lập trình trên terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Tác nhân IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API đa phương thức](#multimodal) | Hình ảnh, TTS, STT, Video, Embedding |
| [🔌 Mọi thứ khác](#more) | ID kiểu OpenRouter, LiteLLM proxy, hơn 15 tác nhân khác |

---

## <a id="cli"></a>⚡ pleum CLI — đường nhanh nhất

CLI chính thức khởi chạy tác nhân yêu thích của bạn đã được kết nối sẵn với PleumRouter.

```bash
npm install -g pleumrouter        # hoặc: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # đăng nhập bằng trình duyệt (SSH/CI: pleum login --device)
pleum claude                      # ngoài ra: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL trò chuyện trên terminal
pleum models                      # liệt kê mọi mô hình kèm giá
```

Hỗ trợ tự khởi chạy: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` chỉ áp dụng thiết lập cho lần chạy đó. Ngoại lệ duy nhất là Antigravity (`agy`): tệp `settings.json` của nó bị thay đổi trong khi chạy và được khôi phục khi thoát.

---

## <a id="terminal"></a>🤖 Terminal / CLI agent

### Claude Code (tương thích Anthropic)

Claude Code và công cụ Claude Agent SDK kết nối qua endpoint tương thích Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL là ROOT (không có /v1) — CLI tự nối thêm /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # phải để trống một cách tường minh

claude --model claude-sonnet-5
```

Nếu trước đó bạn đã đăng nhập Claude Code, hãy chạy `/logout` một lần, khởi động lại và kiểm tra base URL bằng `/status`.

> ⚠️ Đừng đặt `/v1` vào `ANTHROPIC_BASE_URL` — đường dẫn sẽ thành `/v1/v1/messages` và thất bại. Tool call và streaming hoạt động đầu-cuối, kể cả khi được route tới mô hình tương thích OpenAI.

### Codex CLI (Responses API)

Codex kết nối qua OpenAI Responses API (`/v1/responses`); đường Chat Completions đã bị loại khỏi Codex vào tháng 2 năm 2026.

```toml
# ~/.codex/config.toml
# model / model_provider là khóa ở document-root (phải nằm trên [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex nối thêm /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex chỉ hỗ trợ Responses API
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
// opencode.json   (hoặc: /connect → Other)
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

# chỉ dành cho Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: thêm tiền tố openai/ trước id mô hình
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Cả hai dùng định dạng `/v1beta` gốc của Google, nên base URL là địa chỉ gốc không có `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity bỏ qua khóa trừ khi `~/.gemini/antigravity-cli/settings.json` chứa `"modelProvider": "gemini"`. `pleum agy` xử lý việc này giúp bạn.

---

## <a id="ide"></a>🖥 Agent IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Chọn **OpenAI Compatible** (hoặc **Custom OpenAI**) làm provider và dán vào:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Luôn dùng **ô OpenAI Compatible** — mục OpenRouter riêng được mã hóa cứng tới openrouter.ai và sẽ lỗi. **Cursor** yêu cầu base URL có `/v1` và ô khóa không được để trống. **Kilo Code**: nếu danh sách mô hình vẫn trống, hãy nhập ID mô hình thủ công.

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

Khi đặt `model: AUTODETECT`, Continue tự kéo danh sách mô hình.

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

Tên trường có thể thay đổi theo phiên bản Zed — hãy xem tài liệu Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: chạy `pleum wire codex`. Lệnh này ghi một khóa riêng và nhà cung cấp PleumRouter vào `~/.codex/config.toml`, và từ đó việc sử dụng Codex được tính vào tín dụng PleumRouter của bạn cho đến khi bạn chạy `pleum unwire codex`.

**Claude Desktop**: bật Developer Mode (Help → Troubleshooting → Enable Developer Mode), mở Developer → Configure Third-Party Inference, rồi nhập:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Hướng dẫn đầy đủ: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # địa chỉ gốc, không có /v1 — SDK tự thêm /v1/messages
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

## <a id="multimodal"></a>🎨 Đa phương thức — hình ảnh · âm thanh · video

Các endpoint này dùng cùng một khóa. Đường dẫn theo OpenAI nếu có tương ứng, nhưng tham số được chấp nhận tùy thuộc vào mô hình — xem [tài liệu tham chiếu API](https://router.pleum.ai/docs/api). Để tìm các mô hình khác cho từng phương thức, hãy dùng [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Tạo hình ảnh
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Text-to-speech (trả về byte âm thanh; chi phí nằm ở header X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Speech-to-text (tải lên multipart)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Tạo video là bất đồng bộ: POST trả về job_id, rồi poll GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Bề mặt API

| Endpoint | Giao thức |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tool, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Tạo · chỉnh sửa hình ảnh |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Âm nhạc bất đồng bộ |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Video bất đồng bộ |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D bất đồng bộ |
| `GET /v1/models` | Catalog mô hình (công khai) |
| `GET /v1/credits` | Số dư |

---

## <a id="more"></a>🔌 Thêm agent

Đa số agent không nằm trong danh sách này đều hoạt động y hệt — chỉ cần đặt base URL tương thích OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** và hơn thế.

Qua `/v1/messages` tương thích Anthropic: **claude-code-router** cũng kết nối được bằng `ANTHROPIC_BASE_URL`.

**ID mô hình**: tra tại `GET /v1/models` hoặc trên [trang mô hình](https://router.pleum.ai/models). Continue tự động lấy danh sách; OpenCode và một số công cụ khác cần ghi mô hình trong tệp cấu hình. ID định dạng OpenRouter (`openai/gpt-5.5`) được chuyển đổi tự động.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent và gptme dựa trên LiteLLM nên kết nối trực tiếp — nhưng nếu bạn vẫn giữ proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # tiền tố openai/ → route tương thích OpenAI
      api_base: https://apirouter.pleum.ai/v1        # KHÔNG thêm /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Đóng góp

Bạn đã chạy PleumRouter thành công với một công cụ chưa có ở đây? Rất hoan nghênh PR — hãy thêm một mục kèm đoạn config **đã thử nghiệm** (base URL, biến môi trường key, định dạng ID mô hình, và mọi gotcha).

## Giấy phép

[MIT](LICENSE)
