"""Shared HTTP helper for the bin/ scripts."""

from __future__ import annotations

import urllib.error
import urllib.request
from typing import Any


def _require_http(url: str) -> None:
    if not url.lower().startswith(("http://", "https://")):
        raise urllib.error.URLError(f"only http(s) URLs are opened, got: {url}")


class _HttpRedirects(urllib.request.HTTPRedirectHandler):
    """Follow redirects to http(s) only. The base class also follows ftp: ones."""

    def redirect_request(self, req: Any, fp: Any, code: int, msg: str, headers: Any, newurl: str) -> Any:
        _require_http(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def open_http(request: urllib.request.Request, timeout: float) -> Any:
    """Open an http(s) request and refuse every other scheme, redirects included.

    urllib.request.urlopen also opens file: and ftp: URLs, so a URL taken from user
    input could read a local file.
    """
    _require_http(request.full_url)
    return urllib.request.build_opener(_HttpRedirects).open(request, timeout=timeout)
