import json, os
d = json.load(open("scripts_dev/toc_worklist.json"))
files = {o["path"]: o for o in d["files"]}
for base, skill in d["unresolved"]:
    p = os.path.join("skills/amw-design-principles", base)
    if os.path.isfile(p) and p not in files:
        import re
        txt = open(p, encoding="utf-8", errors="replace").read()
        toc = len(re.findall(r'^\s*-\s*\[.+\]\(#', txt, re.M))
        files[p] = {"path": p, "headings": toc or txt.count('\n## ')}

def owner(p):
    parts = p.split('/'); return '/'.join(parts[:2]) if parts[0]=="skills" else parts[0]

shrink = {}
for p,o in files.items():
    if o["headings"] >= 8:
        shrink.setdefault(owner(p), []).append({"path": p, "h": o["headings"]})

shrink_groups = [{"dir": k, "files": sorted(v, key=lambda x:-x["h"])} for k,v in sorted(shrink.items())]

embed_skills = [
 "skills/amw-design-md/SKILL.md","skills/amw-design-principles/SKILL.md",
 "skills/amw-ux-evaluator/SKILL.md","skills/amw-infographics/SKILL.md",
 "skills/amw-stitch-mcp-integration/SKILL.md","skills/amw-html-diagram/SKILL.md",
 "skills/amw-ui-ux-reasoning/SKILL.md","skills/amw-svg-diagram/SKILL.md",
 "skills/amw-diagram-editorial/SKILL.md","skills/amw-ui-sound-design/SKILL.md",
 "skills/amw-pretext/SKILL.md",
]
args = {"shrinkGroups": shrink_groups, "embedSkills": embed_skills}
open("scripts_dev/wf_args.json","w").write(json.dumps(args))
print("shrink dirs:", len(shrink_groups), " files:", sum(len(g['files']) for g in shrink_groups))
print("embed skills:", len(embed_skills))
print("args bytes:", os.path.getsize("scripts_dev/wf_args.json"))
print(json.dumps(args, indent=1)[:1400])
