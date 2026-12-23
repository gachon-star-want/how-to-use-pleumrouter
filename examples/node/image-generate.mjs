// Image generation.
import OpenAI from "openai";

const MODEL = "seedream-5-0-260128";
if (!process.env.PLEUM_API_KEY) {
  console.error("Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx");
  process.exit(1);
}

const client = new OpenAI({
  apiKey: process.env.PLEUM_API_KEY,
  baseURL: "https://apirouter.pleum.ai/v1",
});


const result = await client.images.generate({
  model: MODEL,
  prompt: "A red panda coding at a tiny laptop, watercolor style",
  response_format: "url",
});
console.log(result.data[0].url);
