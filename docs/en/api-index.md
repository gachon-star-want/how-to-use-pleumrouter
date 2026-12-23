# API index

A table of PleumRouter public API endpoints that have official docs. Append each path to `https://apirouter.pleum.ai`.

> Official docs: https://router.pleum.ai/docs/api · OpenAPI: https://apirouter.pleum.ai/openapi.json

## How do I read the auth column?

JWT is the dashboard login session token. For headers, see [API basics](api-basics.md). If a key has `scopes`, it needs the permission for that API.

## Text endpoints

| Method | Path | Auth | Purpose | Docs |
|---|---|---|---|---|
| POST | `/v1/chat/completions` | `plm_` key | Chat completions, OpenAI format | [chat-completions](https://router.pleum.ai/docs/api/chat-completions) |
| POST | `/v1/responses` | `plm_` key | Generate, OpenAI Responses format | [responses](https://router.pleum.ai/docs/api/responses) |
| POST | `/v1/responses/compact` | `plm_` key | Not supported. Returns 501 | [responses](https://router.pleum.ai/docs/api/responses) |
| POST | `/v1/responses/{request_id}/feedback` | JWT | Rate a routed response | [responses](https://router.pleum.ai/docs/api/responses) |
| POST | `/v1/messages` | `plm_` key | Create a message, Anthropic format | [messages](https://router.pleum.ai/docs/api/messages) |
| POST | `/v1/messages/count_tokens` | `plm_` key | Estimate input tokens | [messages](https://router.pleum.ai/docs/api/messages) |

## Gemini format endpoints

| Method | Path | Auth | Purpose | Docs |
|---|---|---|---|---|
| GET | `/v1beta/models` | None | Model list, Gemini format | [gemini](https://router.pleum.ai/docs/api/gemini) |
| GET | `/v1beta/models/{model}` | None | Get one model | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:generateContent` | `plm_` key | Generate content | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:streamGenerateContent` | `plm_` key | Stream content | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:countTokens` | `plm_` key | Count tokens | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:embedContent` | `plm_` key | Create one embedding | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:batchEmbedContents` | `plm_` key | Create many embeddings | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/upload/v1beta/files` | `plm_` key | Start a file upload | [gemini](https://router.pleum.ai/docs/api/gemini) |
| GET | `/v1beta/files` | `plm_` key | List files | [gemini](https://router.pleum.ai/docs/api/gemini) |
| GET | `/v1beta/files/{file_id}` | `plm_` key | Get a file | [gemini](https://router.pleum.ai/docs/api/gemini) |
| DELETE | `/v1beta/files/{file_id}` | `plm_` key | Delete a file | [gemini](https://router.pleum.ai/docs/api/gemini) |

## Embeddings, moderation, decisions endpoints

| Method | Path | Auth | Purpose | Docs |
|---|---|---|---|---|
| POST | `/v1/embeddings` | `plm_` key | Create text embeddings | [embeddings](https://router.pleum.ai/docs/api/embeddings) |
| POST | `/v1/moderations` | `plm_` key | Content moderation | [moderations](https://router.pleum.ai/docs/api/moderations) |
| POST | `/v1/systemone` | `plm_` key | Decision models (System One) | [systemone](https://router.pleum.ai/docs/api/systemone) |

## Image, audio, video, 3D endpoints

| Method | Path | Auth | Purpose | Docs |
|---|---|---|---|---|
| POST | `/v1/images/generations` | `plm_` key | Generate images | [images](https://router.pleum.ai/docs/api/images) |
| POST | `/v1/images/edits` | `plm_` key | Edit images | [images](https://router.pleum.ai/docs/api/images) |
| POST | `/v1/media/images` | `plm_` key | Upload an input image | [images](https://router.pleum.ai/docs/api/images) |
| DELETE | `/v1/media/images/{asset_id}` | `plm_` key | Delete an uploaded image | [images](https://router.pleum.ai/docs/api/images) |
| POST | `/v1/audio/speech` | `plm_` key | Text to speech | [audio](https://router.pleum.ai/docs/api/audio) |
| POST | `/v1/audio/transcriptions` | `plm_` key | Transcribe audio | [audio](https://router.pleum.ai/docs/api/audio) |
| POST | `/v1/audio/generations` | `plm_` key | Generate music (async job) | [music](https://router.pleum.ai/docs/api/music) |
| POST | `/v1/video/generations` | `plm_` key | Generate video (async job) | [video](https://router.pleum.ai/docs/api/video) |
| POST | `/v1/3d/generations` | `plm_` key | Generate 3D (async job) | [3d](https://router.pleum.ai/docs/api/3d) |
| GET | `/v1/jobs/{job_id}` | `plm_` key | Get job status | [video](https://router.pleum.ai/docs/api/video) |
| GET | `/v1/jobs/{job_id}/content` | `plm_` key | Download job output | [video](https://router.pleum.ai/docs/api/video) |
| GET | `/v1/jobs/{job_id}/result` | `plm_` key | Get a music job result | [music](https://router.pleum.ai/docs/api/music) |
| GET | `/v1/jobs/{job_id}/assets/{filename}` | `plm_` key | Download a 3D asset file | [3d](https://router.pleum.ai/docs/api/3d) |

## Models, credits, usage endpoints

| Method | Path | Auth | Purpose | Docs |
|---|---|---|---|---|
| GET | `/v1/models` | None | Models and prices | [models](https://router.pleum.ai/docs/api/models) |
| GET | `/v1/routing-modes` | None | Routing mode availability | [models](https://router.pleum.ai/docs/api/models) |
| GET | `/v1/fx-rate` | None | Display FX rate | [auth](https://router.pleum.ai/docs/api/auth) |
| GET | `/v1/credits` | JWT or `plm_` key | Credit balance | [credits](https://router.pleum.ai/docs/api/credits) |
| GET | `/v1/usage/report` | Key with `usage:read` | Usage report | [usage](https://router.pleum.ai/docs/api/usage) |
| GET | `/v1/usage/summary` | JWT | Usage summary | [usage](https://router.pleum.ai/docs/api/usage) |
| GET | `/v1/usage/requests` | JWT | Request logs | [usage](https://router.pleum.ai/docs/api/usage) |
| GET | `/v1/usage/classifications` | JWT | Request classifications | [usage](https://router.pleum.ai/docs/api/usage) |
| GET | `/v1/usage/audit-log` | JWT | Audit log | [usage](https://router.pleum.ai/docs/api/usage) |

## Keys and routing policies endpoints

| Method | Path | Auth | Purpose | Docs |
|---|---|---|---|---|
| GET | `/v1/keys` | JWT | List API keys | [keys](https://router.pleum.ai/docs/api/keys) |
| POST | `/v1/keys` | JWT | Create an API key | [keys](https://router.pleum.ai/docs/api/keys) |
| GET | `/v1/keys/usage` | JWT | Usage per key | [keys](https://router.pleum.ai/docs/api/keys) |
| PATCH | `/v1/keys/{key_id}` | JWT | Update a key | [keys](https://router.pleum.ai/docs/api/keys) |
| DELETE | `/v1/keys/{key_id}` | JWT | Delete a key | [keys](https://router.pleum.ai/docs/api/keys) |
| POST | `/v1/keys/{key_id}/regenerate` | JWT | Regenerate a key secret | [keys](https://router.pleum.ai/docs/api/keys) |
| GET | `/v1/management-keys` | JWT | List management keys | [keys](https://router.pleum.ai/docs/api/keys) |
| POST | `/v1/management-keys` | JWT | Create a management key | [keys](https://router.pleum.ai/docs/api/keys) |
| DELETE | `/v1/management-keys/{key_id}` | JWT | Delete a management key | [keys](https://router.pleum.ai/docs/api/keys) |
| GET | `/v1/provisioning/keys` | `plmk_` key | List child keys | [keys](https://router.pleum.ai/docs/api/keys) |
| POST | `/v1/provisioning/keys` | `plmk_` key | Create a child key | [keys](https://router.pleum.ai/docs/api/keys) |
| DELETE | `/v1/provisioning/keys/{key_id}` | `plmk_` key | Delete a child key | [keys](https://router.pleum.ai/docs/api/keys) |
| GET | `/v1/routing-policies` | JWT | List routing policies | [routing-policies](https://router.pleum.ai/docs/api/routing-policies) |
| POST | `/v1/routing-policies` | JWT | Create a routing policy | [routing-policies](https://router.pleum.ai/docs/api/routing-policies) |
| PATCH | `/v1/routing-policies/{policy_id}` | JWT | Update a routing policy | [routing-policies](https://router.pleum.ai/docs/api/routing-policies) |
| DELETE | `/v1/routing-policies/{policy_id}` | JWT | Delete a routing policy | [routing-policies](https://router.pleum.ai/docs/api/routing-policies) |

## Device login endpoints

| Method | Path | Auth | Purpose | Docs |
|---|---|---|---|---|
| POST | `/v1/auth/device/code` | None | Request a device code | [device-auth](https://router.pleum.ai/docs/api/device-auth) |
| POST | `/v1/auth/device/authorize` | JWT | Approve the code in a browser | [device-auth](https://router.pleum.ai/docs/api/device-auth) |
| POST | `/v1/auth/device/token` | None | Poll for tokens | [device-auth](https://router.pleum.ai/docs/api/device-auth) |

## Public statistics endpoints

| Method | Path | Auth | Purpose | Docs |
|---|---|---|---|---|
| GET | `/v1/stats/models` | None | Model statistics | [stats](https://router.pleum.ai/docs/api/stats) |
| GET | `/v1/stats/rankings` | None | Rankings | [stats](https://router.pleum.ai/docs/api/stats) |
| GET | `/v1/stats/usage-timeseries` | None | Usage over time | [stats](https://router.pleum.ai/docs/api/stats) |
| GET | `/v1/stats/apps` | None | Token ranking by app | [app-attribution](https://router.pleum.ai/docs/api/app-attribution) |

## Which documented paths are not in the OpenAPI list?

| Path | Purpose | Docs |
|---|---|---|
| `GET /v1/generation?id=` | Cost and record of one request | [api](https://router.pleum.ai/docs/api) |
| `WS /v1/realtime`, `WS /v1/realtime/translations` | Real-time voice | [realtime](https://router.pleum.ai/docs/api/realtime) |
| `POST /v1/fusion` | Ask several models at once (`plm_` key) | [fusion](https://router.pleum.ai/docs/features/fusion) |
| `GET/POST /v1/presets`, `PATCH/DELETE /v1/presets/{preset_id}` | Presets (JWT) | [presets](https://router.pleum.ai/docs/features/presets) |
| `GET/POST /v1/guardrails`, `PATCH/DELETE /v1/guardrails/{guardrail_id}` | Guardrails (JWT) | [guardrails](https://router.pleum.ai/docs/features/guardrails) |
| `/v1/byok/status`, `/catalog`, `/keys`, `/usage` | BYOK (JWT) | [byok](https://router.pleum.ai/docs/features/byok) |
| `POST /v1/coupons/{code}/redeem` | Redeem a coupon (JWT) | [coupons](https://router.pleum.ai/docs/billing/coupons) |

Rerank (`/v1/rerank`) is [currently not offered](https://router.pleum.ai/docs/api/rerank).

[한국어](../ko/api-index.md)
