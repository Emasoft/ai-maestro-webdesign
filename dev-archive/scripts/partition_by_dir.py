import json, os, re
d = json.load(open("scripts_dev/toc_worklist.json"))
files = {o["path"]: o for o in d["files"]}
# Add the 6 unresolved amw-design-principles self-refs (root-level files)
for base, skill in d["unresolved"]:
    p = os.path.join("skills/amw-design-principles", base)
    if os.path.isfile(p):
        # count TOC-section entries (lines like '- [..](#..)') as the heading proxy; fall back to ## count
        txt = open(p, encoding="utf-8", errors="replace").read()
        toc_entries = len(re.findall(r'^\s*-\s*\[.+\]\(#', txt, re.M))
        files.setdefault(p, {"path": p, "headings": toc_entries or txt.count('\n## '),
                             "consumers": ["skills/amw-design-principles/SKILL.md"],
                             "shared": False, "exists": True})

def owning_dir(p):
    parts = p.split('/')
    return '/'.join(parts[:2]) if parts[0]=="skills" else parts[0]

byowner = {}
for p, o in files.items():
    byowner.setdefault(owning_dir(p), []).append(o)

print("=== Phase-1 shrink partition: owning skill-dir -> over-granular ref files (headings>=8) ===")
total_shrink = 0
for owner in sorted(byowner):
    over = [o for o in byowner[owner] if o["headings"] >= 8]
    if not over: continue
    total_shrink += len(over)
    print(f"\n{owner}  ({len(over)} files to shrink, {len(byowner[owner])} total refs):")
    for o in sorted(over, key=lambda x:-x["headings"]):
        print(f"    {o['headings']:2d}  {o['path']}")
print(f"\nTOTAL files to shrink (>=8 headings): {total_shrink}")
print(f"TOTAL owning dirs with shrink work: {sum(1 for ow in byowner if any(o['headings']>=8 for o in byowner[ow]))}")
# also dump compact (<8) for reference — those are embed-as-is
json.dump({owner:[o['path'] for o in lst] for owner,lst in byowner.items()},
          open("scripts_dev/toc_partition.json","w"), indent=1)
print("wrote scripts_dev/toc_partition.json")
