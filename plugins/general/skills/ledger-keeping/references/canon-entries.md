# Canon entry formats

All three files are add-only: put each new entry at the top, and never change the text of an earlier one. The only permitted touches to an existing entry are a dated update line beneath it and moving it unchanged to an archive file.

## LESSONS.md

```
## L<number> - <short name> (YYYY-MM-DD)
**What happened:** <the mistake or surprise, in one or two lines>
**Root cause:** <why it happened; ask "why" until it stops being a symptom>
**Changed:** <the rule, skill, check or hook added - with its location>
```

- Number entries and never renumber.
- `Changed:` is required. If nothing changed, write `Changed: nothing (observation only)`.
- When a later change replaces the fix, append `**Update (YYYY-MM-DD):** ...` beneath; do not edit the original lines.
- A correction given twice becomes a rule in the entry file, and the lesson's `Changed:` line points to it.

## CHANGELOG.md

```
## YYYY-MM-DD            (or a version number, where the project has releases)
### Added
- <what a user or operator can now do>
### Changed
- <behaviour that is different>
### Fixed
- <what was broken>
### Removed
- <what is gone>
```

- Written for a person reading later, not generated from commits.
- Omit empty groups.
- For anything that runs in production, add an `### Incidents` group: what broke, when, and where the write-up is.
- Skip this file where git or PR history already answers "what changed and when".

## FEEDBACK.md

```
## YYYY-MM-DD - <who, by role>
> <their words, verbatim where possible>
**Context:** <what they were doing>
**Follow-up:** <pointer to the decision, changelog entry or deferred item - or "none yet">
```

- Attribute by role ("tester", "client contact"), not by personal detail.
- The response to feedback is recorded elsewhere; this file only points to it.
