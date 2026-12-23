# BYOK (Bring Your Own Key)

BYOK lets you register your own provider API key, so requests run on that key and the provider bills your account for model usage. Use it if you already have a pay-as-you-go API account with a provider.

> Official docs: https://router.pleum.ai/docs/features/byok

## Is BYOK available to me?

The official docs say every signed-in user can use it, with no application. It can also be switched off service-wide, so check the current state first. When `enabled` is `false`, registering a key returns `403` and requests use PleumRouter's managed keys.

All BYOK endpoints use your dashboard session token (`PLEUM_SESSION_TOKEN`), not a `plm_` key.

```bash
curl https://apirouter.pleum.ai/v1/byok/status \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN"
```

## Which keys can I connect?

Only the presets returned by the catalog. These are pay-as-you-go API keys from providers that can be checked at no cost.

```bash
curl https://apirouter.pleum.ai/v1/byok/catalog \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN"
```

Consumer subscriptions such as ChatGPT, Claude or Gemini cannot be used, and neither can token plans or coding plans. You cannot set a custom endpoint.

## How do I register a key?

Send the `preset_id` from the catalog and the key. No other fields are accepted.

```bash
curl -X POST https://apirouter.pleum.ai/v1/byok/keys \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "preset_id": "openai.payg.default",
    "api_key": "sk-..."
  }'
```

The key is stored encrypted and verified with the provider. Only a verified key becomes active. The response shows only the last four characters.

| Task | Request |
|---|---|
| List keys | `GET /v1/byok/keys` |
| Verify again | `POST /v1/byok/keys/{id}/verify` |
| Remove | `DELETE /v1/byok/keys/{id}` |
| This week's usage | `GET /v1/byok/usage` |

Registering the same preset again replaces the old key only if the new one passes verification.

A key that failed its first verification stays in the list as `failed`. It blocks requests to that provider's models (see below), so remove it or register a working key.

## Does it fall back to PleumRouter's key?

No. If a provider of the requested model has a registered key that is unverified, failed or unreadable, the request is rejected. It is not switched to a managed key or to another provider.

## What does BYOK cost?

You pay the provider for model usage. PleumRouter charges nothing up to a weekly allowance of BYOK tokens, and an overage fee in credits above it. `GET /v1/byok/status` returns both values (`free_period_tokens`, `overage_credits_per_1m`). The week restarts every Monday at 00:00 UTC.

## What does not work with BYOK?

Asynchronous video and 3D jobs. A job that would use a BYOK key returns `400`. Remove that provider's key to run it on a managed key, where one is available.

## Why did my request fail?

| Response | What to do |
|---|---|
| `403` | BYOK is not enabled. Check `/v1/byok/status` |
| `400 unknown_preset` | Copy `preset_id` exactly from the catalog |
| `409 preset_connection_unavailable` | That preset cannot be connected now; pick another |
| `422 invalid_credentials` | Check the key and its permissions in the provider console |
| `429` | Too many registration or verification requests; wait and retry |
| `503 validation_unavailable` | The provider could not be reached; retry later |
| `409 stored_secret_unavailable` | Remove the key and register it again |
| `402 byok_suspended` | Your personal credit balance is negative. Top up; the block lifts at the next check |

[한국어](../ko/byok.md)
