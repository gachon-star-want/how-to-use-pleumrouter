// Vercel AI SDK with the pleumrouter-ai-sdk-provider package.
import { generateText } from "ai";
import { pleum } from "pleumrouter-ai-sdk-provider";

const MODEL = "gpt-5.5";
if (!process.env.PLEUM_API_KEY) {
  console.error("Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx");
  process.exit(1);
}

// pleum() reads PLEUM_API_KEY from the environment.
const { text, usage } = await generateText({
  model: pleum(MODEL),
  prompt: "Hello",
});
console.log(text);
console.log(usage);
