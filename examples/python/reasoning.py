"""Set how much a reasoning model thinks with reasoning_effort."""
import os
import sys

from openai import OpenAI

MODEL = "gpt-5.5"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Prove that there are infinitely many primes."}],
    reasoning_effort="high",
)
print(response.choices[0].message.content)
print(response.usage)
