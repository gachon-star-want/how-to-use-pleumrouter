# AI SDK

This page shows how to call PleumRouter from the Vercel AI SDK with the npm package `pleumrouter-ai-sdk-provider`. It is a thin wrapper over `@ai-sdk/openai-compatible` that sets the base URL and API key.

> Official docs: https://router.pleum.ai/docs/ai-sdk

## What do I need?

You need Node.js and a `plm_` key from the [API keys](https://router.pleum.ai/keys) page. This provider package supports Node.js 18 or later, but the latest `ai` package installed with it can require a newer version. Check the `engines` field of `ai`. Keep the key on the server. Do not put it in browser code.

## How do I install it?

```bash
npm i ai pleumrouter-ai-sdk-provider
```

Set the key as an environment variable before you run your code.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

## How do I stream a response?

Use model IDs exactly as they appear in the [model list](https://router.pleum.ai/models).

```ts
import { streamText } from "ai";
import { createPleum } from "pleumrouter-ai-sdk-provider";

const pleum = createPleum({
  apiKey: process.env.PLEUM_API_KEY,
  // baseURL defaults to https://apirouter.pleum.ai/v1
});

const result = streamText({
  model: pleum("gpt-5.5"),
  prompt: "Why is the sky blue?",
});

for await (const textPart of result.textStream) {
  process.stdout.write(textPart);
}
```

## How do I call it without streaming?

Use `generateText`. The default `pleum` instance reads `PLEUM_API_KEY`.

```ts
import { generateText } from "ai";
import { pleum } from "pleumrouter-ai-sdk-provider";

// Reads PLEUM_API_KEY (and optional PLEUM_BASE_URL).
const { text } = await generateText({
  model: pleum("gpt-5.5"),
  prompt: "Hello!",
});
console.log(text);
```

## How do I generate an image?

```ts
import { generateImage } from "ai";
import { createPleum } from "pleumrouter-ai-sdk-provider";

const pleum = createPleum({
  apiKey: process.env.PLEUM_API_KEY,
});

const result = await generateImage({
  model: pleum.imageModel("seedream-5-0-260128"),
  prompt: "A red panda coding at a tiny laptop, watercolor style",
});

console.log(result.image);
```

## How do I send gateway headers?

Set them as `createPleum` options and they apply to every request from that instance. Add other headers with the `headers` option. You can also change `baseURL` with the `PLEUM_BASE_URL` environment variable.

```ts
import { createPleum } from "pleumrouter-ai-sdk-provider";

const pleum = createPleum({
  apiKey: process.env.PLEUM_API_KEY,
  skipCache: true, // sends X-Pleum-Skip-Cache: 1
  user: "u-123", // X-Pleum-User, up to 256 characters
  tags: ["prod", "exp-A"], // X-Pleum-Tags, up to 10 tags of 64 characters
});
```

## How do I check that it works?

Run the `generateText` example. If it prints a reply, the connection works.

## What are the common errors?

| Symptom | Fix |
|---|---|
| `401 Unauthorized` | The key is wrong or disabled. Copy the `plm_` key again. Make sure it is not another service's key. |
| `402 Payment Required` | Credits are too low, or the key used up its daily, weekly or monthly budget or its monthly token limit. Top up or check the key's limits. |
| `404 Not Found` | The base URL path is wrong. The OpenAI-compatible address ends at `/v1`. Do not append `/chat/completions`. |
| `429 Too Many Requests` | You hit the key's per-minute request limit, your account's concurrent request limit, or the model provider's limit. Wait for `Retry-After` if present, and run fewer requests in parallel. |
| `400` (unsupported model) | The model ID is wrong, or the key's allowed-model list does not include it. Use the exact ID from the [model list](https://router.pleum.ai/models) or `GET /v1/models`. |

See [Errors and limits](../errors-and-limits.md) for details.

[한국어](../../ko/tools/ai-sdk.md)
