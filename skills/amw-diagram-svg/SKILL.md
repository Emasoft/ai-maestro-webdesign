---
name: amw-diagram-svg
description: Natural-language request to SVG diagram primitives — flowcharts, architecture diagrams, system illustrations with nodes, edges, arrowheads. Triggers on "draw a flowchart of X", "SVG diagram of X", "render data flow as SVG", "draw the architecture as SVG", "node-and-arrow diagram". Does NOT trigger on broad design vocabulary — those route to `design-principles`. Use when authoring an SVG flowchart or architecture diagram. Trigger with /amw-create-or-modify-svg-diagram.
version: 0.1.0
---

# Diagram SVG

> **Orchestrated by:** [SKILL](../amw-design-principles/SKILL.md).
> Executor. Narrow technical triggers only — the orchestrator routes here for structured node-and-edge visuals.

## Overview

**OUTPUT (Phase B).** Mechanical natural-language → SVG generator for flowcharts, architecture diagrams, and system illustrations: turns a brief into one self-contained `.svg` of standard primitives (`<rect>`, `<circle>`, `<ellipse>`, `<polygon>`, `<line>`, `<path>`, `<text>`, `<marker>`) — 0–1000 viewBox, flat colors, optional SMIL animation. Downstream receiver of [SKILL](../amw-ascii-to-svg/SKILL.md) when the input is an ASCII freeform diagram. Render-verify via `bin/amw-svg-render.py` is mandatory before delivery.

## Activation

Callable directly via `/amw-create-or-modify-svg-diagram`, or invoked by the `design-principles` orchestrator as a Phase B renderer after Phase A approval in Main-agent mode. **Autonomous and self-contained** — any agent can use it by reading this SKILL.md and its references, and may apply its primitive-composition and layout techniques beyond what the command's `--kind` flag exposes; techniques are NOT limited to what commands surface.

## Trigger conditions

- "draw / render a flowchart as SVG", "SVG diagram of <system>", "diagram this as SVG"
- "sketch the data flow / visualize the pipeline as SVG", "draw the architecture as SVG", "system illustration"
- "make a node-and-arrow diagram", "render this graph as SVG"

Do **not** activate on "design a page", "UI", "landing page", "mockup", "prototype" — `design-principles` owns those. Route layered software-architecture diagrams (tiered boxes, labelled zones) to [SKILL](../amw-diagram-architecture/SKILL.md) instead.

## Prerequisites

- **runtime_binaries / python_packages / npm_packages / mcp_servers:** none (pure LLM → SVG; optional `cairosvg` used by the render script).
- **Strongly recommended:** `../../bin/amw-svg-render.py` for the render → view → fix loop (source skill treats it as mandatory).

## Usage

> **Token banner.** Every hex below is the mechanical slate default — substitute the user's oklch tokens first when supplied (`design-principles` prefers oklch; hex stays in examples only for human-readable pattern matching).

Produce one self-contained SVG inside the canvas, write it to a `.svg` file, return only the path.

### Canvas and structure

Root `<svg viewBox="0 0 1000 1000" xmlns="http://www.w3.org/2000/svg">`; coordinate system `0–1000`, center `(500, 500)`, all elements stay inside (TECH-canvas-1000x1000). Organize with logical groups, omitting unused — `<g id="background">`, `<g id="nodes">`, `<g id="connections">`, `<g id="labels">` (TECH-svg-group-structure).

### Node types

| Node type | Shape |
|---|---|
| Process / Service | `<rect>` with rounded corners (`rx=20 ry=20`) |
| Database | Cylinder — `<ellipse>` + `<rect>` + `<ellipse>` |
| User / Actor | `<circle>` |
| Decision | Diamond — `<polygon>` |
| External system | `<rect>` with a dashed stroke |

### Node style

Stroke width `4`, stroke `#0f172a` (slate-950, `oklch(20% 0.03 240)`); flat fills only — `#f1f5f9` (slate-100, `oklch(96% 0.01 240)`, light) / `#334155` (slate-700, `oklch(37% 0.04 240)`, mid) / `#38bdf8` (sky-400, `oklch(74% 0.15 230)`, accent); rounded rectangles use `rx="20" ry="20"`.

### Labels and connections

**Labels:** centered `<text>` (`text-anchor="middle"`, `fill="#0f172a"`), font size `18`–`28`; split long labels into `<tspan>` lines or shorten. **Connections:** `<line>` or `<path>` at `stroke-width="4"`; directional flow uses an arrowhead `<marker id="arrow" …>` in `<defs>` applied via `marker-end="url(#arrow)"` — full marker definition (with the `<polygon points="0 0, 10 3, 0 6">`) in TECH-arrow-marker-def.

### Layout

Pick ONE layout shape before placing nodes, never mix:

| Layout | When to use | Direction | Min spacing |
|---|---|---|---|
| **horizontal-flow** | Linear pipelines, before/after, left-to-right sequences | left → right | `120` on x, free on y |
| **vertical-flow** | Tiered / layered architecture, top-to-bottom hierarchies | top → bottom | `120` on y, free on x |
| **grid-layout** | Dense matrices, 3+ parallel branches, quadrant diagrams | both axes | `120` on x and y |

The `120`-unit minimum is on the active axis (both for grid), enforced inside the 0-1000 viewBox — no node overlap, ≥ 40 units margin on all sides so nodes never touch the edge.

### Flowchart and architecture rules

**Flowchart:** Start → Process → Decision → Branch paths → End; decisions use diamonds, branch edges separated and labelled (`yes` / `no` or domain-specific). **Architecture:** typical nodes API / Service / Database / Queue / Client / External system, edges = data-flow or communication direction; hand tiered/layered off to `../amw-diagram-architecture/`.

### Optional: Animation

If the brief explicitly mentions movement, flow, or "show data moving", add subtle SMIL animation to connectors or active nodes — every animation needs `dur` + `repeatCount="indefinite"`, kept low-key so the diagram still reads as a static image when frozen, and limited to one or two focal elements (animating every edge is AI-slop). The two canonical primitives (data-flow pulse via `<animateMotion>`+`<mpath>`, blinking node via `<animate>` on `opacity`/`r`) plus the mandatory `prefers-reduced-motion` `<style>` guard are in [TECH-svg-animation-patterns](./references/TECH-svg-animation-patterns.md).
> When to animate · Primitive 1 — data-flow pulse · Primitive 2 — blinking active node · Accessibility — prefers-reduced-motion guard · Restraint rule

### Render-verify loop (mandatory)

After writing the `.svg`, run `python3 ../../bin/amw-svg-render.py <path>` to rasterize and verify; on overlap, clipped text, missing arrowheads, or invalid XML, fix and re-run. Never ship unverified output.

## Resources

- [color-system](../amw-design-principles/color-system.md) — slate palette (`#0f172a` / `#f1f5f9` / `#334155` / `#38bdf8`) is the mechanical default; substitute user oklch tokens, never raw `#000` / `#fff`.
  > I. Always prefer oklch over rgb / hex / hsl · II. WCAG contrast — hard requirement · III. Palette structure (cap at 5–7 colors) · IV. Dark mode is not a simple inversion · V. Color temperature · VI. Palette inspiration libraries (use these instead of inventing) · VII. Self-check list
- [typography-system](../amw-design-principles/typography-system.md) — keep in-node font sizes in the `18`–`28` band.
  > I. Modular type scale · II. Font-weight hierarchy (only 2–3 levels) · III. Line-height · IV. Letter-spacing · V. Font-pairing rules · VI. Recommended font stacks (avoiding AI slop) · VII. Fallback-stack syntax · VIII. Forbidden AI-giveaway fonts (T-043)
- `../../bin/amw-svg-render.py` — render-verify loop. Slash command: `/amw-ascii-to-svg`.
- [SKILL](../amw-ascii-to-svg/SKILL.md) — upstream (input is ASCII); [SKILL](../amw-diagram-architecture/SKILL.md) — route there for layered architecture.

## Instructions

1. Create vs modify: brief → create; existing `.svg` file/path → modify (parse to IR first via `bin/amw-diagram-ir.py parse`).
2. Author inside the `1000×1000 viewBox` four-group structure; substitute the user's oklch tokens when supplied.
3. Apply the node-shape vocabulary (rect=service, cylinder=database, diamond=decision, parallelogram=I/O) + the stroke-width-4 slate palette.
4. Define arrow markers in `<defs>`; draw connections before nodes so arrowheads are not occluded.
5. Validate with `bin/amw-validate-diagram.sh`; fix well-formedness / layout issues, then run the render-verify loop.
6. Save to a descriptively-named `.svg` and return the file path.

## References

Every technique lives in one `./references/` file. Read only the file whose TOC matches the current need; each line carries that file's complete chapter TOC.

- [TECH-canvas-1000x1000](./references/TECH-canvas-1000x1000.md)
  > What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-svg-group-structure](./references/TECH-svg-group-structure.md)
  > What it does · When to use · How it works · Why this order · Minimal example · Gotchas · Cross-references
- [TECH-node-shape-vocabulary](./references/TECH-node-shape-vocabulary.md)
  > What it does · When to use · How it works · Gotchas · Cross-references
- [TECH-stroke-width-4-palette](./references/TECH-stroke-width-4-palette.md)
  > What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-arrow-marker-def](./references/TECH-arrow-marker-def.md)
  > What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-svg-animate-motion](./references/TECH-svg-animate-motion.md)
  > What it does · When to use · How it works · Mandatory attributes · Minimal example · Gotchas · Cross-references
- [TECH-svg-animation-patterns](./references/TECH-svg-animation-patterns.md)
  > When to animate · Primitive 1 — data-flow pulse · Primitive 2 — blinking active node · Accessibility — prefers-reduced-motion guard · Restraint rule
- [TECH-svg-output-robustness](./references/TECH-svg-output-robustness.md)
  > What it does · When to use · How it works · Minimal example · Gotchas · Cross-references

<!-- end of references -->

## Examples

Worked examples are in the Usage sub-sections above and each `references/TECH-*.md`.

## Completion checklist

Verify every item before reporting complete; any FAIL triggers a remediation loop — never deliver partial work.

- Inputs captured verbatim (brief, URL, reference files) — no meaning-changing paraphrase.
- At least one `references/TECH-*.md` consulted and cited in the report.
- Output passes the `Non-negotiables` below.
- No AI-slop per [ai-slop-avoid](../amw-design-principles/ai-slop-avoid.md) (generic gradients, stock-photo hero, fake testimonials, lorem copy, CTA-hero-features-testimonials template).
  > I. Visual style · II. Typography · III. Layout · IV. Content and copy · V. Interaction and motion · VI. Color · Self-check workflow · VII. Content density principle (positive stance) · VIII. Content anti-patterns (T-042) · IX. Anti-AI-cliché visual checklist (T-044) · X. Production-test tells (taste-skill, MIT)
- Output rendered/validated by `bin/amw-svg-render.py` + `bin/amw-validate-diagram.sh`.
- Cross-skill hand-offs documented — any skill routed through is named (SKILL.md + TECH file) in the report.
- User-facing filename is descriptive English (`Login Flow.svg`, not `output.svg`).

## Output

Two outputs:

1. **Artifact(s)** — standalone `.svg` diagram(s). Path by **project inference**, never hardcoded: user-supplied → framework convention (React/Vite/Next/Astro → `./src/...`; Flutter → `./lib/`) → existing `./design/<subtype>/` → fallback `./design/diagrams/` → scratch `/tmp/amw-diagram-svg-<slug>/`. Full rules in [project-output-routing](../amw-design-principles/references/project-output-routing.md).
   > When to consult this doc · Detection order · Per-artifact-type default subpath · Reconciliation when multiple candidates match · Edge cases · Quick-reference algorithm (pseudo-code) · Cross-references

2. **Job-completion report** at `$MAIN_ROOT/reports/webdesigner/<YYYYMMDD_HHMMSS±HHMM>_<title-slug>_<8-char-hash>.md` (hash = first 8 chars of SHA-256 of inputs+artifacts), sections in order: **Inputs** (user-provided + auto-detected) · **Method** (TECH refs + pipeline steps) · **Artifacts** (one bullet/file: `- <path> — <desc> — **How to use:** <tip> — **Next steps:** <follow-up>`) · **Checklist** (each item PASS / FAIL / N/A) · **Deviations** (skipped/changed steps + rationale).

Resolve `$MAIN_ROOT` via `git worktree list | head -n1 | awk '{print $1}'`. **Every artifact MUST be linked from the report** — an unlisted artifact makes the run incomplete. `reports/webdesigner/` (user outputs) ≠ `reports/audit/` (build audits).

## Non-negotiables

- **SVG only.** One `<svg>` element and its contents — no prose, no markdown fences, no `<script>`, no external resources (no remote fonts, no `<image href="http…">`, no `@import`).
- **Only SVG primitives:** `<rect>`, `<circle>`, `<ellipse>`, `<polygon>`, `<line>`, `<path>`, `<text>`, `<tspan>`, `<g>`, `<defs>`, `<marker>`, `<animate>`, `<animateMotion>` — no raster embeds, no AI-drawn illustrations (icons and technical geometry only).
- **Valid XML, all tags closed** — parses without fixups.
- **Use plugin tokens when supplied,** else the slate palette above; never raw `#000` / `#fff`.
- **Always run `bin/amw-svg-render.py` before delivery** (render-verify is mandatory).
- **Do not claim broad design vocabulary** — `design-principles` owns "design", "UI", "landing page"; execute only when routed here or the request is unambiguously an SVG diagram.

## Error Handling

| Symptom | Likely cause | Fix |
|---|---|---|
| SVG fails to parse | Unclosed tag, stray `&`, missing `xmlns` | Close all tags; put `xmlns="http://www.w3.org/2000/svg"` on the root. |
| Labels overflow nodes | Font too large or label too long | `font-size` is in viewBox units, not px: at 1920×1080 (≈1.92×) `18` renders ≈35px (above the 24px slide floor), but inlined at <600px it falls below 16px. Split via `<tspan>` or shorten before dropping below 18 viewBox units. |
| Arrowheads invisible | `<marker>` absent, or `marker-end` URL typo | Verify `<marker id="arrow">` in `<defs>` and `marker-end="url(#arrow)"` id match. |
| Edges tangle / cross nodes | Spacing < 120 units or too dense | Increase spacing, reflow, or switch to grid. |
| Decision branches unclear | Diamond outputs unlabelled | Label edges `yes` / `no` or domain-specific. |
| Animation saturates diagram | Too many concurrent animations | Keep to one or two subtle pulses; prefer static when ambiguous. |
| Render script shows blank | `cairosvg` missing, or content outside `0–1000` viewBox | Install via `/amw-init`; reposition inside canvas. |
| User wanted a layered architecture | Wrong skill | Hand off to [SKILL](../amw-diagram-architecture/SKILL.md). |
