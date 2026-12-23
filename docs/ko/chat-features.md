# 채팅 기능: 도구 호출, 구조화 출력, 이미지 입력, 추론, 웹 검색

이 기능들은 모두 `POST https://apirouter.pleum.ai/v1/chat/completions`의 요청 필드로 사용합니다. 모델마다 지원 범위가 다르므로 먼저 `GET /v1/models`를 확인하십시오.

> 공식 문서: https://router.pleum.ai/docs/features/tool-calling · https://router.pleum.ai/docs/features/structured-outputs · https://router.pleum.ai/docs/features/vision · https://router.pleum.ai/docs/features/reasoning · https://router.pleum.ai/docs/features/web-search

아래 예제를 실행하려면 키를 환경 변수로 지정하고 Python 예제는 `pip install openai`를 실행하십시오.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

## 도구(함수) 호출은 어떻게 합니까?

`tools`에 함수를 선언하면 모델이 `tool_calls`를 돌려줍니다. 코드가 함수를 실행하고 결과를 `role: "tool"` 메시지로 붙여 다시 호출합니다.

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

- `tool_choice`는 `auto`, `required`, `none`, 특정 함수 지정 객체를 받습니다.
- `arguments`는 JSON 문자열입니다. 파싱하고 검증한 뒤 사용하십시오.
- Claude 모델에도 같은 OpenAI 형식을 보냅니다. 게이트웨이가 Anthropic 형식으로 변환합니다.
- `parallel_tool_calls: false`는 Claude에서 병렬 호출 끄기 설정으로 변환됩니다.
- 응답에 `reasoning_details`가 있으면 assistant 메시지에 그대로 담아 돌려보내십시오. 위 코드의 `model_dump`는 이 값을 유지합니다.

## JSON 형식으로 답을 받으려면 어떻게 합니까?

`response_format`에 `json_schema`를 지정하십시오. 결과는 `message.content`에 JSON 문자열로 옵니다.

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

- `{"type": "json_object"}`는 유효한 JSON만 요구합니다. 메시지에도 JSON으로 답하라고 적으십시오.
- 지원 여부는 모델에 따라 다릅니다. 지원하지 않는 모델은 오류를 내거나 필드를 무시할 수 있습니다.
- Claude에서는 `json_schema`가 Anthropic의 구조화 출력으로 변환됩니다. Claude 3 이하의 구형 모델은 지원하지 않습니다.
- Claude에서 `json_object`는 적용되지 않습니다. 오류나 알림이 없을 수 있습니다.
- 결과는 항상 검증하십시오. 안정성이 더 필요하면 `tool_choice`로 함수 하나를 강제하는 방법을 사용하십시오.

## 이미지를 입력하려면 어떻게 합니까?

`content`를 파트 배열로 만들고 `image_url` 파트를 넣으십시오. 공개 https URL과 base64 데이터 URL을 지원합니다.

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

`GET /v1/models`의 `input_modalities`에 `image`가 있는 모델만 사용할 수 있습니다. 이미지는 입력 토큰으로 과금됩니다.

## 추론 강도는 어떻게 조절합니까?

`reasoning_effort`를 지정하십시오. 값은 `minimal`, `none`, `low`, `medium`, `high`, `xhigh`, `max`이며 모델마다 받는 값이 다릅니다.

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

- `thinking: true`는 medium, `false`는 none과 같습니다. 둘 다 보내면 `reasoning_effort`가 우선합니다.
- `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.5`는 추론을 끌 수 없습니다.
- 추론 예산을 토큰 수로 받는 Claude 모델은 `max_tokens`가 1,024 이하이면 400입니다.
- `GET /v1/models`의 `supports_thinking`, `thinking_forced`, `supported_parameters`를 확인하십시오.
- `reasoning_details`의 signature와 data 값은 수정하지 말고 같은 도구 호출의 후속 요청에만 그대로 보내십시오.

## 웹 검색은 어떻게 켭니까?

`plugins`에 `{"id": "web"}`을 넣습니다. 마지막 user 메시지의 텍스트를 검색어로 사용하고, 결과의 제목과 URL을 system 메시지로 앞에 붙입니다.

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

- `max_results`는 기본 3이며 1에서 10 사이로 조정됩니다.
- 검색에는 DuckDuckGo Instant Answer를 사용합니다. 일반 웹 검색 결과 목록이 아니므로 긴 질문은 결과가 없을 수 있습니다.
- 검색이 실패하거나 결과가 없어도 요청은 성공하고, 검색 없이 답합니다. 응답에 인용 필드는 없습니다.
- 공식 문서는 웹 검색이 기본적으로 꺼져 있고, 꺼져 있으면 `plugins`가 오류 없이 무시된다고 안내합니다. 검색이 반영되었다고 가정하지 마십시오.
- 추가 검색 요금은 없고, 주입된 결과는 입력 토큰으로 과금됩니다.

## 다음에 볼 문서

- [API 기본 사용법](api-basics.md)
- [오류와 한도](errors-and-limits.md)

[English](../en/chat-features.md)
