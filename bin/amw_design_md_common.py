#!/usr/bin/env python3
"""Shared helpers for the DESIGN.md toolchain in bin/.

The WCAG math, frontmatter split and URL-snapshot collectors below were
byte-identical copies in amw-design-md-contrast.py, amw-design-md-showcase.py,
amw-design-md-emit-companions.py and the inline python heredocs of
amw-design-md-from-url.sh. They live here so jscpd (CI copy-paste gate,
.jscpd.json threshold) stops counting them, and so a fix to the luminance
formula lands once.

Import contract: bin/ scripts are run as files (python3 bin/x.py) or loaded
via importlib from tests; both put this module's directory on sys.path before
importing (see the two-line shim at the top of each consumer). Deliberately
NOT centralized here: wcag_class (contrast says "AA-large only", showcase says
"AA-large" - different output contracts) and the _fallback_parse family (each
coerces scalars differently on purpose).
"""

from __future__ import annotations

import re
from collections import Counter

# ---------------------------------------------------------------------------
# Frontmatter split (shared by every DESIGN.md reader)
# ---------------------------------------------------------------------------


def split_frontmatter(content: str) -> str | None:
    """Return the YAML frontmatter text between the leading --- fences.

    None when the content does not start with --- or has no closing fence.
    """
    if not content.startswith("---"):
        return None
    lines = content.splitlines()
    end_idx = None
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None
    return "\n".join(lines[1:end_idx])


# ---------------------------------------------------------------------------
# WCAG-AA contrast (sRGB relative-luminance formula, WCAG 2.1)
# ---------------------------------------------------------------------------

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def hex_to_rgb(h: str) -> tuple[int, int, int] | None:
    if not isinstance(h, str):
        return None
    m = HEX_RE.match(h.strip())
    if not m:
        return None
    s = m.group(1)
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def relative_luminance(r: int, g: int, b: int) -> float:
    def chan(c: int) -> float:
        cs = c / 255.0
        return cs / 12.92 if cs <= 0.03928 else ((cs + 0.055) / 1.055) ** 2.4
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def contrast_ratio(hex_a: str, hex_b: str) -> float | None:
    rgb_a = hex_to_rgb(hex_a)
    rgb_b = hex_to_rgb(hex_b)
    if rgb_a is None or rgb_b is None:
        return None
    la = relative_luminance(*rgb_a)
    lb = relative_luminance(*rgb_b)
    lighter = max(la, lb)
    darker = min(la, lb)
    return (lighter + 0.05) / (darker + 0.05)


# ---------------------------------------------------------------------------
# URL-snapshot collectors (bin/amw-design-md-from-url.sh inline python)
# ---------------------------------------------------------------------------


def snapshot_hex_re(s):
    """Normalize a CSS color string to #rrggbb, or None."""
    if not s:
        return None
    s = s.strip()
    m = re.match(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$", s)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return "#" + h.lower()
    m = re.match(r"^rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", s)
    if m:
        r, g, b = (int(m.group(i)) for i in (1, 2, 3))
        return "#%02x%02x%02x" % (r, g, b)
    return None


def collect_colors(snapshot) -> "Counter[str]":
    colors: "Counter[str]" = Counter()
    for key in ("h1", "h2", "body", "button", "input", "link"):
        for s in snapshot.get(key, []) or []:
            if not s:
                continue
            for f in ("color", "backgroundColor"):
                h = snapshot_hex_re(s.get(f))
                if h:
                    colors[h] += 1
    for landmark_key in ("nav", "header", "footer"):
        s = snapshot.get(landmark_key)
        if s:
            for f in ("color", "backgroundColor"):
                h = snapshot_hex_re(s.get(f))
                if h:
                    colors[h] += 1
    # Also inspect cssVars for hex values.
    for v in (snapshot.get("cssVars") or {}).values():
        h = snapshot_hex_re(str(v))
        if h:
            colors[h] += 1
    return colors


def collect_fonts(snapshot) -> "Counter[str]":
    fonts: "Counter[str]" = Counter()
    for key in ("h1", "h2", "body", "button", "input", "link"):
        for s in snapshot.get(key, []) or []:
            if not s:
                continue
            ff = s.get("fontFamily", "")
            if ff:
                primary = ff.split(",")[0].strip().strip("\"'")
                if primary:
                    fonts[primary] += 1
    return fonts


def collect_radii(snapshot) -> "Counter[int]":
    radii: "Counter[int]" = Counter()
    for key in ("button", "input"):
        for s in snapshot.get(key, []) or []:
            if not s:
                continue
            br = s.get("borderRadius", "")
            if br:
                m = re.match(r"^(\d+(?:\.\d+)?)px", br.strip())
                if m:
                    radii[int(round(float(m.group(1))))] += 1
    return radii
