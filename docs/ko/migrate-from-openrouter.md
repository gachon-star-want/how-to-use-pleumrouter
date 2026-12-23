# OpenRouter에서 PleumRouter로 이전하기

OpenAI 호환 호출은 `base_url`과 API 키를 바꾸면 옮길 수 있습니다. 아래에서 바꿀 항목과 다르게 동작할 수 있는 부분을 순서대로 확인합니다.

> 공식 문서: https://router.pleum.ai/docs/migration/openrouter · https://router.pleum.ai/docs/guides/openrouter-alternative

## 무엇을 바꿔야 합니까?

| 항목 | OpenRouter | PleumRouter |
| --- | --- | --- |
| base URL | `https://openrouter.ai/api/v1` | `https://apirouter.pleum.ai/v1` |
| API 키 | `sk-or-...` | `plm_...` |
| 인증 헤더 | `Authorization: Bearer` | `Authorization: Bearer` |
| 앱 식별 헤더 | `HTTP-Referer`, `X-Title` | `HTTP-Referer`, `X-Title`(선택) |
| 모델 ID | `vendor/model` | 짧은 ID. 벤더 접두사 형식도 변환 |

## 1단계: 키를 발급하고 크레딧을 준비합니다

[가입](https://router.pleum.ai/signup)한 뒤 [API 키 페이지](https://router.pleum.ai/keys)에서 키를 발급하고 환경변수 `PLEUM_API_KEY`에 저장하십시오. 결제는 원화 선불 크레딧입니다. [결제 안내](billing.md)

## 2단계: base URL과 키를 바꿉니다

```python
import os
from openai import OpenAI

# Before (OpenRouter)
# client = OpenAI(api_key=os.environ["OPENROUTER_API_KEY"],
#                 base_url="https://openrouter.ai/api/v1")

# After (PleumRouter)
client = OpenAI(
    api_key=os.environ["PLEUM_API_KEY"],
    base_url="https://apirouter.pleum.ai/v1",
)

resp = client.chat.completions.create(
    model="gpt-5.5",
    messages=[{"role": "user", "content": "Hello"}],
)
print(resp.choices[0].message.content)
```

TypeScript도 같습니다.

```ts
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.PLEUM_API_KEY,
  baseURL: "https://apirouter.pleum.ai/v1",
});

const resp = await client.chat.completions.create({
  model: "gpt-5.5",
  messages: [{ role: "user", content: "Hello" }],
});
console.log(resp.choices[0].message.content);
```

## 3단계: 모델 ID를 확인합니다

OpenRouter 형식 ID를 그대로 보내도 자동으로 변환하며 짧은 ID도 쓸 수 있습니다.

| OpenRouter style ID | Catalog ID |
| --- | --- |
| `openai/gpt-5.5` | `gpt-5.5` |
| `anthropic/claude-haiku-4-5` | `claude-haiku-4-5` |
| `x-ai/grok-4.3` | `grok-4.3` |
| `meta-llama/llama-4-scout` | `llama-4-scout-17b` |

모든 OpenRouter ID가 있는 것은 아닙니다. 모델 목록은 짧은 ID로 표시되며, 단건 조회 `GET /v1/models/openai/gpt-5.5`는 404를 반환합니다. 사용할 모델이 있는지 목록에서 먼저 확인하십시오.

```bash
# The model list is public.
curl https://apirouter.pleum.ai/v1/models
```

## 4단계: 테스트 요청을 보냅니다

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -H "HTTP-Referer: https://example.com" \
  -H "X-Title: My App" \
  -d '{ "model": "openai/gpt-5.5", "messages": [{ "role": "user", "content": "Hello" }] }'
```

`HTTP-Referer`와 `X-Title`은 같은 이름을 쓰므로 기존 설정을 그대로 둘 수 있습니다. 값은 각각 200자에서 잘리고 사용 기록에 저장되며 공개 앱 랭킹에 쓰입니다. `HTTP-Referer`는 경로와 쿼리를 뺀 주소(스킴과 호스트)만 저장합니다.

## 다르게 동작할 수 있는 부분은 무엇입니까?

- **파라미터:** `reasoning` 객체, `plugins`의 `web`(`id`, `max_results`만 지원), `provider` 라우팅 옵션, 모델 ID 접미사 `:floor`·`:nitro`를 지원합니다. 다른 접미사나 옵션은 [API 문서](https://router.pleum.ai/docs/api/chat-completions)에서 확인되지 않으면 가정하지 마십시오.
- **받지만 적용하지 않는 옵션:** `provider.allow_fallbacks`, `provider.require_parameters`, `provider.max_price.request`, `provider.max_price.image`는 오류 없이 받지만 라우팅에 반영하지 않습니다. 한 프로바이더만 쓰려면 `provider.only`에 하나만 지정하십시오.
- **거절·무시되는 파라미터:** `n`이 1보다 크거나 `web_search_options`를 보내면 422입니다. 인식하지 못한 최상위 키는 무시되고 이름이 응답 헤더 `X-Pleum-Ignored-Params`에 표시됩니다.
- **프로바이더 고정:** `model@provider` 형식을 쓸 수 있습니다. [라우팅 안내](routing.md)
- **지원하지 않는 API:** 레거시 `/v1/completions`, `/v1/batches`, `/v1/audio/translations`, 프로바이더 원시 경로 pass-through는 제공하지 않습니다.
- **비용 표시:** 스트리밍 마지막 청크에 `usage`와 원화 비용 `cost`가 포함됩니다.
- **오류:** 크레딧이 부족하면 402를 반환합니다. 오류의 `message`는 한국어이므로 코드에서는 HTTP 상태와 `error.code`를 사용하십시오. [에러와 한도](errors-and-limits.md)
- **호출 제한:** 채팅은 API 키당 기본 분당 100회입니다.
- **개인정보 마스킹:** API 키별 설정이고 기본으로 켜져 있어 요청 텍스트가 바뀔 수 있습니다. [보안과 개인정보](security-and-privacy.md)
- **데이터 위치:** 서버는 말레이시아에 있고 모델별 처리 국가는 다릅니다.

## 어떤 경우에는 OpenRouter를 그대로 쓰는 편이 낫습니까?

해외 카드의 달러 결제에 불편이 없고 원화 결제와 세금계산서가 필요하지 않다면, 지금 쓰는 OpenRouter를 유지하는 편이 전환 비용이 없습니다. 지원 모델, 기능, 가격은 서비스마다 다릅니다. PleumRouter는 현재 대한민국 시장(원화 결제)을 대상으로 합니다. 요금은 [요금 문서](https://router.pleum.ai/docs/pricing)를 확인하십시오.

[English](../en/migrate-from-openrouter.md)
