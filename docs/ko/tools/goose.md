# Goose

Goose를 PleumRouter에 연결하는 방법입니다. 환경변수를 설정하고 모델 ID를 `openai/<model-id>` 형식으로 지정합니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/goose

## 무엇이 필요합니까?

[API 키](https://router.pleum.ai/keys) 메뉴에서 만든 `plm_` 키와 크레딧 잔액, 그리고 Goose가 필요합니다. 아래 코드의 `plm_xxxxxxxxxxxxxxxx`는 자리표시자이므로 실제 키로 바꾸십시오.

## Goose는 어떻게 설치합니까?

```bash
curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash
```

## 어떻게 설정합니까?

`OPENAI_HOST`는 `/v1`이 없는 주소이고 경로는 `OPENAI_BASE_PATH`에 따로 적습니다.

```bash
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

# set the model with "goose configure" or in ~/.config/goose/config.yaml
#   GOOSE_PROVIDER: openai
#   GOOSE_MODEL: openai/gpt-5.5
```

## `pleum` CLI로 실행할 수 있습니까?

있습니다. 환경변수는 CLI가 설정합니다. 모델은 Goose 자체 설정에서 `openai/<model-id>`로 지정해야 합니다.

```bash
pleum launch goose
```

## 연결됐는지 어떻게 확인합니까?

Goose 세션에서 짧은 질문을 보내 응답이 오면 연결된 것입니다. 요청 비용은 [대시보드](https://router.pleum.ai/dashboard)의 사용 내역에서 확인합니다. 응답 헤더를 볼 수 있으면(curl은 `-i` 옵션) `X-Request-Id` 값으로 `GET /v1/generation?id=…`를 API 키와 함께 호출해 조회할 수도 있습니다. 도구와 키를 나눠서 점검하려면 먼저 아래 명령을 실행하십시오.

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

[English](../../en/tools/goose.md)
