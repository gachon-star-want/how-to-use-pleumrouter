"""Look up what one request cost, using its X-Request-Id."""
import os
import sys
import time

import requests
from openai import OpenAI

MODEL = "gpt-5.4-mini"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


raw = client.chat.completions.with_raw_response.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Hello"}],
)
print(raw.parse().choices[0].message.content)
request_id = raw.headers["x-request-id"]

# Cost is settled after the reply, so the lookup can return 404 for a moment.
for _ in range(10):
    resp = requests.get(
        "https://apirouter.pleum.ai/v1/generation",
        params={"id": request_id},
        headers={"Authorization": f"Bearer {API_KEY}"},
        timeout=30,
    )
    if resp.status_code != 404:
        break
    time.sleep(2)
if not resp.ok:
    sys.exit(f"HTTP {resp.status_code}: {resp.text}")

detail = resp.json()
for field in ("request_id", "model", "provider", "input_tokens", "output_tokens", "cost_krw"):
    print(f"{field}: {detail.get(field)}")
