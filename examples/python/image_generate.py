"""Image generation."""
import os
import sys

from openai import OpenAI

MODEL = "seedream-5-0-260128"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


result = client.images.generate(
    model=MODEL,
    prompt="A red panda coding at a tiny laptop, watercolor style",
    response_format="url",
)
print(result.data[0].url)
