---
name: memory-maintenance
description: Weekly memory housekeeping for a long-running assistant — read the past week's raw daily logs and distill durable insights (preferences, decisions, recurring context, corrections) into a curated long-term memory file so context survives log pruning. Use when the user asks to consolidate notes/memory, distill a week of logs, clean up an assistant's memory files, or run periodic knowledge-base maintenance.
---

# Memory Maintenance

Raw daily logs are append-only and noisy; long-term memory should be small and durable. This skill is the weekly distillation pass between them.

## How to use

1. Read the past week's raw daily logs and the current long-term memory file (`MEMORY.md` and `USER.md` in the original layout).
2. Extract only what's *durable*: stated preferences, decisions and their reasons, recurring people/projects and how they connect, corrections the user made, workflow changes that stuck. Skip anything that only mattered that day.
3. Update the long-term file one item at a time. Keep each durable fact as its own dated line. Add new lines, correct a stale line by editing that line only, and delete a line only when it is no longer true. Never regenerate or re-summarize the whole file: a full rewrite by a model drops detail that cannot be recovered. If the file needs restructuring, propose the new layout to the user instead of doing it in the pass. The file should stay readable end-to-end; if it's growing without bound, the curation is failing.
4. Note in the daily log that maintenance ran, with a count of lines added, edited and removed, so the next session can see what changed.

The discipline that makes this work: **distill, don't accumulate.** A memory file that doubles every month is a log, not a memory.

Related skills: `assistant-heartbeat` (this skill keeps the memory that heartbeat sessions rely on).

> Adapted from the author's personal assistant stack.
