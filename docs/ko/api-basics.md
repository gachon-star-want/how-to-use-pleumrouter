# API 기본 사용법

PleumRouter는 `plm_` API 키 하나로 OpenAI Chat Completions, OpenAI Responses, Anthropic Messages, Google Gemini 형식의 요청을 받습니다. 이 문서는 어느 주소에 어떤 헤더로 요청해야 하는지 정리합니다.

> 공식 문서: https://router.pleum.ai/docs/api · https://router.pleum.ai/docs/api/auth · https://router.pleum.ai/docs/api/compatibility · https://router.pleum.ai/docs/api/streaming

## Base URL과 인증 헤더는 무엇입니까?

프로토콜마다 다릅니다. OpenAI 형식은 `/v1`까지 넣고, Anthropic과 Gemini SDK는 루트 주소만 넣습니다.

| 프로토콜 | Base URL | 인증 | 경로 |
|---|---|---|---|
| OpenAI Chat Completions | `https://apirouter.pleum.ai/v1` | `Authorization: Bearer` | `/chat/completions` |
| OpenAI Responses | `https://apirouter.pleum.ai/v1` | `Authorization: Bearer` | `/responses` |
| Anthropic Messages | `https://apirouter.pleum.ai` | `x-api-key` 또는 `Authorization: Bearer` | `/v1/messages` |
| Gemini | `https://apirouter.pleum.ai` | `x-goog-api-key`, `Authorization: Bearer`, `?key=` | `/v1beta/models/{model}:generateContent` |

Anthropic의 Base URL에 `/v1`을, Gemini의 Base URL에 `/v1beta`를 붙이면 SDK가 경로를 한 번 더 붙여 요청이 실패합니다.

키는 대시보드에서 발급합니다. 비밀값은 발급할 때 한 번만 표시됩니다.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

## 키 종류는 어떻게 구분합니까?

| 자격 | 용도 |
|---|---|
| `plm_` 키 | 모델 추론 요청 |
| 대시보드 JWT | 키, 라우팅 정책, 사용량 등 계정 관리 |
| `plmk_` 관리 키 | 자식 `plm_` 키 발급 자동화(추론에는 쓰지 않습니다) |
| 없음 | 모델 목록, 환율, 공개 통계 |

## 세션 토큰(JWT)은 어떻게 받습니까?

API 키 페이지에서는 발급하지 않습니다. 이 문서들의 `PLEUM_SESSION_TOKEN`은 로그인 세션 토큰이며 키, 라우팅 정책, 프리셋, 가드레일, BYOK 같은 계정 API에 씁니다. 이 작업은 대부분 웹 콘솔에서도 할 수 있습니다. 스크립트에서 받는 방법으로 문서화된 것은 [디바이스 인증](https://router.pleum.ai/docs/api/device-auth)입니다. 브라우저에서 코드를 승인하면 반환되는 `access_token`이 세션 토큰입니다. 만료되는 값이므로 소스 코드에 넣지 마십시오.

## Chat Completions, Responses, Messages, Gemini 중 무엇을 써야 합니까?

사용 중인 SDK나 도구가 말하는 형식을 그대로 쓰면 됩니다. 새로 작성하는 코드라면 Chat Completions로 시작하십시오.

### Chat Completions

OpenAI SDK와 대부분의 도구가 사용하는 형식입니다. 도구 호출, 구조화 출력, 이미지 입력은 [채팅 기능](chat-features.md)을 보십시오.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.4-mini",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

### Responses

Codex CLI처럼 `/v1/responses`만 사용하는 클라이언트용입니다. 연결 방법은 [Codex](tools/codex.md)를 보십시오.

```bash
curl https://apirouter.pleum.ai/v1/responses \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.5",
    "input": "Hello"
  }'
```

상태를 서버에 남기는 `previous_response_id`, `conversation`, `background: true`는 400입니다. `store: true`는 거절하지 않지만 보관하지 않습니다. `POST /v1/responses/compact`는 501 `compact_not_supported`를 반환합니다.

### Messages (Anthropic)

```python
# pip install anthropic
import os

from anthropic import Anthropic

client = Anthropic(
    api_key=os.environ["PLEUM_API_KEY"],
    base_url="https://apirouter.pleum.ai",  # root URL, no /v1
)

message = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello"}],
)
for block in message.content:
    if block.type == "text":
        print(block.text)
```

`POST /v1/messages/count_tokens`의 결과는 추정치입니다.

### Gemini

```python
# pip install google-genai
import os

from google import genai

client = genai.Client(
    api_key=os.environ["PLEUM_API_KEY"],
    http_options=genai.types.HttpOptions(
        base_url="https://apirouter.pleum.ai",  # root URL, no /v1beta
        api_version="v1beta",
    ),
)

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Hello",
)
print(response.text)
```

google-genai Python SDK 3.x는 기본 API 버전이 `v1`이므로 `api_version="v1beta"`를 지정해야 합니다.

## 스트리밍은 어떻게 처리합니까?

Chat Completions는 `stream: true`를 보내면 SSE로 응답하고 `data: [DONE]`으로 끝납니다. 사용량은 마지막 청크에 있습니다.

```python
# pip install openai
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["PLEUM_API_KEY"],
    base_url="https://apirouter.pleum.ai/v1",
)

raw = client.chat.completions.with_raw_response.create(
    model="gpt-5.4-mini",
    messages=[{"role": "user", "content": "Write a haiku about routers."}],
    stream=True,
)
print("request id:", raw.headers.get("x-request-id"))

for chunk in raw.parse():
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
    if chunk.usage:
        print("\n", chunk.usage)
```

프로토콜마다 끝나는 방식이 다릅니다.

| 프로토콜 | 종료 신호 |
|---|---|
| Chat Completions | `data: [DONE]` |
| Responses | `response.completed` 이벤트 |
| Messages | `message_stop` 이벤트 |
| Gemini (`:streamGenerateContent?alt=sse`) | `[DONE]` 없이 스트림이 끝납니다 |

연결을 끊어도 이미 받은 토큰은 과금됩니다. 프로바이더 폴백은 첫 토큰 전에만 동작합니다.

## 호출 비용은 어디에서 확인합니까?

응답 뒤에 정산되므로 `X-Request-Id`로 조회하는 방법이 가장 확실합니다.

- 비스트리밍 Chat, 임베딩, 이미지, 받아쓰기, System One: 본문의 `cost`. 정산이 늦으면 생략될 수 있습니다.
- Messages, Responses, Gemini, TTS의 비스트리밍 응답: `X-Cost-Krw`, `X-Cost-Usd` 헤더.
- Chat 스트리밍: 정산이 끝났으면 마지막 청크의 `cost`.
- 모든 호출: `GET /v1/generation`.

```bash
# Replace REQUEST_ID with the X-Request-Id response header value
curl "https://apirouter.pleum.ai/v1/generation?id=REQUEST_ID" \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

## 호환되지 않는 부분은 무엇입니까?

- 레거시 `/v1/completions`, `/v1/audio/translations`, OpenAI Batch API(`/v1/batches`), 프로바이더 경로를 그대로 중계하는 pass-through는 없습니다.
- 리랭크는 현재 제공하지 않습니다.
- 이미지, 음성, 영상, 3D는 OpenAI와 비슷한 경로라도 파라미터가 모델마다 정해져 있습니다.
- Chat의 `n` > 1과 `web_search_options`는 422입니다.
- Messages의 서버 도구(`web_search_*`, `code_execution` 등), `mcp_servers`, `container`와 Gemini의 `googleSearch`, `codeExecution`, `urlContext`는 400입니다. Responses의 호스팅 도구는 400 없이 건너뜁니다.
- Chat의 `provider.allow_fallbacks`, `provider.require_parameters`, `provider.max_price.request`, `provider.max_price.image`는 받지만 적용하지 않습니다.
- `temperature` 같은 표준 파라미터는 모델이 지원하지 않으면 무시되거나 오류가 날 수 있습니다. 모델의 `supported_parameters`를 확인하십시오.

## 게이트웨이가 추가하는 헤더는 무엇입니까?

아래 헤더는 상황에 따라 일부만 붙습니다.

| 헤더 | 의미 |
|---|---|
| `X-Request-Id` | 요청 ID. 비용 조회와 문의에 사용합니다 |
| `X-Cost-Krw`, `X-Cost-Usd` | 비용(일부 비스트리밍 응답) |
| `X-Pleum-Ignored-Params` | 받았지만 적용하지 않은 파라미터 이름 |
| `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` | 요청 속도 제한 상태(429 응답) |
| `Retry-After` | 재시도까지 기다릴 시간(초) |

## 내 앱 이름을 랭킹에 표시하려면 어떻게 합니까?

`HTTP-Referer`(앱 URL)와 `X-Title`(앱 이름)를 보내십시오. 둘 다 선택 사항이고 각각 200자에서 잘리며, 사용량 로그에 저장됩니다. 공개 순위는 `GET /v1/stats/apps`에서 볼 수 있습니다.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -H "HTTP-Referer: https://myapp.example.com" \
  -H "X-Title: My App" \
  -d '{
    "model": "gpt-5.4-mini",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

## 다음에 볼 문서

- [API 색인](api-index.md)
- [오류와 한도](errors-and-limits.md)
- [모델](models.md)

[English](../en/api-basics.md)
