# Codex Desktop을 PleumRouter에 연결하기

Codex 데스크톱 앱은 CLI와 같은 `~/.codex/config.toml`을 읽으므로, 이 파일에 PleumRouter 공급자를 넣으면 연결됩니다. 앱은 셸에서 `export`한 환경변수를 읽지 못하므로 키를 파일 안에 넣습니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/codex-desktop

## 무엇이 필요합니까?

[Codex 앱](https://developers.openai.com/codex/app), `plm_` [API 키](https://router.pleum.ai/keys), 크레딧이 필요합니다. ChatGPT 데스크톱 안의 Codex도 같은 설정 파일을 씁니다.

## 가장 빠른 방법은 무엇입니까?

`pleum wire codex` 한 번이면 CLI용 키(`pleum-desktop`)를 만들거나 다시 써서 파일에 넣습니다. 실행한 뒤 앱을 **완전히** 종료했다가 다시 여십시오. [CLI 설명서](cli.md)

```bash
npm i -g pleumrouter
pleum login
pleum wire codex       # creates or reuses the CLI's plm_ key and edits ~/.codex/config.toml
```

처음 실행할 때 원본을 `config.toml.pleum.bak`로 백업합니다. 연결한 동안에는 `model`(`gpt-6.1-sol`)과 `model_provider`가 PleumRouter 값이 됩니다.

## 직접 설정하려면?

아래 내용을 사용자 홈의 파일에 넣고 키만 바꾸십시오. 프로젝트 안의 `.codex/config.toml`이 아닙니다.

```toml
# macOS · Linux: ~/.codex/config.toml
# Windows:       C:\Users\<you>\.codex\config.toml
model = "gpt-5.5"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"
wire_api = "responses"
supports_websockets = false

[model_providers.pleum.http_headers]
Authorization = "Bearer plm_xxxxxxxxxxxxxxxx"
```

키를 파일에 두고 싶지 않으면 `http_headers` 블록 대신 provider 블록에 `env_key = "PLEUM_API_KEY"`를 쓰고, 앱이 볼 수 있는 곳에 변수를 등록하십시오.

```bash
# only if you use env_key = "PLEUM_API_KEY" instead of http_headers
launchctl setenv PLEUM_API_KEY plm_xxxxxxxxxxxxxxxx   # macOS (lost on reboot)
setx PLEUM_API_KEY plm_xxxxxxxxxxxxxxxx               # Windows
```

## 연결됐는지 어떻게 확인합니까?

앱을 완전히 종료했다가 열고 프롬프트를 한 번 보내십시오. 응답이 오고 [사용량](https://router.pleum.ai/usage)에 요청이 보이면 성공입니다.

## 모델은 어떻게 고릅니까?

`model`에 [카탈로그](https://router.pleum.ai/models) ID를 넣고 앱을 다시 여십시오. 다른 회사 모델도 연결되지만 도구 호출 품질은 모델마다 다릅니다.

## 지원 범위는 어떻습니까?

[Codex CLI](codex.md)와 같습니다. 함수 도구만 변환하고, 내장 도구(web_search 등)와 WebSocket 전송은 지원하지 않으며, 서버 compact는 501을 돌려줍니다.

## 어떻게 되돌립니까?

`wire`했다면 아래 명령을 쓰고 앱을 다시 여십시오. 직접 편집했다면 넣은 줄을 지우고 파일의 키를 함께 지우십시오.

```bash
pleum unwire codex   # restores the model and model_provider you had before
```

## 자주 나는 오류는?

| 증상 | 해결 |
|---|---|
| 401 | 앱은 셸의 `export`를 읽지 못합니다. `http_headers`를 쓰거나 위처럼 변수를 등록하고 앱을 다시 여십시오 |
| 반영되지 않습니다 | 앱을 완전히 종료했는지(Dock, 트레이), 사용자 홈의 파일인지 확인하십시오 |
| 404 | `base_url`이 `https://apirouter.pleum.ai/v1`인지 확인하십시오 |
| model not found | `GET https://apirouter.pleum.ai/v1/models`로 ID를 확인하십시오 |
| 연결이 반복해서 끊깁니다 | `supports_websockets = false`가 있는지 확인하십시오 |
| `Model metadata ... not found` 경고 | 내장 목록에 없는 ID라 기본값을 씁니다. 동작에는 지장이 없지만 컨텍스트 길이 등이 기본값입니다 |

[English](../../en/tools/codex-desktop.md)
