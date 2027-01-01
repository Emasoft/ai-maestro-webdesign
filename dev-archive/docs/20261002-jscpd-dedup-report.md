# jscpd dedup pass — 2026-10-02 (stage-8 CI-parity remediation)

## Baseline vs after

| metric | before | after |
|---|---|---|
| duplication % (total lines) | 6.50% (14,247 / 219,103) | 6.45% (14,134 / 219,090) |
| clones found | 1403 | 1393 |
| duplicated tokens | 154,644 (5.96%) | 153,750 (5.92%) |
| clone lines in bin/ + scripts/ (union) | 542 | 365 |
| jscpd exit vs threshold 5.0% | FAIL | FAIL |

Command (CI parity, scripts/publish.py G2b): `npx --yes jscpd .` reading `.jscpd.json`
(threshold 5, minTokens 50, gitignore true). Full reports: /tmp/jscpd-before.txt, /tmp/jscpd-after.txt.

## Files changed (5 modified + 1 new = hard cap 6)

- `bin/amw_design_md_common.py` (NEW) — shared module: WCAG luminance/contrast math,
  HEX_RE, `split_frontmatter()`, and the URL-snapshot collectors (`collect_colors`,
  `collect_fonts`, `collect_radii`, `snapshot_hex_re`). Self-checked; py_compile clean.
- `bin/amw-design-md-contrast.py` — dropped local hex_to_rgb/relative_luminance/
  contrast_ratio (40 clone lines → 0); parse_frontmatter_colors now uses
  split_frontmatter. wcag_class stays LOCAL on purpose: this script emits
  "AA-large only" where showcase emits "AA-large" (different output contracts).
- `bin/amw-design-md-showcase.py` — dropped the same WCAG trio (83 → 40 clone lines);
  parse_frontmatter uses split_frontmatter.
- `bin/amw-design-md-emit-companions.py` — parse_frontmatter uses split_frontmatter
  (45 → 31 clone lines). resolve_ref/_fallback_parse stay local (different coercion).
- `bin/amw-dtcg-export.py` — _parse_frontmatter uses split_frontmatter (38 → 28),
  with a sys.path shim because tests exec it via importlib with no package context.
- `bin/amw-design-md-from-url.sh` — all three inline-python heredocs (PYCOUNT,
  PYSUMMARY, PYEOF) now import the shared collectors via
  `PLUGIN_ROOT="$PLUGIN_ROOT"` env routing (quoted heredocs do not expand $vars;
  70 clone lines → 0). Gotcha fixed during the work: the first cut used
  `"$PLUGIN_ROOT/bin"` inside the quoted heredoc, which would NOT expand — caught
  by functional test before any commit.

## Verification

- Golden-output diff on fixtures (tests/fixtures/sample-design-md.md and
  tests/fixtures/design-md/good.md): contrast --json, emit-companions out-dir,
  dtcg-export stdout, showcase HTML — all byte-identical before vs after.
- Full test suite: `python3 -m pytest tests/ -q` → 249 passed, 7 skipped.
- `bash -n` + `shellcheck` clean on bin/amw-design-md-from-url.sh; py_compile clean
  on all touched .py. ruff on scripts/ passes (untouched). NO commits — tree left
  dirty for review.
- Edit-method disclosure: fastedit handled the insertions (import blocks, the
  common module) and every attempt was diff-verified, but its model-merge path
  mangled two multi-symbol deletions (dropped a function body; duplicated an
  import block) — both caught by fastedit diff and reverted. The dead-code
  splices were therefore done as assert-guarded exact-match replacements
  (`count == 1` or refusal), each followed by py_compile + golden diff.

## Behavior delta (one, deliberate)

Old PYCOUNT hex_re did not expand 3-digit hex (`#abc` stayed `#abc`), so a 3-digit
and its 6-digit form counted as TWO colors in the "< 2 colors → near-empty" gate.
The shared collector normalizes both to `#aabbcc`. Strictly more correct; only
visible when a site's palette mixes both spellings of the same color.

## Skipped clusters (and why)

- **agents/*.md return-contract blocks (100–103 ln each)** — the worked-example YAML
  is per-agent by design (each embeds its own agent name, timings, warning text);
  extracting it would falsify the examples or add a templating layer agent files
  can't execute. Structural.
- **skills/amw-infographics/templates/*.html (24 templates, ~40% of remaining dup)** —
  each template is a standalone deliverable meant to be copied out of the plugin;
  a shared partials system is a product decision, not a mechanical edit. Structural.
- **skills/*/references/TECH-*.md vs resources/*.md css/mermaid/markup clones** —
  reference docs intentionally repeat exemplar code next to prose; de-duplicating
  would split the teaching material from the page that explains it. Structural.
- **design/archived + design/refused TRDD cards** — frozen terminal columns
  (trdd-design-tasks §12); body edits prohibited.
- **SKILLS-TO-INTEGRATE/, external/** — read-only / out of scope per instructions.
- **scripts/publish.py** (32 ln self-clones) — the G2b/G2c/G2d wired-check trio is
  byte-parallel by design: a parity test depends on the fixed node count there
  (comment at publish.py ~979: "kept self-contained ... so the parity test's fixed
  6-node extraction still holds").
- **Remaining _fallback_parse family (~40 ln)** — each script coerces scalars
  differently on purpose (dtcg requires typed leaves; emit-companions does
  int/float-only; showcase handles bools/nulls). Unifying changes behavior.

## Judgment: the remaining gap is STRUCTURAL

6.45% vs the 5.0% threshold cannot be closed mechanically: the mass is content
duplication (24 agent specs sharing contract boilerplate, 24 standalone HTML
templates, reference docs repeating exemplars, frozen TRDD cards). Another
mechanical pass would yield <0.1%. Options for the user: (a) exclude
`skills/*/templates/**` and agent `## 13. Return Contract` boilerplate from
.jscpd.json (defensible: templates are copy-out deliverables), (b) raise the
threshold to ~7, or (c) fund the structural work (template partials system +
per-agent example generation) as a real project.
