"""Compare the public WordPress titles, publication dates and canonical links to Pages.

Requires lxml. Run verify-pages-matrix.py first if the deployed document bytes change.
Only the 15 published paths in the search inventory can be requested.
"""
import csv
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from urllib.request import urlopen

from lxml import html

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "ops/local-migration-matrix.csv"
ORIGINAL = "https://casahaciendamakati.wordpress.com"
PAGES = "https://migi-macati.github.io/casa-hacienda-makati"


def document(url, expected_hash=None):
    with urlopen(url, timeout=40) as response:
        if response.status != 200 or response.geturl() != url:
            raise ValueError("Unexpected response for " + url)
        body = response.read()
    if expected_hash and hashlib.sha256(body).hexdigest() != expected_hash:
        raise ValueError("Refresh the deployed matrix before comparing " + url)
    doc = html.fromstring(body, parser=html.HTMLParser(encoding="utf-8"))
    if doc.xpath('//link[@rel="canonical"]/@href') != [url]:
        raise ValueError("Canonical mismatch on " + url)
    return doc


def compare(row):
    path = row["public_path"]
    source = ORIGINAL + path
    original = document(source)
    deployed = document(PAGES + path, row["pages_sha256"])
    heading, = original.find_class("wp-block-post-title")
    title = " ".join(heading.text_content().split())
    live_heading, = deployed.xpath("//header/h1")
    if title != " ".join(live_heading.text_content().split()):
        raise ValueError("Title mismatch on " + path)
    if source not in deployed.xpath("//a[@href]/@href"):
        raise ValueError("Missing link to original on " + path)
    row["matched_public_title"] = title
    row["matched_original_and_pages_canonicals"] = "yes"
    if row["kind"] == "article":
        timestamp, = original.xpath("//time/@datetime")
        day = datetime.fromisoformat(timestamp).date().isoformat()
        if deployed.xpath('//header/p[@class="date"]/text()') != ["Originally published " + day]:
            raise ValueError("Publication date mismatch on " + path)
        row["matched_original_publication_day"] = day


def main():
    with MATRIX.open() as source:
        rows = list(csv.DictReader(source))
    docs = [row for row in rows if row["kind"] != "media"]
    inventory = json.loads((ROOT / "ops/published-search-sources.json").read_text())
    expected = {
        ("/" + item["file"].removesuffix("index.html"), item["type"])
        for item in inventory["documents"]
    }
    if len(docs) != 15 or {(row["public_path"], row["kind"]) for row in docs} != expected:
        raise ValueError("Published scope differs from search inventory")
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(compare, docs))
    temporary = MATRIX.with_suffix(".identities.tmp")
    with temporary.open("w") as output:
        fields = dict.fromkeys(field for row in rows for field in row)
        writer = csv.DictWriter(output, fieldnames=list(fields), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(MATRIX)


if __name__ == "__main__":
    main()
