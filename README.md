# Skills

**A reviewed, pinned, and tested library of AI agent skills, built and maintained by an attorney.**

Agent skills are reusable instruction sets that tell an AI model how to do a specific job. Most skill collections are copy-and-paste. This one is governed the way a legal team governs a playbook: nothing enters without review, every third-party skill is pinned to the exact commit that was read, and the high-stakes skills carry tests that show they change what the model does.

**[Explore the skills graph](https://amanuelmamo7.github.io/Skills/graph.html)** · **[Try the contract anatomy explorer](https://amanuelmamo7.github.io/Skills/docs/contract-game.html)**

[![Interactive graph of every skill, its source, and how skills relate](docs/img/graph.png)](https://amanuelmamo7.github.io/Skills/graph.html)

## Start here

| If you want to see | Look at |
|---|---|
| Legal work product | The [attorney-workflow](#attorney-workflow) skills: [contract review against a playbook](skills/commercial-contract-review/SKILL.md), [research memos with mandatory contrary authority](skills/legal-research-memo/SKILL.md), [client advice letters](skills/client-advice-letter/SKILL.md), and ten more, each tagged to the SALI legal taxonomy |
| How AI tooling is governed | The [intake checklist](docs/INTAKE.md) every third-party skill passes, the [provenance record](manifest.json) of pinned commits and risk notes, and the [weekly drift audit](.github/workflows/drift-audit.yml) that flags upstream changes |
| Proof that it works | [Behavioral evals](docs/EVALS.md): each tested skill is run with and without the skill loaded, on fictional fixtures, to measure the difference. In the December 2026 batch, before that batch's fixes, eight legal skills averaged 87% of checks with the skill against 40% without, and each beat the baseline by 25 to 65 points: contract review passed 94.4% of checks with the skill against 38.9% without; research memos 100.0% against 55.6% |
| How an agent picks a skill | The generated [skills dispatcher](skills/skills-dispatcher/SKILL.md): one routing map with overlaps, pipelines, and risk caveats |
| A finished artifact | The [contract anatomy explorer](https://amanuelmamo7.github.io/Skills/docs/contract-game.html): 19 contract types and 297 headings drawn from public SEC exhibits, with a quiz mode |

[![Contract anatomy explorer showing the heading structure of a mutual NDA](docs/img/contract-game.png)](https://amanuelmamo7.github.io/Skills/docs/contract-game.html)

Skills I write myself sit alongside skills pulled from other repos that have passed the [intake checklist](docs/INTAKE.md).

**How this repo works**

- Every skill is a folder in [`skills/`](skills/) with a `SKILL.md` (plus optional `assets/`, `references/`, `scripts/`).
- [`index.json`](index.json) is the source of truth: every skill, its buckets, provenance, review status, and the relationships between skills. The tables below are generated from it.
- [`manifest.json`](manifest.json) is the provenance record for third-party skills — each pinned to the exact commit reviewed. Updates are diff-reviews, never blind re-pulls.
- [`.claude-plugin/`](.claude-plugin/) makes this repo installable in Claude Code: `/plugin marketplace add amanuelmamo7/Skills`
- Nothing here updates automatically. A skill enters or changes only after human review.
- A [weekly drift audit](.github/workflows/drift-audit.yml) compares every pinned commit against upstream and opens an issue when a vendored skill changed — run it manually anytime with `python3 tools/drift_audit.py`.
- [`graph.html`](graph.html) is an interactive view of the skills graph — open it in a browser.
- After ANY change to index.json, run `python3 tools/build.py` to regenerate plugins, README tables, and the graph.
- High-stakes skills carry **behavioral evals** in `skills/<id>/evals/spec.json` (marked ✓ in the dispatcher). They test whether a skill actually changes agent behavior, not just whether it's safe. See [docs/EVALS.md](docs/EVALS.md).

## Installing

Add the marketplace once, then install only the buckets you need:

```
/plugin marketplace add amanuelmamo7/Skills
/plugin install personal-assistant@amanuel-skills
/plugin install attorney-workflow@amanuel-skills
```

Available plugins: `skills-library` (everything), `general`, `web-application`, `attorney-workflow`, `market-analysis`, `personal-assistant`, `agent-infrastructure`, `dev-operations`, `software-architecture`, `hedera`.

Bucket plugins under [`plugins/`](plugins/) are **generated** from index.json by [`tools/build_plugins.py`](tools/build_plugins.py) — never edit them by hand. After adding or re-bucketing a skill, run `python3 tools/build_plugins.py` and commit the result.

## SALI alignment

Attorney-workflow skills are classified with concept labels and IRIs from the [SALI Legal Matter Standard Specification](https://sali.org) (LMSS), used with attribution under its CC BY-ND license. Tags are resolved against the canonical ontology by [`tools/lmss_align.py`](tools/lmss_align.py) — exact-label matches only, and the standard itself is never redistributed or modified here; the canonical version lives with the [SALI Alliance](https://github.com/sali-legal/LMSS).

## Buckets

<!-- GENERATED-BUCKETS:START (run tools/build_readme.py — do not edit by hand) -->
Buckets are metadata, not folders — a skill can live in more than one.

| Bucket | Skills | Status |
|---|---:|---|
| agent-infrastructure | 20 | active |
| dev-operations | 15 | active |
| personal-assistant | 14 | active |
| attorney-workflow | 13 | active |
| general | 13 | active |
| market-analysis | 11 | active |
| web-application | 9 | active |
| software-architecture | 8 | active |
| hedera | 5 | active |

### agent-infrastructure (third-party AAS + distilled first-party)

| Skill | Use it for |
|---|---|
| [`ai-agents-architect`](skills/ai-agents-architect/SKILL.md) | Agent system design patterns and sharp edges |
| [`autonomous-agent-patterns`](skills/autonomous-agent-patterns/SKILL.md) | Autonomous agent design patterns: loops, permissions, sandboxing |
| [`agent-orchestration-improve-agent`](skills/agent-orchestration-improve-agent/SKILL.md) | Methodology for measuring and improving an agent's performance |
| [`agent-self-scheduling`](skills/agent-self-scheduling/SKILL.md) | Scheduling unattended recurring agent runs (cron + pre-approved tools) — ⚠ see manifest |
| [`agent-memory-mcp`](skills/agent-memory-mcp/SKILL.md) | Persistent agent memory via external MCP server (webzler/agentMemory) — ⚠ see manifest |
| [`agent-install-runbook`](skills/agent-install-runbook/SKILL.md) | Checkpointed runbook for one agent installing a sibling agent, with rollback |
| [`agent-resume-protocol`](skills/agent-resume-protocol/SKILL.md) | Detect interruptions, log intent breadcrumbs, reconstruct state, resume one step |
| [`verify-before-trusting-memory`](skills/verify-before-trusting-memory/SKILL.md) | Live-test remembered facts before acting; date every fact update |
| [`launchagent-scheduling`](skills/launchagent-scheduling/SKILL.md) | LaunchAgents vs cron vs session-scoped scheduling, with manifest conventions |
| [`effective-agent-skills`](skills/effective-agent-skills/SKILL.md) | How to author effective agent skills, with a security checklist |
| [`skill-distiller`](skills/skill-distiller/SKILL.md) | Guardrails-first meta-skill: distill operational lessons into governed, falsifiable skills — evidence gate, boundary card, staleness falsifiers |
| [`model-delegation`](skills/model-delegation/SKILL.md) | Subscription-aware triage on every task (band, volume, risk, checkable): parent-aware model x effort routing, minimum-size handoffs, domain verification, per-task execution signature |
| [`session-gate`](skills/session-gate/SKILL.md) | Enforcement layer: PreToolUse gate blocks edits until Phase-0 triage recorded; manifest injection, self-silencing nudge, audited log with non-compliance tracking — ⚠ see manifest |
| [`begin-task`](skills/begin-task/SKILL.md) | Human-invoked Phase-0 ritual: dispatcher route, model-delegation triage, covenant check, gate record — the front door session-gate verifies |
| [`build-mcp-server`](skills/build-mcp-server/SKILL.md) | Entry point for building an MCP server: deployment model, tool design, auth, scaffold (Anthropic) — ⚠ see manifest |
| [`build-mcp-app`](skills/build-mcp-app/SKILL.md) | Add interactive UI widgets to an MCP server: forms, pickers, dashboards rendered in chat (Anthropic) — ⚠ see manifest |
| [`build-mcpb`](skills/build-mcpb/SKILL.md) | Package a local MCP server with its runtime as an installable .mcpb bundle (Anthropic) — ⚠ see manifest |
| [`skill-scanner`](skills/skill-scanner/SKILL.md) | Scan a skill for prompt injection, risky scripts, secrets and excess permissions before intake (Sentry; locally modified) — ⚠ see manifest |
| [`gha-security-review`](skills/gha-security-review/SKILL.md) | Review GitHub Actions workflows for attacks an outsider could run, with traced exploit paths (Sentry) — ⚠ see manifest |
| [`writing-skills`](skills/writing-skills/SKILL.md) | Test a skill before writing it: watch an agent fail without it, then match the guidance to the failure (locally modified) — ⚠ see manifest |

### dev-operations (distilled from [StreamSmart](https://streamsmart.app) project practice)

| Skill | Use it for |
|---|---|
| [`ai-build-house-rules`](skills/ai-build-house-rules/SKILL.md) | 26-rule structural contract for building safely with AI assistance |
| [`security-audit-vibe-coded-app`](skills/security-audit-vibe-coded-app/SKILL.md) | Repeatable security-audit methodology for AI-built apps, confidence-scored findings |
| [`adversarial-fresh-context-audit`](skills/adversarial-fresh-context-audit/SKILL.md) | Monthly fresh-context multi-agent audit; P0/P1/P2 findings gate the close |
| [`incident-runbook`](skills/incident-runbook/SKILL.md) | Incident runbook format: symptoms, diagnosis, mitigation, recovery, post-incident |
| [`secret-rotation-drill`](skills/secret-rotation-drill/SKILL.md) | Blast-radius-ordered secret rotation with quarterly drills and emergency mode |
| [`solo-founder-oncall-policy`](skills/solo-founder-oncall-policy/SKILL.md) | One-person on-call policy: SLOs, routing, severity taxonomy, honest gaps |
| [`postgres-migration-rollback-policy`](skills/postgres-migration-rollback-policy/SKILL.md) | Forward-fix-first migrations, down-files as documentation, PITR recovery |
| [`cloud-cost-guardrails`](skills/cloud-cost-guardrails/SKILL.md) | Hard-cap vs alert-only cost enforcement, worst-case burn math, upgrade triggers |
| [`pre-deploy-gate`](skills/pre-deploy-gate/SKILL.md) | Encode house rules as CI gates: custom checks, ephemeral-DB migration verification |
| [`cloud-account-hardening`](skills/cloud-account-hardening/SKILL.md) | Account bootstrap with root-of-trust ordering and hardware-key 2FA |
| [`solo-founder-build-plan`](skills/solo-founder-build-plan/SKILL.md) | Contract-files discipline, build vs review phases, when to buy expert review |
| [`workflow-automation`](skills/workflow-automation/SKILL.md) | Workflow-engine patterns: n8n, Temporal, Inngest |
| [`verification-before-completion`](skills/verification-before-completion/SKILL.md) | No claim that work is done, fixed or passing without running the check first and reading its output |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Find the root cause before proposing any fix; question the design after two failed fixes — ⚠ see manifest |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Write a failing test first, watch it fail, then write the minimum code to pass |

### personal-assistant (from Bari + Cowork, plus reviewed third-party)

| Skill | Use it for |
|---|---|
| [`morning-brief`](skills/morning-brief/SKILL.md) | Daily start-of-day brief: calendar, filtered email signal, tasks |
| [`evening-wrap`](skills/evening-wrap/SKILL.md) | End-of-workday wrap: tomorrow's calendar, honest review of today |
| [`weekly-wrap`](skills/weekly-wrap/SKILL.md) | Friday synthesis of the week's logs: themes, time allocation |
| [`memory-maintenance`](skills/memory-maintenance/SKILL.md) | Weekly distillation of raw logs into durable long-term memory |
| [`assistant-heartbeat`](skills/assistant-heartbeat/SKILL.md) | Periodic rotating check (email/calendar/cron health) |
| [`meeting-reminder`](skills/meeting-reminder/SKILL.md) | Deterministic no-LLM voice reminders 20 minutes before meetings |
| [`morning-music-alarm`](skills/morning-music-alarm/SKILL.md) | Sonos wake-up music via curl-only SOAP |
| [`daily-brief-export`](skills/daily-brief-export/SKILL.md) | Token-protected JSON endpoint exporting calendar/email/tasks |
| [`internal-comms`](skills/internal-comms/SKILL.md) | Status reports, leadership updates, and newsletters in repeatable formats (Anthropic) |
| [`time-ledger`](skills/time-ledger/SKILL.md) | Natural-language time tracking into user's own Notion DB |
| [`privacy-mask`](skills/privacy-mask/SKILL.md) | PII/secret redaction in screenshots via OCR — ⚠ see manifest |
| [`proactive-announce-policy`](skills/proactive-announce-policy/SKILL.md) | Deterministic voice/chat/silence announce routing with state-file dedup |
| [`task-capture`](skills/task-capture/SKILL.md) | Parse chat task requests, post to task API, confirm, fallback |
| [`vip-list-management`](skills/vip-list-management/SKILL.md) | VIP-senders file with manual tiers and protected auto-generated block |

### attorney-workflow

| Skill | Use it for |
|---|---|
| [`daily-legal-workflow-app-ideas`](skills/daily-legal-workflow-app-ideas/SKILL.md) | Daily legal-AI research digest + app-idea brainstorm with run-memory dedup · SALI: Legal Services Industry |
| [`contract-anatomy`](skills/contract-anatomy/SKILL.md) | Commercial-contract heading taxonomy (19 types, 297 headings from SEC/Justia exhibits) + explorer/quiz game; classify, compare, and extend contract structures · SALI: Contract Law |
| [`commercial-contract-review`](skills/commercial-contract-review/SKILL.md) | Playbook-driven first-pass contract review: ranked issue table with quoted clauses, fallbacks, escalation flags · SALI: Contract Law; Document Review |
| [`litigation-hold-and-triage`](skills/litigation-hold-and-triage/SKILL.md) | Dispute intake triage + litigation-hold notice drafting — counsel decides, the skill structures · SALI: Legal Hold Management |
| [`legal-research-memo`](skills/legal-research-memo/SKILL.md) | Verification-disciplined research memos: tiered citations, mandatory contrary authority, calibrated answers · SALI: Legal Research; Brief / Memorandum of Law |
| [`regulatory-change-analysis`](skills/regulatory-change-analysis/SKILL.md) | New rule → calibrated applicability, cited obligations table, gap analysis, ranked actions · SALI: Regulatory Compliance |
| [`contract-dispute-analysis`](skills/contract-dispute-analysis/SKILL.md) | Sequential UCC/common-law dispute analysis: governing law → formation → defenses → terms → breach → excuses → remedies, contested-nodes-only depth · SALI: Contract Law; Dispute Service |
| [`authority-synthesis`](skills/authority-synthesis/SKILL.md) | Cases → usable rule: per-element case charting, implicit-rule synthesis with labeling, load-bearing case illustrations · SALI: Legal Research |
| [`legal-writing-editor`](skills/legal-writing-editor/SKILL.md) | Four-pass editing gate for legal drafts: architecture parity, flow, sentences, mechanics — edits style, flags substance · SALI: A103 Draft/revise |
| [`client-advice-letter`](skills/client-advice-letter/SKILL.md) | Client-facing translation of analysis: plain-English answer up front, options with tradeoffs, calibration that survives translation · SALI: Letter Communication |
| [`negotiation-prep`](skills/negotiation-prep/SKILL.md) | Negotiation preparation: reservation/target/BATNA quartet, perspective-taking map, anchoring and concession strategy, bias checklist · SALI: Contract Negotiation Management |
| [`mediation-prep`](skills/mediation-prep/SKILL.md) | Party-side mediation preparation: mediation statement, interest map, settlement ranges, caucus strategy, process readiness · SALI: Mediation Practice; Alternative Dispute Resolution Practice |
| [`tax-analysis`](skills/tax-analysis/SKILL.md) | Federal income tax four-stage framework (income, deductions, timing, attribution) + SALT constitutional overlay + Subchapter K entity overlay (partnerships/LLCs: formation, allocations, distributions, sales of interests, S corp contrast) — reads the actual IRC at runtime via a 1,896-section page index · SALI: Tax Law |

### general (third-party AAS + distilled first-party)

| Skill | Use it for |
|---|---|
| [`bulletmind`](skills/bulletmind/SKILL.md) | Any input into clean hierarchical bullet notes |
| [`professional-proofreader`](skills/professional-proofreader/SKILL.md) | Proofread and correct documents while preserving voice |
| [`research-prompt`](skills/research-prompt/SKILL.md) | Turns vague asks into one precise deep-research prompt |
| [`efficient-web-research`](skills/efficient-web-research/SKILL.md) | Token-efficient web research protocol |
| [`decision-log-keeping`](skills/decision-log-keeping/SKILL.md) | Append-only decision log with an index, five statuses, a significance threshold and supersede rules |
| [`deferred-work-register`](skills/deferred-work-register/SKILL.md) | What / why-not-now / trigger register for consciously postponed work, with a periodic sweep |
| [`ledger-keeping`](skills/ledger-keeping/SKILL.md) | Per-project Ledger of state and history files: which record files to keep, the entry-file index, dated handoffs, lessons and changelog rules |
| [`concise-planning`](skills/concise-planning/SKILL.md) | Plan work concisely before executing multi-step tasks |
| [`product-manager-toolkit`](skills/product-manager-toolkit/SKILL.md) | PM toolkit: RICE prioritization and customer-interview analysis scripts — ⚠ see manifest |
| [`skills-dispatcher`](skills/skills-dispatcher/SKILL.md) | Routing map of the whole library: buckets, preferences, pipelines, caveats (generated) |
| [`begin-task`](skills/begin-task/SKILL.md) | Human-invoked Phase-0 ritual: dispatcher route, model-delegation triage, covenant check, gate record — the front door session-gate verifies |
| [`adversarial-review`](skills/adversarial-review/SKILL.md) | Single-critic stress test of a finished artifact; every critical finding needs a reproduction (locally modified) — ⚠ see manifest |
| [`council-review`](skills/council-review/SKILL.md) | Five advisors with different reasoning methods, anonymous peer review, a devil's advocate, then a chairman's verdict — ⚠ see manifest |

### market-analysis (from Sefer)

| Skill | Use it for |
|---|---|
| [`pre-market-brief`](skills/pre-market-brief/SKILL.md) | Morning market rundown: overnight tape, catalysts, earnings docket |
| [`post-market-brief`](skills/post-market-brief/SKILL.md) | End-of-day wrap + gainers tracking with catalyst verification |
| [`macro-readthrough`](skills/macro-readthrough/SKILL.md) | CPI/PCE/NFP/GDP/FOMC prints: what's under the headline |
| [`weekly-deep-dive`](skills/weekly-deep-dive/SKILL.md) | Weekly aggregation of daily gainers: what held, what faded |
| [`stock-deep-dive`](skills/stock-deep-dive/SKILL.md) | 12-section deep-dive on a single stock's big move |
| [`company-thesis`](skills/company-thesis/SKILL.md) | Full company thesis: what's priced in, bull/bear cases, catalysts |
| [`trend-justification`](skills/trend-justification/SKILL.md) | Is this rally justified? Observed/Implied/Actual/Gap framework |
| [`pointed-analysis`](skills/pointed-analysis/SKILL.md) | Sharp one-off market questions: direct answer, fetch log, falsifiers |
| [`gainers-tracking`](skills/gainers-tracking/SKILL.md) | Daily-to-quarterly gainers tracking schema with catalyst-pattern library |
| [`investor-profile-template`](skills/investor-profile-template/SKILL.md) | Financial-profile template: horizon, risk, liquidity, watchlist, delivery preferences |
| [`analyst-house-style`](skills/analyst-house-style/SKILL.md) | Eight non-negotiable analysis rules as a pre-ship rigor checklist |

### web-application (third-party, from Agentic Awesome Skills — per-skill pins in manifest.json)

| Skill | Use it for |
|---|---|
| [`form-cro`](skills/form-cro/SKILL.md) | Form conversion-rate optimization methodology |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Design direction and visual quality guidance for web UI |
| [`frontend-developer`](skills/frontend-developer/SKILL.md) | Frontend engineering persona and capability catalog |
| [`nextjs-app-router-patterns`](skills/nextjs-app-router-patterns/SKILL.md) | Next.js App Router patterns and playbook |
| [`nextjs-best-practices`](skills/nextjs-best-practices/SKILL.md) | Next.js App Router principles and best practices |
| [`react-best-practices`](skills/react-best-practices/SKILL.md) | React and Next.js performance guide adapted from Vercel's published guidance (45 rules) |
| [`seo-audit`](skills/seo-audit/SKILL.md) | Diagnostic-only SEO audit framework |
| [`shadcn`](skills/shadcn/SKILL.md) | shadcn/ui component workflows via the official CLI — ⚠ see manifest |
| [`tailwind-patterns`](skills/tailwind-patterns/SKILL.md) | Tailwind CSS v4 patterns and reference |

### software-architecture (third-party, from Agentic Awesome Skills — per-skill pins in manifest.json)

| Skill | Use it for |
|---|---|
| [`cqrs-implementation`](skills/cqrs-implementation/SKILL.md) | CQRS command/query separation with read-model synchronization |
| [`ddd-context-mapping`](skills/ddd-context-mapping/SKILL.md) | Mapping relationships between bounded contexts |
| [`ddd-strategic-design`](skills/ddd-strategic-design/SKILL.md) | Bounded contexts, subdomains, and strategic DDD |
| [`ddd-tactical-patterns`](skills/ddd-tactical-patterns/SKILL.md) | Entities, value objects, aggregates, and tactical DDD patterns |
| [`event-store-design`](skills/event-store-design/SKILL.md) | Designing an append-only event store for event sourcing |
| [`projection-patterns`](skills/projection-patterns/SKILL.md) | Building read-model projections from event streams |
| [`saga-orchestration`](skills/saga-orchestration/SKILL.md) | Distributed transactions via sagas and compensating actions |
| [`dbt-transformation-patterns`](skills/dbt-transformation-patterns/SKILL.md) | dbt data-transformation modeling patterns |

### hedera

| Skill | Use it for |
|---|---|
| [`agent-kit-plugin`](skills/agent-kit-plugin/SKILL.md) | Build custom Hedera Agent Kit plugins and BaseTool tools (Zod params, prompts, mutation/query) |
| [`agent-kit-hook`](skills/agent-kit-hook/SKILL.md) | Non-blocking Hedera Agent Kit hooks: logging, audit trails, metrics around tool calls |
| [`agent-kit-policy`](skills/agent-kit-policy/SKILL.md) | Blocking Hedera Agent Kit policies: thresholds, allowlists, rate limits that stop tool calls |
| [`hedera-consensus-service`](skills/hedera-consensus-service/SKILL.md) | Hedera Consensus Service (HCS) in JS: topics, messages, subscriptions, audit-trail patterns |
| [`hedera-token-service`](skills/hedera-token-service/SKILL.md) | Hedera Token Service (HTS) in JS: create/mint/transfer tokens and NFTs, compliance keys, fees |
<!-- GENERATED-BUCKETS:END -->

## Adding a skill

- **I wrote it:** drop the folder in `skills/`, add a node to `index.json`.
- **Pulled from GitHub:** run the [intake checklist](docs/INTAKE.md) first, then add to `manifest.json` (pinned commit) and `index.json`.

## Provenance

| Origin | What came from it |
|---|---|
| Sefer (`~/.openclaw/workspace-sefer`) | All 8 market-analysis skills |
| Bari (`~/.openclaw/workspace`) | 8 assistant skills |
| Cowork (`~/Documents/Claude/Scheduled`) | 4 scheduled-task skills |
| [Agentic Awesome Skills](https://github.com/sickn33/agentic-awesome-skills) @ `5e31f23` | 23 skills: 9 web-application, 5 agent-infrastructure, 5 general, 4 personal-assistant (intake 2026-07-15; 11 rejected — see manifest.json) |
| [hedera-skills](https://github.com/hedera-dev/hedera-skills) @ `8b1fccd` | 5 hedera skills: agent-kit-plugin, agent-kit-hook, agent-kit-policy, hedera-consensus-service, hedera-token-service (intake 2026-11-07, Apache-2.0; other 20 skills not taken) |
| [claude-plugins-official](https://github.com/anthropics/claude-plugins-official) @ `4e594c2` | 3 agent-infrastructure skills from Anthropic's `mcp-server-dev` plugin: build-mcp-server, build-mcp-app, build-mcpb (intake 2026-12-09, Apache-2.0; replaces the retired `mcp-builder`) |
| [getsentry/skills](https://github.com/getsentry/skills) @ `a582c51` | 2 agent-infrastructure skills: skill-scanner (locally modified, see manifest.json), gha-security-review (intake 2026-12-10, Apache-2.0) |
| [obra/superpowers](https://github.com/obra/superpowers) @ `522986d` | 4 skills: verification-before-completion, systematic-debugging, test-driven-development (dev-operations), writing-skills (agent-infrastructure, locally modified) (intake 2026-12-12, MIT) |
| [ngmeyer/skills](https://github.com/ngmeyer/skills) @ `a6a070d` | 2 general skills: adversarial-review (locally modified), council-review (intake 2026-12-12, MIT; skillforge rejected, see manifest.json) |

**Last upstream sync: 2026-11-19.** 31 Agentic Awesome Skills entries were diff-reviewed and re-pinned to `444f05e`; one (`react-best-practices`) was held at its earlier pin and adopted on 2026-12-17 after a full read of the rewritten guide (now pinned to `d09d0c6`). Three others held at that sync (`gemini-deep-research`, `audio-transcriber`, `mcp-builder`) were retired on 2026-12-09; reasons and restore steps are under `retired` in [manifest.json](manifest.json). The commits in the table above are the original intake commits; the current pin for every third-party skill is in [manifest.json](manifest.json). One adopted update changed a skill's character rather than its details: upstream rewrote `frontend-design`, dropping its opinionated anti-template stance. It is adopted on trial, and the revert steps and trigger are in [DEFERRED.md](DEFERRED.md).

Originals were copied, never moved. Scripts keep machine-specific paths as working references.

*Seeded 2026-07-15 from the AI Skills library (built 2026-07-14).*
