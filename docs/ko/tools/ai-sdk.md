# AI SDK

npm 패키지 `pleumrouter-ai-sdk-provider`로 Vercel AI SDK에서 PleumRouter를 호출하는 방법입니다. `@ai-sdk/openai-compatible`에 base URL과 API 키 설정을 더한 얇은 래퍼입니다.

> 공식 문서: https://router.pleum.ai/docs/ai-sdk

## 무엇이 필요합니까?

Node.js와 [API 키](https://router.pleum.ai/keys) 메뉴에서 만든 `plm_` 키가 필요합니다. 이 provider 패키지는 Node.js 18 이상을 지원하지만, 함께 설치하는 최신 `ai` 패키지는 더 높은 버전을 요구할 수 있으므로 `ai` 패키지의 `engines`를 확인하십시오. 키는 서버 측에만 두고 브라우저 코드에 넣지 마십시오.

## 어떻게 설치합니까?

```bash
npm i ai pleumrouter-ai-sdk-provider
```

실행 전에 키를 환경변수로 설정합니다.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

## 스트리밍 응답은 어떻게 받습니까?

모델 ID는 [모델 목록](https://router.pleum.ai/models)의 ID를 그대로 씁니다.

```ts
import { streamText } from "ai";
import { createPleum } from "pleumrouter-ai-sdk-provider";

const pleum = createPleum({
  apiKey: process.env.PLEUM_API_KEY,
  // baseURL defaults to https://apirouter.pleum.ai/v1
});

const result = streamText({
  model: pleum("gpt-5.5"),
  prompt: "Why is the sky blue?",
});

for await (const textPart of result.textStream) {
  process.stdout.write(textPart);
}
```

## 스트리밍 없이 호출하려면 어떻게 합니까?

`generateText`를 사용합니다. 기본 인스턴스 `pleum`은 `PLEUM_API_KEY`를 읽습니다.

```ts
import { generateText } from "ai";
import { pleum } from "pleumrouter-ai-sdk-provider";

// Reads PLEUM_API_KEY (and optional PLEUM_BASE_URL).
const { text } = await generateText({
  model: pleum("gpt-5.5"),
  prompt: "Hello!",
});
console.log(text);
```

## 이미지는 어떻게 생성합니까?

```ts
import { generateImage } from "ai";
import { createPleum } from "pleumrouter-ai-sdk-provider";

const pleum = createPleum({
  apiKey: process.env.PLEUM_API_KEY,
});

const result = await generateImage({
  model: pleum.imageModel("seedream-5-0-260128"),
  prompt: "A red panda coding at a tiny laptop, watercolor style",
});

console.log(result.image);
```

## 게이트웨이 헤더는 어떻게 붙입니까?

`createPleum` 옵션으로 지정하면 그 인스턴스의 모든 요청에 적용됩니다. 다른 헤더는 `headers` 옵션으로 추가합니다. `baseURL`은 `PLEUM_BASE_URL` 환경변수로도 바꿀 수 있습니다.

```ts
import { createPleum } from "pleumrouter-ai-sdk-provider";

const pleum = createPleum({
  apiKey: process.env.PLEUM_API_KEY,
  skipCache: true, // sends X-Pleum-Skip-Cache: 1
  user: "u-123", // X-Pleum-User, up to 256 characters
  tags: ["prod", "exp-A"], // X-Pleum-Tags, up to 10 tags of 64 characters
});
```

## 연결됐는지 어떻게 확인합니까?

위 `generateText` 예제를 실행해 응답 텍스트가 출력되면 연결된 것입니다.

## 자주 나는 오류는 무엇입니까?

| 증상 | 조치 |
|---|---|
| `401 Unauthorized` | 키가 틀렸거나 비활성입니다. `plm_` 키를 다시 복사하십시오. 다른 서비스의 키가 아닌지 확인하십시오. |
| `402 Payment Required` | 크레딧이 부족하거나 키의 일·주·월 예산 또는 월 토큰 한도를 다 썼습니다. 충전하거나 키의 한도를 확인하십시오. |
| `404 Not Found` | base URL 경로가 틀렸습니다. OpenAI 호환 주소는 `/v1`까지입니다. `/chat/completions`를 직접 붙이지 마십시오. |
| `429 Too Many Requests` | 키의 분당 요청 한도, 계정의 동시 요청 한도, 모델 공급자 한도 중 하나를 넘었습니다. `Retry-After` 헤더가 있으면 그만큼 기다리고, 병렬 실행 수를 줄이십시오. |
| `400` (지원하지 않는 모델) | 모델 ID가 틀렸거나 키의 허용 모델 목록에 없습니다. [모델 목록](https://router.pleum.ai/models)이나 `GET /v1/models`의 ID를 그대로 쓰십시오. |

자세한 내용은 [오류와 한도](../errors-and-limits.md)를 보십시오.

[English](../../en/tools/ai-sdk.md)
