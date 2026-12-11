---
name: ledger-keeping
description: Set up and maintain a project's Ledger - the small set of record files that carry state and history across AI sessions (entry file, handoffs, deferred register, decision log, changelog, lessons). Use when starting or auditing a project's record files, when a session is ending or its context is filling up and a handoff is needed, when resuming from a handoff, or when the user says "set up the ledger", "write a handoff", "pick up where we left off", "log a lesson", "which record files does this project need". Differentiator - decides which files a project keeps and how they relate; the decision log and deferred register have their own skills.
---

# Ledger Keeping

A project's **Ledger** is its current state plus its verifiable history, kept in a few plain files so that any session, model or person can pick the work up cold.

- **State** - what is true now. Edited in place.
- **Canon** - the history. Append-only; entries are never rewritten.

## The items

| File | Side | Holds | A project gets it when |
|---|---|---|---|
| Entry file (`CLAUDE.md` or `AGENTS.md`; `CONTEXT.md` where nothing auto-loads) | State | Rules, the Ledger table, sources | Always |
| `handoffs/` (one dated file each) | State | What the next session needs to continue | Always |
| `DEFERRED.md` | State | Postponed work with triggers | First postponed item |
| `DECISIONS.md` | Canon | Decisions with alternatives and reasons | First decision that meets the threshold |
| `CHANGELOG.md` | Canon | What changed and when | Git or PR history does not already cover it |
| `LESSONS.md` | Canon | Mistakes and the change each one caused | First repeated mistake |
| `SESSION-RULES.md` | State | Rules split out of the entry file | Entry file nears 200 lines |
| `RUNBOOK.md` | State | Steps for recurring or unattended operations | Something runs on a schedule |
| `FEEDBACK.md` | Canon | Dated input from testers or users | The project has testers or users |

Do not create a file before its trigger. An empty record file is noise the next session has to read.

`DECISIONS.md` follows the `decision-log-keeping` skill and `DEFERRED.md` follows `deferred-work-register`. Load those when editing those files.

## Five rules

1. **A state change leaves a Canon entry.** When a rule, a deferral or a source changes, the reason goes in the decision log or changelog (or the commit message where the project keeps neither). State must never drift silently.
2. **Append items; never rewrite files.** Add or edit single dated entries. Never regenerate, re-summarize or "tidy" a whole Ledger file; a full rewrite by a model drops detail that cannot be recovered.
3. **One home per fact.** Each fact lives in exactly one file. Other files point to it.
4. **Read the index first.** Load the entry file and the latest handoff. Open other files, and sections within them, only when the task touches them.
5. **Write it down or lose it.** A rule that exists only in conversation is the first thing lost when a long session is compacted. "Do not touch" rules and process rules go in the entry file the moment they are given.

## The entry file

This is the only file loaded automatically, so it is the index to everything else. Keep it under about 200 lines. For the layout, read `references/entry-file.md`.

It holds, in this order:

1. **Rules** the agent cannot learn from the project itself: exact commands, boundaries (always / ask first / never), "do not touch" rules, anything corrected twice.
2. **The Ledger table** - one row per item above: where it lives, or "not kept" with a one-line reason.
3. **Sources** - where the truth lives (repos, paths, accounts, dashboards), each with a last-verified date.

Leave out project overviews and anything the agent can read from the files. If the file nears the cap, move rules to `SESSION-RULES.md` or sources to `SOURCES.md`, and import or link them from the entry file.

## Session routine

**Start**

1. Read the entry file.
2. Read the newest file in `handoffs/`, if any. Treat its claims as a starting point: check file paths and test status against what is on disk before acting on them.
3. Move anything durable in that handoff to its real home (a decision to the decision log, a postponement to `DEFERRED.md`).
4. State in one or two lines what you are resuming and from where.

**End, or when context is filling up**

1. Write a handoff (below) if any work is unfinished.
2. Add Canon entries for what happened: decisions, changes, lessons.
3. Update State files touched by the work.

## Handoffs

Write one when a session ends with work unfinished, before a long conversation is compacted or replaced by a fresh one, or when passing work to another model or person. Do not write one after every prompt.

- One new file per handoff: `handoffs/YYYY-MM-DD-HHMM-topic.md`. Never overwrite or edit an earlier one.
- Use the fixed fields in `references/handoff.md`. Fixed fields carry file paths and rejected approaches across a handoff far better than a narrative summary.
- Prefer `path:line` references over pasted code.
- Say plainly if the session ended on a failure. That is when a handoff is most likely to mislead.
- The test: could a fresh session with no other context continue from this file and the entry file alone?

## Lessons, changelog, feedback

Entry formats are in `references/canon-entries.md`. The rules that matter:

- **Lessons** - every entry ends in a `Changed:` line naming the rule, skill, check or hook it produced, or says `Changed: nothing (observation only)`. A lesson that changed nothing is rarely read again. When a correction has been given twice, it becomes a rule in the entry file.
- **Changelog** - written for a person, newest first, dated, grouped as Added / Changed / Fixed / Removed. Never a pasted commit log.
- **Feedback** - dated, attributed by role, verbatim where possible; what was done about it goes in the decision log or changelog.

## Size

- Entry file: about 200 lines.
- Each Canon file keeps an index or newest-first order so a session reads the top, not the whole file.
- Past roughly 500 lines, move the oldest entries unchanged to `<NAME>-archive.md` and leave a pointer.
- Handoffs older than the latest are history. Leave them; they are small and they are the only session record in a folder without git.

## Projects outside git

Git gives a repo its verifiable history for free. A plain folder has none, so there every entry in every Ledger file carries a date, and `CHANGELOG.md` is kept from the start.

## Setting up or auditing a project

1. List what exists: the entry file, any record files, any rules file that nothing loads.
2. For each item in the table, decide kept or not kept from its trigger. Ask the owner where it is a judgment call.
3. Write or fix the entry file first. Add the Ledger table and Sources.
4. Create only the files whose trigger has already occurred. Create `handoffs/` on first use.
5. Report: files kept, files not kept and why, and anything found that has no home.

## Checks before finishing

- [ ] Entry file is under the cap and lists every Ledger item as a location or "not kept"
- [ ] No Ledger file was rewritten wholesale
- [ ] Every state change made this session has a Canon entry or commit message
- [ ] Unfinished work has a handoff with all fixed fields filled
- [ ] No fact is stated in two files

## Related skills

- `decision-log-keeping`, `deferred-work-register` - the formats for those two files.
- `verify-before-trusting-memory` - checking a handoff or source note before relying on it.
- `agent-resume-protocol` - recovery after a scheduled agent dies mid-task. That is crash recovery; a handoff is a planned transition.

## What would make this skill wrong

- Evidence that fixed-field handoffs do no better than free-text notes (one study found no difference; one benchmark found a clear gain).
- A direct comparison showing one long session beats a fresh session plus handoff.
- The host starts auto-loading files other than the entry file, or changes its size guidance.
- Hooks become available on every surface in use; loading the latest handoff and writing one before compaction should then move from instruction to hook.

Basis: Anthropic guidance on agent instruction files, context management and long-running agents; ACE (itemized updates over rewrites); a 2026 study of rules lost under compaction; HSC-Bench (structured handoff state); NASA and GAO reviews of lessons-learned systems; Keep a Changelog.
