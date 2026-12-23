// One chat completion.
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


const response = await client.chat.completions.create({
  model: MODEL,
  messages: [{ role: "user", content: "Hello" }],
});
console.log(response.choices[0].message.content);
console.log(response.usage);
