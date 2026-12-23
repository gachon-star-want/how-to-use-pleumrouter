<div align="center">

# PleumRouter 사용 가이드

**API 키 하나로 350개 이상의 AI 모델을 — OpenAI 호환, 원화(KRW) 결제.**

[웹사이트](https://router.pleum.ai) · [문서](https://router.pleum.ai/docs) · [모델](https://router.pleum.ai/models) · [플레이그라운드](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter는 한국 시장에 맞춘 AI 게이트웨이입니다. 키 하나(`plm_…`)와 base URL 하나로 GPT, Claude, Gemini, DeepSeek, Qwen, Solar 등 350개 이상의 모델을 쓸 수 있습니다. **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, **Google Gemini** 형식을 지원하므로 거의 모든 코딩 에이전트·IDE 플러그인·SDK를 설정 몇 줄로 연결할 수 있습니다. 텍스트, 임베딩, 이미지, 음성, 음악, 영상, 3D를 모두 같은 키로 호출합니다.

**왜 PleumRouter인가?** 제공사마다 해외 결제 카드와 USD 청구서를 따로 관리하는 대신, **원화 크레딧을 한 번 충전**하면 모든 모델 사용료가 같은 잔액에서 차감됩니다. 모델 단가에 마크업이 없고 월 구독료도 없으며, 충전할 때 플랫폼 수수료가 붙습니다. 세금계산서는 사업자 인증을 마친 뒤 요청하면 발행하고, 개인정보 마스킹은 API 키별로 켤 수 있습니다.

이 저장소는 [공식 쿡북](https://router.pleum.ai/docs/cookbook)을 따르는 연동 레시피 모음입니다. 문서·라이브 모델 카탈로그와 마지막으로 대조한 날짜: 2026-12-22.

> ⚠️ API 호스트는 `apirouter.pleum.ai`입니다. 예전 base URL인 `router.pleum.ai/v1`로 설정한 도구가 있다면 바꾸십시오.

## 시작하기

1. [가입](https://router.pleum.ai/signup) → 대시보드 → **API Keys** → 키 발급 (`plm_`로 시작).
2. 사용 중인 도구의 base URL을 아래로 지정:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# 일부 도구는 OPENAI_BASE_URL을 읽습니다 — 같은 값으로 둘 다 설정하십시오.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. 스모크 테스트:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

현재 수수료와 가입 보너스는 [요금 페이지](https://router.pleum.ai/docs/pricing)에 있습니다.

## 연동

| 분류 | 도구 |
|---|---|
| [⚡ 원커맨드 런처](#cli) | `pleum` CLI |
| [🤖 터미널 코딩 에이전트](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI 에이전트](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 멀티모달 API](#multimodal) | 이미지, TTS, STT, 영상, 임베딩 |
| [🔌 그 외 전부](#more) | OpenRouter 형식 ID, LiteLLM 프록시, 15개 이상의 추가 에이전트 |

---

## <a id="cli"></a>⚡ pleum CLI — 가장 빠른 길

공식 CLI는 쓰던 에이전트를 PleumRouter에 연결된 상태로 실행합니다.

```bash
npm install -g pleumrouter        # 또는: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # 브라우저 로그인 (SSH/CI: pleum login --device)
pleum claude                      # 같은 방식: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # 터미널 채팅 REPL
pleum models                      # 가격 포함 전체 모델 목록
```

자동 실행 지원: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch`의 설정은 그 실행에만 적용됩니다. 예외는 Antigravity(`agy`) 하나로, 실행 중에 `settings.json`을 바꾸고 종료할 때 되돌립니다.

---

## <a id="terminal"></a>🤖 터미널 / CLI 에이전트

### Claude Code (Anthropic 호환)

Claude Code와 Claude Agent SDK 도구는 Anthropic 호환 `/v1/messages` 엔드포인트로 연결됩니다.

```bash
# ANTHROPIC_BASE_URL은 ROOT(뒤에 /v1 없이) — CLI가 /v1/messages를 직접 붙입니다.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # 반드시 빈 값으로 명시

claude --model claude-sonnet-5
```

전에 Claude Code에 로그인한 적이 있다면 `/logout`을 한 번 실행하고 다시 시작한 뒤, `/status`에서 base URL을 확인하십시오.

> ⚠️ `ANTHROPIC_BASE_URL`에 `/v1`을 넣지 마십시오 — 경로가 `/v1/v1/messages`가 되어 실패합니다. 툴 호출과 스트리밍은 OpenAI 호환 모델로 라우팅되더라도 엔드투엔드로 정상 동작합니다.

### Codex CLI (Responses API)

Codex는 OpenAI Responses API(`/v1/responses`)로 연결됩니다. Chat Completions 경로는 2026년 2월에 Codex에서 제거되었습니다.

```toml
# ~/.codex/config.toml
# model / model_provider는 document-root 키입니다 ([table] 위에 있어야 함).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex가 /responses를 붙여 → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex는 Responses API만 지원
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
// opencode.json   (또는: /connect → Other)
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

# Goose 전용
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: 모델 id 앞에 openai/를 붙이십시오
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

둘 다 Google 네이티브 `/v1beta` 형식을 쓰므로, base URL은 `/v1beta`를 뺀 루트입니다.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity는 `~/.gemini/antigravity-cli/settings.json`에 `"modelProvider": "gemini"`가 없으면 키를 무시합니다. `pleum agy`로 실행하면 자동으로 처리됩니다.

---

## <a id="ide"></a>🖥 IDE / GUI 에이전트

### Cline · Roo Code · Kilo Code · Cursor

제공사를 **OpenAI Compatible**(또는 **Custom OpenAI**)로 선택하고 아래 값을 붙여넣으십시오:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ 항상 **OpenAI Compatible 슬롯**을 쓰십시오 — OpenRouter 전용 항목은 openrouter.ai로 하드코딩되어 있어 실패합니다. **Cursor**는 base URL에 `/v1`이 필요하고 키 칸을 비우면 안 됩니다. **Kilo Code**는 모델 목록이 비어 있으면 모델 ID를 직접 입력하십시오.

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

`model: AUTODETECT`로 두면 Continue가 모델 목록을 자동으로 불러옵니다.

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

필드 이름은 Zed 버전에 따라 다를 수 있습니다 — Zed 문서를 확인하십시오.

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex`를 실행합니다. 전용 키와 PleumRouter provider를 `~/.codex/config.toml`에 기록하며, 이후 Codex 사용량은 `pleum unwire codex`를 실행할 때까지 PleumRouter 크레딧으로 청구됩니다.

**Claude Desktop**: 개발자 모드를 켜고(Help → Troubleshooting → Enable Developer Mode) Developer → Configure Third-Party Inference를 연 뒤 다음 값을 입력합니다:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

전체 가이드: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # 루트, /v1 없이 — SDK가 /v1/messages를 붙임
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

## <a id="multimodal"></a>🎨 멀티모달 — 이미지 · 오디오 · 비디오

모두 같은 키로 호출합니다. OpenAI에 대응하는 경로가 있으면 그 경로를 따르지만, 받는 파라미터는 모델마다 다릅니다 — [API 레퍼런스](https://router.pleum.ai/docs/api)를 참고하십시오. 모달리티별 다른 모델은 [`GET /v1/models`](https://router.pleum.ai/models)에서 찾을 수 있습니다.

```bash
# 이미지 생성
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# TTS (오디오 바이트 반환; 비용은 X-Cost-Krw 헤더에서 확인)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# STT (multipart 업로드)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# 비디오 생성은 비동기입니다: POST가 job_id를 반환하면 GET /v1/jobs/{job_id}로 폴링
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API 구성

| 엔드포인트 | 프로토콜 |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (스트리밍, 툴, 비전) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | 이미지 생성 · 편집 |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | 비동기 음악 |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | 비동기 비디오 |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 비동기 3D |
| `GET /v1/models` | 모델 카탈로그 (공개) |
| `GET /v1/credits` | 잔액 |

---

## <a id="more"></a>🔌 추가 에이전트

여기에 나열되지 않은 대부분의 에이전트도 같은 방식으로 동작합니다 — OpenAI 호환 base URL을 설정하면 됩니다:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** 등.

Anthropic 호환 `/v1/messages` 경로: **claude-code-router**도 `ANTHROPIC_BASE_URL`로 연결됩니다.

**모델 ID**: `GET /v1/models` 또는 [모델 페이지](https://router.pleum.ai/models)에서 확인하십시오. Continue는 목록을 자동으로 불러오고, OpenCode 등 일부 도구는 설정 파일에 모델을 직접 적어야 합니다. OpenRouter 형식 ID(`openai/gpt-5.5`)는 자동으로 변환됩니다.

**LiteLLM 프록시** (Aider, OpenHands, Open Interpreter, SWE-agent, gptme는 LiteLLM 기반이라 직접 연결됩니다 — 하지만 LiteLLM 프록시를 유지하는 경우):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ 접두사 → OpenAI 호환 라우트
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions를 붙이지 말 것
      api_key: os.environ/PLEUM_API_KEY
```

---

## 기여하기

여기에 없는 도구로 PleumRouter를 성공적으로 연동하셨습니까? PR 환영합니다 — **테스트된** 설정 스니펫(base URL, 키 환경변수, 모델 ID 형식, 주의사항 포함)과 함께 섹션을 추가해 주십시오.

## 라이선스

[MIT](LICENSE)
