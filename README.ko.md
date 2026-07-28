<div align="center">

# PleumRouter 사용 가이드

**하나의 API 키로 480+ AI 모델을 — OpenAI 호환, KRW(원화)로 결제.**

[웹사이트](https://pleum.ai) · [문서](https://pleum.ai/docs) · [모델](https://pleum.ai/models) · [플레이그라운드](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter는 한국 시장에 최적화된 AI 게이트웨이입니다 — 하나의 키(`plm_…`), 하나의 base URL, 65개 제공사의 480+ 모델을 지원합니다. GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE까지 모두 한곳에서 쓸 수 있죠. **OpenAI Chat Completions**, **Anthropic Messages**, **OpenAI Responses** 프로토콜을 모두 지원해서 거의 모든 코딩 에이전트·IDE 플러그인·SDK가 한 줄만 바꾸면 바로 연결됩니다. 텍스트, 임베딩, 이미지, 음성, 영상까지 모두 같은 키 하나로 처리됩니다.

**왜 PleumRouter인가요?** 제공사마다 외산 신용카드를 발급받고 USD 청구서를 챙기는 대신, **KRW 크레딧을 한 번만 충전**하면 OpenAI·Anthropic·Google을 비롯한 65개 제공사의 모든 모델이 같은 잔액에서 차감됩니다. 물론 한국 세금계산서 발급도 지원합니다. 가입하면 **₩1,000 크레딧**을 즉시 드리고, 첫 충전 시 **₩5,000 보너스**도 추가로 지급됩니다. 한국 개인정보보호법/PIPA 준수는 기본입니다.

이 저장소는 **직접 검증된 연동 레시피**를 모아둔 곳입니다. 아래 모든 스니펫은 실제 게이트웨이에서 테스트를 거쳤습니다.

## 시작하기

1. [가입](https://pleum.ai/signup) → 대시보드 → **API Keys** → 키 발급 (`plm_`로 시작).
2. 사용 중인 도구의 base URL을 아래로 지정:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# 일부 에이전트(OpenCode, Crush)는 PLEUM_API_KEY를 읽습니다 — 같은 키, 둘 다 설정하세요.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. 스모크 테스트:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

가입 시 ₩1,000 크레딧을 드리며, 첫 충전 시 ₩5,000 보너스가 추가됩니다.

## 연동

| 분류 | 도구 |
|---|---|
| [⚡ 원커맨드 런처](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 터미널 코딩 에이전트](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI 에이전트](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 멀티모달 API](#-multimodal--image--audio--video) | 이미지, TTS, STT, 비디오, 임베딩 |
| [🔌 그 외 전부](#-more-agents) | OpenRouter 스타일 ID, LiteLLM 프록시, 15개 이상의 추가 에이전트 |

---

## ⚡ pleum CLI — 가장 빠른 길

공식 CLI가 좋아하는 에이전트를 PleumRouter에 이미 연결된 상태로 띄워줍니다. 설정 파일은 건드리지 않습니다.

```bash
npm install -g pleumrouter        # 또는: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # 브라우저 로그인, 키 자동 발급·저장
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # 터미널 채팅 REPL
pleum models                      # 가격 포함 전체 모델 목록
```

자동 실행 지원: `claude` · `aider` · `codex` · `goose` · `openhands` (`opencode` · `crush`는 설정 스니펫 제공). 기존 도구 설정은 절대 수정되지 않습니다.

---

## 🤖 터미널 / CLI 에이전트

### Claude Code (Anthropic 호환)

Claude Code와 Claude Agent SDK 도구는 Anthropic 호환 `/v1/messages` 엔드포인트로 연결됩니다.

```bash
# ANTHROPIC_BASE_URL은 ROOT(뒤에 /v1 없이) — CLI가 /v1/messages를 직접 붙입니다.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# 공식 CLI는 ANTHROPIC_API_KEY를 우선합니다 — 안전하게 둘 다 설정하세요.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL`에 `/v1`을 넣지 마세요 — 경로가 `/v1/v1/messages`가 되어 실패합니다. 툴 호출과 스트리밍은 OpenAI 호환 모델로 라우팅되더라도 엔드투엔드로 정상 동작합니다.

### Codex CLI (Responses API)

Codex는 OpenAI Responses API(`/v1/responses`)로 연결됩니다. Chat Completions 경로는 2026년 2월에 Codex에서 제거되었습니다.

```toml
# ~/.codex/config.toml
# model / model_provider는 document-root 키입니다 ([table] 위에 있어야 함).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex가 /responses를 붙여 → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex는 Responses API만 지원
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
// opencode.json   (또는: /connect → Other)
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

# Goose / OpenHands: 모델 id 앞에 openai/를 붙이세요
#   model = openai/gpt-4.1
```

### Gemini CLI

업스트림 Gemini CLI는 외부 OpenAI 호환 엔드포인트 지원이 약합니다 — OpenAI 호환 래퍼나 포크가 필요할 수 있습니다.

---

## 🖥 IDE / GUI 에이전트

### Cline · Roo Code · Kilo Code · Cursor

제공사를 **OpenAI Compatible**(또는 **Custom OpenAI**)로 선택하고 아래 값을 붙여넣으세요:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ 항상 **OpenAI Compatible 슬롯**을 사용하세요 — 전용 OpenRouter 항목은 openrouter.ai로 하드코딩돼 실패합니다. **Cursor**는 base URL에 `/v1`이 필요하고 키 필드가 비어 있으면 안 됩니다. **Kilo Code**는 커스텀 base URL이 모델 목록 조회에 전달되지 않는 이슈(#681)가 있으니 모델 ID를 직접 입력하세요.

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

`model: AUTODETECT`로 두면 Continue가 모델 목록을 자동으로 불러옵니다.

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

필드 이름은 Zed 버전에 따라 다를 수 있습니다 — Zed 문서를 확인하세요.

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
    base_url="https://router.pleum.ai",   # root, /v1 없이 — SDK가 /v1/messages를 붙임
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # PleumRouter의 아무 모델이나 가능
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 멀티모달 — 이미지 · 오디오 · 비디오

모든 모달리티는 같은 키로 접근하는 OpenAI 호환 HTTP 엔드포인트입니다. [`GET /v1/models`](https://pleum.ai/models)에서 해당 모달리티를 지원하는 모델을 고르세요.

```bash
# 이미지 생성
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# TTS (오디오 바이트 반환; 비용은 X-Cost-Krw 헤더에서 확인)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# STT (multipart 업로드)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# 비디오 생성은 비동기입니다: POST가 job_id를 반환하면 GET /v1/jobs/{job_id}로 폴링
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API 구성

| 엔드포인트 | 프로토콜 |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (스트리밍, 툴, 비전) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | 이미지 생성 |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | 비동기 비디오 |
| `GET /v1/models` | 모델 카탈로그 (공개) |
| `GET /v1/credits` | 잔액 |

---

## 🔌 추가 에이전트

여기에 나열되지 않은 대부분의 에이전트도 같은 방식으로 동작합니다 — OpenAI 호환 base URL을 설정하면 됩니다:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** 등.

Anthropic 호환 `/v1/messages` 경로: **claude-code-router**도 `ANTHROPIC_BASE_URL`로 연결됩니다.

**모델 ID**: `GET /v1/models` 또는 [모델 페이지](https://pleum.ai/models)에서 확인하세요. Cline, Continue, OpenCode 등은 목록을 자동으로 불러옵니다. OpenRouter 형식의 ID(`openai/gpt-4.1`)는 자동으로 변환됩니다.

**LiteLLM 프록시** (Aider, OpenHands, Open Interpreter, SWE-agent, gptme는 LiteLLM 기반이라 직접 연결됩니다 — 하지만 LiteLLM 프록시를 유지하는 경우):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ 접두사 → OpenAI 호환 라우트
      api_base: https://router.pleum.ai/v1           # /chat/completions은 붙이지 마세요
      api_key: os.environ/PLEUM_API_KEY
```

---

## 기여하기

여기에 없는 도구로 PleumRouter를 성공적으로 연동하셨나요? PR 환영합니다 — **테스트된** 설정 스니펫(base URL, 키 환경변수, 모델 ID 형식, 주의사항 포함)과 함께 섹션을 추가해 주세요.

## 라이선스

[MIT](LICENSE)
