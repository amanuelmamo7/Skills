# Risk caveats and dependencies

Generated from index.json. Do not edit by hand — run `python3 tools/build.py`.
Read the line for a skill before invoking it, then its note in manifest.json.

## Risk caveats (⚠ skills)

- `shadcn` — third-party, RUNS COMMANDS: instructs npx shadcn CLI use on demand (auto-run at load removed upstream 2026-11-19); npm supply-chain exposure — see manifest.json
- `agent-self-scheduling` — third-party, HIGH CONSEQUENCE: unattended execution — explicit user request only, see manifest
- `agent-memory-mcp` — third-party, DELEGATED TRUST: external server unvetted — see manifest
- `privacy-mask` — third-party, DELEGATED TRUST: external pip package unvetted — see manifest
- `product-manager-toolkit` — third-party, RUNS SCRIPTS (clean, stdlib-only, no network)
- `session-gate` — first-party ⚠ — RUNS SCRIPTS + WRITES GLOBAL CONFIG: installer merges hooks into ~/.claude/settings.json (explicit user request + proposed-diff gate + backup only); hook scripts execute on every session start, prompt, and edit; kill switch SESSION_GATE_DISABLE=1 at claude launch; fail-open
- `build-mcp-server` — third-party (Anthropic, official), markdown only; RUNS COMMANDS: fetches claude.com docs at start, guides npm/npx/pip installs and wrangler deploy
- `build-mcp-app` — third-party (Anthropic, official), markdown only; RUNS COMMANDS: guides npm installs and npx mcp-remote for testing
- `build-mcpb` — third-party (Anthropic, official), markdown only; RUNS COMMANDS: guides npm/pip installs and npx @anthropic-ai/mcpb pack/sign
- `skill-scanner` — third-party (Sentry), RUNS SCRIPTS: bundled Python scanner, locally modified to be stdlib-only, read-only, no network
- `gha-security-review` — third-party (Sentry), markdown only; RUNS COMMANDS: read-only grep/ls over workflow files; tool pre-approval line removed locally
- `systematic-debugging` — third-party, RUNS SCRIPTS: bundles find-polluter.sh, which runs npm test once per test file
- `writing-skills` — third-party, RUNS SCRIPTS: bundles render-graphs.js, which runs Graphviz dot and writes SVG files; locally modified
- `adversarial-review` — third-party, RUNS COMMANDS: gh pr view/diff pulls pull-request text into the agent; locally modified
- `council-review` — third-party, RUNS COMMANDS: gh pr view and git log; spawns 5 to 12 subagents per run

## Dependencies (what a skill needs before it works)

- `morning-brief` needs `daily-brief-app` (personal dashboard + task/calendar/email API (Vercel-hosted))
- `evening-wrap` needs `daily-brief-app` (personal dashboard + task/calendar/email API (Vercel-hosted))
- `assistant-heartbeat` needs `openclaw-gateway` (local agent host running Bari and Sefer; webhook-triggered turns)
- `meeting-reminder` needs `launchd` (schedules recurring agent jobs (survives sleep/reboot))
- `morning-music-alarm` needs `sonos` (voice/audio announce channel)
- `proactive-announce-policy` needs `telegram-bot` (chat delivery channel to/from Bari)
- `proactive-announce-policy` needs `sonos` (voice/audio announce channel)
- `begin-task` needs skill `model-delegation`
