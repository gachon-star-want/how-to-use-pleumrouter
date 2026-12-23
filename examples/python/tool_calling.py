"""Function calling: the model asks for a tool, we run it and send the result back."""
import json
import os
import sys

from openai import OpenAI

MODEL = "gpt-5.5"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


def get_weather(city: str) -> dict:
    """Fake data. Replace with a real lookup."""
    return {"city": city, "temp_c": 21, "sky": "clear"}


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string"}},
                "required": ["city"],
            },
        },
    }
]
messages = [{"role": "user", "content": "What is the weather in Seoul?"}]

first = client.chat.completions.create(model=MODEL, messages=messages, tools=tools)
reply = first.choices[0].message
if not reply.tool_calls:
    sys.exit(reply.content)

messages.append(reply)
for call in reply.tool_calls:
    args = json.loads(call.function.arguments)
    messages.append(
        {"role": "tool", "tool_call_id": call.id, "content": json.dumps(get_weather(**args))}
    )

final = client.chat.completions.create(model=MODEL, messages=messages, tools=tools)
print(final.choices[0].message.content)
