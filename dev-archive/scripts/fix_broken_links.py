#!/usr/bin/env python3
"""Deterministically repair broken relative .md links in the design-md split
cascade (and the amw-mermaid-render doubled-`references/` bug).

Root cause: the design-md split moved ~28 reference files into five new skill
dirs. Cross-references between those files used relative paths that broke when
the targets landed in a different directory. CPV reports each as a "Broken
internal link" (validate_documentation.py) and/or "Broken file reference"
(cpv_validation_common.validate_md_file_paths).

Resolution strategy (NO content loss, paths only):
  1. Build a filename -> [absolute paths] index over the scoped repair domain:
     skills/amw-design-md*/  (skill roots + their references/) and
     skills/amw-mermaid-render/references/.
     ai-slop-avoid.md is intentionally pinned to the design-md-audit copy.
  2. For every markdown link [text](RELPATH) in every .md under the repair
     domain (plus agents/ and commands/ which reference into it), if RELPATH
     ends in .md and the CPV resolution (md.parent/RELPATH then plugin_root/
     RELPATH) does NOT resolve, look up RELPATH's basename in the index.
       - exactly one candidate  -> rewrite the link to the correct relative path
         from the owning file, preserving ./ vs ../ shape minimally.
       - zero candidates        -> UNRESOLVED (report, never delete).
       - many candidates        -> pick the same-skill-family candidate if
         unique; else UNRESOLVED (report).
  3. Only the path inside the parentheses is changed; link text untouched.

This script EDITS files in place. It prints a per-file change log and a final
summary, and writes UNRESOLVED entries to stderr.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent

# --- scoped repair domain -------------------------------------------------
# Directories whose .md files we will REWRITE links inside.
OWNER_GLOBS = [
    "skills/amw-design-md/**/*.md",
    "skills/amw-design-md-spec/**/*.md",
    "skills/amw-design-md-audit/**/*.md",
    "skills/amw-design-md-author/**/*.md",
    "skills/amw-design-md-convert/**/*.md",
    "skills/amw-design-md-extract/**/*.md",
    "skills/amw-mermaid-render/references/**/*.md",
    "agents/*.md",
    "commands/*.md",
]

# Directories searched to RESOLVE a moved target by basename.
TARGET_DIRS = [
    "skills/amw-design-md",
    "skills/amw-design-md/references",
    "skills/amw-design-md-spec/references",
    "skills/amw-design-md-audit/references",
    "skills/amw-design-md-author/references",
    "skills/amw-design-md-convert/references",
    "skills/amw-design-md-extract/references",
    "skills/amw-mermaid-render/references",
]

# Basenames that exist in more than one TARGET_DIR get a deterministic pin.
# ai-slop-avoid.md lives both at design-principles (separate copy) and at
# design-md-audit/references (the design-md family copy, where it landed in
# the split). The design-md family refs must point at the family copy.
PINNED = {
    "ai-slop-avoid.md": PLUGIN_ROOT / "skills/amw-design-md-audit/references/ai-slop-avoid.md",
}

MD_LINK_RE = re.compile(r"(\[[^\]]*\]\()([^)]+)(\))")


def build_index() -> dict[str, list[Path]]:
    idx: dict[str, list[Path]] = {}
    for d in TARGET_DIRS:
        base = PLUGIN_ROOT / d
        if not base.is_dir():
            continue
        for p in base.glob("*.md"):
            idx.setdefault(p.name, []).append(p.resolve())
    return idx


def owner_files() -> list[Path]:
    seen: set[Path] = set()
    out: list[Path] = []
    for g in OWNER_GLOBS:
        for p in PLUGIN_ROOT.glob(g):
            rp = p.resolve()
            if rp.is_file() and rp not in seen:
                seen.add(rp)
                out.append(rp)
    return out


def cpv_resolves(owner: Path, target_no_anchor: str) -> bool:
    """Mirror CPV resolution: owner.parent/target then plugin_root/target."""
    if (owner.parent / target_no_anchor).exists():
        return True
    if (PLUGIN_ROOT / target_no_anchor).exists():
        return True
    return False


def family_of(p: Path) -> str | None:
    """Return the amw-design-md* skill dir name a path belongs to, else None."""
    try:
        rel = p.relative_to(PLUGIN_ROOT / "skills")
    except ValueError:
        return None
    return rel.parts[0] if rel.parts else None


def main() -> int:
    idx = build_index()
    unresolved: list[str] = []
    total_fixed = 0
    files_changed = 0

    for owner in owner_files():
        try:
            text = owner.read_text(encoding="utf-8")
        except Exception:
            continue
        orig = text
        file_fixes: list[str] = []
        # Fenced-code ranges are stripped by CPV before its broken-link checks,
        # so a link inside a ```fence``` is never flagged — leave it untouched.
        fence_ranges = [(mm.start(), mm.end()) for mm in re.finditer(r"```[\s\S]*?```", text)]

        def in_fence(pos: int) -> bool:
            return any(a <= pos < b for a, b in fence_ranges)

        def repl(m: re.Match) -> str:
            nonlocal file_fixes
            if in_fence(m.start()):
                return m.group(0)
            pre, target, post = m.group(1), m.group(2), m.group(3)
            t = target.strip()
            # skip URLs/anchors/non-md
            if t.startswith(("http://", "https://", "mailto:", "#", "tel:", "data:", "//")):
                return m.group(0)
            no_anchor = t.split("#", 1)[0].split("?", 1)[0]
            if not no_anchor.lower().endswith(".md"):
                return m.group(0)
            # already resolves? leave it
            if cpv_resolves(owner, no_anchor):
                return m.group(0)
            base = os.path.basename(no_anchor)
            # pinned target?
            if base in PINNED:
                cand = PINNED[base]
            else:
                cands = idx.get(base, [])
                if len(cands) == 1:
                    cand = cands[0]
                elif len(cands) > 1:
                    # disambiguate by same design-md family if owner is in one
                    fam = family_of(owner)
                    same = [c for c in cands if family_of(c) == fam] if fam else []
                    if len(same) == 1:
                        cand = same[0]
                    else:
                        unresolved.append(
                            f"{owner.relative_to(PLUGIN_ROOT)} -> {target} "
                            f"(AMBIGUOUS: {len(cands)} candidates: "
                            f"{[str(c.relative_to(PLUGIN_ROOT)) for c in cands]})"
                        )
                        return m.group(0)
                else:
                    unresolved.append(
                        f"{owner.relative_to(PLUGIN_ROOT)} -> {target} "
                        f"(NO candidate named {base} in repair domain)"
                    )
                    return m.group(0)
            # compute new relative path from owner.parent to candidate
            new_rel = os.path.relpath(cand, owner.parent)
            anchor = t[len(no_anchor):]  # preserve #frag if present
            new_target = new_rel + anchor
            file_fixes.append(f"    {target}  ->  {new_target}")
            return f"{pre}{new_target}{post}"

        text = MD_LINK_RE.sub(repl, text)

        if text != orig:
            owner.write_text(text, encoding="utf-8")
            files_changed += 1
            total_fixed += len(file_fixes)
            print(f"[FIXED] {owner.relative_to(PLUGIN_ROOT)}  ({len(file_fixes)} link(s))")
            for f in file_fixes:
                print(f)

    print()
    print(f"=== SUMMARY: {total_fixed} link(s) rewritten across {files_changed} file(s) ===")
    if unresolved:
        print(f"\n=== UNRESOLVED ({len(unresolved)}) — reported, NOT modified ===", file=sys.stderr)
        for u in unresolved:
            print(f"  {u}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
