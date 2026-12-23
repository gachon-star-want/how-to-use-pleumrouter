# GitHub Actions

This page shows how to run the Claude Code Action in GitHub Actions through PleumRouter. Keep a `plm_` key in a repository secret and set `ANTHROPIC_BASE_URL`.

> Official docs: https://router.pleum.ai/docs/cookbook/claude-code#github-actions

## What do I need?

A GitHub repository and a `plm_` key. Store the key as the repository secret `PLEUM_API_KEY`. Never write the key into a workflow file. We recommend a separate CI key with a budget limit.

## How do I set up the Claude Code Action?

Use the key in two places in the official [Claude Code GitHub Action](https://github.com/anthropics/claude-code-action). The action will not start without the `anthropic_api_key` input. The actual requests follow `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN` in `env` to PleumRouter. Do not add `/v1` to `ANTHROPIC_BASE_URL`.

```yaml
# .github/workflows/claude.yml (step inside your job)
- name: Run Claude Code
  uses: anthropics/claude-code-action@v1
  with:
    anthropic_api_key: ${{ secrets.PLEUM_API_KEY }}
  env:
    ANTHROPIC_BASE_URL: https://apirouter.pleum.ai
    ANTHROPIC_AUTH_TOKEN: ${{ secrets.PLEUM_API_KEY }}
```

This is a single step. For triggers and permissions, follow the action repository. For model choice, see [Claude Code](claude-code.md).

## How do I check that it works?

Run this workflow by hand from the Actions tab to test the key and address first. A JSON reply means it works. The request is billed a small amount.

```yaml
# .github/workflows/pleum-check.yml
name: pleum-check
on: workflow_dispatch
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - name: Call PleumRouter
        env:
          PLEUM_API_KEY: ${{ secrets.PLEUM_API_KEY }}
        run: |
          curl --fail-with-body https://apirouter.pleum.ai/v1/chat/completions \
            -H "Authorization: Bearer $PLEUM_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{ "model": "gpt-5.4-mini", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Then run the action and check that its requests appear in your usage on the [dashboard](https://router.pleum.ai/dashboard).

## What are the common errors?

| Symptom | Fix |
|---|---|
| The action does not start | Check that you set the `anthropic_api_key` input. |
| 404 `/v1/v1/messages` | Remove `/v1` from `ANTHROPIC_BASE_URL`. |
| `401 Unauthorized` | Check the secret name and the key value. |
| `402 Payment Required` | Check your credits and the key's budget. |
| `400` (unsupported model) | Use an ID from the [model list](https://router.pleum.ai/models). |

[한국어](../../ko/tools/github-actions.md)
