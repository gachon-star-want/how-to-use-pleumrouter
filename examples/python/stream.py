"""Streaming chat completion."""
import os
import sys

from openai import OpenAI

MODEL = "gpt-5.4-mini"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


stream = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Explain SSE in three sentences."}],
    stream=True,
)
for chunk in stream:
    # The last chunk carries usage and has no choices.
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
