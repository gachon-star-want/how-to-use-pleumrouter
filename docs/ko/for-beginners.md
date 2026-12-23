# 터미널이 처음인 분을 위한 Claude Code·Codex 연결

터미널을 한 번도 써 본 적이 없어도 `pleum` CLI로 Claude Code 또는 Codex를 PleumRouter에 연결할 수 있게 안내합니다. 설정 파일은 직접 고치지 않습니다.

> 공식 문서: https://router.pleum.ai/docs/cli · https://router.pleum.ai/docs/cookbook/claude-code · https://router.pleum.ai/docs/cookbook/codex

## 무엇이 필요합니까?

- PleumRouter 계정과 크레딧: [시작하기](getting-started.md)의 가입 단계를 먼저 끝내십시오.
- 컴퓨터 (macOS, Windows, Linux)
- Node.js 18 이상
- Claude Code 또는 Codex 중 하나

API 키는 미리 만들지 않아도 됩니다. CLI가 처음 실행할 때 로그인한 계정으로 코딩 에이전트용 키를 발급합니다. 사용한 만큼 PleumRouter 크레딧이 차감되며, Claude나 ChatGPT 구독과는 별개입니다.

## 터미널은 어떻게 엽니까?

터미널은 글자로 명령을 입력하는 창입니다.

- **macOS**: `Command + Space`를 누르고 `터미널`(Terminal)을 입력한 뒤 Enter를 누릅니다.
- **Windows**: 시작 버튼을 누르고 `PowerShell`을 입력해 실행합니다.
- **Linux**: 앱 목록에서 `Terminal`을 실행합니다.

아래의 회색 상자 내용은 한 줄씩 붙여넣고 Enter를 누르면 됩니다. `#`으로 시작하는 줄은 설명이므로 입력하지 않아도 됩니다.

## 1단계: Node.js가 있는지 확인하려면?

```bash
node --version
npm --version
```

버전 번호가 나오고 Node.js가 18 이상이면 다음 단계로 갑니다. `command not found` 같은 문구가 나오면 https://nodejs.org 에서 설치한 뒤 터미널을 닫고 다시 여십시오.

## 2단계: 코딩 에이전트를 설치하려면?

둘 중 쓰고 싶은 것만 설치합니다.

Claude Code:

```bash
# macOS / Linux / WSL
curl -fsSL https://claude.ai/install.sh | bash
```

```powershell
# Windows PowerShell
irm https://claude.ai/install.ps1 | iex
```

Codex:

```bash
npm install -g @openai/codex
```

## 3단계: pleum CLI를 설치하고 로그인하려면?

```bash
npm install -g pleumrouter
pleum login
```

`pleum login`을 실행하면 브라우저가 열립니다. PleumRouter에 로그인하고 `승인하고 연결`을 누른 뒤 터미널로 돌아오십시오. 브라우저를 열 수 없는 서버에서는 `pleum login --device`를 사용합니다. 화면 언어를 한국어로 바꾸려면 `pleum lang ko`를 실행합니다.

## 4단계: 실행하려면?

에이전트는 현재 폴더의 파일을 읽고 고칠 수 있습니다. 처음에는 빈 폴더를 만들어 연습하십시오. 마지막 두 줄 중 설치한 것 하나만 실행합니다.

```bash
mkdir my-first-project
cd my-first-project

pleum claude    # Claude Code
pleum codex     # Codex
```

실행되면 평소 말로 요청하면 됩니다. 예: `hello.py 파일을 만들고 실행해 줘`. 에이전트가 파일 수정이나 명령 실행의 허락을 구하면 내용을 읽고 결정하십시오. 끝낼 때는 `/exit`를 입력합니다.

`pleum`만 입력하면 화살표 키로 고르는 메뉴가 나옵니다. 에이전트를 고른 다음 `Anthropic 공식 모델로 진행`(Codex는 `OpenAI 공식 모델로 진행`) 또는 `모델 내가 custom하기(beta)`를 고릅니다. 처음에는 공식 모델을 권장합니다.

## 잘 연결됐는지 어떻게 확인합니까?

- Claude Code 안에서 `/status`를 입력해 주소가 `https://apirouter.pleum.ai`인지 확인합니다.
- 한 번 요청한 뒤 [활동](https://router.pleum.ai/usage) 화면에 사용량이 보이는지 확인합니다.
- 터미널에서 `pleum balance`로 잔액을 봅니다.

## 막히면 어떻게 합니까?

| 증상 | 해결 |
|---|---|
| `pleum: command not found` | 터미널을 새로 여십시오. 그래도 같으면 npm 전역 설치 경로가 PATH에 있는지 확인하십시오 |
| Claude Code에서 인증 충돌 경고가 뜹니다 | Claude Code 안에서 `/logout`을 한 번 실행하고 다시 시작하십시오 |
| 401 오류 | `pleum login`을 다시 실행한 뒤 `pleum claude` 또는 `pleum codex`를 다시 시작하십시오 |
| 402 오류 | [결제 페이지](https://router.pleum.ai/billing)에서 잔액을 확인하거나 키의 한도를 확인하십시오 |

더 많은 사례는 [문제 해결](troubleshooting.md)에 있습니다. 도구별 설정은 [pleum CLI](tools/cli.md), [Claude Code](tools/claude-code.md), [Codex](tools/codex.md)를 보십시오.

## 비용이 걱정되면 어떻게 합니까?

코딩 에이전트는 작업 하나에 모델을 여러 번 호출합니다. [API 키 페이지](https://router.pleum.ai/keys)에서 CLI가 쓰는 키에 일·주·월 한도를 설정하십시오. [비용 관리](cost-control.md)를 참고하십시오.

[English](../en/for-beginners.md)
