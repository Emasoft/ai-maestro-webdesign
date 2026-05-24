---
name: amw-box-diagram
description: Author clean Unicode rounded-corner box diagrams (╭╮╰╯│─) for pipelines, workflow charts, microservices topologies. Triggers on "box diagram of", "Unicode pipeline diagram", "fan-out/fan-in", "rounded-corner box diagram", "microservices topology". Does NOT trigger on broad design vocabulary — routes to `design-principles`. All output MUST pass `../../bin/amw-validate-ascii.py`. Use when creating a Unicode box diagram. Trigger with /amw-create-or-modify-ascii-diagram.
version: 0.1.0
---

# Box Diagram

> **Orchestrated by:** [SKILL](../amw-design-principles/SKILL.md).
> Executor. Narrow technical triggers only — the orchestrator routes here for clean rectangular Unicode box diagrams (pipelines, fan-out/fan-in, layered service topologies).

## Overview

Authors clean Unicode rounded-corner box diagrams (`╭╮╰╯│─`) for pipelines, workflow charts, microservices topologies, and incident-response flows. All output must pass `bin/amw-validate-ascii.py` before emission.

## Activation

No dedicated slash command. Invoked by the `design-principles` orchestrator during Phase A (low-fi pipeline/topology sketches) or Phase B (validated box-diagram artifact). Autonomous and self-contained — any agent can use it by reading this SKILL.md and its references; techniques are not limited to what matching commands expose.

## Position in flow

**OUTPUT.** Emits a monospaced Unicode box diagram (rounded corners `╭ ╮ ╰ ╯`, rules `─ │`, T-junctions `┌ ┐ └ ┘ ┬ ┴ ├ ┤ ┼`, arrowheads `▸ ▾ ▴ ◂`) for terminals, README/ADR/runbook code fences, and chat. Not a wireframe skill — structured box-and-arrow flow only.

## Trigger conditions

Fires on: *"draw a box diagram of <system>"*, *"Unicode pipeline diagram"*, *"fan-out / fan-in diagram"*, *"rounded-corner box diagram"*, *"microservices box topology / service dependency boxes"*, *"incident-response flow diagram"*, *"workflow box chart"*, *"rewrite this ASCII `+--+` with Unicode corners"*.

Do **not** activate on generic "design", "UI", "wireframe", "mockup", "landing page" → `../amw-design-principles/`. Freehand ASCII wireframes → `../amw-ascii-sketch/`; ASCII→SVG → `../amw-ascii-to-svg/`; structured JSON→ASCII (sequence/table/layers) → `../amw-ascii-validator/` render mode.

## Why rounded Unicode over ASCII `+--+`

Rounded-corner Unicode reads cleaner than classic `+--+` (single-width glyphs that don't collide with text), and the rounded-outer (`╭ ╮ ╰ ╯`) vs sharp-inner (`┌ ┐ └ ┘ ┬ ┴ ├ ┤ ┼`) split is load-bearing — it lets the reader follow branching flow without counting arrows. It pairs with the plugin's ASCII-first plan phase (same medium + validation gate as `../amw-ascii-sketch/`). If the target can't render UTF-8 (old terminals, CI log viewers), fall back to `+--+` via `../amw-ascii-diagrams-reference/`.

## Non-negotiables

Every diagram **MUST** pass `python3 bin/amw-validate-ascii.py /tmp/box-diagram-<slug>.txt` before presentation — same gate `../amw-ascii-sketch/` uses; see [SKILL](../amw-ascii-validator/SKILL.md) for the contract and the full catch-list (double-width glyphs, inconsistent frame widths, connector misalignment, broken borders, stray tabs). On FAIL, apply the `FIX:` hints and re-validate; never show un-validated output.

Beyond the validator:

- **Never use emoji inside boxes** — all emoji are double-width and break alignment.
- **Prefer Python generation** for 3+ parallel boxes (`box_line` / `border_top` / `border_bot` helpers) — hand-counting spaces is error-prone.
- **Fixed-width boxes per row** — every box in one horizontal band shares one outer width so connectors line up.
- **Never re-type after validation** — read the validated file and paste its exact bytes; one lost space shifts every corner below.
- **Max box width ≈ 60 chars** — wider, split into stacked boxes or use multi-line rich content (Example C).

## Character set

| Element | Character | Code point |
|---------|-----------|------------|
| Outer rounded corners | `╭ ╮ ╰ ╯` | U+256D..U+256F |
| Inner sharp corners | `┌ ┐ └ ┘` | U+250C..U+2518 |
| Horizontal rule | `─` | U+2500 |
| Vertical rule | `│` | U+2502 |
| T-junctions | `┬ ┴ ├ ┤ ┼` | U+252C..U+253C |
| Arrow right | `▸` | U+25B8 |
| Arrow left | `◂` | U+25C2 |
| Arrow down | `▾` | U+25BE |
| Arrow up | `▴` | U+25B4 |
| Content inline arrow | `→ ← ↑ ↓` | U+2190..U+2193 |

`▼ ▲ ▶ ◀` (U+25BC, U+25B2, U+25B6, U+25C0) are BANNED — they render at variable width in many fonts. The validator rejects them.

## Extended connection-type vocabulary

The base unidirectional arrows above (`▸ ▾ ▴ ◂`) cover simple flows. For richer relationships — `return` (`◂───`), `bidirectional` (`◂──▸`), `async event` (`- - ▸`), hollow `dependency` (`───▷`), plain `association` (`────`) — see [TECH-arrow-head-variants](./references/TECH-arrow-head-variants.md). All survive `validate-ascii.py` (no variable-width glyphs). Keep one connector style per diagram unless the diagram's whole point is contrasting sync vs async.

## Semantic node shapes (optional authoring conventions)

For diagrams that distinguish **what kind of thing** each node is — database cylinder (`╭─╮ │ DB │ ╰─╯`), queue tilde-ribbon (`≋` U+224B), external dashed border (`╌`/`╎`), decision point (prefer a labelled `│ Valid? │` box with `──yes──▸` / `──no──▸` branches, never a diamond) — see [TECH-semantic-node-shapes](./references/TECH-semantic-node-shapes.md). These are authoring conventions, not validator rules. Keep mixed shapes on the same column grid so connectors line up.

## Construction method

The mechanics behind the `## Instructions` workflow:

- **Sticky grid.** Assign exact column positions (`col_A = 0`, `col_B = 25`, …); every box in a column shares one left-edge offset.
- **Fixed widths per row.** All boxes in one horizontal band share one width (rows may differ), so vertical connectors line up.
- **Pad each content line** to the border width: `│` + space + text + `' ' * (inner_width - len(text))` + space + `│`. `assert len(text) <= inner_width` before generating — one char overflow breaks everything.
- **Connectors.** Vertical `│` sits under the box centre above; fan-out uses `┌ ─ ┬ ─ ┐` across the child-row top, fan-in uses `└ ─ ┴ ─ ┘` across the bottom.

For 3+ boxes, build primitives in Python — `border_top` / `border_bot` / `box_line` helpers with the `assert` guard; full copy-paste helper at [TECH-python-helper-pattern](./references/TECH-python-helper-pattern.md). Trivial 2-box diagrams can skip Python — but still validate.

## Example A — Simple pipeline (3 sequential boxes)

CI/CD pipeline flow. Single horizontal line, `▸` arrowhead between boxes. All boxes same width so the horizontal rule is symmetric.

```
╭──────────────╮   ╭──────────────╮   ╭──────────────╮
│ git push     │──▸│ Build        │──▸│ Lint         │
╰──────────────╯   ╰──────────────╯   ╰──────────────╯
```

Trigger phrasing: *"show the CI pipeline as boxes"*, *"draw a box diagram of the build flow"*.

## Example B — Fan-out / fan-in (pipeline with parallel stages)

Parallel stages between two sequential boxes: `┌──┬──┤` across the top of the child row fans three branches out, matching `└──┼──┘` at the bottom fans them back in. Full worked diagram (git push → Build → Lint → 3 parallel test suites → Release → Staging/Production) at [TECH-fan-out-fan-in-junctions](./references/TECH-fan-out-fan-in-junctions.md), and verbatim in [`examples/ci-cd-pipeline.txt`](examples/ci-cd-pipeline.txt). Trigger phrasing: *"fan-out to Unit/API/E2E then fan-in to Release"*, *"pipeline with three parallel test suites"*.

## Example C — Multi-line rich-content boxes

When a box needs more than a single label — title row + full-width `─` separator (`│ ` + `─ * inner_width` + ` │`) + 2-5 body lines, all padded to one consistent inner width — use the multi-line form. Blank content lines are `│` + spaces + `│`; inline `→ ← ↑ ↓` are safe, `▼ ▲ ▶ ◀`/emoji/CJK are banned. Full worked runbook at [TECH-multi-line-rich-content-box](./references/TECH-multi-line-rich-content-box.md), and verbatim in [`examples/incident-response.txt`](examples/incident-response.txt). Trigger phrasing: *"detailed incident-response flow"*, *"runbook as boxes with context"*.

## Canonical example files

`examples/` holds three gold-standard artifacts (each passes `../../bin/amw-validate-ascii.py` verbatim). Open the closest one as an alignment baseline and copy/rename labels — alignment holds as long as the new label fits the original `inner_width`.

| File | Shape | Use as template for |
|---|---|---|
| [`examples/ci-cd-pipeline.txt`](examples/ci-cd-pipeline.txt) | Linear flow → 3-way fan-out → fan-in → 2-way fan-out | CI/CD pipelines, build stages, deploy gates |
| [`examples/microservices.txt`](examples/microservices.txt) | 2 entry points → LB → gateway → 3 services (+ sidecar queue) → 3 datastores | Microservice topology, service dependency maps |
| [`examples/incident-response.txt`](examples/incident-response.txt) | Multi-line rich boxes + 3-way branch → rejoin → 2 final boxes | Runbooks, incident playbooks, procedure flows |

## Instructions

1. Open the closest canonical example from `examples/` (incident-response, ci-cd-pipeline, or microservices) and use it as the alignment baseline.
2. Author or edit boxes using the Unicode rounded-corner set (`╭╮╰╯│─`) with consistent `inner_width` across all boxes in a row.
3. Construct fan-out/fan-in junctions using `┌┬┐` / `└┴┘` patterns; use `▸ ▾` for arrow heads (not the banned `▶ ▼`).
4. Validate with `bin/amw-validate-ascii.py`; all box corners must share exact column offsets.
5. Iterate on FIX hints until PASS; never present an unvalidated diagram.
6. Save the artifact with a descriptive English filename and write the job-completion report to `reports/webdesigner/`.

## References

Every technique lives in `./references/` (same TOC: *What it does · When to use · How it works · Minimal example · Gotchas · Cross-references*):

- [TECH-arrow-head-variants](./references/TECH-arrow-head-variants.md), [TECH-fan-out-fan-in-junctions](./references/TECH-fan-out-fan-in-junctions.md)
- [TECH-multi-line-rich-content-box](./references/TECH-multi-line-rich-content-box.md), [TECH-output-from-validated-file](./references/TECH-output-from-validated-file.md)
- [TECH-python-helper-pattern](./references/TECH-python-helper-pattern.md), [TECH-semantic-node-shapes](./references/TECH-semantic-node-shapes.md)
- [TECH-unicode-rounded-corner-set](./references/TECH-unicode-rounded-corner-set.md)

<!-- end of references -->

## Output

A validator-PASS Unicode box diagram (rounded corners `╭╮╰╯`, rules `─│`, T-junctions, `▸ ▾ ▴ ◂` arrowheads), pasted verbatim from the validated file into a code fence, plus a job-completion report. Every diagram MUST pass `../../bin/amw-validate-ascii.py` before presentation. See [skill-completion-and-output-contract](../amw-design-principles/references/skill-completion-and-output-contract.md) for the shared checklist + report contract; this skill's `## Non-negotiables` lists the additions.

## Prerequisites

- **runtime_binaries:** `perl >= 5.10` (pre-installed on macOS and most Linux distros — `/amw-doctor` checks) **OR** `python3 >= 3.8` (Windows-friendly fallback — `bin/amw-validate-ascii.py` has identical behavior)
- **python_packages:** none (pure stdlib)
- **cpan / npm:** none

## Examples

See the worked examples in the per-mode sub-sections above and in references/.

## Resources

- [SKILL](../amw-ascii-validator/SKILL.md) — mandatory validation gate (rule set)
- `../../bin/amw-validate-ascii.py` — validator (Python; group-aware width, FIX hints; Windows-compatible)
- [SKILL](../amw-ascii-sketch/SKILL.md) — upstream peer (wireframe layouts vs flow diagrams)
- [SKILL](../amw-ascii-to-svg/SKILL.md) — downstream (box diagram → SVG)
- [SKILL](../amw-ascii-diagrams-reference/SKILL.md) — classic-ASCII (`+--+`) counterpart for legacy contexts
- [SKILL](../amw-diagram-svg/SKILL.md) — direct-SVG path (skip ASCII round trip)
- [ai-slop-avoid](../amw-design-principles/ai-slop-avoid.md) — misaligned boxes are a form of slop

## Error Handling

| Symptom | Cause | Fix |
|---|---|---|
| Validator reports WIDE_CHAR on a working glyph | An emoji, `▼`, `▲`, `▶`, or `◀` slipped into the content | Replace with `v`, `^`, `>`, `<` or the correct triangle (`▾ ▴ ▸ ◂`) |
| Validator reports WIDTH_MISMATCH on a multi-line box | Content line is shorter/longer than the frame's inner width | Re-pad every content line with trailing spaces to match |
| Vertical `│` walks one column to the right between rows | Adjacent boxes in the upper row differ in width | Re-equalize the upper-row boxes (same `inner_width`) |
| Fan-out `┌ ┬ ┐` does not line up with the children below | Column offsets differ between parent row and child row | Fix the grid first — every box in a column shares one left-edge offset |
| Output looks right in the reply but breaks in the user's terminal | User's terminal is not UTF-8 or has a proportional font | Fall back to `../amw-ascii-diagrams-reference/` which uses only `+`, `-`, `\|` |
