# Connect Gemini CLI to PleumRouter

Point Gemini CLI's `GOOGLE_GEMINI_BASE_URL` at the PleumRouter root and give it a `plm_` key, and it calls through PleumRouter in Google's native format (`generateContent`, `/v1beta`).

> Official docs: https://router.pleum.ai/docs/cookbook/gemini

## What do you need?

Gemini CLI, a `plm_` [API key](https://router.pleum.ai/keys), and credits. If you use `agy`, see [Antigravity CLI](antigravity.md).

```bash
npm install -g @google/gemini-cli
gemini --version
```

## What is the fastest way?

`pleum launch gemini` sets the address and key for this run only. Without `--model` it follows Gemini CLI's own model setting. See the [CLI manual](cli.md).

```bash
npm i -g pleumrouter
pleum login            # sign in with the browser
pleum launch gemini --model gemini-3.8-flash
```

To keep the setup, use `pleum wire gemini` (needs zsh or bash). It adds a `gemini` function to your shell config and puts the variables in `~/.pleum/wire-env/gemini.env`.

## How do you set it up by hand?

The address is the root without `/v1beta`. Put the same key in `GEMINI_API_KEY` and `GOOGLE_API_KEY`.

```bash
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# GOOGLE_GEMINI_BASE_URL is the ROOT (no /v1beta) — Gemini CLI appends /v1beta itself.
export GOOGLE_GEMINI_BASE_URL="https://apirouter.pleum.ai"
export GEMINI_API_KEY="$PLEUM_API_KEY"
export GOOGLE_API_KEY="$PLEUM_API_KEY"

gemini
```

## How do you check that it works?

Ask one question and get a reply. If the CLI fails, call the same API directly.

```bash
# Same API format Gemini CLI uses. A normal reply means the key and credits work.
curl "https://apirouter.pleum.ai/v1beta/models/gemini-3.8-flash:generateContent" \
  -H "x-goog-api-key: $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contents":[{"parts":[{"text":"hi"}]}]}'
```

## How do you choose models?

Pass `--model` at launch, or switch inside the session as below. Look up IDs in the [catalog](https://router.pleum.ai/models).

```text
/model google/gemini-3.8-flash
```

## How do you undo it?

`launch` leaves nothing behind. Otherwise run the commands below and delete lines you added to your shell profile.

```bash
pleum unwire gemini    # if you used pleum wire
unset GOOGLE_GEMINI_BASE_URL GEMINI_API_KEY GOOGLE_API_KEY   # if you exported them
```

## Common errors

| Symptom | Fix |
|---|---|
| 401 | Check that the key starts with `plm_` and was exported in the same terminal |
| 404 | Check whether `GOOGLE_GEMINI_BASE_URL` ends in `/v1beta` or `/v1` |
| model not found | Check the ID with `GET https://apirouter.pleum.ai/v1/models` |
| 402 | Check credits and the key budget. See [errors and limits](../errors-and-limits.md) |

[한국어](../../ko/tools/gemini-cli.md)
