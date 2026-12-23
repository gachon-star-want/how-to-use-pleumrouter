"""Anthropic Messages API with the Anthropic SDK."""
import os
import sys

from anthropic import Anthropic

MODEL = "claude-sonnet-5"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

# Root URL without /v1: the SDK appends /v1/messages.
client = Anthropic(api_key=API_KEY, base_url="https://apirouter.pleum.ai")

message = client.messages.create(
    model=MODEL,
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello"}],
)
for block in message.content:
    if block.type == "text":
        print(block.text)
print(message.usage)
