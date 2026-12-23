# Crush

This page shows how to connect Crush to PleumRouter. Add an `openai-compat` provider to `crush.json`; the key is read from `PLEUM_API_KEY`.

> Official docs: https://router.pleum.ai/docs/cookbook/crush

## What do I need?

You need a `plm_` key from the [API keys](https://router.pleum.ai/keys) page, a credit balance, and Crush. `plm_xxxxxxxxxxxxxxxx` in the code is a placeholder. Replace it with your key.

## How do I install Crush?

```bash
npm install -g @charmland/crush
```

## How do I write crush.json?

First put the key in an environment variable.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

Save this JSON as `~/.config/crush/crush.json`. To use more models, add IDs from the [model list](https://router.pleum.ai/models) to the `models` array.

```json
{
  "providers": {
    "pleum": {
      "type": "openai-compat",
      "base_url": "https://apirouter.pleum.ai/v1",
      "api_key": "$PLEUM_API_KEY",
      "models": [{ "id": "gpt-5.5", "name": "gpt-5.5" }]
    }
  }
}
```

## Can I run it without touching my crush.json?

Yes. The `pleum` CLI uses an isolated config in `~/.pleum/crush-home`. Without `--model`, the CLI's default model is used.

```bash
pleum launch crush --model gpt-5.5
```

## How do I check that it works?

Send a short prompt in the Crush prompt. If a reply arrives, the connection works. Check the cost in your usage on the [dashboard](https://router.pleum.ai/dashboard). If you can see response headers (`-i` with curl), you can also call `GET /v1/generation?id=…` with your API key and the `X-Request-Id` value. To test the key separately from the tool, run these commands first.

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

[한국어](../../ko/tools/crush.md)
