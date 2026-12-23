"""List catalog model ids. Usage: python list_models.py [FILTER]"""
import os
import sys

import requests

API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

resp = requests.get(
    "https://apirouter.pleum.ai/v1/models",
    headers={"Authorization": f"Bearer {API_KEY}"},
    timeout=60,
)
if not resp.ok:
    sys.exit(f"HTTP {resp.status_code}: {resp.text}")

needle = sys.argv[1].lower() if len(sys.argv) > 1 else ""
for model in resp.json()["data"]:
    if needle in model["id"].lower():
        print(model["id"], model.get("modality", ""), sep="\t")
