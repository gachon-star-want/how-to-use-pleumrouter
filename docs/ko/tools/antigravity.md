# Antigravity CLI(agy)를 PleumRouter에 연결하기

터미널 도구 Antigravity CLI(`agy`)를 Gemini API 모드로 두고 `GOOGLE_GEMINI_BASE_URL`을 PleumRouter로 지정하면 연결됩니다. 데스크톱 IDE에 대한 안내가 아닙니다. Gemini 모델을 씁니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/antigravity

## 무엇이 필요합니까?

`agy`, `plm_` [API 키](https://router.pleum.ai/keys), 크레딧이 필요합니다. Google의 Gemini CLI는 [별도 문서](gemini-cli.md)를 보십시오.

```bash
# macOS · Linux (then open a new terminal)
curl -fsSL https://antigravity.google/cli/install.sh | bash

# Windows PowerShell
irm https://antigravity.google/cli/install.ps1 | iex

agy --version
```

## 가장 빠른 방법은 무엇입니까?

`pleum launch agy`는 `~/.gemini/antigravity-cli/settings.json`에 `modelProvider`(`--model`을 주면 `model`도)를 병합하고, 주소와 키는 이번 실행에만 붙입니다. 종료하면 원래 값으로 되돌리며, 비정상 종료로 남은 변경은 다음 `pleum` 실행 때 복구합니다. [CLI 설명서](cli.md)

```bash
npm i -g pleumrouter
pleum login          # sign in with the browser
pleum launch agy     # edits settings.json while agy runs, restores it on exit
pleum launch agy --model gemini-3.8-flash
```

계속 유지하려면 `pleum wire agy`를 쓰십시오(zsh/bash 필요).

## 직접 설정하려면?

**환경변수에 키만 넣으면 무시됩니다.** `settings.json`에 `"modelProvider": "gemini"`가 있어야 합니다.

macOS·Linux:

```bash
# settings.json: create it if missing; if it already exists, add only "modelProvider": "gemini" and keep the rest
mkdir -p ~/.gemini/antigravity-cli
[ -f ~/.gemini/antigravity-cli/settings.json ] || echo '{ "modelProvider": "gemini" }' > ~/.gemini/antigravity-cli/settings.json

export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# GOOGLE_GEMINI_BASE_URL is the origin WITHOUT /v1beta — agy appends /v1beta itself.
export GEMINI_API_KEY="$PLEUM_API_KEY"
export GOOGLE_GEMINI_BASE_URL="https://apirouter.pleum.ai"
agy --model gemini-3.8-flash --effort low
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\antigravity-cli" | Out-Null
# settings.json: create it if missing; if it already exists, add only "modelProvider": "gemini" and keep the rest
$settings = "$HOME\.gemini\antigravity-cli\settings.json"
if (-not (Test-Path $settings)) { Set-Content -Path $settings -Value '{ "modelProvider": "gemini" }' }

$env:PLEUM_API_KEY = "plm_xxxxxxxxxxxxxxxx"
$env:GEMINI_API_KEY = $env:PLEUM_API_KEY
$env:GOOGLE_GEMINI_BASE_URL = "https://apirouter.pleum.ai"
agy --model gemini-3.8-flash --effort low
```

`export`와 `$env:`는 그 터미널에서만 유지됩니다.

## 연결됐는지 어떻게 확인합니까?

프롬프트 한 번에 응답이 오면 성공입니다.

```bash
cd your-project
agy
```

## 모델은 어떻게 고릅니까?

`agy models`에 나오는 Gemini 모델을 쓰십시오. `pleum launch agy --model`은 검증을 마친 Gemini 모델만 받습니다. 현재 CLI의 목록은 `gemini-4-argon`, `gemini-3.8-flash`, `gemini-3.7-flash`, `gemini-3.6-flash`, `gemini-3.1-pro-preview`이며 설치한 `agy` 버전도 해당 모델을 알아야 합니다. 그 밖의 모델은 오류로 거절합니다. `--effort` 값은 `agy --help`에서 확인하십시오.

## 지원 범위는?

스트리밍과 function calling은 지원합니다. `:countTokens`는 추정치를 돌려줍니다.

## 어떻게 되돌립니까?

`launch`는 스스로 되돌립니다. 나머지는 아래 명령을 쓰고, 직접 설정했다면 `settings.json`에서 `modelProvider`를 지우십시오.

```bash
pleum unwire agy     # if you used pleum wire
unset GEMINI_API_KEY GOOGLE_GEMINI_BASE_URL   # if you exported them
```

## 자주 나는 오류는?

| 증상 | 해결 |
|---|---|
| 키를 무시하고 Google 로그인으로 갑니다 | `settings.json`에 `modelProvider`를 넣으십시오 |
| `modelProvider is set to … environment variable is not set` | 같은 터미널에서 `GEMINI_API_KEY`를 `export`하거나 `settings.json`의 `modelProvider`를 지우십시오 |
| 404 | 주소에서 `/v1beta`, `/v1`을 빼십시오 |
| 401 | `GEMINI_API_KEY`가 `plm_` 키인지 확인하십시오 |
| `not recognized as a known model` | `agy models`의 ID를 쓰십시오 |
| `Antigravity does not support this model through its Gemini API mode` | 위의 검증된 Gemini 모델을 고르십시오 |
| 새 터미널에서 안 됩니다 | 변수를 다시 `export`하거나 `pleum launch agy`를 쓰십시오 |

[English](../../en/tools/antigravity.md)
