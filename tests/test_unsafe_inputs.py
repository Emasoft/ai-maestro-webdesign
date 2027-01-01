"""Inputs that could read local files or exhaust memory must be refused."""

from __future__ import annotations

import http.server
import importlib.util
import subprocess
import sys
import threading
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


def test_dom_to_ir_refuses_file_urls(tmp_path: Path) -> None:
    """The script refuses a file: URL before dev-browser or urllib can open it."""
    page = tmp_path / "private.html"
    page.write_text("<main>private</main>", encoding="utf-8")
    out = tmp_path / "out.json"
    result = subprocess.run(
        [sys.executable, str(BIN / "amw-dom-to-ir.py"), "--url", page.as_uri(), "--out", str(out)],
        capture_output=True, text=True, timeout=60,
    )
    assert result.returncode == 2, result.stdout + result.stderr
    assert "only http(s)" in result.stderr
    assert not out.exists()


class _Site(http.server.BaseHTTPRequestHandler):
    """Serves a page, a redirect to it, a redirect to a local file, and 404."""

    def do_GET(self) -> None:
        target = {"/moved": "/page", "/local": "file:///etc/hosts"}.get(self.path)
        self.send_response(302 if target else 200 if self.path == "/page" else 404)
        if target:
            self.send_header("Location", target)
        self.end_headers()
        if self.path == "/page":
            self.wfile.write(b"hello")

    def log_message(self, format: str, *args: object) -> None:
        """Keep the test output quiet."""


def test_open_http_follows_http_only() -> None:
    """Pages and http redirects work; an error status and a redirect to a file raise."""
    open_http = _load("amw_http").open_http
    server = http.server.HTTPServer(("127.0.0.1", 0), _Site)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    try:
        for name in ("/page", "/moved"):
            with open_http(urllib.request.Request(base + name), timeout=5) as response:
                assert response.read() == b"hello"
        for name in ("/missing", "/local"):
            with pytest.raises(urllib.error.HTTPError):
                open_http(urllib.request.Request(base + name), timeout=5)
    finally:
        server.shutdown()
        server.server_close()
