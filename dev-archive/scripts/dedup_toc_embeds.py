#!/usr/bin/env python3
"""Remove REDUNDANT TOC-embed blockquote lines from over-cap SKILL.md files,
keeping enough copies that CPV's validate_toc_embedding still passes (every
link's full heading set present within its 100-line window) while recovering
tokens lost to identical embeds repeated many times.

CPV semantics this mirrors (per cpv_validation_common.validate_toc_embedding):
  for each markdown link L -> ref.md (TOC non-empty, not exempt, not fenced),
  EVERY heading of ref.md must appear (case-insensitive substring, backticks
  ignored) somewhere in lines[L_line : L_line+100].

The embed blockquote `> [ref.md] H1 · H2 · …` is what supplies those headings.
When two+ links to the SAME ref.md sit close together, one embed can satisfy
all of them. This script greedily drops embed lines that are not needed, then
RE-VERIFIES the file still passes for every link before writing.

Operates ONLY on the explicit --files list (the over-cap SKILL.md set), so it
never touches a file that is already under the cap. Refuses to write a file if
removing a line would leave ANY link short (fails closed → no change).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
CPV_SCRIPTS = "~/.claude/plugins/cache/emasoft-plugins/claude-plugins-validation/2.126.8/scripts"
sys.path.insert(0, CPV_SCRIPTS)
from cpv_token_estimate import estimate_tokens  # noqa: E402
from cpv_validation_common import extract_toc_headings, parse_frontmatter  # noqa: E402

_TOC_EXEMPT_NAMES = {"SKILL.md", "CLAUDE.md", "README.md", "AGENTS.md"}
_TOC_EXEMPT_DIRS = {"agents", "commands", "rules"}
MD_LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
EMBED_RE = re.compile(r"^\s*>\s*\[([^\]]+\.md)\]")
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


def link_requirements(skill_md: Path, text: str):
    """Return list of (link_line, headings[]) for every embed-checked link."""
    lines = text.split("\n")
    fenced = build_fence_line_set(lines)
    reqs = []
    toc_cache: dict[str, list[str]] = {}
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
        key = str(ref.resolve())
        if key not in toc_cache:
            try:
                toc_cache[key] = extract_toc_headings(ref.read_text(encoding="utf-8"))
            except Exception:
                toc_cache[key] = []
        headings = toc_cache[key]
        if not headings:
            continue
        link_line = text[: m.start()].count("\n")
        if link_line in fenced:
            continue
        reqs.append((link_line, headings))
    return reqs


def all_satisfied(lines: list[str], reqs) -> bool:
    for link_line, headings in reqs:
        win = "\n".join(lines[link_line : min(len(lines), link_line + WINDOW)])
        wl = win.lower()
        wn = wl.replace("`", "")
        for h in headings:
            hl = h.lower()
            if hl not in wl and hl.replace("`", "") not in wn:
                return False
    return True


def body_tokens(text: str) -> int:
    _, b, _ = parse_frontmatter(text)
    return estimate_tokens(b).tokens


def dedup_file(skill_md: Path, target_tokens: int = 4900) -> tuple[int, int, int]:
    """Greedily drop redundant embed lines until under target_tokens (or no
    more can be safely removed). Returns (start_tk, end_tk, removed)."""
    text = skill_md.read_text(encoding="utf-8")
    start_tk = body_tokens(text)
    removed = 0

    while body_tokens(text) > target_tokens:
        lines = text.split("\n")
        reqs = link_requirements(skill_md, text)
        # candidate embed line indices (longest first → biggest token win)
        cand = [i for i, ln in enumerate(lines) if EMBED_RE.match(ln)]
        cand.sort(key=lambda i: len(lines[i]), reverse=True)
        dropped_one = False
        for i in cand:
            trial = lines[:i] + lines[i + 1 :]
            if all_satisfied(trial, link_requirements(skill_md, "\n".join(trial))):
                text = "\n".join(trial)
                removed += 1
                dropped_one = True
                break
        if not dropped_one:
            break  # nothing else safe to remove

    end_tk = body_tokens(text)
    if removed:
        skill_md.write_text(text, encoding="utf-8")
    return start_tk, end_tk, removed


def main(argv: list[str]) -> int:
    if not argv:
        print("usage: dedup_toc_embeds.py <skill-name> [<skill-name> ...]", file=sys.stderr)
        return 1
    for name in argv:
        skill_md = PLUGIN_ROOT / "skills" / name / "SKILL.md"
        if not skill_md.is_file():
            print(f"  SKIP (not found): {name}", file=sys.stderr)
            continue
        s, e, r = dedup_file(skill_md)
        flag = "OK" if e < 5000 else "*** STILL OVER ***"
        print(f"[{name}] body {s} -> {e} tokens, removed {r} redundant embed line(s)  {flag}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
