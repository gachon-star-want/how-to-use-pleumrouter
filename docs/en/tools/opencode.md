# Connect OpenCode to PleumRouter

Add PleumRouter to OpenCode as an OpenAI-compatible custom provider and pick models from the catalog. The manual setup uses Chat Completions (`/v1/chat/completions`).

> Official docs: https://router.pleum.ai/docs/cookbook/opencode

## What do you need?

OpenCode, a `plm_` [API key](https://router.pleum.ai/keys), and credits.

```bash
curl -fsSL https://opencode.ai/install | bash   # macOS · Linux
# or: npm install -g opencode-ai
opencode --version
```

## What is the fastest way?

`pleum launch opencode` injects the provider for this run only and leaves your `opencode.json` alone. See the [CLI manual](cli.md).

```bash
npm i -g pleumrouter
pleum login              # sign in with the browser
pleum launch opencode    # temporary provider config for this run only
pleum launch opencode --model gpt-5.5
```

It differs from the manual setup:

- For this run it overrides the `openai` provider ID with PleumRouter and enables only that provider (using the Responses API). Models appear as `openai/<id>`.
- The default starting model is `deepseek-flash`. If you saved a default model for OpenCode under Settings in the `pleum` menu, it starts with that one.
- Recommended models are added to OpenCode's favorites (`model.json`) and stay there.

To keep the setup, run `pleum wire opencode --model gpt-5.5`, or run `pleum wire` with no arguments and choose which models to register in the Agent setup menu. It writes `~/.config/opencode/opencode.json` and `~/.local/share/opencode/auth.json`.

## How do you set it up by hand?

Add a provider block to `opencode.json`. Use `./opencode.json` for one project or `~/.config/opencode/opencode.json` for all.

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "pleum/gpt-5.5",
  "provider": {
    "pleum": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "PleumRouter",
      "options": {
        "baseURL": "https://apirouter.pleum.ai/v1",
        "apiKey": "{env:PLEUM_API_KEY}"
      },
      "models": {
        "gpt-5.5": {},
        "claude-sonnet-5": {},
        "gemini-3.8-flash": {}
      }
    }
  }
}
```

Export the key in your shell.

```bash
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"
```

Instead of the variable, you can run `/connect` in OpenCode → Other → provider ID `pleum` → paste the key. Then remove `apiKey` from the block. `/connect` stores only the key.

## How do you check that it works?

Pick a PleumRouter model in `/models`, send a prompt, and get a reply.

```bash
cd your-project
opencode

# inside OpenCode, pick a PleumRouter model
/models
```

## How do you choose models?

With the manual setup only IDs listed under `models` appear. Add IDs from the [catalog](https://router.pleum.ai/models). A top-level `model` of `pleum/<id>` sets the starting model. OpenCode 2 does not accept `opencode --model`, but `opencode run --model pleum/<id>` works. Adding `limit.context` and `limit.output` per model makes compaction happen at the right time. The desktop app and IDE extensions read the same file.

## How do you undo it?

`launch` leaves no config behind (except favorites). If you used `wire`, run the command below. If you edited by hand, remove `provider.pleum` and the `model` value. A key saved with `/connect` is the `pleum` entry in `auth.json`.

```bash
pleum unwire opencode   # if you used pleum wire
```

## Common errors

| Symptom | Fix |
|---|---|
| 401 | Check `echo $PLEUM_API_KEY`. If you used `/connect`, check `opencode auth list` |
| 404 | `baseURL` ends at `/v1`; do not append `/chat/completions` |
| Model missing from the list | List the ID under `models`, keep the provider ID `pleum`, and restart OpenCode |
| model not found | Check the ID with `GET https://apirouter.pleum.ai/v1/models` |
| `Model is not an active coding model` | Give `pleum launch opencode --model` a text chat model ID from `pleum models` |

[한국어](../../ko/tools/opencode.md)
