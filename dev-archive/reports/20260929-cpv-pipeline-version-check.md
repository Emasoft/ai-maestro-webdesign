# CPV pipeline version check — ai-maestro-webdesign `scripts/publish.py`

Date: 2026-09-29. Read-only check; no files in the repo were modified.

## Answers

### 1. What pipeline version does this repo implement?

The repo's `scripts/publish.py` (1970 lines, 12 stage functions, 11-stage pipeline + G0–G4 gate mode) is a **generated downstream copy of the CPV canonical pipeline as of CPV v2.153.4** (released 2026-07-09). Evidence:

- The remote validator is pinned at `git+https://github.com/Emasoft/claude-plugins-validation@v2.153.4` at **4 sites** (lines 675, 943, 1196, and the docstring at 1175), plus the comment at line 631 ("Verified against cpv-setup-branch-rules at v2.153.4").
- The file carries **no `CANON_VERSION` constant and no `--canon-version` flag** — both of which exist in the current canon. The canon-version stamping mechanism ("the INSTALLED canon version is baked in at generation/migration time") was introduced after this copy was generated, so the copy cannot self-report its canon version; the v2.153.4 pins are the only version markers it has.
- The tag `v2.153.4` still exists upstream (SHA `db2b003`), so the uvx pins still resolve — the pipeline runs, it just validates with 2026-07-era rules.

Note: the repo copy (1970 lines) is not byte-identical to CPV's own `scripts/publish.py` at v2.153.4 (2936 lines) — CPV's own repo copy is the canon source, downstream plugins get a generated variant. The variant's faithfulness to v2.153.4-era canon is consistent with its pins.

### 2. Latest CPV release

**v5.21.1** (2026-09-27). Verified via `gh api repos/Emasoft/claude-plugins-validation/releases/latest`.

### 3. Stale? Yes — three major versions behind.

| Boundary | Date | What it was |
|---|---|---|
| pinned: v2.153.4 | 2026-07-09 | (last 2.x pin) |
| **v3.0.0** | 2026-07-21 | BREAKING: every CPV component prefixed `cpv-`, agents renamed `*-agent` |
| **v4.0.0** | 2026-07-30 | Agent skill-closure model (ALL-IN-ONE / ONE-FOR-ALL / PLUGIN-OMNI), closure validation |
| **v5.0.0** | 2026-08-02 | BREAKING: ship-only-binary canon becomes universal; deterministic, versioned, bypass-proof publishing |
| latest: v5.21.1 | 2026-09-27 | ~50 further releases of fixes/features on the v5 canon |

## What changed in the canonical `scripts/publish.py` between v2.153.4 and v5.21.1

The canonical file grew **2936 → 4689 lines** (+1753). Pipeline-relevant changes observed in the v5.21.1 canonical source (verified by reading the raw file):

1. **Canon version stamping** — downstream copies now carry a baked `CANON_VERSION` constant plus `--canon-version`, which self-reports installed-vs-latest canon by fetching the canon repo's `plugin.json` (three-state verdict: up-to-date / stale / unknown-never-stale). The repo's copy predates this and cannot self-report — which is exactly why this check had to be done by hand.
2. **Phase C concurrent gate execution** — Gates 2/3/4/5 run in a `ThreadPoolExecutor` with per-thread stdout/stderr capture and fixed-order replay (deliberately not `contextlib.redirect_stdout`; the comment cites the cpv_lint_engine Phase-B bug).
3. **Fork-parity gate (G4b)** — the test suite is budgeted and run TWICE inside the push's own clock, the second time under a forced `fork` start method (`cpv_fork_parity` module), because a single budget killed pushes mid-G4b.
4. **Push timeout re-sizing (issue #224)** — `_CPV_TIMEOUT_SEC = 600`, `_TEST_SUITE_TIMEOUT_SEC = 1800`, `_PUSH_TIMEOUT_SEC = 600 + 2×1800 + 1800`, `_PUSH_MAX_ATTEMPTS = 3`. The repo's copy inherits the 600s network default / 60-attempt retry budget that the canon explicitly identifies as the cause of orphaned gate subtrees.
5. **Moduleization** — the canon now imports sibling modules (`cpv_ci_preflight`, `cpv_fork_parity`, `cpv_network_resilience`, `cpv_validation_common`) instead of the repo copy's `gen_cpv_network_resilience_py()` generate-verbatim pattern.
6. **`--print-gates`** — sanctioned env-var toggles are enumerated and test-pinned; none can turn a failing gate green (the two that skip a gate report SKIPPED, never PASS).
7. **Severity exit codes** — validation failures now exit 1–4 keyed to CRITICAL/MAJOR/MINOR/NIT.
8. **v5.0.0 ship-only-binary canon** — release provenance moved into a GitHub release workflow (`workflow_dispatch` triggered by publish.py): only the release workflow writes, builds run offline with egress blocking, tag rulesets gate every release, `local_release` binaries ship via hash-pinned signed `staging-v<version>` draft releases. (This is the biggest structural change; the repo's commit-push-release flow no longer matches the v5 canon's shape.)

Caveat: the upstream `compare v2.153.4...v5.21.1` API caps at 300 files and reports `publish.py` as size-capped (`additions=0 deletions=0`), so the itemization above is from reading both endpoint versions, not a line diff. An in-flight upstream epic (`TRDD-20260924_200018+0200-1T862D4B` "cpvppc — deterministic versioned bypass-proof publishing", P8 = publish.py) shows the canon itself is still being reworked, so any update will land on a moving target.

## Bottom line

The repo's pipeline is **stale by three major versions (v2.153.4 → v5.21.1, ~2.5 months of drift)**. It still functions (the pinned tag resolves; the bypass-guard / validate / test / bump / release chain is intact), but it lacks the canon-version self-report, concurrent gates, fork-parity gate, the fixed push-timeout budget, and — structurally — the v5 release-provenance workflow. Remediation route when wanted: CPV's standardize/canonical-pipeline flow (menu row 13 — `cpv-plugin-creator-agent` or `cpv-standardize-plugin` / `cpv-canonical-pipeline`), not a hand-edit of the pins.
