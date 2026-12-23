# Migrate from OpenRouter to PleumRouter

For OpenAI-compatible calls, you move over by changing `base_url` and the API key. The steps below list what to change and what may behave differently.

> Official docs: https://router.pleum.ai/docs/migration/openrouter · https://router.pleum.ai/docs/guides/openrouter-alternative

## What do I need to change?

| Item | OpenRouter | PleumRouter |
| --- | --- | --- |
| Base URL | `https://openrouter.ai/api/v1` | `https://apirouter.pleum.ai/v1` |
| API key | `sk-or-...` | `plm_...` |
| Auth header | `Authorization: Bearer` | `Authorization: Bearer` |
| App identity headers | `HTTP-Referer`, `X-Title` | `HTTP-Referer`, `X-Title` (optional) |
| Model ID | `vendor/model` | Short ID. Vendor-prefixed form is converted too |

## Step 1: Create a key and add credits

[Sign up](https://router.pleum.ai/signup), create a key on the [API Keys page](https://router.pleum.ai/keys) and store it in `PLEUM_API_KEY`. Payment is by prepaid KRW credits. [Billing](billing.md)

## Step 2: Change the base URL and key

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

TypeScript works the same way.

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

## Step 3: Check model IDs

OpenRouter-style IDs are converted automatically, and short IDs work too.

| OpenRouter style ID | Catalog ID |
| --- | --- |
| `openai/gpt-5.5` | `gpt-5.5` |
| `anthropic/claude-haiku-4-5` | `claude-haiku-4-5` |
| `x-ai/grok-4.3` | `grok-4.3` |
| `meta-llama/llama-4-scout` | `llama-4-scout-17b` |

Not every OpenRouter ID exists here. The model list shows short IDs, and the single lookup `GET /v1/models/openai/gpt-5.5` returns 404. Check the list for your models first.

```bash
# The model list is public.
curl https://apirouter.pleum.ai/v1/models
```

## Step 4: Send a test request

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -H "HTTP-Referer: https://example.com" \
  -H "X-Title: My App" \
  -d '{ "model": "openai/gpt-5.5", "messages": [{ "role": "user", "content": "Hello" }] }'
```

`HTTP-Referer` and `X-Title` use the same names, so existing settings can stay. Each is cut at 200 characters, saved on the usage log and used for the public app leaderboard. Only the scheme and host of `HTTP-Referer` are kept, without path or query.

## What may behave differently?

- **Parameters:** the `reasoning` object, the `web` entry in `plugins` (only `id` and `max_results`), `provider` routing options and the `:floor` and `:nitro` model suffixes are supported. Do not assume other suffixes or options unless the [API docs](https://router.pleum.ai/docs/api/chat-completions) list them.
- **Accepted but not applied:** `provider.allow_fallbacks`, `provider.require_parameters`, `provider.max_price.request` and `provider.max_price.image` are accepted without error but do not affect routing. To use one provider only, list just that one in `provider.only`.
- **Rejected or ignored parameters:** `n` greater than 1 or `web_search_options` returns 422. Unknown top-level keys are ignored and named in the `X-Pleum-Ignored-Params` response header.
- **Pinning a provider:** you can use `model@provider`. [Routing](routing.md)
- **Not offered:** legacy `/v1/completions`, `/v1/batches`, `/v1/audio/translations` and raw provider pass-through.
- **Cost reporting:** the last streaming chunk includes `usage` and the KRW `cost`.
- **Errors:** low credit returns 402. The error `message` is in Korean, so branch on the HTTP status and `error.code`. [Errors and limits](errors-and-limits.md)
- **Rate limit:** chat allows 100 requests per minute per API key by default.
- **PII masking:** it is a per-key setting, on by default, so request text can change. [Security and privacy](security-and-privacy.md)
- **Data location:** servers are in Malaysia, and the processing country differs by model.

## When is it better to stay on OpenRouter?

If paying in US dollars with a foreign card is easy for you and you do not need KRW payment or Korean tax invoices, staying avoids any switching cost. Models, features and prices differ between services. PleumRouter currently serves the South Korean market (KRW payments). See the [pricing docs](https://router.pleum.ai/docs/pricing) for fees.

[한국어](../ko/migrate-from-openrouter.md)
