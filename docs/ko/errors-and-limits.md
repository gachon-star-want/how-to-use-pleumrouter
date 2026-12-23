# 오류와 사용 한도

PleumRouter가 반환하는 상태 코드와 오류 본문, 재시도 방법, 요청 한도를 정리합니다. 먼저 HTTP 상태 코드를 보고, 그다음 `error.code` 또는 `detail`을 확인하십시오.

> 공식 문서: https://router.pleum.ai/docs/api/errors · https://router.pleum.ai/docs/limits

## 상태 코드는 무엇을 뜻합니까?

| 코드 | 원인 | 조치 |
|---|---|---|
| 400 | 잘못된 모델 ID, 모델 파라미터 제약 위반, 키에 허용되지 않은 모델 | 메시지를 읽고 요청을 수정합니다 |
| 401 | 키 누락, 무효, 만료 | 키와 헤더, Base URL을 확인합니다 |
| 402 | 크레딧 부족, 예산 또는 토큰 한도 초과, BYOK 정지 | `error.code`에 따라 충전하거나 키 설정을 바꿉니다 |
| 403 | IP 허용 목록, 스코프, 동의 미보유, 워크스페이스 한도, 가드레일 | 키와 계정 설정을 확인합니다 |
| 404 | 없는 모델, 호출 기록, 작업 ID | ID를 확인합니다 |
| 409 | 같은 `Idempotency-Key` 요청이 처리 중 | 잠시 기다립니다 |
| 413 | 요청 본문 상한(기본 50MB) 초과 | 본문을 줄입니다 |
| 415 | 지원하지 않는 이미지, 마스크 형식 | 형식을 바꿉니다 |
| 422 | 요청 스키마 검증 실패(`/v1/messages`는 400) | `detail`의 위치와 사유를 확인합니다 |
| 429 | 요청 속도 제한 또는 업스트림 한도 | `Retry-After` 뒤에 재시도합니다 |
| 502 | 요청이 API 서버에 닿지 못함 | 본문이 JSON이 아닐 수 있습니다. 재시도합니다 |
| 503 | 업스트림 오류 또는 일시적 처리 불가 | `retryable` 값을 확인합니다 |

## 오류 본문은 어떤 형식입니까?

API 형식마다 다릅니다.

- `/v1/messages`: `{"type": "error", "error": {"type", "message"}}`
- `/v1beta`: `{"error": {"code", "message", "status"}}`
- Chat Completions, Responses 등: `detail`이 있고, OpenAI 호환 `error` 객체가 함께 오는 응답도 있습니다.

크레딧 부족(402) 예시입니다. `message`는 한국어 안내문이므로 코드로 파싱하지 마십시오.

```json
{
  "error": {
    "message": "...",
    "type": "insufficient_quota",
    "code": "insufficient_credits",
    "param": null
  },
  "detail": {
    "error": "insufficient_credits",
    "message": "...",
    "action": {"type": "topup", "path": "/billing"}
  }
}
```

스키마 검증 실패(422)는 `detail`이 배열입니다.

```json
{
  "detail": [
    {
      "type": "greater_than_equal",
      "loc": ["body", "duration_seconds"],
      "msg": "Input should be greater than or equal to 2",
      "input": 1,
      "ctx": {"ge": 2}
    }
  ]
}
```

## 자주 보는 오류 코드는 무엇입니까?

| 코드 | 상태 | 의미와 조치 |
|---|---|---|
| `insufficient_credits` | 402 | 크레딧 부족. 충전합니다 |
| `request_exceeds_credits` | 402 | 잔액으로 최대 비용을 감당할 수 없음. `max_tokens`를 줄이거나 충전합니다 |
| `monthly_budget_exceeded` | 402 | 키의 일, 주, 월 예산 초과. 키 설정에서 조정합니다 |
| `monthly_token_quota_exceeded` | 402 | 키의 월 토큰 한도 초과 |
| `guardrail_blocked` | 403 | 가드레일 정책에 차단됨. 요청 내용을 수정합니다 |
| `rate_limit_exceeded` | 429 | 요청 속도 제한 초과 |
| `concurrency_limit_exceeded` | 429 | 동시 요청 한도 초과 |
| `admission_busy` | 429 | 진행 중인 요청이 잔액을 확보하는 중. 잠시 뒤 재시도합니다 |
| `upstream_rate_limited` | 429 | 업스트림이 모두 한도에 도달 |
| `upstream_unavailable` | 503 | 업스트림 일시 장애. 재시도합니다 |
| `upstream_request_rejected` | 503 | 업스트림이 요청을 거부(`retryable=false`). 요청을 고치거나 모델을 바꿉니다 |

전체 목록은 https://router.pleum.ai/docs/api/errors 를 보십시오.

## 스트리밍 도중 실패하면 어떻게 됩니까?

HTTP 상태는 이미 200이므로 SSE 이벤트로 오류가 옵니다. `partial`이 `true`이면 받은 부분만 과금됩니다. 아래는 Chat Completions 예시입니다.

```text
data: {"error": {"code": "upstream_error", "type": "api_error", "message": "...", "param": null, "partial": true}}

data: {"id":"chatcmpl-abc","object":"chat.completion.chunk","choices":[{"index":0,"delta":{},"finish_reason":"stop"}]}

data: {"choices":[],"usage":{"prompt_tokens":12,"completion_tokens":3,"total_tokens":15}}

data: [DONE]
```

`choices`가 없는 이벤트가 올 수 있으므로 클라이언트에서 `error` 필드를 확인하십시오.

## 언제 재시도해야 합니까?

429와 `retryable=true`인 503은 1초 이상 간격을 두고 지수 백오프로 재시도하십시오. 그 밖의 400대 오류와 `retryable=false`인 503은 요청을 고치기 전에는 결과가 같습니다.

텍스트 요청은 서버가 먼저 자동 재시도와 폴백을 수행합니다. 이미지, 영상, 음악 같은 미디어 생성은 서버가 자동 재시도하지 않습니다.

```python
import os

import openai

client = openai.OpenAI(
    api_key=os.environ["PLEUM_API_KEY"],
    base_url="https://apirouter.pleum.ai/v1",
    max_retries=4,  # the SDK backs off and honors Retry-After
)

try:
    response = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[{"role": "user", "content": "Hello"}],
    )
    print(response.choices[0].message.content)
except openai.APIStatusError as e:
    print(e.status_code, e.response.headers.get("x-request-id"))
    print(e.response.text)
```

SDK의 자동 재시도는 `retryable` 값을 읽지 않고 503을 재시도할 수 있습니다.

## 요청 속도와 크기 제한은 무엇입니까?

- 요청 속도: Chat Completions 기본값은 API 키당 분당 100회입니다. 상향은 https://router.pleum.ai/business 에서 문의하십시오.
- 요청 본문: 기본 50MB.
- 메시지 하나의 content 파트: 최대 1,500개.
- `max_tokens`: 생략하면 모델의 최대 출력까지 허용합니다. 모델 최대값보다 크면 낮춰서 처리합니다. 입력과 출력의 합이 컨텍스트 창을 넘으면 400입니다. 사전 예약 금액이 이 값에 따라 정해지므로 필요한 만큼만 지정하십시오.
- `temperature`: 0.0에서 2.0.
- 컨텍스트 길이: 모델의 `context_window`를 확인하십시오.

## 키별로 지출을 제한하려면 어떻게 합니까?

키에 일, 주, 월 크레딧 예산(`daily_budget_krw`, `weekly_budget_krw`, `monthly_budget_krw`)과 월 토큰 한도(`monthly_token_limit`), 허용 모델 목록을 설정할 수 있습니다. 일 예산은 최근 24시간, 주 예산은 최근 7일(UTC) 기준입니다. 자세한 내용은 [비용 관리](cost-control.md)를 보십시오.

잔액은 다음 요청으로 확인합니다.

```bash
curl https://apirouter.pleum.ai/v1/credits \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

충전 보유 한도는 https://router.pleum.ai/docs/limits 를 보십시오.

[English](../en/errors-and-limits.md)
