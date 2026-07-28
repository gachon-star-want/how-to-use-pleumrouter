<div align="center">

# PleumRouter 使用指南

**一个 API 密钥，解锁 480+ AI 模型 — 兼容 OpenAI，以 KRW(韩元)计费.**

[官网](https://pleum.ai) · [文档](https://pleum.ai/docs) · [模型](https://pleum.ai/models) · [试用场](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter 是为韩国市场打造的 AI 网关:一个密钥(`plm_…`)、一个 base URL、汇聚 65 家服务商的 480+ 模型 — GPT、Claude、Gemini、DeepSeek、Qwen、EXAONE 等一应俱全。它同时支持 **OpenAI Chat Completions**、**Anthropic Messages** 和 **OpenAI Responses** 三种协议,几乎所有的编程智能体、IDE 插件和 SDK 只需改一行配置即可接入。文本、嵌入、图像、语音、视频全部走同一个密钥。

**为什么选择 PleumRouter?** 与其逐家服务商去申请外币信用卡、处理美元账单,不如一次性充值 **KRW 额度** — OpenAI、Anthropic、Google 等 65 家的模型全部从同一余额扣费,并可开具韩国税务发票(세금계산서,即韩国版增值税发票)。注册即送 **₩1,000 免费额度**,首次充值再解锁 **₩5,000 奖励。韩国 PIPA(个人信息保护法)合规已内置。

本仓库收录的是**经过实测的接入配方**。下面每段代码都已在真实网关上验证通过。

## 快速开始

1. [注册](https://pleum.ai/signup) → 控制台 → **API Keys** → 签发密钥(以 `plm_` 开头).
2. 把工具的 base URL 指向:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# 部分智能体(OpenCode、Crush)读取的是 PLEUM_API_KEY — 同一个密钥,两个都设上。
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. 冒烟测试:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

注册即得 ₩1,000 免费额度,首次充值再送 ₩5,000 奖励。

## 接入清单

| 分类 | 工具 |
|---|---|
| [⚡ 一行命令启动器](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 终端编程智能体](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI 智能体](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 多模态 API](#-multimodal--image--audio--video) | 图像, TTS, STT, 视频, 嵌入 |
| [🔌 其余全部](#-more-agents) | OpenRouter 风格 ID, LiteLLM 代理, 15+ 个智能体 |

---

## ⚡ pleum CLI — 最快路径

官方 CLI 会把你常用的智能体直接以已接入 PleumRouter 的状态启动。配置文件一个都不用动。

```bash
npm install -g pleumrouter        # 或: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # 浏览器登录,自动签发并保存密钥
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # 终端聊天 REPL
pleum models                      # 列出全部模型及定价
```

支持自动启动: `claude` · `aider` · `codex` · `goose` · `openhands`(并为 `opencode` · `crush` 提供配置片段)。你原有的工具配置永远不会被改动。

---

## 🤖 终端 / CLI 智能体

### Claude Code (兼容 Anthropic)

Claude Code 和 Claude Agent SDK 工具通过兼容 Anthropic 的 `/v1/messages` 端点接入。

```bash
# ANTHROPIC_BASE_URL 是 ROOT(不带 /v1) — CLI 会自己补上 /v1/messages。
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# 官方 CLI 优先读取 ANTHROPIC_API_KEY — 为保险起见两个都设上。
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ 不要在 `ANTHROPIC_BASE_URL` 里加 `/v1` — 否则路径会变成 `/v1/v1/messages` 而失败。工具调用与流式输出即使路由到 OpenAI 兼容模型也能端到端正常工作。

### Codex CLI (Responses API)

Codex 通过 OpenAI Responses API(`/v1/responses`)接入;Chat Completions 路径已于 2026 年 2 月从 Codex 中移除。

```toml
# ~/.codex/config.toml
# model / model_provider 是 document-root 键(必须放在 [table] 之上)。
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex 会补上 /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex 仅支持 Responses API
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
// opencode.json   (或: /connect → Other)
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

# Goose / OpenHands: 在模型 id 前加 openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

上游 Gemini CLI 对外部 OpenAI 兼容端点的支持较弱;你可能需要一个 OpenAI 兼容的封装或 fork。

---

## 🖥 IDE / GUI 智能体

### Cline · Roo Code · Kilo Code · Cursor

把服务商选为 **OpenAI Compatible**(或 **Custom OpenAI**),然后粘贴:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ 务必使用 **OpenAI Compatible 槽位** — 那个专用的 OpenRouter 条目被硬编码到 openrouter.ai,会失败。**Cursor** 的 base URL 必须带 `/v1`,且密钥字段不能为空。**Kilo Code** 存在已知问题(#681):自定义 base URL 不会传给模型列表请求,请手动填写模型 ID。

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

设为 `model: AUTODETECT` 时,Continue 会自动拉取模型列表。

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

字段名可能随 Zed 版本不同而变化 — 请查阅 Zed 文档。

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
    base_url="https://router.pleum.ai",   # root,不带 /v1 — SDK 会补上 /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # PleumRouter 的任意模型均可
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 多模态 — 图像 · 语音 · 视频

所有模态都是同一密钥下的 OpenAI 兼容 HTTP 端点。请在 [`GET /v1/models`](https://pleum.ai/models) 中挑选支持该模态的模型。

```bash
# 图像生成
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# 文本转语音(返回音频字节;费用见 X-Cost-Krw 响应头)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# 语音转文本(multipart 上传)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# 视频生成为异步:POST 返回 job_id,然后用 GET /v1/jobs/{job_id} 轮询
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API 一览

| 端点 | 协议 |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (流式, 工具, 视觉) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | 图像生成 |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | 异步视频 |
| `GET /v1/models` | 模型目录(公开) |
| `GET /v1/credits` | 余额 |

---

## 🔌 更多智能体

这里没列出的大部分智能体都是同样的接法 — 设好 OpenAI 兼容 base URL 即可:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** 等等。

经 Anthropic 兼容的 `/v1/messages`: **claude-code-router** 也可以用 `ANTHROPIC_BASE_URL` 接入。

**模型 ID**: 在 `GET /v1/models` 或[模型页面](https://pleum.ai/models)查看。Cline、Continue、OpenCode 等会自动拉取列表。OpenRouter 格式的 ID(`openai/gpt-4.1`)会被自动转换。

**LiteLLM 代理** (Aider、OpenHands、Open Interpreter、SWE-agent、gptme 基于 LiteLLM,可直接接入 — 但若你仍保留 LiteLLM 代理):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ 前缀 → OpenAI 兼容路由
      api_base: https://router.pleum.ai/v1           # 请勿追加 /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## 参与贡献

用 PleumRouter 跑通了这里没提到的工具?欢迎 PR — 请附上**已实测的**配置片段(base URL、密钥环境变量、模型 ID 格式,以及任何坑点)。

## 许可证

[MIT](LICENSE)
