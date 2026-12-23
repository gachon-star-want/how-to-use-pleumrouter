# Cline · Roo Code · Kilo Code

Cline, Roo Code, Kilo Code를 PleumRouter에 연결하는 방법입니다. 세 도구 모두 API Provider를 OpenAI Compatible로 두고 같은 값을 넣습니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/cline · https://router.pleum.ai/docs/cookbook/roo · https://router.pleum.ai/docs/cookbook/kilo

## 무엇이 필요합니까?

[API 키](https://router.pleum.ai/keys) 메뉴에서 만든 `plm_` 키와 크레딧 잔액, 그리고 Cline, Roo Code, Kilo Code 중 사용할 확장이 필요합니다. 아래 코드의 `plm_xxxxxxxxxxxxxxxx`는 자리표시자이므로 실제 키로 바꾸십시오.

## 어떻게 설정합니까?

확장 설정에서 API Provider로 `OpenAI Compatible`(또는 `OpenAI`)을 고르고 아래 값을 넣습니다.

```text
API Provider : OpenAI Compatible
Base URL     : https://apirouter.pleum.ai/v1
API Key      : plm_xxxxxxxxxxxxxxxx
Model ID     : gpt-5.5
```

- OpenRouter 전용 항목은 고르지 마십시오. openrouter.ai 주소를 사용하므로 `plm_` 키로는 실패합니다.
- Base URL 끝에 `/chat/completions`를 붙이지 마십시오.
- Kilo Code에서 모델 목록이 채워지지 않으면 모델 ID를 직접 입력하십시오.

터미널용 Cline CLI는 `pleum launch` 대상이 아닙니다. 확장 설정 화면을 사용하십시오.

## 연결됐는지 어떻게 확인합니까?

확장의 채팅 창에서 짧은 질문을 보내 응답이 오면 연결된 것입니다. 요청 비용은 [대시보드](https://router.pleum.ai/dashboard)의 사용 내역에서 확인합니다. 응답 헤더를 볼 수 있으면(curl은 `-i` 옵션) `X-Request-Id` 값으로 `GET /v1/generation?id=…`를 API 키와 함께 호출해 조회할 수도 있습니다. 도구와 키를 나눠서 점검하려면 먼저 아래 명령을 실행하십시오.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

## 자주 나는 오류는 무엇입니까?

| 증상 | 조치 |
|---|---|
| `401 Unauthorized` | 키가 틀렸거나 비활성입니다. `plm_` 키를 다시 복사하십시오. 다른 서비스의 키가 아닌지 확인하십시오. |
| `402 Payment Required` | 크레딧이 부족하거나 키의 일·주·월 예산 또는 월 토큰 한도를 다 썼습니다. 충전하거나 키의 한도를 확인하십시오. |
| `404 Not Found` | base URL 경로가 틀렸습니다. OpenAI 호환 주소는 `/v1`까지입니다. `/chat/completions`를 직접 붙이지 마십시오. |
| `429 Too Many Requests` | 키의 분당 요청 한도, 계정의 동시 요청 한도, 모델 공급자 한도 중 하나를 넘었습니다. `Retry-After` 헤더가 있으면 그만큼 기다리고, 병렬 실행 수를 줄이십시오. |
| `400` (지원하지 않는 모델) | 모델 ID가 틀렸거나 키의 허용 모델 목록에 없습니다. [모델 목록](https://router.pleum.ai/models)이나 `GET /v1/models`의 ID를 그대로 쓰십시오. |

자세한 내용은 [오류와 한도](../errors-and-limits.md)를 보십시오.

[English](../../en/tools/cline-roo-kilo.md)
