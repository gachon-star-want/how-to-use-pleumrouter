// JSON that follows a schema (response_format json_schema).
import OpenAI from "openai";

const MODEL = "gpt-5.4-mini";
if (!process.env.PLEUM_API_KEY) {
  console.error("Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx");
  process.exit(1);
}

const client = new OpenAI({
  apiKey: process.env.PLEUM_API_KEY,
  baseURL: "https://apirouter.pleum.ai/v1",
});


const schema = {
  type: "object",
  properties: {
    name: { type: "string" },
    age: { type: "integer" },
    city: { type: "string" },
  },
  required: ["name", "age", "city"],
  additionalProperties: false,
};

const response = await client.chat.completions.create({
  model: MODEL,
  messages: [{ role: "user", content: "Jane Doe is 31 and lives in Seoul." }],
  response_format: { type: "json_schema", json_schema: { name: "person", strict: true, schema } },
});
console.log(JSON.parse(response.choices[0].message.content));
