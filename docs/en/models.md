# Models

This page shows how to pick a model on PleumRouter, how to write its ID, and how to read the model list API. The list itself changes often, so read it from `GET /v1/models` or the [models page](https://router.pleum.ai/models).

> Official docs: https://router.pleum.ai/docs/guides/choose-model · https://router.pleum.ai/docs/api/models

## Which way should I choose a model?

Start with a catalog ID. Use one of the other options only when you need it.

| You want | Send | Details |
|---|---|---|
| A specific model | `"model": "gpt-5.5"` | this page |
| A specific model on a specific provider | `"model": "claude-sonnet-5@anthropic"` | this page |
| PleumRouter to pick for you | `"model": "auto"` | [Routing](routing.md) |
| A saved fallback or weighted rule | `"model": "policy/<slug>"` | [Routing](routing.md) |
| Your own provider API key | the same model IDs | [BYOK](byok.md) |

## How do I list the available models?

Call `GET /v1/models`. It needs no API key.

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

The only query parameters are `provider` and `locale` (`ko`, `en`, `es`, `zh`, `ja`; default `en`). `locale` sets the language of `description` and `cost_basis`.

The same call with the OpenAI Python SDK:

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

## What do the fields in the response mean?

The most useful fields are these.

| Field | Meaning |
|---|---|
| `id` | The value to put in `model` |
| `modality` | `text`, `image`, `video`, `audio`, `embedding`, `3d`, `systemone` or `moderation` |
| `maker` | The lab that made the model. It is different from `provider`, which hosts it |
| `operations` | What the model can run, such as `chat.generate`, `image.generate`, `embedding.create` |
| `context_window`, `max_output` | Token limits. `context_length` and `max_output_tokens` are aliases |
| `input_modalities`, `output_modalities` | Image input works only if `input_modalities` includes `image` |
| `supported_parameters` | OpenAI-style parameters the model accepts. Empty for non-text models |
| `supports_thinking`, `thinking_forced` | Whether reasoning can be toggled, or is always on |
| `input_price_usd`, `output_price_usd` | Provider list price in USD. Per 1M tokens when `price_unit` is `token`; other models use the unit in `price_unit` |
| `pricing`, `pricing_krw` | Effective price per token, as strings. Token-billed models only |
| `pricing_tiers`, `pricing_variants` | Price steps by input size or by modality |
| `providers` | One entry per provider that serves this model |
| `billing_mode`, `cost_basis` | `billing_mode` is `unit_price` or `routed_payg`. `cost_basis` explains what a `routed_payg` entry charges for |

Three things to watch:

- The top-level `provider` and prices describe the cheapest offering. Read `providers[]` for each provider.
- `providers[].latency_ms` and `providers[].throughput_tps` are `null` in the list. Read them from the single-model response. They stay `null` when there is no measurement.
- A `routed_payg` entry such as `auto` shows a price of `0`. That does not mean free. You pay for the model that is actually used.

Current prices and fees are on the [pricing page](https://router.pleum.ai/docs/pricing).

## How do I write a model ID?

Use the `id` from `GET /v1/models`, exactly as listed. Some IDs contain a slash, for example `openai/gpt-oss-120b`.

These extra forms work in the `model` field of chat calls:

| Form | Example | Effect |
|---|---|---|
| Provider pin | `claude-sonnet-5@anthropic` | Uses only that provider |
| Fastest provider | `claude-sonnet-5:nitro` | Orders providers by measured speed |
| Cheapest provider | `claude-sonnet-5:floor` | Tries the cheapest provider first |
| Latest in a family | `mistral-medium-latest` | Resolves to the newest release of that family |

The `provider` IDs you can pin are listed in each model's `providers[]`.

## Do OpenRouter-style IDs work?

Yes. You can send an ID with a vendor prefix, such as `openai/gpt-5.5`, and it is converted to the catalog ID, as long as the model is in the catalog.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-5.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

- Some older vendor-style names are mapped to a newer model. Check the `model` field of the response, or send the catalog ID.
- The single-model endpoint `GET /v1/models/{model_id}` expects the catalog ID, not the prefixed form.

See [Migrate from OpenRouter](migrate-from-openrouter.md) for the other differences.

## How do I control which provider serves a request?

Add a `provider` object to the request body.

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

| Key | Use |
|---|---|
| `order`, `only`, `ignore` | Set the order, allow only some, or exclude providers |
| `sort` | `price`, `latency`, `throughput`, `ttft` or `tps`. Ignored when `order` is set |
| `max_price` | Upper limit on the provider rate (USD per 1M tokens) |
| `require_zdr`, `disallow_prompt_training`, `require_no_training`, `residency_in` | Data handling filters |
| `quantization_only`, `quantization_exclude` | Quantization filters. Sending both returns 400 |
| `min_context`, `has` | Minimum context size; `has` accepts only `implicit-caching` |

`allow_fallbacks` and `require_parameters` are accepted but not applied. To use a single provider, list only that one in `only`. Full details are in the [chat completions reference](https://router.pleum.ai/docs/api/chat-completions).

[한국어](../ko/models.md)
