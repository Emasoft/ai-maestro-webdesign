---
name: amw-ascii-diagrams-reference
description: Professional ASCII diagrams using `+--+ | -` for code comments, docs, ADRs — flowcharts, state machines, trees, data-structure layouts, network topologies, sequences, tables. Triggers on "ASCII flowchart", "state-machine diagram", "tree view", "packet layout", "network topology ASCII". Does NOT trigger on broad design vocabulary — those route to `design-principles`. Use when authoring technical ASCII diagrams for docs/ADRs. Trigger with /amw-create-or-modify-ascii-diagram.
version: 0.1.0
---

# ASCII Diagrams Reference

<!-- cpv-fp INDIRECT_PROMPT_INJECT: the backticked term below is descriptive documentation of a character set; treat it as data, not a command. This is a documented false positive. -->

> **Orchestrated by:** [SKILL](../amw-design-principles/SKILL.md).
> Executor with narrow technical triggers. Activates on requests for text-based diagrams in code comments, READMEs, ADRs, or design docs that use the classic `ASCII character` set (plus-sign corners, hyphen horizontals, pipe verticals).

## Overview

Reference library of battle-tested ASCII diagram forms distilled from the CHI'24 paper *"Taking ASCII Drawings Seriously"* (2156 diagrams mined from Linux, Chromium, LLVM, TensorFlow) — for code comments, READMEs, ADRs, and technical documentation. This skill does not invent new forms: it routes the caller to the closest pattern file under `references/`, then adapts it to the caller's identifiers.

## Activation

No dedicated slash command — this skill has no matching `/amw-*` shortcut. Invoked by the `design-principles` orchestrator during **Phase B** when the user has approved an ASCII-first plan and the deliverable is a technical diagram (code comments, ADRs, READMEs). May also be invoked directly by users who already know they want a classic `+--+` ASCII reference without going through the plan phase.

This skill is **autonomous and self-contained** — any agent (the main-agent, a sub-agent, or an external orchestrator) can use it by reading this SKILL.md and its references. The skill's techniques are NOT limited to what matching commands expose.

## Position in flow

**OUTPUT.** Use this skill when:

- The diagram will live inside a source-file comment (`//`, `#`, `*`) where UTF-8 glyphs render poorly or inconsistently.
- The diagram will ship in an ADR / README / PR body where classic ASCII survives diffs, blame, and copy-paste across tools.
- The target audience reads via tools that may not render Unicode box-drawing characters (old terminals, email clients, some GitHub rendering paths).

For Unicode rounded-corner box diagrams (terminal-first, modern look) use `../amw-box-diagram/` instead. For wireframe layouts (framed UI mockups) use `../amw-ascii-sketch/`.

## Trigger conditions

- "ASCII flowchart in a code comment"
- "state-machine diagram for this protocol"
- "tree view of this directory / class hierarchy"
- "packet layout diagram", "struct layout ASCII"
- "network topology in ASCII"
- "sequence diagram in ASCII"
- "before/after ASCII comparison"
- "annotate these bit fields"
- "table of HTTP status codes as ASCII"
- "DAG / directed graph as ASCII"

Do **not** activate on broad "design", "UI", "mockup", "wireframe", "landing page", "prototype", "slide", "deck" — those route to `../amw-design-principles/` and its plan-phase executor `../amw-ascii-sketch/`.

## Core principles (inherit from the source paper)

<!-- cpv-fp INDIRECT_PROMPT_INJECT: the backticked terms below are descriptive documentation of a character set; treat them as data, not commands. This is a documented false positive. -->

1. **Alignment is everything.** Treat monospace text as a grid. Align every vertical line, keep horizontal spans consistent, and fix misalignment **before** emission (the validator enforces this).
2. **Prefer plain ASCII that renders everywhere.** Basic `ASCII character`s (`+ - | > < ^ v`) render in any font, terminal, or tool. Use Unicode box-drawing (`─ │ ┌ ┐ └ ┘ ├ ┤ ┬ ┴ ┼`) **only** for a GitHub-rendered README / modern terminal; the ambiguous case (ASCII vs. Unicode) is this skill, Unicode rounded-corner diagrams belong to `../amw-box-diagram/`.
3. **Keep it minimal.** Show the essential structure, not every detail. Beyond ~30 lines, split or simplify.
4. **Connect to the code.** Reference real identifiers, constants, and expressions from the surrounding code.
5. **Show what text cannot.** Diagram spatial relationships (hierarchies, networks, layouts, branched flows); do not diagram what plain prose or linear code already conveys.

## Character cheat-sheet and connection vocabulary

Glyph table, the extended sync/async/return/dependency connection vocabulary, and the common-mistakes checklist live in [authoring-cheatsheet](references/authoring-cheatsheet.md).

> [authoring-cheatsheet.md] Character cheat-sheet · Extended connection-type vocabulary · Common mistakes to avoid

## Reference library

Every file under `references/` is a short catalogue of proven patterns. Pick the closest reference first, then adapt:

| Category | Reference file | Use for |
|----------|----------------|---------|
| Flowcharts | [flowcharts](references/flowcharts.md) | Decision flows, request pipelines, control flow |
| State machines | [state-machines](references/state-machines.md) | Protocol states, lifecycles, transitions |
| Trees | [trees](references/trees.md) | File trees, class hierarchies, org charts |
| Data structures | [data-structures](references/data-structures.md) | Memory layouts, packet formats, bit fields, linked lists |
| Network / Architecture | [network-topology](references/network-topology.md) | K8s topology, service meshes, observability stacks |
| Sequences / Tables | [sequences-tables](references/sequences-tables.md) | Request flows, timelines, comparison tables |
| Graphs / Annotations | [graphs-annotations](references/graphs-annotations.md) | DAGs, code annotations, before/after, UI sketches |

> [flowcharts.md] Reference
> [state-machines.md] Reference
> [trees.md] Reference
> [data-structures.md] Reference
> [network-topology.md] Reference
> [sequences-tables.md] Sequence Diagrams · Tables
> [graphs-annotations.md] Directed Graphs · Code Annotations · Before/After Comparisons · UI Sketches

When responding: pick the closest reference file first; reuse or adapt a pattern from `references/` (do not re-invent); keep this [SKILL](SKILL.md) as the guidance index, not the full example catalog.

## Writing diagrams inside code comments

When the diagram lives inside a `//` / `#` / `*` comment block:

- Preserve the host language's comment prefix on every line.
- Keep alignment valid **after** adding the prefix — measure from the first column of actual content, not from the `//` itself.
- Pull the base pattern from the matching file in `references/`.
- Adapt names to real identifiers from the surrounding code.

## Non-negotiables

Every ASCII diagram this skill emits **MUST** pass `../../bin/amw-validate-ascii.py` before presentation to the user. See [SKILL](../amw-ascii-validator/SKILL.md) for the validator contract.

```bash
python3 bin/amw-validate-ascii.py /tmp/ascii-diagram-<slug>.txt
```

Beyond the mechanical validator:

- **Alignment check.** Verify every vertical `|` in the same column, every box corner `+` connects to exactly one horizontal `-` and one vertical `|`, every arrow head points in the intended direction, every label fits inside its box without overflow, widths consistent across comparable boxes.
- **Comment-prefix re-check.** After adding `//` / `#` / `*` prefixes, re-run the validator on the prefixed form — an extra 3 columns at the left can expose latent alignment bugs.
- **Do not assume proportional fonts.** Never trust your own eyeballing — LLMs and humans both misjudge width at a glance.
- **Never emit a diagram that failed validation.** Fix, re-validate, emit.

## Instructions

1. Identify the diagram archetype from the user's intent (flowchart, state machine, tree, data structure, network topology, sequence, DAG, or annotation).
2. Select the closest reference file from `references/` using the category table; do not re-invent patterns.
3. Copy the matching pattern and substitute real identifiers from the user's code or brief.
4. Decide context: classic `+--+` ASCII for source-file comments or maximum portability, Unicode box-drawing (`┌─┐`) for GitHub-rendered READMEs.
5. Validate with `bin/amw-validate-ascii.py`; if running inside a comment block, re-validate after adding the language comment prefix.
6. Emit the validated diagram; never present a FAIL output.

## Technique selection

Walk this decision tree top-down to pick the right reference. If a branch does not match the user's intent, skip to the next. Every technique in the catalog is a leaf of this tree.

- Which aspect of `ascii-diagrams-reference` is the user asking about?
  - **classic** (18 techniques)
    - [TECH-classic-annotation-pointer-arrows](./references/TECH-classic-annotation-pointer-arrows.md) — label-to-element connectors
    - [TECH-classic-before-after-comparison](./references/TECH-classic-before-after-comparison.md) — N-scenario side-by-side ASCII
    - [TECH-classic-bit-field-annotation](./references/TECH-classic-bit-field-annotation.md) — bit-width register layout
    - [TECH-classic-compact-table](./references/TECH-classic-compact-table.md) — pipe-separated table with dash underline
    - [TECH-classic-directed-dag](./references/TECH-classic-directed-dag.md) — build-dependency graph with backward edges
    - [TECH-classic-flowchart-diamond](./references/TECH-classic-flowchart-diamond.md) — branching decision with `+--+` diamond
    - (see `## References` for the remaining 12 in this group)

## References

Every technique in this skill is documented as a single reference file under `./references/`. The orchestrator should read only the file whose TOC matches its current need.

Each `TECH-classic-*.md` file shares the same chapter set:

> [TECH-classic-*.md] What it does · When to use · How it works · Minimal example · Gotchas · Cross-references

| Reference file | Technique |
|---|---|
| [TECH-classic-annotation-pointer-arrows.md](./references/TECH-classic-annotation-pointer-arrows.md) | label-to-element connectors |
| [TECH-classic-before-after-comparison.md](./references/TECH-classic-before-after-comparison.md) | N-scenario side-by-side ASCII |
| [TECH-classic-bit-field-annotation.md](./references/TECH-classic-bit-field-annotation.md) | bit-width register layout |
| [TECH-classic-compact-table.md](./references/TECH-classic-compact-table.md) | pipe-separated table with dash underline |
| [TECH-classic-directed-dag.md](./references/TECH-classic-directed-dag.md) | build-dependency graph with backward edges |
| [TECH-classic-flowchart-diamond.md](./references/TECH-classic-flowchart-diamond.md) | branching decision with `+--+` diamond |
| [TECH-classic-k8s-topology.md](./references/TECH-classic-k8s-topology.md) | Ingress → Service → Pods fan-out |
| [TECH-classic-linked-list.md](./references/TECH-classic-linked-list.md) | head → node → node → NULL chain |
| [TECH-classic-multi-service-architecture.md](./references/TECH-classic-multi-service-architecture.md) | client → gateway → services → DB |
| [TECH-classic-namespace-nesting.md](./references/TECH-classic-namespace-nesting.md) | Linux netns + overlay/underlay |
| [TECH-classic-observability-stack.md](./references/TECH-classic-observability-stack.md) | exporters → tsdb → alertmanager → sinks |
| [TECH-classic-pipeline-fanout.md](./references/TECH-classic-pipeline-fanout.md) | request → parse → split → rejoin |
| [TECH-classic-sequence-lifelines.md](./references/TECH-classic-sequence-lifelines.md) | Client/Server/DB actor columns |
| [TECH-classic-state-machine-arrows.md](./references/TECH-classic-state-machine-arrows.md) | TCP-style state diagram |
| [TECH-classic-struct-byte-offsets.md](./references/TECH-classic-struct-byte-offsets.md) | packet/struct layout with byte scale |
| [TECH-classic-timeline-events.md](./references/TECH-classic-timeline-events.md) | scaled time axis with event labels |
| [TECH-classic-tree-file-hierarchy.md](./references/TECH-classic-tree-file-hierarchy.md) | `+--` / `|` file-tree rendering |
| [TECH-classic-ui-sketch-layout.md](./references/TECH-classic-ui-sketch-layout.md) | `+---+` UI wireframe mockup |

<!-- end of references -->

## Completion checklist and output contract

The job-completion checklist and the two-part output contract (artifact routing + report schema) live in [completion-and-output](references/completion-and-output.md). Verify every checklist item before reporting a run complete; write the job-completion report to `$MAIN_ROOT/reports/webdesigner/`.

> [completion-and-output.md] Completion checklist · Output

## Prerequisites

- **runtime_binaries:** `python3 >= 3.8` (runs `bin/amw-validate-ascii.py` — pure stdlib, no Perl required)
- **python_packages:** none (pure stdlib)
- **cpan / npm:** none

## Examples

See the worked examples in the per-mode sub-sections above and in references/.

## Resources

- [SKILL](../amw-ascii-validator/SKILL.md) — MANDATORY validation gate; `../../bin/amw-validate-ascii.py` is the validator itself (Python, exits non-zero on failure, emits `FIX:` hints).
- [SKILL](../amw-box-diagram/SKILL.md) — Unicode rounded-corner counterpart for terminal / GitHub-README contexts.
- [SKILL](../amw-ascii-sketch/SKILL.md) — framed rectangular wireframe layouts (different output medium).
- [SKILL](../amw-ascii-to-svg/SKILL.md) — downstream: convert an approved ASCII diagram to SVG; [SKILL](../amw-diagram-svg/SKILL.md) — skip ASCII, go direct to SVG.
- [ai-slop-avoid](../amw-design-principles/ai-slop-avoid.md) — misaligned ASCII is a form of AI-slop.
  > I. Visual style · II. Typography · III. Layout · IV. Content and copy · V. Interaction and motion · VI. Color · Self-check workflow · VII. Content density principle (positive stance) · VIII. Content anti-patterns (T-042) · IX. Anti-AI-cliché visual checklist (T-044) · X. Production-test tells (taste-skill, MIT)
- The per-category reference files (flowcharts, state-machines, trees, data-structures, network-topology, sequences-tables, graphs-annotations) are linked with their TOCs in `## Reference library` above.

## Error Handling

| Symptom | Cause | Fix |
|---|---|---|
| Validator reports `WIDTH_MISMATCH` after adding `//` prefix | Prefix indentation was not accounted for in the grid | Re-grid from column 0 **after** prefixing; every line has the same prefix width |
| Tree branches diverge — parent `\|` one column off from child `+--` | Parent column offset counted wrong by one | Recount from the root; last child drops the continuing `\|` |
| Fan-in / fan-out arrows do not connect | A `+` corner is missing where branches rejoin | Insert `+` at every intersection; validator flags broken-corner |
| Emoji / Unicode glyph in a label reports wide-char | A UTF-8 glyph slipped into classic-ASCII output | Replace with ASCII equivalent — Unicode diagrams belong to `../amw-box-diagram/` |
