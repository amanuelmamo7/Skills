# Standing Policy Block (Setup C)

Installs the delegation policy into the user's global CLAUDE.md (CLI:
`~/.claude/CLAUDE.md`; Cowork: global instructions). This is a persistent,
session-spanning behavior change — follow the procedure exactly. Install only on
explicit user request.

## Install procedure (proposed-diff gate — never a blind append)

1. **Idempotency check:** search the target file for `## Model delegation (standing
   policy)`. Present → already installed; offer the update path below instead of
   appending a duplicate.
2. **Propose:** write the block to `<target>.proposed`, show the user the diff
   against the current file, and state in one line what the change does.
3. **Apply on approval only.** Then delete the `.proposed` file.
4. Tell the user the removal path (below) — an install without a known uninstall is
   incomplete.

**Update:** replace the existing block between its `## Model delegation (standing
policy)` header and the next `##` header (or EOF), via the same proposed-diff gate.

**Removal:** delete that same section. No other state exists.

## The block

---

## Model delegation (standing policy)

Scope: binds the top-level session only. A delegate executing a brief does not
re-triage and does not sub-spawn.

Before any substantive work (files, analysis, research deliverables, multi-tool
execution), load the `model-delegation` skill and state its one-line triage. Do not
depend on a manually invoked ritual. Plain conversational exchanges are exempt; no
task is exempt merely because it is short.

A "delegate" result is my standing request to hand the work to the model and effort
the skill names; do not wait to be asked again. Keep work in-session where the
skill's routing, never-delegate list, confidentiality gate, or minimum-size rule
says to, and say which. Tool-permission and approval rules are unchanged.

If this conversation's model or effort is plainly wrong for the task, say so in one
line before starting. On a Fable conversation, stop at about twenty tool calls of
in-session execution and hand the rest off or ask me. Re-triage whenever the plan or
scope changes.

Close every triaged task, delegated or not, with the skill's execution signature.
Never report a model, effort or usage figure that cannot be observed.

If the skill is unavailable, say so.

---

## Calibration

After roughly a week of real use, compare kept and delegated tasks using usage-bar
readings taken before and after each task (Claude apps: Settings → Usage; Claude
Code: the usage command's session figures), logged privately outside any public
repo. Judge by accepted tasks per 1% of weekly allowance, not delegation count.
Raise the skill's minimum-size rule if handoffs cost more than in-session work;
lower it if the parent keeps doing LARGE ROUTINE execution itself.
