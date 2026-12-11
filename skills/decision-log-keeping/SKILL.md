---
name: decision-log-keeping
description: Maintain a DECISIONS.md decision log - append-only numbered entries with an index, five statuses, and supersede rules. Use when a project needs durable records of structural or hard-to-reverse decisions that code, docs and future sessions can cite, or when the user says "log this decision", "record why we chose", "add to the decision log". Differentiator - records the reasoning and rejected alternatives, not what changed (changelog) or what was postponed (deferred-work-register).
---

# Decision Log Keeping

Keep structural decisions in a single `DECISIONS.md` at the repo root (or the project's records folder). It is the file a future reviewer, a fresh AI session, or you-in-six-months reads to learn why things are the way they are. The project's instruction file (`CLAUDE.md` / `AGENTS.md`) should point to it.

## What earns an entry

Record a decision when at least one is true:

- It is hard or costly to reverse (data model, auth, hosting, a dependency you build on).
- It constrains future work ("all jobs go through the command-line route").
- It was made outside the repo, so the code alone cannot explain it.
- A fresh session would plausibly undo it or re-debate it.
- The owner asks for it to be logged.

Small, easily reversed choices do not get an entry. They go in the commit message or changelog. A log padded with minor entries stops being read.

## File layout

1. **Header** - a "How to use this file" block stating the status meanings and the append-don't-edit rule.
2. **Index** - one row per entry, kept directly under the header:

   ```
   | § | Topic | Status | Date |
   |---|-------|--------|------|
   | 3 | Web search provider | LOCKED | 2026-12-09 |
   | 2 | Sandbox mode | SUPERSEDED by §5 | 2026-12-05 |
   ```

3. **Entries** - numbered sections, oldest first, never renumbered.

Add the index row in the same edit as the entry. The index is what a session reads first; it opens individual sections by number only when the task touches them.

## Statuses

| Status | Meaning | Standard ADR term |
|---|---|---|
| **PROPOSED** | Recommendation awaiting owner approval | proposed |
| **LOCKED** | Approved; do not change without re-opening | accepted |
| **OPEN** | A question not yet answered | (none) |
| **REJECTED** | Considered and declined; kept so it is not re-debated | rejected |
| **SUPERSEDED by §N** | Replaced by a later entry | superseded |

A PROPOSED entry becomes LOCKED or REJECTED only with an explicit dated owner note. "Looks reasonable" in a review counts; silence does not.

## Entry structure

```
## N. Topic - STATUS

**Context.** One or two lines on the situation that forced the choice.

**Decision.** The concrete choice, stated so it can be executed.

**Alternatives.** 2-3 rejected options, each with a one-line reason.

**Why.** The trade-off reasoning, including what was given up.

**Owner note (YYYY-MM-DD).** The approval, plus any conditions
("approved for now; revisit with the Phase 2 reviewer").
```

Include concrete consequences ("this caps the free tier at X; budget the upgrade in week 8"). Keep an entry under about 25 lines and link out to supporting material instead of pasting it.

## Append, don't rewrite

- **Add entries by appending.** Never regenerate, reorder or re-summarize the file. Make targeted edits only: the new section, its index row, a status word, a forward pointer.
- **Amending**: keep the locked text; add a dated `*Amendment (YYYY-MM-DD):*` block beneath it saying what changed and why.
- **Superseding**: the old section keeps its number and text and gains a one-line pointer forward; its status becomes `SUPERSEDED by §N`. The new section states "supersedes §N".
- **Rejecting**: set the status to REJECTED and record the reason in the owner note.

## Keeping the file readable

- When the file passes roughly 500 lines, move SUPERSEDED and REJECTED sections, verbatim and with their numbers, to `DECISIONS-archive.md`. Their index rows stay and gain "(archive)". Nothing is renumbered.
- Quarterly, re-read the index for drift against the codebase and the other record files.

## How decisions get cited

- Code comments and other docs cite `§N` ("per DECISIONS.md §21") so any non-obvious choice traces to its rationale.
- The deferred-work register names the section that made each deferral.
- A citation to a section that does not exist is an audit finding.

## Checks before finishing an edit

- [ ] The decision meets the "what earns an entry" test
- [ ] New section appended with the next unused number
- [ ] Index row added or updated in the same edit
- [ ] No existing entry text rewritten; changes are amendment blocks, status words or pointers
- [ ] Status change backed by a dated owner note

## Anti-patterns

- Editing a LOCKED entry in place (destroys the audit trail).
- Recording the decision without the rejected alternatives (they are what stop re-litigation).
- Decisions living only in chat transcripts.
- Renumbering sections during cleanup (breaks every citation).
- Asking a model to "tidy" or "consolidate" the log (whole-file rewrites lose detail).
- Logging every minor choice (buries the entries that matter).

Sources for the conventions: Nygard's ADR format (context, decision, status, consequences), AWS and Microsoft ADR guidance (immutability, supersede, record rejections, significance threshold).
