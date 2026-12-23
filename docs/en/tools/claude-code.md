# Connect Claude Code to PleumRouter

Point Claude Code's `ANTHROPIC_BASE_URL` at PleumRouter and it calls models through PleumRouter in its native Anthropic Messages format (`/v1/messages`). No local proxy is needed, and usage is charged to PleumRouter credits.

> Official docs: https://router.pleum.ai/docs/cookbook/claude-code

## What do you need?

Claude Code, an [API key](https://router.pleum.ai/keys) that starts with `plm_`, and credits. For the desktop app, see [Claude Desktop](claude-desktop.md).

```bash
# macOS · Linux · WSL
curl -fsSL https://claude.ai/install.sh | bash

# Windows PowerShell
irm https://claude.ai/install.ps1 | iex

# or with npm (needs Node.js)
npm install -g @anthropic-ai/claude-code

claude --version
```

## What is the fastest way?

With the pleum CLI you connect for one run without touching any config file. The CLI creates the key. See the [CLI manual](cli.md).

```bash
npm i -g pleumrouter
pleum login            # sign in with the browser
pleum launch claude    # runs Claude Code pointed at PleumRouter
```

To keep the setup, use `pleum wire claude`. It merges the address, key, `API_TIMEOUT_MS` and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` into `~/.claude/settings.json` and removes the `ANTHROPIC_API_KEY` entry. Without a model it also removes the file's `model` value; `pleum unwire claude` restores the original.

## How do you set it up by hand?

Use either your shell profile (`~/.zshrc`, `~/.bashrc`) or `~/.claude/settings.json`. `.env` files are not read. If a variable is in both, `settings.json` wins.

Shell profile (save, then open a new terminal):

```bash
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# ANTHROPIC_BASE_URL is the origin WITHOUT /v1 — Claude Code appends /v1/messages itself.
export ANTHROPIC_BASE_URL="https://apirouter.pleum.ai"
export ANTHROPIC_AUTH_TOKEN="$PLEUM_API_KEY"
export ANTHROPIC_API_KEY=""   # must be explicitly empty
```

`~/.claude/settings.json` (applies to every project):

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://apirouter.pleum.ai",
    "ANTHROPIC_AUTH_TOKEN": "plm_xxxxxxxxxxxxxxxx",
    "ANTHROPIC_API_KEY": "",
    "API_TIMEOUT_MS": "3000000"
  }
}
```

If you ever signed in with a Claude account, run `/logout` once in Claude Code and restart it.

## How do you check that it works?

`/status` should show the two lines below. If `Login method` shows a Claude account, the environment variables did not reach the session. Requests also appear in [Usage](https://router.pleum.ai/usage).

```text
cd your-project
claude

> /status
Auth token: ANTHROPIC_AUTH_TOKEN
Anthropic base URL: https://apirouter.pleum.ai
```

## How do you choose models?

If you set nothing, Claude Code uses its default Claude model IDs. To change, pass `--model` or put [catalog](https://router.pleum.ai/models) IDs in the slot variables.

```bash
# one run, one model
pleum launch claude --model claude-sonnet-5

# Optional slot variables (catalog IDs from router.pleum.ai/models)
export ANTHROPIC_DEFAULT_OPUS_MODEL="claude-opus-5-5"
export ANTHROPIC_DEFAULT_SONNET_MODEL="claude-sonnet-5[1m]"   # [1m] = 1M context
export ANTHROPIC_DEFAULT_HAIKU_MODEL="claude-haiku-4-5"
export ANTHROPIC_DEFAULT_FABLE_MODEL="claude-fable-5-1"
export CLAUDE_CODE_SUBAGENT_MODEL="claude-sonnet-5"
```

- Add `-latest` to an ID to get the newest release of that family.
- Add `@provider`, such as `@anthropic`, to use only that provider. This turns off automatic fallback. See [routing](../routing.md).
- For a 1M-context model, without `[1m]` Claude Code assumes 200K.
- `pleum launch claude --model` changes the main model; ordinary sub-agents run on the Sonnet slot.
- `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1` adds the whole catalog to `/model`.
- Non-Claude models connect too, but tool-calling quality varies.

## What is not supported or only partly supported?

- Extended thinking: it runs and is billed, but the content is not shown.
- `/v1/messages/count_tokens`: returns an estimate.
- Fast mode (`/fast`): can be requested only when pinned with `claude-opus-5-5@anthropic`, and is billed at a higher rate. See [pricing](https://router.pleum.ai/docs/pricing).
- Remote Control and voice input: off when connected through a gateway.

For CI, see [GitHub Actions](github-actions.md).

## How do you undo it?

`pleum launch` leaves nothing to undo. Otherwise run the commands below and delete any lines you added to your shell profile or `settings.json`.

```bash
pleum unwire claude                        # if you used pleum wire
unset ANTHROPIC_BASE_URL ANTHROPIC_AUTH_TOKEN ANTHROPIC_API_KEY   # if you exported them
```

## Common errors

| Symptom | Fix |
|---|---|
| A login screen appears | Put `ANTHROPIC_AUTH_TOKEN` in your shell or the `env` block of `~/.claude/settings.json`. A project's `.claude/settings.json` applies only after the first-run wizard |
| Auth-conflict warning | Run `/logout` and restart. Override an old `ANTHROPIC_API_KEY` in your shell with an empty value |
| 404 `/v1/v1/messages` | Remove `/v1` from `ANTHROPIC_BASE_URL` |
| 401 | Check `Auth token` in `/status`, and that the line defining the key comes before the line using it |
| model not found | Put an exact catalog ID in the slot variable |
| Long tasks are cut off | Set `API_TIMEOUT_MS` to `3000000` |
| Changes have no effect | Close Claude Code and the terminal, then open new ones |

[한국어](../../ko/tools/claude-code.md)
