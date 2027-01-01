"""Inputs that could read local files or exhaust memory must be refused."""

from __future__ import annotations

import importlib.util
import sys
import urllib.error
import urllib.request
from pathlib import Path

import pytest

BIN = Path(__file__).resolve().parent.parent / "bin"
ENTITY_SVG = '<!DOCTYPE svg [<!ENTITY a "x">]><svg xmlns="http://www.w3.org/2000/svg"><text>&a;</text></svg>'


def _load(name: str):
    sys.path.insert(0, str(BIN))
    try:
        spec = importlib.util.spec_from_file_location(name.replace("-", "_"), BIN / f"{name}.py")
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.remove(str(BIN))


def test_open_http_refuses_file_urls(tmp_path: Path) -> None:
    """A file: URL is refused even though urllib.request.urlopen would read it."""
    target = tmp_path / "private.txt"
    target.write_text("private", encoding="utf-8")
    request = urllib.request.Request(target.as_uri())
    with urllib.request.urlopen(request, timeout=5) as response:  # nosec B310 - a temp file, to show the contrast
        assert response.read() == b"private"
    with pytest.raises(urllib.error.URLError):
        _load("amw_http").open_http(request, timeout=5)


def test_parse_svg_refuses_entity_declarations() -> None:
    """The SVG parser refuses entity declarations and still reads plain SVG."""
    module = _load("amw-parse-svg-diagram")
    with pytest.raises(ValueError, match="entity declarations"):
        module.parse_svg(ENTITY_SVG)
    plain = '<svg xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="80" height="40"/></svg>'
    assert module.parse_svg(plain)["nodes"]
