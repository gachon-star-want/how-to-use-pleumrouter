# More coding agents

Setup snippets for MiniMax Code, MiMo Code, OpenClaw, Plandex, Open Interpreter, SWE-agent, and bolt.diy. All use the base URL `https://apirouter.pleum.ai/v1` and a `plm_` key.

> Official docs: https://router.pleum.ai/docs/cookbook/minimax · https://router.pleum.ai/docs/cookbook/mimo · https://router.pleum.ai/docs/cookbook/openclaw · https://router.pleum.ai/docs/cookbook/plandex · https://router.pleum.ai/docs/cookbook/open-interpreter · https://router.pleum.ai/docs/cookbook/swe-agent · https://router.pleum.ai/docs/cookbook/bolt-diy

## What do I need?

You need a `plm_` key from the [API keys](https://router.pleum.ai/keys) page, a credit balance, and the agent you want to use. `plm_xxxxxxxxxxxxxxxx` in the code is a placeholder. Replace it with your key.

Pick model IDs from the [model list](https://router.pleum.ai/models). To use `pleum launch`, first install and log in to the [pleum CLI](cli.md).

## How do I connect MiniMax Code (`mcode`)?

Set the environment variables and run it.

```bash
npm install -g @minimax-ai/code@latest

export OPENAI_BASE_URL=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_MODEL=gpt-5.5

mcode

# Or via pleum CLI:
pleum launch minimax --model gpt-5.5

# Or via mcode interactive configuration:
#   mcode provider add --type openai --url https://apirouter.pleum.ai/v1
```

## How do I connect MiMo Code?

Use environment variables or the config file.

```bash
npm install -g @mimo-ai/cli

export OPENAI_BASE_URL=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_MODEL=gpt-5.5

mimo

# Or via pleum CLI:
pleum launch mimo --model gpt-5.5

# Or in ~/.mimocode/mimocode.jsonc:
#   "baseURL": "https://apirouter.pleum.ai/v1",
#   "apiKey": "plm_xxxxxxxxxxxxxxxx"
```

## How do I connect OpenClaw?

Set the environment variables, or use `/auth` inside OpenClaw.

```bash
npm install -g openclaw@latest

export OPENAI_BASE_URL=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_MODEL=gpt-5.5

openclaw

# Or via pleum CLI:
pleum launch openclaw --model gpt-5.5

# Or in openclaw prompt:
#   /auth -> Select OpenAI Compatible -> Enter Base URL and API Key
```

## How do I connect Plandex?

Plandex accepts an OpenAI-compatible address as a custom provider only on a server you host yourself. Install it and open the custom models file.

```bash
curl -sL https://plandex.ai/install.sh | bash

export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
plandex models custom
```

Add this entry to the `providers` array.

```json
{
  "providers": [
    {
      "name": "pleum",
      "baseUrl": "https://apirouter.pleum.ai/v1",
      "apiKeyEnvVar": "PLEUM_API_KEY"
    }
  ]
}
```

In a model definition's `providers`, set `provider` to `custom`, `customProvider` to `pleum`, and `modelName` to a model ID. For the rest of the format, follow the custom models page in the Plandex docs.

## How do I connect Open Interpreter?

Set the environment variables and run a model with the `openai/` prefix.

```bash
pip install open-interpreter

export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

interpreter --model openai/gpt-5.5

# Or via pleum CLI:
pleum launch interpreter --model gpt-5.5
```

## How do I connect SWE-agent?

Save this YAML as `config/pleum.yaml`. `$PLEUM_API_KEY` points to the environment variable. You can also put the key in a `.env` file at the repository root.

```yaml
# config/pleum.yaml
agent:
  model:
    name: openai/gpt-5.5
    api_base: https://apirouter.pleum.ai/v1
    api_key: $PLEUM_API_KEY
```

Pass the default config first and this file after it.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
sweagent run --config config/default.yaml --config config/pleum.yaml
```

## How do I connect bolt.diy?

Add these two values to `.env.local`, or enter them in the OpenAI-like provider in Settings.

```bash
# .env.local in bolt.diy
OPENAI_LIKE_API_BASE_URL=https://apirouter.pleum.ai/v1
OPENAI_LIKE_API_KEY=plm_xxxxxxxxxxxxxxxx
```

## How do I check that it works?

Send a short prompt in the agent. If a reply arrives, the connection works. Check the cost in your usage on the [dashboard](https://router.pleum.ai/dashboard). If you can see response headers (`-i` with curl), you can also call `GET /v1/generation?id=…` with your API key and the `X-Request-Id` value. To test the key separately from the tool, run these commands first.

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

[한국어](../../ko/tools/more-agents.md)
