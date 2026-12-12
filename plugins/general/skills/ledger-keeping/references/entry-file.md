# Entry file layout

Use for `CLAUDE.md` / `AGENTS.md`, or `CONTEXT.md` in a project where nothing is auto-loaded (in that case, tell the user it must be attached or read at the start of each session). Keep under about 200 lines.

```
# <Project> - rules and ledger

## Rules
- <exact command to build / test / run>
- Always: <...>
- Ask first: <...>
- Never: <...>
- Do not touch: <paths or systems>, because <one line>

## Ledger
| Item | Where | Notes |
|---|---|---|
| Handoffs | handoffs/ | read the newest only |
| Deferred | DEFERRED.md | per deferred-work-register |
| Decisions | DECISIONS.md | per decision-log-keeping; read the index first |
| Changelog | not kept | git history covers it |
| Lessons | not kept | no repeated mistake yet |
| Session rules file | not kept | rules fit in this file |
| Runbook | not kept | nothing runs unattended |
| Feedback | not kept | no testers yet |

## Sources
| What | Where | Last verified |
|---|---|---|
| Code | <repo or path> | YYYY-MM-DD |
| Live system | <URL or host> | YYYY-MM-DD |
| Accounts / dashboards | <name only, never credentials> | YYYY-MM-DD |

## Assumptions
- YYYY-MM-DD: <assumption the work depends on>
```

Rules for this file:

- Most important rules first; instructions near the top are followed more reliably.
- Every rule should be checkable. "Run `npm test` before reporting done" beats "test thoroughly".
- No project overview, no architecture tour, no restating what the files show.
- Never put secrets, tokens or passwords here. Name the account; do not include the credential.
- Changing a rule is a state change: note why in the decision log, changelog or commit message.
