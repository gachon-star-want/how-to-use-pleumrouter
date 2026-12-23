# Aider

This page shows how to connect Aider to PleumRouter. Set `OPENAI_API_BASE` and run it with `openai/` in front of the model ID.

> Official docs: https://router.pleum.ai/docs/cookbook/aider

## What do I need?

You need a `plm_` key from the [API keys](https://router.pleum.ai/keys) page, a credit balance, and Aider. `plm_xxxxxxxxxxxxxxxx` in the code is a placeholder. Replace it with your key.

## How do I install Aider?

```bash
python -m pip install aider-install && aider-install
```

## How do I run it?

Set two environment variables and start Aider. You do not need a separate LiteLLM proxy.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=$PLEUM_API_KEY

aider --model openai/gpt-5.5
```

To change models, put `openai/` in front of an ID from the [model list](https://router.pleum.ai/models).

## Is there a shorter way with the `pleum` CLI?

Yes. After you log in, this command starts Aider with the variables set for that run only. See [pleum CLI](cli.md).

```bash
npm install -g pleumrouter
pleum login
pleum launch aider --model gpt-5.5
```

## How do I check that it works?

Send a short prompt in aider. If a reply arrives, the connection works. Check the cost in your usage on the [dashboard](https://router.pleum.ai/dashboard). If you can see response headers (`-i` with curl), you can also call `GET /v1/generation?id=…` with your API key and the `X-Request-Id` value. To test the key separately from the tool, run these commands first.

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

[한국어](../../ko/tools/aider.md)
