---
name: deferred-work-register
description: Maintain a DEFERRED.md register of consciously postponed work using the what / why-not-now / trigger pattern, with a periodic sweep. Use whenever scope is cut or work is postponed so the omission reads as a decision and not a gap, or when the user says "defer this", "park this", "add to deferred", "sweep the deferred list". Differentiator - holds only live postponements with observable triggers; reasoning behind a choice goes to decision-log-keeping.
---

# Deferred Work Register

Keep a `DEFERRED.md` at the repo root (or the project's records folder) listing everything you have **deliberately chosen not to do yet**, so the choice does not read as "we forgot" to a future session, reviewer or auditor.

This is a current-state file: it holds only live deferrals and is edited in place. Its history lives elsewhere (see "Leave a record").

## The three fields

Every entry has the same three fields, in this order:

- **What** - the concrete capability or fix being postponed, specific enough that a stranger could pick it up.
- **Why deferred** - why it is not in scope now, and what makes deferral safe today (graceful degradation, a documented workaround, low scale).
- **Trigger** - the observable condition under which it gets picked up. An event, never a date you will ignore or "someday".

Optionally add **What lands at trigger** - the artifacts to build when it fires - so activation does not require re-scoping.

## Two formats; pick one per file

**Table** - for short entries:

```
| What | Why not now | Trigger to do it |
|---|---|---|
| Evals for the remaining high-stakes skills | Pilot proved the method; each spec costs authoring time | Next substantive edit to that skill |
```

**Sections** - when entries need paragraphs or a "what lands at trigger" list:

```
## Short name (owning workstream)

**What:** ...
**Why deferred:** ...
**Trigger:** ...
```

Put a `Last swept: YYYY-MM-DD` line under the title in either format (`Last swept: never` until the first sweep).

## Writing good triggers

A trigger must be observable without a judgment call:

- Good: "the second partner onboarding, or the first partner that needs dynamic requests, whichever comes first."
- Good: "executions exceed 60% of the free-tier quota in any month."
- Bad: "when we have time", "post-launch", "if it becomes a problem".

Pair risk-accepting deferrals (security hardening, access rules) with the compensating control that makes deferral tolerable.

## The sweep

A trigger only fires if someone looks. Sweep the register:

- monthly, or at each release or bookkeeping pass, whichever is sooner; and
- whenever the work in front of you matches an entry's trigger.

For each entry ask three questions:

1. Has the trigger fired? If yes, pick it up or tell the owner it has fired.
2. Is "why deferred" still true? If the reason is gone, the entry is due.
3. For risk-accepting entries, does the compensating control still hold?

Then update `Last swept`. An entry that survives three sweeps with a trigger nobody can observe gets a rewritten trigger or is dropped with the owner's agreement.

## Lifecycle

- **Deferring**: add the entry in the same change as the work that skipped it.
- **Picking up**: remove the entry when the work lands.
- **Dropping**: remove the entry when the owner decides it will never be done.
- **Editing**: change single entries. Never regenerate or re-summarize the whole file.

## Leave a record

Every pickup or drop leaves a dated trace outside this file, because the entry itself is removed:

- If the project keeps a decision log, add or cite the section there (`§N`), and have new deferrals cite the section that made the call.
- If it does not, the commit or PR message is the record. Say what was picked up or dropped and why.

## Checks before finishing an edit

- [ ] Each new entry has all three fields and an observable trigger
- [ ] Removed entries have a record (decision-log section, or commit/PR message)
- [ ] `Last swept` updated if a sweep was run
- [ ] The register does not contradict the decision log

## Why this file earns its keep

- **Audits gate on it**: "X is missing" is answered by fixing X or by an entry with an explicit trigger. "Missing and undocumented" is the only failing state.
- **It limits scope creep both ways**: nothing half-built "just in case", nothing silently dropped.
- **Reviewers read it first**: a documented deferral with a sound trigger scores very differently from an unexplained gap.

## Anti-patterns

- Deferrals recorded only in code comments or chat.
- Entries without triggers (they become a graveyard).
- Removing an entry without a record anywhere.
- A register nobody sweeps.

The sweep cadence follows the UK Government Digital Service's practice of re-triaging its technical-debt register on a fixed cycle: https://gds-way.digital.cabinet-office.gov.uk/standards/technical-debt.html
