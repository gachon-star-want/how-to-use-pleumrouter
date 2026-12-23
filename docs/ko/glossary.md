# PleumRouter 용어집

PleumRouter 문서와 화면에 나오는 말을 짧게 설명합니다.

> 공식 문서: https://router.pleum.ai/docs · https://router.pleum.ai/docs/overview

## 연결할 때 나오는 말은 무엇입니까?

- **API 키 (API key)**: `plm_`로 시작하는 비밀 문자열입니다. 모델을 호출할 때 `Authorization: Bearer`로 보냅니다. 비밀번호처럼 다루십시오.
- **프로비저닝(관리) 키 (Provisioning (management) key)**: `plmk_`로 시작합니다. 하위 API 키를 발급·관리하는 자동화에만 씁니다.
- **Base URL**: SDK나 도구가 요청을 보내는 주소입니다. OpenAI 호환 방식은 `https://apirouter.pleum.ai/v1`, Anthropic·Gemini 방식은 `https://apirouter.pleum.ai`입니다.
- **모델 ID (Model ID)**: `model` 필드에 넣는 이름입니다. 예: `gpt-5.5`, `claude-sonnet-5`. `GET /v1/models`로 확인합니다.
- **프로바이더 (Provider)**: 모델을 실제로 서빙하는 곳입니다. 한 모델에 여러 프로바이더가 있을 수 있습니다. `모델@프로바이더`(예: `claude-sonnet-5@anthropic`)로 고정하면 다른 프로바이더로의 자동 폴백이 꺼집니다.

## 비용과 관련된 말은 무엇입니까?

- **토큰 (Token)**: 모델이 글을 처리하는 단위입니다. 입력 토큰과 출력 토큰으로 나뉘며 텍스트 모델 요금의 기준입니다. 이미지·영상·음성 모델은 장·초·분 같은 다른 단위를 씁니다.
- **크레딧 (Credit)**: 선불로 충전해 사용량만큼 차감되는 잔액입니다. 원화 계정에서는 1크레딧이 1원입니다. [결제](billing.md)를 참고하십시오.
- **홀드(사전 예약) (Hold)**: 요청이 진행되는 동안 최대 예상 비용만큼 잔액을 잠시 잡아 두는 것입니다. 청구는 실제 사용량 기준입니다.
- **예산 한도 (Budget limit)**: API 키나 워크스페이스에 거는 지출 상한입니다. 넘으면 요청이 거부됩니다. [비용 관리](cost-control.md)를 참고하십시오.
- **Rate limit**: 일정 시간에 보낼 수 있는 요청 수의 제한입니다. 넘으면 429가 반환됩니다. [오류와 제한](errors-and-limits.md)을 참고하십시오.

## 라우팅과 관련된 말은 무엇입니까?

- **폴백 (Fallback)**: 프로바이더 호출이 실패하면 다음 후보로 넘어가는 동작입니다. 스트리밍은 첫 토큰이 나가기 전의 실패만 폴백합니다.
- **라우팅 정책 (Routing policy)**: 여러 모델을 묶어 순차 폴백(`fallback`), 가중 분배(`weighted`), 지연시간 우선(`latency`) 같은 규칙으로 저장한 것입니다. `model`에 `policy/<slug>`를 넣어 씁니다.
- **Auto**: `"model": "auto"`를 보내면 요청 내용을 분류해 모델을 대신 골라 줍니다. 선택된 실제 모델의 요금이 청구됩니다.
- **프리셋 (Preset)**: 모델, 시스템 프롬프트, 파라미터를 이름 붙여 저장한 것입니다. `model`에 `@preset/<slug>`를 넣어 씁니다.
- **BYOK**: Bring Your Own Key. 프로바이더의 종량제 API 키를 등록해 그 키로 라우팅합니다. BYOK 기능이 켜져 있을 때만 키를 등록하고 사용할 수 있습니다. ChatGPT·Claude 같은 소비자 구독은 쓸 수 없습니다. [BYOK](byok.md)를 참고하십시오.

## 요청과 응답에 나오는 말은 무엇입니까?

- **스트리밍 (Streaming)**: 응답을 완성 전에 조각으로 받는 방식입니다. `stream: true`로 켭니다.
- **컨텍스트 창 (Context window)**: 한 요청에서 모델이 다룰 수 있는 입력과 출력의 총 토큰 수입니다. 모델마다 다릅니다.
- **프롬프트 캐싱 (Prompt caching)**: 반복되는 입력 앞부분을 다시 계산하지 않고 재사용해 그 부분의 입력 요금을 낮추는 기능입니다. 프로바이더마다 조건과 요율이 다릅니다. [캐싱](caching.md)을 참고하십시오.
- **응답 캐시 (Response cache)**: 같거나 비슷한 요청에 저장된 응답을 돌려주는 키 설정입니다(`exact`·`semantic`). 기본값은 꺼짐입니다. 프롬프트 캐싱과는 다릅니다.
- **추론(reasoning) (Reasoning)**: 답하기 전에 모델이 내부적으로 단계를 밟아 생각하는 기능입니다. `reasoning_effort`로 강도를 정하며, 지원 여부는 모델마다 다릅니다.
- **툴 콜링 (Tool calling)**: 모델이 정해 둔 함수를 어떤 인자로 호출할지 알려 주는 기능입니다. 실행은 사용자 코드가 합니다.

## 도구, 보안, 팀에 나오는 말은 무엇입니까?

- **MCP**: Model Context Protocol. AI 도구가 외부 서비스에 연결하는 표준입니다. PleumRouter MCP 서버로 잔액·모델·사용량을 조회하고 이미지·영상·음성을 생성할 수 있습니다. [MCP](tools/mcp.md)를 참고하십시오.
- **코딩 에이전트 (Coding agent)**: Claude Code, Codex처럼 파일을 읽고 고치며 명령을 실행하는 AI 도구입니다.
- **PII 마스킹 (PII masking)**: 전화번호, 이메일, 카드번호 같은 개인정보를 감지해 프로바이더로 보내기 전에 가리는 키별 설정입니다. 형식 기반 감지이므로 모든 개인정보를 잡는다고 가정하지 마십시오.
- **가드레일 (Guardrail)**: 지정한 키워드나 패턴이 있는 채팅 요청을 차단(`block`)하거나 기록(`flag`)하는 정책입니다.
- **워크스페이스 (Workspace)**: 키, 예산, 로그, 라우팅을 프로젝트나 팀 단위로 나누는 공간입니다. [팀 사용](teams.md)을 참고하십시오.

[English](../en/glossary.md)
