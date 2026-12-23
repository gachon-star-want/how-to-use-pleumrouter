# 과금과 결제

PleumRouter는 원화(KRW) 선불 크레딧을 충전한 뒤 사용한 만큼 차감하는 방식입니다. 1크레딧은 1원이며, 모델 단가에는 마크업을 붙이지 않고 환율 마크업과 충전 플랫폼 수수료가 따로 적용됩니다.

> 공식 문서: https://router.pleum.ai/docs/pricing · https://router.pleum.ai/docs/billing/coupons · https://router.pleum.ai/docs/guides/krw-llm-api-payment

## 요금은 어떻게 계산됩니까?

모델의 과금 단위(토큰, 초, 장 등)와 사용량에 프로바이더 공시가를 곱하고 원화로 환산합니다. 월 구독료와 좌석 요금은 없습니다.

| 항목 | 적용 시점 |
|---|---|
| 모델 마크업 | 없습니다. 프로바이더 공시가를 기준으로 합니다 |
| 환율 마크업 | 원화로 환산할 때. 적용 환율은 약 10분마다 갱신합니다 |
| 플랫폼 수수료 | 크레딧을 충전할 때. 부가가치세 10%는 충전 크레딧과 수수료를 합한 금액에 붙습니다 |

현재 요율과 계산식은 [요금 문서](https://router.pleum.ai/docs/pricing)에서, 모델별 단가는 [모델 목록](https://router.pleum.ai/models) 또는 `GET /v1/models`에서 확인하십시오. `GET /v1/fx-rate`가 반환하는 환율은 매일 오전 9시에 고정하는 표시용 값이며 청구에 적용하는 환율과 다를 수 있습니다. 원화 청구액은 충전 시점이 아니라 호출 시점의 적용 환율로 계산합니다.

## 크레딧은 어떻게 충전합니까?

1. [가입](https://router.pleum.ai/signup)합니다. 가입에는 카드 등록이 필요하지 않습니다.
2. [결제 화면](https://router.pleum.ai/billing)에서 금액을 고릅니다. 최소 충전 금액이 있으며 값은 [요금 문서](https://router.pleum.ai/docs/pricing)에 있습니다.
3. 국내 발급 카드(원화, 일시불)로 결제합니다. 결제 화면에 다른 결제수단이 표시되면 그 수단을 선택할 수도 있습니다. 결제 화면의 ‘실결제금액’은 충전 크레딧에 플랫폼 수수료와 부가가치세를 더한 금액입니다.

해외 카드는 필요하지 않습니다. 후불은 승인된 B2B 계약에서만 이용할 수 있습니다([문의](https://router.pleum.ai/business?topic=postpaid)).

## 잔액은 어떻게 확인합니까?

대시보드 또는 `GET /v1/credits`로 확인합니다. `frozen_krw`는 진행 중인 요청을 위해 미리 잡아 둔 금액입니다.

```bash
# Balance and in-flight holds. Available = balance_krw - frozen_krw
curl https://apirouter.pleum.ai/v1/credits \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

## 요청 한 건의 비용은 어디에서 확인합니까?

비용은 응답 뒤에 정산합니다. 가장 확실한 방법은 응답 헤더 `X-Request-Id`로 `GET /v1/generation`을 조회하는 것입니다. 본인 호출만 조회됩니다.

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

그 밖의 위치는 다음과 같습니다.

| 위치 | 해당 호출 |
|---|---|
| 응답 본문 `cost` | 스트리밍이 아닌 chat·embeddings·images·받아쓰기, System One. 정산이 늦으면 생략될 수 있습니다 |
| 응답 헤더 `X-Cost-Krw`, `X-Cost-Usd` | messages, responses, gemini, 음성 합성. 스트리밍은 제외합니다 |
| 스트림 마지막 청크의 `cost` | chat 스트리밍. 정산이 끝난 경우에만 포함됩니다 |

`cost` 객체에는 `usd`(달러 금액), `krw`(차감 크레딧), `fx_rate`(적용 환율), `markup_rate`(모델 마크업)가 담깁니다.

## 실패한 호출도 과금됩니까?

과금 기준은 [요금 문서](https://router.pleum.ai/docs/pricing)에 있습니다. 특정 요청이 실제로 과금되었는지는 위의 조회 방법이나 대시보드의 호출 로그로 확인하십시오. 청구가 이상하면 `X-Request-Id`와 함께 support@pleum.ai로 문의하십시오.

## 쿠폰과 첫 결제 보너스는 어떻게 받습니까?

쿠폰은 대시보드의 [쿠폰 탭](https://router.pleum.ai/billing?tab=coupons)에서 코드를 입력해 등록합니다. 등록한 크레딧은 바로 잔액에 적립됩니다. API 키로는 등록할 수 없고 로그인 세션 토큰이 필요합니다.

```bash
# Needs a logged-in session token. API keys cannot redeem coupons.
curl -X POST https://apirouter.pleum.ai/v1/coupons/YOUR_CODE/redeem \
  -H "Authorization: Bearer $PLEUM_SESSION_TOKEN"
```

가입 보너스와 첫 결제 보상의 금액·조건(기한, 카드당 1회 등)은 [쿠폰·보너스 문서](https://router.pleum.ai/docs/billing/coupons)를 확인하십시오. 무상 크레딧은 현금으로 환불되지 않습니다.

## 크레딧에도 유효기간이 있습니까?

있습니다. 충전 크레딧은 충전일로부터 1년, 무상 크레딧(보너스·쿠폰 등)은 지급일로부터 30일입니다. 2026년 10월 2일 이후에 충전·지급된 크레딧에 적용합니다. 유효기간이 지난 뒤의 환급 청구 조건은 [환불정책](https://router.pleum.ai/refund)을 따릅니다.

## 세금계산서와 영수증은 어떻게 받습니까?

결제 화면의 ‘거래내역’ 탭에서 충전 건의 ‘증빙 보기’를 열면 카드 매출전표와 거래명세서(HTML·PDF)를 확인할 수 있습니다. 전자세금계산서는 [사업자 인증](https://router.pleum.ai/biz-verify)을 완료한 회원이 요청하면 발행합니다.

인증은 충전 전에 미리 완료하십시오. 사업자 인증 이전 충전분 중 2026년 12월 19일 이후 결제가 완료된 건은 소급 발행하지 않습니다. 법령상 발급 의무가 있는 경우는 예외입니다.

## 환불할 수 있습니까?

공개 [환불정책](https://router.pleum.ai/refund)(한국어 원문이 기준입니다)의 요약입니다.

- 사용하지 않은 충전(유상) 크레딧은 충전일부터 7일 이내에 신청하면 수수료 없이 환불합니다.
- 이미 사용한 크레딧, 무상 보너스·쿠폰 크레딧, 7일이 지난 미사용 잔액(셀프 환불)은 환불 대상이 아닙니다.
- 중복 결제·오과금 등 회사 귀책은 기간 제한 없이 고객센터에 문의하십시오. 과오금은 수수료 없이 전액 환급합니다.
- 플랫폼 수수료와 부가가치세는 환불 금액에 비례해 함께 환급합니다. 해당 결제에 연계된 첫 결제 보너스는 회수합니다.

법정 권리와 그 밖의 조건은 환불정책 전문을 확인하십시오.

## 함께 보기

- [비용 관리](cost-control.md)
- [학생·연구비·지원사업](funding.md)
- [BYOK](byok.md)

[English](../en/billing.md)
