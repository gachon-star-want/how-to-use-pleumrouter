# API 색인

PleumRouter의 공개 API 가운데 공식 문서가 있는 엔드포인트를 모은 표입니다. 경로는 `https://apirouter.pleum.ai` 뒤에 붙입니다.

> 공식 문서: https://router.pleum.ai/docs/api · OpenAPI: https://apirouter.pleum.ai/openapi.json

## 인증은 어떻게 읽습니까?

JWT는 대시보드 로그인 세션 토큰입니다. 헤더 사용법은 [API 기본 사용법](api-basics.md)을 보십시오. 키에 `scopes`를 지정했다면 해당 API의 권한이 있어야 합니다.

## 텍스트 엔드포인트

| Method | Path | 인증 | 용도 | 문서 |
|---|---|---|---|---|
| POST | `/v1/chat/completions` | `plm_` 키 | OpenAI 형식 채팅 완성 | [chat-completions](https://router.pleum.ai/docs/api/chat-completions) |
| POST | `/v1/responses` | `plm_` 키 | OpenAI Responses 형식 생성 | [responses](https://router.pleum.ai/docs/api/responses) |
| POST | `/v1/responses/compact` | `plm_` 키 | 미지원. 501을 반환합니다 | [responses](https://router.pleum.ai/docs/api/responses) |
| POST | `/v1/responses/{request_id}/feedback` | JWT | 라우팅 결과 평가 | [responses](https://router.pleum.ai/docs/api/responses) |
| POST | `/v1/messages` | `plm_` 키 | Anthropic 형식 메시지 생성 | [messages](https://router.pleum.ai/docs/api/messages) |
| POST | `/v1/messages/count_tokens` | `plm_` 키 | 입력 토큰 수 추정 | [messages](https://router.pleum.ai/docs/api/messages) |

## Gemini 형식 엔드포인트

| Method | Path | 인증 | 용도 | 문서 |
|---|---|---|---|---|
| GET | `/v1beta/models` | 없음 | Gemini 형식 모델 목록 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| GET | `/v1beta/models/{model}` | 없음 | 모델 하나 조회 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:generateContent` | `plm_` 키 | 콘텐츠 생성 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:streamGenerateContent` | `plm_` 키 | 콘텐츠 스트리밍 생성 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:countTokens` | `plm_` 키 | 토큰 수 확인 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:embedContent` | `plm_` 키 | 임베딩 하나 생성 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/v1beta/models/{model}:batchEmbedContents` | `plm_` 키 | 임베딩 여러 개 생성 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| POST | `/upload/v1beta/files` | `plm_` 키 | 파일 업로드 시작 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| GET | `/v1beta/files` | `plm_` 키 | 파일 목록 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| GET | `/v1beta/files/{file_id}` | `plm_` 키 | 파일 조회 | [gemini](https://router.pleum.ai/docs/api/gemini) |
| DELETE | `/v1beta/files/{file_id}` | `plm_` 키 | 파일 삭제 | [gemini](https://router.pleum.ai/docs/api/gemini) |

## 임베딩, 검열, 판단 엔드포인트

| Method | Path | 인증 | 용도 | 문서 |
|---|---|---|---|---|
| POST | `/v1/embeddings` | `plm_` 키 | 텍스트 임베딩 생성 | [embeddings](https://router.pleum.ai/docs/api/embeddings) |
| POST | `/v1/moderations` | `plm_` 키 | 콘텐츠 검열 | [moderations](https://router.pleum.ai/docs/api/moderations) |
| POST | `/v1/systemone` | `plm_` 키 | 판단 전용 모델 호출(System One) | [systemone](https://router.pleum.ai/docs/api/systemone) |

## 이미지, 오디오, 영상, 3D 엔드포인트

| Method | Path | 인증 | 용도 | 문서 |
|---|---|---|---|---|
| POST | `/v1/images/generations` | `plm_` 키 | 이미지 생성 | [images](https://router.pleum.ai/docs/api/images) |
| POST | `/v1/images/edits` | `plm_` 키 | 이미지 편집 | [images](https://router.pleum.ai/docs/api/images) |
| POST | `/v1/media/images` | `plm_` 키 | 입력 이미지 업로드 | [images](https://router.pleum.ai/docs/api/images) |
| DELETE | `/v1/media/images/{asset_id}` | `plm_` 키 | 업로드한 이미지 삭제 | [images](https://router.pleum.ai/docs/api/images) |
| POST | `/v1/audio/speech` | `plm_` 키 | 텍스트 음성 변환(TTS) | [audio](https://router.pleum.ai/docs/api/audio) |
| POST | `/v1/audio/transcriptions` | `plm_` 키 | 음성 받아쓰기 | [audio](https://router.pleum.ai/docs/api/audio) |
| POST | `/v1/audio/generations` | `plm_` 키 | 음악 생성(비동기 작업) | [music](https://router.pleum.ai/docs/api/music) |
| POST | `/v1/video/generations` | `plm_` 키 | 영상 생성(비동기 작업) | [video](https://router.pleum.ai/docs/api/video) |
| POST | `/v1/3d/generations` | `plm_` 키 | 3D 생성(비동기 작업) | [3d](https://router.pleum.ai/docs/api/3d) |
| GET | `/v1/jobs/{job_id}` | `plm_` 키 | 작업 상태 조회 | [video](https://router.pleum.ai/docs/api/video) |
| GET | `/v1/jobs/{job_id}/content` | `plm_` 키 | 작업 결과물 내려받기 | [video](https://router.pleum.ai/docs/api/video) |
| GET | `/v1/jobs/{job_id}/result` | `plm_` 키 | 음악 작업 결과 조회 | [music](https://router.pleum.ai/docs/api/music) |
| GET | `/v1/jobs/{job_id}/assets/{filename}` | `plm_` 키 | 3D 결과 파일 내려받기 | [3d](https://router.pleum.ai/docs/api/3d) |

## 모델, 잔액, 사용량 엔드포인트

| Method | Path | 인증 | 용도 | 문서 |
|---|---|---|---|---|
| GET | `/v1/models` | 없음 | 모델 목록과 가격 | [models](https://router.pleum.ai/docs/api/models) |
| GET | `/v1/routing-modes` | 없음 | 라우팅 모드 출시 상태 | [models](https://router.pleum.ai/docs/api/models) |
| GET | `/v1/fx-rate` | 없음 | 표시용 환율 | [auth](https://router.pleum.ai/docs/api/auth) |
| GET | `/v1/credits` | JWT 또는 `plm_` 키 | 크레딧 잔액 | [credits](https://router.pleum.ai/docs/api/credits) |
| GET | `/v1/usage/report` | `usage:read` 키 | 사용량 리포트 | [usage](https://router.pleum.ai/docs/api/usage) |
| GET | `/v1/usage/summary` | JWT | 사용량 요약 | [usage](https://router.pleum.ai/docs/api/usage) |
| GET | `/v1/usage/requests` | JWT | 요청 기록 | [usage](https://router.pleum.ai/docs/api/usage) |
| GET | `/v1/usage/classifications` | JWT | 요청 분류 내역 | [usage](https://router.pleum.ai/docs/api/usage) |
| GET | `/v1/usage/audit-log` | JWT | 감사 로그 | [usage](https://router.pleum.ai/docs/api/usage) |

## 키와 라우팅 정책 엔드포인트

| Method | Path | 인증 | 용도 | 문서 |
|---|---|---|---|---|
| GET | `/v1/keys` | JWT | API 키 목록 | [keys](https://router.pleum.ai/docs/api/keys) |
| POST | `/v1/keys` | JWT | API 키 발급 | [keys](https://router.pleum.ai/docs/api/keys) |
| GET | `/v1/keys/usage` | JWT | 키별 사용량 | [keys](https://router.pleum.ai/docs/api/keys) |
| PATCH | `/v1/keys/{key_id}` | JWT | 키 설정 변경 | [keys](https://router.pleum.ai/docs/api/keys) |
| DELETE | `/v1/keys/{key_id}` | JWT | 키 삭제 | [keys](https://router.pleum.ai/docs/api/keys) |
| POST | `/v1/keys/{key_id}/regenerate` | JWT | 키 비밀값 재발급 | [keys](https://router.pleum.ai/docs/api/keys) |
| GET | `/v1/management-keys` | JWT | 관리 키 목록 | [keys](https://router.pleum.ai/docs/api/keys) |
| POST | `/v1/management-keys` | JWT | 관리 키 발급 | [keys](https://router.pleum.ai/docs/api/keys) |
| DELETE | `/v1/management-keys/{key_id}` | JWT | 관리 키 삭제 | [keys](https://router.pleum.ai/docs/api/keys) |
| GET | `/v1/provisioning/keys` | `plmk_` 키 | 자식 키 목록 | [keys](https://router.pleum.ai/docs/api/keys) |
| POST | `/v1/provisioning/keys` | `plmk_` 키 | 자식 키 발급 | [keys](https://router.pleum.ai/docs/api/keys) |
| DELETE | `/v1/provisioning/keys/{key_id}` | `plmk_` 키 | 자식 키 삭제 | [keys](https://router.pleum.ai/docs/api/keys) |
| GET | `/v1/routing-policies` | JWT | 라우팅 정책 목록 | [routing-policies](https://router.pleum.ai/docs/api/routing-policies) |
| POST | `/v1/routing-policies` | JWT | 라우팅 정책 생성 | [routing-policies](https://router.pleum.ai/docs/api/routing-policies) |
| PATCH | `/v1/routing-policies/{policy_id}` | JWT | 라우팅 정책 수정 | [routing-policies](https://router.pleum.ai/docs/api/routing-policies) |
| DELETE | `/v1/routing-policies/{policy_id}` | JWT | 라우팅 정책 삭제 | [routing-policies](https://router.pleum.ai/docs/api/routing-policies) |

## 디바이스 로그인 엔드포인트

| Method | Path | 인증 | 용도 | 문서 |
|---|---|---|---|---|
| POST | `/v1/auth/device/code` | 없음 | 디바이스 로그인 코드 발급 | [device-auth](https://router.pleum.ai/docs/api/device-auth) |
| POST | `/v1/auth/device/authorize` | JWT | 브라우저에서 코드 승인 | [device-auth](https://router.pleum.ai/docs/api/device-auth) |
| POST | `/v1/auth/device/token` | 없음 | 토큰 폴링 | [device-auth](https://router.pleum.ai/docs/api/device-auth) |

## 공개 통계 엔드포인트

| Method | Path | 인증 | 용도 | 문서 |
|---|---|---|---|---|
| GET | `/v1/stats/models` | 없음 | 모델 통계 | [stats](https://router.pleum.ai/docs/api/stats) |
| GET | `/v1/stats/rankings` | 없음 | 순위 | [stats](https://router.pleum.ai/docs/api/stats) |
| GET | `/v1/stats/usage-timeseries` | 없음 | 사용량 추이 | [stats](https://router.pleum.ai/docs/api/stats) |
| GET | `/v1/stats/apps` | 없음 | 앱별 토큰 순위 | [app-attribution](https://router.pleum.ai/docs/api/app-attribution) |

## OpenAPI 목록에 없지만 문서에 있는 경로는 무엇입니까?

| 경로 | 용도 | 문서 |
|---|---|---|
| `GET /v1/generation?id=` | 호출 한 건의 비용과 기록 조회 | [api](https://router.pleum.ai/docs/api) |
| `WS /v1/realtime`, `WS /v1/realtime/translations` | 실시간 음성 | [realtime](https://router.pleum.ai/docs/api/realtime) |
| `POST /v1/fusion` | 여러 모델에 한 번에 질문(`plm_` 키) | [fusion](https://router.pleum.ai/docs/features/fusion) |
| `GET/POST /v1/presets`, `PATCH/DELETE /v1/presets/{preset_id}` | 프리셋(JWT) | [presets](https://router.pleum.ai/docs/features/presets) |
| `GET/POST /v1/guardrails`, `PATCH/DELETE /v1/guardrails/{guardrail_id}` | 가드레일(JWT) | [guardrails](https://router.pleum.ai/docs/features/guardrails) |
| `/v1/byok/status`, `/catalog`, `/keys`, `/usage` | BYOK(JWT) | [byok](https://router.pleum.ai/docs/features/byok) |
| `POST /v1/coupons/{code}/redeem` | 쿠폰 등록(JWT) | [coupons](https://router.pleum.ai/docs/billing/coupons) |

리랭크(`/v1/rerank`)는 [현재 제공하지 않습니다](https://router.pleum.ai/docs/api/rerank).

[English](../en/api-index.md)
