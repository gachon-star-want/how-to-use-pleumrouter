# Billing and payments

PleumRouter uses prepaid Korean won (KRW) credits that are deducted as you use them. One credit is worth KRW 1. Model prices carry no markup; an FX markup and a top-up platform fee apply separately.

> Official docs: https://router.pleum.ai/docs/pricing · https://router.pleum.ai/docs/billing/coupons · https://router.pleum.ai/docs/guides/krw-llm-api-payment

## How am I charged?

The provider's list price is applied to your usage in the model's billing unit (tokens, seconds, images and so on), then converted to KRW. There is no monthly subscription and no seat fee.

| Item | When it applies |
|---|---|
| Model markup | None. The provider list price is the basis |
| FX markup | On conversion to KRW. The applied rate refreshes about every 10 minutes |
| Platform fee | When you top up credits. 10% VAT is added on the credit amount plus the fee |

See the [pricing docs](https://router.pleum.ai/docs/pricing) for current rates and the formula. See [models](https://router.pleum.ai/models) or `GET /v1/models` for per-model prices. The rate from `GET /v1/fx-rate` is a display value fixed daily at 9:00 AM, so it can differ from the billing rate. KRW charges use the rate at call time, not at top-up time.

## How do I top up?

1. [Sign up](https://router.pleum.ai/signup). No card is needed to sign up.
2. Choose an amount on the [Billing page](https://router.pleum.ai/billing). There is a minimum top-up; see the [pricing docs](https://router.pleum.ai/docs/pricing).
3. Pay with a Korean-issued card (KRW, single payment), or another method if the Billing page offers one. The total charged is the credit amount plus the platform fee and VAT.

You do not need an international card. Postpaid billing is available only under an approved B2B contract ([ask](https://router.pleum.ai/business?topic=postpaid)).

## How do I check my balance?

Use the dashboard or `GET /v1/credits`. `frozen_krw` is the amount held for requests in progress.

```bash
# Balance and in-flight holds. Available = balance_krw - frozen_krw
curl https://apirouter.pleum.ai/v1/credits \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

## How do I check the cost of one request?

Cost is settled after the reply. The most reliable way is to look up `GET /v1/generation` with the `X-Request-Id` response header. It returns your own requests only.

```bash
# -i prints response headers so you can copy X-Request-Id
curl -i https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-5.4-mini", "messages": [{"role": "user", "content": "Hello!"}]}'
```

```bash
# Replace with the X-Request-Id header value from the response
curl "https://apirouter.pleum.ai/v1/generation?id=YOUR_REQUEST_ID" \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

Cost also appears in these places.

| Where | Applies to |
|---|---|
| `cost` in the response body | Non-streaming chat, embeddings, images, transcription, and System One. May be omitted when settlement is late |
| `X-Cost-Krw`, `X-Cost-Usd` headers | messages, responses, gemini, text-to-speech. Not on streams |
| `cost` in the last stream chunk | Streaming chat. Only once settlement has finished |

The `cost` object has `usd` (USD amount), `krw` (credits charged), `fx_rate` (rate applied) and `markup_rate` (model markup).

## Are failed calls billed?

The billing rules are on the [pricing page](https://router.pleum.ai/docs/pricing). To confirm whether a specific request was charged, use the lookup above or the request log in the dashboard. If a charge looks wrong, email support@pleum.ai with the `X-Request-Id`.

## How do coupons and the first-payment bonus work?

Enter a coupon code on the [Coupons tab](https://router.pleum.ai/billing?tab=coupons). The credit is added at once. API keys cannot redeem coupons; the API call needs a logged-in session token.

```bash
# Needs a logged-in session token. API keys cannot redeem coupons.
curl -X POST https://apirouter.pleum.ai/v1/coupons/YOUR_CODE/redeem \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN"
```

For sign-up bonus and first-payment reward amounts and conditions (time limit, once per card and so on), see [coupons and bonuses](https://router.pleum.ai/docs/billing/coupons). Free credits are not refunded as cash.

## Do credits expire?

Yes. Topped-up credits last 1 year from the top-up date. Free credits (bonuses, coupons) last 30 days from the grant date. This applies to credits charged or granted on or after October 2, 2026. For refund claims after expiry, see the [refund policy](https://router.pleum.ai/refund).

## How do I get receipts and tax invoices?

On the Billing page, open the transaction history and view the evidence for a top-up to get the card sales slip and the transaction statement (HTML or PDF). An electronic tax invoice is issued on request after [Korean business verification](https://router.pleum.ai/biz-verify).

Verify before you top up. Top-ups made before verification are not backdated if the payment is completed on or after December 19, 2026. Invoices required by law are still issued.

## Can I get a refund?

This summarizes the public [refund policy](https://router.pleum.ai/refund). The Korean original is legally binding.

- Unused paid credit is refunded without a fee if you ask within 7 days of the top-up.
- Used credit, free bonus and coupon credit, and unused balance after 7 days (self-serve) are not refundable.
- For duplicate payments, billing errors, or other company fault, contact support at any time. Overcharges are refunded in full with no fee.
- The platform fee and VAT are refunded in proportion. A first-payment bonus tied to that payment is taken back.

Read the full policy for statutory rights and other conditions.

## See also

- [Cost control](cost-control.md)
- [Students, research funds and grants](funding.md)
- [BYOK](byok.md)

[한국어](../ko/billing.md)
