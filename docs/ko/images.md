# 이미지 생성과 편집

PleumRouter는 OpenAI 호환 `POST /v1/images/generations`(생성)와 `POST /v1/images/edits`(편집)를 제공합니다. 참조 이미지를 넣어 생성할 수도 있습니다. 비동기 작업이 아니므로 응답에 결과가 바로 담깁니다.

> 공식 문서: https://router.pleum.ai/docs/api/images

## 이미지는 어떻게 생성합니까?

`model`과 `prompt`를 보내면 됩니다. 두 값 모두 필수입니다. 먼저 `PLEUM_API_KEY` 환경 변수에 키(`plm_xxxxxxxxxxxxxxxx` 형식)를 설정하십시오.

```bash
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedream-5-0-260128",
    "prompt": "A red panda coding at a tiny laptop, watercolor style",
    "response_format": "url"
  }'
```

응답의 `data[]` 항목에 `url` 또는 `b64_json`이 담깁니다. GPT Image 모델은 항상 `b64_json`을 반환하며 `response_format=url`을 보내면 400입니다. Gemini 이미지 모델도 항상 `b64_json`을 반환합니다. `url` 주소는 공급자가 제공한 값이므로 보관하려면 바로 내려받으십시오.

OpenAI Python SDK를 쓰면 다음과 같습니다.

```python
# pip install openai
import base64
import os

from openai import OpenAI

client = OpenAI(api_key=os.environ["PLEUM_API_KEY"], base_url="https://apirouter.pleum.ai/v1")

# gpt-image models always return base64 data.
result = client.images.generate(
    model="gpt-image-2",
    prompt="A red panda coding at a tiny laptop, watercolor style",
)
with open("panda.png", "wb") as f:
    f.write(base64.b64decode(result.data[0].b64_json))
```

## 주요 파라미터는 무엇입니까?

| 파라미터 | 설명 |
|---|---|
| `n` | 생성 장수입니다. 기본값 1입니다. GPT Image와 Muse Image는 1~10, Seedream 5 / 4.5 / 4.0은 1~15, Gemini 이미지 모델은 1만 받습니다. |
| `size` | 출력 크기입니다. Seedream 5는 `2k`, `3k`, `4k`, 4.5는 `2k`, `4k`, 4.0은 `1k`, `2k`, `4k`를 소문자로 보냅니다. |
| `quality`, `output_format`, `background` | 모델별로 지원 여부가 다릅니다. `quality`는 GPT Image 전용입니다. `output_format`은 GPT Image, Muse Image, MiniMax-H3-Image에서 씁니다. `background`는 GPT Image와 Gemini Nano Banana 3에서 씁니다. |
| `aspect_ratio`, `image_size` | Gemini 이미지 전용입니다. `image_size`는 `512`, `1K`, `2K`, `4K`이며 모델마다 허용값이 다릅니다. |
| `Idempotency-Key` 헤더 | 선택 사항이며 최대 128자입니다. 같은 키와 같은 본문은 24시간 동안 저장된 응답을 돌려줍니다. 본문이 다르면 422입니다. |

인식하지 못한 필드는 무시되며 이름이 `X-Pleum-Ignored-Params` 응답 헤더에 표시됩니다. GPT Image는 `stream=true`와 `partial_images`(0~3)로 중간 이미지를 SSE로 받을 수 있습니다. 조건과 과금 규칙은 공식 문서를 확인하십시오.

## 이미지는 어떻게 편집합니까?

`/v1/images/edits`에 `multipart/form-data`로 원본 파일과 지시문을 보냅니다. `GET /v1/models`의 `operations`에 `image.edit`가 있는 모델만 지원합니다.

```python
# pip install openai
# Needs ./source.png (JPEG, PNG or WebP).
import base64
import os

from openai import OpenAI

client = OpenAI(api_key=os.environ["PLEUM_API_KEY"], base_url="https://apirouter.pleum.ai/v1")

with open("source.png", "rb") as image:
    result = client.images.edit(
        model="gpt-image-2",
        image=image,
        prompt="Add a red hat to the subject",
    )
with open("edited.png", "wb") as f:
    f.write(base64.b64decode(result.data[0].b64_json))
```

- 파일은 JPEG, PNG, WebP만 받으며 장당 25 MiB, 합계 48 MiB 이하입니다.
- 입력 이미지는 GPT Image와 MiniMax-H3-Image는 최대 16개, Muse Image는 최대 10개입니다.
- `mask`는 선택 사항이며 4,000,000바이트 미만의 PNG만 받습니다. Muse Image와 MiniMax-H3-Image에는 보낼 수 없습니다.
- GPT Image의 편집 응답은 `b64_json`이며 `response_format=url`을 보내면 400입니다.

## 참조 이미지로 생성하려면 어떻게 합니까?

생성 요청의 `image`(1개) 또는 `images`(목록)에 이미지 URL을 넣으십시오. 로컬 파일은 `POST /v1/media/images`로 먼저 업로드합니다.

```python
# pip install requests
# Needs ./reference.png. Uploads it, then generates a new image from it.
import base64
import os

import requests

BASE = "https://apirouter.pleum.ai/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['PLEUM_API_KEY']}"}

with open("reference.png", "rb") as f:
    upload = requests.post(f"{BASE}/media/images", headers=HEADERS,
                           files={"file": ("reference.png", f, "image/png")}, timeout=60)
upload.raise_for_status()

resp = requests.post(f"{BASE}/images/generations", headers=HEADERS, json={
    "model": "seedream-5-0-260128",
    "prompt": "A red panda in this style",
    "images": [upload.json()["url"]],
}, timeout=300)
resp.raise_for_status()

item = resp.json()["data"][0]
if item.get("url"):
    # No API key here: the image URL belongs to another host.
    data = requests.get(item["url"], timeout=120).content
else:
    data = base64.b64decode(item["b64_json"])
with open("result.png", "wb") as f:
    f.write(data)
```

- 업로드는 PNG, JPEG, WebP 25 MiB까지이며 최대 24시간 보관합니다. 업로드한 키와 같은 소유자·조직에서 사용해야 합니다.
- 참조 이미지는 지원하는 모델에만 보낼 수 있습니다. Seedream 5 / 4.5 / 4.0은 최대 14개, Dola Seedream 5 Pro·5 flash·5.5 모델은 최대 10개, Gemini 이미지 모델은 최대 14개입니다. Seedream 5 / 4.5 / 4.0은 참조 이미지와 출력 이미지의 합이 15 이하여야 합니다.
- 지원하지 않는 모델에 보내면 400입니다. GPT Image와 Muse Image는 편집 API를 쓰십시오.

## 비용과 오류는 어떻게 확인합니까?

과금 단위는 모델의 `price_unit`(장당 또는 토큰당)을 따르며 응답의 `cost`에 표시됩니다(정산이 늦으면 생략될 수 있습니다). 현재 단가는 https://router.pleum.ai/models 에서 확인하십시오. 모델의 제한을 넘는 `n`·`size`·참조 이미지 수는 400입니다. 요청 스키마를 벗어난 값(`n`이 생성 1~15·편집 1~10 밖, `images` 14개 초과, 프롬프트 32,000자 초과)은 422입니다. 파일 크기 초과는 413, 파일 형식 오류는 415입니다. [오류와 한도](errors-and-limits.md), [영상 생성](video.md)도 참고하십시오.

[English](../en/images.md)
