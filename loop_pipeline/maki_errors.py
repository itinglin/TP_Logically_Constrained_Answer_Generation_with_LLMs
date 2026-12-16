"""Detect MAKI API, HTTP, timeout, and connection errors so experiments can skip a failing model cleanly."""

import re

# Matches OpenAI/httpx/httpcore transport exceptions and MAKI gateway errors (e.g. HTTP 504 queue_timeout).
_MAKI_ERROR_RE = re.compile(
    r"(?:"
    r"\bopenai\.[A-Za-z0-9_]*Error\b"
    r"|\bhttpx\.[A-Za-z0-9_]*(?:Error|Timeout|Exception)\b"
    r"|\bhttpcore\.[A-Za-z0-9_]*(?:Error|Timeout|Exception)\b"
    r"|\b(?:TimeoutError|ConnectionError|ConnectionResetError|ConnectionRefusedError|ConnectionAbortedError|BrokenPipeError)\b"
    r"|\bError code:\s*[45]\d\d\b"
    r"|\bqueue_timeout\b"
    r"|Timed out waiting for capacity"
    r"|Gateway Time-?out|Bad Gateway|Service Unavailable"
    r")",
    re.IGNORECASE,
)


def is_maki_error(exc):
    """Return True if exc (or a chained cause/context) is a MAKI API, HTTP, timeout, or connection error.

    Local bugs (ValueError, KeyError, RuntimeError, ...) and missing MAKI_API_KEY (SystemExit) return False.
    """
    seen = set()
    cur = exc
    while cur is not None and id(cur) not in seen:
        seen.add(id(cur))
        if isinstance(cur, (TimeoutError, ConnectionError)):
            return True
        mod = (getattr(type(cur), "__module__", "") or "").split(".")[0]
        if mod in ("openai", "httpx", "httpcore") and isinstance(cur, Exception):
            return True
        if isinstance(cur, Exception) and _MAKI_ERROR_RE.search(f"{type(cur).__module__}.{type(cur).__name__}: {cur}"):
            return True
        cur = cur.__cause__ or cur.__context__
    return False


def format_maki_error(exc):
    """Short one-line description of a MAKI/connection error for logs, JSON records, and summaries."""
    text = " ".join(str(exc).split())
    return f"{type(exc).__name__}: {text}" if text else type(exc).__name__
