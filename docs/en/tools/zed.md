# Zed

This page shows how to add PleumRouter to the Zed editor as an OpenAI-compatible provider. You add one entry under `language_models.openai_compatible` in `settings.json`.

> Official docs: https://router.pleum.ai/docs/cookbook/zed

## What do I need?

You need a `plm_` key from the [API keys](https://router.pleum.ai/keys) page, a credit balance, and Zed. `plm_xxxxxxxxxxxxxxxx` in the code is a placeholder. Replace it with your key.

## What goes into settings.json?

```jsonc
// Zed settings.json
{
  "language_models": {
    "openai_compatible": {
      "PleumRouter": {
        "api_url": "https://apirouter.pleum.ai/v1",
        "available_models": [
          // max_tokens is the model's context window, not its output limit
          { "name": "gpt-5.5", "max_tokens": 1050000 }
        ]
      }
    }
  }
}
```

- Put IDs from the [model list](https://router.pleum.ai/models) in `available_models` `name`.
- `max_tokens` is the model's context window, not its output limit. Change it when you change the model. You can read it from `context_window` in `GET /v1/models`.
- Setting names can differ between Zed versions. If they do not match, check the Zed docs.

## Where do I put the API key?

Not in `settings.json`. Enter it in Zed's provider settings (LLM Providers in Agent Settings). To use an environment variable, write the provider ID in upper snake case and add `_API_KEY`. For example, `my-gateway` becomes `MY_GATEWAY_API_KEY`.

## How do I check that it works?

Send a short prompt in the Zed Agent panel. If a reply arrives, the connection works. Check the cost in your usage on the [dashboard](https://router.pleum.ai/dashboard). If you can see response headers (`-i` with curl), you can also call `GET /v1/generation?id=…` with your API key and the `X-Request-Id` value. To test the key separately from the tool, run these commands first.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

## What are the common errors?

| Symptom | Fix |
|---|---|
| `401 Unauthorized` | The key is wrong or disabled. Copy the `plm_` key again. Make sure it is not another service's key. |
| `402 Payment Required` | Credits are too low, or the key used up its daily, weekly or monthly budget or its monthly token limit. Top up or check the key's limits. |
| `404 Not Found` | The base URL path is wrong. The OpenAI-compatible address ends at `/v1`. Do not append `/chat/completions`. |
| `429 Too Many Requests` | You hit the key's per-minute request limit, your account's concurrent request limit, or the model provider's limit. Wait for `Retry-After` if present, and run fewer requests in parallel. |
| `400` (unsupported model) | The model ID is wrong, or the key's allowed-model list does not include it. Use the exact ID from the [model list](https://router.pleum.ai/models) or `GET /v1/models`. |

See [Errors and limits](../errors-and-limits.md) for details.

[한국어](../../ko/tools/zed.md)
