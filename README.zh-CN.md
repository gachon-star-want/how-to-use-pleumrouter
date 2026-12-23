<div align="center">

# PleumRouter 使用指南

**一个 API 密钥调用 350+ 个 AI 模型 — 兼容 OpenAI,以 KRW 计费。**

[官网](https://router.pleum.ai) · [文档](https://router.pleum.ai/docs) · [模型](https://router.pleum.ai/models) · [试用场](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter 是面向韩国市场打造的 AI 网关:一个密钥(`plm_…`)、一个基础 URL、350+ 个模型 — GPT、Claude、Gemini、DeepSeek、Qwen、Solar 等。它支持 **OpenAI Chat Completions**、**OpenAI Responses**、**Anthropic Messages** 和 **Google Gemini**,因此几乎所有编程代理、IDE 插件和 SDK 只需少量配置改动即可接入。文本、向量嵌入、图像、语音、音乐、视频和 3D 全部使用同一个密钥。

**为什么选择 PleumRouter?** 不必为每家供应商分别应付境外信用卡和美元账单,只需**充值一次 KRW 余额**,所有模型都从同一余额扣费。模型价格不加价,也没有月费;充值时收取平台手续费。韩国税务发票(세금계산서)在完成企业认证后可按需开具,PII 脱敏可按 API 密钥开启。

本仓库收集了遵循[官方 cookbook](https://router.pleum.ai/docs/cookbook) 的集成方案。最近一次对照文档和在线模型目录核对:2026-12-22。

> ⚠️ API 主机为 `apirouter.pleum.ai`。如果你此前用旧的 `router.pleum.ai/v1` 基础 URL 配置过工具,请进行修改。

## 快速开始

1. [注册](https://router.pleum.ai/signup) → 控制台 → **API Keys** → 签发密钥(以 `plm_` 开头).
2. 把工具的 base URL 指向:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# 部分工具改为读取 OPENAI_BASE_URL — 值相同,两个都设置。
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. 冒烟测试:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

当前费用和注册奖励请见[价格页面](https://router.pleum.ai/docs/pricing)。

## 接入清单

| 分类 | 工具 |
|---|---|
| [⚡ 一键启动器](#cli) | `pleum` CLI |
| [🤖 终端编程代理](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI 代理](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 多模态 API](#multimodal) | 图像, TTS, STT, 视频, 向量嵌入 |
| [🔌 其他一切](#more) | OpenRouter 风格 ID, LiteLLM 代理, 另有 15+ 个代理 |

---

## <a id="cli"></a>⚡ pleum CLI — 最快路径

官方 CLI 启动你常用的代理时,已预先接好 PleumRouter。

```bash
npm install -g pleumrouter        # 或: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # 浏览器登录(SSH/CI:pleum login --device)
pleum claude                      # 另有:pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # 终端聊天 REPL
pleum models                      # 列出全部模型及定价
```

支持自动启动:`claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`。

`pleum launch` 的设置仅对当次运行生效。唯一的例外是 Antigravity(`agy`):其 `settings.json` 会在运行期间被修改,并在退出时恢复。

---

## <a id="terminal"></a>🤖 终端 / CLI 智能体

### Claude Code (兼容 Anthropic)

Claude Code 和 Claude Agent SDK 工具通过兼容 Anthropic 的 `/v1/messages` 端点接入。

```bash
# ANTHROPIC_BASE_URL 是 ROOT(不带 /v1) — CLI 会自己补上 /v1/messages。
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # 必须显式设为空

claude --model claude-sonnet-5
```

如果你之前登录过 Claude Code,请运行一次 `/logout`,重启后用 `/status` 检查基础 URL。

> ⚠️ 不要在 `ANTHROPIC_BASE_URL` 里加 `/v1` — 否则路径会变成 `/v1/v1/messages` 而失败。工具调用与流式输出即使路由到 OpenAI 兼容模型也能端到端正常工作。

### Codex CLI (Responses API)

Codex 通过 OpenAI Responses API(`/v1/responses`)接入;Chat Completions 路径已于 2026 年 2 月从 Codex 中移除。

```toml
# ~/.codex/config.toml
# model / model_provider 是 document-root 键(必须放在 [table] 之上)。
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex 会补上 /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex 仅支持 Responses API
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
// opencode.json   (或: /connect → Other)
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

# 仅 Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: 在模型 id 前加 openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

两者都使用 Google 原生的 `/v1beta` 格式,因此基础 URL 是不带 `/v1beta` 的根地址。

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ 除非 `~/.gemini/antigravity-cli/settings.json` 包含 `"modelProvider": "gemini"`,否则 Antigravity 会忽略该密钥。`pleum agy` 会替你处理好。

---

## <a id="ide"></a>🖥 IDE / GUI 智能体

### Cline · Roo Code · Kilo Code · Cursor

把服务商选为 **OpenAI Compatible**(或 **Custom OpenAI**),然后粘贴:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ 务必使用 **OpenAI Compatible 插槽** — 专用的 OpenRouter 条目硬编码指向 openrouter.ai,会调用失败。**Cursor** 要求基础 URL 带 `/v1`,且密钥字段不能为空。**Kilo Code**:如果模型列表一直为空,请手动输入模型 ID。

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

设为 `model: AUTODETECT` 时,Continue 会自动拉取模型列表。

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

字段名可能随 Zed 版本不同而变化 — 请查阅 Zed 文档。

### Claude Desktop · Codex Desktop

**Codex Desktop**:运行 `pleum wire codex`。它会把专用密钥和 PleumRouter 供应商写入 `~/.codex/config.toml`,此后 Codex 的用量将从你的 PleumRouter 余额扣费,直到你运行 `pleum unwire codex`。

**Claude Desktop**:开启 Developer Mode(Help → Troubleshooting → Enable Developer Mode),打开 Developer → Configure Third-Party Inference,然后输入:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

完整指南:[Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # 根地址,不带 /v1 — SDK 会追加 /v1/messages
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

## <a id="multimodal"></a>🎨 多模态 — 图像 · 语音 · 视频

这些端点使用同一个密钥。有 OpenAI 对应接口的,路径与其一致,但可接受的参数取决于模型 — 参见 [API 参考](https://router.pleum.ai/docs/api)。要查找各模态的其他模型,请使用 [`GET /v1/models`](https://router.pleum.ai/models)。

```bash
# 图像生成
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# 文本转语音(返回音频字节;费用见 X-Cost-Krw 响应头)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# 语音转文本(multipart 上传)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# 视频生成为异步:POST 返回 job_id,然后用 GET /v1/jobs/{job_id} 轮询
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API 一览

| 端点 | 协议 |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (流式, 工具, 视觉) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | 图像生成 · 编辑 |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | 异步音乐 |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | 异步视频 |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 异步 3D |
| `GET /v1/models` | 模型目录(公开) |
| `GET /v1/credits` | 余额 |

---

## <a id="more"></a>🔌 更多智能体

这里没列出的大部分智能体都是同样的接法 — 设好 OpenAI 兼容 base URL 即可:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** 等等。

经 Anthropic 兼容的 `/v1/messages`: **claude-code-router** 也可以用 `ANTHROPIC_BASE_URL` 接入。

**模型 ID**:可通过 `GET /v1/models` 或[模型页面](https://router.pleum.ai/models)查询。Continue 会自动获取列表;OpenCode 等部分工具需要在其配置文件中写入模型。OpenRouter 格式的 ID(`openai/gpt-5.5`)会自动转换。

**LiteLLM 代理** (Aider、OpenHands、Open Interpreter、SWE-agent、gptme 基于 LiteLLM,可直接接入 — 但若你仍保留 LiteLLM 代理):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ 前缀 → OpenAI 兼容路由
      api_base: https://apirouter.pleum.ai/v1        # 不要追加 /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## 参与贡献

用 PleumRouter 跑通了这里没提到的工具?欢迎 PR — 请附上**已实测的**配置片段(base URL、密钥环境变量、模型 ID 格式,以及任何坑点)。

## 许可证

[MIT](LICENSE)
