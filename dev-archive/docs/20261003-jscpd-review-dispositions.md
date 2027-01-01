# Review dispositions — jscpd dedup commits (d7f1a46, 1321688)

Review fork: ADVERSARIAL-REVIEW, zero-tool findings on the two jscpd commits. Every PLAUSIBLE
finding verified against the tree by the orchestrator (verification-and-evidence rule: a fork's
report is evidence to check, not a decision).

## Finding 1 — PLUGIN_ROOT runtime coupling in amw-design-md-from-url.sh — REFUTED (verified safe)

Claim: the heredocs now depend on PLUGIN_ROOT; unset-var expansion yields an empty string and
`sys.path.insert(0, "/bin")` → ModuleNotFoundError; bash -n / pytest cannot catch it.

Verification (all this session):
- `grep -n 'PLUGIN_ROOT=' bin/amw-design-md-from-url.sh` → line 170 derives it unconditionally
  from `$(cd "$(dirname "$0")/.." && pwd)` BEFORE any use (all heredoc sites 511/662/731).
- `awk 'NR<170 && /PLUGIN_ROOT/'` → no use before the derivation.
- Discriminating runtime test replicating the script's exact flow with PLUGIN_ROOT unset at
  entry: derivation runs, heredoc python imports amw_design_md_common, prints 3. PASS.
- `env -u PLUGIN_ROOT bash bin/amw-design-md-from-url.sh --help` → exit 0, clean usage.
- The ModuleNotFoundError shape IS real (reproduced standalone with PLUGIN_ROOT="") but is
  unreachable through the script: line 170 always overwrites the var first.

The reviewer's conditional ("if PLUGIN_ROOT is not self-derived, one guard line is required")
resolves: it IS self-derived. No change needed.

## Finding 2 — split_frontmatter return shape — VERIFIED SAFE, two distinct functions

The shared `amw_design_md_common.split_frontmatter` returns `str | None` (frontmatter text).
Its four consumers (contrast.py:50, emit-companions.py:42, showcase.py:71, dtcg-export.py:129)
all do `fm_text = split_frontmatter(...); if fm_text is None: return {}` — string contract.
`bin/amw-design-md-validate.py:103` keeps its OWN local `split_frontmatter` returning the
3-tuple `(fm, body, line)` and does NOT import from the shared module — no cross-contract risk.
My earlier spot-check print (`<class 'str'> 22`) was the shared function's correct shape.

## Finding 3 — no test for the failure mode — NOTED, accepted for this pass

The review wanted a runnable check that the .sh heredoc import works. The end-to-end runtime
discrimination above (unset → derivation → heredoc → correct count) was performed manually this
session and is recorded here; a persistent pytest harness that executes the .sh runtime path is
not in this repo's test layout (tests/ is pytest-on-.py only). Standing-rule tension noted:
non-trivial logic should ship a check — the check here is the verified manual discriminator plus
the pre-existing full-suite gate. Not blocking.

## Finding 4 — separate exec-bit commit — ACCEPTED as-is (reviewer concurred)

## Evidence-gap note — structural-remainder decision lives only in a gitignored report

Same shape as the CLAUDE.md review's Finding 3. When the structural remainder is decided with
the user, the decision gets a committed record (TRDD or commit message), not just
docs_dev/20261002-jscpd-dedup-report.md.
