# Getting started with PleumRouter

This page takes you from sign-up to top-up, API key, first call and cost check. If you already use the OpenAI SDK, you only change `base_url` and the API key.

> Official docs: https://router.pleum.ai/docs · https://router.pleum.ai/docs/cookbook/quickstart

## How do I sign up?

Sign up at https://router.pleum.ai/signup with email or a social login. No card is needed to sign up. You receive signup bonus credits. See the [pricing docs](https://router.pleum.ai/docs/pricing) and [coupon and bonus docs](https://router.pleum.ai/docs/billing/coupons) for the amount and expiry.

## How do I top up credits?

Top up on the [Billing page](https://router.pleum.ai/billing). Usage is deducted from prepaid credits. On a KRW account, 1 credit is 1 won.

- Card payment works only with Korean-issued cards (KRW). If you do not see a payment form, send a [business inquiry](https://router.pleum.ai/business).
- See the [pricing docs](https://router.pleum.ai/docs/pricing) for the minimum top-up and the top-up fee.

More detail: [Billing](billing.md).

## How do I create an API key?

Create a key on the [API Keys page](https://router.pleum.ai/keys). Inside a workspace, it is the `API Keys` menu.

- Keys start with `plm_`.
- The full key is shown only once. Copy it and store it safely.
- Set a monthly, daily or weekly limit on your first key.
- Do not put the key in source code or git. The examples read it from `PLEUM_API_KEY`.

## How do I make my first call? (curl)

The base URL is `https://apirouter.pleum.ai/v1`. The `-i` option shows the `x-request-id` header. You use it later to look up the cost.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx

curl -i https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-5.4-mini", "messages": [{"role": "user", "content": "Say hello in one sentence."}]}'
```

On Windows PowerShell, set the variable with `$env:PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"`. The Python or Node.js example below is easier there.

## How do I call it from Python?

Use the official OpenAI SDK. You need Python 3.10 or later.

```bash
# macOS / Linux  (Windows: py -m venv .venv ; .venv\Scripts\Activate.ps1)
python3 -m venv .venv && source .venv/bin/activate
pip install openai
```

```python
# hello.py  (run: python hello.py)
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://apirouter.pleum.ai/v1",
    api_key=os.environ["PLEUM_API_KEY"],
)

raw = client.chat.completions.with_raw_response.create(
    model="gpt-5.4-mini",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(raw.parse().choices[0].message.content)
print("request id:", raw.headers.get("x-request-id"))
```

## How do I call it from Node.js?

You need Node.js 20 or later.

```bash
npm init -y
npm install openai
```

```js
// hello.mjs  (run: node hello.mjs)
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://apirouter.pleum.ai/v1",
  apiKey: process.env.PLEUM_API_KEY,
});

const { data, response } = await client.chat.completions
  .create({
    model: "gpt-5.4-mini",
    messages: [{ role: "user", content: "Say hello in one sentence." }],
  })
  .withResponse();

console.log(data.choices[0].message.content);
console.log("request id:", response.headers.get("x-request-id"));
```

## Where do I check the cost?

Check [Activity](https://router.pleum.ai/usage) and [Request Logs](https://router.pleum.ai/logs) in the dashboard. Over the API, look up the request ID.

```bash
# cost and token counts of one request (use the x-request-id value)
curl "https://apirouter.pleum.ai/v1/generation?id=REQUEST_ID" \
  -H "Authorization: Bearer $PLEUM_API_KEY"

# current credit balance
curl https://apirouter.pleum.ai/v1/credits \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

Cost is settled after the response is sent. So the response body may have no `cost`, and an early lookup may return 404. Try again a moment later.

## What if a call fails?

| Status | Check first |
|---|---|
| 400 | Model ID, parameters, the key's allowed models |
| 401 | The `PLEUM_API_KEY` value (missing, typo, expired, deleted) |
| 402 | Credit balance, the key's budget and token limits |
| 404 | Whether the base URL includes `/v1` |
| 429 | Request rate. Wait for the `Retry-After` header |

See [Errors and limits](errors-and-limits.md) and [Troubleshooting](troubleshooting.md).

## What next?

- Use another model: change only the `model` value, for example `claude-sonnet-5` or `gemini-3.8-flash`. See [Models](models.md).
- Connect a coding agent: [guide for terminal beginners](for-beginners.md), [Claude Code](tools/claude-code.md), [Codex](tools/codex.md)
- Look around the web console: [Dashboard](dashboard.md)
- Look up terms: [Glossary](glossary.md)

[한국어](../ko/getting-started.md)
