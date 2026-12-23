# 비용 관리

API 비용은 API 키 예산으로 상한을 걸고, 더 저렴한 모델과 캐싱으로 줄이며, 사용량 리포트로 추적합니다. 이 페이지는 그 설정 방법을 설명합니다.

> 공식 문서: https://router.pleum.ai/docs/guides/agent-cost-control · https://router.pleum.ai/docs/limits · https://router.pleum.ai/docs/api/usage

## 지출 상한은 어떻게 겁니까?

도구나 서비스마다 API 키를 따로 만들고 키별 예산을 설정합니다. [API Keys](https://router.pleum.ai/keys) 화면에서 설정하거나 API를 사용합니다. 기존 키는 `PATCH /v1/keys/{key_id}`로 바꿉니다.

```bash
# Key management uses a logged-in session token, not an API key
curl https://apirouter.pleum.ai/v1/keys \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "claude-code",
    "allowed_models": ["claude-sonnet-5", "gpt-5.4-mini"],
    "daily_budget_krw": 5000,
    "weekly_budget_krw": 20000,
    "monthly_budget_krw": 50000,
    "monthly_token_limit": 20000000
  }'
```

예시의 숫자는 예시일 뿐이므로 필요한 값으로 바꾸십시오. 예산 단위는 크레딧이며 원화 계정에서는 1크레딧이 1원입니다.

| 설정 | 기간 | 초과 시 |
|---|---|---|
| `daily_budget_krw` | 롤링 24시간 | `402` |
| `weekly_budget_krw` | 롤링 7일(UTC) | `402` |
| `monthly_budget_krw` | 달력 월(UTC) | `402` |
| `monthly_token_limit` | 달력 월(UTC), 입력+출력 토큰 합산 | `402 monthly_token_quota_exceeded` |
| `allowed_models` | 항상 | `400` |

사용액에 이번 호출의 예상 비용을 더한 값이 한도를 넘으면 거부합니다. 동시에 들어온 요청은 한도를 약간 넘길 수 있습니다. 선불 잔액이 부족해도 호출은 거부됩니다. 채팅 호출의 기본 요청 속도 제한은 API 키당 분당 100회이며 초과하면 `429`입니다. 상향은 [문의](https://router.pleum.ai/business)하십시오. 오류 대응은 [오류와 제한](errors-and-limits.md)을 참고하십시오.

## 더 저렴하게 호출하려면 어떻게 합니까?

작업에 맞는 작은 모델을 고르는 것이 첫 번째입니다. 모델별 단가는 [모델 목록](https://router.pleum.ai/models)과 `GET /v1/models`에서 비교하십시오.

여러 프로바이더가 제공하는 모델은 기본적으로 가격이 낮은 프로바이더부터 시도합니다. `:floor` 접미사는 라우팅 설정의 순서와 관계없이 항상 최저가부터 시도하게 합니다.

```bash
# :floor always tries the cheapest provider of this model first
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-5.4-mini:floor", "messages": [{"role": "user", "content": "Hello!"}]}'
```

모델 선택까지 맡기려면 `auto`와 `optimize_for: "cost"`를 사용합니다. 요금은 선택된 모델의 단가로 청구합니다.

```bash
# Auto picks a model for you; "cost" picks the cheapest candidate
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "auto", "optimize_for": "cost", "messages": [{"role": "user", "content": "Hello!"}]}'
```

자세한 내용은 [라우팅](routing.md)을 참고하십시오.

## 캐싱으로 줄일 수 있습니까?

같은 앞부분(시스템 프롬프트, 긴 문맥)을 반복해서 보내는 경우에 줄일 수 있습니다. 캐시 히트 토큰은 `usage.prompt_tokens_details.cached_tokens`로 확인합니다. 할인율은 프로바이더와 모델마다 다르며, 일부는 캐시 기록에 할증이 있습니다. 설정 방법은 [캐싱](caching.md)을 참고하십시오.

## 사용량은 어떻게 집계합니까?

`usage:read` 스코프가 있는 키로 `GET /v1/usage/report`를 호출합니다. 스코프가 없으면 `403`입니다. 리포트는 그 키만이 아니라 키 소유자 계정 전체의 사용량을 집계합니다. `usage:read`만 있는 키는 모델 호출이 거부되므로 리포팅 도구에 넘기기 좋습니다.

```bash
# The key needs the usage:read scope
curl "https://apirouter.pleum.ai/v1/usage/report?group_by=model&days=30" \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

| 파라미터 | 값 |
|---|---|
| `group_by` | `model`(기본), `provider`, `api_key`, `day`, `tag`, `user` |
| `days` | 1~365, 기본 30 |
| 필터 | `model`, `provider`, `api_key_id`, `outcome`, `is_byok` 등 |

터미널에서는 [CLI](tools/cli.md)를 사용할 수 있습니다.

```bash
npm install -g pleumrouter
pleum login
pleum usage --by tag --days 30
pleum balance
```

건별 내역은 대시보드의 사용량·로그 화면에서 확인하십시오.

## 기능·환경별로 비용을 나누려면 어떻게 합니까?

요청에 `tags`와 `user`를 붙인 뒤 `group_by=tag` 또는 `group_by=user`로 집계합니다. 태그는 최대 10개, 태그당 64자입니다. 본문과 헤더를 함께 보내면 본문이 우선합니다.

```python
import os

from openai import OpenAI

client = OpenAI(
    base_url="https://apirouter.pleum.ai/v1",
    api_key=os.environ["PLEUM_API_KEY"],
)

res = client.chat.completions.create(
    model="gpt-5.4-mini",
    messages=[{"role": "user", "content": "Hello!"}],
    # Up to 10 tags (64 chars each) and one end-user id (256 chars)
    extra_body={"tags": ["prod", "search-feature"], "user": "u-123"},
)
print(res.choices[0].message.content)
```

```bash
# Same attribution with headers, for tools where you cannot change the body
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "X-Pleum-Tags: prod,search-feature" \
  -H "X-Pleum-User: u-123" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-5.4-mini", "messages": [{"role": "user", "content": "Hello!"}]}'
```

## 함께 보기

- [과금과 결제](billing.md)
- [팀 관리](teams.md)
- [BYOK](byok.md)

[English](../en/cost-control.md)
