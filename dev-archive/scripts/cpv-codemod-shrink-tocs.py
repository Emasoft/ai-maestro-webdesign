#!/usr/bin/env python3
"""Shrink TOCs in heavily-referenced reference files.

For files that are referenced by many SKILL.md / agent / command files,
the TOC entry count must be small enough to embed in each parent file.

This codemod:
- Scans the report for files with TOC mismatches
- Picks files referenced N+ times
- Strips sub-headings (h3 entries) from the TOC, keeping only h2 entries
- The actual h3 headings in the body remain untouched

Idempotent.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent

# List of high-reference files to shrink
TARGETS = [
    "skills/amw-design-principles/references/skill-invocation-protocol.md",
    "skills/amw-design-principles/references/sub-agent-return-contract.md",
    "skills/amw-design-principles/references/iteration-budget.md",
    "skills/amw-design-principles/typography-system.md",
    "skills/amw-design-principles/color-system.md",
    "skills/amw-design-principles/spacing-rhythm.md",
    "skills/amw-design-principles/references/phase-a-frozen-spec.md",
    "skills/amw-design-principles/references/agent-interaction-patterns.md",
    "skills/amw-design-principles/references/authority-hierarchy.md",
    "skills/amw-design-principles/references/two-mode-workflow.md",
    "skills/amw-design-principles/references/project-output-routing.md",
    "skills/amw-design-principles/references/agent-authoring-philosophy.md",
    "skills/amw-design-md/references/audit-passes.md",
    "skills/amw-design-md/references/review-rubric.md",
    "skills/amw-diagram-formats/references/html.md",
    "skills/amw-diagram-formats/references/svg.md",
    "skills/amw-diagram-formats/references/mermaid.md",
    "skills/amw-diagram-formats/references/ascii.md",
    "skills/amw-diagram-formats/references/ir-schema.md",
    "skills/amw-diagram-formats/references/conversion-matrix.md",
    "skills/amw-diagram-formats/references/modify-flow.md",
    "skills/amw-diagram-formats/references/validation.md",
    "skills/amw-diagram-formats/references/validation-dispatcher.md",
    "skills/amw-diagram-formats/references/diff-algorithm.md",
    "skills/amw-design-md/references/style-details.md",
    "skills/amw-design-md/references/canonical-spec-google-alpha.md",
    "skills/amw-pretext/references/use-pretext-decision-guide.md",
    # New targets identified after first pass
    "skills/amw-infographics/resources/style-details.md",
    "skills/amw-diagram-architecture/references/examples.md",
    "skills/amw-design-principles/ai-slop-avoid.md",
    "skills/amw-design-principles/design-heuristics.md",
    "skills/amw-design-principles/question-templates.md",
    "skills/amw-design-md/references/audit-passes.md",
    "skills/amw-design-md/references/review-rubric.md",
    # Shadcn-ui references
    "skills/amw-shadcn-ui/references/components.md",
    # Pretext references — many of these have nested
    "skills/amw-pretext/references/TECH-72-use-pretext-decision-guide.md",
    "skills/amw-mermaid-render/references/themes.md",
    "skills/amw-mermaid-render/references/grammar-types.md",
    # ux-flows references
    "skills/amw-ux-flows/references/figma-integration.md",
    "skills/amw-ux-flows/references/mermaid-patterns.md",
    "skills/amw-design-extract/references/api-reference.md",
    "skills/amw-design-extract/references/install-commands.md",
    "skills/amw-pretext/references/scripting-prompts.md",
    "skills/amw-pretext/references/integration-patterns.md",
]


def shrink_toc(text: str) -> tuple[str, int]:
    """Replace nested TOC list (with sub-bullets) with flat top-level only.

    Returns (new_text, num_entries_removed).
    """
    # Find the TOC section
    toc_pattern = re.compile(
        r"(?im)(^##\s*(?:table\s+of\s+contents|contents|toc|index)\s*\n)(.*?)(?=\n##\s|\Z)",
        re.DOTALL,
    )
    m = toc_pattern.search(text)
    if not m:
        return text, 0

    heading = m.group(1)
    block = m.group(2)

    # Split block into lines, keep only top-level entries
    # Top-level: starts with `- [` or `- text` at column 0
    # Sub-level: starts with `  - ` (indented)
    new_lines = []
    removed = 0
    for line in block.split("\n"):
        if not line.strip():
            new_lines.append(line)
            continue
        # Is this a sub-bullet (indented list entry)?
        if re.match(r"^\s+-\s+\[", line) or re.match(r"^\s\s+\d+\.\s+\[", line):
            removed += 1
            continue
        new_lines.append(line)

    if removed == 0:
        return text, 0

    new_block = "\n".join(new_lines)
    new_text = text[: m.start()] + heading + new_block + text[m.end() :]
    return new_text, removed


def main() -> int:
    apply = "--apply" in sys.argv
    total_removed = 0
    files_modified = 0

    for fp in TARGETS:
        path = PLUGIN_ROOT / fp
        if not path.is_file():
            print(f"MISSING: {fp}")
            continue
        text = path.read_text(encoding="utf-8")
        new_text, removed = shrink_toc(text)
        if removed > 0:
            files_modified += 1
            total_removed += removed
            if apply:
                path.write_text(new_text, encoding="utf-8")
            print(f"  {fp}: -{removed} sub-entries")

    mode = "APPLY" if apply else "DRY-RUN"
    print(f"\nmode={mode}")
    print(f"files_modified={files_modified}")
    print(f"total_entries_removed={total_removed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
