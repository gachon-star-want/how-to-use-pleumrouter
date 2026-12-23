# Claude Code를 PleumRouter에 연결하기

Claude Code의 `ANTHROPIC_BASE_URL`을 PleumRouter로 바꾸면 Anthropic Messages 형식(`/v1/messages`) 그대로 PleumRouter를 거쳐 모델을 호출합니다. 별도 프록시는 필요 없고 비용은 PleumRouter 크레딧에서 차감됩니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/claude-code

## 무엇이 필요합니까?

Claude Code, `plm_`로 시작하는 [API 키](https://router.pleum.ai/keys), 크레딧이 필요합니다. 데스크톱 앱은 [Claude Desktop](claude-desktop.md)을 보십시오.

```bash
# macOS · Linux · WSL
curl -fsSL https://claude.ai/install.sh | bash

# Windows PowerShell
irm https://claude.ai/install.ps1 | iex

# or with npm (needs Node.js)
npm install -g @anthropic-ai/claude-code

claude --version
```

## 가장 빠른 방법은 무엇입니까?

pleum CLI를 쓰면 설정 파일을 건드리지 않고 이번 실행에만 연결합니다. 키는 CLI가 발급합니다. 자세한 내용은 [CLI 설명서](cli.md)를 보십시오.

```bash
npm i -g pleumrouter
pleum login            # sign in with the browser
pleum launch claude    # runs Claude Code pointed at PleumRouter
```

계속 유지하려면 `pleum wire claude`를 쓰십시오. `~/.claude/settings.json`에 주소, 키, `API_TIMEOUT_MS`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`을 병합하고 `ANTHROPIC_API_KEY` 항목은 지웁니다. 모델을 주지 않고 실행하면 파일의 `model` 값도 지우며 `pleum unwire claude`가 원래 값으로 되돌립니다.

## 직접 설정하려면?

셸 프로필(`~/.zshrc`, `~/.bashrc`)이나 `~/.claude/settings.json` 중 하나에만 넣으십시오. `.env` 파일은 읽지 않습니다. 같은 변수가 양쪽에 있으면 `settings.json`이 우선합니다.

셸 프로필(저장한 뒤 새 터미널을 여십시오):

```bash
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# ANTHROPIC_BASE_URL is the origin WITHOUT /v1 — Claude Code appends /v1/messages itself.
export ANTHROPIC_BASE_URL="https://apirouter.pleum.ai"
export ANTHROPIC_AUTH_TOKEN="$PLEUM_API_KEY"
export ANTHROPIC_API_KEY=""   # must be explicitly empty
```

`~/.claude/settings.json`(모든 프로젝트에 적용):

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://apirouter.pleum.ai",
    "ANTHROPIC_AUTH_TOKEN": "plm_xxxxxxxxxxxxxxxx",
    "ANTHROPIC_API_KEY": "",
    "API_TIMEOUT_MS": "3000000"
  }
}
```

예전에 Claude 계정으로 로그인한 적이 있다면 Claude Code에서 `/logout`을 한 번 실행하고 다시 시작하십시오.

## 연결됐는지 어떻게 확인합니까?

`/status`에 아래 두 줄이 보이면 연결된 것입니다. `Login method`에 Claude 계정이 보이면 환경변수가 적용되지 않은 것입니다. 요청 내역은 [사용량](https://router.pleum.ai/usage)에도 나타납니다.

```text
cd your-project
claude

> /status
Auth token: ANTHROPIC_AUTH_TOKEN
Anthropic base URL: https://apirouter.pleum.ai
```

## 모델은 어떻게 고릅니까?

정하지 않으면 Claude Code의 기본 Claude 모델 ID를 그대로 씁니다. 바꾸려면 `--model`이나 슬롯 변수에 [카탈로그](https://router.pleum.ai/models) ID를 넣으십시오.

```bash
# one run, one model
pleum launch claude --model claude-sonnet-5

# Optional slot variables (catalog IDs from router.pleum.ai/models)
export ANTHROPIC_DEFAULT_OPUS_MODEL="claude-opus-5-5"
export ANTHROPIC_DEFAULT_SONNET_MODEL="claude-sonnet-5[1m]"   # [1m] = 1M context
export ANTHROPIC_DEFAULT_HAIKU_MODEL="claude-haiku-4-5"
export ANTHROPIC_DEFAULT_FABLE_MODEL="claude-fable-5-1"
export CLAUDE_CODE_SUBAGENT_MODEL="claude-sonnet-5"
```

- ID 끝에 `-latest`를 붙이면 그 계열의 최신 릴리스로 연결합니다.
- `@anthropic`처럼 `@공급자`를 붙이면 그 공급자로만 보내며 자동 폴백이 꺼집니다. [라우팅](../routing.md)
- 1M 컨텍스트 모델은 `[1m]`을 붙이지 않으면 Claude Code가 200K로 가정합니다.
- `pleum launch claude --model`은 주 대화 모델을 바꾸고 일반 서브에이전트는 Sonnet 슬롯으로 실행합니다.
- `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1`을 켜면 `/model`에 카탈로그 전체가 추가됩니다.
- Claude가 아닌 모델도 연결되지만 도구 호출 품질은 모델마다 다릅니다.

## 지원하지 않거나 부분 지원하는 기능은?

- 확장 사고: 수행되고 청구되지만 내용은 표시되지 않습니다.
- `/v1/messages/count_tokens`: 추정치를 돌려줍니다.
- Fast mode(`/fast`): `claude-opus-5-5@anthropic`으로 고정했을 때만 요청할 수 있고 더 높은 요금으로 정산됩니다. [가격](https://router.pleum.ai/docs/pricing)
- Remote Control, 음성 입력: 게이트웨이 연결에서는 꺼집니다.

GitHub Actions에서 쓰는 방법은 [GitHub Actions](github-actions.md)를 보십시오.

## 어떻게 되돌립니까?

`pleum launch`는 되돌릴 것이 없습니다. 나머지는 아래처럼 하고, 직접 넣은 줄은 셸 프로필이나 `settings.json`에서 지우십시오.

```bash
pleum unwire claude                        # if you used pleum wire
unset ANTHROPIC_BASE_URL ANTHROPIC_AUTH_TOKEN ANTHROPIC_API_KEY   # if you exported them
```

## 자주 나는 오류는?

| 증상 | 해결 |
|---|---|
| 로그인 화면이 뜹니다 | `ANTHROPIC_AUTH_TOKEN`을 셸이나 `~/.claude/settings.json`의 `env`에 두십시오. 프로젝트의 `.claude/settings.json`은 첫 실행 마법사 뒤에만 적용됩니다 |
| 인증 충돌 경고 | `/logout` 후 다시 시작하십시오. 셸의 예전 `ANTHROPIC_API_KEY`는 빈 값으로 덮어쓰십시오 |
| 404 `/v1/v1/messages` | `ANTHROPIC_BASE_URL`에서 `/v1`을 빼십시오 |
| 401 | `/status`의 `Auth token`을 확인하고, 셸 프로필에서 키를 정의하는 줄이 쓰는 줄보다 앞에 있는지 보십시오 |
| model not found | 슬롯 변수에 카탈로그 ID를 정확히 넣으십시오 |
| 긴 작업이 끊깁니다 | `API_TIMEOUT_MS`를 `3000000`으로 두십시오 |
| 설정이 반영되지 않습니다 | Claude Code와 터미널을 모두 닫고 새로 여십시오 |

[English](../../en/tools/claude-code.md)
