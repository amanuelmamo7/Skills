---
name: model-delegation
description: Subscription-aware task-model routing — one-line triage on every substantive task, expensive-model judgment without expensive-model execution, and a per-task execution signature. Use before any substantive work (files, analysis, research deliverables, multi-tool execution), when the user says "triage this", "delegate this", "use a cheaper model", "have haiku/sonnet do it", "parallelize this", "this is burning tokens", or asks which model or effort should handle something. Differentiator - routes work across model tiers within a session based on which model is running the conversation; agent-self-scheduling schedules unattended runs (never this skill's job); concise-planning plans steps, this skill decides who executes them.
---

# Model Delegation

Spend the expensive model on judgment (assessment, brief, review), not execution.
Triage is always run; delegation is conditional.

## Phase 0 — State check (once per session)

1. **Identify the parent** — the model running this conversation, and its effort
   if visible. Routing depends on it (Phase 1 table).
2. **Confirm the spawn mechanism**: subagent with a `model` parameter (or an agent
   definition with pinned `model:` frontmatter). If neither exists, triage and the
   signature still apply; delegation does not.
3. **Identify billing**: API/usage-billed or subscription seat (Pro/Max/Team).
   It picks the cost table.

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

Consequence on a subscription: the big saving is moving execution off Fable. Opus →
Sonnet saves only ~30%, which rarely covers a handoff. Effort level may matter as
much as the model.

**Fixed handoff cost.** Every handoff pays a start-up cost independent of the task
(~97,000 tokens per handoff measured in the Claude app, 2026-12-10; caching discount
unknown). **Minimum-size rule (provisional, calibrate):** hand off only work expected
to need more than ~10 tool calls or to produce a long or multi-file deliverable.

**In-session ceiling (provisional).** The size rule cuts both ways. On a Fable
parent, in-session execution is capped at ~10 tool calls per task. Count the calls
that do the task's work: reading, searching, running, writing. Image and screenshot
reads count double. Loading a skill is not counted. State the budget in the triage
line. At the cap, STOP: hand the remainder off, or get the user's explicit go-ahead
to continue. Being part-way through is not a reason to continue.

**Size the route against the cap before starting.** If the pieces the route names
cannot all be done inside the cap, say so in the triage line and hand off the pieces
that do not fit. Every piece ends one of three ways: done with its named skill
loaded, handed off, or reported as not done. A piece is never done from general
knowledge in place of its named skill.

## Triage — always run

Every substantive task gets a one-line triage, even when the work then stays
in-session. **Re-triage** whenever the plan changes: a new method, a wider scope, or
the in-session ceiling reached. Scope beyond what the user approved is also a
stop-and-ask, whatever the triage says. Skipping delegation and skipping triage are separate decisions. Only
plain conversational exchanges needing neither real reasoning nor real execution
bypass triage. No task is exempt merely because the answer is short or has few steps.

## Phase 1 — Assessment (structurally bounded)

One word or one line each — if you are writing paragraphs, you have left assessment:

1. **Difficulty band** (reasoning needed, not size): TRIVIAL / ROUTINE / STANDARD / COMPLEX / FRONTIER
2. **Volume** (files, rows, pages, tool calls): SMALL / LARGE
3. **Risk**: HIGH if it touches security, auth, payments/money movement,
   client/matter/personal data, architecture, or irreversible operations. Else LOW.
4. **Checkable**: YES if correctness can be established by running something,
   recomputing, or comparing to source text; NO if it rests on judgment where a
   wrong answer looks plausible.
5. **Self-contained**: can a brief be written without this conversation's context?
   File paths, screenshots and earlier findings all fit in a brief. NO requires
   naming the specific context that cannot be briefed; otherwise it is YES.

Example: extracting 100 contract clauses is ROUTINE but LARGE (good handoff);
deciding whether one clause is materially ambiguous is COMPLEX but SMALL (may
warrant the top model for three sentences).

**Routing by parent** (only work above the minimum size is handed off):

| Parent | Keep | Hand off |
|---|---|---|
| Fable | judgment, the brief, review | execution → Opus at low/medium effort by default; Sonnet for LARGE + Checkable ROUTINE. Delegation pays most here. |
| Opus | in-session by default | DOWN only if LARGE + Self-contained + Checkable → Sonnet (Haiku only for mechanical, machine-checkable work). UP to Fable only for FRONTIER, or final review of HIGH-risk output that is not Checkable. |
| Sonnet / Haiku | TRIVIAL–STANDARD | COMPLEX and FRONTIER → up |

- Haiku follows a brief less tightly (one stray out-of-brief tool call observed in
  testing); brief it fully explicitly.
- Send a short brief, never the conversation.
- Do not climb the ladder mechanically; if a task clearly needs the top model, start there.
- **Wrong parent:** if the parent model or effort is plainly wrong for the task (a
  FRONTIER, context-bound task in an Opus chat; routine work in a long Fable chat),
  say so in one line BEFORE starting and recommend a fresh, task-scoped chat on the
  right model. This skill cannot change the conversation's model or effort; only the
  user can. Switching a long conversation upward makes the stronger model re-read the
  whole history — prefer a handoff or a fresh chat.
- **Max effort is evidence-triggered only** (the app labels it 3.5× or more usage):
  use it after a lower setting demonstrably failed, never as a default.
- **Long threads** re-read their history every turn; when a thread is long and the
  next task is unrelated, recommend a fresh chat.

**Two-dial rule** for borderline bands: prefer the stronger model at lower effort
over the weaker model at maximum effort.

**KEEP list — never delegate the task itself:** security-sensitive logic, credential
handling, client/matter data processing, architecture decisions, work the user
assigned to you personally.

HIGH-risk is *wider* than KEEP. Auth flows, payment-adjacent code, and irreversible
operations MAY be delegated when band-appropriate — HIGH risk changes the *review*
(Phase 3), not the router. If that posture is ever wrong for a domain, add it to KEEP.

**Confidentiality gate on the brief:** the brief travels into the delegate's
transcript. Scrub client names, matter identifiers, secrets, and `.env` values
before spawning — a clean task with a dirty brief is a KEEP violation by the back
door. This becomes an egress question if non-Claude delegates are wired in.

**Standing authorization:** where the user's standing instructions (global
instructions, CLAUDE.md, or this skill installed as policy) call for triage and
delegation, a "delegate" result IS the user's request to hand off — do not wait to be
asked again. The KEEP list, the confidentiality gate, and all tool-permission and
action-approval rules still apply.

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

## Execution signature — every triaged task

Close EVERY triaged task, kept or delegated, with one line of observables only:

```
triage: <BAND> / <RISK> · ran on: <model> · effort: <requested level | not visible> · delegated: <no | model/effort> · calls: <in-session tool calls> · skills: <loaded, in order | none> · not loaded: <named skill (reason) | none> · review: <what was checked> · usage: <before→after reading | n/a>
```

`skills` lists what was actually loaded, by you or by a delegate. `not loaded` lists
every skill the opening route named as `primary` or `also` that was not loaded, each
with its reason. Skills under `considered, not used` appear in neither field. The two
fields together account for every `primary` and `also` skill in the opening route.

Never state a model, effort or usage figure the runtime cannot show. Delegates
cannot see their own effort — report it as "requested". Examples:

```
triage: STANDARD / LOW · ran on: Opus 5.5 · effort: not visible · delegated: no · calls: 6 · skills: systematic-debugging, verification-before-completion · not loaded: none · review: tests pass · usage: n/a
triage: ROUTINE / LOW · ran on: Fable 5.2 · effort: not visible · delegated: sonnet/medium (requested) · calls: 3 · skills: commercial-contract-review · not loaded: legal-writing-editor (its piece was handed back undone) · review: gate clean, 100/100 rows vs source · usage: 41%→43% weekly
```

**Measurement:** in the Claude apps, read the usage bars (Settings → Usage) before
and after a task; in Claude Code use the usage command's session figures. Keep
readings in a private log outside any public repo. The metric is accepted tasks per
1% of weekly allowance — not number of delegations.

## Failure modes

| Symptom | Action |
|---|---|
| Output plausible but wrong after 2 rounds | escalate to the evidence-implied band; never a 3rd same-tier round |
| Delegate fired its escalation clause | answer the blocking question, then re-spawn; absorb only a remainder under the minimum size; log it |
| Delegate stalled or returned empty | likely a permission prompt — check first; re-spawn with pre-approved tools; absorb only a remainder under the minimum size |
| Handoff cut off (session stopped, timeout) | read its progress file; re-spawn the remainder in turn-sized pieces. A failed handoff is never permission to run the job on the parent |
| Assessment producing paragraphs | structural bound violated — one line per variable |
| Fable parent past the in-session ceiling, or any parent doing LARGE execution 3+ turns | red flag: stop and re-triage NOW |
| About to skip a named skill "to stay inside the call budget" | skill loads are outside the ceiling: load it, or hand its piece off |
| The cap was spent before the primary skill loaded | the primary loads before the first work call; stop, load it, then hand off or ask |
| MODEL field ≠ requested tier | misroute — treat output as untiered; re-spawn correctly |
| Signature reports an unobservable figure | strike it; write "not visible" or "n/a" |

## Standing-policy install

Only on explicit user request: read `references/policy-block.md` and follow its
proposed-diff procedure (never a blind append), including the idempotency check,
top-level-only binding, and removal instructions.

## What would make this skill wrong

- API prices or subscription ratios move, or published figures contradict the
  unofficial ratios — Phase 0 tables rot first; recalibrate
- Two calibration rounds show handoffs costing more than in-session work — the
  minimum-size rule is miscalibrated; recalibrate before trusting the router
- The fixed handoff cost changes materially (caching, surface changes)
- The effort parameter's semantics change — the two-dial rule inherits its meaning
- Spawn mechanics change (model param renamed/removed, worktree semantics)
- A delegate tier gains default sub-spawning — the recursion guard must move from
  template text to enforcement

---

Pattern provenance: task-type→model mapping seeded by autonomous-agent-patterns §1.2
(this library) and substantially extended; tier positioning and effort guidance from
Anthropic's model docs; band structure and checklist shape adapted (rewritten, not
copied) from reviewed community rubrics.
