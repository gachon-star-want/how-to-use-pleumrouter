# Prompt caching

Prompt caching lowers the cost of input you send again and again. PleumRouter adds cache markers for Anthropic models on multi-turn calls, and providers such as OpenAI, Google and DeepSeek cache on their own.

> Official docs: https://router.pleum.ai/docs/features/auto-caching · https://router.pleum.ai/docs/api/chat-completions

## Do I need to change my code?

Usually not. On a multi-turn call to an Anthropic model, PleumRouter inserts the cache breakpoints for you. It is on by default.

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

## When does automatic injection happen?

Only when all of these are true:

- The request is served by Anthropic itself. Claude models can also have other providers, so pin `@anthropic` if you need this.
- The conversation already has an `assistant` message. Nothing is added on the first turn, because a cache write costs more than normal input.
- You did not set `cache_control` anywhere yourself.
- The text is long enough (4,000 characters, see below).

There are at most two breakpoints:

| Breakpoint | Added when |
|---|---|
| Last block of the system prompt | The system prompt is at least 4,000 characters |
| Last block of the second-to-last user message | The system prompt and all messages up to that one total at least 4,000 characters |

## How do I cache from the first turn?

Add `cache_control` to a content part. Your markers are used as they are, and automatic injection stays out.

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

## How do I know the cache was used?

Look at `usage` in the response.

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

`cached_tokens` is what was read from the cache. `cache_creation_input_tokens` is what was written.

## How is cached input billed?

| Provider | How caching works | Billing |
|---|---|---|
| Anthropic | Markers (automatic or yours) | Reads are discounted, writes cost more than normal input |
| OpenAI, Google, Vertex AI, DeepSeek | The provider's own automatic caching | Reads are discounted. No write surcharge, except OpenAI GPT-5.6 and later models |
| Other OpenAI-compatible | The provider's own automatic caching | Discounted only where the model publishes a cache price |

Current rates are on the [pricing page](https://router.pleum.ai/docs/pricing). `GET /v1/models` also shows `providers[].cache_read_usd` and `pricing_tiers` where they are published. See also [Cost control](cost-control.md).

[한국어](../ko/caching.md)
