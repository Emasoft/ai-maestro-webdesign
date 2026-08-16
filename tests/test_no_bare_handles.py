"""Regression guard: a bare `@name` outside a code span pages a real GitHub
account (see CLAUDE.md "GitHub writes" / ~/.claude/rules/github-mentions.md).
Fails if any *.md under skills/, commands/, agents/ contains a bare @handle
outside a fenced/inline code span that isn't a known-safe CSS at-rule,
decorator, npm-scoped-package reference, or version pin.
"""
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCAN_DIRS = ("skills", "commands", "agents")

# Known-safe bare-word categories that legitimately follow "@" in prose:
# CSS at-rules, Python/JS decorators, and a few package/concept names that
# appear without a trailing "/" in this repo's docs.
ALLOWLIST = {
    "media", "theme", "keyframes", "layer", "container", "apply", "supports",
    "import", "font-face", "page", "charset", "namespace", "property",
    "scope", "starting-style", "source", "reference", "utility", "variant",
    "custom-media", "custom-selector", "custom-variant", "tailwind",
    "config", "plugin",
    "staticmethod", "classmethod", "dataclass", "lru_cache", "cache",
    "patch", "fixture", "pytest", "override", "abstractmethod",
    "contextmanager", "wraps", "functools",
    "google", "fontsource", "mentions",
}

# "@" at a word boundary (not preceded by alnum/./-/_//) followed by a letter.
HANDLE_RE = re.compile(r"(?<![A-Za-z0-9._/-])@([A-Za-z][A-Za-z0-9_-]*)")
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


def _strip_code_spans(text: str) -> str:
    """Blank out fenced/inline code (mentions there are inert on GitHub),
    preserving line numbers so findings map back to real lines."""
    text = FENCE_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    return "\n".join(INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), ln)
                      for ln in text.split("\n"))


def test_no_bare_handles_in_markdown():
    """No *.md under skills/commands/agents contains a bare @handle that
    would page a real GitHub account if pasted outside a code span."""
    findings = []
    for scan_dir in SCAN_DIRS:
        for md_path in (REPO_ROOT / scan_dir).rglob("*.md"):
            raw = md_path.read_text(encoding="utf-8")
            clean = _strip_code_spans(raw)
            for lineno, line in enumerate(clean.split("\n"), start=1):
                for m in HANDLE_RE.finditer(line):
                    word = m.group(1)
                    if line[m.end():m.end() + 1] == "/":  # scoped pkg / pin
                        continue
                    if word.lower() in ALLOWLIST:
                        continue
                    rel = md_path.relative_to(REPO_ROOT)
                    findings.append(f"{rel}:{lineno}: @{word}")

    assert not findings, (
        "Bare @handle(s) found outside code spans — these page real GitHub "
        "accounts. Wrap in backticks or replace with <placeholder>:\n"
        + "\n".join(findings)
    )
