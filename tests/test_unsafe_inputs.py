"""Inputs that could read local files or exhaust memory must be refused."""

from __future__ import annotations

import http.server
import importlib.util
import json
import os
import shutil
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


# A ">" or "[" inside a quoted identifier must not hide the subset.
IDENTIFIERS = ["", ' SYSTEM "a>b"', " SYSTEM 'a>b'", ' PUBLIC "x[>" "y>"']
PUBLIC_DOCTYPE = '<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">'
PLAIN_SVG = PUBLIC_DOCTYPE + '<svg xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="80" height="40"/></svg>'


@pytest.mark.parametrize("identifier", IDENTIFIERS)
def test_svg_parsers_refuse_internal_dtd(identifier: str, capsys: pytest.CaptureFixture[str]) -> None:
    """Both diagram parsers refuse an internal DTD subset instead of expanding it."""
    source = ENTITY_SVG.replace("DOCTYPE svg", "DOCTYPE svg" + identifier)
    with pytest.raises(ValueError, match="internal document type"):
        _load("amw-parse-svg-diagram").parse_svg(source)
    assert _load("amw-parse-html-diagram")._parse_svg_to_ir(source, None, None, "test") is None
    assert "internal document type" in capsys.readouterr().err


def test_svg_parsers_accept_plain_doctype() -> None:
    """Both diagram parsers still read an SVG with the usual public document type."""
    assert _load("amw-parse-svg-diagram").parse_svg(PLAIN_SVG)["nodes"]
    ir = _load("amw-parse-html-diagram")._parse_svg_to_ir(PLAIN_SVG, None, None, "test")
    assert ir is not None and ir["nodes"]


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
    """Serves a page, a redirect to it, redirects to a file and to ftp, and 404."""

    def do_GET(self) -> None:
        target = {"/moved": "/page", "/local": "file:///etc/hosts", "/ftp": "ftp://127.0.0.1/a"}.get(self.path)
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
        for name in ("/missing", "/local", "/ftp"):
            # urllib follows a redirect to ftp: by default, so "/ftp" shows what the opener adds.
            with pytest.raises(urllib.error.URLError):
                open_http(urllib.request.Request(base + name), timeout=5)
    finally:
        server.shutdown()
        server.server_close()


BASH = shutil.which("bash") or "/bin/bash"
# A quote, a backslash and a line break: each breaks out of the string in the generated
# script if the value is pasted in as is.
EVIL_URL = 'https://example.com/?q="); injected(); ("\\ \n end'


def _record_script(tmp_path: Path) -> tuple[dict[str, str], Path]:
    """Put a dev-browser on PATH that only saves the script it is told to run."""
    saved = tmp_path / "script.js"
    fake = tmp_path / "bin" / "dev-browser"
    fake.parent.mkdir()
    fake.write_text(f'#!/bin/sh\nfor last; do :; done\ncp "$last" "{saved}"\n', encoding="utf-8")
    fake.chmod(0o755)
    env = {**os.environ, "PATH": f"{fake.parent}{os.pathsep}{os.environ['PATH']}", "DB_OUT_DIR": str(tmp_path / "out")}
    return env, saved


@pytest.mark.parametrize("command", ["shot", "mobile", "dom", "open"])
def test_browser_wrapper_quotes_the_url(tmp_path: Path, command: str) -> None:
    """A quote in the URL stays inside the string of the generated script."""
    env, saved = _record_script(tmp_path)
    subprocess.run([BASH, str(BIN / "amw-dev-browser-wrapper.sh"), command, EVIL_URL], env=env, capture_output=True, timeout=60)
    assert f"page.goto({json.dumps(EVIL_URL)}, " in saved.read_text(encoding="utf-8")


def test_parity_script_quotes_the_url(tmp_path: Path) -> None:
    """The parity renderer quotes the URL in the same way."""
    env, saved = _record_script(tmp_path)
    fcvvdp = tmp_path / "bin" / "fcvvdp"
    fcvvdp.write_text("#!/bin/sh\n", encoding="utf-8")
    fcvvdp.chmod(0o755)
    subprocess.run(
        [BASH, str(BIN / "amw-verify-parity.sh"), "--id", "quoting", "--source", EVIL_URL, "--mine", EVIL_URL,
         "--viewports", "800x600", "--out", str(tmp_path / "report")],
        env=env, capture_output=True, timeout=60,
    )
    assert f"page.goto({json.dumps(EVIL_URL)}, " in saved.read_text(encoding="utf-8")


@pytest.mark.parametrize("url", ["file:///etc/hosts", "ftp://example.com/a", "/etc/hosts"])
def test_design_md_extractor_refuses_other_schemes(tmp_path: Path, url: str) -> None:
    """The extractor stops before curl or the browser sees a local or ftp address."""
    out = tmp_path / "DESIGN.md"
    result = subprocess.run(
        [BASH, str(BIN / "amw-design-md-from-url.sh"), url, "--mode", "curl", "-o", str(out)],
        capture_output=True, text=True, timeout=60,
    )
    assert result.returncode == 2
    assert "only http(s)" in result.stderr
    assert not out.exists()


def test_layout_tool_quotes_the_url(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The layout tool puts the URL into its script as one quoted string."""
    env, saved = _record_script(tmp_path)
    monkeypatch.setenv("PATH", env["PATH"])
    _load("amw-page-to-ascii-layout").capture_geometry_browser(EVIL_URL, headless=True, timeout_s=10)
    assert f"page.goto({json.dumps(EVIL_URL)}, " in saved.read_text(encoding="utf-8")


def test_design_md_extractor_quotes_the_selector(tmp_path: Path) -> None:
    """A quote in --wait-for-selector stays inside the string of the expression."""
    saved = tmp_path / "args.txt"
    fake = tmp_path / "bin" / "dev-browser"
    fake.parent.mkdir()
    fake.write_text(f'#!/bin/sh\n[ "$1" = --help ] && echo eval && exit\nprintf "%s\\n" "$@" > "{saved}"\n', encoding="utf-8")
    fake.chmod(0o755)
    selector = 'h1"); injected(); ("\\ \n end'
    subprocess.run(
        [BASH, str(BIN / "amw-design-md-from-url.sh"), "https://example.com", "--wait-for-selector", selector,
         "-o", str(tmp_path / "DESIGN.md")],
        env={**os.environ, "PATH": f"{fake.parent}{os.pathsep}{os.environ['PATH']}"}, capture_output=True, timeout=60,
    )
    assert f"page.waitForSelector({json.dumps(selector)}, " in saved.read_text(encoding="utf-8")
