"""List every source archive in SKILLS-TO-INTEGRATE so it can be downloaded again.

The archives are third-party work and are not republished here. GitHub stores the
commit id of a downloaded zip in the zip comment, which pins the exact version.

Usage: python3 build_manifest.py <SKILLS-TO-INTEGRATE folder> <output.tsv>
"""

import hashlib
import os
import re
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor

src, out = sys.argv[1], sys.argv[2]


def likely_repo(archive: zipfile.ZipFile, path: str) -> str:
    """Return owner/name when the root README links a repo named like the zip."""
    readmes = [n for n in archive.namelist() if re.fullmatch(r"(?:[^/]+/)?README\.md", n, re.I)]
    if not readmes:
        return ""
    base = re.sub(r"-(main|master|trunk)([- ]\d+)?$", "", os.path.basename(path)[:-4]).lower()
    text = archive.read(readmes[0]).decode("utf8", "ignore")
    for repo in re.findall(r"github\.com/([\w.-]+/[\w.-]+)", text):
        repo = repo.removesuffix(".git")
        if repo.split("/")[1].lower() == base:
            return repo
    return ""


def row(path: str) -> str:
    checksum = commit = repo = ""
    # Archives only: secret scanners report the checksum of a loose file under a
    # folder named "parsers" as an API key, and the pre-push hook then blocks.
    if path.endswith((".zip", ".tar.gz")):
        with open(path, "rb") as handle:
            checksum = hashlib.file_digest(handle, "sha256").hexdigest()
    if path.endswith(".zip"):
        try:
            with zipfile.ZipFile(path) as archive:
                commit = archive.comment.decode("ascii", "ignore")[:40]
                repo = likely_repo(archive, path)
        except zipfile.BadZipFile:
            commit = "unreadable"
    return "\t".join([os.path.relpath(path, src), str(os.path.getsize(path)), checksum, commit, repo])


# Symlinks are skipped: some extracted sources hold links whose target is missing.
paths = (os.path.join(d, f) for d, _, names in os.walk(src) for f in names if f != ".DS_Store")
files = sorted(p for p in paths if os.path.isfile(p) and not os.path.islink(p))
with ThreadPoolExecutor(4) as pool:
    rows = list(pool.map(row, files))
with open(out, "w", encoding="utf8") as handle:
    handle.write("path\tbytes\tsha256\tgithub_commit\tlikely_github_repo\n" + "\n".join(rows) + "\n")
print(len(rows), "files;", sum(bool(r.split("\t")[3]) for r in rows), "with commit;", sum(bool(r.split("\t")[4]) for r in rows), "with repo")
