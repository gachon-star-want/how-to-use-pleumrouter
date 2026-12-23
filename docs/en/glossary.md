# PleumRouter glossary

Short explanations of the words used in the PleumRouter docs and console.

> Official docs: https://router.pleum.ai/docs · https://router.pleum.ai/docs/overview

## What terms do I meet when connecting?

- **API key**: A secret string starting with `plm_`. Send it as `Authorization: Bearer` when you call models. Treat it like a password.
- **Provisioning (management) key**: Starts with `plmk_`. Used only by automation that issues and manages child API keys.
- **Base URL**: The address your SDK or tool sends requests to. OpenAI-style clients use `https://apirouter.pleum.ai/v1`; Anthropic and Gemini style clients use `https://apirouter.pleum.ai`.
- **Model ID**: The name you put in the `model` field, such as `gpt-5.5` or `claude-sonnet-5`. List them with `GET /v1/models`.
- **Provider**: The service that actually runs a model. One model can have several. Pinning with `model@provider` (e.g. `claude-sonnet-5@anthropic`) turns off automatic fallback to other providers.

## What terms are about cost?

- **Token**: The unit a model uses to process text. Input and output tokens are priced for text models. Image, video and audio models use other units such as images, seconds or minutes.
- **Credit**: The prepaid balance that usage is deducted from. On a KRW account, 1 credit is 1 won. See [Billing](billing.md).
- **Hold**: An amount reserved from your balance while a request runs, based on its maximum expected cost. You are billed for actual usage.
- **Budget limit**: A spending cap on an API key or workspace. Requests over it are rejected. See [Cost control](cost-control.md).
- **Rate limit**: A cap on how many requests you can send in a period. Over it you get 429. See [Errors and limits](errors-and-limits.md).

## What terms are about routing?

- **Fallback**: Moving to the next candidate when a provider call fails. In streaming, only failures before the first token fall back.
- **Routing policy**: A saved rule over several models, such as ordered `fallback`, `weighted` split or `latency` first. Call it with `model` set to `policy/<slug>`.
- **Auto**: Send `"model": "auto"` and the request is classified and a model is chosen for you. You pay the price of the chosen model.
- **Preset**: A saved bundle of model, system prompt and parameters. Call it with `model` set to `@preset/<slug>`.
- **BYOK**: Bring Your Own Key. Register a provider's metered API key and route through it. You can register and use keys only while the BYOK feature is enabled. Consumer subscriptions such as ChatGPT or Claude cannot be used. See [BYOK](byok.md).

## What terms are about requests and responses?

- **Streaming**: Receiving the reply in pieces before it is finished. Turn it on with `stream: true`.
- **Context window**: The total input plus output tokens a model can handle in one request. It differs per model.
- **Prompt caching**: Reusing a repeated prompt prefix so that part costs less. Conditions and rates differ by provider. See [Caching](caching.md).
- **Response cache**: A key setting that returns a stored reply for the same or similar request (`exact` or `semantic`). Off by default. It is not prompt caching.
- **Reasoning**: The model works through steps before it answers. Set the strength with `reasoning_effort`. Support differs per model.
- **Tool calling**: The model says which of your functions to call and with what arguments. Your code runs it.

## What terms are about tools, security and teams?

- **MCP**: Model Context Protocol, a standard way for AI tools to connect to services. The PleumRouter MCP server can query balance, models and usage, and generate images, video and speech. See [MCP](tools/mcp.md).
- **Coding agent**: An AI tool such as Claude Code or Codex that reads and edits files and runs commands.
- **PII masking**: A per-key setting that detects personal data such as phone numbers, email and card numbers and masks it before it reaches the provider. Detection is format-based, so do not assume it catches everything.
- **Guardrail**: A policy that blocks (`block`) or records (`flag`) chat requests containing chosen keywords or patterns.
- **Workspace**: A space that separates keys, budgets, logs and routing by project or team. See [Teams](teams.md).

[한국어](../ko/glossary.md)
