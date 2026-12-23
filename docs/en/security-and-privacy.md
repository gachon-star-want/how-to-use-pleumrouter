# Security and privacy

This page covers API key handling, the scope of PII masking and guardrails, and where data is processed and stored. It is not a promise of legal compliance; the binding text is the [Privacy Policy](https://router.pleum.ai/privacy).

> Official docs: https://router.pleum.ai/docs/pii-masking · https://router.pleum.ai/docs/data-residency · https://router.pleum.ai/docs/features/guardrails · https://router.pleum.ai/docs/api/keys

## How should I handle API keys?

Keep keys in environment variables or a secret store, not in source code or public repositories. The full key is shown once at creation, and the server keeps only a hash.

```bash
# Keep the key in an environment variable, never in source code.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

On the [API Keys page](https://router.pleum.ai/keys), use separate keys per purpose and set limits to reduce the damage of a leak.

- Daily, weekly and monthly budgets, and a monthly token limit
- Allowed model list
- Allowed IP/CIDR list (`ip_allowlist`)
- Permission scopes (`scopes`) and expiry time (`expires_at`)

See [Cost control](cost-control.md) for details.

## What if a key leaks?

Regenerate it right away from the API keys list in the dashboard. The old key is rejected with no grace period. The key ID, budgets, allowed models and usage history stay. Deactivate or delete keys you no longer use.

If you lose a laptop that holds a `pleum` CLI token, end that Pleum CLI entry under login sessions in web Settings.

## What does PII masking do?

It detects the categories selected on the API key in text and replaces them with markers such as `[phone_kr_MASKED]` before the AI provider receives them. Under "PII Masking" in key management, choose the Off, Minimal, Standard, Finance, Healthcare, Government or Strict preset, or pick categories yourself. Masking is on by default for new keys (`pii_masking_enabled` defaults to `true` in the [API keys docs](https://router.pleum.ai/docs/api/keys)). If a task needs the original text to reach the model, check the setting on the key you use.

The Standard preset covers mobile and landline numbers, email addresses (partially masked), card numbers, Korean resident and foreigner registration numbers (13-digit format), passport numbers and Korean driver license numbers. Accounts with a regulated profile or industry setting also keep required categories, such as bank account numbers (finance), patient and medical record numbers (healthcare) and military ID and CI/DI (government). These cannot be turned off.

## What are the limits of masking?

Detection is format-based, so it does not guarantee that all personal data is masked. The documented scope is the text of requests and responses, so do not assume information inside images, audio or files is masked. Avoid sending personal data where you can. Masking does not replace your own legal and compliance review.

## What are guardrails, and how do they differ from masking?

A guardrail is a policy that checks requests against keywords or regular expressions and blocks (`block`) or marks (`flag`) them before the provider is called. Masking redacts content and still sends the request. A `block` guardrail rejects the request.

```bash
# Guardrail management uses your login session token (JWT), not a plm_ key.
curl https://apirouter.pleum.ai/v1/guardrails \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ "name": "no-secrets", "blocked_terms": ["api_key", "AWS_SECRET", "password"], "action": "block" }'
```

- A `block` match returns HTTP 403 `guardrail_blocked`. The provider is not called and nothing is charged.
- A `flag` match lets the request pass and records an audit event. It does not store the request content, only the policy name and matched keyword.
- It applies to `/v1/chat/completions`, `/v1/messages`, `/v1/responses`, `/v1/fusion` and Gemini `generateContent` / `streamGenerateContent`.
- Only text is checked; images are ignored. Keywords match as case-insensitive substrings, so they also match inside longer words.
- `blocked_patterns` uses RE2 syntax, up to 20 per policy and 200 characters each.

## Where is data processed and stored?

Since November 14, 2026, the web frontend, API servers, database and Redis run on Hostinger servers in Kuala Lumpur, Malaysia. Direct API calls from an SDK or CLI also pass through these servers on the way to the model provider you choose.

| Data | Location |
| --- | --- |
| Account, usage records, consent history, billing ledger | Malaysia |
| Database backups (encrypted) | Netherlands (up to 14 days), copy in Seoul (up to 7 days) |
| Model inference (prompts and responses) | Depends on the model; may be overseas |
| Email, security, analytics, error tracking | Overseas (US, global) |

For processing countries, see the per-provider table in Article 5 of the Privacy Policy. A model from a Korean company may still run on overseas infrastructure. There is no option to keep inference inside Korea.

## What is stored?

Under the Privacy Policy, the company stores request and response bodies only if you separately consent to the use of your inputs for service improvement. They are destroyed if you withdraw consent or delete your account. Usage and billing metadata is processed separately to perform the contract and meet legal retention duties. Under Article 2-2, the company may also process pseudonymized data without consent, such as the intent category of a request, token counts, request parameters and an irreversible hash of the prompt. The original text is not included. If you send the `HTTP-Referer` and `X-Title` headers, their values are saved on the usage log.

Some features need storage by design, such as uploaded files. If you set the response cache on an API key (`response_cache_mode`, default `off`) to `exact` or `semantic`, responses are stored for a limited time to answer repeat requests. Also, with an `Idempotency-Key` on the image API, the stored response is replayed for 24 hours. For all retention periods, see the [Privacy Policy](https://router.pleum.ai/privacy).

## Do model providers train on my inputs?

It depends on the provider. The table in Article 5 of the Privacy Policy lists each provider's country, training use and retention period. Providers that train on inputs with no opt-out (DeepSeek and Moonshot AI, per the policy) receive requests only with your separate consent. Without it, another provider serving the same model handles the request. A model with no other provider cannot be used, and you may get 403 `xborder_training_consent_required`. Manage consent under Settings > Account. If you turn on the option under Settings > Routing that allows only providers that do not train on prompts, requests go only to providers confirmed as not training.

[한국어](../ko/security-and-privacy.md)
