#!/usr/bin/env python3
"""Read-only analyzer mirroring CPV v2.126.1 validate_toc_embedding logic.

For every container (skills/*/SKILL.md + agents/*.md), reports per link/backtick
occurrence: line, ref path, toc size, embedded count — exactly as the validator
computes them. NO file modification.
"""
import re, sys, json
from pathlib import Path

ROOT = Path("~/Code/AI-MAESTRO-WEBDESIGN-AGENT")
SKIP_SKILLS = {"amw-ascii-diagrams-reference", "amw-diagram-svg", "amw-mermaid-render"}

TOC_SECTION_RE = re.compile(r"(?im)^##\s*(table\s+of\s+contents|contents|toc|index)\s*\n(.*?)(?=\n##\s|\Z)", re.DOTALL)
TOC_ENTRY_RE = re.compile(r"(?m)^[\s]*(?:[-*+]|\d+\.)\s+(?:\[([^\]]+)\]\([^)]*\)|(.+))")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:references/)?[^\s)]+\.md)\)")
BACKTICK_REF_RE = re.compile(r"(?<!`)`((?:[\w./-]+/)?[\w.-]+\.md)`(?!`)")
LIST_ITEM_RE = re.compile(r"\s*(?:[-*+]|\d+\.)\s")
NPM_RE = re.compile(r"^(@[a-z0-9][\w.-]*/[a-z0-9][\w.-]*(@[\w.-]+)?|[a-z0-9][\w.-]*@[\w.-]+|[a-z0-9][\w.-]*/\d+\.\d+)$", re.IGNORECASE)
TOC_EXEMPT_NAMES = {"SKILL.md", "CLAUDE.md", "plugins-reference.md", "skills-reference.md"}
TOC_EXEMPT_DIRS = {"agents", "commands", "rules"}
VENDOR_PARTS = {"external", "vendor", "node_modules", "third_party", "SKILLS-TO-INTEGRATE", "claude-design-principles"}

def extract_toc(content):
    m = TOC_SECTION_RE.search(content)
    if not m: return []
    out = []
    for em in TOC_ENTRY_RE.finditer(m.group(2)):
        t = (em.group(1) or em.group(2) or "").strip()
        if not t or t.startswith("---"): continue
        t = re.sub(r"^\d+[a-z]?\.\s*", "", t).strip()
        if t: out.append(t)
    return out

def fenced_lines(lines):
    inside, in_block = set(), False
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            in_block = not in_block; inside.add(i); continue
        if in_block: inside.add(i)
    return inside

def is_exempt(p: Path):
    if p.name in TOC_EXEMPT_NAMES: return True
    return any(part in TOC_EXEMPT_DIRS for part in p.parts)

def analyze(md_path: Path, base_dir: Path):
    content = md_path.read_text(encoding="utf-8")
    lines = content.split("\n")
    fenced = fenced_lines(lines)
    issues = []
    already = set()
    for m in MD_LINK_RE.finditer(content):
        tgt = m.group(2)
        rp = base_dir / tgt
        if not rp.is_file():
            rp = md_path.parent / tgt
            if not rp.is_file(): continue
        if rp.suffix.lower() != ".md": continue
        already.add(str(rp.resolve()))
        ln = content[:m.start()].count("\n")
        line_text = lines[ln] if ln < len(lines) else ""
        is_list = bool(LIST_ITEM_RE.match(line_text))
        try: rc = rp.read_text(encoding="utf-8")
        except Exception: continue
        toc = extract_toc(rc)
        if not toc:
            if is_list and not is_exempt(rp):
                issues.append({"kind":"notocsec","line":ln+1,"ref":str(rp.relative_to(ROOT)),"target":tgt})
            continue
        near = "\n".join(lines[ln:min(len(lines), ln+100)]).lower()
        near_nb = near.replace("`","")
        emb = sum(1 for h in toc if h.lower() in near or h.lower().replace("`","") in near_nb)
        if emb < len(toc):
            missing = [h for h in toc if not (h.lower() in near or h.lower().replace("`","") in near_nb)]
            issues.append({"kind":"embed","line":ln+1,"ref":str(rp.relative_to(ROOT)),"target":tgt,
                           "emb":emb,"total":len(toc),"missing":missing,"list":is_list})
    for m in BACKTICK_REF_RE.finditer(content):
        bt = m.group(1)
        if NPM_RE.match(bt): continue
        ln = content[:m.start()].count("\n")
        if ln in fenced: continue
        rp = base_dir / bt
        if not rp.is_file():
            rp = md_path.parent / bt
            if not rp.is_file(): continue
        if any(part in VENDOR_PARTS for part in rp.resolve().parts): continue
        if rp.resolve() == md_path.resolve(): continue
        if rp.suffix.lower() != ".md": continue
        issues.append({"kind":"backtick","line":ln+1,"ref":str(rp.relative_to(ROOT)),"target":bt})
        if str(rp.resolve()) in already: continue
        try: rc = rp.read_text(encoding="utf-8")
        except Exception: continue
        toc = extract_toc(rc)
        already.add(str(rp.resolve()))
        if not toc: continue
        near = "\n".join(lines[ln:min(len(lines), ln+100)]).lower()
        near_nb = near.replace("`","")
        emb = sum(1 for h in toc if h.lower() in near or h.lower().replace("`","") in near_nb)
        if emb < len(toc):
            missing = [h for h in toc if not (h.lower() in near or h.lower().replace("`","") in near_nb)]
            issues.append({"kind":"bt-embed","line":ln+1,"ref":str(rp.relative_to(ROOT)),"target":bt,
                           "emb":emb,"total":len(toc),"missing":missing})
    return issues

def main():
    containers = []
    for sk in sorted((ROOT/"skills").iterdir()):
        if sk.name in SKIP_SKILLS or not sk.is_dir(): continue
        sm = sk/"SKILL.md"
        if sm.is_file(): containers.append((sm, sk))
    for ag in sorted((ROOT/"agents").glob("*.md")):
        containers.append((ag, ag.parent))
    total = 0
    result = {}
    for md, base in containers:
        iss = analyze(md, base)
        if iss:
            rel = str(md.relative_to(ROOT))
            result[rel] = iss
            total += len(iss)
    print(json.dumps(result, indent=1, ensure_ascii=False))
    print(f"\nTOTAL ISSUES: {total} across {len(result)} containers", file=sys.stderr)

if __name__ == "__main__":
    main()
