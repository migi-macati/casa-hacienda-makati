"""GitHub Pages project-path handling for live QA. Local fixtures keep root-relative paths."""
import os
import re
from urllib.parse import urlsplit

SITE = os.environ.get("CHM_PUBLIC_URL", "https://migi-macati.github.io/casa-hacienda-makati").rstrip("/")
BASE = urlsplit(SITE).path

def relative_path(value):
    if not isinstance(value, str) or not value.startswith(BASE + "/") or value.startswith("//"):
        raise AssertionError("Expected published project path: " + str(value))
    return value[len(BASE):]

def local_href(value):
    if isinstance(value, str) and value.startswith("/") and not value.startswith("//"):
        return relative_path(value)
    return value

def normalize_index(rows):
    return [dict(row, url=relative_path(row["url"])) for row in rows]

def valid_optional_header(value):
    # Missing custom response headers are a documented Pages limitation, not a privacy pass.
    return value is None or bool(re.fullmatch(r"noindex\s*,\s*nofollow", value, re.I))
