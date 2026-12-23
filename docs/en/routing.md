# Routing

This page covers how PleumRouter retries and falls back, and how you can steer a request with `:nitro`, Auto, routing policies, presets, Fusion and orchestrators. Retries and fallback work with no setup.

> Official docs: https://router.pleum.ai/docs/features/retries-fallback · https://router.pleum.ai/docs/features/latency-routing · https://router.pleum.ai/docs/features/auto · https://router.pleum.ai/docs/features/routing-policies · https://router.pleum.ai/docs/api/routing-policies · https://router.pleum.ai/docs/features/presets · https://router.pleum.ai/docs/features/fusion · https://router.pleum.ai/docs/features/orchestrators

## What happens when a provider fails?

PleumRouter retries or moves to the next provider, depending on the error. Models served by several providers are tried cheapest first, or in your routing preference order.

| Failure | Behavior |
|---|---|
| 429 rate limit | Moves to another provider. If none is left, returns `429` with `Retry-After` |
| 5xx or network error | Treated as temporary. A single-provider model is retried after a short wait; otherwise the next provider is tried |
| 401 or 403 | Moves to the next provider at once |
| Other 4xx | One attempt on the next provider |

- A model with one provider is retried twice by default (3 attempts). A model with several providers moves to the next one without retrying the same one.
- The `provider` field of the response shows who served it. Billing uses that provider's price.
- In streaming, fallback happens only before the first token. After that, the stream ends with an `error` event (`partial: true`) and the tokens already sent are billed.

See [Errors and limits](errors-and-limits.md).

## How do I get the fastest provider?

Add `:nitro` to the model ID, or send `"provider": {"sort": "latency"}`.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5:nitro",
    "messages": [{"role": "user", "content": "Quick answer please."}]
  }'
```

- The order uses response times measured over the last 60 minutes, plus a penalty for recent failures.
- With too few samples, the result can be the same as price order.
- Slow providers are moved down, not removed. They still serve as fallbacks.
- An explicit `provider.order` wins over speed sorting.
- `:floor` does the opposite: cheapest first, whatever `order` says.

## How do I let PleumRouter choose the model?

Send `"model": "auto"`. PleumRouter classifies the request (code, reasoning, vision, translation and so on) and calls the highest-ranked model for that kind of work.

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

- Ranking uses PleumRouter's own traffic first, then weekly benchmark scores, then a built-in map.
- `optimize_for`: `quality` (default) follows the ranking, `balanced` drops candidates that cost far more than the cheapest, `cost` picks the cheapest candidate.
- With a `trace_id`, later requests of the same kind keep the same model for 30 minutes after the last request.
- You pay the price of the model that was used. There is no routing fee.
- If the chosen model is disabled, Auto falls back to the top `general` model.

Check its current state with `curl https://apirouter.pleum.ai/v1/routing-modes`.

## How do I save a fallback or weighted rule?

Create a routing policy and call it as `"model": "policy/<slug>"` (`orch/<slug>` also works). A policy holds 1 to 10 models.

| Type | Behavior |
|---|---|
| `fallback` | Tries entries in order. `retries` (0 to 3) repeats an entry |
| `weighted` | Splits traffic by `weight` (1 to 10000). The same `trace_id` always picks the same entry |
| `latency` | Tries entries fastest first, using the last hour of measurements |

Create policies on the Routing Policies dashboard page, or with the API. The management API uses your dashboard session token, not a `plm_` key.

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

Then call it with your API key:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "policy/prod-chat", "messages": [{"role": "user", "content": "Hello"}]}'
```

- Entries must be real, active models with their own price. `auto` and other policies cannot be entries.
- One request makes at most 6 attempts by default.
- In streaming, fallback happens only before the first token, and per-entry `retries` do not apply.
- List with `GET /v1/routing-policies`; change or delete with `PATCH` or `DELETE /v1/routing-policies/{policy_id}`.

## How do I reuse a system prompt and parameters?

Save a preset and call it as `"model": "@preset/<slug>"`.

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

`params` keeps only `temperature`, `max_tokens`, `top_p`, `frequency_penalty` and `presence_penalty`. A value set in the request overrides the preset.

## How do I ask several models at once?

Call `POST /v1/fusion` with 2 to 4 models. It is a PleumRouter endpoint, so call it over HTTP rather than through an OpenAI SDK.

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

The response has each answer in `sources`, the merged one in `fused_text`, and `total_cost_krw`. Every model call is billed, and the merge step is billed again. A failed source returns its `error` while the call still returns `200`. `fuse_model` chooses the merging model.

## What are orchestrators? (beta)

Orchestrators are two more policy types, `cascade` and `parallel`. Both are **beta and off by default**: you can create them, but calling a type that is off returns `400`.

- `cascade`: list models from cheap to strong. A request starts at a tier based on its difficulty and moves up when a call fails. With `response_check`, an empty or content-filtered answer also moves up (non-streaming only).
- `parallel`: calls all models at once. A synthesis model set in `config` merges the answers; without one, or if it fails, you get the first successful answer. `stream: true` returns `400`.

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

Call it with `"model": "orch/prod-cascade"`. Every child call is billed, including ones whose answer was discarded. The [orchestrators page](https://router.pleum.ai/docs/features/orchestrators) lists all settings.

[한국어](../ko/routing.md)
