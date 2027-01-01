#!/usr/bin/env python3
"""More-permissive backtick→link codemod.

Differs from cpv-codemod-backtick-to-link.py in two ways:
- Allows `../` parent traversal (the validator accepts orchestrator-shared
  library references when listed in plugin.json's
  `cpv.allow_orchestrator_traversal`).
- Resolves the target relative to the SOURCE FILE for both flat and
  parent-traversal forms.

Mirrors CPV regex `(?<!`)\`((?:[\w./-]+/)?[\w.-]+\.md)\`(?!`)`.

Editable surface: agents/*.md, skills/<name>/SKILL.md, skills/<name>/references/**.md,
commands/*.md.

Skips:
- Inside fenced code blocks
- Targets whose file does not exist on disk
- Targets that are absolute paths (start with /)

Idempotent.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
BACKTICK_RE = re.compile(r"(?<!`)`((?:[\w./-]+/)?[\w.-]+\.md)`(?!`)")


def build_fenced_line_set(text: str) -> set[int]:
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
    """Editable surface: only agents/, skills/, commands/, .claude-plugin/."""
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


def rewrite_file(path: Path) -> tuple[int, list[tuple[str, str]]]:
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

        # Skip absolute paths
        if bt_path_str.startswith("/"):
            continue

        # Skip URLs (regex shouldn't allow ://, but be defensive)
        if "://" in bt_path_str:
            continue

        # Resolve target relative to this file's parent (handles ../)
        try:
            target = (path.parent / bt_path_str).resolve()
        except Exception:
            continue
        if not target.is_file():
            continue
        if target.suffix.lower() != ".md":
            continue

        # Don't link to self (would be a no-op)
        if target == path.resolve():
            continue

        stem = target.stem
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
    apply = "--apply" in sys.argv
    total_edits = 0
    files_modified = 0
    all_samples: list[tuple[Path, str, str]] = []

    for path in iter_target_files(PLUGIN_ROOT):
        if apply:
            edits, samples = rewrite_file(path)
        else:
            # dry-run: just count
            text = path.read_text(encoding="utf-8")
            fenced = build_fenced_line_set(text)
            edits = 0
            samples = []
            for m in BACKTICK_RE.finditer(text):
                line_num = text[: m.start()].count("\n")
                if line_num in fenced:
                    continue
                bt_path_str = m.group(1)
                if bt_path_str.startswith("/") or "://" in bt_path_str:
                    continue
                try:
                    target = (path.parent / bt_path_str).resolve()
                except Exception:
                    continue
                if not target.is_file() or target.suffix.lower() != ".md":
                    continue
                if target == path.resolve():
                    continue
                edits += 1
                if len(samples) < 1:
                    stem = target.stem
                    samples.append((m.group(0), f"[{stem}]({bt_path_str})"))

        if edits > 0:
            files_modified += 1
            total_edits += edits
            for old, new in samples:
                if len(all_samples) < 9:
                    all_samples.append((path.relative_to(PLUGIN_ROOT), old, new))

    mode = "APPLY" if apply else "DRY-RUN"
    print(f"mode={mode}")
    print(f"files_modified={files_modified}")
    print(f"total_edits={total_edits}")
    print("---samples---")
    for rel, old, new in all_samples[:9]:
        print(f"{rel}: {old}  ->  {new}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
