# Codex CLI를 PleumRouter에 연결하기

Codex CLI의 모델 공급자를 PleumRouter의 Responses API(`/v1/responses`)로 지정하면 카탈로그의 모델 ID로 Codex를 쓸 수 있습니다. Codex는 Responses API만 쓰므로 `wire_api = "responses"`가 필요합니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/codex

## 무엇이 필요합니까?

Codex CLI, `plm_` [API 키](https://router.pleum.ai/keys), 크레딧이 필요합니다. 데스크톱 앱은 [Codex Desktop](codex-desktop.md)을 보십시오.

```bash
npm i -g @openai/codex
codex --version
```

## 가장 빠른 방법은 무엇입니까?

`pleum launch codex`는 `~/.codex`를 바꾸지 않고 이번 실행에만 공급자 설정을 넘깁니다. 기존 세션과 설정이 그대로 남습니다. [CLI 설명서](cli.md)

```bash
npm i -g pleumrouter
pleum login            # sign in with the browser
pleum launch codex     # applies the PleumRouter provider for this run only
```

계속 유지하려면 `pleum wire codex`를 쓰십시오. `~/.codex/config.toml`에 `model = "gpt-6.1-sol"`, 공급자 블록, CLI가 발급한 `plm_` 키(`pleum-desktop`)를 씁니다.

## 직접 설정하려면?

사용자 홈의 `~/.codex/config.toml`에 넣으십시오. 프로젝트 안의 파일이 아닙니다.

```toml
# ~/.codex/config.toml  (Windows: C:\Users\<you>\.codex\config.toml)
model = "gpt-5.5"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # stops at /v1 — Codex appends /responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"
supports_websockets = false
```

키는 환경변수로 넘깁니다.

```bash
# macOS · Linux (add to ~/.zshrc or ~/.bashrc)
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# Windows (user-wide, then fully restart Codex)
setx PLEUM_API_KEY "plm_xxxxxxxxxxxxxxxx"
```

## 연결됐는지 어떻게 확인합니까?

프롬프트 한 번에 응답이 오면 성공입니다. 요청은 [사용량](https://router.pleum.ai/usage)에도 나타납니다.

```bash
cd your-project
codex
```

## 모델은 어떻게 고릅니까?

`model`이나 `--model`에 [카탈로그](https://router.pleum.ai/models) ID를 넣으십시오. `@openai`처럼 `@공급자`를 붙이면 그 공급자로만 보냅니다. `pleum launch codex`에 `--model`이 없으면 Codex의 모델 설정을 그대로 따릅니다. 추론 강도는 `model_reasoning_effort`(`low` `medium` `high` `xhigh`)로 정하며 모델이 지원할 때 적용됩니다. 다른 회사 모델도 연결되지만 도구 호출 품질은 모델마다 다릅니다.

```bash
pleum launch codex --model gpt-5.5
pleum launch codex --model gpt-5.5 -- --sandbox workspace-write   # arguments after -- go to Codex
```

## 지원하지 않는 기능은 무엇입니까?

| 기능 | 상태 |
|---|---|
| 스트리밍, 이미지 입력, reasoning effort | 지원(모델이 지원할 때) |
| 도구 호출 | `function` 유형만 변환하고 나머지는 건너뜁니다 |
| 내장 도구(web_search 등) | 지원하지 않습니다. MCP 서버나 셸 도구를 쓰십시오 |
| 서버 compact(`/v1/responses/compact`) | 501을 돌려줍니다. Codex의 로컬 compact를 쓰십시오 |
| WebSocket 전송 | 지원하지 않습니다. `supports_websockets = false` |

## 어떻게 되돌립니까?

`pleum launch`는 저장하는 것이 없습니다. `wire`했다면 아래 명령을 쓰고, 직접 넣었다면 `model_provider` 줄과 `[model_providers.pleum]` 블록을 지우십시오.

```bash
pleum unwire codex   # restores the model and model_provider you had before
```

## 자주 나는 오류는?

| 증상 | 해결 |
|---|---|
| 401 | `PLEUM_API_KEY`가 비었는지 확인하십시오. Windows는 `setx` 뒤에 터미널과 앱을 새로 여십시오 |
| 404 | `base_url`이 `https://apirouter.pleum.ai/v1`인지 확인하십시오 |
| model not found | `GET https://apirouter.pleum.ai/v1/models`에서 정확한 ID를 확인하십시오 |
| `Model metadata ... not found` 경고 | Codex의 내장 목록에 없는 ID라 기본값을 씁니다. 동작은 하지만 컨텍스트 길이 등이 기본값입니다 |
| 재연결이 반복됩니다 | `supports_websockets = false`를 넣으십시오 |
| 설정이 무시됩니다 | 사용자 홈의 `~/.codex/config.toml`인지 확인하십시오 |

[English](../../en/tools/codex.md)
