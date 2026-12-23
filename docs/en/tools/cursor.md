# Cursor

This page shows how to add PleumRouter models to Cursor with the OpenAI API Key and base URL override settings. You enter three values.

> Official docs: https://router.pleum.ai/docs/cookbook/cursor

## What do I need?

You need a `plm_` key from the [API keys](https://router.pleum.ai/keys) page, a credit balance, and Cursor. `plm_xxxxxxxxxxxxxxxx` in the code is a placeholder. Replace it with your key.

## How do I connect Cursor?

Open `Cursor Settings > Models`.

1. Turn on OpenAI API Key.
2. Paste your `plm_` key into API Key. Do not leave it empty.
3. Set Override OpenAI Base URL to `https://apirouter.pleum.ai/v1`. Include `/v1`.
4. Add a model ID from the [model list](https://router.pleum.ai/models).

```text
OpenAI API Key           : plm_xxxxxxxxxxxxxxxx
Override OpenAI Base URL : https://apirouter.pleum.ai/v1
Model ID                 : gpt-5.5
```

## Does it work with the Cursor CLI or `pleum wire`?

No. This page covers only the settings screen of the desktop IDE. The Cursor CLI subscription backend is out of scope, and `pleum wire` does not write any Cursor config file.

## How do I check that it works?

Send a short prompt in the Cursor chat. If a reply arrives, the connection works. Check the cost in your usage on the [dashboard](https://router.pleum.ai/dashboard). If you can see response headers (`-i` with curl), you can also call `GET /v1/generation?id=…` with your API key and the `X-Request-Id` value. To test the key separately from the tool, run these commands first.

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

[한국어](../../ko/tools/cursor.md)
