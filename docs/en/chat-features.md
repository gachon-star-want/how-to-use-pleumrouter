# Chat features: tool calling, structured outputs, vision, reasoning, web search

All of these are request fields on `POST https://apirouter.pleum.ai/v1/chat/completions`. Support differs by model, so check `GET /v1/models` first.

> Official docs: https://router.pleum.ai/docs/features/tool-calling · https://router.pleum.ai/docs/features/structured-outputs · https://router.pleum.ai/docs/features/vision · https://router.pleum.ai/docs/features/reasoning · https://router.pleum.ai/docs/features/web-search

To run the examples, set your key. For the Python examples, run `pip install openai`.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

## How do I call tools (functions)?

Declare functions in `tools`. The model returns `tool_calls`. Your code runs the function, adds the result as a `role: "tool"` message, and calls again.

```python
import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["PLEUM_API_KEY"],
    base_url="https://apirouter.pleum.ai/v1",
)

tools = [{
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
}]


def get_weather(city):
    return {"city": city, "temp_c": 21, "sky": "clear"}  # replace with a real lookup


messages = [{"role": "user", "content": "What is the weather in Seoul?"}]

for _ in range(5):  # cap the loop so it cannot run forever
    reply = client.chat.completions.create(
        model="gpt-5.4-mini", messages=messages, tools=tools
    ).choices[0].message
    if not reply.tool_calls:
        print(reply.content)
        break
    messages.append(reply.model_dump(exclude_none=True))
    for call in reply.tool_calls:
        args = json.loads(call.function.arguments)
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "name": call.function.name,
            "content": json.dumps(get_weather(**args)),
        })
```

- `tool_choice` accepts `auto`, `required`, `none`, or an object naming one function.
- `arguments` is a JSON string. Parse and validate it before use.
- Send the same OpenAI format to Claude models. The gateway converts it to the Anthropic format.
- On Claude, `parallel_tool_calls: false` is converted to the setting that disables parallel calls.
- If a reply has `reasoning_details`, send it back unchanged in the assistant message. `model_dump` in the code above keeps it.

## How do I get JSON back?

Set `response_format` to `json_schema`. The result is a JSON string in `message.content`.

```python
import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["PLEUM_API_KEY"],
    base_url="https://apirouter.pleum.ai/v1",
)

response = client.chat.completions.create(
    model="gpt-5.4-mini",
    messages=[{"role": "user", "content": "Jane Doe is 31 and lives in Seoul."}],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "person",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "age": {"type": "integer"},
                    "city": {"type": "string"},
                },
                "required": ["name", "age", "city"],
                "additionalProperties": False,
            },
        },
    },
)
person = json.loads(response.choices[0].message.content)
print(person)
```

- `{"type": "json_object"}` only asks for valid JSON. Also tell the model to reply in JSON.
- Support depends on the model. An unsupported model may return an error or ignore the field.
- On Claude, `json_schema` is converted to Anthropic structured outputs. Older Claude 3 and earlier models do not support it.
- On Claude, `json_object` is not applied. You may get no error or notice.
- Always validate the result. If you need more certainty, force one function with `tool_choice`.

## How do I send an image?

Make `content` an array of parts and add an `image_url` part. Public https URLs and base64 data URLs work.

```python
import base64
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["PLEUM_API_KEY"],
    base_url="https://apirouter.pleum.ai/v1",
)

# A public https URL also works as "url".
with open("photo.png", "rb") as f:
    data_url = "data:image/png;base64," + base64.b64encode(f.read()).decode()

response = client.chat.completions.create(
    model="gpt-5.4-mini",
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": "What is in this image?"},
            {"type": "image_url", "image_url": {"url": data_url}},
        ],
    }],
)
print(response.choices[0].message.content)
```

Only models with `image` in `input_modalities` (from `GET /v1/models`) accept images. Images are billed as input tokens.

## How do I control reasoning effort?

Set `reasoning_effort`. Values are `minimal`, `none`, `low`, `medium`, `high`, `xhigh`, and `max`. Each model accepts a different set.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5",
    "messages": [{"role": "user", "content": "Prove that there are infinitely many primes."}],
    "max_tokens": 8192,
    "reasoning_effort": "medium"
  }'
```

- `thinking: true` means medium and `false` means none. If you send both, `reasoning_effort` wins.
- `gpt-5.4`, `gpt-5.4-mini`, and `gpt-5.5` cannot turn reasoning off.
- Claude models that take a token budget for reasoning return 400 if `max_tokens` is 1,024 or less.
- Check `supports_thinking`, `thinking_forced`, and `supported_parameters` in `GET /v1/models`.
- Do not change signature or data values in `reasoning_details`. Send them back only in the follow-up of the same tool call.

## How do I use web search?

Add `{"id": "web"}` to `plugins`. The text of your last user message is the search query. Result titles and URLs are added as a system message at the start.

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.4-mini",
    "messages": [{"role": "user", "content": "Seoul"}],
    "plugins": [{"id": "web", "max_results": 3}]
  }'
```

- `max_results` defaults to 3 and is kept between 1 and 10.
- The search uses DuckDuckGo Instant Answer. It is not a full web result list, so long questions may return nothing.
- If the search fails or finds nothing, the request still succeeds and the model answers without it. There is no citation field.
- The official page says web search is off by default, and that `plugins` is then ignored without an error. Do not assume a search ran.
- There is no extra search fee. Injected results are billed as input tokens.

## Read next

- [API basics](api-basics.md)
- [Errors and limits](errors-and-limits.md)

[한국어](../ko/chat-features.md)
