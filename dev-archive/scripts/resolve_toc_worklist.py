import os, re, json, sys
LOG = sys.argv[1]
ROOT = os.getcwd()
# Parse embed MINORs: basename, heading count M, owning SKILL.md
pat = re.compile(r"\[MINOR\] (?:Link|Reference) to '([^']+)'.*?has \d+/(\d+) TOC headings embedded.*?\((skills/[^)]+\.md)\)\s*$")
findings = []
with open(LOG, encoding="utf-8", errors="replace") as fh:
    for line in fh:
        m = pat.search(line.strip())
        if m:
            findings.append((m.group(1), int(m.group(2)), m.group(3)))

def resolve(skill_md, basename):
    """Find the markdown link to `basename` inside skill_md, resolve its href to an abs repo-relative path."""
    skdir = os.path.dirname(skill_md)
    try:
        txt = open(skill_md, encoding="utf-8", errors="replace").read()
    except FileNotFoundError:
        return None
    # find ](...basename) hrefs
    for mm in re.finditer(r"\]\(([^)]+?"+re.escape(basename)+r")\)", txt):
        href = mm.group(1).split('#')[0]
        if href.startswith(('http://','https://')):
            continue
        absp = os.path.normpath(os.path.join(skdir, href))
        return os.path.relpath(absp, ROOT)
    return None

resolved = {}   # abs_relpath -> {"M": maxM, "consumers": set, "basename": ...}
unresolved = []
for base, M, skill in findings:
    p = resolve(skill, base)
    if p is None:
        unresolved.append((base, skill)); continue
    e = resolved.setdefault(p, {"M": 0, "consumers": set(), "basename": base})
    e["M"] = max(e["M"], M)
    e["consumers"].add(skill)

# exists check
out = []
for p, e in sorted(resolved.items(), key=lambda kv: -kv[1]["M"]):
    out.append({"path": p, "headings": e["M"], "consumers": sorted(e["consumers"]),
                "shared": len(e["consumers"])>1, "exists": os.path.isfile(p)})

print("UNIQUE_REF_FILES:", len(out))
print("SHARED:", sum(1 for o in out if o["shared"]), " PRIVATE:", sum(1 for o in out if not o["shared"]))
print("UNRESOLVED:", len(unresolved))
miss = [o for o in out if not o["exists"]]
print("MISSING_ON_DISK:", len(miss))
for o in miss: print("  MISSING:", o["path"], o["consumers"])
print("=== over-granular (headings >= 9), the prime shrink targets ===")
for o in out:
    if o["headings"] >= 9:
        print(f"  {o['headings']:2d}  {'SHARED' if o['shared'] else 'priv'}  {o['path']}")
json.dump({"files": out, "unresolved": unresolved},
          open("scripts_dev/toc_worklist.json","w"), indent=1, default=list)
print("\nwrote scripts_dev/toc_worklist.json")
