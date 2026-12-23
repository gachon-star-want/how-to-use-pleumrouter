# Connect Codex Desktop to PleumRouter

The Codex desktop app reads the same `~/.codex/config.toml` as the CLI, so adding the PleumRouter provider there connects it. The app cannot read variables you `export` in a shell, so the key goes inside the file.

> Official docs: https://router.pleum.ai/docs/cookbook/codex-desktop

## What do you need?

The [Codex app](https://developers.openai.com/codex/app), a `plm_` [API key](https://router.pleum.ai/keys), and credits. Codex inside the ChatGPT desktop app uses the same config file.

## What is the fastest way?

One `pleum wire codex` creates or reuses the CLI key (`pleum-desktop`) and writes it into the file. Then **fully** quit and reopen the app. See the [CLI manual](cli.md).

```bash
npm i -g pleumrouter
pleum login
pleum wire codex       # creates or reuses the CLI's plm_ key and edits ~/.codex/config.toml
```

The first run backs up the original as `config.toml.pleum.bak`. While connected, `model` (`gpt-6.1-sol`) and `model_provider` hold PleumRouter values.

## How do you set it up by hand?

Put this in the file in your home folder and replace the key. It is not a `.codex/config.toml` inside a project.

```toml
# macOS · Linux: ~/.codex/config.toml
# Windows:       C:\Users\<you>\.codex\config.toml
model = "gpt-5.5"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"
wire_api = "responses"
supports_websockets = false

[model_providers.pleum.http_headers]
Authorization = "Bearer plm_xxxxxxxxxxxxxxxx"
```

If you would rather not keep the key in the file, use `env_key = "PLEUM_API_KEY"` in the provider block instead of `http_headers`, and register the variable where the app can see it.

```bash
# only if you use env_key = "PLEUM_API_KEY" instead of http_headers
launchctl setenv PLEUM_API_KEY plm_xxxxxxxxxxxxxxxx   # macOS (lost on reboot)
setx PLEUM_API_KEY plm_xxxxxxxxxxxxxxxx               # Windows
```

## How do you check that it works?

Fully quit, reopen and send one prompt. A reply plus a request in [Usage](https://router.pleum.ai/usage) means success.

## How do you choose models?

Put a [catalog](https://router.pleum.ai/models) ID in `model` and reopen the app. Other makers' models connect too, but tool-calling quality varies.

## What is supported?

The same as [Codex CLI](codex.md). Only function tools are converted, built-in tools (web_search etc.) and the WebSocket transport are not supported, and server compact returns 501.

## How do you undo it?

If you used `wire`, run the command below and reopen the app. If you edited by hand, delete the lines you added, including the key.

```bash
pleum unwire codex   # restores the model and model_provider you had before
```

## Common errors

| Symptom | Fix |
|---|---|
| 401 | The app cannot read shell `export` lines. Use `http_headers`, or register the variable as above, then reopen |
| No effect | Check the app fully quit (Dock, tray) and that you edited the file in your home folder |
| 404 | Check that `base_url` is `https://apirouter.pleum.ai/v1` |
| model not found | Check the ID with `GET https://apirouter.pleum.ai/v1/models` |
| Connection keeps dropping | Check that `supports_websockets = false` is present |
| `Model metadata ... not found` warning | The ID is not in the built-in list, so defaults are used. It works, but values such as context length are defaults |

[한국어](../../ko/tools/codex-desktop.md)
