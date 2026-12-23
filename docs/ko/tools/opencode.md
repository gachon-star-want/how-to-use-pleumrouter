# OpenCode를 PleumRouter에 연결하기

OpenCode에 PleumRouter를 OpenAI 호환 커스텀 공급자로 추가하면 카탈로그의 모델을 골라 쓸 수 있습니다. 수동 설정은 Chat Completions(`/v1/chat/completions`)를 씁니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/opencode

## 무엇이 필요합니까?

OpenCode, `plm_` [API 키](https://router.pleum.ai/keys), 크레딧이 필요합니다.

```bash
curl -fsSL https://opencode.ai/install | bash   # macOS · Linux
# or: npm install -g opencode-ai
opencode --version
```

## 가장 빠른 방법은 무엇입니까?

`pleum launch opencode`는 내 `opencode.json`을 건드리지 않고 이번 실행에만 공급자를 넣습니다. [CLI 설명서](cli.md)

```bash
npm i -g pleumrouter
pleum login              # sign in with the browser
pleum launch opencode    # temporary provider config for this run only
pleum launch opencode --model gpt-5.5
```

이 방식은 직접 설정과 다음이 다릅니다.

- 이번 실행에서는 `openai` 공급자 ID를 PleumRouter로 덮어쓰고 그 공급자만 켭니다(Responses API 사용). 모델은 `openai/<ID>`로 보입니다.
- 기본 시작 모델은 `deepseek-flash`입니다. `pleum` 메뉴의 Settings에서 OpenCode 기본 모델을 저장했다면 그 모델로 시작합니다.
- 추천 모델이 OpenCode 즐겨찾기(`model.json`)에 추가되어 남습니다.

계속 유지하려면 `pleum wire opencode --model gpt-5.5`를 쓰거나, 인자 없이 `pleum wire`를 실행해 Agent setup 메뉴에서 등록할 모델 목록을 고르십시오. `~/.config/opencode/opencode.json`과 `~/.local/share/opencode/auth.json`에 씁니다.

## 직접 설정하려면?

`opencode.json`의 provider 블록에 적습니다. 프로젝트 하나에만 쓰려면 `./opencode.json`, 전체에 쓰려면 `~/.config/opencode/opencode.json`입니다.

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "pleum/gpt-5.5",
  "provider": {
    "pleum": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "PleumRouter",
      "options": {
        "baseURL": "https://apirouter.pleum.ai/v1",
        "apiKey": "{env:PLEUM_API_KEY}"
      },
      "models": {
        "gpt-5.5": {},
        "claude-sonnet-5": {},
        "gemini-3.8-flash": {}
      }
    }
  }
}
```

키를 셸에 `export`하십시오.

```bash
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"
```

환경변수 대신 OpenCode에서 `/connect` → Other → 공급자 ID `pleum` → 키를 입력해도 됩니다. 이때는 위 블록에서 `apiKey`를 빼십시오. `/connect`는 키만 저장합니다.

## 연결됐는지 어떻게 확인합니까?

`/models`에서 PleumRouter 모델을 고르고 프롬프트를 보내 응답이 오면 성공입니다.

```bash
cd your-project
opencode

# inside OpenCode, pick a PleumRouter model
/models
```

## 모델은 어떻게 고릅니까?

직접 설정에서는 `models`에 적은 ID만 목록에 나타납니다. [카탈로그](https://router.pleum.ai/models)의 ID를 추가하십시오. 최상위 `model`에 `pleum/<ID>`를 적으면 그 모델로 시작합니다. OpenCode 2는 `opencode --model`을 받지 않고 `opencode run --model pleum/<ID>`는 받습니다. 모델별 `limit.context`, `limit.output`을 적으면 대화 압축 시점이 정확해집니다. 데스크톱 앱과 IDE 확장도 같은 파일을 읽습니다.

## 어떻게 되돌립니까?

`launch`는 설정 파일을 남기지 않습니다(즐겨찾기 제외). `wire`했다면 아래 명령을 쓰고, 직접 넣었다면 `provider.pleum`과 `model` 값을 지우십시오. `/connect`로 저장한 키는 `auth.json`의 `pleum` 항목입니다.

```bash
pleum unwire opencode   # if you used pleum wire
```

## 자주 나는 오류는?

| 증상 | 해결 |
|---|---|
| 401 | `echo $PLEUM_API_KEY`를 확인하십시오. `/connect`로 저장했다면 `opencode auth list`를 확인하십시오 |
| 404 | `baseURL`은 `/v1`까지이며 `/chat/completions`를 붙이지 않습니다 |
| 모델이 목록에 없습니다 | `models`에 ID를 적었는지, 공급자 ID가 `pleum`으로 같은지 확인하고 OpenCode를 다시 시작하십시오 |
| model not found | `GET https://apirouter.pleum.ai/v1/models`로 ID를 확인하십시오 |
| `Model is not an active coding model` | `pleum launch opencode --model`에는 `pleum models`의 텍스트 채팅 모델 ID를 주십시오 |

[English](../../en/tools/opencode.md)
