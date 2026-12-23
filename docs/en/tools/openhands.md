# OpenHands

This page shows how to connect OpenHands to PleumRouter. Set the base URL with environment variables or in the Web UI, and put `openai/` in front of the model ID.

> Official docs: https://router.pleum.ai/docs/cookbook/openhands

## What do I need?

You need a `plm_` key from the [API keys](https://router.pleum.ai/keys) page, a credit balance, and OpenHands. `plm_xxxxxxxxxxxxxxxx` in the code is a placeholder. Replace it with your key.

## How do I install OpenHands?

```bash
python -m pip install openhands-ai
```

## How do I configure it with environment variables?

```bash
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# prefix the model id with openai/
#   model = openai/gpt-5.5
```

The `pleum` CLI can set the variables for you. Set the `openai/` model prefix in the OpenHands config yourself.

```bash
pleum launch openhands
```

## How do I configure it in the Web UI?

```text
Settings -> LLM
  LLM Provider : openai
  LLM Model    : openai/gpt-5.5
  API Key      : plm_xxxxxxxxxxxxxxxx
  Advanced Settings -> Base URL : https://apirouter.pleum.ai/v1
```

## How do I check that it works?

Send a short prompt in an OpenHands conversation. If a reply arrives, the connection works. Check the cost in your usage on the [dashboard](https://router.pleum.ai/dashboard). If you can see response headers (`-i` with curl), you can also call `GET /v1/generation?id=…` with your API key and the `X-Request-Id` value. To test the key separately from the tool, run these commands first.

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

[한국어](../../ko/tools/openhands.md)
