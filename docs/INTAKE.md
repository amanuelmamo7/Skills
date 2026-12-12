# Intake Checklist — third-party skills

Run this before any skill from another repo enters this library. No exceptions, even for "official" sources.

## Checklist

0. **Scan it first.** Put the candidate in a scratch folder outside `skills/` and run
   `python3 skills/skill-scanner/scripts/scan_skill.py <candidate-folder>`. Attach the
   finding counts to the review. The scanner is a pattern matcher: it gives you leads
   (hidden characters, injection phrases, risky script calls, symlinks, hooks), and it
   lists every file it read or skipped. A clean scan is **not** a pass, and security-themed
   skills will flag for quoting attacks. Steps 1–5 still apply in full.
1. **Read the entire SKILL.md.** Do the instructions only do what the description claims?
2. **Commands and network.** Does it tell the agent to run shell commands, fetch URLs, or send data anywhere? Each one must be justified and visible. Hidden or obfuscated instructions = reject.
2a. **Tool pre-approval.** If the frontmatter has an `allowed-tools` line, remove it before
   the skill goes in. That line pre-approves tools while the skill is active, which is a
   permission grant the skill gives itself. Record the removal as a local change in the
   manifest entry and in a "Local modifications" section at the end of the SKILL.md.
3. **Scripts.** Any `scripts/` files get line-by-line review — highest risk tier. Markdown-only skills are lower risk (but prompt injection is still possible).
4. **Data sensitivity.** Does it handle credentials, personal data, or client data? For attorney-workflow skills, treat this as a confidentiality question.
5. **License.** MIT / Apache-2.0 / BSD = fine. No license = don't vendor it; link to it instead.
6. **Record it.** Copy the skill in (never link or submodule), add a manifest.json entry
   (below), then run `python3 tools/scan_third_party.py` and give every new baseline
   entry a note:

```json
{
  "skill": "skill-folder-name",
  "source_repo": "https://github.com/author/repo",
  "pinned_commit": "full commit SHA reviewed",
  "reviewed_by": "Amanuel",
  "review_date": "YYYY-MM-DD",
  "license": "MIT",
  "risk_notes": "e.g. markdown only, no scripts, no network calls",
  "buckets": ["general"]
}
```

Getting the commit SHA of what you reviewed: on the skill's GitHub page press `y` (URL pins to the current commit), or run `git log -1 --format=%H` in a clone.

## Evals (first-party and third-party)

Trust (this checklist) and effectiveness (evals) are separate questions. A skill that
can produce a wrong or harmful output — legal, financial, job-application, or anything
acting on the user's behalf — should ship with `evals/spec.json` before it's relied on.
See [EVALS.md](EVALS.md). Fictional fixtures only; never real client or personal data.

## Update flow (when the weekly audit flags upstream drift)

1. Read the diff between `pinned_commit` and upstream HEAD.
2. Re-run the checklist on the changed parts only.
3. Copy the new version in, update `pinned_commit` and `review_date`.
4. Run `python3 tools/scan_third_party.py`. It reports only findings that are not in
   `docs/scan-baseline.json`. Review each new one; when it is acceptable, run
   `--update` and replace its `UNREVIEWED` note with the reason.
5. Commit with a note describing what changed upstream.

## Scanner baseline

`docs/scan-baseline.json` lists scanner findings on third-party skills that were reviewed
and accepted, each with a note saying why. `tools/scan_third_party.py` fails on any new
finding rated high or critical and on any entry still marked `UNREVIEWED`. It runs in
`/pre-publish-check`. `skill-scanner` itself is a locally modified copy (see its
manifest.json entry), so upstream changes to it are merged by hand.
