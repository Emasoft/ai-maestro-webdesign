#!/usr/bin/env python3
r"""Codemod: backtick `.md` references → markdown links.

Mirrors the CPV validator regex
    (?<!`)`((?:[\w./-]+/)?[\w.-]+\.md)`(?!`)
so each rewrite eliminates exactly one MINOR of category
"Reference uses backtick format instead of markdown link".

Editable surface: agents/*.md, skills/<name>/SKILL.md,
skills/<name>/references/**.md, commands/*.md.

Skips:
  - Inside fenced code blocks (``` and ~~~).
  - References whose target file does not exist on disk
    (would create a broken link; CPV's broken-reference rule would punish us).
  - .md targets that resolve into a known false-positive shape after the
    above are excluded — the validator's regex itself only captures `.md`
    paths, so the wider false-positive list (npm, schema-IDs, URLs) cannot
    appear in the captured text.

Idempotent by construction — the rewrite swaps backticks for `[stem](path)`
which the regex no longer matches.
"""

from __future__ import annotations

import re
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent

# Mirrors CPV's _BACKTICK_REF_RE
BACKTICK_RE = re.compile(r"(?<!`)`((?:[\w./-]+/)?[\w.-]+\.md)`(?!`)")


def build_fenced_line_set(text: str) -> set[int]:
    """Return 0-based line indices inside fenced code blocks."""
    lines = text.split("\n")
    inside: set[int] = set()
    in_block = False
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_block = not in_block
            inside.add(idx)
            continue
        if in_block:
            inside.add(idx)
    return inside


def iter_target_files(root: Path):
    """Yield every editable .md file under the working surface."""
    yield from (root / "agents").glob("*.md")
    yield from (root / "commands").glob("*.md")
    skills = root / "skills"
    if skills.is_dir():
        for skill_dir in skills.iterdir():
            if not skill_dir.is_dir():
                continue
            skill_md = skill_dir / "SKILL.md"
            if skill_md.is_file():
                yield skill_md
            refs = skill_dir / "references"
            if refs.is_dir():
                yield from refs.rglob("*.md")


def rewrite_file(path: Path, root: Path) -> tuple[int, list[tuple[str, str]]]:
    """Rewrite one file. Returns (n_edits, sample_diffs[: 3])."""
    text = path.read_text(encoding="utf-8")
    fenced = build_fenced_line_set(text)
    samples: list[tuple[str, str]] = []
    edits = 0

    out: list[str] = []
    cursor = 0

    for m in BACKTICK_RE.finditer(text):
        line_num = text[: m.start()].count("\n")
        if line_num in fenced:
            continue

        bt_path_str = m.group(1)

        # Skip cross-skill / parent-traversal references. Converting them
        # to markdown links unmasks a separate validator rule that flags
        # `../` in [text](path) as MAJOR ("skill should be self-contained").
        # The MINOR for backtick format is the lesser sin in that case.
        if "../" in bt_path_str:
            continue

        # Verify the target file actually exists relative to THIS file's
        # parent directory. The CPV validator resolves markdown links
        # relative to the .md they appear in (e.g. SKILL.md links resolve
        # against skills/<name>/), so a path that only happens to exist
        # at plugin root is a broken link from the SKILL.md's POV. Leave
        # those as backticks — better to keep one MINOR than create a
        # MAJOR for a broken reference.
        target = path.parent / bt_path_str
        if not target.is_file():
            continue

        # Skip if target isn't actually a .md (regex already enforces .md
        # extension via greedy match — but be defensive against odd casing).
        if target.suffix.lower() != ".md":
            continue

        stem = target.stem  # filename without extension
        replacement = f"[{stem}]({bt_path_str})"
        out.append(text[cursor : m.start()])
        out.append(replacement)
        cursor = m.end()
        edits += 1
        if len(samples) < 3:
            samples.append((m.group(0), replacement))

    if edits == 0:
        return 0, []

    out.append(text[cursor:])
    new_text = "".join(out)
    path.write_text(new_text, encoding="utf-8")
    return edits, samples


def main() -> int:
    total_edits = 0
    files_modified = 0
    all_samples: list[tuple[Path, str, str]] = []

    for path in iter_target_files(PLUGIN_ROOT):
        edits, samples = rewrite_file(path, PLUGIN_ROOT)
        if edits > 0:
            files_modified += 1
            total_edits += edits
            for old, new in samples:
                if len(all_samples) < 9:
                    all_samples.append((path.relative_to(PLUGIN_ROOT), old, new))

    print(f"files_modified={files_modified}")
    print(f"total_edits={total_edits}")
    print("---samples---")
    for rel, old, new in all_samples[:9]:
        print(f"{rel}: {old}  ->  {new}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
