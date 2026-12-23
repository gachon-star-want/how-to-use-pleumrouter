# 프롬프트 캐싱

프롬프트 캐싱은 반복해서 보내는 입력의 비용을 낮춥니다. PleumRouter는 Anthropic 모델의 멀티턴 호출에 캐시 표시를 자동으로 넣고, OpenAI, Google, DeepSeek 같은 프로바이더는 자체적으로 캐싱합니다.

> 공식 문서: https://router.pleum.ai/docs/features/auto-caching · https://router.pleum.ai/docs/api/chat-completions

## 코드를 바꿔야 합니까?

대부분 바꿀 필요가 없습니다. Anthropic 모델에 멀티턴으로 호출하면 PleumRouter가 캐시 분기점을 넣습니다. 기본으로 켜져 있습니다.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5@anthropic",
    "messages": [
      {"role": "system", "content": "<long system prompt, 4000+ characters>"},
      {"role": "user", "content": "First question about the document."},
      {"role": "assistant", "content": "..."},
      {"role": "user", "content": "Follow-up question."}
    ]
  }'
```

## 자동 주입은 언제 동작합니까?

다음 조건을 모두 만족할 때만 동작합니다.

- Anthropic이 직접 요청을 처리해야 합니다. Claude 모델에는 다른 프로바이더도 있을 수 있으므로, 필요하면 `@anthropic`으로 고정하십시오.
- 대화에 `assistant` 메시지가 이미 있어야 합니다. 캐시 기록은 일반 입력보다 비싸기 때문에 첫 턴에는 넣지 않습니다.
- 요청 어디에도 `cache_control`을 직접 넣지 않아야 합니다.
- 텍스트가 충분히 길어야 합니다(4,000자 기준, 아래 참고).

분기점은 최대 두 곳입니다.

| 분기점 | 넣는 조건 |
|---|---|
| 시스템 프롬프트의 마지막 블록 | 시스템 프롬프트가 4,000자 이상 |
| 뒤에서 두 번째 user 메시지의 마지막 블록 | 시스템 프롬프트와 그 메시지까지의 모든 메시지를 합쳐 4,000자 이상 |

## 첫 턴부터 캐싱하려면 어떻게 합니까?

content 파트에 `cache_control`을 넣습니다. 넣은 표시가 그대로 적용되고 자동 주입은 동작하지 않습니다.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5@anthropic",
    "messages": [
      {
        "role": "system",
        "content": [
          {
            "type": "text",
            "text": "<large reusable context: docs, schema, instructions>",
            "cache_control": {"type": "ephemeral"}
          }
        ]
      },
      {"role": "user", "content": "Answer based on the context above."}
    ]
  }'
```

## 캐시가 적중했는지 어떻게 확인합니까?

응답의 `usage`를 확인합니다.

```json
{
  "usage": {
    "prompt_tokens": 12480,
    "completion_tokens": 210,
    "prompt_tokens_details": {"cached_tokens": 11900},
    "cache_creation_input_tokens": 0
  }
}
```

`cached_tokens`는 캐시에서 읽은 토큰이고, `cache_creation_input_tokens`는 캐시에 기록한 토큰입니다.

## 캐시 입력은 어떻게 과금됩니까?

| 프로바이더 | 캐시 방식 | 과금 |
|---|---|---|
| Anthropic | 캐시 표시(자동 또는 직접) | 읽기는 할인되고, 쓰기는 일반 입력보다 비쌉니다 |
| OpenAI, Google, Vertex AI, DeepSeek | 프로바이더 자체 자동 캐시 | 읽기는 할인됩니다. 쓰기 할증은 없으나 OpenAI GPT-5.6 이후 모델은 예외입니다 |
| 그 밖의 OpenAI 호환 | 프로바이더 자체 자동 캐시 | 캐시 단가를 공개한 모델만 할인됩니다 |

현재 요율은 [가격 페이지](https://router.pleum.ai/docs/pricing)에서 확인하십시오. 공개된 모델은 `GET /v1/models`의 `providers[].cache_read_usd`와 `pricing_tiers`에도 표시됩니다. [비용 관리](cost-control.md)도 참고하십시오.

[English](../en/caching.md)
