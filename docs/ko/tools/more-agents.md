# 그 밖의 코딩 에이전트

MiniMax Code, MiMo Code, OpenClaw, Plandex, Open Interpreter, SWE-agent, bolt.diy를 PleumRouter에 연결하는 설정 모음입니다. 모두 base URL `https://apirouter.pleum.ai/v1`과 `plm_` 키를 사용합니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/minimax · https://router.pleum.ai/docs/cookbook/mimo · https://router.pleum.ai/docs/cookbook/openclaw · https://router.pleum.ai/docs/cookbook/plandex · https://router.pleum.ai/docs/cookbook/open-interpreter · https://router.pleum.ai/docs/cookbook/swe-agent · https://router.pleum.ai/docs/cookbook/bolt-diy

## 무엇이 필요합니까?

[API 키](https://router.pleum.ai/keys) 메뉴에서 만든 `plm_` 키와 크레딧 잔액, 그리고 사용할 에이전트가 필요합니다. 아래 코드의 `plm_xxxxxxxxxxxxxxxx`는 자리표시자이므로 실제 키로 바꾸십시오.

모델 ID는 [모델 목록](https://router.pleum.ai/models)에서 고릅니다. `pleum launch`를 쓰려면 [pleum CLI](cli.md) 설치와 로그인이 먼저 필요합니다.

## MiniMax Code(`mcode`)는 어떻게 연결합니까?

환경변수를 설정하고 실행합니다.

```bash
npm install -g @minimax-ai/code@latest

export OPENAI_BASE_URL=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_MODEL=gpt-5.5

mcode

# Or via pleum CLI:
pleum launch minimax --model gpt-5.5

# Or via mcode interactive configuration:
#   mcode provider add --type openai --url https://apirouter.pleum.ai/v1
```

## MiMo Code는 어떻게 연결합니까?

환경변수나 설정 파일을 사용합니다.

```bash
npm install -g @mimo-ai/cli

export OPENAI_BASE_URL=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_MODEL=gpt-5.5

mimo

# Or via pleum CLI:
pleum launch mimo --model gpt-5.5

# Or in ~/.mimocode/mimocode.jsonc:
#   "baseURL": "https://apirouter.pleum.ai/v1",
#   "apiKey": "plm_xxxxxxxxxxxxxxxx"
```

## OpenClaw는 어떻게 연결합니까?

환경변수를 설정하거나 OpenClaw 안에서 `/auth`를 사용합니다.

```bash
npm install -g openclaw@latest

export OPENAI_BASE_URL=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_MODEL=gpt-5.5

openclaw

# Or via pleum CLI:
pleum launch openclaw --model gpt-5.5

# Or in openclaw prompt:
#   /auth -> Select OpenAI Compatible -> Enter Base URL and API Key
```

## Plandex는 어떻게 연결합니까?

Plandex는 직접 호스팅한 서버에서만 OpenAI 호환 주소를 사용자 정의 제공자로 쓸 수 있습니다. 설치 후 사용자 정의 모델 파일을 엽니다.

```bash
curl -sL https://plandex.ai/install.sh | bash

export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
plandex models custom
```

아래 항목을 `providers` 배열에 추가합니다.

```json
{
  "providers": [
    {
      "name": "pleum",
      "baseUrl": "https://apirouter.pleum.ai/v1",
      "apiKeyEnvVar": "PLEUM_API_KEY"
    }
  ]
}
```

모델 정의의 `providers`에는 `provider`를 `custom`, `customProvider`를 `pleum`, `modelName`을 모델 ID로 적습니다. 나머지 형식은 Plandex 공식 문서의 custom models를 따르십시오.

## Open Interpreter는 어떻게 연결합니까?

환경변수를 설정하고 `openai/` 접두사를 붙인 모델로 실행합니다.

```bash
pip install open-interpreter

export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

interpreter --model openai/gpt-5.5

# Or via pleum CLI:
pleum launch interpreter --model gpt-5.5
```

## SWE-agent는 어떻게 연결합니까?

아래 YAML을 `config/pleum.yaml`로 저장합니다. `$PLEUM_API_KEY`는 환경변수를 가리킵니다. 저장소 루트의 `.env` 파일에 키를 적어도 됩니다.

```yaml
# config/pleum.yaml
agent:
  model:
    name: openai/gpt-5.5
    api_base: https://apirouter.pleum.ai/v1
    api_key: $PLEUM_API_KEY
```

기본 설정을 먼저, 이 파일을 뒤에 넘겨 실행합니다.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
sweagent run --config config/default.yaml --config config/pleum.yaml
```

## bolt.diy는 어떻게 연결합니까?

`.env.local`에 아래 두 값을 넣거나 설정 화면의 OpenAI-like 제공자에 등록합니다.

```bash
# .env.local in bolt.diy
OPENAI_LIKE_API_BASE_URL=https://apirouter.pleum.ai/v1
OPENAI_LIKE_API_KEY=plm_xxxxxxxxxxxxxxxx
```

## 연결됐는지 어떻게 확인합니까?

각 에이전트에서 짧은 질문을 보내 응답이 오면 연결된 것입니다. 요청 비용은 [대시보드](https://router.pleum.ai/dashboard)의 사용 내역에서 확인합니다. 응답 헤더를 볼 수 있으면(curl은 `-i` 옵션) `X-Request-Id` 값으로 `GET /v1/generation?id=…`를 API 키와 함께 호출해 조회할 수도 있습니다. 도구와 키를 나눠서 점검하려면 먼저 아래 명령을 실행하십시오.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

## 자주 나는 오류는 무엇입니까?

| 증상 | 조치 |
|---|---|
| `401 Unauthorized` | 키가 틀렸거나 비활성입니다. `plm_` 키를 다시 복사하십시오. 다른 서비스의 키가 아닌지 확인하십시오. |
| `402 Payment Required` | 크레딧이 부족하거나 키의 일·주·월 예산 또는 월 토큰 한도를 다 썼습니다. 충전하거나 키의 한도를 확인하십시오. |
| `404 Not Found` | base URL 경로가 틀렸습니다. OpenAI 호환 주소는 `/v1`까지입니다. `/chat/completions`를 직접 붙이지 마십시오. |
| `429 Too Many Requests` | 키의 분당 요청 한도, 계정의 동시 요청 한도, 모델 공급자 한도 중 하나를 넘었습니다. `Retry-After` 헤더가 있으면 그만큼 기다리고, 병렬 실행 수를 줄이십시오. |
| `400` (지원하지 않는 모델) | 모델 ID가 틀렸거나 키의 허용 모델 목록에 없습니다. [모델 목록](https://router.pleum.ai/models)이나 `GET /v1/models`의 ID를 그대로 쓰십시오. |

자세한 내용은 [오류와 한도](../errors-and-limits.md)를 보십시오.

[English](../../en/tools/more-agents.md)
