"""OpenAI Responses API (POST /v1/responses)."""
import os
import sys

from openai import OpenAI

MODEL = "gpt-5.5"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


response = client.responses.create(
    model=MODEL,
    instructions="You are a helpful assistant.",
    input="Hello",
)
print(response.output_text)
print(response.usage)
