"""Refresh deployed byte evidence against the recorded local build and live manifest."""
import argparse
import csv
import hashlib
import json
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import urlopen

SITE = "https://migi-macati.github.io/casa-hacienda-makati"
ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "ops/local-migration-matrix.csv"


def fetch(route, expected_type):
    with urlopen(SITE + route, timeout=45) as response:
        if response.geturl() != SITE + route or response.status != 200:
            raise ValueError("Unexpected response for " + route)
        media_type = response.headers.get_content_type()
        if media_type != expected_type:
            raise ValueError(f"Expected {expected_type} at {route}, received {media_type}")
        return response.read(), media_type, response.headers


class RobotsDirectives(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "meta" and (attributes.get("name") or "").lower() == "robots":
            self.values.append(attributes.get("content") or "(empty)")


class MediaReferences(HTMLParser):
    """Record explicit HTML references on each verified published page."""

    def __init__(self, route, uses):
        super().__init__()
        self.route = route
        self.uses = uses

    def handle_starttag(self, tag, attrs):
        for attr, value in attrs:
            if not value:
                continue
            if attr not in {"src", "href", "data"}:
                if "/media/" in value:
                    raise ValueError(f"Unclassified media reference in {tag}[{attr}] on {self.route}")
                continue
            url = urlsplit(urljoin(SITE + self.route, value))
            site = urlsplit(SITE)
            if url.netloc != site.netloc or not url.path.startswith(site.path + "/media/"):
                continue
            path = unquote(url.path.removeprefix(site.path))
            if path not in self.uses:
                raise ValueError(f"Unknown media path {path} on {self.route}")
            self.uses[path].add((self.route, f"{tag}[{attr}]"))


def record_media_uses(rows, built_public, homepage):
    assets = [row for row in rows if row["kind"] == "media"]
    uses = {row["public_path"]: set() for row in assets}
    pages = {"/": homepage}
    for row in rows:
        if row["kind"] != "media":
            route = row["public_path"]
            pages[route] = (built_public / route.lstrip("/") / "index.html").read_bytes()
    for route, body in pages.items():
        parser = MediaReferences(route, uses)
        parser.feed(body.decode("utf-8"))
        parser.close()

    identical = defaultdict(list)
    for asset in assets:
        identical[asset["locked_source_git_blob_or_sha256"]].append(asset["public_path"])
    for asset in assets:
        path = asset["public_path"]
        refs = sorted(uses[path])
        routes = sorted({route for route, _ in refs})
        asset["pages_html_referring_routes"] = " | ".join(routes)
        asset["pages_html_reference_attributes"] = " | ".join(sorted({attr for _, attr in refs}))
        asset["pages_html_referring_route_count"] = len(routes)
        asset["other_paths_with_identical_source_bytes"] = " | ".join(
            sorted(other for other in identical[asset["locked_source_git_blob_or_sha256"]] if other != path)
        )


def verify_release(public):
    # Document and media bytes have already been checked by the matrix. Check
    # the files they rely on, including both ways Pages serves the 404 template.
    files = ["404.html", "robots.txt", "sitemap.xml", "search-index.json",
             "search-provenance.json", "media-integrity.json"]
    assets = [path for path in (public / "assets").rglob("*") if path.is_file()]
    files.extend(path.relative_to(public).as_posix() for path in sorted(assets))
    for name in files:
        url = SITE + "/" + name
        with urlopen(url, timeout=45) as response:
            if response.status != 200 or response.geturl() != url:
                raise ValueError("Unexpected release-file response: " + url)
            if response.read() != (public / name).read_bytes():
                raise ValueError("Live file differs from deployed artifact: " + name)

    missing = SITE + "/__chm_qa_unpublished_route_20261028__/"
    try:
        with urlopen(missing, timeout=45):
            raise ValueError("Unknown route returned success: " + missing)
    except HTTPError as error:
        with error:
            if error.code != 404 or error.geturl() != missing:
                raise ValueError("Unexpected missing-route response: " + missing) from error
            if error.read() != (public / "404.html").read_bytes():
                raise ValueError("Unknown route returned a different 404 template")
    print(f"{len(files)} supporting files and the HTTP 404 body match the deployment artifact.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("built_public", type=Path, help="Pages-prepared output from the deployed main revision")
    parser.add_argument("main_sha", help="SHA used for the independently rebuilt output")
    parser.add_argument("--verify-release", action="store_true",
                        help="Also compare the release sitemap, search files, assets and HTTP 404 template")
    args = parser.parse_args()
    with MATRIX.open() as source:
        rows = list(csv.DictReader(source))
    integrity, _, _ = fetch("/media-integrity.json", "application/json")
    inventory = json.loads(integrity)["assets"]
    manifest = {item["path"]: item for item in inventory}
    if len(rows) != 97 or len(manifest) != 82 or len({r["public_path"] for r in rows}) != 97:
        raise ValueError("Unexpected inventory")

    def verify(row):
        path = row["public_path"]
        types = {".webp": "image/webp", ".gif": "image/gif", ".pdf": "application/pdf"}
        expected_type = types[Path(path).suffix] if row["kind"] == "media" else "text/html"
        data, row["pages_content_type"], headers = fetch(path, expected_type)
        for name in ("X-Robots-Tag", "X-Content-Type-Options", "Referrer-Policy", "X-Frame-Options"):
            column = "pages_header_" + name.lower().replace("-", "_")
            row[column] = " | ".join(headers.get_all(name) or ["(absent)"])
        row["pages_html_robots"] = "(non-HTML)"
        if expected_type == "text/html":
            directives = RobotsDirectives()
            directives.feed(data.decode("utf-8"))
            directives.close()
            row["pages_html_robots"] = " | ".join(directives.values) or "(absent)"
        sha = hashlib.sha256(data).hexdigest()
        row.update(pages_url=SITE + path, pages_sha256=sha, pages_bytes=len(data))
        if row["kind"] == "media":
            asset = manifest["/casa-hacienda-makati" + path]
            if (asset["sha256"], asset["bytes"]) != (sha, len(data)):
                raise ValueError("Deployed manifest mismatch for " + path)
        row["production_parity"] = ("checkpoint-bytes-match" if sha == row["local_generated_sha256"]
                                    else "checkpoint-bytes-differ")
        built = args.built_public / path.lstrip("/")
        if row["kind"] != "media":
            built = built / "index.html"
        row["rebuilt_main_sha"] = args.main_sha
        row["rebuilt_pages_sha256"] = hashlib.sha256(built.read_bytes()).hexdigest()
        if row["rebuilt_pages_sha256"] != sha:
            raise ValueError("Rebuilt main differs from Pages: " + path)
        return row

    with ThreadPoolExecutor(max_workers=5) as pool:
        verified = list(pool.map(verify, rows))
    homepage, _, _ = fetch("/", "text/html")
    if homepage != (args.built_public / "index.html").read_bytes():
        raise ValueError("Rebuilt homepage differs from Pages")
    if args.verify_release:
        verify_release(args.built_public)
    record_media_uses(verified, args.built_public, homepage)
    fields = dict.fromkeys(field for row in verified for field in row)
    with MATRIX.with_suffix(".tmp").open("w") as output:
        writer = csv.DictWriter(output, fieldnames=list(fields), lineterminator="\n")
        writer.writeheader()
        writer.writerows(verified)
    MATRIX.with_suffix(".tmp").replace(MATRIX)
    print(f"Homepage and {len(verified)} matrix items match {args.main_sha}.")


if __name__ == "__main__":
    main()
