# 보안과 개인정보

PleumRouter에서 API 키를 관리하는 방법, 개인정보 마스킹과 가드레일의 범위, 데이터가 처리·저장되는 위치를 정리합니다. 이 문서는 법령 준수를 보증하지 않으며, 법적 효력이 있는 원문은 [개인정보처리방침](https://router.pleum.ai/privacy)입니다.

> 공식 문서: https://router.pleum.ai/docs/pii-masking · https://router.pleum.ai/docs/data-residency · https://router.pleum.ai/docs/features/guardrails · https://router.pleum.ai/docs/api/keys

## API 키는 어떻게 관리합니까?

키를 환경변수나 비밀 저장소에 두고 소스 코드나 공개 저장소에 넣지 마십시오. 전체 키는 생성할 때 한 번만 표시되고 서버에는 해시만 남습니다.

```bash
# Keep the key in an environment variable, never in source code.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

[API 키 페이지](https://router.pleum.ai/keys)에서 용도별로 키를 나누고 다음 제한을 설정하면 유출 시 피해를 줄일 수 있습니다.

- 일·주·월 예산과 월 토큰 한도
- 허용 모델 목록
- 허용 IP/CIDR 목록(`ip_allowlist`)
- 권한 범위(`scopes`)와 만료 시각(`expires_at`)

자세한 설정은 [비용 관리](cost-control.md)를 보십시오.

## 키가 유출되면 어떻게 합니까?

대시보드 API 키 목록에서 해당 키를 즉시 재발급하십시오. 유예 시간 없이 이전 키가 거절되며 키 ID, 예산, 허용 모델, 사용 내역은 유지됩니다. 더 쓰지 않는 키는 비활성화하거나 삭제하십시오.

`pleum` CLI 토큰이 저장된 노트북을 잃어버렸다면 웹 설정의 로그인 세션에서 해당 Pleum CLI 항목을 종료하십시오.

## 개인정보 마스킹은 무엇을 합니까?

API 키에서 선택한 개인정보 항목을 텍스트에서 감지해 AI 프로바이더로 보내기 전에 `[phone_kr_MASKED]` 같은 표시로 바꿉니다. 대시보드 키 관리의 "개인정보 마스킹"에서 끄기·최소·표준·금융·의료·공공·전체 프리셋을 고르거나 항목을 직접 조합합니다. 새 키는 마스킹이 기본으로 켜져 있습니다([API 키 문서](https://router.pleum.ai/docs/api/keys)의 `pii_masking_enabled` 기본값 `true`). 원문을 그대로 보내야 하는 작업이라면 사용 중인 키의 설정을 확인하십시오.

표준 프리셋 항목은 휴대전화·일반전화 번호, 이메일(부분 마스킹), 카드번호, 주민등록번호·외국인등록번호(13자리 형식), 여권번호, 운전면허번호입니다. 규제 프로필이나 업종이 설정된 계정에는 계좌번호(금융), 환자 ID·진료기록번호·건강보험번호(의료), 군번·CI/DI(공공) 같은 필수 항목이 추가되며 이를 끌 수 없습니다.

## 마스킹의 한계는 무엇입니까?

감지는 형식 기반이므로 모든 개인정보를 가린다고 보장하지 않습니다. 문서가 설명하는 범위는 요청·응답의 텍스트이므로 이미지·음성·파일 속 정보가 가려진다고 가정하지 마십시오. 가능하면 개인정보를 처음부터 보내지 말고, 마스킹은 조직의 법률·컴플라이언스 검토를 대신하지 않습니다.

## 가드레일은 무엇이고 마스킹과 어떻게 다릅니까?

가드레일은 키워드나 정규식으로 요청을 검사해 프로바이더 호출 전에 차단(`block`)하거나 표시(`flag`)하는 정책입니다. 마스킹은 내용을 가려서 보내고, 가드레일 `block`은 요청 자체를 거부합니다.

```bash
# Guardrail management uses your login session token (JWT), not a plm_ key.
curl https://apirouter.pleum.ai/v1/guardrails \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ "name": "no-secrets", "blocked_terms": ["api_key", "AWS_SECRET", "password"], "action": "block" }'
```

- `block`에 걸리면 HTTP 403 `guardrail_blocked`가 반환되고 프로바이더를 호출하지 않으며 과금되지 않습니다.
- `flag`는 요청을 통과시키고 감사 이벤트만 남깁니다. 요청 내용은 저장하지 않고 정책 이름과 일치한 키워드만 남깁니다.
- 대상 경로는 `/v1/chat/completions`, `/v1/messages`, `/v1/responses`, `/v1/fusion`, Gemini `generateContent`·`streamGenerateContent`입니다.
- 텍스트만 검사하며 이미지는 무시합니다. 키워드는 대소문자를 구분하지 않는 부분 문자열로 비교하므로 긴 단어의 일부도 일치합니다.
- `blocked_patterns`는 RE2 문법이며 정책당 20개, 각 200자 이하입니다.

## 데이터는 어디에서 처리되고 저장됩니까?

2026년 11월 14일부터 웹 프론트엔드·API 서버·데이터베이스·Redis는 말레이시아(쿠알라룸푸르)의 Hostinger 서버에서 운영됩니다. SDK나 CLI의 직접 API 호출도 이 서버를 거쳐 선택한 모델 제공자로 전달됩니다.

| 데이터 | 위치 |
| --- | --- |
| 계정·이용기록·동의이력·결제 원장 | 말레이시아 |
| 데이터베이스 백업(암호화) | 네덜란드(최대 14일), 서울 사본(최대 7일) |
| 모델 추론(프롬프트·응답) | 모델별 처리 국가, 국외일 수 있음 |
| 이메일·보안·통계·오류추적 | 국외(미국·글로벌) |

처리 국가는 개인정보처리방침 제5조의 제공자별 표를 확인하십시오. 국내 회사의 모델도 추론 인프라가 국외일 수 있으며, 국내에서만 추론하는 옵션은 제공하지 않습니다.

## 무엇이 저장됩니까?

개인정보처리방침상 회사가 저장하는 요청·응답 본문은 '서비스 개선을 위한 입력 내용 활용'에 별도로 동의한 경우에 한합니다. 동의를 철회하거나 탈퇴하면 파기합니다. 사용량·청구 메타데이터는 계약 이행과 법정 보존 목적으로 별도 처리합니다. 또한 처리방침 제2조의2에 따라 요청 의도 분류, 토큰 수, 요청 파라미터, 프롬프트의 비가역 해시값 같은 가명정보를 동의 없이 처리할 수 있으며 여기에 원문은 포함되지 않습니다. `HTTP-Referer`와 `X-Title` 헤더를 보내면 그 값이 사용 기록에 저장됩니다.

업로드 파일처럼 기능 자체가 저장을 필요로 하는 경우가 있습니다. API 키의 응답 캐시(`response_cache_mode`, 기본값 `off`)를 `exact`나 `semantic`으로 켜면 같은 요청에 다시 답하기 위해 응답을 일정 시간 저장합니다. 또한 이미지 API에서 `Idempotency-Key`를 쓰면 저장된 응답을 24시간 동안 다시 돌려줍니다. 보존 기간 전체는 [개인정보처리방침](https://router.pleum.ai/privacy)을 확인하십시오.

## 모델 제공자는 입력을 학습에 씁니까?

제공자마다 다릅니다. 개인정보처리방침 제5조 표에 제공자별 국외 이전 국가, 학습 사용 여부, 보존 기간이 있습니다. 거부 옵션 없이 입력을 학습에 쓰는 제공자(처리방침 기준 DeepSeek·Moonshot AI)에는 별도로 동의한 경우에만 요청을 보냅니다. 동의하지 않으면 같은 모델을 서빙하는 다른 제공자가 처리하고, 다른 제공자가 없는 모델은 쓸 수 없으며 403 `xborder_training_consent_required`가 반환될 수 있습니다. 동의는 설정 > 계정에서 관리합니다. 설정 > 라우팅의 '프롬프트 학습 거부 제공자만'을 켜면 학습 '미사용'으로 확인된 제공자에게만 전송합니다.

[English](../en/security-and-privacy.md)
