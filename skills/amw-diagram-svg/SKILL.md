---
name: amw-diagram-svg
description: Natural-language request to SVG diagram primitives — flowcharts, architecture diagrams, system illustrations with nodes, edges, arrowheads. Triggers on "draw a flowchart of X", "SVG diagram of X", "render data flow as SVG", "draw the architecture as SVG", "node-and-arrow diagram". Does NOT trigger on broad design vocabulary — those route to `design-principles`. Use when authoring an SVG flowchart or architecture diagram. Trigger with /amw-create-or-modify-svg-diagram.
version: 0.1.0
---

# Diagram SVG

> **Orchestrated by:** [SKILL](../amw-design-principles/SKILL.md).
> Executor. Narrow technical triggers only — the orchestrator routes here for structured node-and-edge visuals.

## Overview

**OUTPUT (Phase B).** Natural-language-to-SVG generator for flowcharts, architecture diagrams, and system illustrations. Turns a diagram brief into one self-contained `.svg` file composed from standard primitives (`<rect>`, `<circle>`, `<ellipse>`, `<polygon>`, `<line>`, `<path>`, `<text>`, `<marker>`) with a 0–1000 viewBox, flat colors, and optional SMIL animation. Mandatory render-verify loop via `bin/amw-svg-render.py` before delivery. Downstream receiver of [SKILL](../amw-ascii-to-svg/SKILL.md) when the upstream input is an ASCII freeform diagram.

## Activation

Callable directly via `/amw-create-or-modify-svg-diagram` (fast path for create/modify), or invoked by the `design-principles` orchestrator as a Phase B renderer after Phase A approval in Main-agent mode. This skill is **autonomous and self-contained** — any agent (main-agent, sub-agent, or external orchestrator) can use it by reading this SKILL.md and its references, and may apply any composition/layout technique here beyond what the command's `--kind` flag exposes.

## Trigger conditions

- "draw a flowchart", "render a flowchart as SVG"
- "SVG diagram of <system>", "diagram this as SVG"
- "sketch the data flow as SVG", "visualize the pipeline as SVG"
- "draw the architecture as SVG", "system illustration"
- "make a node-and-arrow diagram", "render this graph as SVG"

Do **not** activate on "design a page", "UI", "landing page", "mockup", "prototype" — `design-principles` owns those. For layered software-architecture diagrams (tiered boxes, labelled zones) route to [SKILL](../amw-diagram-architecture/SKILL.md) instead.

## Prerequisites

- **runtime_binaries / npm_packages / mcp_servers:** none (pure LLM → SVG markup).
- **python_packages:** none required; optional `cairosvg` powers `../../bin/amw-svg-render.py`.
- **Strongly recommended:** `../../bin/amw-svg-render.py` for the render → view → fix loop — the source skill treats this as mandatory.

## Usage

> **Token banner.** Every hex shown below is the mechanical slate default — always substitute the user's oklch tokens first when supplied. `design-principles` prefers oklch; hex values are kept in the examples only for human-readable pattern matching.

Produce one self-contained SVG inside the canvas and write it to a `.svg` file. Return only the file path.

### Canvas, structure, nodes, strokes, arrows

These five primitives are documented in full (with copy-ready XML) in the `## References` TECH files below — read the matching one when authoring. At a glance:

- **Canvas** (`TECH-canvas-1000x1000`) — `<svg viewBox="0 0 1000 1000" xmlns="http://www.w3.org/2000/svg">`; coordinate system `0–1000`; center `(500, 500)`; all elements stay inside.
- **Structure** (`TECH-svg-group-structure`) — four logical groups in z-order `background` → `nodes` → `connections` → `labels` (omit any unused).
- **Node types** (`TECH-node-shape-vocabulary`) — `<rect rx="20" ry="20">` process/service · cylinder (`<ellipse>`+`<rect>`+`<ellipse>`) database · `<circle>` actor · `<polygon>` diamond decision · dashed-stroke rect external system.
- **Node style** (`TECH-stroke-width-4-palette`) — stroke-width `4`, stroke `#0f172a`; flat fills only from `#f1f5f9` (light) / `#334155` (mid) / `#38bdf8` (accent); rounded rects `rx="20" ry="20"`.
- **Text labels** — `<text x="500" y="500" text-anchor="middle" font-size="24" fill="#0f172a">Label</text>`; center text, font size `18`–`28`; split long labels into `<tspan>` lines or shorten.
- **Connections** (`TECH-arrow-marker-def`) — `<line>`/`<path>` at `stroke-width="4"`; directional flow defines an arrowhead `<marker>` in `<defs>` and applies it with `marker-end="url(#arrow)"`.

### Layout

Diagrams are one of three explicit layout shapes — choose ONE before placing
nodes, never mix:

| Layout | When to use | Direction | Minimum spacing |
|---|---|---|---|
| **horizontal-flow** | Linear pipelines, before/after, left-to-right sequences | left → right | `120` units on x, free on y |
| **vertical-flow** | Tiered / layered architecture, top-to-bottom hierarchies | top → bottom | `120` units on y, free on x |
| **grid-layout** | Dense matrices, 3+ parallel branches, quadrant diagrams | both axes | `120` units on both x and y |

Minimum node spacing is `120` units on the active axis of each layout shape
(both axes for grid) — enforced inside the 0-1000 viewBox. No node overlap.
Nodes never touch the canvas edge: reserve ≥ 40 units of margin on all sides.

### Flowchart rules

**Start → Process → Decision → Branch paths → End.** Decisions must use diamond shapes; branch edges must be clearly separated and labelled (`yes` / `no` or domain-specific).

### Architecture diagram rules

Typical nodes: API, Service, Database, Queue, Client, External system. Edges represent data flow or communication direction. For tiered/layered architectures, hand off to `../amw-diagram-architecture/`.

### Optional: Animation

If the brief explicitly mentions movement, flow, or "show data moving", add
subtle SMIL animations to connection lines or active nodes — every animation
needs both `dur` and `repeatCount="indefinite"`, the diagram must still read
when frozen, and any animated diagram MUST carry a `prefers-reduced-motion`
guard. Two canonical animation primitives: a data-flow pulse along a
connector (`<animateMotion>` + `<mpath>`) and a blinking/pulsing active node
(`<animate>` on `opacity`/`r`). Full XML for both primitives plus the reduced-motion `<style>` guard in [TECH-svg-animation-patterns](./references/TECH-svg-animation-patterns.md).
> [TECH-svg-animation-patterns.md] What it does · When to use · Data-flow pulse on a connector line · Blinking / pulsing active node · Accessibility — prefers-reduced-motion guard · Gotchas

### Render-verify loop (mandatory)

After writing the `.svg`, run `python3 ../../bin/amw-svg-render.py <path>` to rasterize and visually verify. If the render shows overlap, clipped text, missing arrowheads, or invalid XML, fix the SVG and re-run. Do not ship unverified output.

## Resources

- [color-system](../amw-design-principles/color-system.md) — design-principles prefers `oklch`. Source slate palette (`#0f172a` / `#f1f5f9` / `#334155` / `#38bdf8`) is the mechanical default; substitute user tokens when supplied. Never emit raw `#000` / `#fff`.
  > [color-system.md] I. Always prefer oklch over rgb / hex / hsl · II. WCAG contrast — hard requirement · III. Palette structure (cap at 5–7 colors) · IV. Dark mode is not a simple inversion · V. Color temperature · VI. Palette inspiration libraries (use these instead of inventing) · VII. Self-check list
- [typography-system](../amw-design-principles/typography-system.md) — keep in-node font sizes in the `18`–`28` band.
  > [typography-system.md] I. Modular type scale · II. Font-weight hierarchy (only 2–3 levels) · III. Line-height · IV. Letter-spacing · V. Font-pairing rules · VI. Recommended font stacks (avoiding AI slop) · VII. Fallback-stack syntax · VIII. Forbidden AI-giveaway fonts (T-043)
- `../../bin/amw-svg-render.py` — render → view → fix loop.
- [SKILL](../amw-ascii-to-svg/SKILL.md) — upstream, routes here when input is ASCII.
- [SKILL](../amw-diagram-architecture/SKILL.md) — route there for layered architecture instead.
- Slash command: `/amw-ascii-to-svg`.

## Instructions

1. Create vs modify: a natural-language brief → create; an existing `.svg` file/path → modify (parse to IR first via `bin/amw-diagram-ir.py parse`).
2. Author inside the `1000×1000 viewBox` using the four-group structure; substitute the user's oklch tokens when supplied; apply the node-shape vocabulary and stroke-width-4 palette (see References).
3. Define arrow markers in `<defs>`; draw connections before nodes so arrowheads aren't occluded.
4. Validate with `bin/amw-validate-diagram.sh` and `bin/amw-svg-render.py`; fix well-formedness/layout issues before delivery.
5. Save to a descriptively-named `.svg` and return the file path.

## References

Every technique lives in a single reference file under `./references/`. Read only the file whose TOC matches the current need.

- [TECH-canvas-1000x1000](./references/TECH-canvas-1000x1000.md) — the `0–1000` viewBox, center `(500,500)`, ≥40-unit margins.
  > [TECH-canvas-1000x1000.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-svg-group-structure](./references/TECH-svg-group-structure.md) — the `background` / `nodes` / `connections` / `labels` group layering and why that draw order.
  > [TECH-svg-group-structure.md] What it does · When to use · How it works · Why this order · Minimal example · Gotchas · Cross-references
- [TECH-node-shape-vocabulary](./references/TECH-node-shape-vocabulary.md) — rect for services, cylinder for databases, diamond for decisions, parallelogram for I/O.
  > [TECH-node-shape-vocabulary.md] What it does · When to use · How it works · Gotchas · Cross-references
- [TECH-stroke-width-4-palette](./references/TECH-stroke-width-4-palette.md) — stroke-width `4`, slate stroke/fill palette, flat colors only.
  > [TECH-stroke-width-4-palette.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-arrow-marker-def](./references/TECH-arrow-marker-def.md) — `<marker>` arrowhead defs + `marker-end` wiring.
  > [TECH-arrow-marker-def.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-svg-animate-motion](./references/TECH-svg-animate-motion.md) — three SMIL motion patterns (dot-along-path, blink, pulse-ring) with mandatory attributes.
  > [TECH-svg-animate-motion.md] What it does · When to use · How it works · Animate a dot along a path (data-in-transit pattern) · Blink a node (alert pattern) · Pulse a ring (activation pattern) · Mandatory attributes · Minimal example · Gotchas · Cross-references
- [TECH-svg-animation-patterns](./references/TECH-svg-animation-patterns.md) — the two-primitive animation recipe + the `prefers-reduced-motion` guard (moved from Usage).
  > [TECH-svg-animation-patterns.md] What it does · When to use · Data-flow pulse on a connector line · Blinking / pulsing active node · Accessibility — prefers-reduced-motion guard · Gotchas
- [TECH-svg-output-robustness](./references/TECH-svg-output-robustness.md) — well-formedness, closed tags, no external resources, parse-clean output.
  > [TECH-svg-output-robustness.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references

<!-- end of references -->

## Examples

See the worked examples in the per-mode sub-sections above and in references/.

## Completion checklist

Verify every item before reporting complete; any FAIL triggers a remediation loop (no partial delivery):

- Inputs captured verbatim (brief, URL, reference files) — no meaning-changing paraphrase.
- At least one `references/TECH-*.md` was consulted and is cited in the report.
- Output passes the `Non-negotiables` below.
- No AI-slop per [ai-slop-avoid](../amw-design-principles/ai-slop-avoid.md) (generic gradients, stock-photo hero, fake testimonials, lorem copy, CTA-hero-features-testimonials template).
  > [ai-slop-avoid.md] I. Visual style · II. Typography · III. Layout · IV. Content and copy · V. Interaction and motion · VI. Color · Self-check workflow · VII. Content density principle (positive stance) · VIII. Content anti-patterns (T-042) · IX. Anti-AI-cliché visual checklist (T-044) · X. Production-test tells (taste-skill, MIT)
- The `.svg` was rendered/validated by `bin/amw-svg-render.py` (and `bin/amw-validate-diagram.sh`) before delivery.
- Cross-skill hand-offs documented — any skill routed through is named (its SKILL.md + TECH file) in the report.
- User-facing filename is descriptive English (`Login Flow.svg`, not `output.svg`).

## Output

This skill produces TWO kinds of output:

1. **Artifact(s)** — the standalone `.svg` diagram(s). The output path is determined by **project inference**, NOT hardcoded (priority: user-supplied path → framework convention `./src/…` / Flutter `./lib/` → existing `./design/<subtype>/` → generic `./design/diagrams/` → last-resort `/tmp/amw-diagram-svg-<slug>/`). See [project-output-routing](../amw-design-principles/references/project-output-routing.md) for the full detection rules.
  > [project-output-routing.md] When to consult this doc · Detection order · Per-artifact-type default subpath · Reconciliation when multiple candidates match · Edge cases · Quick-reference algorithm (pseudo-code) · Cross-references

2. **Job-completion report** — a markdown file at
   `$MAIN_ROOT/reports/webdesigner/<YYYYMMDD_HHMMSS±HHMM>_<title-slug>_<8-char-hash>.md`, containing in order: **Inputs** (user-supplied + auto-detected context), **Method** (TECH references consulted, pipeline steps run), **Artifacts** (one bullet per file as `- <path> — <desc> — **How to use:** … — **Next steps:** …`), **Checklist** (each Completion-checklist item PASS/FAIL/N/A), **Deviations** (any step skipped/changed + rationale). The `<8-char-hash>` is the first 8 chars of SHA-256 of the inputs+artifacts list. Resolve `$MAIN_ROOT` via `git worktree list | head -n1 | awk '{print $1}'`.

**Every artifact MUST be linked from the report** — an unlisted artifact means the run is incomplete. `reports/webdesigner/` is for user-facing job outputs, distinct from `reports/audit/` (build-time artifacts).

## Non-negotiables

- **SVG only.** One `<svg>` element and its contents. No prose, no markdown fences, no `<script>`, no external resources (no remote fonts, no `<image href="http…">`, no `@import`).
- **Only SVG primitives.** `<rect>`, `<circle>`, `<ellipse>`, `<polygon>`, `<line>`, `<path>`, `<text>`, `<tspan>`, `<g>`, `<defs>`, `<marker>`, `<animate>`, `<animateMotion>`. No raster embeds, no AI-drawn illustrations — icons and technical geometry only.
- **Valid XML; all tags closed.** The file parses without fixups.
- **Use plugin tokens when supplied;** otherwise the slate palette above. Never raw `#000` / `#fff`.
- **Always run `bin/amw-svg-render.py` before delivery.** Source skill rules make render-verify mandatory.
- **Do not claim broad design vocabulary.** `design-principles` owns "design", "UI", "landing page" — execute only when the orchestrator routes here or the request is unambiguously an SVG diagram.

## Error Handling

| Symptom | Likely cause | Fix |
|---|---|---|
| SVG fails to parse | Unclosed tag, stray `&`, missing `xmlns` | Close all tags; include `xmlns="http://www.w3.org/2000/svg"` on the root. |
| Labels overflow nodes | Font too large or label too long | `font-size` is in viewBox units, not px — at a 1920×1080 slide (factor ≈1.92×) `18` renders ≈35px (above the 24px floor); inlined at <600px it falls below 16px. Split via `<tspan>` or shorten before dropping below 18 viewBox units. |
| Arrowheads invisible | `<marker>` absent, or `marker-end` URL typo | Verify `<marker id="arrow">` in `<defs>` and `marker-end="url(#arrow)"` id match. |
| Edges tangle / cross nodes | Spacing < 120 units or too dense | Increase spacing, reflow, or switch to grid. |
| Decision branches unclear | Diamond outputs unlabelled | Label edges `yes` / `no` or domain-specific. |
| Animation saturates diagram | Too many concurrent animations | Keep to one or two subtle pulses; prefer static when ambiguous. |
| Render script shows blank | `cairosvg` missing, or content outside `0–1000` viewBox | Install via `/amw-init`; reposition inside canvas. |
| User wanted a layered architecture | Wrong skill | Hand off to [SKILL](../amw-diagram-architecture/SKILL.md). |
