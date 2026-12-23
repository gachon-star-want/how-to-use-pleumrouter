# Teams

Invite colleagues to a Workspace. They spend from the owner's credit balance, and you set budgets and review usage by team, member and API key. No one else needs to register a card.

> Official docs: https://router.pleum.ai/docs/guides/team-budget-management · https://router.pleum.ai/docs/guides/small-team-ai-adoption

## How do I invite teammates?

Open a Workspace under [Workspaces](https://router.pleum.ai/workspaces) in the dashboard, go to its settings, choose a role and create an invite link.

- The link is valid for 7 days.
- **Anyone who has the link can join after signing up or logging in, and one link works for several people.** Do not post it publicly. Revoke it when you no longer need it.
- Before the first invite link, the owner must agree that members will spend credits from the owner's account. Admins can create links only after that. The terms forbid reselling or paid transfer of credits.

## What happens when someone leaves the team?

Remove the member from the Workspace. All API keys that member created in the Workspace are deleted, including keys your services use, and the pending invite links they created are revoked. Issue new keys for any service that used one of theirs. An admin cannot remove another admin; the owner can.

## What can each role do?

| Action | Owner | Admin | Member | Viewer |
|---|---|---|---|---|
| Call models | Yes | Yes | Yes | No |
| Manage own API keys | Yes | Yes | Yes | No |
| Manage all API keys | Yes | Yes | No | No |
| Invite members | Yes | Yes | No | No |
| Set team and member budgets and allowed models | Yes | Yes (with limits) | No | No |
| Set the whole Workspace budget | Yes | No | No | No |

An admin cannot change their own or another admin's role, limits or team. An admin also cannot change the budget or allowed models of a team that includes themselves or another admin. Only the owner can.

## How do I set team and member budgets?

Create a team inside the Workspace, assign each member to one team, and set daily, weekly, monthly or lifetime budgets. You can set the same limits on a single member.

| Control | Scope |
|---|---|
| Workspace team budget | Combined usage of the team's members. Daily, weekly and monthly use UTC calendar periods |
| Member budget | One member's usage in this Workspace. Daily, weekly, monthly or lifetime, UTC calendar periods |
| Team and member allowed models | Model patterns (e.g. `anthropic/*`). If both are set, only models allowed by both can be called |
| API key budget | One key. Daily is a rolling 24 hours, weekly a rolling 7 days (UTC), monthly a UTC calendar month |

A request found to be over a limit is rejected and creates no usage charge. Concurrent requests can exceed a limit slightly. Note that daily and weekly periods differ: team budgets use UTC calendar periods, while key budgets use rolling windows.

## Where do I see who spent what?

The dashboard shows usage by Workspace, member and API key. In the Workspace activity view, members and viewers see only their own usage. To report through the API, see [cost control](cost-control.md).

## Who pays and gets the invoices?

All usage is deducted from the owner's prepaid balance, and tax invoices and receipts belong to the owner account. For postpaid or team onboarding, use the [business inquiry](https://router.pleum.ai/business?topic=team). For internal approval, use the [adoption, security and billing brief](https://router.pleum.ai/business/brief).

## What about work that includes customer data?

You can turn on PII masking per API key. Check what it covers in [security and privacy](security-and-privacy.md) and the [PII masking docs](https://router.pleum.ai/docs/pii-masking).

## See also

- [Dashboard](dashboard.md)
- [Billing and payments](billing.md)
- [Connect tools with the CLI](tools/cli.md)

[한국어](../ko/teams.md)
