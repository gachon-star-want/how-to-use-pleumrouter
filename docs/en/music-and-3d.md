# Music and 3D generation

Music (`POST /v1/audio/generations`) and 3D (`POST /v1/3d/generations`) are async jobs. You get a `job_id`, poll `GET /v1/jobs/{job_id}`, then download the result. The OpenAI SDK does not cover them, so call them over HTTP.

> Official docs: https://router.pleum.ai/docs/api/music · https://router.pleum.ai/docs/api/3d

## How do I generate music?

Send `model` and `prompt`. The ElevenLabs Music models are `music_v2` and `music_v2_5`. This script submits, polls and saves the file.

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

## What are the rules for music parameters?

- Send exactly one of `prompt` or `composition_plan`. Both or neither returns 422, and so does any undeclared field.
- `music_length_ms` is 3000-600000. It and `force_instrumental` work with `prompt` only. `seed` works with `composition_plan` only.
- ElevenLabs Music outputs mp3 only.
- You can call only the music models listed in `GET /v1/models`.

## How do I download the music?

`result_url` is the relative path `/v1/jobs/{job_id}/result`. Called with the submitting key, it redirects (307) to a short-lived URL.

```bash
# Responds 307 with a short-lived download URL. -L follows it.
curl -L --fail https://apirouter.pleum.ai/v1/jobs/$JOB_ID/result \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -o result.mp3
```

Results are deleted 24 hours after completion. Another key, or an expired result, gets 404. If `status` is `succeeded` but `capture_status` is `failed`, `result_url` is `null`, and the generation is still billed.

## How is music billed?

By the length of the generated audio, per minute. At submission, credits for the maximum length (600 seconds) are held whatever `music_length_ms` says, so a smaller balance gets 402. Failed jobs are not charged.

## How do I make a 3D model from an image?

`Hitem3d-2.0` requires 1-4 images and `generation_mode`: `standard_white`, `standard_textured`, `high_precision_white` or `high_precision_textured`. The mode sets the price.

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

Send images as HTTP(S) URLs you host. URLs uploaded with `/v1/media/images` cannot be used for 3D generation.

`output_format` is `glb`, `obj`, `stl`, `fbx` or `usdz`. A finished job lists its files in `assets` (URLs of the form `/v1/jobs/{job_id}/assets/{filename}`), and `result_url` is the main one. Send the submitting API key in the `Authorization` header to download them. Files are kept for 24 hours after completion; after that you get 410.

## How do I make a 3D model from text?

`Hyper3d-Rodin-Gen2` accepts a `prompt` or up to 5 images. It does not accept `generation_mode`; it does accept `mesh_options` and `seed` (0-65535). Up to 400 characters of the English prompt are used. The rest is cut, and the `X-Pleum-Prompt-Truncated` response header says so.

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

Poll the returned `job_id` the same way as in the script above.

## How do 3D billing and retries work?

The job is settled with the model, price and exchange rate at submission. Resubmitting with the same `Idempotency-Key` (up to 128 characters, kept 24 hours) returns the original `job_id`. Unsupported combinations return 400 with no charge, and `callback_url` returns 422. Async generation does not support BYOK ([BYOK](byok.md)). Current prices are at https://router.pleum.ai/models. For TTS and transcription see [Audio](audio.md); for video see [Video](video.md).

[한국어](../ko/music-and-3d.md)
