<div align="center">

# Hướng dẫn sử dụng PleumRouter

**Một API key cho 480+ mô hình AI — tương thích OpenAI, tính phí bằng KRW (won Hàn).**

[Website](https://pleum.ai) · [Tài liệu](https://pleum.ai/docs) · [Mô hình](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter là AI gateway được xây cho thị trường Hàn Quốc: một key (`plm_…`), một base URL, 480+ mô hình từ 65 nhà cung cấp — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE và hơn thế nữa. Nó hỗ trợ cả ba giao thức **OpenAI Chat Completions**, **Anthropic Messages** và **OpenAI Responses**, nên gần như mọi coding agent, plugin IDE và SDK đều kết nối chỉ bằng một dòng đổi config. Văn bản, embedding, hình ảnh, giọng nói và video đều chạy chung một key.

**Vì sao chọn PleumRouter?** Thay vì xoay xở thẻ tín dụng nước ngoài và hóa đơn USD cho từng nhà cung cấp, bạn chỉ cần nạp **số dư KRW một lần** — mọi mô hình từ OpenAI, Anthropic, Google và 62 nhà cung cấp khác đều trừ từ cùng số dư đó, kèm khả năng xuất hóa đơn thuế Hàn Quốc (세금계산서, hóa đơn thuế giá trị gia tăng kiểu Hàn). Đăng ký ngay được **₩1,000 tín dụng miễn phí**; lần nạp đầu tiên mở khóa thêm **₩5,000 thưởng**. Tuân thủ PIPA (luật bảo vệ dữ liệu cá nhân của Hàn Quốc) được tích hợp sẵn.

Repo này tổng hợp các **công thức tích hợp đã được kiểm chứng**. Mọi đoạn code bên dưới đều đã được thử nghiệm trên gateway thực tế.

## Bắt đầu

1. [Đăng ký](https://pleum.ai/signup) → Dashboard → **API Keys** → cấp một key (bắt đầu bằng `plm_`).
2. Trỏ base URL của công cụ tới:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Một số agent (OpenCode, Crush) đọc PLEUM_API_KEY — cùng một key, hãy set cả hai.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Thử nhanh:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Bạn nhận ₩1,000 tín dụng miễn phí khi đăng ký và ₩5,000 thưởng ở lần nạp đầu tiên.

## Tích hợp

| Danh mục | Công cụ |
|---|---|
| [⚡ Trình khởi chạy một lệnh](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 Coding agent terminal](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 Agent IDE / GUI](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 API đa phương thức](#-multimodal--image--audio--video) | Hình ảnh, TTS, STT, Video, Embedding |
| [🔌 Tất cả phần còn lại](#-more-agents) | ID kiểu OpenRouter, proxy LiteLLM, 15+ agent nữa |

---

## ⚡ pleum CLI — đường nhanh nhất

CLI chính thức khởi động agent yêu thích của bạn đã được nối sẵn với PleumRouter. Không đụng tới file config nào.

```bash
npm install -g pleumrouter        # hoặc: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # đăng nhập qua trình duyệt, key tự cấp & lưu
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # REPL chat trong terminal
pleum models                      # liệt kê mọi mô hình kèm giá
```

Hỗ trợ tự khởi động: `claude` · `aider` · `codex` · `goose` · `openhands` (cộng đoạn config cho `opencode` · `crush`). Các config công cụ sẵn có của bạn không bao giờ bị sửa.

---

## 🤖 Terminal / CLI agent

### Claude Code (tương thích Anthropic)

Claude Code và công cụ Claude Agent SDK kết nối qua endpoint tương thích Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL là ROOT (không có /v1) — CLI tự nối thêm /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# CLI chính thức ưu tiên ANTHROPIC_API_KEY; set cả hai cho an toàn.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ Đừng đặt `/v1` vào `ANTHROPIC_BASE_URL` — đường dẫn sẽ thành `/v1/v1/messages` và thất bại. Tool call và streaming hoạt động đầu-cuối, kể cả khi được route tới mô hình tương thích OpenAI.

### Codex CLI (Responses API)

Codex kết nối qua OpenAI Responses API (`/v1/responses`); đường Chat Completions đã bị loại khỏi Codex vào tháng 2 năm 2026.

```toml
# ~/.codex/config.toml
# model / model_provider là khóa ở document-root (phải nằm trên [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex nối thêm /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex chỉ hỗ trợ Responses API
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
// opencode.json   (hoặc: /connect → Other)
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

# Goose / OpenHands: thêm tiền tố openai/ trước id mô hình
#   model = openai/gpt-4.1
```

### Gemini CLI

Bản Gemini CLI upstream hỗ trợ yếu cho endpoint tương thích OpenAI bên ngoài; bạn có thể cần một wrapper hoặc fork tương thích OpenAI.

---

## 🖥 Agent IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Chọn **OpenAI Compatible** (hoặc **Custom OpenAI**) làm provider và dán vào:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Luôn dùng **ô OpenAI Compatible** — mục OpenRouter riêng biệt bị hard-code tới openrouter.ai nên sẽ lỗi. **Cursor** yêu cầu `/v1` trong base URL và trường key không được trống. **Kilo Code** có lỗi đã biết (#681): base URL tùy chỉnh không được truyền cho việc liệt kê mô hình — hãy nhập Model ID thủ công.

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

Khi đặt `model: AUTODETECT`, Continue tự kéo danh sách mô hình.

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

Tên trường có thể thay đổi theo phiên bản Zed — hãy xem tài liệu Zed.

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
    base_url="https://router.pleum.ai",   # root, không có /v1 — SDK tự nối /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # bất kỳ mô hình nào của PleumRouter đều dùng được
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Đa phương thức — hình ảnh · âm thanh · video

Mọi phương thức đều là HTTP endpoint tương thích OpenAI dùng chung một key. Chọn mô hình hỗ trợ phương thức cần thiết tại [`GET /v1/models`](https://pleum.ai/models).

```bash
# Tạo hình ảnh
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Text-to-speech (trả về byte âm thanh; chi phí nằm ở header X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Speech-to-text (tải lên multipart)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Tạo video là bất đồng bộ: POST trả về job_id, rồi poll GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Bề mặt API

| Endpoint | Giao thức |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tool, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Tạo hình ảnh |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Video bất đồng bộ |
| `GET /v1/models` | Catalog mô hình (công khai) |
| `GET /v1/credits` | Số dư |

---

## 🔌 Thêm agent

Đa số agent không nằm trong danh sách này đều hoạt động y hệt — chỉ cần đặt base URL tương thích OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** và hơn thế.

Qua `/v1/messages` tương thích Anthropic: **claude-code-router** cũng kết nối được bằng `ANTHROPIC_BASE_URL`.

**ID mô hình**: xem tại `GET /v1/models` hoặc [trang mô hình](https://pleum.ai/models). Cline, Continue, OpenCode và một số công cụ tự kéo danh sách. ID dạng OpenRouter (`openai/gpt-4.1`) được tự động chuyển đổi.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent và gptme dựa trên LiteLLM nên kết nối trực tiếp — nhưng nếu bạn vẫn giữ proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # tiền tố openai/ → route tương thích OpenAI
      api_base: https://router.pleum.ai/v1           # KHÔNG nối thêm /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Đóng góp

Bạn đã chạy PleumRouter thành công với một công cụ chưa có ở đây? Rất hoan nghênh PR — hãy thêm một mục kèm đoạn config **đã thử nghiệm** (base URL, biến môi trường key, định dạng ID mô hình, và mọi gotcha).

## Giấy phép

[MIT](LICENSE)
