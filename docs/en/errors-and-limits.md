# Errors and limits

This page lists PleumRouter status codes, error bodies, retry advice, and request limits. Check the HTTP status first, then `error.code` or `detail`.

> Official docs: https://router.pleum.ai/docs/api/errors · https://router.pleum.ai/docs/limits

## What do the status codes mean?

| Code | Cause | What to do |
|---|---|---|
| 400 | Bad model ID, model parameter limit, model not allowed for the key | Read the message and fix the request |
| 401 | Missing, invalid, or expired key | Check key, header, and base URL |
| 402 | Not enough credits, budget or token limit reached, BYOK suspended | Check `error.code`, then top up or change key settings |
| 403 | IP allowlist, scope, missing consent, workspace limit, guardrail | Check key and account settings |
| 404 | Unknown model, usage record, or job ID | Check the ID |
| 409 | A request with the same `Idempotency-Key` is still running | Wait |
| 413 | Request body over the limit (50MB by default) | Send less |
| 415 | Unsupported image or mask type | Change the format |
| 422 | Request schema validation failed (400 on `/v1/messages`) | Read the locations and reasons in `detail` |
| 429 | Rate limit, or upstream limit | Retry after `Retry-After` |
| 502 | The request did not reach the API server | The body may not be JSON. Retry |
| 503 | Upstream error or temporarily unavailable | Check `retryable` |

## What does an error body look like?

It depends on the API format.

- `/v1/messages`: `{"type": "error", "error": {"type", "message"}}`
- `/v1beta`: `{"error": {"code", "message", "status"}}`
- Chat Completions, Responses, and others: `detail`, and on some responses also an OpenAI-compatible `error` object.

Example for insufficient credits (402). `message` is human-readable Korean text, so do not parse it.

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

For schema validation errors (422), `detail` is an array.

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

## Which error codes are common?

| Code | Status | Meaning and fix |
|---|---|---|
| `insufficient_credits` | 402 | Not enough credits. Top up |
| `request_exceeds_credits` | 402 | Balance cannot cover the maximum cost. Lower `max_tokens` or top up |
| `monthly_budget_exceeded` | 402 | Key daily, weekly, or monthly budget reached. Change key settings |
| `monthly_token_quota_exceeded` | 402 | Key monthly token limit reached |
| `guardrail_blocked` | 403 | Blocked by a guardrail policy. Change the content |
| `rate_limit_exceeded` | 429 | Too many requests |
| `concurrency_limit_exceeded` | 429 | Too many requests at once |
| `admission_busy` | 429 | Running requests are reserving balance. Retry shortly |
| `upstream_rate_limited` | 429 | All upstreams are rate limited |
| `upstream_unavailable` | 503 | Temporary upstream failure. Retry |
| `upstream_request_rejected` | 503 | Upstream rejected the request (`retryable=false`). Fix it or switch models |

The full list is at https://router.pleum.ai/docs/api/errors .

## What if a stream fails midway?

The HTTP status is already 200, so the error arrives as an SSE event. If `partial` is `true`, you pay only for what you received. This is a Chat Completions example.

```text
data: {"error": {"code": "upstream_error", "type": "api_error", "message": "...", "param": null, "partial": true}}

data: {"id":"chatcmpl-abc","object":"chat.completion.chunk","choices":[{"index":0,"delta":{},"finish_reason":"stop"}]}

data: {"choices":[],"usage":{"prompt_tokens":12,"completion_tokens":3,"total_tokens":15}}

data: [DONE]
```

That event has no `choices`, so check for an `error` field in your client.

## When should I retry?

Retry 429, and 503 with `retryable=true`, using exponential backoff of at least 1 second. Other 4xx errors, and 503 with `retryable=false`, will fail again until you change the request.

For text requests, the server already retries and falls back. It does not auto-retry image, video, or music generation.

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

The SDK retry does not read `retryable`, so it may retry a 503 that cannot succeed.

## What are the rate and size limits?

- Rate: Chat Completions defaults to 100 requests per minute per API key. Ask for more at https://router.pleum.ai/business .
- Request body: 50MB by default.
- Content parts in one message: up to 1,500.
- `max_tokens`: if omitted, the model's maximum output is allowed. A higher value is lowered to the maximum. If input plus output does not fit the context window, you get 400. The credit hold depends on this value, so set only what you need.
- `temperature`: 0.0 to 2.0.
- Context length: see the model's `context_window`.

## How do I cap spending per key?

A key can have daily, weekly, and monthly credit budgets (`daily_budget_krw`, `weekly_budget_krw`, `monthly_budget_krw`), a monthly token limit (`monthly_token_limit`), and an allowed model list. The daily budget covers the last 24 hours and the weekly budget the last 7 days (UTC). See [Cost control](cost-control.md).

Check your balance with this request.

```bash
curl https://apirouter.pleum.ai/v1/credits \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

For the prepaid balance cap, see https://router.pleum.ai/docs/limits .

[한국어](../ko/errors-and-limits.md)
