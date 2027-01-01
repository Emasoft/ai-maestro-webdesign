#!/usr/bin/env python3
"""Deterministically complete partial/missing TOC embeds in every
skills/*/SKILL.md so CPV's validate_toc_embedding emits zero MINORs.

CPV rule (cpv_validation_common.validate_toc_embedding):
  For each markdown link [text](RELPATH) whose RELPATH resolves to an existing
  .md file with a non-empty Table-of-Contents (extract_toc_headings), EVERY
  one of those heading strings must appear (case-insensitive substring, with
  backticks ignored) somewhere in the 100 lines following the link's line.
  Otherwise -> MINOR "N/M TOC headings embedded".

House embed format (matches the known-good amw-mermaid-render/SKILL.md):
  the link line, then immediately a blockquote line:
      > [<target-basename>] H1 · H2 · H3 · …
  listing ALL headings joined by " · ".

This script, for EACH link occurrence in EACH SKILL.md:
  1. resolves RELPATH the way CPV does (skill_dir/RELPATH, then plugin_root);
  2. skips: non-.md, URLs/anchors, TOC-exempt targets (SKILL.md / CLAUDE.md /
     agents|commands|rules dirs), targets with an empty TOC, and links inside
     fenced code blocks;
  3. extracts the full heading list;
  4. checks the 100-line window after the link line; if not all headings are
     present, it REMOVES any stale embed blockquote(s) for that same target
     directly under the link and INSERTS one complete embed blockquote line.

Idempotent: re-running makes no further changes once every embed is complete.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
CPV_SCRIPTS = "~/.claude/plugins/cache/emasoft-plugins/claude-plugins-validation/2.126.8/scripts"
sys.path.insert(0, CPV_SCRIPTS)
from cpv_validation_common import extract_toc_headings  # noqa: E402

_TOC_EXEMPT_NAMES = {"SKILL.md", "CLAUDE.md", "README.md", "AGENTS.md"}
_TOC_EXEMPT_DIRS = {"agents", "commands", "rules"}

MD_LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
WINDOW = 100


def is_toc_exempt(p: Path) -> bool:
    if p.name in _TOC_EXEMPT_NAMES:
        return True
    return any(part in _TOC_EXEMPT_DIRS for part in p.parts)


def resolve(skill_md: Path, target: str) -> Path | None:
    p = skill_md.parent / target
    if p.is_file():
        return p
    p = PLUGIN_ROOT / target
    if p.is_file():
        return p
    return None


def build_fence_line_set(lines: list[str]) -> set[int]:
    fenced: set[int] = set()
    in_fence = False
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith("```"):
            fenced.add(i)
            in_fence = not in_fence
            continue
        if in_fence:
            fenced.add(i)
    return fenced


def embed_line_for(target_basename: str, headings: list[str]) -> str:
    return f"> [{target_basename}] " + " · ".join(headings)


def process_file(skill_md: Path) -> tuple[int, list[str]]:
    """Return (#links_completed, change-log lines)."""
    text = skill_md.read_text(encoding="utf-8")
    log: list[str] = []
    completed = 0
    changed = True
    # Iterate to a fixpoint because each insertion shifts line numbers.
    safety = 0
    while changed:
        changed = False
        safety += 1
        if safety > 500:
            raise RuntimeError(f"insertion loop did not converge in {skill_md}")
        lines = text.split("\n")
        fenced = build_fence_line_set(lines)

        for m in MD_LINK_RE.finditer(text):
            target = m.group(2).strip()
            if target.startswith(("http://", "https://", "mailto:", "#", "tel:", "data:", "//")):
                continue
            no_anchor = target.split("#", 1)[0].split("?", 1)[0]
            if not no_anchor.lower().endswith(".md"):
                continue
            ref = resolve(skill_md, no_anchor)
            if ref is None or is_toc_exempt(ref):
                continue
            try:
                headings = extract_toc_headings(ref.read_text(encoding="utf-8"))
            except Exception:
                continue
            if not headings:
                continue

            link_start = m.start()
            link_line = text[:link_start].count("\n")
            if link_line in fenced:
                continue

            win_start = max(0, link_line)
            win_end = min(len(lines), link_line + WINDOW)
            nearby = "\n".join(lines[win_start:win_end])
            nearby_lower = nearby.lower()
            nearby_nbt = nearby_lower.replace("`", "")

            def matches(h: str) -> bool:
                hl = h.lower()
                return hl in nearby_lower or hl.replace("`", "") in nearby_nbt

            if all(matches(h) for h in headings):
                continue  # already complete

            # Need to (re)write the embed for THIS link. Remove any stale embed
            # blockquote(s) for THIS target immediately following the link line,
            # then insert the complete one.
            base = ref.name
            insert_at = link_line + 1
            # Drop contiguous stale embed lines that reference this base right
            # after the link (lines like "> [base] ..." or "  > [base] ...").
            del_from = insert_at
            del_to = insert_at
            j = insert_at
            stale_pat = re.compile(r"^\s*>\s*\[" + re.escape(base) + r"\]")
            while j < len(lines) and stale_pat.match(lines[j]):
                del_to = j + 1
                j += 1
            new_embed = embed_line_for(base, headings)
            new_lines = lines[:del_from] + [new_embed] + lines[del_to:]
            text = "\n".join(new_lines)
            completed += 1
            n_before = sum(1 for h in headings if matches(h))
            log.append(f"    [{base}] embed completed ({n_before}/{len(headings)} -> {len(headings)}/{len(headings)}) after line {link_line+1}")
            changed = True
            break  # re-scan from scratch with updated line numbers

    if completed:
        skill_md.write_text(text, encoding="utf-8")
    return completed, log


def main() -> int:
    total = 0
    files = 0
    for skill_md in sorted(PLUGIN_ROOT.glob("skills/*/SKILL.md")):
        n, log = process_file(skill_md)
        if n:
            files += 1
            total += n
            print(f"[EMBED] {skill_md.relative_to(PLUGIN_ROOT)}  ({n} link(s))")
            for line in log:
                print(line)
    print()
    print(f"=== SUMMARY: {total} embed(s) completed across {files} SKILL.md file(s) ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
