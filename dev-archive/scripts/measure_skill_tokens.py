import sys, os, glob
sys.path.insert(0, "~/.claude/plugins/cache/emasoft-plugins/claude-plugins-validation/2.126.1/scripts")
from cpv_token_estimate import estimate_tokens
from cpv_validation_common import parse_frontmatter
rows=[]
for f in sorted(glob.glob("skills/*/SKILL.md")):
    c=open(f,encoding="utf-8",errors="replace").read()
    fm, body, _ = parse_frontmatter(c)
    tok=estimate_tokens(body).tokens
    lines=c.count("\n")+1
    rows.append((tok, lines, f.split('/')[1]))
rows.sort(reverse=True)
print(f"{'tokens':>7} {'lines':>6}  skill   (CAP=5000 tokens)")
for tok,lines,s in rows:
    flag = "  <-- OVER" if tok>5000 else ("  ~near" if tok>4300 else "")
    print(f"{tok:7d} {lines:6d}  {s}{flag}")
over=[r for r in rows if r[0]>5000]
print(f"\nOVER 5000: {len(over)} skills -> {[r[2] for r in over]}")
