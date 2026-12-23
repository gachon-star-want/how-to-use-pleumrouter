# 문제 해결

PleumRouter 연결과 호출에서 자주 생기는 문제를 증상, 원인, 해결 순으로 정리합니다.

> 공식 문서: https://router.pleum.ai/docs/api/errors · https://router.pleum.ai/docs/limits · https://router.pleum.ai/docs/cookbook

## 먼저 무엇을 확인합니까?

키, 모델 ID, 실제 HTTP 상태 코드를 순서대로 확인하십시오. 마지막 명령은 호출에 성공하면 과금됩니다.

```bash
# 1. Is the key set in this shell? (prints only the prefix)
echo "${PLEUM_API_KEY:0:4}"

# 2. Is the API reachable and the model ID valid? (public, no key needed)
curl -s https://apirouter.pleum.ai/v1/models | grep -o '"gpt-5.5"' | head -1

# 3. Does the key work? (-i shows the status code and headers)
curl -i https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello" }] }'
```

## HTTP 상태 코드별로 어떻게 해결합니까?

`error.code` 또는 `detail`로 원인을 구분하십시오. `message`는 한국어 안내문이므로 코드에서 파싱하지 마십시오. 오류 본문 형식은 `/v1/messages`(Anthropic 형식)와 `/v1beta`(Google 형식)가 다릅니다.

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 400 지원하지 않는 모델 | 모델 ID 오타, 카탈로그에 없는 모델, 키의 허용 모델 밖 | `GET /v1/models`로 ID를 확인하고 키의 허용 모델 설정을 점검하십시오 |
| 400 / 422 파라미터 거부 | 모델이 받지 않는 값(해상도, 길이, 참조 이미지 수 등) 또는 스키마 위반 | 오류 메시지의 허용값을 확인해 수정하십시오 |
| 401 | API 키 누락·무효·만료, 재발급 전 키, 삭제된 계정 | 환경변수와 `plm_` 키를 확인하고 필요하면 재발급하십시오 |
| 402 `insufficient_credits` | 크레딧 부족 | [결제 페이지](https://router.pleum.ai/billing)에서 충전하십시오 |
| 402 `request_exceeds_credits` | 요청의 최대 비용이 잔액을 초과 | `max_tokens`를 줄이거나 충전하십시오 |
| 402 `byok_suspended` | BYOK 사용료 미납으로 BYOK 호출 정지 | 충전하면 자동으로 해제됩니다 |
| 402 `monthly_budget_exceeded` / `monthly_token_quota_exceeded` | 키의 예산 또는 토큰 한도 초과 | 충전이 아니라 키 설정에서 한도를 조정하십시오 |
| 403 | IP 허용 목록, 권한 범위, 학습 동의, 워크스페이스 한도, 가드레일, 허용 Origin | `error.code`를 확인해 해당 설정을 고치십시오 |
| 404 | 없는 경로·작업 ID 또는 base URL 오류(`/v1` 누락·중복) | base URL과 경로를 확인하십시오 |
| 409 | 같은 `Idempotency-Key` 요청이 처리 중 | 잠시 후 같은 본문으로 다시 보내십시오 |
| 413 | 요청 본문이 상한(기본 50MB) 초과 | 파일이나 입력을 줄이십시오 |
| 415 | 지원하지 않는 이미지·마스크 MIME 형식 | 지원 형식으로 바꾸십시오 |
| 429 | 분당 호출 제한(채팅 키당 기본 100회), 동시 요청, 업스트림 한도 | `Retry-After` 이후 지수 백오프로 재시도하십시오 |
| 500 / 502 | 플랫폼 내부 오류 또는 게이트웨이 오류(본문이 JSON이 아닐 수 있음) | 잠시 후 재시도하고 계속되면 문의하십시오 |
| 503 | 업스트림 오류 또는 일시적 처리 불가 | `retryable=true`면 백오프 재시도, `false`면 요청을 고치거나 모델을 바꾸십시오 |
| 200인데 스트림이 중간에 끝남 | 스트리밍 중 업스트림 중단 | SSE의 `error` 이벤트를 확인하십시오. `partial=true`면 받은 부분만 과금됩니다 |

## Claude Code에서 안 될 때는?

설정 방법은 [Claude Code](tools/claude-code.md)를 보십시오.

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 로그인 화면이 뜸 | 게이트웨이 인증값이 없음 | `ANTHROPIC_AUTH_TOKEN`을 셸이나 `~/.claude/settings.json`의 `env`에 두십시오 |
| 인증 충돌 경고 | 저장된 Claude 로그인과 키가 함께 있음 | `/logout` 후 다시 시작하고, 남은 `ANTHROPIC_API_KEY`는 빈 값으로 덮어쓰십시오 |
| 404 `/v1/v1/messages` | `ANTHROPIC_BASE_URL`에 `/v1`이 붙음 | `https://apirouter.pleum.ai`로 바꾸십시오 |
| 401 | 키가 비었거나 다른 인증값을 사용 | `/status`의 `Auth token`이 `ANTHROPIC_AUTH_TOKEN`인지 확인하십시오 |
| model not found | 카탈로그에 없는 기본 모델 ID 또는 슬롯 변수 오타 | 슬롯 변수에 카탈로그 ID를 넣으십시오 |
| 긴 작업이 끊김 | 요청 시간 초과 | `API_TIMEOUT_MS=3000000`으로 설정하십시오 |
| 설정이 반영되지 않음 | 실행 중인 세션, 또는 `settings.json` 값이 우선 | 모두 종료 후 새 터미널에서 실행하십시오 |

## Codex CLI · Codex Desktop에서 안 될 때는?

설정 방법은 [Codex CLI](tools/codex.md)와 [Codex Desktop](tools/codex-desktop.md)을 보십시오.

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 401 | `env_key` 환경변수가 비었거나 키가 틀림 | `plm_` 키가 설정됐는지 확인하십시오 |
| Windows에서 401 | 열려 있던 터미널·앱이 새 변수를 못 봄 | `setx` 후 Codex를 완전히 종료하고 다시 여십시오 |
| Codex Desktop 401 | 앱은 셸의 `export`를 읽지 못함 | `~/.codex/config.toml`의 `http_headers`에 키를 넣거나 `pleum wire codex`를 실행하십시오 |
| 404 | `base_url`의 `/v1` 누락·중복 | `https://apirouter.pleum.ai/v1`로 설정하십시오 |
| 재연결이 반복됨 | `supports_websockets = false` 누락 | provider 블록에 추가하십시오 |
| 설정이 무시됨 | 프로젝트 안의 설정 파일을 수정함 | 홈의 `~/.codex/config.toml`에 설정하십시오 |
| `Model metadata … not found` 경고 | Codex 내장 목록에 없는 ID | 동작하지만 컨텍스트 길이 등이 기본값이 됩니다 |
| 웹 검색·서버 compact 실패 | 내장 도구 미지원, 서버 compact는 501 | MCP·셸 도구와 로컬 compact를 쓰십시오 |

## OpenCode에서 안 될 때는?

설정 방법은 [OpenCode](tools/opencode.md)를 보십시오.

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 401 | `{env:PLEUM_API_KEY}`가 비었거나 키가 틀림 | 변수 또는 `opencode auth list`의 저장 키를 확인하십시오 |
| 모델이 목록에 없음 | `models`에 ID를 적지 않았거나 재시작 안 함 | `opencode.json`에 ID를 적고 완전히 재시작하십시오 |
| `/connect`만 했는데 동작 안 함 | `/connect`는 키만 저장 | `baseURL`과 `models`를 `opencode.json`에 작성하십시오 |
| 404 | `baseURL` 오류 | `/v1`까지만 쓰고 `/chat/completions`는 붙이지 마십시오 |

## Antigravity CLI · Gemini CLI에서 안 될 때는?

설정 방법은 [Antigravity CLI](tools/antigravity.md)와 [Gemini CLI](tools/gemini-cli.md)를 보십시오.

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| Antigravity가 키를 무시하고 Google 로그인 | `modelProvider` 설정 없음 | `~/.gemini/antigravity-cli/settings.json`에 `"modelProvider": "gemini"`를 넣거나 `pleum agy`를 쓰십시오 |
| 404 | `GOOGLE_GEMINI_BASE_URL`에 `/v1` 또는 `/v1beta`가 붙음 | `https://apirouter.pleum.ai`만 쓰십시오 |
| 401 | `GEMINI_API_KEY`가 `plm_` 키가 아니거나 다른 터미널에서 설정 | 같은 터미널에서 `export`하십시오 |
| `not recognized as a known model` | agy는 아는 Gemini 모델만 받음 | `agy models`로 ID를 확인하십시오 |

## Claude Desktop에서 안 될 때는?

설정 방법은 [Claude Desktop](tools/claude-desktop.md)를 보십시오.

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| Gateway 항목이 없음 | 개발자 모드 미적용 | 개발자 모드를 켠 뒤 앱을 완전히 종료하고 다시 여십시오 |
| 연결 오류 | Gateway base URL에 `/v1`이나 끝의 `/`가 있음 | `https://apirouter.pleum.ai`만 입력하십시오 |
| 401 | 인증 방식 설정 오류 | Static API key, bearer, `plm_` 키를 확인하고 OIDC 칸은 비우십시오 |

## Cursor · Cline · Roo Code · Kilo Code에서 안 될 때는?

설정 방법은 [Cursor](tools/cursor.md)와 [Cline · Roo Code · Kilo Code](tools/cline-roo-kilo.md)를 보십시오.

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| OpenRouter 항목을 골랐더니 실패 | openrouter.ai 주소가 고정돼 있음 | **OpenAI Compatible** 항목을 선택하십시오 |
| 요청이 404 | base URL에 `/v1` 누락 또는 `/chat/completions` 추가 | `https://apirouter.pleum.ai/v1`로 설정하십시오 |
| 401 | 예시 키를 그대로 사용 | 대시보드에서 발급한 실제 키를 넣으십시오 |
| Kilo Code의 모델 목록이 비어 있음 | 도구가 목록을 채우지 못함 | 모델 ID를 직접 입력하십시오 |

## 재시도는 어떻게 해야 합니까?

429와 `retryable=true`인 503은 1초 이상 간격의 지수 백오프로 재시도하십시오. 텍스트 요청은 서버가 이미 재시도·폴백을 수행합니다. 이미지·영상·음악 생성은 서버 자동 재시도가 없으므로 파라미터를 확인한 뒤 다시 보내십시오. [에러와 한도](errors-and-limits.md)

## 그래도 해결되지 않으면?

응답의 `X-Request-Id` 헤더와 상태 코드, `error.code`를 정리해 support@pleum.ai로 문의하십시오. API 키는 함께 보내지 마십시오.

[English](../en/troubleshooting.md)
