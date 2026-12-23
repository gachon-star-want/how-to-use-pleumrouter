# Using the dashboard

This page shows where the web console handles API keys, budgets, usage, the playground, the model list and workspaces.

> Official docs: https://router.pleum.ai/docs/api/keys · https://router.pleum.ai/docs/api/usage · https://router.pleum.ai/docs/guides/team-budget-management

## How are the menus organised?

There are account menus and workspace menus.

| Where | Menu items |
|---|---|
| Account | Credits, Business Registration, Workspaces, Notifications, Profile, Activity, Request Logs, Provisioning Keys, Audit, Settings, Feedback |
| Inside a workspace | Overview, Activity, Request Logs, API Keys, Files, Guardrails, BYOK, Routing, Presets, Tools, Observability, Classifiers, Settings |

What you see can differ by account and permissions.

## Where do I manage API keys?

In the workspace `API Keys` menu, or at https://router.pleum.ai/keys.

- **Create**: `Create key`. The full key is shown only once.
- **Advanced settings**: scopes, usage limits, allowed models, response cache, expiry date, allowed IPs/CIDRs, PII masking
- **Regenerate**: keeps settings and history, replaces the secret. The old key is rejected at once.
- **Delete**: cannot be undone. Calls with that key fail with 401.

`Provisioning Keys` (`plmk_`) are only for issuing child keys in automation. Use a `plm_` key to call models.

## How do I set a budget?

In the key settings, set a monthly budget (KRW), daily limit, weekly limit or monthly token limit. The daily limit covers the last 24 hours and the weekly limit the last 7 days. Over the limit, calls return 402. Workspaces have their own spending limits (daily, weekly, monthly, lifetime). See [Cost control](cost-control.md).

## Where do I see usage?

- [Activity](https://router.pleum.ai/usage): usage and spend over time
- [Request Logs](https://router.pleum.ai/logs): model, tokens, cost, latency and status per request
- [Credits](https://router.pleum.ai/billing): the Balance & Top Up, Plan & coupons, Transactions and Tax Invoices tabs

To pull totals over the API, you need a key with the `usage:read` scope.

```bash
curl "https://apirouter.pleum.ai/v1/usage/report?group_by=model&days=30" \
  -H "Authorization: Bearer $PLEUM_API_KEY"
```

## How do I use the playground?

Open https://router.pleum.ai/playground, pick a model and run it.

- Connect with your logged-in account, or enter an API key.
- Runs are billed for real. The free trial call below is the exception.
- `Get code` copies code for the same request.
- A signed-up account gets one free text-chat trial.

## What is on the models page?

At https://router.pleum.ai/models you can search models, filter by modality, provider and maker, and sort by price. A model's detail page shows price, context window and per-provider information. Use the listed model ID exactly in your code. The list is also available over the API without authentication.

```bash
curl https://apirouter.pleum.ai/v1/models
```

## What are workspaces for?

They separate API keys, budgets, logs and routing by project or environment.

- The owner or an admin invites people with an invite link. The link is valid for 7 days.
- Invited members spend **the owner's credits**.
- You can set spending limits and allowed models per team and per member.
- A workspace deleted to the trash can be restored within 30 days. You then need to issue new API keys.

See [Teams](teams.md).

[한국어](../ko/dashboard.md)
