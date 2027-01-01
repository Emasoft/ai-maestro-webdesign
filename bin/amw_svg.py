"""Shared SVG parsing for the bin/ scripts."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET  # nosec B405 - parse_svg_xml refuses an internal DTD subset

# A document type with an internal subset ("[...]"). Quoted identifiers are skipped,
# because they may contain ">" and "[" themselves.
_INTERNAL_SUBSET = re.compile(r"""<!DOCTYPE(?:[^>\["']|"[^"]*"|'[^']*')*\[""", re.IGNORECASE)


def parse_svg_xml(text: str) -> ET.Element:
    """Parse SVG text. Raise ValueError for an internal document type subset.

    A subset can declare text macros that expand without limit or pull in other files.
    Diagrams never need one.
    """
    if _INTERNAL_SUBSET.search(text):
        raise ValueError("SVG with an internal document type subset is refused")
    return ET.fromstring(text)  # nosec B314 - internal DTD subset refused above
