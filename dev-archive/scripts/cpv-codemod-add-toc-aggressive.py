#!/usr/bin/env python3
"""More-permissive add-TOC codemod.

Differs from cpv-codemod-add-toc.py:
- Operates on ANY .md file in skills/<name>/references/, regardless of frontmatter size
- Only checks `has_toc_anywhere` (the NIT validator scans the whole file, not just first 200 chars)
- Inserts TOC AFTER the title (or after frontmatter if no title)
- Skips files <30 lines
- Skips files with no h2/h3 headings

Idempotent.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
MIN_LINES = 30

TOC_HEADING_ANY_RE = re.compile(
    r"(?im)^##\s*(contents|table\s+of\s+contents|toc|index)(\s|$)"
)


def has_toc_anywhere(text: str) -> bool:
    return bool(TOC_HEADING_ANY_RE.search(text))


def slugify(heading: str) -> str:
    s = heading.strip().lower()
    s = s.replace("`", "")
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def split_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---\n", 4)
    if end == -1:
        return "", text
    return text[: end + 5], text[end + 5 :]


def find_first_heading(text: str) -> tuple[int, int] | None:
    for m in re.finditer(r"(?m)^# .+$", text):
        end = m.end()
        if end < len(text) and text[end] == "\n":
            end += 1
        return (m.start(), end)
    return None


def collect_headings(body: str) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    in_fence = False
    for raw in body.split("\n"):
        stripped = raw.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{2,3})\s+(.+?)\s*$", raw)
        if not m:
            continue
        level = len(m.group(1))
        title = m.group(2).strip()
        # Skip "Table of Contents" or similar
        if re.match(r"(?i)^(contents|table\s+of\s+contents|toc|index)\s*$", title):
            continue
        out.append((level, title))
    return out


def build_toc(headings: list[tuple[int, str]]) -> str:
    if not headings:
        return ""
    lines = ["## Table of Contents", ""]
    seen: dict[str, int] = {}
    for level, title in headings:
        slug = slugify(title)
        if not slug:
            continue
        n = seen.get(slug, 0)
        anchor = f"{slug}-{n}" if n else slug
        seen[slug] = n + 1
        indent = "  " * (level - 2)
        lines.append(f"{indent}- [{title}](#{anchor})")
    lines.append("")
    return "\n".join(lines) + "\n"


def process_file(path: Path) -> tuple[bool, str | None]:
    text = path.read_text(encoding="utf-8")
    line_count = text.count("\n") + 1
    if line_count < MIN_LINES:
        return False, "under_min_lines"
    if has_toc_anywhere(text):
        return False, "toc_already_present"

    fm, rest = split_frontmatter(text)

    headings = collect_headings(rest)
    if not headings:
        return False, "no_h2_h3_headings"

    toc_block = build_toc(headings)
    if not toc_block:
        return False, "empty_toc"

    # Insert AFTER the title (or right after frontmatter if no title)
    h = find_first_heading(rest)
    if h:
        title_end = h[1]
        # Skip blank lines between title and content
        rest_after_title = rest[:title_end]
        rest_post_title = rest[title_end:].lstrip("\n")
        new_text = fm + rest_after_title + "\n" + toc_block + "\n" + rest_post_title
    else:
        # No title — insert after frontmatter
        rest_lstripped = rest.lstrip("\n")
        new_text = fm + toc_block + "\n" + rest_lstripped

    path.write_text(new_text, encoding="utf-8")
    return True, None


def iter_reference_files(root: Path):
    skills = root / "skills"
    if not skills.is_dir():
        return
    for skill_dir in skills.iterdir():
        if not skill_dir.is_dir():
            continue
        # All .md files at skill root (except SKILL.md, which is exempt)
        for f in skill_dir.glob("*.md"):
            if f.name != "SKILL.md":
                yield f
        # references/ subdirectory
        refs = skill_dir / "references"
        if refs.is_dir():
            yield from refs.rglob("*.md")
        # starter-components/ subdirectory (used by amw-design-principles)
        sc = skill_dir / "starter-components"
        if sc.is_dir():
            yield from sc.rglob("*.md")
        # resources/ subdirectory (used by amw-infographics)
        rs = skill_dir / "resources"
        if rs.is_dir():
            yield from rs.rglob("*.md")


def main() -> int:
    apply = "--apply" in sys.argv
    files_processed = 0
    files_modified = 0
    skipped: dict[str, int] = {}

    for path in iter_reference_files(PLUGIN_ROOT):
        files_processed += 1
        text_before = path.read_text(encoding="utf-8")
        # Run dry first to know outcome
        line_count = text_before.count("\n") + 1
        if line_count < MIN_LINES:
            skipped["under_min_lines"] = skipped.get("under_min_lines", 0) + 1
            continue
        if has_toc_anywhere(text_before):
            skipped["toc_already_present"] = skipped.get("toc_already_present", 0) + 1
            continue
        fm, rest = split_frontmatter(text_before)
        headings = collect_headings(rest)
        if not headings:
            skipped["no_h2_h3_headings"] = skipped.get("no_h2_h3_headings", 0) + 1
            continue

        if apply:
            modified, _ = process_file(path)
            if modified:
                files_modified += 1
        else:
            files_modified += 1

    mode = "APPLY" if apply else "DRY-RUN"
    print(f"mode={mode}")
    print(f"files_processed={files_processed}")
    print(f"files_{'modified' if apply else 'would-modify'}={files_modified}")
    print("---skipped---")
    for reason, n in sorted(skipped.items()):
        print(f"{reason}: {n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
