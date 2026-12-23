# 자주 묻는 질문 (FAQ)

PleumRouter를 쓰기 전에 많이 묻는 질문에 짧게 답합니다. 자세한 내용은 각 답의 링크에서 확인하십시오.

> 공식 문서: https://router.pleum.ai/docs/faq

## 서비스 기본

### PleumRouter는 무엇입니까?

PleumRouter는 대한민국의 주식회사 플레움에이아이가 운영하는 AI 모델 게이트웨이(LLM 게이트웨이)입니다. 하나의 API 키로 여러 프로바이더의 모델을 호출하고 원화 선불 크레딧으로 정산합니다. [초보자 안내](for-beginners.md)

### 어떤 모델을 쓸 수 있습니까?

GPT, Claude, Gemini 등 텍스트 모델과 이미지·음성·영상·3D 모델을 제공합니다. 현재 목록은 [모델 카탈로그](https://router.pleum.ai/models) 또는 `GET /v1/models`로 확인하십시오. [모델 안내](models.md)

### API base URL은 무엇입니까?

OpenAI 형식은 `https://apirouter.pleum.ai/v1`입니다. Anthropic·Gemini 형식 클라이언트는 `/v1` 없이 `https://apirouter.pleum.ai`를 씁니다. [API 기초](api-basics.md)

### 한국에서만 쓸 수 있습니까?

현재 PleumRouter는 대한민국 시장(원화 결제)을 대상으로 서비스합니다. [결제 안내](billing.md)

## 시작과 연결

### API 키는 어떻게 발급받습니까?

[가입](https://router.pleum.ai/signup)한 뒤 [API 키 페이지](https://router.pleum.ai/keys)에서 발급합니다. 키는 `plm_`로 시작하며 생성할 때 한 번만 표시됩니다. [대시보드 안내](dashboard.md)

### 기존 OpenAI 코드를 얼마나 바꿔야 합니까?

문서화된 호환 엔드포인트라면 `base_url`과 `api_key` 두 가지를 바꾸면 OpenAI SDK를 그대로 사용할 수 있습니다. 지원 파라미터는 모델마다 다릅니다. [API 기초](api-basics.md)

### Claude Code에서 쓸 수 있습니까?

네. `ANTHROPIC_BASE_URL=https://apirouter.pleum.ai`와 `ANTHROPIC_AUTH_TOKEN`을 설정합니다. [Claude Code 연결](tools/claude-code.md)

### Codex CLI, Cursor 같은 코딩 도구에서도 됩니까?

네. Codex는 Responses API로, Cursor 등은 OpenAI 호환 설정으로 연결합니다. [Codex](tools/codex.md), [Cursor](tools/cursor.md), [그 밖의 에이전트](tools/more-agents.md)

### 터미널에서 한 번에 설정할 수 있습니까?

`npm install -g pleumrouter`로 설치한 `pleum` CLI가 여러 코딩 에이전트를 PleumRouter에 연결해 실행합니다. [CLI 안내](tools/cli.md)

## 결제와 비용

### 원화로 결제할 수 있습니까?

네. 한국 카드(원화, 일시불)로 선불 크레딧을 충전합니다. 최소 충전액 등 현재 조건은 [요금 문서](https://router.pleum.ai/docs/pricing)를 확인하십시오. [결제 안내](billing.md)

### 수수료는 얼마입니까?

모델 사용료, 환율, 충전 수수료에 관한 현재 값은 바뀔 수 있으므로 [요금 문서](https://router.pleum.ai/docs/pricing)에서 확인하십시오. 충전 결제액에는 부가가치세가 포함됩니다. [비용 관리](cost-control.md)

### 세금계산서를 받을 수 있습니까?

사업자 인증을 완료한 회원이 요청하면 전자세금계산서를 발행합니다. 2026년 12월 19일 이후 결제가 완료된 건은 인증 이전 충전분에 소급 발행하지 않습니다(법령상 발급 의무가 있는 경우는 예외). 발급 조건은 [원화 결제 가이드](https://router.pleum.ai/docs/guides/krw-llm-api-payment)를 확인하십시오. [결제 안내](billing.md)

### 크레딧에도 만료일이 있습니까?

무상 지급 크레딧은 지급일로부터 30일, 충전 크레딧은 충전일로부터 1년 후 소멸합니다. 이 기간은 2026년 10월 2일 이후 충전·지급분에 적용합니다. 유효기간이 지난 뒤의 환급 청구 조건은 [이용약관](https://router.pleum.ai/terms) 제9조를 확인하십시오. [결제 안내](billing.md)

### 실패한 호출도 과금됩니까?

과금 기준은 [요금 문서](https://router.pleum.ai/docs/pricing)에 있습니다. 특정 요청이 과금되었는지는 `X-Request-Id`로 조회할 수 있습니다. [과금과 결제](billing.md)

### 키마다 사용 금액을 제한할 수 있습니까?

네. API 키별로 일·주·월 크레딧 예산, 월 토큰 한도, 허용 모델을 설정할 수 있습니다. [비용 관리](cost-control.md)

### 팀이 함께 쓸 수 있습니까?

계정 소유자가 Workspace에 동료를 초대할 수 있고, 사용량과 선불 크레딧은 소유자 계정에 합산됩니다. [팀 안내](teams.md)

## 보안과 데이터

### 제 데이터는 어디에서 처리됩니까?

웹·API 서버와 데이터베이스는 말레이시아(쿠알라룸푸르)에서 운영되고, 모델 추론은 모델 제공자의 인프라(국외일 수 있음)에서 이뤄집니다. [보안과 개인정보](security-and-privacy.md)

### 국내에서만 추론하도록 지정할 수 있습니까?

현재는 국내 전용 추론을 보장하지 않습니다. [보안과 개인정보](security-and-privacy.md)

### 프롬프트와 응답이 저장됩니까?

개인정보처리방침상 PleumRouter는 '서비스 개선을 위한 입력 내용 활용'에 별도로 동의한 경우에만 요청·응답 본문을 저장합니다. 직접 켠 응답 캐시, `Idempotency-Key` 재전송, 업로드 파일처럼 기능에 저장이 필요한 경우가 있습니다. 사용량·청구 메타데이터는 별도로 처리하며, 모델 제공자의 보존·학습 정책은 제공자마다 다릅니다. [보안과 개인정보](security-and-privacy.md)

### 개인정보를 가려서 보낼 수 있습니까?

API 키별 개인정보 마스킹은 기본으로 켜져 있으며, 선택한 항목을 텍스트에서 감지해 프로바이더로 보내기 전에 가립니다. 형식 기반 감지이므로 모든 개인정보를 가린다고 보장하지 않습니다. [보안과 개인정보](security-and-privacy.md)

### API 키가 유출되면 어떻게 합니까?

대시보드의 API 키 목록에서 해당 키를 재발급하십시오. 이전 키는 즉시 거절되고 예산·허용 모델 설정과 사용 내역은 유지됩니다. [보안과 개인정보](security-and-privacy.md)

### 제 프로바이더 키를 연결해 쓸 수 있습니까?

BYOK(Bring Your Own Key) 기능이 있습니다. 사용 가능 여부는 `GET /v1/byok/status`의 `enabled` 값으로 확인하십시오. 이 API는 `plm_` 키가 아니라 로그인 세션 토큰으로 호출합니다. [BYOK 안내](byok.md)

### 회원 탈퇴는 어떻게 합니까?

웹 설정 화면에서 탈퇴합니다. 마이너스 잔액, 정산 중인 사용액, 미납 청구서가 남아 있으면 설정 화면에서 탈퇴할 수 없으므로 support@pleum.ai로 요청하십시오. 미사용 크레딧이 있다면 먼저 [환불정책](https://router.pleum.ai/refund)을 확인하십시오.

### 고객지원은 어디로 문의합니까?

support@pleum.ai로 메일을 보내십시오. 팀 도입이나 후불 상담은 [비즈니스 문의](https://router.pleum.ai/business)를 이용하십시오. API 키는 보내지 마십시오.

## 기능과 문제 해결

### 스트리밍과 함수 호출(tool calling)을 지원합니까?

네. OpenAI 형식의 `stream`과 `tools`를 지원하며 세부 지원 범위는 모델마다 다릅니다. [채팅 기능](chat-features.md)

### 이미지, 음성, 영상도 만들 수 있습니까?

네. 같은 API 키로 전용 미디어 API를 호출합니다. 파라미터는 모델마다 다릅니다. [이미지](images.md), [음성](audio.md), [영상](video.md), [음악·3D](music-and-3d.md)

### 프로바이더에 장애가 나면 어떻게 됩니까?

재시도와 폴백 후에도 실패하면 오류가 반환됩니다. 실패한 호출이 과금될 수 있는 경우는 [과금과 결제](billing.md)를 보십시오. [라우팅 안내](routing.md)

### OpenRouter와 무엇이 다릅니까?

PleumRouter는 원화 선불 결제, 요청 시 세금계산서 발행, API 키별 개인정보 마스킹을 제공합니다. 지원 모델과 기능, 가격은 서비스마다 다르므로 필요한 모델을 먼저 확인하십시오. [OpenRouter에서 이전하기](migrate-from-openrouter.md)

### 401, 402, 429 오류가 납니다. 어떻게 합니까?

401은 키 문제, 402는 크레딧 또는 키 예산 문제, 429는 호출 속도 제한 등입니다. [문제 해결](troubleshooting.md)

[English](../en/faq.md)
