# 영상 생성

PleumRouter의 영상 생성은 비동기 작업입니다. `POST /v1/video/generations`로 제출해 `job_id`를 받고, `GET /v1/jobs/{job_id}`를 폴링한 뒤, `result_url`에서 파일을 내려받습니다. OpenAI SDK는 이 API를 지원하지 않으므로 HTTP로 직접 호출합니다.

> 공식 문서: https://router.pleum.ai/docs/api/video · https://router.pleum.ai/docs/guides/kling-video-api

## 작업은 어떻게 제출하고 확인합니까?

`model`과 `prompt`가 필수입니다.

```bash
# Submit. The response contains job_id.
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: seedance-shot-001" \
  -d '{
    "model": "dreamina-seedance-2-0-260128",
    "prompt": "A drone shot flying over a misty mountain valley at sunrise",
    "duration_seconds": 8,
    "resolution": "720p"
  }'

# Check the status (repeat until it is no longer "processing").
curl https://apirouter.pleum.ai/v1/jobs/$JOB_ID \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

`status`는 `processing`, `succeeded`, `failed`, `canceled` 중 하나입니다. 성공하면 `result_url`과 `cost`가 채워지고, 실패하거나 취소되면 `error`를 확인합니다. 제출에 쓴 API 키로 조회해야 하며 다른 키는 404입니다.

## 제출부터 내려받기까지 한 번에 실행하려면 어떻게 합니까?

아래 Python 스크립트는 제출, 5초 간격 폴링(최대 약 20분), 저장까지 수행합니다. 시간이 초과돼도 작업은 계속되므로 다시 제출하지 말고 `job_id`를 조회하십시오.

```python
# pip install requests
import os
import time
import uuid
from urllib.parse import urljoin, urlparse

import requests

API = "https://apirouter.pleum.ai"
AUTH = {"Authorization": f"Bearer {os.environ['PLEUM_API_KEY']}"}
# If the submit response is lost, run again with the same IDEMPOTENCY_KEY.
idem = os.environ.get("IDEMPOTENCY_KEY") or str(uuid.uuid4())
print("IDEMPOTENCY_KEY:", idem)

# 1. Submit
resp = requests.post(f"{API}/v1/video/generations", headers={**AUTH, "Idempotency-Key": idem}, json={
    "model": "dreamina-seedance-2-0-260128",
    "prompt": "A drone shot flying over a misty mountain valley at sunrise",
    "duration_seconds": 8,
    "resolution": "720p",
}, timeout=60)
if not resp.ok:
    raise SystemExit(f"{resp.status_code} {resp.text}")
job_id = resp.json()["job_id"]
print("job_id:", job_id)

# 2. Poll
for _ in range(240):
    resp = requests.get(f"{API}/v1/jobs/{job_id}", headers=AUTH, timeout=30)
    resp.raise_for_status()
    job = resp.json()
    if job["status"] != "processing":
        break
    time.sleep(5)
else:
    raise SystemExit(f"Still processing. Poll /v1/jobs/{job_id} later. Do not submit again.")

if job["status"] != "succeeded":
    raise SystemExit(f"{job['status']}: {job.get('error')}")
if not job.get("result_url"):
    raise SystemExit(f"No result_url (capture_status={job.get('capture_status')})")

# 3. Download. Send the API key only to the PleumRouter host.
url = urljoin(API, job["result_url"])
headers = AUTH if urlparse(url).netloc == urlparse(API).netloc else {}
with requests.get(url, headers=headers, stream=True, timeout=120) as r:
    r.raise_for_status()
    with open("result.mp4", "wb") as f:
        for chunk in r.iter_content(1 << 20):
            f.write(chunk)
print("saved result.mp4", job.get("cost"))
```

## 결과는 어떻게 내려받습니까?

대부분의 모델은 `result_url`을 바로 내려받을 수 있습니다. Google 모델(Gemini Omni 등)은 `result_url`이 `/v1/jobs/{job_id}/content`를 가리키며 제출에 쓴 API 키를 `Authorization` 헤더로 보내야 합니다.

```bash
# For result_url values that point at /v1/jobs/{job_id}/content.
curl -L --fail https://apirouter.pleum.ai/v1/jobs/$JOB_ID/content \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -o result.mp4
```

이 `/content` 경로는 생성 중이면 409이고, Google이 파일을 약 48시간만 보관하므로 그 뒤에는 410입니다. 다운로드는 과금되지 않습니다. 완료 후 바로 자체 저장소로 옮기십시오.

## 주요 파라미터는 무엇입니까?

| 파라미터 | 설명 |
|---|---|
| `duration_seconds` | 길이입니다. 모델마다 범위가 다릅니다. 생략하면 모델 기본값입니다. |
| `resolution` | 기본값 `720p`입니다. 지원 값은 모델마다 다릅니다. |
| `aspect_ratio` | `16:9`, `9:16` 등이며 모델마다 다릅니다. 지원하지 않으면 400입니다. |
| `image`, `images` | 입력 이미지의 HTTP(S) URL입니다. 로컬 파일은 [이미지](images.md)의 업로드 방법을 쓰십시오. |
| `last_frame` | 끝 프레임 URL입니다. 일부 Kling, LTX, Gemini Omni 모델만 지원하며 시작 이미지가 필요합니다. |
| `videos`, `audios` | 참조 영상·오디오 URL입니다. 일부 Kling·Seedance 모델만 지원합니다. |
| `generate_audio` | 기본값 `false`입니다. 지원하지 않는 모델에는 필드 자체를 보내지 마십시오(`false`도 400). |

## 모델 계열별 제약은 무엇입니까?

| 계열 | 길이 | 비고 |
|---|---|---|
| Kling V3 계열 | 3~15초 정수 | V2.5/V2.6은 5초 또는 10초 |
| Kling V4 | 3~30초 정수 | V4 Flash는 3~20초 |
| Seedance 2.0 | 4~15초 | Fast·Mini는 480p·720p만 지원 |
| Seedance 2.5 | 4~30초 | Flash는 480p·720p만 지원 |
| LTX | 6·8·10초가 공통이며 Fast는 조건에 따라 20초까지 | 480p 미지원 |
| Gemini Omni | 3~15초(기본 10초) | 화면비 16:9, 9:16 |

지원하지 않는 조합은 크레딧 차감 전에 400으로 거절됩니다. `callback_url`, `negative_prompt`, `cfg_scale` 등도 400이므로 폴링을 쓰고 원하는 내용은 `prompt`에 적으십시오. 카탈로그에는 위 표에 없는 영상 모델도 있습니다. 전체 규칙은 공식 문서를, 제공 모델은 https://router.pleum.ai/models 를 확인하십시오.

## Kling을 쓸 때 주의할 점은 무엇입니까?

가장 단순한 Kling 요청 본문은 다음과 같습니다. 위 스크립트의 `json=` 값을 바꿔 실행하면 됩니다.

```json
{
  "model": "kling-v3-turbo",
  "prompt": "A slow camera pan over a mountain valley at sunrise",
  "duration_seconds": 5
}
```

- 해상도: `kling-v4`, `kling-v3`, `kling-v3-omni`는 720p·1080p·4k, `kling-v3-turbo`, `kling-v2-6`, `kling-v2-5-turbo`는 720p·1080p, `kling-v4-flash`는 720p 고정입니다.
- 네이티브 오디오(`generate_audio=true`)는 `kling-v3`, `kling-v3-omni`, `kling-v2-6`(1080p 전용)만 지원하며 단가가 다릅니다. `kling-v3-omni`는 영상 참조와 함께 쓸 수 없습니다. 음성(voice) 제어, 립싱크, 모션 컨트롤은 제공하지 않습니다.
- `last_frame`은 `kling-v4`, `kling-v3`, `kling-v3-omni`, `kling-v2-6`, `kling-v2-5-turbo`가 지원합니다. 뒤의 두 모델은 1080p 전용입니다.
- 가격과 진행 중인 할인은 바뀝니다. [Kling 안내 페이지](https://router.pleum.ai/docs/guides/kling-video-api)에서 확인하십시오.

## 과금과 재시도는 어떻게 동작합니까?

제출할 때 크레딧을 동결하고 작업이 끝나면 정산합니다. 응답을 받지 못했다면 같은 `Idempotency-Key`(최대 128자, 24시간 유지)와 같은 본문으로 다시 제출하십시오. 새 작업 없이 처음의 `job_id`가 반환됩니다. 본문이 다르면 422, 처리 중이면 409입니다. 비동기 생성은 BYOK를 지원하지 않습니다([BYOK](byok.md)). [오류와 한도](errors-and-limits.md)도 참고하십시오.

[English](../en/video.md)
