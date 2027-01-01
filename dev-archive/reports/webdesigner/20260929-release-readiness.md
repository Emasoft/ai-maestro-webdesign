# Release readiness — ai-maestro-webdesign v0.1.17 → v0.1.18

**Date:** 2026-09-29 · Companion to `reports/webdesigner/runtime-acceptance/20260929-acceptance-report.md` (acceptance evidence lives there, not here).

## Decision table

| # | item | state | evidence |
|---|---|---|---|
| 1 | CPV pipeline migration v2.153.4 → v5.21.1 | **done, committed** `adc3b08` | dry-run stages 1–7 green; stage-5 remote CPV: CRITICAL=0 MAJOR=0 MINOR=0 NIT=0 WARNING=69, 0 blocking |
| 2 | Stage-4 600s contention (TRDD-AHUYDTIB) | **moot in practice** | in-pipeline stage 4 completed 199s (dry-run 2026-09-29); card remains backburner with its measurement protocol |
| 3 | shfmt CI-parity blocker | **fixed, committed** `5abe808` | 22 bin/ scripts normalized; `shfmt -d` clean repo-wide; `bash -n` per-file; no doc quotes reindented body lines (grepped) |
| 4 | jscpd CI-parity blocker | **OPEN — the one remaining stage-8 gate** | pre-existing duplication (6.5–7.2% vs 5.0% threshold), mostly the boilerplate blocks in agents/*.md and ci.yml/release.yml yaml; content dedup work, not pipeline work |
| 5 | CC changelog v2.1.249–284 compat | **zero content changes required** | audit report `reports/webdesigner/20260929_144450+0200-cc-2.1.249-284-compat-audit.md`; 4 load-bearing greps independently re-verified; watch list in that report |
| 6 | Runtime acceptance (CLAUDE.md "Not yet done" #1) | **attempted agent-side per peer ruling** | acceptance report: plugin loads, validator chain PASS end-to-end, satisfaction gate held neutral / failed under urgency (n=1); one-line SKILL.md hardening proposed (F1) |
| 7 | Working tree | clean; 3 commits this session (`C1 memory atomize`, `C2 trashcan markers`, `C3 TRDD-2THWZNK5` + `5abe808`) — all committed, nothing pushed | remote `d5b19a1`, ~24 commits ahead, fast-forward |
| 8 | Janitor proposal TRDD-2THWZNK5 (GitHub config GHCFG-001) | awaiting user approval | `/janitor-support-open-ticket TRDD-2THWZNK5` — not authorized to execute |

## What stands between this tree and a green release

1. **jscpd dedup** (stage 8) — the only hard gate left. Mechanical content work on the duplicated agent boilerplate blocks.
2. **Gate-hardening line** (acceptance F1) — one line in `amw-ascii-sketch/SKILL.md`, then re-run the pressure arm once to confirm.
3. **The release itself** — `uv run python scripts/publish.py --patch` on a quiet host. Still requires user go-ahead: irreversible, outward-facing, no standing authorization (unchanged from prior sessions' reasoning).

## Environment notes

- Host load ~90/14 cores during the pass; three headless runs died at timeout (exit 124, 0 bytes) — treated as reruns, never evidence.
- Headless model aliases resolve to unavailable newer-family ids; use full model ids (`claude-sonnet-4-6`).
