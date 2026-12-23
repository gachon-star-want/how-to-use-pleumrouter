# Connect Claude Desktop to PleumRouter

In the Claude desktop app's Developer Mode, **Configure Third-Party Inference** takes a gateway address and key, and the app then calls models through PleumRouter. You do not sign in with an Anthropic account this way.

> Official docs: https://router.pleum.ai/docs/cookbook/claude-desktop

## What do you need?

The Claude Desktop app, a `plm_` [API key](https://router.pleum.ai/keys), and credits. A key used only by this app is easy to revoke.

## Can the pleum CLI do it in one step?

No. This app is configured through its own form, not a config file. `pleum wire claude` edits Claude Code's `~/.claude/settings.json` and does not fill in this form. For the terminal tool, see [Claude Code](claude-code.md).

## How do you set it up?

1. In the app choose **Help** → **Troubleshooting** → **Enable Developer Mode**. On Mac it is in the top menu bar; on Windows it is in the ☰ menu at the top left of the sign-in screen. Do not sign in with an Anthropic account.
2. Open **Developer** → **Configure Third-Party Inference** and enter the values below. Do not add `/v1` or a trailing `/`. Leave the OIDC fields blank.

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

3. Click **Apply Changes** (Apply locally in some versions). The app restarts. If a button offers to continue with the gateway, choose it.

## How do you check that it works?

Send a short message in the app. A reply means success, and the request appears in [Usage](https://router.pleum.ai/usage). If the app fails, test the same endpoint from a terminal first.

```bash
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# Same endpoint the app uses. A normal reply means the key and credits work.
curl https://apirouter.pleum.ai/v1/messages \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-sonnet-5","max_tokens":64,"messages":[{"role":"user","content":"hi"}]}'
```

## How do you choose models?

If there is a model field, enter a [catalog](https://router.pleum.ai/models) ID such as `claude-sonnet-5` or `claude-opus-5-5`. Other makers' models connect too, but Anthropic does not support that combination.

## What behaves differently?

| Feature | Status |
|---|---|
| Streaming, tool calling | Supported (`/v1/messages`) |
| Image input | When the model supports it |
| SSH, Remote Control | Not offered in gateway mode |
| Web fetching (WebFetch) | If blocked, add the host under Allowed egress hosts |
| Features tied to a Claude account | May not be available |

## How do you undo it?

Revoke the app's key on the [keys page](https://router.pleum.ai/keys), and no more calls can be made with it. The official docs do not describe how to remove the gateway settings from the app, so check the Configure Third-Party Inference screen.

## Common errors

| Symptom | Fix |
|---|---|
| No Gateway option | Turn on Developer Mode, fully quit the app (Cmd+Q on Mac) and reopen it |
| Connection error | Check that the base URL is exactly `https://apirouter.pleum.ai` |
| 401 | Credential kind Static API key, scheme bearer, key starting with `plm_` |
| model not found | Check the catalog ID. If you also see 402, check credits and the key budget |
| Sign-in screen after reopening | Choose to continue with the gateway. If the settings are gone, enter them again |

[한국어](../../ko/tools/claude-desktop.md)
