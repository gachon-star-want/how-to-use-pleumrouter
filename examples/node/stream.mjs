// Streaming chat completion.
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


const stream = await client.chat.completions.create({
  model: MODEL,
  messages: [{ role: "user", content: "Explain SSE in three sentences." }],
  stream: true,
});
for await (const chunk of stream) {
  // The last chunk carries usage and has no choices.
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
process.stdout.write("\n");
