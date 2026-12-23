// List catalog model ids. Usage: node list-models.mjs [FILTER]

if (!process.env.PLEUM_API_KEY) {
  console.error("Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx");
  process.exit(1);
}

const res = await fetch("https://apirouter.pleum.ai/v1/models", {
  headers: { Authorization: `Bearer ${process.env.PLEUM_API_KEY}` },
});
if (!res.ok) {
  console.error(`HTTP ${res.status}: ${await res.text()}`);
  process.exit(1);
}

const needle = (process.argv[2] ?? "").toLowerCase();
for (const model of (await res.json()).data) {
  if (model.id.toLowerCase().includes(needle)) console.log(`${model.id}\t${model.modality ?? ""}`);
}
