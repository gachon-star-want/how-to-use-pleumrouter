# MCP server

This page shows how to connect the official PleumRouter MCP server to an AI tool. You can then check balance, models and usage, and generate images, video and speech from inside the tool.

> Official docs: https://router.pleum.ai/docs/integrations/mcp

## What do I need?

You need an AI tool that supports MCP (Model Context Protocol), such as Claude Code, and a `plm_` key from the [API keys](https://router.pleum.ai/keys) page. Model search, pricing lookup and cost estimates work without a key.

## How do I add it to Claude Code?

The server address is `https://mcp.pleum.ai/mcp`.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx

claude mcp add --transport http pleum https://mcp.pleum.ai/mcp \
  --header "Authorization: Bearer $PLEUM_API_KEY"
```

## How do I add it to other MCP clients?

Add this entry to `mcpServers` in the client settings. The settings file and format can differ by client. The key is stored in plain text, so do not commit it.

```json
{
  "mcpServers": {
    "pleum": {
      "url": "https://mcp.pleum.ai/mcp",
      "headers": { "Authorization": "Bearer plm_xxxxxxxxxxxxxxxx" }
    }
  }
}
```

## Which tools does it provide?

| Tool | What it does | Auth |
|---|---|---|
| `list_models` | Search the model catalog | none |
| `get_model` | Model pricing and per-provider detail | none |
| `estimate_cost` | Estimate cost from token counts (USD, token-billed models) | none |
| `get_credits` | Credit balance | required |
| `get_usage` | Usage report by period | key with `usage:read` |
| `generate_image` | Generate images | required |
| `generate_video` | Submit a video job (async) | required |
| `get_job` | Job status and results | required |
| `generate_speech` | Text to speech | required |

## What about cost and storage?

`generate_*` tools bill the key you pass. `generate_image` and `generate_video` have `enhance_prompt` on by default, which adds one prompt rewrite billed at text-token rates. Pass `false` to turn it off. Generated images, videos and audio stay at their URLs for 30 days. 3D result URLs returned by `get_job` are different: downloading needs your API key, and they expire after 24 hours. The server is stateless: your key is used per request and not stored.

## How do I check that it works?

Ask your AI tool "what is my credit balance?" and see that it calls `get_credits`. You can also test with JSON-RPC without an MCP client.

```bash
curl -X POST https://mcp.pleum.ai/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{
        "protocolVersion":"2025-03-26","capabilities":{},
        "clientInfo":{"name":"curl","version":"0"}}}'
```

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx

curl -X POST https://mcp.pleum.ai/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{
        "name":"get_credits","arguments":{}}}'
```

## Can I generate an image with a direct call?

Yes. This request is billed.

```bash
curl -X POST https://mcp.pleum.ai/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{
        "name":"generate_image","arguments":{
          "model":"seedream-5-0-260128",
          "prompt":"a neon-lit alley in the rain, cinematic"}}}'
```

## What are the common errors?

| Symptom | Fix |
|---|---|
| Only tools that need auth fail | Check the `Authorization: Bearer` header and the key. |
| `get_usage` fails | Check that the key has the `usage:read` scope. |
| Generation fails for balance reasons | Check your credits and the key's budget. |
| No video result right away | This is expected. Video is async, so poll with `get_job`. |

[한국어](../../ko/tools/mcp.md)
