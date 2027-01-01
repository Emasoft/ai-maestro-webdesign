#!/usr/bin/env python3
"""Embed the TOC of each referenced .md file into its parent SKILL.md.

Mirrors the validator's TOC-embedding rule:
- For each markdown link in a SKILL.md (or agent.md, command.md) that points to
  a .md file with a TOC section, the target's TOC headings must appear within
  the next ~100 lines.
- Mechanical fix: after each list-item link `- [name](path.md) ...`, insert a
  blockquote-style TOC verbatim. The validator checks lower-cased substring
  matching, so we just need each heading title to appear somewhere in the next
  100 lines.

Idempotent: skips if the next 100 lines already contain ≥80% of the TOC headings.

Editable surface: agents/*.md, commands/*.md, skills/<name>/SKILL.md,
skills/<name>/references/**.md.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent

# Same regex the validator uses
_TOC_SECTION_RE = re.compile(
    r"(?im)^##\s*(table\s+of\s+contents|contents|toc|index)\s*\n(.*?)(?=\n##\s|\Z)",
    re.DOTALL,
)
_TOC_ENTRY_RE = re.compile(
    r"(?m)^[\s]*(?:[-*+]|\d+\.)\s+(?:\[([^\]]+)\]\([^)]*\)|(.+))"
)
_LIST_ITEM_RE = re.compile(r"\s*(?:[-*+]|\d+\.)\s")
_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:\.\.?/|/)?[^\s)]+\.md)\)")


def extract_toc_headings(md_content: str) -> list[str]:
    m = _TOC_SECTION_RE.search(md_content)
    if not m:
        return []
    toc_block = m.group(2)
    headings: list[str] = []
    for entry_match in _TOC_ENTRY_RE.finditer(toc_block):
        title = (entry_match.group(1) or entry_match.group(2) or "").strip()
        if not title or title.startswith("---"):
            continue
        title_clean = re.sub(r"^\d+[a-z]?\.\s*", "", title).strip()
        if title_clean:
            headings.append(title_clean)
    return headings


def build_fenced_line_set(text: str) -> set[int]:
    inside: set[int] = set()
    in_block = False
    for idx, line in enumerate(text.split("\n")):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_block = not in_block
            inside.add(idx)
            continue
        if in_block:
            inside.add(idx)
    return inside


SKILL_WORD_LIMIT = 4500  # Safety margin under 5000-word MAJOR threshold


def iter_target_files(root: Path):
    yield from (root / "agents").glob("*.md")
    yield from (root / "commands").glob("*.md")
    skills = root / "skills"
    if skills.is_dir():
        for skill_dir in skills.iterdir():
            if not skill_dir.is_dir():
                continue
            skill_md = skill_dir / "SKILL.md"
            if skill_md.is_file():
                # Skip SKILL.md files at risk of exceeding the 5000-word MAJOR threshold
                wc = len(skill_md.read_text(encoding='utf-8').split())
                if wc < SKILL_WORD_LIMIT:
                    yield skill_md
            refs = skill_dir / "references"
            if refs.is_dir():
                yield from refs.rglob("*.md")


def process_file(path: Path, root: Path) -> tuple[int, list[str]]:
    """Return (n_inserts, sample_paths). Inserts TOC blockquotes after list-item links."""
    text = path.read_text(encoding="utf-8")
    fenced = build_fenced_line_set(text)
    lines = text.split("\n")
    new_lines: list[str] = []

    inserts = 0
    samples: list[str] = []
    skip_until = -1

    for idx, line in enumerate(lines):
        new_lines.append(line)

        if idx <= skip_until:
            continue
        if idx in fenced:
            continue

        # Process BOTH list items and inline references with markdown links to .md
        # (the validator emits "Reference to" findings for non-list refs too)
        all_links = list(_MD_LINK_RE.finditer(line))
        if not all_links:
            continue

        is_list = _LIST_ITEM_RE.match(line) is not None

        # Process each link: gather TOCs to embed
        toc_blocks_to_add = []
        for m in all_links:
            link_target = m.group(2)
            if link_target.startswith(("http://", "https://", "mailto:", "/", "#")):
                continue
            try:
                target_path = (path.parent / link_target).resolve()
            except Exception:
                continue
            if not target_path.is_file() or target_path.suffix.lower() != ".md":
                continue
            try:
                target_text = target_path.read_text(encoding="utf-8")
            except Exception:
                continue
            toc_headings = extract_toc_headings(target_text)
            if not toc_headings:
                continue

            # Check if next 100 lines already contain ≥80% of THIS file's headings
            end = min(len(lines), idx + 100)
            nearby = "\n".join(lines[idx:end]).lower()
            nearby_no_bt = nearby.replace("`", "")
            present = sum(
                1 for h in toc_headings
                if h.lower() in nearby or h.lower().replace("`", "") in nearby_no_bt
            )
            if present >= len(toc_headings) * 0.8 and present >= 1:
                continue

            # Build TOC block for this link
            toc_compact = " · ".join(toc_headings[:30])
            if len(toc_headings) > 30:
                toc_compact += f" · …(+{len(toc_headings) - 30})"
            toc_blocks_to_add.append((target_path.name, toc_compact))

        if not toc_blocks_to_add:
            continue

        indent_match = re.match(r"^(\s*)", line)
        indent = indent_match.group(1) if indent_match else ""
        if is_list:
            sub_indent = f"{indent}  "
        else:
            # For inline (non-list) references, use the same indent as the line
            sub_indent = indent
        for name, toc_compact in toc_blocks_to_add:
            new_lines.append(f"{sub_indent}> [{name}] {toc_compact}")
            inserts += 1
            if len(samples) < 3:
                samples.append(f"{path.relative_to(root)}:{idx+1} +TOC for {name}")

    if inserts == 0:
        return 0, []

    new_text = "\n".join(new_lines)
    path.write_text(new_text, encoding="utf-8")
    return inserts, samples


def main() -> int:
    apply = "--apply" in sys.argv
    files_modified = 0
    total_inserts = 0
    all_samples: list[str] = []

    for path in iter_target_files(PLUGIN_ROOT):
        if apply:
            inserts, samples = process_file(path, PLUGIN_ROOT)
        else:
            # Dry-run: check what WOULD change
            text = path.read_text(encoding="utf-8")
            fenced = build_fenced_line_set(text)
            lines = text.split("\n")
            inserts = 0
            samples = []
            for idx, line in enumerate(lines):
                if idx in fenced or not _LIST_ITEM_RE.match(line):
                    continue
                first_link = None
                for m in _MD_LINK_RE.finditer(line):
                    first_link = m
                    break
                if not first_link:
                    continue
                link_target = first_link.group(2)
                if link_target.startswith(("http://", "https://", "mailto:", "/", "#")):
                    continue
                try:
                    target_path = (path.parent / link_target).resolve()
                except Exception:
                    continue
                if not target_path.is_file() or target_path.suffix.lower() != ".md":
                    continue
                try:
                    target_text = target_path.read_text(encoding="utf-8")
                except Exception:
                    continue
                toc_headings = extract_toc_headings(target_text)
                if not toc_headings:
                    continue
                end = min(len(lines), idx + 100)
                nearby = "\n".join(lines[idx:end]).lower()
                nearby_no_bt = nearby.replace("`", "")
                present = sum(
                    1 for h in toc_headings
                    if h.lower() in nearby or h.lower().replace("`", "") in nearby_no_bt
                )
                if present >= len(toc_headings) * 0.8 and present >= 1:
                    continue
                inserts += 1
                if len(samples) < 1:
                    samples.append(f"{path.relative_to(PLUGIN_ROOT)}:{idx+1} +TOC")
        if inserts > 0:
            files_modified += 1
            total_inserts += inserts
            for s in samples:
                if len(all_samples) < 6:
                    all_samples.append(s)

    mode = "APPLY" if apply else "DRY-RUN"
    print(f"mode={mode}")
    print(f"files_{'modified' if apply else 'would-modify'}={files_modified}")
    print(f"total_inserts={total_inserts}")
    print("---samples---")
    for s in all_samples:
        print(s)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
