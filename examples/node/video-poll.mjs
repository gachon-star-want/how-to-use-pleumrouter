// Video generation is async: submit a job, then poll GET /v1/jobs/{job_id}.
import { randomUUID } from "node:crypto";
import { writeFile } from "node:fs/promises";

const MODEL = "dreamina-seedance-2-0-260128";
if (!process.env.PLEUM_API_KEY) {
  console.error("Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx");
  process.exit(1);
}

const BASE = "https://apirouter.pleum.ai/v1";
const HEADERS = { Authorization: `Bearer ${process.env.PLEUM_API_KEY}` };

async function api(path, init) {
  const res = await fetch(`${BASE}${path}`, init);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res;
}

// Reuse the same Idempotency-Key when you retry one request, so it is not submitted twice.
const submit = await api("/video/generations", {
  method: "POST",
  headers: {
    ...HEADERS,
    "Content-Type": "application/json",
    "Idempotency-Key": process.env.IDEMPOTENCY_KEY ?? randomUUID(),
  },
  body: JSON.stringify({
    model: MODEL,
    prompt: "A drone shot flying over a misty mountain valley at sunrise",
    duration_seconds: 5,
    resolution: "480p",
  }),
});
const { job_id } = await submit.json();
console.log("job_id:", job_id);

let job;
do {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  job = await (await api(`/jobs/${job_id}`, { headers: HEADERS })).json();
} while (job.status === "processing");

if (job.status !== "succeeded") {
  console.error(job.status, job.error);
  process.exit(1);
}
console.log(job.result_url);
// A /content URL needs the API key that submitted the job.
if (job.result_url.includes(`/jobs/${job_id}/content`)) {
  const video = await api(`/jobs/${job_id}/content`, { headers: HEADERS });
  await writeFile("result.mp4", Buffer.from(await video.arrayBuffer()));
  console.log("saved result.mp4");
}
