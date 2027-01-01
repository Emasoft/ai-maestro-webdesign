#!/usr/bin/env python3
"""Scoped TOC inserter for CPV notocsec findings.

Inserts a `## Table of Contents` block (level-2 headings only, CPV-codemod
slugify) immediately after the H1 of each listed file. Mirrors
cpv_codemod.py::_apply_add_toc insertion mechanics (fence-aware), but is
SCOPED to an explicit file list and lists ## headings only — adding TOCs
plugin-wide would cascade embed obligations onto unflagged containers.

Default is dry-run (unified diff to stdout). --apply writes files.
"""
import difflib, re, sys
from pathlib import Path

ROOT = Path("~/Code/AI-MAESTRO-WEBDESIGN-AGENT")

FILES = [
 "skills/amw-ascii-creator/references/style-presets-and-banned-chars.md",
 "skills/amw-ascii-pixel-art/references/TECH-pipeline.md",
 "skills/amw-ascii-validator/references/lane-labels-and-sequence-notes.md",
 "skills/amw-design-battle/references/TECH-comparison.md",
 "skills/amw-design-grade/references/TECH-rubric.md",
 "skills/amw-design-md/references/TECH-extractor-component-detection.md",
 "skills/amw-design-md/references/TECH-extractor-fingerprinting.md",
 "skills/amw-design-md/references/TECH-extractor-icon-asset-export.md",
 "skills/amw-design-principles/references/TECH-ux-laws-quick-reference-table.md",
 "skills/amw-design-principles/references/downstream-executors.md",
 "skills/amw-design-principles/references/runtime-conventions.md",
 "skills/amw-design-principles/references/three-hard-rules.md",
 "skills/amw-design-principles/references/two-mode-summary.md",
 "skills/amw-design-remix/references/TECH-theme-swap.md",
 "skills/amw-design-system-presets/references/S-018-understated-elegance.md",
 "skills/amw-design-system-presets/references/S-034-liquid-glass.md",
 "skills/amw-design-system-presets/references/S-008-material-3.md",
 "skills/amw-design-system-presets/references/_harness-wiring.md",
 "skills/amw-design-system-presets/references/catalogue.md",
 "skills/amw-excalidraw-illustrations/references/CATALOG.md",
 "skills/amw-material-3/references/TECH-01-hct-palette.md",
 "skills/amw-material-3/references/TECH-02-state-layers.md",
 "skills/amw-material-3/references/TECH-03-tonal-elevation.md",
 "skills/amw-material-3/references/TECH-04-shape-and-type.md",
 "skills/amw-material-3/references/TECH-05-component-tokens.md",
 "skills/amw-mermaid-diagram/references/pipeline-detail.md",
 "skills/amw-mermaid-diagram/references/technique-catalog.md",
 "skills/amw-stitch-mcp-integration/references/TECH-stitch-design-language.md",
 "skills/amw-stitch-mcp-integration/references/TECH-stitch-fallback-strategy.md",
 "skills/amw-svg-creator/references/CATALOG.md",
 "skills/amw-text-visual-arch/references/examples.md",
 "skills/amw-text-visual-retro/references/examples.md",
 "skills/amw-text-visual-state/references/examples.md",
 "skills/amw-text-visual-workflows/references/examples.md",
 "skills/amw-tui-designer/references/TECH-crt-effects.md",
 "skills/amw-tui-designer/references/TECH-palettes.md",
 "skills/amw-design-drift-audit/references/audit-procedure.md",
 "skills/amw-design-drift-audit/references/ciede2000-implementation.md",
 "skills/amw-evangelion-design/references/TECH-pitfalls.md",
 "skills/amw-generative-backgrounds/references/TECH-shader-types.md",
 "skills/amw-liquid-glass/references/TECH-tuning.md",
 "skills/amw-mobile-design/references/TECH-platform-diff.md",
 "skills/amw-mobile-design/references/TECH-touch-targets.md",
 "skills/amw-skill-drift-audit/references/drift-procedure.md",
 "skills/amw-ui-sound-design/references/audio-file-references.md",
 "skills/amw-ui-sound-design/references/web-audio-safety.md",
]

H2_RE = re.compile(r"^##\s+(.+?)\s*$")
TOC_PRESENT_RE = re.compile(r"(?im)^##\s*(table\s+of\s+contents|contents|toc|index)\s*$")
CUSTOM_ANCHOR_RE = re.compile(r"\s*\{#([\w-]+)\}\s*$")

def slugify(text: str) -> str:  # cpv_codemod._slugify_heading verbatim
    s = text.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s.strip("-")

def build_and_insert(text: str, relname: str) -> str:
    lines = text.splitlines(keepends=True)
    if TOC_PRESENT_RE.search(text):
        print(f"  SKIP (already has TOC): {relname}", file=sys.stderr)
        return text
    headings = []
    in_fence = False
    for line in lines:
        s = line.lstrip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = H2_RE.match(line.rstrip("\n"))
        if m:
            title = m.group(1)
            am = CUSTOM_ANCHOR_RE.search(title)
            if am:
                anchor = am.group(1)
                title = CUSTOM_ANCHOR_RE.sub("", title).strip()
            else:
                anchor = slugify(title)
            headings.append((title, anchor))
    if not headings:
        print(f"  WARN no ## headings: {relname}", file=sys.stderr)
        return text
    toc = ["## Table of Contents", ""]
    toc += [f"- [{t}](#{a})" for t, a in headings]
    block = "\n".join(toc) + "\n\n"
    out = list(lines)
    insert_at = 0
    in_fence = False
    for i, line in enumerate(out):
        s = line.lstrip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("# ") and not line.startswith("## "):
            insert_at = i + 1
            if insert_at < len(out) and out[insert_at].strip() == "":
                insert_at += 1
            break
    out.insert(insert_at, block)
    return "".join(out)

def main():
    apply = "--apply" in sys.argv
    changed = 0
    for rel in FILES:
        p = ROOT / rel
        before = p.read_text(encoding="utf-8")
        after = build_and_insert(before, rel)
        if after == before:
            continue
        changed += 1
        if apply:
            p.write_text(after, encoding="utf-8")
            print(f"APPLIED {rel}")
        else:
            diff = difflib.unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                                        fromfile=f"a/{rel}", tofile=f"b/{rel}", n=2)
            sys.stdout.writelines(diff)
            print()
    print(f"\n{'applied' if apply else 'dry-run'}: {changed} file(s) changed", file=sys.stderr)

if __name__ == "__main__":
    main()
