"""Text embeddings."""
import os
import sys

from openai import OpenAI

MODEL = "text-embedding-3-large"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


response = client.embeddings.create(
    model=MODEL,
    input=["The quick brown fox", "jumps over the lazy dog"],
)
for item in response.data:
    print(item.index, len(item.embedding), item.embedding[:3])
print(response.usage)
