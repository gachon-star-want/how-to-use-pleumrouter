# Connect Codex CLI to PleumRouter

Set PleumRouter's Responses API (`/v1/responses`) as Codex CLI's model provider and you can use Codex with model IDs from the catalog. Codex speaks only the Responses API, so `wire_api = "responses"` is required.

> Official docs: https://router.pleum.ai/docs/cookbook/codex

## What do you need?

Codex CLI, a `plm_` [API key](https://router.pleum.ai/keys), and credits. For the desktop app, see [Codex Desktop](codex-desktop.md).

```bash
npm i -g @openai/codex
codex --version
```

## What is the fastest way?

`pleum launch codex` passes the provider settings for this run only and leaves `~/.codex` alone, so your sessions and settings stay. See the [CLI manual](cli.md).

```bash
npm i -g pleumrouter
pleum login            # sign in with the browser
pleum launch codex     # applies the PleumRouter provider for this run only
```

To keep the setup, use `pleum wire codex`. It writes `model = "gpt-6.1-sol"`, the provider block and the CLI's `plm_` key (`pleum-desktop`) into `~/.codex/config.toml`.

## How do you set it up by hand?

Edit `~/.codex/config.toml` in your home folder, not a file inside a project.

```toml
# ~/.codex/config.toml  (Windows: C:\Users\<you>\.codex\config.toml)
model = "gpt-5.5"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # stops at /v1 — Codex appends /responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"
supports_websockets = false
```

Pass the key through an environment variable.

```bash
# macOS · Linux (add to ~/.zshrc or ~/.bashrc)
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# Windows (user-wide, then fully restart Codex)
setx PLEUM_API_KEY "plm_xxxxxxxxxxxxxxxx"
```

## How do you check that it works?

A reply to one prompt means success. The request also appears in [Usage](https://router.pleum.ai/usage).

```bash
cd your-project
codex
```

## How do you choose models?

Put a [catalog](https://router.pleum.ai/models) ID in `model` or `--model`. Add `@provider`, such as `@openai`, to use only that provider. Without `--model`, `pleum launch codex` follows Codex's own model setting. Set reasoning effort with `model_reasoning_effort` (`low` `medium` `high` `xhigh`); it applies where the model supports it. Other makers' models connect too, but tool-calling quality varies.

```bash
pleum launch codex --model gpt-5.5
pleum launch codex --model gpt-5.5 -- --sandbox workspace-write   # arguments after -- go to Codex
```

## What is not supported?

| Feature | Status |
|---|---|
| Streaming, image input, reasoning effort | Supported (where the model supports it) |
| Tool calling | Only `function` tools are converted; others are skipped |
| Built-in tools (web_search etc.) | Not supported. Use an MCP server or a shell tool |
| Server compact (`/v1/responses/compact`) | Returns 501. Use Codex's local compact |
| WebSocket transport | Not supported. `supports_websockets = false` |

## How do you undo it?

`pleum launch` saves nothing. If you used `wire`, run the command below. If you edited by hand, delete the `model_provider` line and the `[model_providers.pleum]` block.

```bash
pleum unwire codex   # restores the model and model_provider you had before
```

## Common errors

| Symptom | Fix |
|---|---|
| 401 | Check that `PLEUM_API_KEY` is not empty. On Windows, open a new terminal and app after `setx` |
| 404 | Check that `base_url` is `https://apirouter.pleum.ai/v1` |
| model not found | Get the exact ID from `GET https://apirouter.pleum.ai/v1/models` |
| `Model metadata ... not found` warning | The ID is not in Codex's built-in list, so defaults are used. It works, but values such as context length are defaults |
| Keeps reconnecting | Add `supports_websockets = false` |
| Config is ignored | Make sure it is `~/.codex/config.toml` in your home folder |

[한국어](../../ko/tools/codex.md)
