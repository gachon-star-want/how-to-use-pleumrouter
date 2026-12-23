# 음악 생성과 3D 생성

음악(`POST /v1/audio/generations`)과 3D(`POST /v1/3d/generations`)는 비동기 작업입니다. `job_id`를 받고 `GET /v1/jobs/{job_id}`를 폴링한 뒤 결과를 내려받습니다. OpenAI SDK는 지원하지 않으므로 HTTP로 직접 호출합니다.

> 공식 문서: https://router.pleum.ai/docs/api/music · https://router.pleum.ai/docs/api/3d

## 음악은 어떻게 생성합니까?

`model`과 `prompt`를 보냅니다. ElevenLabs Music 모델은 `music_v2`, `music_v2_5`입니다. 아래 스크립트는 제출, 폴링, 저장까지 수행합니다.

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
resp = requests.post(f"{API}/v1/audio/generations", headers={**AUTH, "Idempotency-Key": idem}, json={
    "model": "music_v2",
    "prompt": "Upbeat synth-pop about a late-night train ride through the city",
    "music_length_ms": 30000,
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
    with open("result.mp3", "wb") as f:
        for chunk in r.iter_content(1 << 20):
            f.write(chunk)
print("saved result.mp3", job.get("cost"))
```

## 음악 파라미터에는 어떤 규칙이 있습니까?

- `prompt`와 `composition_plan` 중 하나만 보냅니다. 둘 다 보내거나 둘 다 비우면 422이며, 선언되지 않은 필드도 422입니다.
- `music_length_ms`는 3000~600000이며 `force_instrumental`과 함께 `prompt`에서만 씁니다. `seed`는 `composition_plan`에서만 씁니다.
- ElevenLabs Music의 결과는 mp3만 지원합니다.
- 호출할 수 있는 모델은 `GET /v1/models`에 있는 음악 모델뿐입니다.

## 음악 결과는 어떻게 내려받습니까?

`result_url`은 `/v1/jobs/{job_id}/result` 상대 경로입니다. 제출에 쓴 API 키로 호출하면 짧은 시간만 유효한 URL로 307 리다이렉트합니다.

```bash
# Responds 307 with a short-lived download URL. -L follows it.
curl -L --fail https://apirouter.pleum.ai/v1/jobs/$JOB_ID/result \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -o result.mp3
```

결과는 완료 24시간 뒤 삭제됩니다. 다른 키나 만료된 결과는 404입니다. `status`가 `succeeded`여도 `capture_status`가 `failed`이면 `result_url`이 `null`이며, 이 경우에도 과금됩니다.

## 음악은 어떻게 과금됩니까?

생성된 오디오 길이(분)로 정산합니다. 제출할 때는 `music_length_ms`와 관계없이 최대 길이(600초)분의 크레딧을 동결하므로 잔액이 그보다 적으면 402입니다. 실패한 작업은 과금되지 않습니다.

## 이미지로 3D 모델을 만들려면 어떻게 합니까?

`Hitem3d-2.0`은 이미지 1~4장과 `generation_mode`가 필수입니다. 값은 `standard_white`, `standard_textured`, `high_precision_white`, `high_precision_textured`이며 모드에 따라 가격이 정해집니다.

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
resp = requests.post(f"{API}/v1/3d/generations", headers={**AUTH, "Idempotency-Key": idem}, json={
    "model": "Hitem3d-2.0",
    "images": ["https://example.com/product.png"],  # replace with your image URL
    "generation_mode": "high_precision_textured",
    "output_format": "glb",
}, timeout=60)
if not resp.ok:
    raise SystemExit(f"{resp.status_code} {resp.text}")
job_id = resp.json()["job_id"]
print("job_id:", job_id)

# 2. Poll
for _ in range(360):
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
    with open("model.glb", "wb") as f:
        for chunk in r.iter_content(1 << 20):
            f.write(chunk)
print("saved model.glb", job.get("cost"))
```

이미지는 직접 호스팅한 HTTP(S) URL로 보내십시오. `/v1/media/images`로 업로드한 URL은 3D 생성에 쓸 수 없습니다.

`output_format`은 `glb`, `obj`, `stl`, `fbx`, `usdz`입니다. 완료된 작업의 `assets`에 결과 파일(`/v1/jobs/{job_id}/assets/{filename}` 형식의 URL)이 담기고 `result_url`은 대표 파일입니다. 내려받을 때는 제출에 쓴 API 키를 `Authorization` 헤더로 보내야 합니다. 파일은 완료 후 24시간 보관하며 그 뒤에는 410입니다.

## 텍스트로 3D 모델을 만들려면 어떻게 합니까?

`Hyper3d-Rodin-Gen2`는 `prompt` 또는 이미지 최대 5장을 받습니다. `generation_mode`는 쓸 수 없고 `mesh_options`, `seed`(0~65535)를 쓸 수 있습니다. `prompt`는 영문 400자까지 반영되며 초과분은 잘리고 `X-Pleum-Prompt-Truncated` 응답 헤더로 알려 줍니다.

```bash
curl https://apirouter.pleum.ai/v1/3d/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Hyper3d-Rodin-Gen2",
    "prompt": "A small ceramic mug with a curved handle",
    "output_format": "glb"
  }'
```

응답의 `job_id`로 위 스크립트와 같은 방식으로 폴링하십시오.

## 3D 과금과 재시도는 어떻게 됩니까?

제출 시점의 모델·가격·환율로 정산합니다. `Idempotency-Key`(최대 128자, 24시간 유지)로 다시 제출하면 처음의 `job_id`를 돌려줍니다. 지원하지 않는 조합은 비용 없이 400이고 `callback_url`은 422입니다. 비동기 생성은 BYOK를 지원하지 않습니다([BYOK](byok.md)). 현재 단가는 https://router.pleum.ai/models 에서 확인하십시오. TTS와 받아쓰기는 [오디오](audio.md), 영상은 [영상 생성](video.md)을 참고하십시오.

[English](../en/music-and-3d.md)
