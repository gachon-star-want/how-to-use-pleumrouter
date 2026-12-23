# BYOK(본인 API 키 사용)

BYOK는 본인의 프로바이더 API 키를 등록해 그 키로 요청을 보내는 기능입니다. 모델 사용료는 프로바이더가 본인 계정에 청구합니다. 프로바이더의 종량제 API 계정이 이미 있을 때 사용하십시오.

> 공식 문서: https://router.pleum.ai/docs/features/byok

## BYOK를 바로 쓸 수 있습니까?

공식 문서에 따르면 로그인한 모든 사용자가 별도 신청 없이 쓸 수 있습니다. 다만 서비스 전체 설정으로 꺼질 수 있으므로 먼저 상태를 확인하십시오. `enabled`가 `false`이면 키 등록은 `403`을 반환하고 요청은 PleumRouter의 관리형 키로 처리됩니다.

BYOK 엔드포인트는 모두 `plm_` 키가 아니라 대시보드 세션 토큰(`PLEUM_SESSION_TOKEN`)으로 인증합니다.

```bash
curl https://apirouter.pleum.ai/v1/byok/status \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN"
```

## 어떤 키를 연결할 수 있습니까?

카탈로그가 반환하는 프리셋만 연결할 수 있습니다. 비용 없이 검증할 수 있는 프로바이더의 종량제 API 키입니다.

```bash
curl https://apirouter.pleum.ai/v1/byok/catalog \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN"
```

ChatGPT, Claude, Gemini 같은 소비자 구독과 토큰 플랜, 코딩 플랜은 쓸 수 없습니다. 사용자 지정 endpoint도 설정할 수 없습니다.

## 키는 어떻게 등록합니까?

카탈로그의 `preset_id`와 키를 보냅니다. 다른 필드는 받지 않습니다.

```bash
curl -X POST https://apirouter.pleum.ai/v1/byok/keys \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "preset_id": "openai.payg.default",
    "api_key": "sk-..."
  }'
```

키는 암호화해 저장하고 프로바이더에 검증합니다. 검증된 키만 활성화됩니다. 응답에는 마지막 네 자리만 표시됩니다.

| 작업 | 요청 |
|---|---|
| 키 목록 | `GET /v1/byok/keys` |
| 다시 검증 | `POST /v1/byok/keys/{id}/verify` |
| 연결 해제 | `DELETE /v1/byok/keys/{id}` |
| 이번 주 사용량 | `GET /v1/byok/usage` |

같은 프리셋에 다시 등록하면 새 키가 검증에 성공할 때만 기존 키를 교체합니다.

처음 등록에서 검증에 실패한 키는 `failed` 상태로 목록에 남습니다. 이 키가 있으면 해당 프로바이더 모델의 요청이 거부되므로(아래 참고), 해제하거나 정상 키를 다시 등록하십시오.

## 실패하면 PleumRouter 키로 대신 처리합니까?

아닙니다. 요청한 모델의 프로바이더에 등록한 키가 미검증, 검증 실패, 복호화 불가 상태이면 요청이 거부됩니다. 관리형 키나 다른 프로바이더로 바꾸지 않습니다.

## BYOK 비용은 얼마입니까?

모델 사용료는 프로바이더에 냅니다. PleumRouter는 주간 BYOK 토큰 무료 한도까지는 수수료를 받지 않고, 초과분에는 크레딧으로 수수료를 부과합니다. 두 값은 `GET /v1/byok/status`의 `free_period_tokens`, `overage_credits_per_1m`에서 확인합니다. 주간 집계는 매주 월요일 00:00 UTC에 새로 시작합니다.

## BYOK로 안 되는 것은 무엇입니까?

비동기 영상·3D 생성 작업은 지원하지 않습니다. BYOK 키를 쓰게 되는 작업은 `400`을 반환합니다. 해당 프로바이더의 키를 해제하면 관리형 키가 있는 경우 그 키로 처리할 수 있습니다.

## 요청이 실패하면 어떻게 합니까?

| 응답 | 조치 |
|---|---|
| `403` | BYOK가 꺼져 있습니다. `/v1/byok/status`를 확인하십시오 |
| `400 unknown_preset` | 카탈로그의 `preset_id`를 그대로 복사하십시오 |
| `409 preset_connection_unavailable` | 지금 연결할 수 없는 프리셋입니다. 다른 것을 고르십시오 |
| `422 invalid_credentials` | 프로바이더 콘솔에서 키와 권한을 확인하십시오 |
| `429` | 등록·검증 요청이 너무 잦습니다. 잠시 후 다시 시도하십시오 |
| `503 validation_unavailable` | 프로바이더에 연결하지 못했습니다. 나중에 다시 시도하십시오 |
| `409 stored_secret_unavailable` | 키를 해제한 뒤 다시 등록하십시오 |
| `402 byok_suspended` | 개인 크레딧 잔고가 마이너스입니다. 충전하면 다음 점검 때 해제됩니다 |

[English](../en/byok.md)
