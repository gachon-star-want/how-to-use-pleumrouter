# Connect Claude Code or Codex if you have never used a terminal

This page connects Claude Code or Codex to PleumRouter with the `pleum` CLI, assuming no terminal knowledge. You do not edit any config file.

> Official docs: https://router.pleum.ai/docs/cli · https://router.pleum.ai/docs/cookbook/claude-code · https://router.pleum.ai/docs/cookbook/codex

## What do I need?

- A PleumRouter account and credits. Finish sign-up in [Getting started](getting-started.md) first.
- A computer (macOS, Windows or Linux)
- Node.js 18 or later
- Claude Code or Codex

You do not need to create an API key first. On the first run, the CLI issues a key for coding agents under your account. Usage is deducted from PleumRouter credits. It is separate from a Claude or ChatGPT subscription.

## How do I open a terminal?

A terminal is a window where you type commands.

- **macOS**: press `Command + Space`, type `Terminal`, press Enter.
- **Windows**: open the Start menu, type `PowerShell`, run it.
- **Linux**: run `Terminal` from your app list.

Paste the lines in the grey boxes one at a time and press Enter. Lines that start with `#` are notes. You do not need to type them.

## Step 1: do I have Node.js?

```bash
node --version
npm --version
```

If you see version numbers and Node.js is 18 or later, continue. If you see `command not found` or similar, install it from https://nodejs.org, then close and reopen the terminal.

## Step 2: how do I install the coding agent?

Install only the one you want.

Claude Code:

```bash
# macOS / Linux / WSL
curl -fsSL https://claude.ai/install.sh | bash
```

```powershell
# Windows PowerShell
irm https://claude.ai/install.ps1 | iex
```

Codex:

```bash
npm install -g @openai/codex
```

## Step 3: how do I install the pleum CLI and log in?

```bash
npm install -g pleumrouter
pleum login
```

`pleum login` opens your browser. Log in to PleumRouter, click `Approve & Connect`, then return to the terminal. On a server without a browser, use `pleum login --device`. The CLI is in English by default. `pleum lang ko` switches it to Korean.

## Step 4: how do I run it?

The agent can read and edit files in the current folder. Practice in an empty folder first. Of the last two lines, run only the one for the agent you installed.

```bash
mkdir my-first-project
cd my-first-project

pleum claude    # Claude Code
pleum codex     # Codex
```

Then ask in plain language, for example `Create hello.py and run it`. When the agent asks to edit a file or run a command, read it before you allow it. Type `/exit` to quit.

Typing only `pleum` opens a menu you move through with arrow keys. Pick an agent, then pick `Anthropic official models` (`OpenAI official models` for Codex) or `Choose my model (beta)`. Start with the official models.

## How do I know it is connected?

- In Claude Code, type `/status` and check that the base URL is `https://apirouter.pleum.ai`.
- Send one request, then check that usage appears under [Activity](https://router.pleum.ai/usage).
- Run `pleum balance` in the terminal to see your balance.

## What if I get stuck?

| Symptom | Fix |
|---|---|
| `pleum: command not found` | Open a new terminal. If it persists, check that the npm global bin folder is on your PATH |
| Claude Code warns about an auth conflict | Run `/logout` once inside Claude Code and restart it |
| 401 error | Run `pleum login` again, then restart with `pleum claude` or `pleum codex` |
| 402 error | Check your balance on the [Billing page](https://router.pleum.ai/billing), or the key's limits |

More cases: [Troubleshooting](troubleshooting.md). Tool pages: [pleum CLI](tools/cli.md), [Claude Code](tools/claude-code.md), [Codex](tools/codex.md).

## How do I keep costs under control?

A coding agent calls the model many times for one task. Set daily, weekly or monthly limits on the key the CLI uses, on the [API Keys page](https://router.pleum.ai/keys). See [Cost control](cost-control.md).

[한국어](../ko/for-beginners.md)
