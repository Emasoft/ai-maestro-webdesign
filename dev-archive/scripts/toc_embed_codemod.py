#!/usr/bin/env python3
"""TOC-embedding codemod — the inverse of CPV v2.126.1 validate_toc_embedding.

Mechanically derives the embed line for every markdown link to a TOC-bearing
.md file and inserts it immediately after the link line, in the house format:
    > [<filename>] <Title1> · <Title2> · ...
(verbatim TOC heading titles, `·`-joined). The validator's match is a fuzzy
case-insensitive backtick-stripped SUBSTRING test over the 100 lines after the
link, so this single line satisfies it for every heading.

Follows CPV's cpv_codemod.py safety contract:
  - dry-run default; --apply opt-in
  - per-file timestamped backup under .cpv-codemod-backup/<ts>/<rel>
  - prints a unified diff of every change for review
  - idempotent (skips links whose TOC is already fully embedded nearby)

Pure transform: identical embed regexes as the validator. NEVER deletes body.
"""
import argparse, difflib, re, shutil, sys
from datetime import datetime, timezone
from pathlib import Path

# Optional: the validator's own BPE tokenizer for the SKILL.md body-cap guard.
# When --token-cap is set we refuse to embed any line that would push a
# SKILL.md body over the cap (which would create a NEW size MAJOR — strictly
# worse than leaving the MINOR/NIT). The path is injected by the caller via
# sys.path so we import lazily.
try:
    from cpv_token_estimate import estimate_tokens  # type: ignore
except Exception:  # pragma: no cover - only when path not injected
    estimate_tokens = None


def _body_of(txt):
    """Mirror cpv parse_frontmatter: the content after the closing --- of a
    leading YAML frontmatter block (or the whole text when none)."""
    if txt.startswith("---"):
        parts = txt.split("\n")
        for i in range(1, len(parts)):
            if parts[i].strip() == "---":
                return "\n".join(parts[i + 1:])
    return txt

# --- regexes copied verbatim from cpv_validation_common.py (2.126.1) ---
_TOC_SECTION_RE = re.compile(
    r"(?im)^##\s*(table\s+of\s+contents|contents|toc|index)\s*\n(.*?)(?=\n##\s|\Z)",
    re.DOTALL,
)
_TOC_ENTRY_RE = re.compile(r"(?m)^[\s]*(?:[-*+]|\d+\.)\s+(?:\[([^\]]+)\]\([^)]*\)|(.+))")
_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:references/)?[^\s)]+\.md)\)")
# Backtick ref regex copied verbatim from the validator (single backticks only).
_BACKTICK_REF_RE = re.compile(r"(?<!`)`((?:[\w./-]+/)?[\w.-]+\.md)`(?!`)")
# npm-package shape — copied minimal equivalent of the validator's check.
_NPM_PACKAGE_RE = re.compile(r"^(?:@[\w.-]+/)?[\w.-]+@[\w.~^>=<*-]+$|^@[\w.-]+/[\w.-]+$")
_VENDORED_DIRS = ("external/", "vendor/", "vendored/", "third_party/",
                  "node_modules/", ".venv/", "dist/", "build/", "__pycache__/")


def _is_vendored(path_str):
    return any(seg in path_str for seg in _VENDORED_DIRS)


def _fenced_line_set(lines):
    inside = set(); in_fence = False; marker = ""
    for i, line in enumerate(lines):
        s = line.strip()
        for m in ("```", "~~~"):
            if s.startswith(m):
                if not in_fence:
                    in_fence = True; marker = m
                elif marker == m:
                    in_fence = False; marker = ""
                break
        if in_fence:
            inside.add(i)
    return inside


# A markdown link whose LABEL is a backtick-wrapped path:  [`path/x.md`](target)
# CPV still fires "uses backtick format" on the inner backtick even though the
# link is discoverable. The fix is to drop the backticks from the label (and
# normalise the label to the file stem, matching the house [stem](target) form).
_LABEL_BACKTICK_LINK_RE = re.compile(r"\[`([^`\]]+\.md)`\]\(([^)]+)\)")


def strip_label_backticks(md):
    """Rewrite [`path/x.md`](target) -> [x](target). Line-local, idempotent."""
    def _repl(m):
        label_path = m.group(1)
        target = m.group(2)
        stem = Path(label_path.lstrip("./")).stem or label_path
        return f"[{stem}]({target})"
    return _LABEL_BACKTICK_LINK_RE.sub(_repl, md)


def convert_backticks(md, md_path, base):
    """Convert bare backtick `.md` refs to markdown links, matching CPV's
    _apply_backtick_to_link semantics: skip fences/indented-code, npm shapes,
    vendored paths, absolute URLs, and self-references. Idempotent.

    CRITICAL: never touch a backtick that sits INSIDE an existing markdown
    link (e.g. the label of ``[`references/x.md`](references/x.md)``). The
    validator already discovers such links via _MD_LINK_RE, so converting the
    inner backtick would produce a malformed nested link. We compute the char
    spans of every existing markdown link per line and skip backticks within
    them.
    """
    lines = md.split("\n")
    fenced = _fenced_line_set(lines)
    out = []
    for idx, line in enumerate(lines):
        if idx in fenced:
            out.append(line); continue
        # indented code block (4 spaces, not a list)
        if line.startswith("    ") and not line.lstrip().startswith(("- ", "* ", "1.", "2.")):
            out.append(line); continue

        # Char spans occupied by existing markdown links on this line.
        link_spans = [(m.start(), m.end()) for m in _MD_LINK_RE.finditer(line)]

        def _repl(m):
            # Skip if this backtick ref falls inside an existing markdown link.
            for s, e in link_spans:
                if m.start() >= s and m.end() <= e:
                    return m.group(0)
            p = m.group(1).strip()
            if _NPM_PACKAGE_RE.match(p):
                return m.group(0)
            if p.startswith(("http://", "https://", "ftp://", "git@")):
                return m.group(0)
            if _is_vendored(p):
                return m.group(0)
            rp = base / p
            if not rp.is_file():
                rp = md_path.parent / p
            if not rp.is_file():
                return m.group(0)
            if rp.resolve() == md_path.resolve():
                return m.group(0)
            if rp.suffix.lower() != ".md":
                return m.group(0)
            label = Path(p.lstrip("./")).stem or p
            return f"[{label}]({p})"

        out.append(_BACKTICK_REF_RE.sub(_repl, line))
    return "\n".join(out)

def extract_toc_headings(md):
    m = _TOC_SECTION_RE.search(md)
    if not m:
        return []
    out = []
    for em in _TOC_ENTRY_RE.finditer(m.group(2)):
        t = (em.group(1) or em.group(2) or "").strip()
        if not t or t.startswith("---"):
            continue
        tc = re.sub(r"^\d+[a-z]?\.\s*", "", t).strip()
        if tc:
            out.append(tc)
    return out

def heading_present(headings, near_lower, near_nb):
    return all((h.lower() in near_lower) or (h.lower().replace("`", "") in near_nb) for h in headings)

def transform(md, md_path, base, token_cap=None, cap_margin=80, do_convert_backticks=False,
              do_strip_label_backticks=False):
    """Return new text with embed lines inserted after each deficient link.

    do_convert_backticks: when True, first convert bare backtick `.md` refs to
        markdown links (so they become discoverable AND get a TOC embed below).

    token_cap: when set AND the file is a SKILL.md, embeds are added in
        document order only while the resulting body stays <= (token_cap -
        cap_margin). This guarantees the codemod NEVER turns an under-cap
        SKILL.md into an over-cap one (which would create a new size MAJOR).
        Returns (new_text, skipped_count) so the caller can report partial
        embedding. When token_cap is None the second value is 0.
    """
    if do_strip_label_backticks:
        md = strip_label_backticks(md)
    if do_convert_backticks:
        md = convert_backticks(md, md_path, base)
    lines = md.split("\n")
    insertions = []  # (after_line_idx, embed_text)
    for lm in _MD_LINK_RE.finditer(md):
        target = lm.group(2)
        rp = base / target
        if not rp.is_file():
            rp = md_path.parent / target
        if not rp.is_file() or rp.suffix.lower() != ".md":
            continue
        th = extract_toc_headings(rp.read_text(encoding="utf-8"))
        if not th:
            continue
        ln = md[:lm.start()].count("\n")
        s = max(0, ln); e = min(len(lines), ln + 100)
        near = "\n".join(lines[s:e]).lower(); near_nb = near.replace("`", "")
        if heading_present(th, near, near_nb):
            continue  # already fully embedded — idempotent skip
        embed = f"> [{rp.name}] " + " · ".join(th)
        insertions.append((ln, embed))
    if not insertions:
        return (md, 0)

    is_skill = md_path.name == "SKILL.md"
    apply_cap = token_cap is not None and is_skill and estimate_tokens is not None
    budget = (token_cap - cap_margin) if apply_cap else None

    # Document order so the cap is consumed top-to-bottom deterministically.
    insertions.sort(key=lambda x: x[0])
    accepted = []
    skipped = 0
    if apply_cap:
        cur_tokens = estimate_tokens(_body_of(md)).tokens
        for after_idx, embed in insertions:
            # Each embed line adds its own tokens (+1 for the newline join).
            add = estimate_tokens(embed + "\n").tokens
            if cur_tokens + add > budget:
                skipped += 1
                continue
            accepted.append((after_idx, embed))
            cur_tokens += add
    else:
        accepted = insertions

    # Insert bottom-to-top so earlier indices stay valid.
    for after_idx, embed in sorted(accepted, key=lambda x: x[0], reverse=True):
        nxt = lines[after_idx + 1] if after_idx + 1 < len(lines) else ""
        if nxt.strip() == embed.strip():
            continue
        lines.insert(after_idx + 1, embed)
    return ("\n".join(lines), skipped)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plugin", required=True)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--only", help="substring filter on relative path")
    ap.add_argument("--skip-skills", default="amw-ascii-diagrams-reference,amw-diagram-svg,amw-mermaid-render")
    ap.add_argument("--exclude-skills", default="", help="comma list of skill dir names to skip (cap-crossing set)")
    ap.add_argument("--token-cap", type=int, default=None, help="SKILL.md body token cap; embeds stop before crossing it")
    ap.add_argument("--convert-backticks", action="store_true", help="convert bare backtick .md refs to markdown links first")
    ap.add_argument("--strip-label-backticks", action="store_true", help="rewrite [`x.md`](target) -> [x](target)")
    ap.add_argument("--show-diff", action="store_true", help="print unified diffs (verbose)")
    args = ap.parse_args()
    base = Path(args.plugin).resolve()
    skip = set(args.skip_skills.split(","))
    exclude = set(s for s in args.exclude_skills.split(",") if s)
    targets = sorted(base.glob("agents/*.md")) + sorted(base.glob("skills/*/SKILL.md")) + sorted(base.glob("commands/*.md"))
    ts = datetime.now(timezone.utc).astimezone().strftime("%Y%m%d_%H%M%S%z")
    backup_root = base / ".cpv-codemod-backup" / ts
    changed = 0; total_inserts = 0; total_skipped = 0
    for tf in targets:
        if any(s in str(tf) for s in skip):
            continue
        if tf.name == "SKILL.md" and tf.parent.name in exclude:
            continue
        if args.only and args.only not in str(tf.relative_to(base)):
            continue
        before = tf.read_text(encoding="utf-8")
        after, skipped = transform(before, tf, base, token_cap=args.token_cap,
                                   do_convert_backticks=args.convert_backticks,
                                   do_strip_label_backticks=args.strip_label_backticks)
        total_skipped += skipped
        if after == before:
            continue
        n_ins = after.count("\n") - before.count("\n")
        changed += 1; total_inserts += n_ins
        rel = tf.relative_to(base)
        note = f" (capped: {skipped} embed(s) deferred)" if skipped else ""
        print(f"  {rel}: +{n_ins} embed line(s){note}")
        if args.show_diff:
            diff = difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                        fromfile=f"a/{rel}", tofile=f"b/{rel}")
            sys.stdout.writelines(diff)
        if args.apply:
            bpath = backup_root / rel
            bpath.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(tf, bpath)
            tf.write_text(after, encoding="utf-8")
    mode = "APPLIED" if args.apply else "DRY-RUN"
    print(f"\n=== {mode}: {changed} files, +{total_inserts} embed lines, {total_skipped} cap-deferred. "
          + (f"Backup: {backup_root}" if args.apply else "Re-run with --apply to write.") )

if __name__ == "__main__":
    main()
