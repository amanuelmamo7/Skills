# Handoff note

File name: `handoffs/YYYY-MM-DD-HHMM-topic.md`. One per handoff. Never edited after it is written.

```
# Handoff: <topic>
Date: YYYY-MM-DD HH:MM
From: <model or person>   Ended on: success | failure | interrupted
Repo state: <branch and commit, or "no git">

## Goal
<one or two lines: what the work is for>

## Decisions made
- <decision> (logged at DECISIONS.md §N; write Canon entries before the handoff so this can be filled)

## Done
- <completed step> - <path:line or file>

## Remaining
1. <next step, concrete enough to start without asking>
2. <...>

## Files that matter
- <path> - <why>

## Tried and rejected
- <approach> - <why it failed or was dropped>

## Do not
- <thing the next session must not change, redo or repeat>

## Last check
<command run and its result, or "nothing verified">

## Open questions for the owner
- <question>
```

Filling it in:

- **Remaining** is the field the next session acts on. Make step 1 executable as written.
- **Tried and rejected** stops the next session repeating dead ends. Do not skip it.
- **Do not** carries scope limits and "do not touch" rules that came up in conversation; those are the instructions most often lost.
- **Last check** must be a real result from this session. If nothing was verified, say so.
- If the session ended on a failure, put the failing command and its output first under **Last check**.
- Keep it under about 60 lines. Link to files; do not paste them.
