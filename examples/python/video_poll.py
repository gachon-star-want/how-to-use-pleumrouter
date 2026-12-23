"""Video generation is async: submit a job, then poll GET /v1/jobs/{job_id}."""
import os
import sys
import time
import uuid

import requests

MODEL = "dreamina-seedance-2-0-260128"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

BASE = "https://apirouter.pleum.ai/v1"
HEADERS = {"Authorization": f"Bearer {API_KEY}"}

# Reuse the same Idempotency-Key when you retry one request, so it is not submitted twice.
resp = requests.post(
    f"{BASE}/video/generations",
    headers={**HEADERS, "Idempotency-Key": os.environ.get("IDEMPOTENCY_KEY") or str(uuid.uuid4())},
    json={
        "model": MODEL,
        "prompt": "A drone shot flying over a misty mountain valley at sunrise",
        "duration_seconds": 5,
        "resolution": "480p",
    },
    timeout=120,
)
if not resp.ok:
    sys.exit(f"HTTP {resp.status_code}: {resp.text}")
job_id = resp.json()["job_id"]
print("job_id:", job_id)

while True:
    poll = requests.get(f"{BASE}/jobs/{job_id}", headers=HEADERS, timeout=60)
    poll.raise_for_status()
    job = poll.json()
    if job["status"] != "processing":
        break
    time.sleep(5)

if job["status"] != "succeeded":
    sys.exit(f"{job['status']}: {job['error']}")

url = job["result_url"]
print(url)
# A /content URL needs the API key that submitted the job.
if f"/jobs/{job_id}/content" in url:
    with requests.get(f"{BASE}/jobs/{job_id}/content", headers=HEADERS, stream=True, timeout=300) as video:
        video.raise_for_status()
        with open("result.mp4", "wb") as f:
            for part in video.iter_content(1 << 20):
                f.write(part)
    print("saved result.mp4")
