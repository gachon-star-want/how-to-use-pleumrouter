"""JSON that follows a schema (response_format json_schema)."""
import json
import os
import sys

from openai import OpenAI

MODEL = "gpt-5.4-mini"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer"},
        "city": {"type": "string"},
    },
    "required": ["name", "age", "city"],
    "additionalProperties": False,
}

response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Jane Doe is 31 and lives in Seoul."}],
    response_format={
        "type": "json_schema",
        "json_schema": {"name": "person", "strict": True, "schema": schema},
    },
)
print(json.loads(response.choices[0].message.content))
