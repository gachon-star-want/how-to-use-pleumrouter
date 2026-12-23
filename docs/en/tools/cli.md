# pleum CLI manual

`pleum` is the official CLI that runs coding agents through PleumRouter and lets you chat, browse models and check your balance in the terminal. The package is `pleumrouter`; the command is `pleum`.

> Official docs: https://router.pleum.ai/docs/cli

## What do you need?

Node.js 18 or later and a PleumRouter account. Requests are charged to credits. See [billing](../billing.md).

## How do you install it?

Use the one-line installer or a package manager.

```bash
# one-line installer (wraps a global npm install)
curl -fsSL https://router.pleum.ai/install | sh

# or with a package manager
npm install -g pleumrouter
bun install -g pleumrouter

# run without installing
npx pleumrouter --help
```

## What is the fastest start?

Log in, then run an agent. If you are not logged in on the first run, the CLI starts the browser login.

```bash
pleum login              # sign in with the browser
pleum claude             # run Claude Code through PleumRouter
pleum run gpt-5.4-mini   # chat in the terminal
```

## What happens when you run `pleum` with no arguments?

In a terminal it opens a menu. In a pipe it prints help. The menu has:

- Run an agent: pick a supported tool and run it. For a missing tool it offers to install it (or shows the address for manual installs).
- Agent setup: the persistent setup menu, same as `pleum wire`.
- Chat with a model, Model list, Balance
- Settings: language, default models, credit workspace, log in/out, CLI update, shell completion

Move with the arrow keys (or `j`/`k`), select with Enter, leave with Esc or `q`. For Claude Code, Codex, Antigravity, Gemini CLI, Qwen Code and Copilot CLI it asks whether to use the official models or choose your own (beta).

## How does login work?

You approve in the browser and the session is saved to `~/.pleum/config.json`. Use `--device` when no browser is available. You can also sign out the "Pleum CLI" entry under login sessions in the web settings.

```bash
pleum login            # browser login
pleum login --device   # no browser (SSH, CI): enter the shown code at router.pleum.ai/device
pleum logout           # revoke the session and delete local tokens
```

The CLI does not authenticate with the `PLEUM_API_KEY` environment variable. For automation where no person can approve a login, call the API directly.

## How do you run an agent? (`launch`)

`pleum launch <tool>` starts the tool with settings for that run only. Install the tool first. Set a model with `--model` (`-m`). Arguments after `--` go to the tool.

```bash
pleum launch                               # agent picker (in a pipe: list of tools and install status)
pleum claude                               # same as: pleum launch claude
pleum codex                                # same as: pleum launch codex
pleum agy                                  # same as: pleum launch agy (alias: antigravity)
pleum opencode                             # same as: pleum launch opencode
pleum launch claude --model claude-sonnet-5
pleum launch codex --model gpt-5.5 -- --sandbox workspace-write   # arguments after -- go to the tool
```

| Tool names | How they connect |
|---|---|
| `claude` `codex` `opencode` `gemini` `qwen` `copilot` `aider` `goose` `openhands` `omp` `hermes` `minimax` `mimo` `openclaw` `plandex` `interpreter` | Environment variables and arguments (this run only) |
| `pi` `crush` | Isolated homes `~/.pleum/pi-home`, `~/.pleum/crush-home` |
| `agy` | Edits `~/.gemini/antigravity-cli/settings.json` temporarily and restores it on exit |

Aliases: `antigravity`→`agy`, `picode`→`pi`, `ohmypi`, `oh-my-pi`→`omp`, `qwencode`, `qwen-code`→`qwen`, `minimax-code`, `mcode`→`minimax`, `mimocode`, `mimo-code`→`mimo`, `open-interpreter`→`interpreter`.

On the first run the CLI creates a `plm_` key named `pleum-desktop` and stores it in `~/.pleum/wire.json`. `launch` and `wire` share this key.

Without `--model`, Claude Code, Gemini CLI, Antigravity CLI, Qwen Code, Copilot CLI and Codex do not use a model saved in the menu. Claude Code, Codex, Gemini CLI and Antigravity CLI follow the tool's own model setting. Qwen Code starts with `qwen3.8-max` and Copilot CLI with `deepseek-flash`.

## How do you keep the setup? (`wire` / `unwire`)

`pleum wire` writes PleumRouter settings into your user config files. After that, running `claude` or `codex` directly uses PleumRouter credits instead of your existing subscription or key. `pleum unwire` restores the settings.

```bash
pleum wire                            # in a terminal: opens the "Agent setup" menu
pleum wire claude codex               # write settings for both
pleum wire opencode --model gpt-5.5   # write settings and set a model
pleum wire claude --billing-only      # route billing only, keep the agent's own default model
pleum unwire claude                   # restore one tool
pleum unwire                          # restore every wired tool
pleum unwire --revoke-key             # restore everything and revoke the key
```

Outside a terminal, `pleum wire` with no tool sets up `claude` and `codex`. Every `launch` tool can be wired. On Windows only the file-based tools work: `claude`, `codex`, `opencode`, `aider`, `crush`, `pi`. The others need zsh or bash, so use `pleum launch`.

## How do you chat in the terminal? (`run`)

`pleum run` is an interactive chat. With a prompt as an argument or on stdin, it runs once. The first positional argument (the first one that is not an option) is read as the model ID.

```bash
pleum run                              # no model: pick one with the arrow keys
pleum run gpt-5.4-mini                 # interactive chat
pleum run gpt-5.4-mini "Summarize in one line: what is a transformer?"
cat error.log | pleum run gpt-5.4-mini "What caused this error?"
pleum run gpt-5.5 "Describe this screenshot" --attach ./shot.png
pleum run gpt-5.5 "Plan a refactor" --reasoning-effort high --tag team-a,refactor --verbose
```

| Option | Meaning |
|---|---|
| `--verbose`, `-v` | Show token and speed statistics |
| `--skip-cache` | Skip the response cache for this request |
| `--tag a,b` | Reporting tags (up to 10) |
| `--attach path`, `-a` | Attach an image |
| `--reasoning-effort` | `minimal` `none` `low` `medium` `high` `xhigh` `max` |
| `--service-tier` | `auto` `default` `flex` `background` `priority` |
| `--reasoning-mode` | `standard` `pro` |

The last three only matter for models that support them. Check with `pleum models <id> --info`. A value that is not listed is not applied, and that value ends up in the prompt.

Images can be png, jpg, gif, webp or bmp: up to 4 at once, 5 MiB each, 10 MiB in total. Symbolic links are rejected. A path typed inside the message is not uploaded.

## Which commands work inside the chat?

| Command | Description |
|---|---|
| `/help`, `/?` | Help |
| `/model [id]` | Switch models and keep the conversation (no argument opens a picker) |
| `/system [text]` | Set or show the system prompt |
| `/clear` | Reset the conversation |
| `/models [query]` | List models |
| `/save [name]`, `/load [name]` | Save and load a session |
| `/verbose` | Turn statistics on or off |
| `/exit`, `/quit` | Quit |

For several lines, send a line with `"""`, the text, then a line with `"""`. Attach images as `@./shot.png`. Ctrl+C during generation stops only the generation. When idle, press it twice within 2 seconds to quit. `↑` recalls earlier input.

## How do you find models?

`pleum models` shows the public list without login. See [models](../models.md).

```bash
pleum models                          # public list: provider, context, price per 1M tokens
pleum models claude                   # filter by id or name
pleum models gpt --json               # JSON output for scripts
pleum models claude-sonnet-5 --info   # price, per-provider latency, throughput, uptime
pleum top --period daily              # router-wide leaderboard (daily|weekly|monthly)
```

## How do you check balance, workspace and usage?

These need a login. If you pick a shared workspace you were invited to, calls are billed to that workspace owner's account.

```bash
pleum balance                       # personal credit balance
pleum balance --switch              # choose the billing workspace
pleum workspace                     # show the active workspace and the candidates
pleum workspace switch personal     # or: pleum workspace switch <name|id>
pleum usage --by day --days 7       # spend report: model|provider|api_key|day|tag|user
pleum health                        # gateway and login check
```

## What other commands are there?

```bash
pleum lang ko                        # en (default) | ko | ja | zh | es
eval "$(pleum completion zsh)"       # or: eval "$(pleum completion bash)"
pleum update                         # install the latest version if there is a newer one
pleum update --force                 # reinstall even if current
pleum version
pleum help
```

`pleum upgrade` runs the same code as `pleum update`. Add `--force` to reinstall.

## Which environment variables does it read?

| Variable | Meaning |
|---|---|
| `PLEUM_LANG` | Display language (`en` `ko` `ja` `zh` `es`). Overrides the saved setting |
| `PLEUM_BASE_URL` | Gateway root (default `https://apirouter.pleum.ai`). When set, it also applies to the login page. For your own or test environments |
| `PLEUM_SITE_URL` | Override the login page address only |
| `NO_COLOR`, `FORCE_COLOR` | Turn colors off or force them |

```bash
PLEUM_LANG=ko pleum help                       # display language for this run
NO_COLOR=1 pleum models                        # turn colors off
```

## Which files does the CLI create or edit?

| File | Content |
|---|---|
| `~/.pleum/config.json` | Login tokens, language, default models, workspace |
| `~/.pleum/wire.json` | The `plm_` key for agents |
| `~/.pleum/wired-agents.json` | What is wired, and the original values |
| `~/.pleum/wire-env/<tool>.env` | Variables for tools wired with a shell function (includes the key) |
| `~/.pleum/history`, `~/.pleum/sessions/` | Chat input history, saved sessions |
| `~/.pleum/models-cache.json`, `update-cache.json` | Caches |
| `~/.pleum/pi-home/`, `~/.pleum/crush-home/` | Isolated config for `launch pi`, `launch crush` |
| `~/.pleum/agy-settings-backup.json` | Backup while `launch agy` runs |

`wire` edits these files. An existing tool config file is backed up once as `<file>.pleum.bak` (for Codex: `config.toml.pleum.bak`). OpenCode's `auth.json` and your shell config are not backed up.

| Tool | Files |
|---|---|
| `claude` | `~/.claude/settings.json` |
| `codex` | `~/.codex/config.toml` |
| `opencode` | `~/.config/opencode/opencode.json`, `~/.local/share/opencode/auth.json` |
| `aider` | `~/.aider.conf.yml` |
| `crush` | `~/.config/crush/crush.json` |
| `pi` | `~/.pi/agent/models.json` |
| `agy` | `~/.gemini/antigravity-cli/settings.json` and your shell config |
| Other tools | A `# pleum-wire:<tool>-start` block in `~/.zshrc` (`~/.bashrc` for bash) |

`launch opencode` adds PleumRouter models to OpenCode's `model.json` favorites, and they stay there.

## How do you remove it?

Restore settings and revoke the key, log out, then uninstall. `pleum logout` alone does not delete the key in `wire.json`.

```bash
pleum unwire --revoke-key
pleum logout
npm uninstall -g pleumrouter
```

Delete the `~/.pleum` folder and `.pleum.bak` files yourself if you do not need them.

## Common errors

| Message | Fix |
|---|---|
| `Login required` / `Session expired` | Run `pleum login` |
| `Legacy API key login is no longer supported` | Log in again with `pleum login` |
| `'<tool>' not found` | Install the tool with the printed command |
| `Model is not an active coding model` | Pick a text chat model ID from `pleum models` |
| 403 about `usage:read` | Run `pleum login` again |
| `not valid JSON ... nothing was written` | Fix or remove the named config file, then run again |
| `wire needs a zsh/bash shell` | On Windows use `pleum launch <tool>` |

Start with `pleum health` to check the gateway and your login. More: [troubleshooting](../troubleshooting.md), [errors and limits](../errors-and-limits.md)

[한국어](../../ko/tools/cli.md)
