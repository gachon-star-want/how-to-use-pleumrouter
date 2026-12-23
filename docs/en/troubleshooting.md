# Troubleshooting

Common problems with connecting to and calling PleumRouter, listed as symptom, cause and fix.

> Official docs: https://router.pleum.ai/docs/api/errors · https://router.pleum.ai/docs/limits · https://router.pleum.ai/docs/cookbook

## What should I check first?

Check the key, the model ID and the real HTTP status code, in that order. The last command is billed if it succeeds.

```bash
# 1. Is the key set in this shell? (prints only the prefix)
echo "${PLEUM_API_KEY:0:4}"

# 2. Is the API reachable and the model ID valid? (public, no key needed)
curl -s https://apirouter.pleum.ai/v1/models | grep -o '"gpt-5.5"' | head -1

# 3. Does the key work? (-i shows the status code and headers)
curl -i https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello" }] }'
```

## How do I fix each HTTP status code?

Tell causes apart with `error.code` or `detail`. The `message` is Korean guidance text, so do not parse it in code. The error shape differs for `/v1/messages` (Anthropic shape) and `/v1beta` (Google shape).

| Symptom | Cause | Fix |
| --- | --- | --- |
| 400 unsupported model | Typo, model not in the catalog, or outside the key's allowed models | Check the ID with `GET /v1/models` and review the key's allowed models |
| 400 / 422 parameter rejected | A value the model does not accept (resolution, duration, reference count) or a schema violation | Fix the value using the allowed values in the error |
| 401 | Missing, invalid or expired key, a regenerated old key, or a deleted account | Check the variable and the `plm_` key; regenerate if needed |
| 402 `insufficient_credits` | Not enough credits | Top up on the [Billing page](https://router.pleum.ai/billing) |
| 402 `request_exceeds_credits` | The maximum cost of the request exceeds the balance | Lower `max_tokens` or top up |
| 402 `byok_suspended` | BYOK calls are suspended for an unpaid BYOK charge | Top up; the suspension lifts automatically |
| 402 `monthly_budget_exceeded` / `monthly_token_quota_exceeded` | The key's budget or token quota is exceeded | Adjust the limit in key settings; topping up does not help |
| 403 | IP allowlist, scopes, training consent, workspace limit, guardrail or allowed Origin | Read `error.code` and fix that setting |
| 404 | Unknown path or job ID, or a wrong base URL (`/v1` missing or doubled) | Check the base URL and path |
| 409 | A request with the same `Idempotency-Key` is still processing | Wait and resend the same body |
| 413 | Body over the limit (50MB by default) | Reduce the files or input |
| 415 | Unsupported image or mask MIME type | Convert to a supported format |
| 429 | Rate limit (chat: 100 per minute per key by default), concurrency or upstream limit | Retry with exponential backoff after `Retry-After` |
| 500 / 502 | Internal or gateway error (the body may not be JSON) | Retry shortly; contact support if it persists |
| 503 | Upstream error or temporarily unavailable | If `retryable=true`, back off and retry; if `false`, change the request or model |
| 200 but the stream stops early | Upstream dropped during streaming | Check the SSE `error` event. With `partial=true`, only the received part is billed |

## What if Claude Code does not work?

Setup: [Claude Code](tools/claude-code.md).

| Symptom | Cause | Fix |
| --- | --- | --- |
| A login screen appears | No gateway credential | Set `ANTHROPIC_AUTH_TOKEN` in the shell or in `env` of `~/.claude/settings.json` |
| Auth conflict warning | A saved Claude login and the key both exist | Run `/logout`, restart, and set any leftover `ANTHROPIC_API_KEY` to empty |
| 404 `/v1/v1/messages` | `ANTHROPIC_BASE_URL` ends in `/v1` | Use `https://apirouter.pleum.ai` |
| 401 | The key is empty or another credential is used | Check that `/status` shows `Auth token: ANTHROPIC_AUTH_TOKEN` |
| model not found | A default model ID not in the catalog, or a typo in a slot variable | Put a catalog ID in the slot variable |
| Long tasks are cut off | Request timeout | Set `API_TIMEOUT_MS=3000000` |
| Changes have no effect | A running session, or `settings.json` overrides the shell | Close everything and start in a new terminal |

## What if Codex CLI · Codex Desktop does not work?

Setup: [Codex CLI](tools/codex.md) and [Codex Desktop](tools/codex-desktop.md).

| Symptom | Cause | Fix |
| --- | --- | --- |
| 401 | The `env_key` variable is empty or the key is wrong | Check that a `plm_` key is set |
| 401 on Windows | Open terminals and apps do not see the new variable | Run `setx`, then fully quit and reopen Codex |
| 401 in Codex Desktop | The app cannot read shell `export` lines | Put the key in `http_headers` in `~/.codex/config.toml`, or run `pleum wire codex` |
| 404 | `/v1` missing or doubled in `base_url` | Use `https://apirouter.pleum.ai/v1` |
| Keeps reconnecting | `supports_websockets = false` is missing | Add it to the provider block |
| Config is ignored | A project-level config was edited | Use `~/.codex/config.toml` in your home folder |
| `Model metadata … not found` warning | The ID is not in Codex's built-in list | It works, but context length and similar values use defaults |
| Web search or server compact fails | Built-in tools are not supported; server compact returns 501 | Use MCP or shell tools and local compact |

## What if OpenCode does not work?

Setup: [OpenCode](tools/opencode.md).

| Symptom | Cause | Fix |
| --- | --- | --- |
| 401 | `{env:PLEUM_API_KEY}` is empty or wrong | Check the variable, or the stored key with `opencode auth list` |
| Models missing from the list | ID not listed under `models`, or not restarted | List IDs in `opencode.json` and fully restart |
| Only ran `/connect`, nothing works | `/connect` stores only the key | Write `baseURL` and `models` in `opencode.json` |
| 404 | Wrong `baseURL` | End at `/v1`; do not append `/chat/completions` |

## What if Antigravity CLI · Gemini CLI does not work?

Setup: [Antigravity CLI](tools/antigravity.md) and [Gemini CLI](tools/gemini-cli.md).

| Symptom | Cause | Fix |
| --- | --- | --- |
| Antigravity ignores the key and asks for Google sign-in | `modelProvider` is not set | Add `"modelProvider": "gemini"` to `~/.gemini/antigravity-cli/settings.json`, or use `pleum agy` |
| 404 | `GOOGLE_GEMINI_BASE_URL` ends in `/v1` or `/v1beta` | Use only `https://apirouter.pleum.ai` |
| 401 | `GEMINI_API_KEY` is not a `plm_` key or was set in another terminal | `export` it in the same terminal |
| `not recognized as a known model` | agy accepts only Gemini models it knows | Check IDs with `agy models` |

## What if Claude Desktop does not work?

Setup: [Claude Desktop](tools/claude-desktop.md).

| Symptom | Cause | Fix |
| --- | --- | --- |
| No Gateway option | Developer Mode not applied | Enable Developer Mode, fully quit and reopen |
| Connection error | `/v1` or a trailing `/` in the Gateway base URL | Enter exactly `https://apirouter.pleum.ai` |
| 401 | Wrong credential settings | Use Static API key, bearer and a `plm_` key; leave OIDC blank |

## What if Cursor · Cline · Roo Code · Kilo Code does not work?

Setup: [Cursor](tools/cursor.md) and [Cline · Roo Code · Kilo Code](tools/cline-roo-kilo.md).

| Symptom | Cause | Fix |
| --- | --- | --- |
| Fails after choosing the OpenRouter provider | That entry is hardcoded to openrouter.ai | Choose **OpenAI Compatible** |
| Requests return 404 | `/v1` missing, or `/chat/completions` appended | Set `https://apirouter.pleum.ai/v1` |
| 401 | The placeholder key was left in | Use a real key from the dashboard |
| Model list stays empty in Kilo Code | The tool did not fill the list | Type the model ID yourself |

## How should I retry?

Retry 429 and 503 with `retryable=true` using exponential backoff of at least 1 second. The server already retries and falls back for text requests. Image, video and music generation have no server-side auto-retry, so check your parameters before sending again. [Errors and limits](errors-and-limits.md)

## What if it still fails?

Email support@pleum.ai with the `X-Request-Id` response header, the status code and `error.code`. Never send your API key.

[한국어](../ko/troubleshooting.md)
