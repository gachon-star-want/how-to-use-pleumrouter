# 모델

이 문서는 PleumRouter에서 모델을 고르고, 모델 ID를 적고, 모델 목록 API를 읽는 방법을 설명합니다. 목록은 자주 바뀌므로 `GET /v1/models`나 [모델 페이지](https://router.pleum.ai/models)에서 확인하십시오.

> 공식 문서: https://router.pleum.ai/docs/guides/choose-model · https://router.pleum.ai/docs/api/models

## 모델은 어떤 방식으로 골라야 합니까?

먼저 카탈로그 ID를 직접 지정하십시오. 다른 방식은 필요할 때만 사용합니다.

| 원하는 것 | 보내는 값 | 설명 |
|---|---|---|
| 특정 모델 | `"model": "gpt-5.5"` | 이 문서 |
| 특정 프로바이더의 특정 모델 | `"model": "claude-sonnet-5@anthropic"` | 이 문서 |
| PleumRouter에 선택 맡기기 | `"model": "auto"` | [라우팅](routing.md) |
| 저장해 둔 폴백·가중 분산 규칙 | `"model": "policy/<slug>"` | [라우팅](routing.md) |
| 본인의 프로바이더 API 키 사용 | 같은 모델 ID | [BYOK](byok.md) |

## 사용 가능한 모델 목록은 어떻게 조회합니까?

`GET /v1/models`를 호출합니다. API 키가 필요 없습니다.

```bash
# All models
curl https://apirouter.pleum.ai/v1/models

# Only the IDs (needs jq)
curl -s https://apirouter.pleum.ai/v1/models | jq -r '.data[].id'

# Filter by provider
curl "https://apirouter.pleum.ai/v1/models?provider=anthropic"

# One model, with official sources and measured latency
curl "https://apirouter.pleum.ai/v1/models/gpt-5.5?locale=en"
```

쿼리 파라미터는 `provider`와 `locale`(`ko`, `en`, `es`, `zh`, `ja`, 기본값 `en`) 두 가지입니다. `locale`은 `description`과 `cost_basis`의 언어를 정합니다.

OpenAI Python SDK로는 다음과 같이 조회합니다.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://apirouter.pleum.ai/v1",
    api_key=os.environ["PLEUM_API_KEY"],  # plm_xxxxxxxxxxxxxxxx
)

for model in client.models.list():
    print(model.id)
```

## 응답 필드는 무엇을 뜻합니까?

자주 쓰는 필드는 다음과 같습니다.

| 필드 | 의미 |
|---|---|
| `id` | `model`에 넣는 값입니다 |
| `modality` | `text`, `image`, `video`, `audio`, `embedding`, `3d`, `systemone`, `moderation` 중 하나입니다 |
| `maker` | 모델을 만든 곳입니다. 호스팅하는 `provider`와 다릅니다 |
| `operations` | 실행할 수 있는 작업입니다. 예: `chat.generate`, `image.generate`, `embedding.create` |
| `context_window`, `max_output` | 토큰 한도입니다. `context_length`, `max_output_tokens`는 같은 값의 별칭입니다 |
| `input_modalities`, `output_modalities` | 이미지 입력은 `input_modalities`에 `image`가 있을 때만 가능합니다 |
| `supported_parameters` | 모델이 받는 OpenAI 방식 파라미터입니다. 텍스트가 아닌 모델은 빈 배열입니다 |
| `supports_thinking`, `thinking_forced` | 추론을 켜고 끌 수 있는지, 항상 켜져 있는지를 나타냅니다 |
| `input_price_usd`, `output_price_usd` | 프로바이더 정가(USD)입니다. `price_unit`이 `token`이면 1M 토큰당이고, 그 밖의 모델은 `price_unit`의 단위를 따릅니다 |
| `pricing`, `pricing_krw` | 토큰당 실효 단가(문자열)입니다. 토큰 과금 모델만 값이 있습니다 |
| `pricing_tiers`, `pricing_variants` | 입력 크기별·모달리티별 가격 구간입니다 |
| `providers` | 이 모델을 서빙하는 프로바이더별 항목입니다 |
| `billing_mode`, `cost_basis` | `billing_mode`는 `unit_price` 또는 `routed_payg`입니다. `cost_basis`는 `routed_payg` 항목이 무엇에 과금하는지 설명합니다 |

주의할 점은 세 가지입니다.

- 최상위 `provider`와 가격은 최저가 항목을 대표로 보여 줍니다. 프로바이더별 값은 `providers[]`에서 확인하십시오.
- `providers[].latency_ms`, `providers[].throughput_tps`는 목록 응답에서 `null`입니다. 단일 모델 조회에서 확인하십시오. 실측값이 없으면 단일 조회에서도 `null`입니다.
- `auto`처럼 `routed_payg`인 항목은 가격이 `0`으로 보입니다. 무료라는 뜻이 아닙니다. 실제로 사용된 모델의 요금을 냅니다.

현재 가격과 수수료는 [가격 페이지](https://router.pleum.ai/docs/pricing)에서 확인하십시오.

## 모델 ID는 어떻게 적습니까?

`GET /v1/models`의 `id`를 그대로 사용합니다. `openai/gpt-oss-120b`처럼 슬래시가 들어간 ID도 있습니다.

채팅 호출의 `model` 필드에는 다음 표기도 쓸 수 있습니다.

| 표기 | 예시 | 동작 |
|---|---|---|
| 프로바이더 고정 | `claude-sonnet-5@anthropic` | 해당 프로바이더만 사용합니다 |
| 속도 우선 | `claude-sonnet-5:nitro` | 실측 응답속도 순으로 시도합니다 |
| 최저가 우선 | `claude-sonnet-5:floor` | 가장 저렴한 프로바이더부터 시도합니다 |
| 패밀리 최신 | `mistral-medium-latest` | 해당 패밀리의 최신 릴리스로 해석합니다 |

고정할 수 있는 `provider` ID는 각 모델의 `providers[]`에 있습니다.

## OpenRouter 형식의 ID도 됩니까?

됩니다. `openai/gpt-5.5`처럼 벤더 접두사가 붙은 ID를 보내면 카탈로그 ID로 변환됩니다. 단, 해당 모델이 카탈로그에 있어야 합니다.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-5.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

- 일부 옛 벤더 형식 이름은 더 새로운 모델로 연결됩니다. 응답의 `model` 필드를 확인하거나 카탈로그 ID를 보내십시오.
- 단일 모델 조회 `GET /v1/models/{model_id}`에는 접두사 형식이 아니라 카탈로그 ID를 넣어야 합니다.

다른 차이점은 [OpenRouter에서 이전하기](migrate-from-openrouter.md)를 참고하십시오.

## 요청을 처리할 프로바이더는 어떻게 지정합니까?

요청 본문에 `provider` 객체를 넣습니다.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5",
    "provider": {"only": ["anthropic"]},
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

| 키 | 용도 |
|---|---|
| `order`, `only`, `ignore` | 시도 순서 지정, 일부만 허용, 제외 |
| `sort` | `price`, `latency`, `throughput`, `ttft`, `tps` 중 하나입니다. `order`가 있으면 무시됩니다 |
| `max_price` | 프로바이더 단가(1M 토큰당 USD)의 상한입니다 |
| `require_zdr`, `disallow_prompt_training`, `require_no_training`, `residency_in` | 데이터 처리 조건 필터입니다 |
| `quantization_only`, `quantization_exclude` | 양자화 필터입니다. 둘 다 보내면 400입니다 |
| `min_context`, `has` | 최소 컨텍스트 크기입니다. `has`는 `implicit-caching`만 받습니다 |

`allow_fallbacks`와 `require_parameters`는 받기만 하고 적용하지 않습니다. 프로바이더 하나만 쓰려면 `only`에 그 하나만 넣으십시오. 자세한 내용은 [Chat Completions 레퍼런스](https://router.pleum.ai/docs/api/chat-completions)에 있습니다.

[English](../en/models.md)
