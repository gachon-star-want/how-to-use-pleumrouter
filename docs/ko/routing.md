# 라우팅

이 문서는 PleumRouter의 재시도·폴백 동작과 `:nitro`, Auto, 라우팅 정책, 프리셋, Fusion, 오케스트레이터로 요청 경로를 정하는 방법을 설명합니다. 재시도와 폴백은 별도 설정 없이 동작합니다.

> 공식 문서: https://router.pleum.ai/docs/features/retries-fallback · https://router.pleum.ai/docs/features/latency-routing · https://router.pleum.ai/docs/features/auto · https://router.pleum.ai/docs/features/routing-policies · https://router.pleum.ai/docs/api/routing-policies · https://router.pleum.ai/docs/features/presets · https://router.pleum.ai/docs/features/fusion · https://router.pleum.ai/docs/features/orchestrators

## 프로바이더 호출이 실패하면 어떻게 됩니까?

오류 종류에 따라 재시도하거나 다음 프로바이더로 넘어갑니다. 여러 프로바이더가 서빙하는 모델은 최저가 순 또는 개인 라우팅 설정 순으로 시도합니다.

| 실패 유형 | 동작 |
|---|---|
| 429 rate limit | 다른 프로바이더로 넘어갑니다. 남은 후보가 없으면 `Retry-After`와 함께 `429`를 반환합니다 |
| 5xx·네트워크 오류 | 일시 장애로 봅니다. 프로바이더가 하나인 모델은 짧게 기다린 뒤 재시도하고, 여러 곳이면 다음 프로바이더로 넘어갑니다 |
| 401·403 | 즉시 다음 프로바이더로 넘어갑니다 |
| 그 밖의 4xx | 다음 프로바이더에서 1회 시도합니다 |

- 프로바이더가 하나인 모델은 기본으로 2회 재시도합니다(총 3회). 여러 곳인 모델은 같은 곳을 재시도하지 않고 다음 후보로 넘어갑니다.
- 응답의 `provider` 필드가 실제 서빙처를 알려 줍니다. 과금은 그 프로바이더의 단가를 따릅니다.
- 스트리밍에서는 첫 토큰이 나가기 전에만 폴백합니다. 그 뒤의 실패는 `error` 이벤트(`partial: true`)로 끝나며 이미 전송된 토큰은 과금됩니다.

[오류와 한도](errors-and-limits.md)도 참고하십시오.

## 가장 빠른 프로바이더를 쓰려면 어떻게 합니까?

모델 ID 뒤에 `:nitro`를 붙이거나 `"provider": {"sort": "latency"}`를 보냅니다.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5:nitro",
    "messages": [{"role": "user", "content": "Quick answer please."}]
  }'
```

- 최근 60분 동안 실측한 응답시간에 최근 실패 페널티를 더해 순서를 정합니다.
- 표본이 부족하면 가격순과 같은 결과가 나올 수 있습니다.
- 느린 프로바이더는 제외되지 않고 뒤로 밀립니다. 폴백 대상으로는 남습니다.
- `provider.order`를 명시하면 속도 정렬보다 우선합니다.
- `:floor`는 반대입니다. `order`와 관계없이 최저가부터 시도합니다.

## 모델 선택을 맡기려면 어떻게 합니까?

`"model": "auto"`를 보냅니다. PleumRouter가 요청 종류(코드, 추론, 비전, 번역 등)를 분류해 그 분야에서 순위가 가장 높은 모델을 호출합니다.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "auto",
    "optimize_for": "balanced",
    "trace_id": "session-42",
    "messages": [{"role": "user", "content": "Write a Python function to dedupe a list."}]
  }'
```

- 순위는 PleumRouter 자체 트래픽, 주간 벤치마크 점수, 내장 매핑 순으로 정합니다.
- `optimize_for`: `quality`(기본값)는 순위 그대로, `balanced`는 최저가보다 훨씬 비싼 후보를 제외, `cost`는 가장 저렴한 후보를 고릅니다.
- `trace_id`를 보내면 같은 분야의 후속 요청은 마지막 요청 후 30분 동안 같은 모델을 씁니다.
- 실제로 사용된 모델의 요금을 냅니다. 라우팅 수수료는 없습니다.
- 선택된 모델이 비활성화되면 `general` 분야의 최상위 모델로 폴백합니다.

현재 상태는 `curl https://apirouter.pleum.ai/v1/routing-modes`로 확인합니다.

## 폴백·가중 분산 규칙은 어떻게 저장합니까?

라우팅 정책을 만들고 `"model": "policy/<slug>"`로 호출합니다(`orch/<slug>`도 됩니다). 정책 하나에 모델 1~10개를 담습니다.

| 타입 | 동작 |
|---|---|
| `fallback` | 등록 순서대로 시도합니다. `retries`(0~3)로 같은 항목을 반복합니다 |
| `weighted` | `weight`(1~10000) 비율로 분산합니다. 같은 `trace_id`는 항상 같은 항목을 고릅니다 |
| `latency` | 최근 1시간 실측 기준으로 빠른 항목부터 시도합니다 |

대시보드의 라우팅 정책 페이지나 API로 만듭니다. 관리 API는 `plm_` 키가 아니라 대시보드 세션 토큰으로 인증합니다.

```bash
curl https://apirouter.pleum.ai/v1/routing-policies \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "slug": "prod-chat",
    "display_name": "Prod Chat",
    "policy_type": "fallback",
    "entries": [
      {"model": "claude-sonnet-5", "retries": 1},
      {"model": "gpt-5.5"},
      {"model": "gpt-5.4-mini"}
    ]
  }'
```

호출은 API 키로 합니다.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "policy/prod-chat", "messages": [{"role": "user", "content": "Hello"}]}'
```

- 항목에는 자체 단가가 있는 실제 활성 모델만 넣을 수 있습니다. `auto`와 다른 정책은 넣을 수 없습니다.
- 요청 1건의 시도 횟수는 기본 6회까지입니다.
- 스트리밍에서는 첫 토큰 전에만 폴백하며 항목별 `retries`는 적용되지 않습니다.
- 목록은 `GET /v1/routing-policies`, 수정·삭제는 `PATCH`·`DELETE /v1/routing-policies/{policy_id}`를 사용합니다.

## 시스템 프롬프트와 파라미터를 재사용하려면 어떻게 합니까?

프리셋을 저장하고 `"model": "@preset/<slug>"`로 호출합니다.

```bash
curl https://apirouter.pleum.ai/v1/presets \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "slug": "terse-coder",
    "display_name": "Terse Coder",
    "system_prompt": "You are a terse coding assistant. Reply with code and minimal prose.",
    "model": "claude-sonnet-5",
    "params": {"temperature": 0.2, "max_tokens": 2048}
  }'

curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "@preset/terse-coder", "messages": [{"role": "user", "content": "Reverse a linked list in Python."}]}'
```

`params`에는 `temperature`, `max_tokens`, `top_p`, `frequency_penalty`, `presence_penalty`만 저장됩니다. 요청에 직접 넣은 값이 프리셋 값보다 우선합니다.

## 여러 모델에 한 번에 물으려면 어떻게 합니까?

`POST /v1/fusion`에 모델 2~4개를 보냅니다. PleumRouter 전용 엔드포인트이므로 OpenAI SDK가 아니라 HTTP로 직접 호출하십시오.

```bash
curl https://apirouter.pleum.ai/v1/fusion \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "models": ["gpt-5.5", "claude-sonnet-5"],
    "messages": [{"role": "user", "content": "Explain the CAP theorem in one paragraph."}],
    "fuse": true
  }'
```

응답의 `sources`에 모델별 답변, `fused_text`에 합친 답변, `total_cost_krw`에 총비용이 담깁니다. 모델 호출마다 과금되고 합성 단계도 따로 과금됩니다. 일부가 실패하면 해당 항목에 `error`가 담기고 호출은 `200`을 반환합니다. 합성 모델은 `fuse_model`로 지정합니다.

## 오케스트레이터는 무엇입니까? (베타)

`cascade`와 `parallel`이라는 추가 정책 타입입니다. 둘 다 **베타이며 기본으로 꺼져 있습니다.** 생성은 할 수 있지만 꺼진 타입을 호출하면 `400`을 반환합니다.

- `cascade`: 저가 모델부터 고가 모델 순으로 등록합니다. 난이도에 맞는 단계에서 시작하고 호출이 실패하면 위 단계로 올라갑니다. `response_check`를 켜면 답변이 비어 있거나 콘텐츠 필터에 걸린 경우에도 올라갑니다(비스트리밍만).
- `parallel`: 모든 모델을 동시에 호출합니다. `config`에 지정한 합성 모델이 답변을 합치며, 합성 모델이 없거나 합성이 실패하면 처음 성공한 답변을 반환합니다. `stream: true`는 `400`입니다.

```bash
curl https://apirouter.pleum.ai/v1/routing-policies \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "slug": "prod-cascade",
    "display_name": "Production cascade",
    "policy_type": "cascade",
    "entries": [{"model": "gpt-5.4-mini"}, {"model": "claude-sonnet-5"}],
    "config": {
      "cascade": {"hard_categories": ["code"], "response_check": true},
      "limits": {"max_total_attempts": 4, "max_cost_krw": 3000}
    }
  }'
```

`"model": "orch/prod-cascade"`로 호출합니다. 답변이 버려진 호출을 포함해 모든 하위 호출이 과금됩니다. 전체 설정은 [오케스트레이터 문서](https://router.pleum.ai/docs/features/orchestrators)에 있습니다.

[English](../en/routing.md)
