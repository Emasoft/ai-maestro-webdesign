"""Attach each embedded TOC digest (`> [ref.md] A · B`) to the list item that links it.

CPV 5.39.8 reads the lines indented deeper than a list item as that item's embedded
TOC, so an unindented `>` line after the item no longer counts (and Markdown renders
it outside the item). Digests whose headings no longer match the reference file are
regenerated with CPV's own extract_toc_headings.

Usage: python3 toc_indent_digests.py <plugin root> <CPV scripts dir> [--apply]
"""

import re
import sys
from pathlib import Path

root, cpv = Path(sys.argv[1]), sys.argv[2]
sys.path.insert(0, cpv)
from cpv_token_estimate import estimate_tokens  # noqa: E402
from cpv_validation_common import ValidationReport, extract_toc_headings, parse_frontmatter, validate_toc_embedding  # noqa: E402

DIGEST = re.compile(r"^>\s*\[([^\]]+\.md)\]\s")
ITEM = re.compile(r"^(\s*)((?:[-*+]|\d+[.)])\s+)")
LINK = re.compile(r"\[[^\]]+\]\(([^\s)]+\.md)\)")
FENCE = re.compile(r"^\s*(```|~~~)")


def fix(text: str, folder: Path) -> tuple[str, int, int]:
    out: list[str] = []
    indent, links, fenced, moved, renewed = "", {}, False, 0, 0
    for line in text.split("\n"):
        if FENCE.match(line):
            fenced = not fenced
        digest = None if fenced else DIGEST.match(line)
        if not digest:
            item = ITEM.match(line)
            indent = " " * (len(item[1]) + len(item[2].rstrip()) + 1) if item else ""
            links = {Path(t).name: folder / t for t in LINK.findall(line)}
            out.append(line)
            continue
        ref = links.get(digest[1])
        if ref and ref.is_file():
            headings = extract_toc_headings(ref.read_text(encoding="utf-8"))
            low = line.lower().replace("`", "")
            if headings and not all(h.lower().replace("`", "") in low for h in headings):
                line = f"> [{digest[1]}] " + " · ".join(headings)
                renewed += 1
        moved += bool(indent)
        out.append(indent + line)
    return "\n".join(out), moved, renewed


def findings(text: str, path: Path) -> list[str]:
    report = ValidationReport()
    validate_toc_embedding(text, path, path.parent, report)
    return [r.message for r in report.results if r.level in ("MINOR", "NIT")]


files = sorted([*root.glob("skills/*/SKILL.md"), *root.glob("agents/*.md")])
total = [0, 0, 0, 0]
for path in files:
    old = path.read_text(encoding="utf-8")
    new, moved, renewed = fix(old, path.parent)
    before, after = findings(old, path), findings(new, path)
    tokens = estimate_tokens(parse_frontmatter(new)[1]).tokens if path.name == "SKILL.md" else 0
    for i, n in enumerate((len(before), len(after), moved, renewed)):
        total[i] += n
    if after or tokens > 5000:
        print(path.relative_to(root), "left:", len(after), "tokens:", tokens, "lines:", new.count("\n") + 1)
        for message in after:
            print("   ", message[:150])
    if "--apply" in sys.argv and new != old:
        path.write_text(new, encoding="utf-8")
print("findings before/after: %d/%d; digests indented: %d; digests regenerated: %d" % tuple(total))
