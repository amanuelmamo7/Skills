# Handing off: cost, registry, delegation, review

Read in full before any handoff. The triage, the routing table and the execution signature
are in `SKILL.md`; this file covers what happens once the triage says delegate.

## Cost table

**Cost, relative to Opus = 1.**

| Model | API list price¹ | Subscription allowance² |
|---|---|---|
| Haiku 5.5 | 0.025 (input 5× above 100,000-token prompts) | unknown |
| Sonnet 5.5 | 0.5 | ~0.7 |
| Opus 5.5 | 1 | 1 |
| Fable 5.2 | 2 | ~3.6–5 |

¹ Anthropic pricing page, as of 2026-12-10. Applies to API-billed and usage-billed plans.
² Anthropic publishes NO subscription multipliers. These are UNOFFICIAL, PROVISIONAL
figures from user measurements. On Max-type plans Fable is capped at half the weekly
limit and also counts against the overall limit.

## Delegate registry

| Delegate | Status | Invocation | Notes |
|---|---|---|---|
| haiku | registered | subagent `model: haiku` | mechanical, machine-checkable only; briefs fully explicit |
| sonnet | registered | subagent `model: sonnet` | LARGE + Checkable execution |
| opus | registered | subagent `model: opus` | default executor under a Fable parent; low→med effort |
| fable | registered | subagent `model: fable` | FRONTIER, or non-Checkable HIGH-risk review, under a lower parent |
| hermes / gpt via openclaw | declared | MCP-wrapped — not wired | deferred; tracked in the deferred-work register |
| local (ollama) | declared | MCP-wrapped — not wired | deferred: RAM-gated; same register |

Registering a delegate = one row + a data-egress note if it leaves the machine.

## Phase 2 — Delegation

Preferred: spawn the pinned agent definitions in `references/agents/` (copy to
`~/.claude/agents/` once). Fallback: `references/delegate-prompts.md` templates.
Every spawn carries: self-contained brief, escalation clause, self-report format.

- **Recursion guard:** delegates execute; they never re-triage or sub-spawn. The
  standing policy (if installed) binds the top-level session only.
- **Handoffs must survive.** Run a handoff in the foreground. If it launches in the
  background, say so at once and check it at the next message; never end the turn
  assuming it will finish. Size each handoff to finish within one turn and split
  longer work. Have the delegate write progress and its report to a file as it goes,
  so a cut-off loses minutes, not the result.
- **Batch small items.** Five docstring fixes are ONE spawn with a five-item
  checklist — every spawn re-pays the fixed handoff cost.
- **Parallel spawns:** independent scopes only, cap ~3 concurrent; "independent"
  means *touched* files — lockfiles, barrel files, generated types, snapshots are
  shared. Use worktree isolation where offered. After ANY parallel batch, run the
  integration check below.
- **Surface note (Cowork):** file tools and shell may see different roots. State
  absolute paths; the delegate confirms checks ran against the tree it edited.

## Phase 3 — Evaluation (verify → fix → re-verify, tiered by risk)

**Deterministic gate for code — run yourself on EVERY delegated code output, both
risk tiers (~50 tokens, non-negotiable):**

```bash
git status --porcelain            # falsifies SCOPE: "clean"
git diff -- <spec'd paths> | grep -nE '@ts-ignore|eslint-disable|\.skip\(|it\.only|xit\(|# type: ignore'
```

Then the self-report: MODEL field is weak evidence (a mismatch is a red flag, a
match proves little); CHECKS holds verbatim output tails and exit codes, not
summaries. A well-formatted report is not evidence.

**Verification by domain:**

| Domain | Check |
|---|---|
| Software | tests, type checks, diffs, integration checks |
| Legal research | authority verified, jurisdiction, contrary authority, citation accuracy |
| Contract analysis | source-text comparison, provision coverage, cross-references |
| Financial analysis | independent recalculation, assumptions and source validation |
| Market research | source quality, recency, contradicting evidence |
| Documents | completeness, factual fidelity, formatting |
| Agent infrastructure | permissions, isolation, rollback, behavior test |

Checkable output is checked by running the check. Top-model review is spent on
HIGH-risk output that is not Checkable.

**LOW risk:** gate + self-report scan. Accept on pass.
**HIGH risk:** gate + the parent reads the full diff/output itself (or a Fable
reviewer, if not Checkable under a lower parent). Never delegated downward.

**Post-parallel integration check:** re-run the project's verification on the
combined tree before accepting any member of the batch.

**Fix loop:** return to the SAME delegate with enumerated fixes — max 2 rounds. If
it can't be resumed with context, the re-spawn carries original brief + prior
self-report + fix list. Then:

- **Escalate to the band the evidence now implies** — not mechanically one rung.
- **Re-examine the brief before re-spawning.** Failure across tiers is better
  evidence of an underspecified brief than a weak model.
- **Global abort:** cumulative rounds ≥ 4 → stop delegating, do it in-session, log
  the misclassification.

**Never accept:** deleted/skipped tests, suppressed checks or lint rules,
out-of-scope edits.

## Handoff failure modes

| Symptom | Action |
|---|---|
| Output plausible but wrong after 2 rounds | escalate to the evidence-implied band; never a 3rd same-tier round |
| Delegate fired its escalation clause | answer the blocking question, then re-spawn; absorb only a remainder under the minimum size; log it |
| Delegate stalled or returned empty | likely a permission prompt — check first; re-spawn with pre-approved tools; absorb only a remainder under the minimum size |
| Handoff cut off (session stopped, timeout) | read its progress file; re-spawn the remainder in turn-sized pieces. A failed handoff is never permission to run the job on the parent |
| MODEL field ≠ requested tier | misroute — treat output as untiered; re-spawn correctly |
