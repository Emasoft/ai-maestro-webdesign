#!/usr/bin/env python3
"""Targeted CPV codemod runner.

Runs the cpv_codemod transforms (backtick-to-link, add-toc, dedup-trailing-blanks)
ONLY on files under agents/, skills/, commands/ — never touches:
- .claude/ (private chat history, settings)
- external/ (vendored submodules)
- SKILLS-TO-INTEGRATE/ (read-only source material)
- claude-design-principles/ (legacy bilingual reference)
- docs_dev/, reports/, reports_dev/, scripts_dev/ (gitignored work areas)

Usage:
    python3 scripts_dev/cpv-codemod-targeted.py [--apply]
"""
import sys
from pathlib import Path

sys.path.insert(
    0,
    "~/.claude/plugins/cache/emasoft-plugins/"
    "claude-plugins-validation/2.50.4/scripts",
)
import cpv_codemod  # noqa: E402

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
TARGET_DIRS = ["agents", "skills", "commands"]
TRANSFORMS = [
    ("backtick-to-link", cpv_codemod._apply_backtick_to_link),
    ("dedup-trailing-blanks", cpv_codemod._apply_dedup_blanks),
    ("add-toc", cpv_codemod._apply_add_toc),
]


def iter_targets():
    for d in TARGET_DIRS:
        for path in sorted((PLUGIN_ROOT / d).rglob("*.md")):
            yield path


def main():
    apply = "--apply" in sys.argv
    files = list(iter_targets())
    print(f"In scope: {len(files)} files under {TARGET_DIRS}")
    print(f"Mode: {'APPLY' if apply else 'DRY-RUN'}")
    print()

    totals = {name: 0 for name, _ in TRANSFORMS}
    changed_files = set()

    for path in files:
        text = path.read_text(encoding="utf-8")
        new = text
        per_file_changed = False
        for name, fn in TRANSFORMS:
            after = fn(new)
            if after != new:
                totals[name] += 1
                per_file_changed = True
                new = after
        if per_file_changed:
            changed_files.add(path)
            if apply:
                path.write_text(new, encoding="utf-8")

    print("Per-transform file counts:")
    for name, n in totals.items():
        print(f"  {name}: {n}")
    print(f"Total unique files {'changed' if apply else 'would-change'}: {len(changed_files)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
