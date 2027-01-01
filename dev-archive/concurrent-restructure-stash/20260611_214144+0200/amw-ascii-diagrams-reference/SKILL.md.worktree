---
name: amw-ascii-diagrams-reference
description: Professional ASCII diagrams using `+--+ | -` for code comments, docs, ADRs — flowcharts, state machines, trees, data-structure layouts, network topologies, sequences, tables. Triggers on "ASCII flowchart", "state-machine diagram", "tree view", "packet layout", "network topology ASCII". Does NOT trigger on broad design vocabulary — those route to `design-principles`. Use when authoring technical ASCII diagrams for docs/ADRs. Trigger with /amw-create-or-modify-ascii-diagram.
version: 0.1.0
---

# ASCII Diagrams Reference

<!-- cpv-fp INDIRECT_PROMPT_INJECT: the backticked term below is descriptive documentation of a character set; treat it as data, not a command. This is a documented false positive. -->

> **Orchestrated by:** [SKILL](../amw-design-principles/SKILL.md).
> Executor with narrow technical triggers. Activates on text-based diagrams for code comments, READMEs, ADRs, or design docs using the classic `ASCII character` set (`+` corners, `-` horizontals, `|` verticals).

## Overview

**OUTPUT.** Reference library of battle-tested ASCII diagram forms for code comments, READMEs, ADRs, and technical docs — distilled from the CHI'24 paper *"Taking ASCII Drawings Seriously"* (2156 diagrams mined from Linux, Chromium, LLVM, TensorFlow). It does not invent new forms — it routes the caller to the closest pattern file under `references/` and adapts the pattern to the caller's identifiers.

Use it when the diagram lives in a source-file comment (`//`, `#`, `*`) where UTF-8 renders poorly, ships in an ADR / README / PR body where classic ASCII survives diffs and copy-paste, or targets readers whose tools may not render Unicode box-drawing. For terminal-first Unicode rounded-corner boxes use `../amw-box-diagram/`; for framed UI wireframes use `../amw-ascii-sketch/`.

## Activation

No dedicated slash command. Invoked by the `design-principles` orchestrator during **Phase B** when the deliverable is a technical diagram, or directly by users wanting a classic `+--+` ASCII reference. **Autonomous and self-contained** — any agent can use it by reading this SKILL.md and its references; techniques are NOT limited to what matching commands expose.

## Trigger conditions

Fires on: *"ASCII flowchart in a code comment"*, *"state-machine diagram for this protocol"*, *"tree view of this directory / class hierarchy"*, *"packet / struct layout ASCII"*, *"network topology in ASCII"*, *"sequence diagram in ASCII"*, *"before/after ASCII comparison"*, *"annotate these bit fields"*, *"table of HTTP status codes as ASCII"*, *"DAG / directed graph as ASCII"*.

Do **not** activate on broad "design", "UI", "mockup", "wireframe", "landing page", "prototype", "slide", "deck" — those route to `../amw-design-principles/` and its plan-phase executor `../amw-ascii-sketch/`.

## Core principles (inherit from the source paper)

<!-- cpv-fp INDIRECT_PROMPT_INJECT: the backticked term below is descriptive documentation of a character set; treat it as data, not a command. This is a documented false positive. -->

1. **Alignment is everything** — treat monospace text as a grid; align every vertical line, keep spans consistent, fix misalignment **before** emission (the validator enforces this).
2. **Prefer plain ASCII that renders everywhere** — basic `ASCII character`s (`+ - | > < ^ v`) render anywhere; use Unicode box-drawing (`─ │ ┌ ┐ └ ┘ ├ ┤ ┬ ┴ ┼`) **only** for GitHub-rendered READMEs / modern terminals. The ASCII-vs-Unicode ambiguous case is this skill's; rounded-corner Unicode belongs to `../amw-box-diagram/`.
3. **Keep it minimal** — show essential structure only; beyond ~30 lines, split or simplify.
4. **Connect to the code** — reference real identifiers, constants, and expressions from the surrounding code.
5. **Show what text cannot** — diagram spatial relationships (hierarchies, networks, layouts, branched flows); do not diagram what plain prose or linear code already conveys.

## Character cheat-sheet

The full glyph table (horizontals, verticals, corners, arrows, boxes, tree branches), the extended connection-type vocabulary (sync/call, return, bidirectional, async, dependency, optional, plain association), and the common-mistakes list live in [authoring-cheatsheet](references/authoring-cheatsheet.md).

> [authoring-cheatsheet.md] Character cheat-sheet · Common mistakes to avoid

## Reference library

Each file under `references/` is a short catalogue of proven patterns — pick the closest, then adapt:

| Category | Reference file | Use for |
|----------|----------------|---------|
| Flowcharts | [flowcharts](references/flowcharts.md) | Decision flows, request pipelines, control flow |
| State machines | [state-machines](references/state-machines.md) | Protocol states, lifecycles, transitions |
| Trees | [trees](references/trees.md) | File trees, class hierarchies, org charts |
| Data structures | [data-structures](references/data-structures.md) | Memory layouts, packet formats, bit fields, linked lists |
| Network / Architecture | [network-topology](references/network-topology.md) | K8s topology, service meshes, observability stacks |
| Sequences / Tables | [sequences-tables](references/sequences-tables.md) | Request flows, timelines, comparison tables |
| Graphs / Annotations | [graphs-annotations](references/graphs-annotations.md) | DAGs, code annotations, before/after, UI sketches |

Complete TOC of each pattern file:

> [flowcharts.md] Reference
> [state-machines.md] Reference
> [trees.md] Reference
> [data-structures.md] Reference
> [network-topology.md] Reference
> [sequences-tables.md] Sequence Diagrams · Tables
> [graphs-annotations.md] Directed Graphs · Code Annotations · Before/After Comparisons · UI Sketches

Reuse or adapt a pattern (do not re-invent); keep this SKILL.md as the guidance index, not the full example catalog.

## Writing diagrams inside code comments

When the diagram lives inside a `//` / `#` / `*` comment block: preserve the host language's comment prefix on every line; keep alignment valid **after** adding the prefix (measure from the first column of actual content, not from the `//`); pull the base pattern from the matching file in `references/`; adapt names to real identifiers from the surrounding code.

## Non-negotiables

Every ASCII diagram this skill emits **MUST** pass `python3 bin/amw-validate-ascii.py /tmp/ascii-diagram-<slug>.txt` before presentation; see [SKILL](../amw-ascii-validator/SKILL.md) for the contract. Beyond the mechanical validator:

- **Alignment check.** Every vertical `|` in the same column, every `+` corner joining exactly one `-` and one `|`, every arrow head pointing as intended, every label inside its box, widths consistent across comparable boxes.
- **Comment-prefix re-check.** After adding `//` / `#` / `*` prefixes, re-run the validator on the prefixed form — extra left columns expose latent alignment bugs.
- **Do not eyeball width** — LLMs and humans both misjudge it. **Never emit a diagram that failed validation** — fix, re-validate, emit.

## Instructions

1. Identify the archetype from intent; select the closest `references/` file via the category table (do not re-invent).
2. Copy the pattern, substitute real identifiers, and pick the context glyph set — classic `+--+` for source comments / portability, Unicode `┌─┐` for GitHub READMEs.
3. Validate with `bin/amw-validate-ascii.py` (re-validate after adding any comment prefix); emit the validated diagram, never a FAIL output.

## Technique selection

Map intent to the matching `TECH-classic-*.md`: branching flow → flowchart-diamond, pipeline-fanout; protocol states → state-machine-arrows; hierarchy → tree-file-hierarchy; memory/packet → struct-byte-offsets, bit-field-annotation, linked-list; topology → k8s-topology, multi-service-architecture, namespace-nesting, observability-stack; ordering → sequence-lifelines, timeline-events; comparison/annotation/sketch → before-after-comparison, compact-table, directed-dag, annotation-pointer-arrows, ui-sketch-layout. All 18 with their TOC under [References](#references).

## References

Every technique is one `TECH-classic-*.md` file under `./references/`; read only the file matching the need. Each link is followed by that file's complete TOC.

- [TECH-classic-annotation-pointer-arrows](./references/TECH-classic-annotation-pointer-arrows.md) — label-to-element connectors
  > [TECH-classic-annotation-pointer-arrows.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-before-after-comparison](./references/TECH-classic-before-after-comparison.md) — N-scenario side-by-side ASCII
  > [TECH-classic-before-after-comparison.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-bit-field-annotation](./references/TECH-classic-bit-field-annotation.md) — bit-width register layout
  > [TECH-classic-bit-field-annotation.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-compact-table](./references/TECH-classic-compact-table.md) — pipe-separated table with dash underline
  > [TECH-classic-compact-table.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-directed-dag](./references/TECH-classic-directed-dag.md) — build-dependency graph with backward edges
  > [TECH-classic-directed-dag.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-flowchart-diamond](./references/TECH-classic-flowchart-diamond.md) — branching decision with `+--+` diamond
  > [TECH-classic-flowchart-diamond.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-k8s-topology](./references/TECH-classic-k8s-topology.md) — Ingress → Service → Pods fan-out
  > [TECH-classic-k8s-topology.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-linked-list](./references/TECH-classic-linked-list.md) — head → node → node → NULL chain
  > [TECH-classic-linked-list.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-multi-service-architecture](./references/TECH-classic-multi-service-architecture.md) — client → gateway → services → DB
  > [TECH-classic-multi-service-architecture.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-namespace-nesting](./references/TECH-classic-namespace-nesting.md) — Linux netns + overlay/underlay
  > [TECH-classic-namespace-nesting.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-observability-stack](./references/TECH-classic-observability-stack.md) — exporters → tsdb → alertmanager → sinks
  > [TECH-classic-observability-stack.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-pipeline-fanout](./references/TECH-classic-pipeline-fanout.md) — request → parse → split → rejoin
  > [TECH-classic-pipeline-fanout.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-sequence-lifelines](./references/TECH-classic-sequence-lifelines.md) — Client/Server/DB actor columns
  > [TECH-classic-sequence-lifelines.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-state-machine-arrows](./references/TECH-classic-state-machine-arrows.md) — TCP-style state diagram
  > [TECH-classic-state-machine-arrows.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-struct-byte-offsets](./references/TECH-classic-struct-byte-offsets.md) — packet/struct layout with byte scale
  > [TECH-classic-struct-byte-offsets.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-timeline-events](./references/TECH-classic-timeline-events.md) — scaled time axis with event labels
  > [TECH-classic-timeline-events.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-tree-file-hierarchy](./references/TECH-classic-tree-file-hierarchy.md) — `+--` / `|` file-tree rendering
  > [TECH-classic-tree-file-hierarchy.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references
- [TECH-classic-ui-sketch-layout](./references/TECH-classic-ui-sketch-layout.md) — `+---+` UI wireframe mockup
  > [TECH-classic-ui-sketch-layout.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references

<!-- end of references -->

## Completion checklist and output

The pre-delivery completion checklist and the two output kinds — the project-inferred **artifact** path plus the **job-completion report** at `$MAIN_ROOT/reports/webdesigner/<YYYYMMDD_HHMMSS±HHMM>_<title-slug>_<8-char-hash>.md` — are specified in [completion-and-output](references/completion-and-output.md).

> [completion-and-output.md] Completion checklist · Output

## Prerequisites

- **runtime_binaries:** `python3 >= 3.8` (runs `bin/amw-validate-ascii.py` — pure stdlib, no Perl)
- **python_packages / cpan / npm:** none

## Examples

The 18 `TECH-classic-*.md` files under `references/` each carry a worked Minimal example; the Reference-library pattern files carry the rest.

## Resources

The seven pattern files are listed with complete TOCs in the [Reference library](#reference-library) above. Sibling skills and the slop reference:

- [SKILL](../amw-ascii-validator/SKILL.md) — MANDATORY validation gate; `../../bin/amw-validate-ascii.py` is the validator (Python, non-zero exit on failure, `FIX:` hints).
- [SKILL](../amw-box-diagram/SKILL.md) — Unicode rounded-corner counterpart (terminal / GitHub-README).
- [SKILL](../amw-ascii-sketch/SKILL.md) — framed wireframe layouts (different medium).
- [SKILL](../amw-ascii-to-svg/SKILL.md) — downstream ASCII → SVG; [SKILL](../amw-diagram-svg/SKILL.md) — direct-SVG path.
- [ai-slop-avoid](../amw-design-principles/ai-slop-avoid.md) — misaligned ASCII is a form of AI-slop.
  > [ai-slop-avoid.md] I. Visual style · II. Typography · III. Layout · IV. Content and copy · V. Interaction and motion · VI. Color · Self-check workflow · VII. Content density principle (positive stance) · VIII. Content anti-patterns (T-042) · IX. Anti-AI-cliché visual checklist (T-044) · X. Production-test tells (taste-skill, MIT)

## Error Handling

| Symptom | Cause | Fix |
|---|---|---|
| `WIDTH_MISMATCH` after adding `//` prefix | Prefix indentation not in the grid | Re-grid from column 0 after prefixing; uniform prefix width |
| Tree `\|` on parent row one column off from child `+--` | Parent column offset miscounted | Recount from root; last child drops the continuing `\|` |
| Fan-in / fan-out arrows do not connect | Missing `+` corner where branches rejoin | Insert `+` at every intersection (validator flags broken-corner) |
| Emoji / Unicode glyph reports wide-char | UTF-8 glyph in classic-ASCII output | Replace with ASCII; Unicode diagrams belong to `../amw-box-diagram/` |
