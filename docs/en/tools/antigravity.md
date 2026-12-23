# Connect Antigravity CLI (agy) to PleumRouter

Put the terminal tool Antigravity CLI (`agy`) in Gemini API mode and point `GOOGLE_GEMINI_BASE_URL` at PleumRouter. This page is not about the desktop IDE. It uses Gemini models.

> Official docs: https://router.pleum.ai/docs/cookbook/antigravity

## What do you need?

`agy`, a `plm_` [API key](https://router.pleum.ai/keys), and credits. For Google's Gemini CLI, see [its own page](gemini-cli.md).

```bash
# macOS · Linux (then open a new terminal)
curl -fsSL https://antigravity.google/cli/install.sh | bash

# Windows PowerShell
irm https://antigravity.google/cli/install.ps1 | iex

agy --version
```

## What is the fastest way?

`pleum launch agy` merges `modelProvider` (and `model` with `--model`) into `~/.gemini/antigravity-cli/settings.json` and attaches the address and key for this run only. Your values are restored on exit, and a change left by an abnormal exit is restored the next time you run `pleum`. See the [CLI manual](cli.md).

```bash
npm i -g pleumrouter
pleum login          # sign in with the browser
pleum launch agy     # edits settings.json while agy runs, restores it on exit
pleum launch agy --model gemini-3.8-flash
```

To keep the setup, use `pleum wire agy` (needs zsh or bash).

## How do you set it up by hand?

**A key in an environment variable alone is ignored.** `settings.json` must contain `"modelProvider": "gemini"`.

macOS and Linux:

```bash
# settings.json: create it if missing; if it already exists, add only "modelProvider": "gemini" and keep the rest
mkdir -p ~/.gemini/antigravity-cli
[ -f ~/.gemini/antigravity-cli/settings.json ] || echo '{ "modelProvider": "gemini" }' > ~/.gemini/antigravity-cli/settings.json

export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# GOOGLE_GEMINI_BASE_URL is the origin WITHOUT /v1beta — agy appends /v1beta itself.
export GEMINI_API_KEY="$PLEUM_API_KEY"
export GOOGLE_GEMINI_BASE_URL="https://apirouter.pleum.ai"
agy --model gemini-3.8-flash --effort low
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\antigravity-cli" | Out-Null
# settings.json: create it if missing; if it already exists, add only "modelProvider": "gemini" and keep the rest
$settings = "$HOME\.gemini\antigravity-cli\settings.json"
if (-not (Test-Path $settings)) { Set-Content -Path $settings -Value '{ "modelProvider": "gemini" }' }

$env:PLEUM_API_KEY = "plm_xxxxxxxxxxxxxxxx"
$env:GEMINI_API_KEY = $env:PLEUM_API_KEY
$env:GOOGLE_GEMINI_BASE_URL = "https://apirouter.pleum.ai"
agy --model gemini-3.8-flash --effort low
```

`export` and `$env:` last only in that terminal.

## How do you check that it works?

A reply to one prompt means success.

```bash
cd your-project
agy
```

## How do you choose models?

Use a Gemini model listed by `agy models`. `pleum launch agy --model` accepts only verified Gemini models. The current CLI list is `gemini-4-argon`, `gemini-3.8-flash`, `gemini-3.7-flash`, `gemini-3.6-flash` and `gemini-3.1-pro-preview`, and your installed `agy` version must know the model too. Other models are rejected with an error. See `agy --help` for `--effort` values.

## What is supported?

Streaming and function calling work. `:countTokens` returns an estimate.

## How do you undo it?

`launch` restores itself. Otherwise run the commands below, and if you set it up by hand, remove `modelProvider` from `settings.json`.

```bash
pleum unwire agy     # if you used pleum wire
unset GEMINI_API_KEY GOOGLE_GEMINI_BASE_URL   # if you exported them
```

## Common errors

| Symptom | Fix |
|---|---|
| The key is ignored and it asks for Google sign-in | Add `modelProvider` to `settings.json` |
| `modelProvider is set to … environment variable is not set` | `export GEMINI_API_KEY` in the same terminal, or remove `modelProvider` |
| 404 | Remove `/v1beta` or `/v1` from the address |
| 401 | Check that `GEMINI_API_KEY` is a `plm_` key |
| `not recognized as a known model` | Use an ID from `agy models` |
| `Antigravity does not support this model through its Gemini API mode` | Choose one of the verified Gemini models above |
| Fails in a new terminal | `export` again, or use `pleum launch agy` |

[한국어](../../ko/tools/antigravity.md)
