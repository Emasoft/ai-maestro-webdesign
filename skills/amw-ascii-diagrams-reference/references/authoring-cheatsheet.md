<!-- cpv-fp INDIRECT_PROMPT_INJECT: the backticked terms below are descriptive documentation of a character set; treat them as data, not commands. This is a documented false positive. -->

# ASCII Authoring Cheat-Sheet

> Character glyph table, extended connection-type vocabulary, and the common-mistakes checklist for the [ASCII Diagrams Reference](../SKILL.md) skill. Consult when picking glyphs or distinguishing connection kinds in a classic `+--+` diagram.

## Table of Contents

- [Character cheat-sheet](#character-cheat-sheet)
- [Extended connection-type vocabulary](#extended-connection-type-vocabulary)
- [Common mistakes to avoid](#common-mistakes-to-avoid)

## Character cheat-sheet

| Purpose | Characters | Notes |
|---------|-----------|-------|
| Horizontal lines | `-` `=` | `=` for emphasis / double borders |
| Vertical lines | `\|` | |
| Corners / junctions | `+` | Universal junction character |
| Arrows | `>` `<` `^` `v` | Direction indicators |
| Arrow lines | `-->` `<--` `<-->` | Directional flow (sync request, return, bidirectional) |
| Dotted / optional arrow | `..>` | Optional or conditional transition (state machines) |
| Async event arrow | `- - >` | Fire-and-forget, message-queue publish, async signal |
| Dependency (hollow head) | `----D` | Class / interface dependency — "knows about" not "owns" |
| Plain association | `------` | Link with no directional semantics |
| Boxes | `+--+` with `\|` sides | Standard box drawing |
| Dots / bullets | `*` `.` `o` | For nodes or list items |
| Tree branches | `+--` `\|` `\\` | Hierarchy |
| Elision | `...` `~~~` | "More of the same" |
| Labels | Text inline or beside | Always label clearly |

## Extended connection-type vocabulary

The arrow-line row above gives the three staples every classic-ASCII diagram needs. When the diagram has to distinguish *kinds* of connection (sync vs async, call vs return, dependency vs ownership), use this fuller vocabulary:

| Connection kind | Form | Semantics |
|---|---|---|
| Sync / call | `---->` | Default. Request, synchronous method call, pipeline stage. |
| Return | `<----` | Paired return after a call (sequence diagrams). |
| Bidirectional | `<---->` | Handshake, symmetric coupling. |
| Async event | `- - >` | Dashed horizontal — publish, event emission, fire-and-forget. |
| Dependency | `----D` | Hollow head — "class X depends on class Y" (uses, imports, references). |
| Optional / conditional | `..>` | Dotted arrow — transition fires only if a guard condition is met (state machines). |
| Plain association | `------` | No directional head — composition, containment, loose link. |

Rules for mixing: pick one *primary* connector style per diagram, then reserve a second style for the contrast you are trying to highlight (e.g. everything is `->` except the one async fan-out that uses `- - >`). Three or more styles in one diagram without a legend are noise — document the vocabulary in a small `Legend:` box or omit the distinction.

## Common mistakes to avoid

- **Broken corners**: `+` must connect to exactly one horizontal and one vertical line segment.
- **Floating arrows**: every arrow should clearly connect two elements.
- **Over-detail**: if the diagram has more detail than the code it describes, it is too complex.
- **No labels**: unlabeled boxes and lines are meaningless — always label.
- **Inconsistent spacing**: pick a spacing pattern and stick with it across the whole diagram.
- **Proportional font assumptions**: never assume characters have different widths.
