# Video generation

Video generation on PleumRouter is an async job. Submit with `POST /v1/video/generations` to get a `job_id`, poll `GET /v1/jobs/{job_id}`, then download the file from `result_url`. The OpenAI SDK does not cover this API, so call it over HTTP.

> Official docs: https://router.pleum.ai/docs/api/video · https://router.pleum.ai/docs/guides/kling-video-api

## How do I submit and check a job?

`model` and `prompt` are required.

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

`status` is `processing`, `succeeded`, `failed` or `canceled`. On success, `result_url` and `cost` are filled. On failure or cancellation, read `error`. Poll with the key that submitted the job; another key gets 404.

## How do I submit, poll and download in one script?

This Python script submits, polls every 5 seconds (about 20 minutes at most) and saves the file. If it times out, the job keeps running. Poll the `job_id` again instead of submitting a new one.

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

## How do I download the result?

For most models you can download `result_url` directly. For Google models (Gemini Omni and others), `result_url` points at `/v1/jobs/{job_id}/content`, and you must send the submitting API key in the `Authorization` header.

```bash
# For result_url values that point at /v1/jobs/{job_id}/content.
curl -L --fail https://apirouter.pleum.ai/v1/jobs/$JOB_ID/content \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -o result.mp4
```

This `/content` path returns 409 while the job is processing. Google keeps the file for only about 48 hours, after which you get 410. Downloads are not billed. Copy the file to your own storage right away.

## What are the main parameters?

| Parameter | Meaning |
|---|---|
| `duration_seconds` | Length. The range differs by model. Omit it for the model default. |
| `resolution` | Default `720p`. Supported values differ by model. |
| `aspect_ratio` | `16:9`, `9:16` and so on; differs by model. Unsupported values return 400. |
| `image`, `images` | HTTP(S) URLs of input images. For local files, see the upload step in [Images](images.md). |
| `last_frame` | Last-frame URL. Only some Kling, LTX and Gemini Omni models; needs a start image. |
| `videos`, `audios` | Reference video and audio URLs. Only some Kling and Seedance models. |
| `generate_audio` | Default `false`. Do not send the field to a model without audio support (even `false` returns 400). |

## What are the limits per model family?

| Family | Length | Notes |
|---|---|---|
| Kling V3 family | 3-15 s, integer | V2.5/V2.6: 5 or 10 s |
| Kling V4 | 3-30 s, integer | V4 Flash: 3-20 s |
| Seedance 2.0 | 4-15 s | Fast and Mini: 480p or 720p only |
| Seedance 2.5 | 4-30 s | Flash: 480p or 720p only |
| LTX | 6, 8, 10 s everywhere; Fast goes up to 20 s in some settings | No 480p |
| Gemini Omni | 3-15 s (default 10) | Aspect ratio 16:9 or 9:16 |

Unsupported combinations are rejected with 400 before any credit is taken. `callback_url`, `negative_prompt`, `cfg_scale` and similar also return 400: poll for status, and describe what you want in `prompt`. The catalog has video models that are not in this table. See the official page for the full rules and https://router.pleum.ai/models for available models.

## What should I know about Kling?

This is a minimal Kling request body. Put it in the `json=` argument of the script above.

```json
{
  "model": "kling-v3-turbo",
  "prompt": "A slow camera pan over a mountain valley at sunrise",
  "duration_seconds": 5
}
```

- Resolution: `kling-v4`, `kling-v3`, `kling-v3-omni` take 720p, 1080p, 4k. `kling-v3-turbo`, `kling-v2-6`, `kling-v2-5-turbo` take 720p, 1080p. `kling-v4-flash` is fixed at 720p.
- Native audio (`generate_audio=true`) works only on `kling-v3`, `kling-v3-omni` and `kling-v2-6` (1080p only), at a different rate. `kling-v3-omni` cannot combine it with a video reference. Voice control, lip sync and motion control are not offered.
- `last_frame` works on `kling-v4`, `kling-v3`, `kling-v3-omni`, `kling-v2-6` and `kling-v2-5-turbo`. The last two require 1080p.
- Prices and promotions change. Check the [Kling guide](https://router.pleum.ai/docs/guides/kling-video-api).

## How do billing and retries work?

Credits are held at submission and settled when the job ends. If you do not receive the submit response, submit again with the same `Idempotency-Key` (up to 128 characters, kept 24 hours) and the same body. You get the original `job_id`, not a new job. A different body returns 422; a submission still in progress returns 409. Async generation does not support BYOK ([BYOK](byok.md)). See also [Errors and limits](errors-and-limits.md).

[한국어](../ko/video.md)
