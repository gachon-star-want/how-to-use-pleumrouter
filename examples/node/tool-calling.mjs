// Function calling: the model asks for a tool, we run it and send the result back.
import OpenAI from "openai";

const MODEL = "gpt-5.5";
if (!process.env.PLEUM_API_KEY) {
  console.error("Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx");
  process.exit(1);
}

const client = new OpenAI({
  apiKey: process.env.PLEUM_API_KEY,
  baseURL: "https://apirouter.pleum.ai/v1",
});


// Fake data. Replace with a real lookup.
const getWeather = ({ city }) => ({ city, temp_c: 21, sky: "clear" });

const tools = [
  {
    type: "function",
    function: {
      name: "get_weather",
      description: "Get the current weather for a city.",
      parameters: {
        type: "object",
        properties: { city: { type: "string" } },
        required: ["city"],
      },
    },
  },
];
const messages = [{ role: "user", content: "What is the weather in Seoul?" }];

const first = await client.chat.completions.create({ model: MODEL, messages, tools });
const reply = first.choices[0].message;
if (!reply.tool_calls?.length) {
  console.log(reply.content);
  process.exit(0);
}

messages.push(reply);
for (const call of reply.tool_calls) {
  const args = JSON.parse(call.function.arguments);
  messages.push({ role: "tool", tool_call_id: call.id, content: JSON.stringify(getWeather(args)) });
}

const final = await client.chat.completions.create({ model: MODEL, messages, tools });
console.log(final.choices[0].message.content);
