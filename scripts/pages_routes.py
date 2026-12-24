"""Translate a deployed project-path reference into an archive-relative route."""
BASE = "/casa-hacienda-makati"


def archive_path(path):
    if not path.startswith(BASE + "/") or path.startswith(BASE + "//"):
        raise ValueError("Path outside the GitHub Pages project: " + path)
    return path[len(BASE):]


def archive_index(rows):
    return [dict(row, url=archive_path(row["url"])) for row in rows]


def archive_link(href):
    return archive_path(href) if href.startswith("/") else href
