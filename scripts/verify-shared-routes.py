"""Record one-hop redirect and destination-byte evidence for all public documents."""
import csv
import hashlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urljoin
from urllib.request import HTTPRedirectHandler, build_opener

MATRIX = Path(__file__).resolve().parents[1] / "ops/local-migration-matrix.csv"
PAGES = "https://migi-macati.github.io/casa-hacienda-makati"
ORIGINAL = "https://casahaciendamakati.wordpress.com"
QUERY = "?ref=archive"


class FirstResponse(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def check(row):
    if row["kind"] == "media":
        return
    route = row["public_path"]
    if row["pages_url"] != PAGES + route or row["original_url"] != ORIGINAL + route:
        raise ValueError("Unexpected document URL: " + route)
    target = row["pages_url"] + QUERY
    shared = row["pages_url"].rstrip("/") + QUERY
    opener = build_opener(FirstResponse)
    try:
        with opener.open(shared, timeout=40):
            raise ValueError("Missing canonical redirect: " + shared)
    except HTTPError as redirect:
        with redirect:
            location = urljoin(shared, redirect.headers.get("Location", ""))
            if redirect.code not in (301, 308) or location != target:
                raise ValueError(f"Unexpected redirect for {shared}: {redirect.code} {location}")
            row["shared_pages_redirect_status"] = redirect.code
            row["shared_pages_redirect_location"] = location
    with opener.open(target, timeout=40) as response:
        digest = hashlib.sha256(response.read()).hexdigest()
        if response.status != 200 or digest != row["pages_sha256"]:
            raise ValueError("Shared destination differs from verified Pages document: " + target)
        row["shared_pages_destination_sha256"] = digest
    with opener.open(row["original_url"], timeout=40) as response:
        if response.status != 200 or response.headers.get_content_type() != "text/html":
            raise ValueError("Original published document unavailable: " + route)
        row["original_permalink_direct_status"] = response.status


if __name__ == "__main__":
    with MATRIX.open() as source:
        rows = list(csv.DictReader(source))
    if len(rows) != 97 or sum(row["kind"] != "media" for row in rows) != 15:
        raise ValueError("Public inventory changed")
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(check, rows))
    fields = dict.fromkeys(key for row in rows for key in row)
    temporary = MATRIX.with_suffix(".shared.tmp")
    with temporary.open("w") as output:
        writer = csv.DictWriter(output, fieldnames=list(fields), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(MATRIX)
    print("15 permanent redirects preserved the query and destination bytes. 15 WordPress originals returned 200 directly.")
