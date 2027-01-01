"""Shared HTTP helper for the bin/ scripts."""

from __future__ import annotations

import urllib.request
from typing import Any


def open_http(request: urllib.request.Request, timeout: float) -> Any:
    """Open an http(s) request and refuse every other scheme.

    urllib.request.urlopen also opens file: and ftp: URLs, so a URL taken from user
    input could read a local file. This opener has no handler for those schemes, and
    that also covers redirects.
    """
    opener = urllib.request.OpenerDirector()
    for handler in (
        urllib.request.ProxyHandler,
        urllib.request.UnknownHandler,
        urllib.request.HTTPHandler,
        urllib.request.HTTPSHandler,
        urllib.request.HTTPDefaultErrorHandler,
        urllib.request.HTTPRedirectHandler,
        urllib.request.HTTPErrorProcessor,
    ):
        opener.add_handler(handler())
    return opener.open(request, timeout=timeout)
