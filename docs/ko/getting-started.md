# PleumRouter 시작하기

가입, 충전, API 키 발급, 첫 호출, 비용 확인까지의 순서를 안내합니다. 이미 OpenAI SDK를 쓰고 있다면 `base_url`과 API 키만 바꾸면 됩니다.

> 공식 문서: https://router.pleum.ai/docs · https://router.pleum.ai/docs/cookbook/quickstart

## 어떻게 가입합니까?

https://router.pleum.ai/signup 에서 이메일 또는 소셜 로그인으로 가입합니다. 가입에는 카드 등록이 필요하지 않습니다. 가입 보너스 크레딧이 지급되며, 금액과 사용 기한은 [요금 문서](https://router.pleum.ai/docs/pricing)와 [쿠폰·보너스 문서](https://router.pleum.ai/docs/billing/coupons)에서 확인하십시오.

## 크레딧은 어떻게 충전합니까?

[결제 페이지](https://router.pleum.ai/billing)에서 충전합니다. 사용량은 선불 크레딧에서 차감되고, 원화 계정에서는 1크레딧이 1원입니다.

- 카드 결제는 한국 발급 카드(원화)만 가능합니다. 결제 화면이 보이지 않으면 [비즈니스 문의](https://router.pleum.ai/business)를 이용하십시오.
- 최소 충전액과 충전 수수료는 [요금 문서](https://router.pleum.ai/docs/pricing)에서 확인하십시오.

자세한 내용은 [결제](billing.md)를 보십시오.

## API 키는 어떻게 만듭니까?

[API 키 페이지](https://router.pleum.ai/keys)에서 새 키를 생성합니다. 워크스페이스 화면에서는 `API 키` 메뉴입니다.

- 키는 `plm_`로 시작합니다.
- 전체 키는 생성할 때 한 번만 표시됩니다. 바로 복사해 안전한 곳에 보관하십시오.
- 처음에는 월 예산이나 일·주 한도를 함께 설정하는 것을 권장합니다.
- 키를 소스 코드나 git에 넣지 마십시오. 아래 예제처럼 환경변수 `PLEUM_API_KEY`로 읽습니다.

## 첫 호출은 어떻게 합니까? (curl)

base URL은 `https://apirouter.pleum.ai/v1`입니다. `-i` 옵션은 뒤에서 비용을 조회할 때 쓰는 `x-request-id` 헤더를 보여 줍니다.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx

curl -i https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-5.4-mini", "messages": [{"role": "user", "content": "Say hello in one sentence."}]}'
```

Windows PowerShell에서는 환경변수를 `$env:PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"`로 설정하고, 아래 Python 또는 Node.js 예제를 사용하는 편이 간단합니다.

## Python에서는 어떻게 호출합니까?

OpenAI 공식 SDK를 그대로 사용합니다. Python 3.10 이상이 필요합니다.

```bash
# macOS / Linux  (Windows: py -m venv .venv ; .venv\Scripts\Activate.ps1)
python3 -m venv .venv && source .venv/bin/activate
pip install openai
```

```python
# hello.py  (run: python hello.py)
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://apirouter.pleum.ai/v1",
    api_key=os.environ["PLEUM_API_KEY"],
)

raw = client.chat.completions.with_raw_response.create(
    model="gpt-5.4-mini",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(raw.parse().choices[0].message.content)
print("request id:", raw.headers.get("x-request-id"))
```

## Node.js에서는 어떻게 호출합니까?

Node.js 20 이상이 필요합니다.

```bash
npm init -y
npm install openai
```

```js
// hello.mjs  (run: node hello.mjs)
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://apirouter.pleum.ai/v1",
  apiKey: process.env.PLEUM_API_KEY,
});

const { data, response } = await client.chat.completions
  .create({
    model: "gpt-5.4-mini",
    messages: [{ role: "user", content: "Say hello in one sentence." }],
  })
  .withResponse();

console.log(data.choices[0].message.content);
console.log("request id:", response.headers.get("x-request-id"));
```

## 비용은 어디에서 확인합니까?

대시보드의 [활동](https://router.pleum.ai/usage)과 [요청 로그](https://router.pleum.ai/logs)에서 확인합니다. API로는 요청 ID로 조회합니다.

```bash
# cost and token counts of one request (use the x-request-id value)
curl "https://apirouter.pleum.ai/v1/generation?id=REQUEST_ID" \
  -H "Authorization: Bearer $PLEUM_API_KEY"

# current credit balance
curl https://apirouter.pleum.ai/v1/credits \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

비용은 응답을 보낸 뒤에 정산됩니다. 그래서 응답 본문에 `cost`가 없을 수 있고, 정산 전에 조회하면 404가 올 수 있습니다. 잠시 뒤 다시 조회하십시오.

## 호출이 실패하면 어떻게 합니까?

| 상태 코드 | 먼저 확인할 것 |
|---|---|
| 400 | 모델 ID, 파라미터, 키의 허용 모델 |
| 401 | `PLEUM_API_KEY` 값 (누락·오타·만료·삭제) |
| 402 | 크레딧 잔액, 키의 예산·토큰 한도 |
| 404 | base URL에 `/v1`이 있는지 |
| 429 | 요청 속도. `Retry-After` 헤더만큼 기다리십시오 |

[오류와 제한](errors-and-limits.md)과 [문제 해결](troubleshooting.md)에서 자세히 다룹니다.

## 다음에는 무엇을 합니까?

- 다른 모델 쓰기: `model` 값만 바꿉니다. 예: `claude-sonnet-5`, `gemini-3.8-flash`. 전체 목록은 [모델](models.md)을 보십시오.
- 코딩 에이전트 연결: [터미널이 처음인 분을 위한 안내](for-beginners.md), [Claude Code](tools/claude-code.md), [Codex](tools/codex.md)
- 화면 둘러보기: [대시보드](dashboard.md)
- 용어 확인: [용어집](glossary.md)

[English](../en/getting-started.md)
