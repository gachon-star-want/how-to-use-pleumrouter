# Cost control

Cap API spend with per-key budgets, lower it with cheaper models and caching, and track it with usage reports. This page shows how to set up each.

> Official docs: https://router.pleum.ai/docs/guides/agent-cost-control · https://router.pleum.ai/docs/limits · https://router.pleum.ai/docs/api/usage

## How do I cap spending?

Create one API key per tool or service and set budgets on each key. Use the [API Keys](https://router.pleum.ai/keys) page or the API. Change an existing key with `PATCH /v1/keys/{key_id}`.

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

The numbers are only examples. Budget values are in credits; on a KRW account 1 credit is KRW 1.

| Setting | Window | When exceeded |
|---|---|---|
| `daily_budget_krw` | Rolling 24 hours | `402` |
| `weekly_budget_krw` | Rolling 7 days (UTC) | `402` |
| `monthly_budget_krw` | Calendar month (UTC) | `402` |
| `monthly_token_limit` | Calendar month (UTC), input plus output tokens | `402 monthly_token_quota_exceeded` |
| `allowed_models` | Always | `400` |

A call is rejected when spend in the window plus its estimated cost would exceed the cap. Concurrent requests can exceed a cap slightly. Calls are also rejected when your prepaid balance is too low. The default chat rate limit is 100 requests per minute per API key (`429` beyond that); [ask](https://router.pleum.ai/business) to raise it. See [errors and limits](errors-and-limits.md).

## How do I make calls cheaper?

First, pick a smaller model that fits the task. Compare prices on the [models page](https://router.pleum.ai/models) or with `GET /v1/models`.

For models served by several providers, cheaper providers are tried first by default. The `:floor` suffix always tries the cheapest provider first, whatever order your routing preferences set.

```bash
# :floor always tries the cheapest provider of this model first
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-5.4-mini:floor", "messages": [{"role": "user", "content": "Hello!"}]}'
```

To let PleumRouter choose the model, use `auto` with `optimize_for: "cost"`. You pay the price of the model that was chosen.

```bash
# Auto picks a model for you; "cost" picks the cheapest candidate
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "auto", "optimize_for": "cost", "messages": [{"role": "user", "content": "Hello!"}]}'
```

See [routing](routing.md) for details.

## Can caching reduce cost?

Yes, when you send the same prefix (system prompt, long context) repeatedly. Cache hits show up in `usage.prompt_tokens_details.cached_tokens`. Discounts differ by provider and model, and some charge extra for cache writes. See [caching](caching.md).

## How do I report usage?

Call `GET /v1/usage/report` with a key that has the `usage:read` scope. Other keys get `403`. The report covers the key owner's whole account, not only that key. A key with only `usage:read` cannot call models, so it is safe to hand to a reporting tool.

```bash
# The key needs the usage:read scope
curl "https://apirouter.pleum.ai/v1/usage/report?group_by=model&days=30" \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

| Parameter | Values |
|---|---|
| `group_by` | `model` (default), `provider`, `api_key`, `day`, `tag`, `user` |
| `days` | 1 to 365, default 30 |
| Filters | `model`, `provider`, `api_key_id`, `outcome`, `is_byok` and others |

From a terminal, use the [CLI](tools/cli.md).

```bash
npm install -g pleumrouter
pleum login
pleum usage --by tag --days 30
pleum balance
```

For individual requests, use the usage and log screens in the dashboard.

## How do I split cost by feature or environment?

Add `tags` and `user` to requests, then report with `group_by=tag` or `group_by=user`. You can send up to 10 tags of 64 characters each. If you send both body fields and headers, the body wins.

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

## See also

- [Billing and payments](billing.md)
- [Teams](teams.md)
- [BYOK](byok.md)

[한국어](../ko/cost-control.md)
