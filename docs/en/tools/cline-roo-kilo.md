# Cline · Roo Code · Kilo Code

This page shows how to connect Cline, Roo Code, and Kilo Code to PleumRouter. All three use the OpenAI Compatible provider with the same values.

> Official docs: https://router.pleum.ai/docs/cookbook/cline · https://router.pleum.ai/docs/cookbook/roo · https://router.pleum.ai/docs/cookbook/kilo

## What do I need?

You need a `plm_` key from the [API keys](https://router.pleum.ai/keys) page, a credit balance, and one of the Cline, Roo Code, or Kilo Code extensions. `plm_xxxxxxxxxxxxxxxx` in the code is a placeholder. Replace it with your key.

## How do I set it up?

In the extension settings, choose `OpenAI Compatible` (or `OpenAI`) as the API Provider and enter these values.

```text
API Provider : OpenAI Compatible
Base URL     : https://apirouter.pleum.ai/v1
API Key      : plm_xxxxxxxxxxxxxxxx
Model ID     : gpt-5.5
```

- Do not pick the dedicated OpenRouter entry. It talks to openrouter.ai, so a `plm_` key fails there.
- Do not append `/chat/completions` to the Base URL.
- In Kilo Code, if the model list stays empty, type the model ID yourself.

The terminal Cline CLI is not a `pleum launch` target. Use the extension settings screen.

## How do I check that it works?

Send a short prompt in the extension chat panel. If a reply arrives, the connection works. Check the cost in your usage on the [dashboard](https://router.pleum.ai/dashboard). If you can see response headers (`-i` with curl), you can also call `GET /v1/generation?id=…` with your API key and the `X-Request-Id` value. To test the key separately from the tool, run these commands first.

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

[한국어](../../ko/tools/cline-roo-kilo.md)
