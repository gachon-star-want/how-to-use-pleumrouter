# Frequently asked questions (FAQ)

Short answers to common questions about PleumRouter. Follow the link in each answer for details.

> Official docs: https://router.pleum.ai/docs/faq

## Basics

### What is PleumRouter?

PleumRouter is an AI model gateway (LLM gateway) operated by PLEUM. AI Co., Ltd., a company based in South Korea. You call models from many providers with one API key and pay from prepaid KRW credits. [For beginners](for-beginners.md)

### Which models can I use?

There are text models such as GPT, Claude and Gemini, plus image, audio, video and 3D models. See the [model catalog](https://router.pleum.ai/models) or `GET /v1/models` for the current list. [Models](models.md)

### What is the API base URL?

For the OpenAI format it is `https://apirouter.pleum.ai/v1`. Anthropic and Gemini style clients use `https://apirouter.pleum.ai` without `/v1`. [API basics](api-basics.md)

### Is it only for Korea?

PleumRouter currently serves the South Korean market (KRW payments). [Billing](billing.md)

## Setup

### How do I get an API key?

[Sign up](https://router.pleum.ai/signup), then create a key on the [API Keys page](https://router.pleum.ai/keys). Keys start with `plm_` and are shown only once. [Dashboard](dashboard.md)

### How much of my OpenAI code do I need to change?

For documented compatible endpoints, change `base_url` and `api_key` and keep the OpenAI SDK. Supported parameters differ by model. [API basics](api-basics.md)

### Can I use it with Claude Code?

Yes. Set `ANTHROPIC_BASE_URL=https://apirouter.pleum.ai` and `ANTHROPIC_AUTH_TOKEN`. [Claude Code setup](tools/claude-code.md)

### Does it work with coding tools like Codex CLI or Cursor?

Yes. Codex connects through the Responses API, and tools like Cursor use OpenAI-compatible settings. [Codex](tools/codex.md), [Cursor](tools/cursor.md), [more agents](tools/more-agents.md)

### Can I set everything up from the terminal?

The `pleum` CLI (`npm install -g pleumrouter`) launches several coding agents already connected to PleumRouter. [CLI](tools/cli.md)

## Payment and cost

### Can I pay in Korean won?

Yes. You top up prepaid credits with a Korean card (KRW, single payment). See the [pricing docs](https://router.pleum.ai/docs/pricing) for the current minimum and terms. [Billing](billing.md)

### What are the fees?

Current values for model usage, currency conversion and top-up fees can change, so check the [pricing docs](https://router.pleum.ai/docs/pricing). The amount you pay at top-up includes VAT. [Cost control](cost-control.md)

### Can I get a Korean tax invoice?

Electronic tax invoices are issued on request after business verification. Top-ups made before verification are not backdated if the payment completed on or after December 19, 2026, unless the law requires an invoice. Check the conditions in the [KRW payment guide](https://router.pleum.ai/docs/guides/krw-llm-api-payment). [Billing](billing.md)

### Do credits expire?

Free credits expire 30 days after they are granted. Charged credits expire one year after the top-up date. These periods apply to credits charged or granted on or after October 2, 2026. For refund claims after expiry, see Article 9 of the [Terms of Use](https://router.pleum.ai/terms). [Billing](billing.md)

### Am I charged for failed calls?

The billing rules are on the [pricing page](https://router.pleum.ai/docs/pricing). You can look up whether a specific request was charged with its `X-Request-Id`. [Billing](billing.md)

### Can I cap spending per key?

Yes. Each API key can have daily, weekly and monthly credit budgets, a monthly token limit and a list of allowed models. [Cost control](cost-control.md)

### Can my team share it?

The account owner can invite collaborators to a Workspace. Usage and prepaid credits are managed by the owner account. [Teams](teams.md)

## Security and data

### Where is my data processed?

The web and API servers and the database run in Kuala Lumpur, Malaysia. Model inference happens on the model provider's infrastructure, which may be overseas from Korea. [Security and privacy](security-and-privacy.md)

### Can I keep inference inside Korea?

Domestic-only inference is not guaranteed today. [Security and privacy](security-and-privacy.md)

### Are my prompts and responses stored?

Under the Privacy Policy, PleumRouter stores request and response bodies only if you separately consent to the use of your inputs for service improvement. Some features need storage, such as a response cache you turn on, `Idempotency-Key` replay and uploaded files. Usage and billing metadata is processed separately, and each model provider has its own retention and training policy. [Security and privacy](security-and-privacy.md)

### Can I mask personal data before it is sent?

Yes. Per-API-key PII masking is on by default. It detects selected categories in text and masks them before the provider receives it. Detection is format-based, so it does not guarantee that all personal data is masked. [Security and privacy](security-and-privacy.md)

### What if my API key leaks?

Regenerate the key from the API keys list in the dashboard. The old key is rejected immediately; budgets, allowed models and usage history stay. [Security and privacy](security-and-privacy.md)

### Can I bring my own provider key?

There is a BYOK (Bring Your Own Key) feature. Check the `enabled` value of `GET /v1/byok/status` to see whether it is available. That call uses your login session token, not a `plm_` key. [BYOK](byok.md)

### How do I close my account?

Close it from the web Settings. If your account has a negative balance, usage still being settled or an unpaid invoice, you cannot close it there; email support@pleum.ai. Read the [refund policy](https://router.pleum.ai/refund) first if you have unused credit.

### How do I contact support?

Email support@pleum.ai. For team or postpaid enquiries, use the [business inquiry](https://router.pleum.ai/business). Never send your API key.

## Features and problems

### Are streaming and tool calling supported?

Yes. The OpenAI-style `stream` and `tools` parameters are supported; details differ by model. [Chat features](chat-features.md)

### Can I generate images, audio and video?

Yes. The same API key calls the dedicated media APIs. Parameters differ by model. [Images](images.md), [audio](audio.md), [video](video.md), [music and 3D](music-and-3d.md)

### What happens during a provider outage?

If the call still fails after retries and fallback, you get an error. For when a failed call can still be charged, see [Billing](billing.md). [Routing](routing.md)

### How is it different from OpenRouter?

PleumRouter offers prepaid KRW billing, Korean tax invoices on request and per-key PII masking. Models, features and prices differ between services, so check that the models you need are available. [Migrate from OpenRouter](migrate-from-openrouter.md)

### I get 401, 402 or 429 errors. What now?

401 is a key problem, 402 is about credits or key budgets, and 429 is a rate or concurrency limit. [Troubleshooting](troubleshooting.md)

[한국어](../ko/faq.md)
