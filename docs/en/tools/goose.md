# Goose

This page shows how to connect Goose to PleumRouter. Set the environment variables and give the model as `openai/<model-id>`.

> Official docs: https://router.pleum.ai/docs/cookbook/goose

## What do I need?

You need a `plm_` key from the [API keys](https://router.pleum.ai/keys) page, a credit balance, and Goose. `plm_xxxxxxxxxxxxxxxx` in the code is a placeholder. Replace it with your key.

## How do I install Goose?

```bash
curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash
```

## How do I configure it?

`OPENAI_HOST` has no `/v1`. The path goes into `OPENAI_BASE_PATH`.

```bash
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

# set the model with "goose configure" or in ~/.config/goose/config.yaml
#   GOOSE_PROVIDER: openai
#   GOOSE_MODEL: openai/gpt-5.5
```

## Can I run it with the `pleum` CLI?

Yes. The CLI sets the environment variables. You still set the model as `openai/<model-id>` in Goose's own config.

```bash
pleum launch goose
```

## How do I check that it works?

Send a short prompt in a Goose session. If a reply arrives, the connection works. Check the cost in your usage on the [dashboard](https://router.pleum.ai/dashboard). If you can see response headers (`-i` with curl), you can also call `GET /v1/generation?id=…` with your API key and the `X-Request-Id` value. To test the key separately from the tool, run these commands first.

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

[한국어](../../ko/tools/goose.md)
