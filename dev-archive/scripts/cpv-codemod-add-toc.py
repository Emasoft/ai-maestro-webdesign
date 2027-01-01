#!/usr/bin/env python3
"""Codemod: add `## Table of Contents` to reference files that lack one.

Eliminates MINORs of category
"Reference file has no table of contents in the first 200 characters"
emitted by the CPV validator's `validate_reference_files`.

Validator's pass condition (mirrored here):
  - Look at the first 200 chars of the file.
  - PASS if any of:
      * `## contents` / `## table of contents` / `## toc` / `## index`
      * `- [x](#anchor)` markdown anchor link
      * `1. [x](#anchor)` numbered TOC

Scope:
  Only `skills/<name>/references/**.md`. SKILL.md, agent files, command files,
  and CLAUDE.md are exempt by `_TOC_EXEMPT_NAMES` / `_TOC_EXEMPT_DIRS`.

Conservative thresholds:
  - Skip files with fewer than 50 lines (TOC adds noise).
  - Skip files that already have a TOC (idempotency).

TOC is built from existing `## ` and `### ` headings, inserted after the
title (`# ...`) and any frontmatter, with one blank line of padding above
and below. GitHub-style anchor slugs.
"""

from __future__ import annotations

import re
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
MIN_LINES = 50

HEAD_PROBE = 200  # chars validator inspects

# TOC presence detectors — must mirror validator regexes exactly
TOC_HEADING_RE = re.compile(
    r"(?im)^##\s*(contents|table\s+of\s+contents|toc|index)(\s|$)"
)
TOC_DASH_RE = re.compile(r"(?m)^-\s*\[.*\]\(#")
TOC_NUM_RE = re.compile(r"(?m)^1\.\s+\[.*\]\(#")


def has_toc_in_first_200(text: str) -> bool:
    """Mirror of validator check — TOC visible in the first 200 chars."""
    head = text[:HEAD_PROBE]
    return bool(
        TOC_HEADING_RE.search(head)
        or TOC_DASH_RE.search(head)
        or TOC_NUM_RE.search(head)
    )


# Anywhere-in-file detector — used for idempotency. The validator's
# 200-char window can miss a TOC that lives past large frontmatter; we
# must NOT re-insert in that case (it would produce two TOC sections).
TOC_HEADING_ANY_RE = re.compile(
    r"(?im)^##\s*(contents|table\s+of\s+contents|toc|index)(\s|$)"
)


def has_toc_anywhere(text: str) -> bool:
    """Detect any `## ...contents` heading anywhere in the file."""
    return bool(TOC_HEADING_ANY_RE.search(text))


def slugify(heading: str) -> str:
    """GitHub-flavored anchor slug.

    Lowercase, strip backticks, replace whitespace with hyphens,
    remove all chars that are not word/hyphen/space, collapse hyphens.
    """
    s = heading.strip().lower()
    s = s.replace("`", "")
    # Drop everything that isn't a letter, digit, hyphen, underscore, space.
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def split_frontmatter(text: str) -> tuple[str, str]:
    """If text starts with `---\\n...\\n---`, return (frontmatter, rest).
    Otherwise return ('', text).
    """
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---\n", 4)
    if end == -1:
        return "", text
    return text[: end + 5], text[end + 5 :]


def find_first_heading(text: str) -> tuple[int, int] | None:
    """Return (start, end_after_newline) of the first `# ` title line."""
    for m in re.finditer(r"(?m)^# .+$", text):
        # end after the trailing newline (if any)
        end = m.end()
        if end < len(text) and text[end] == "\n":
            end += 1
        return (m.start(), end)
    return None


def collect_headings(body_after_title: str) -> list[tuple[int, str]]:
    """Yield (level, raw_text) tuples for `## ` and `### ` headings.

    Skips fenced code blocks. Skips a heading whose normalized title is
    already a TOC heading (defensive — should not happen since we only
    enter this path when no TOC was detected).
    """
    out: list[tuple[int, str]] = []
    in_fence = False
    for raw in body_after_title.split("\n"):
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
        # Skip a literal "Table of Contents" heading just in case
        if re.match(r"(?i)^(contents|table\s+of\s+contents|toc|index)\s*$", title):
            continue
        out.append((level, title))
    return out


def build_toc(headings: list[tuple[int, str]]) -> str:
    """Render the TOC block."""
    if not headings:
        return ""
    lines = ["## Table of Contents", ""]
    seen: dict[str, int] = {}
    for level, title in headings:
        slug = slugify(title)
        if not slug:
            continue
        # GitHub appends -1, -2, ... when the same slug repeats.
        n = seen.get(slug, 0)
        if n:
            anchor = f"{slug}-{n}"
        else:
            anchor = slug
        seen[slug] = n + 1
        indent = "  " * (level - 2)  # h2 → no indent, h3 → 2 spaces
        lines.append(f"{indent}- [{title}](#{anchor})")
    lines.append("")
    return "\n".join(lines) + "\n"


def process_file(path: Path) -> tuple[bool, str | None, str | None]:
    """Add a TOC if missing.

    Returns (modified, sample_excerpt, skip_reason).
    """
    text = path.read_text(encoding="utf-8")
    line_count = text.count("\n") + 1
    if line_count < MIN_LINES:
        return False, None, "under_50_lines"
    # Idempotency: if a TOC heading appears anywhere in the file, do nothing
    # even if the validator's 200-char probe missed it. Re-running the
    # codemod would otherwise produce duplicate TOC sections.
    if has_toc_anywhere(text):
        return False, None, "toc_already_present"
    # Validator passes if anchor links appear in first 200 chars even
    # without an explicit "## Contents" heading — also treat as already-OK.
    if has_toc_in_first_200(text):
        return False, None, "toc_already_visible"

    fm, rest = split_frontmatter(text)

    # Strategy: place the TOC immediately AFTER the frontmatter and
    # BEFORE the title `# ...`. This maximises the chance the TOC
    # heading and at least one link fall inside the validator's 200-char
    # probe window. Most reference files have frontmatter under ~150 chars,
    # leaving ~50 chars for the TOC heading.
    headings = collect_headings(rest)
    toc_block = build_toc(headings)
    if not toc_block:
        return False, None, "no_h2_h3_headings"

    # If frontmatter alone already eats the 200-char probe, the codemod
    # cannot satisfy the validator without rewriting the frontmatter.
    # Skip rather than insert a TOC the validator will keep flagging.
    if len(fm) >= HEAD_PROBE - 1:
        return False, None, "frontmatter_too_large"

    # rest typically starts with optional blank lines + `# Title`. Strip
    # leading blank lines so TOC sits flush against frontmatter, then add
    # exactly one blank line of padding above and below.
    rest_lstripped = rest.lstrip("\n")
    new_text = fm + toc_block + "\n" + rest_lstripped

    path.write_text(new_text, encoding="utf-8")
    sample = "\n".join(toc_block.splitlines()[: 6]) + "\n..."
    return True, sample, None


def iter_reference_files(root: Path):
    skills = root / "skills"
    if not skills.is_dir():
        return
    for skill_dir in skills.iterdir():
        if not skill_dir.is_dir():
            continue
        refs = skill_dir / "references"
        if refs.is_dir():
            yield from refs.rglob("*.md")


def main() -> int:
    files_modified = 0
    skipped: dict[str, int] = {}
    samples: list[tuple[Path, str]] = []
    skip_examples: dict[str, list[Path]] = {}

    for path in iter_reference_files(PLUGIN_ROOT):
        modified, sample, skip_reason = process_file(path)
        if modified:
            files_modified += 1
            if sample and len(samples) < 3:
                samples.append((path.relative_to(PLUGIN_ROOT), sample))
        elif skip_reason:
            skipped[skip_reason] = skipped.get(skip_reason, 0) + 1
            skip_examples.setdefault(skip_reason, []).append(
                path.relative_to(PLUGIN_ROOT)
            )

    print(f"files_modified={files_modified}")
    print("---skipped---")
    for reason, n in sorted(skipped.items()):
        examples = skip_examples.get(reason, [])[:2]
        ex_str = " | ".join(str(e) for e in examples)
        print(f"{reason}: {n}  e.g. {ex_str}")
    print("---samples---")
    for rel, sample in samples:
        print(f">>> {rel}")
        print(sample)
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
