# pleum CLI 사용 설명서

`pleum`은 코딩 에이전트를 PleumRouter에 연결해 실행하고, 터미널에서 채팅·모델 조회·잔액 확인을 하는 공식 CLI입니다. 패키지 이름은 `pleumrouter`, 명령 이름은 `pleum`입니다.

> 공식 문서: https://router.pleum.ai/docs/cli

## 무엇이 필요합니까?

Node.js 18 이상과 PleumRouter 계정이 필요합니다. 요청 비용은 크레딧에서 차감됩니다. [결제 안내](../billing.md)

## 어떻게 설치합니까?

한 줄 설치 스크립트나 패키지 관리자 중 하나를 쓰십시오.

```bash
# one-line installer (wraps a global npm install)
curl -fsSL https://router.pleum.ai/install | sh

# or with a package manager
npm install -g pleumrouter
bun install -g pleumrouter

# run without installing
npx pleumrouter --help
```

## 가장 빨리 시작하려면?

로그인한 뒤 에이전트를 실행하십시오. 처음 실행할 때 로그인하지 않았다면 브라우저 로그인을 안내합니다.

```bash
pleum login              # sign in with the browser
pleum claude             # run Claude Code through PleumRouter
pleum run gpt-5.4-mini   # chat in the terminal
```

## 인자 없이 `pleum`만 실행하면 무엇이 나옵니까?

터미널에서는 메뉴가 열립니다. 파이프에서는 도움말만 출력합니다. 메뉴 항목은 다음과 같습니다.

- Run an agent: 지원 도구를 골라 실행합니다. 설치되지 않은 도구는 설치를 제안합니다(수동 설치만 되는 도구는 주소를 보여 줍니다).
- Agent setup: `pleum wire`와 같은 영구 설정 메뉴입니다.
- Chat with a model, Model list, Balance
- Settings: 언어, 기본 모델, 크레딧 워크스페이스, 로그인/로그아웃, CLI 업데이트, 셸 자동완성

화살표(또는 `j`/`k`)로 이동하고 Enter로 선택하며 Esc나 `q`로 나갑니다. Claude Code, Codex, Antigravity, Gemini CLI, Qwen Code, Copilot CLI는 실행 전에 공식 모델을 쓸지 직접 고를지(beta) 묻습니다.

## 로그인은 어떻게 동작합니까?

브라우저에서 승인하면 로그인 세션이 `~/.pleum/config.json`에 저장됩니다. 브라우저를 열 수 없는 환경에서는 `--device`를 쓰십시오. 웹 설정의 로그인 세션 목록에서 "Pleum CLI" 항목을 로그아웃할 수도 있습니다.

```bash
pleum login            # browser login
pleum login --device   # no browser (SSH, CI): enter the shown code at router.pleum.ai/device
pleum logout           # revoke the session and delete local tokens
```

CLI는 `PLEUM_API_KEY` 환경변수로 인증하지 않습니다. 사람이 승인할 수 없는 자동화에서는 CLI 대신 API를 직접 호출하십시오.

## 에이전트는 어떻게 실행합니까? (`launch`)

`pleum launch <도구>`는 그 실행에만 설정을 적용해 도구를 띄웁니다. 도구는 먼저 설치되어 있어야 합니다. `--model`(`-m`)로 모델을 정하고, `--` 뒤 인자는 도구에 그대로 전달합니다.

```bash
pleum launch                               # agent picker (in a pipe: list of tools and install status)
pleum claude                               # same as: pleum launch claude
pleum codex                                # same as: pleum launch codex
pleum agy                                  # same as: pleum launch agy (alias: antigravity)
pleum opencode                             # same as: pleum launch opencode
pleum launch claude --model claude-sonnet-5
pleum launch codex --model gpt-5.5 -- --sandbox workspace-write   # arguments after -- go to the tool
```

| 도구 이름 | 연결 방식 |
|---|---|
| `claude` `codex` `opencode` `gemini` `qwen` `copilot` `aider` `goose` `openhands` `omp` `hermes` `minimax` `mimo` `openclaw` `plandex` `interpreter` | 환경변수·실행 인자(이번 실행에만) |
| `pi` `crush` | 격리 홈 `~/.pleum/pi-home`, `~/.pleum/crush-home` |
| `agy` | `~/.gemini/antigravity-cli/settings.json`을 잠시 수정하고 종료 시 복구 |

별칭: `antigravity`→`agy`, `picode`→`pi`, `ohmypi`·`oh-my-pi`→`omp`, `qwencode`·`qwen-code`→`qwen`, `minimax-code`·`mcode`→`minimax`, `mimocode`·`mimo-code`→`mimo`, `open-interpreter`→`interpreter`.

처음 실행하면 CLI가 `pleum-desktop`이라는 이름의 `plm_` 키를 발급해 `~/.pleum/wire.json`에 저장합니다. `launch`와 `wire`가 이 키를 함께 씁니다.

`--model`을 주지 않으면 Claude Code, Gemini CLI, Antigravity CLI, Qwen Code, Copilot CLI, Codex는 메뉴에 저장한 모델을 쓰지 않습니다. Claude Code·Codex·Gemini CLI·Antigravity CLI는 도구의 모델 설정을 그대로 따르고, Qwen Code는 `qwen3.8-max`, Copilot CLI는 `deepseek-flash`로 시작합니다.

## 설정을 계속 유지하려면? (`wire` / `unwire`)

`pleum wire`는 사용자 설정 파일에 PleumRouter 설정을 써 둡니다. 이후에는 `claude`, `codex`를 직접 실행해도 기존 구독이나 키가 아니라 PleumRouter 크레딧이 차감됩니다. `pleum unwire`로 되돌립니다.

```bash
pleum wire                            # in a terminal: opens the "Agent setup" menu
pleum wire claude codex               # write settings for both
pleum wire opencode --model gpt-5.5   # write settings and set a model
pleum wire claude --billing-only      # route billing only, keep the agent's own default model
pleum unwire claude                   # restore one tool
pleum unwire                          # restore every wired tool
pleum unwire --revoke-key             # restore everything and revoke the key
```

터미널이 아닌 환경에서 `pleum wire`를 도구 없이 실행하면 `claude`와 `codex`를 설정합니다. `launch`의 도구는 모두 `wire`할 수 있습니다. Windows에서는 설정 파일 방식인 `claude`, `codex`, `opencode`, `aider`, `crush`, `pi`만 됩니다. 나머지는 zsh/bash가 필요하므로 `pleum launch`를 쓰십시오.

## 터미널 채팅은 어떻게 합니까? (`run`)

`pleum run`은 대화형 채팅이고, 프롬프트를 인자나 stdin으로 주면 한 번만 실행합니다. 모델 ID는 첫 번째 위치 인자(옵션이 아닌 첫 인자)로 읽습니다.

```bash
pleum run                              # no model: pick one with the arrow keys
pleum run gpt-5.4-mini                 # interactive chat
pleum run gpt-5.4-mini "Summarize in one line: what is a transformer?"
cat error.log | pleum run gpt-5.4-mini "What caused this error?"
pleum run gpt-5.5 "Describe this screenshot" --attach ./shot.png
pleum run gpt-5.5 "Plan a refactor" --reasoning-effort high --tag team-a,refactor --verbose
```

| 옵션 | 뜻 |
|---|---|
| `--verbose`, `-v` | 토큰·속도 통계 표시 |
| `--skip-cache` | 이번 요청은 응답 캐시를 건너뜁니다 |
| `--tag a,b` | 리포팅 태그(최대 10개) |
| `--attach 경로`, `-a` | 이미지 첨부 |
| `--reasoning-effort` | `minimal` `none` `low` `medium` `high` `xhigh` `max` |
| `--service-tier` | `auto` `default` `flex` `background` `priority` |
| `--reasoning-mode` | `standard` `pro` |

뒤의 세 옵션은 지원하는 모델에서만 의미가 있습니다. `pleum models <id> --info`로 확인하십시오. 허용되지 않는 값을 주면 옵션이 적용되지 않고 그 값이 프롬프트에 섞입니다.

이미지는 png, jpg, gif, webp, bmp를 받으며 한 번에 4장, 장당 5 MiB, 합계 10 MiB까지입니다. 심볼릭 링크는 거부합니다. 메시지에 경로만 적으면 업로드되지 않습니다.

## 채팅 안에서 쓰는 명령은?

| 명령 | 설명 |
|---|---|
| `/help`, `/?` | 도움말 |
| `/model [id]` | 대화를 유지한 채 모델 전환(인자 없으면 선택 화면) |
| `/system [텍스트]` | 시스템 프롬프트 설정·확인 |
| `/clear` | 대화 맥락 초기화 |
| `/models [검색어]` | 모델 목록 |
| `/save [이름]`, `/load [이름]` | 세션 저장·복원 |
| `/verbose` | 통계 켜기/끄기 |
| `/exit`, `/quit` | 종료 |

여러 줄은 `"""` 한 줄, 본문, `"""` 한 줄로 보냅니다. 이미지는 `@./shot.png`처럼 붙입니다. 생성 중 Ctrl+C는 생성만 멈추고, 대기 중에는 2초 안에 두 번 누르면 종료합니다. `↑`로 지난 입력을 불러옵니다.

## 모델은 어떻게 찾습니까?

`pleum models`는 로그인 없이 공개 목록을 보여 줍니다. 전체 설명은 [모델 안내](../models.md)를 보십시오.

```bash
pleum models                          # public list: provider, context, price per 1M tokens
pleum models claude                   # filter by id or name
pleum models gpt --json               # JSON output for scripts
pleum models claude-sonnet-5 --info   # price, per-provider latency, throughput, uptime
pleum top --period daily              # router-wide leaderboard (daily|weekly|monthly)
```

## 잔액·워크스페이스·사용량은?

로그인한 상태에서 확인합니다. 초대받은 공유 워크스페이스를 고르면 호출 비용은 그 워크스페이스 소유자 계정에 청구됩니다.

```bash
pleum balance                       # personal credit balance
pleum balance --switch              # choose the billing workspace
pleum workspace                     # show the active workspace and the candidates
pleum workspace switch personal     # or: pleum workspace switch <name|id>
pleum usage --by day --days 7       # spend report: model|provider|api_key|day|tag|user
pleum health                        # gateway and login check
```

## 그 밖의 명령은?

```bash
pleum lang ko                        # en (default) | ko | ja | zh | es
eval "$(pleum completion zsh)"       # or: eval "$(pleum completion bash)"
pleum update                         # install the latest version if there is a newer one
pleum update --force                 # reinstall even if current
pleum version
pleum help
```

`pleum upgrade`는 `pleum update`와 같은 코드를 실행합니다. 다시 설치하려면 `--force`를 붙이십시오.

## 어떤 환경변수를 읽습니까?

| 변수 | 뜻 |
|---|---|
| `PLEUM_LANG` | 표시 언어(`en` `ko` `ja` `zh` `es`). 저장한 설정보다 우선 |
| `PLEUM_BASE_URL` | 게이트웨이 루트(기본 `https://apirouter.pleum.ai`). 지정하면 로그인 페이지 주소에도 적용. 자체 환경·테스트용 |
| `PLEUM_SITE_URL` | 로그인 페이지 주소만 덮어쓰기 |
| `NO_COLOR`, `FORCE_COLOR` | 색상 끄기·강제 |

```bash
PLEUM_LANG=ko pleum help                       # display language for this run
NO_COLOR=1 pleum models                        # turn colors off
```

## CLI가 만들거나 고치는 파일은?

| 파일 | 내용 |
|---|---|
| `~/.pleum/config.json` | 로그인 토큰, 언어, 기본 모델, 워크스페이스 |
| `~/.pleum/wire.json` | 에이전트용 `plm_` 키 |
| `~/.pleum/wired-agents.json` | 무엇을 `wire`했는지와 원래 값 |
| `~/.pleum/wire-env/<도구>.env` | 셸 함수 방식 도구의 환경변수(키 포함) |
| `~/.pleum/history`, `~/.pleum/sessions/` | 채팅 입력 기록, 저장한 세션 |
| `~/.pleum/models-cache.json`, `update-cache.json` | 캐시 |
| `~/.pleum/pi-home/`, `~/.pleum/crush-home/` | `launch pi`, `launch crush`의 격리 설정 |
| `~/.pleum/agy-settings-backup.json` | `launch agy` 실행 중의 백업 |

`wire`가 고치는 파일은 다음과 같습니다. 도구의 설정 파일이 이미 있으면 처음 한 번 `<파일>.pleum.bak`로 백업합니다(`codex`의 예: `config.toml.pleum.bak`). OpenCode의 `auth.json`과 셸 설정 파일은 백업하지 않습니다.

| 도구 | 파일 |
|---|---|
| `claude` | `~/.claude/settings.json` |
| `codex` | `~/.codex/config.toml` |
| `opencode` | `~/.config/opencode/opencode.json`, `~/.local/share/opencode/auth.json` |
| `aider` | `~/.aider.conf.yml` |
| `crush` | `~/.config/crush/crush.json` |
| `pi` | `~/.pi/agent/models.json` |
| `agy` | `~/.gemini/antigravity-cli/settings.json`과 셸 설정 파일 |
| 그 밖의 도구 | `~/.zshrc`(bash 셸이면 `~/.bashrc`)의 `# pleum-wire:<도구>-start` 블록 |

`launch opencode`는 OpenCode의 `model.json` 즐겨찾기에 PleumRouter 모델을 추가하며 이 항목은 남습니다.

## 어떻게 지웁니까?

설정을 되돌리고 키를 폐기한 뒤 로그아웃하고 패키지를 지우십시오. `pleum logout`만으로는 `wire.json`의 키가 지워지지 않습니다.

```bash
pleum unwire --revoke-key
pleum logout
npm uninstall -g pleumrouter
```

`~/.pleum` 폴더와 `.pleum.bak` 파일은 필요 없으면 직접 지우십시오.

## 자주 나는 오류는?

| 메시지 | 해결 |
|---|---|
| `Login required` / `Session expired` | `pleum login`을 실행하십시오 |
| `Legacy API key login is no longer supported` | `pleum login`으로 다시 로그인하십시오 |
| `'<도구>' not found` | 출력된 설치 명령으로 도구를 먼저 설치하십시오 |
| `Model is not an active coding model` | `pleum models`에서 텍스트 채팅 모델 ID를 고르십시오 |
| `usage:read` 권한 403 | `pleum login`을 다시 실행하십시오 |
| `not valid JSON ... nothing was written` | 표시된 설정 파일의 JSON을 고치거나 지운 뒤 다시 실행하십시오 |
| `wire needs a zsh/bash shell` | Windows에서는 `pleum launch <도구>`를 쓰십시오 |

`pleum health`로 게이트웨이 연결과 로그인 상태를 먼저 확인하십시오. 더 보기: [문제 해결](../troubleshooting.md), [오류와 한도](../errors-and-limits.md)

[English](../../en/tools/cli.md)
