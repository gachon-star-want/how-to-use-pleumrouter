# API basics

PleumRouter accepts OpenAI Chat Completions, OpenAI Responses, Anthropic Messages, and Google Gemini requests with one `plm_` API key. This page shows which URL and header to use for each.

> Official docs: https://router.pleum.ai/docs/api · https://router.pleum.ai/docs/api/auth · https://router.pleum.ai/docs/api/compatibility · https://router.pleum.ai/docs/api/streaming

## What are the base URL and auth header?

It depends on the protocol. OpenAI clients include `/v1`. Anthropic and Gemini SDKs take the root URL only.

| Protocol | Base URL | Auth | Path |
|---|---|---|---|
| OpenAI Chat Completions | `https://apirouter.pleum.ai/v1` | `Authorization: Bearer` | `/chat/completions` |
| OpenAI Responses | `https://apirouter.pleum.ai/v1` | `Authorization: Bearer` | `/responses` |
| Anthropic Messages | `https://apirouter.pleum.ai` | `x-api-key` or `Authorization: Bearer` | `/v1/messages` |
| Gemini | `https://apirouter.pleum.ai` | `x-goog-api-key`, `Authorization: Bearer`, `?key=` | `/v1beta/models/{model}:generateContent` |

If you add `/v1` to the Anthropic base URL, or `/v1beta` to the Gemini base URL, the SDK appends it again and the request fails.

Create a key in the dashboard. The secret is shown only once.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

## Which credential does what?

| Credential | Use |
|---|---|
| `plm_` key | Model inference |
| Dashboard JWT | Account management: keys, routing policies, usage |
| `plmk_` management key | Automated creation of child `plm_` keys (not for inference) |
| None | Model list, FX rate, public statistics |

## How do I get a session token (JWT)?

The API Keys page does not issue it. It is the login session token behind `PLEUM_SESSION_TOKEN` in these pages, used for account APIs such as keys, routing policies, presets, guardrails and BYOK. Most of these tasks can be done in the web console instead. From a script, the documented way to get one is [device authorization](https://router.pleum.ai/docs/api/device-auth): you approve a code in the browser, and the returned `access_token` is the session token. It expires, so do not put it in source code.

## Chat Completions, Responses, Messages, or Gemini?

Use the format your SDK or tool already speaks. For new code, start with Chat Completions.

### Chat Completions

The format used by the OpenAI SDK and most tools. For tool calling, structured outputs, and image input, see [Chat features](chat-features.md).

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.4-mini",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

### Responses

For clients that only use `/v1/responses`, such as Codex CLI. See [Codex](tools/codex.md) for setup.

```bash
curl https://apirouter.pleum.ai/v1/responses \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.5",
    "input": "Hello"
  }'
```

Server-side state is rejected: `previous_response_id`, `conversation`, and `background: true` return 400. `store: true` is accepted, but nothing is stored. `POST /v1/responses/compact` returns 501 `compact_not_supported`.

### Messages (Anthropic)

```python
# pip install anthropic
import os

from anthropic import Anthropic

client = Anthropic(
    api_key=os.environ["PLEUM_API_KEY"],
    base_url="https://apirouter.pleum.ai",  # root URL, no /v1
)

message = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello"}],
)
for block in message.content:
    if block.type == "text":
        print(block.text)
```

`POST /v1/messages/count_tokens` returns an estimate.

### Gemini

```python
# pip install google-genai
import os

from google import genai

client = genai.Client(
    api_key=os.environ["PLEUM_API_KEY"],
    http_options=genai.types.HttpOptions(
        base_url="https://apirouter.pleum.ai",  # root URL, no /v1beta
        api_version="v1beta",
    ),
)

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Hello",
)
print(response.text)
```

The google-genai Python SDK 3.x defaults to API version `v1`, so set `api_version="v1beta"`.

## How does streaming work?

For Chat Completions, send `stream: true`. You get SSE that ends with `data: [DONE]`. Usage is in the last chunk.

```python
# pip install openai
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["PLEUM_API_KEY"],
    base_url="https://apirouter.pleum.ai/v1",
)

raw = client.chat.completions.with_raw_response.create(
    model="gpt-5.4-mini",
    messages=[{"role": "user", "content": "Write a haiku about routers."}],
    stream=True,
)
print("request id:", raw.headers.get("x-request-id"))

for chunk in raw.parse():
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
    if chunk.usage:
        print("\n", chunk.usage)
```

Each protocol ends differently.

| Protocol | End signal |
|---|---|
| Chat Completions | `data: [DONE]` |
| Responses | `response.completed` event |
| Messages | `message_stop` event |
| Gemini (`:streamGenerateContent?alt=sse`) | The stream just ends, with no `[DONE]` |

If you disconnect, tokens already received are still billed. Provider fallback only happens before the first token.

## Where do I find the cost of a call?

Cost is settled after the reply, so looking it up by `X-Request-Id` is the most reliable way.

- Non-streaming chat, embeddings, images, transcription, and System One: `cost` in the body. It can be missing if settlement is late.
- Non-streaming Messages, Responses, Gemini, and TTS: `X-Cost-Krw` and `X-Cost-Usd` headers.
- Streaming chat: `cost` in the last chunk, if settlement has finished.
- Any call: `GET /v1/generation`.

```bash
# Replace REQUEST_ID with the X-Request-Id response header value
curl "https://apirouter.pleum.ai/v1/generation?id=REQUEST_ID" \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

## What is not compatible?

- There is no legacy `/v1/completions`, no `/v1/audio/translations`, no OpenAI Batch API (`/v1/batches`), and no raw provider pass-through.
- Rerank is currently not offered.
- Image, audio, video, and 3D paths may look like OpenAI paths, but parameters depend on the model.
- On chat, `n` > 1 and `web_search_options` return 422.
- Messages server tools (`web_search_*`, `code_execution`, and so on), `mcp_servers`, and `container` return 400. So do Gemini `googleSearch`, `codeExecution`, and `urlContext`. Responses hosted tools are skipped without an error.
- On chat, `provider.allow_fallbacks`, `provider.require_parameters`, `provider.max_price.request`, and `provider.max_price.image` are accepted but not applied.
- A standard parameter such as `temperature` may be ignored or rejected if the model does not support it. Check the model's `supported_parameters`.

## Which headers does the gateway add?

Only some of these appear on a given response.

| Header | Meaning |
|---|---|
| `X-Request-Id` | Request ID, for cost lookup and support |
| `X-Cost-Krw`, `X-Cost-Usd` | Cost (some non-streaming responses) |
| `X-Pleum-Ignored-Params` | Names of parameters accepted but not applied |
| `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` | Rate limit state (on 429 responses) |
| `Retry-After` | Seconds to wait before retrying |

## How do I attribute calls to my app?

Send `HTTP-Referer` (app URL) and `X-Title` (app name). Both are optional, are cut at 200 characters, and are stored in the usage log. The public ranking is at `GET /v1/stats/apps`.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -H "HTTP-Referer: https://myapp.example.com" \
  -H "X-Title: My App" \
  -d '{
    "model": "gpt-5.4-mini",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

## Read next

- [API index](api-index.md)
- [Errors and limits](errors-and-limits.md)
- [Models](models.md)

[한국어](../ko/api-basics.md)
