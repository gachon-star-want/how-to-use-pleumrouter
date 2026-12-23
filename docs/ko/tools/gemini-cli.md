# Gemini CLI를 PleumRouter에 연결하기

Gemini CLI의 `GOOGLE_GEMINI_BASE_URL`을 PleumRouter 루트로 바꾸고 `plm_` 키를 넣으면 Google 네이티브 형식(`generateContent`, `/v1beta`)으로 PleumRouter를 거쳐 호출합니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/gemini

## 무엇이 필요합니까?

Gemini CLI, `plm_` [API 키](https://router.pleum.ai/keys), 크레딧이 필요합니다. `agy`를 쓴다면 [Antigravity CLI](antigravity.md)를 보십시오.

```bash
npm install -g @google/gemini-cli
gemini --version
```

## 가장 빠른 방법은 무엇입니까?

`pleum launch gemini`가 이번 실행에만 주소와 키를 넣습니다. `--model`을 빼면 Gemini CLI의 모델 설정을 따릅니다. [CLI 설명서](cli.md)

```bash
npm i -g pleumrouter
pleum login            # sign in with the browser
pleum launch gemini --model gemini-3.8-flash
```

계속 유지하려면 `pleum wire gemini`를 쓰십시오(zsh/bash 필요). 셸 설정 파일에 `gemini` 함수를 추가하고 환경변수를 `~/.pleum/wire-env/gemini.env`에 둡니다.

## 직접 설정하려면?

주소는 `/v1beta` 없는 루트이며, 같은 키를 `GEMINI_API_KEY`와 `GOOGLE_API_KEY`에 넣습니다.

```bash
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# GOOGLE_GEMINI_BASE_URL is the ROOT (no /v1beta) — Gemini CLI appends /v1beta itself.
export GOOGLE_GEMINI_BASE_URL="https://apirouter.pleum.ai"
export GEMINI_API_KEY="$PLEUM_API_KEY"
export GOOGLE_API_KEY="$PLEUM_API_KEY"

gemini
```

## 연결됐는지 어떻게 확인합니까?

한 번 질문해 응답이 오면 성공입니다. CLI가 실패하면 같은 API를 직접 호출해 보십시오.

```bash
# Same API format Gemini CLI uses. A normal reply means the key and credits work.
curl "https://apirouter.pleum.ai/v1beta/models/gemini-3.8-flash:generateContent" \
  -H "x-goog-api-key: $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contents":[{"parts":[{"text":"hi"}]}]}'
```

## 모델은 어떻게 고릅니까?

실행할 때 `--model`을 주거나 세션 안에서 아래처럼 바꾸십시오. ID는 [카탈로그](https://router.pleum.ai/models)에서 확인합니다.

```text
/model google/gemini-3.8-flash
```

## 어떻게 되돌립니까?

`launch`는 남기는 것이 없습니다. 나머지는 아래처럼 하고 셸 프로필에 넣은 줄은 지우십시오.

```bash
pleum unwire gemini    # if you used pleum wire
unset GOOGLE_GEMINI_BASE_URL GEMINI_API_KEY GOOGLE_API_KEY   # if you exported them
```

## 자주 나는 오류는?

| 증상 | 해결 |
|---|---|
| 401 | 키가 `plm_`로 시작하는지, 같은 터미널에서 `export`했는지 확인하십시오 |
| 404 | `GOOGLE_GEMINI_BASE_URL` 끝에 `/v1beta`나 `/v1`이 붙었는지 확인하십시오 |
| model not found | `GET https://apirouter.pleum.ai/v1/models`로 ID를 확인하십시오 |
| 402 | 크레딧과 키 예산을 확인하십시오. [오류와 한도](../errors-and-limits.md) |

[English](../../en/tools/gemini-cli.md)
