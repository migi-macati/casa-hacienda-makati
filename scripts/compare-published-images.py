"""Compare the 15 published WordPress document bodies to the mobile Pages build.

Serve the independently rebuilt deployment at its project path and pass its URL.
Requires lxml and Playwright. Run verify-pages-matrix.py first for current live hashes.
The WordPress related-post carousel is navigation and is counted separately.
"""
import argparse
import csv
import hashlib
import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote, urlsplit
from urllib.request import urlopen

from lxml import html
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "ops/local-migration-matrix.csv"
PROJECT = "/casa-hacienda-makati"


def source_images(row):
    expected = "https://casahaciendamakati.wordpress.com" + row["public_path"]
    if row["original_url"] != expected:
        raise ValueError("Unexpected original URL")
    with urlopen(expected, timeout=40) as response:
        if response.geturl() != expected:
            raise ValueError("Unexpected original redirect")
        document = html.fromstring(response.read(), parser=html.HTMLParser(encoding="utf-8"))
    article, = document.find_class("wp-block-post-content")
    navigation_count = 0
    for carousel in article.find_class("wp-block-newspack-blocks-carousel"):
        navigation_count += len(carousel.xpath(".//img"))
        carousel.drop_tree()
    images = []
    for image in article.xpath(".//img"):
        source = urlsplit(image.attrib["src"])
        if source.hostname != "casahaciendamakati.wordpress.com":
            raise ValueError("Unknown original image host")
        images.append(unquote(source.path))
    return images, navigation_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site")
    parser.add_argument("--chromium")
    args = parser.parse_args()
    with MATRIX.open() as source:
        rows = list(csv.DictReader(source))
    docs = [r for r in rows if r["kind"] != "media"]
    assets = [r for r in rows if r["kind"] == "media"]
    manifest = json.loads((ROOT / "media-manifest.json").read_text())["assets"]
    paths = {unquote(urlsplit(a["source"]).path): a["path"] for a in manifest}
    if len(docs) != 15 or len(assets) != 82 or len(paths) != 82:
        raise ValueError("Published scope changed")
    totals = Counter()
    excluded = 0
    with ThreadPoolExecutor(max_workers=3) as pool:
        originals = list(pool.map(source_images, docs))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium)
        page = browser.new_page(viewport={"width": 375, "height": 812})
        for row, (original, related) in zip(docs, originals):
            response = page.goto(args.site.rstrip("/") + row["public_path"], wait_until="networkidle")
            if response.status != 200 or hashlib.sha256(response.body()).hexdigest() != row["pages_sha256"]:
                raise ValueError("Rendered document differs from verified deployment: " + row["public_path"])
            expected = [paths[path] for path in original]
            images = page.locator("article.content img").evaluate_all("""async images => {
                await Promise.all(images.map(img => img.decode()));
                return images.map(img => ({
                    src: new URL(img.currentSrc).pathname, alt: img.alt.trim(),
                    width: img.getBoundingClientRect().width, height: img.getBoundingClientRect().height
                }));
            }""")
            if [PROJECT + path for path in expected] != [img["src"] for img in images]:
                raise ValueError("Image sequence differs: " + row["public_path"])
            if any(not img["alt"] or min(img["width"], img["height"]) <= 0 for img in images):
                raise ValueError("Missing image description or rendered size: " + row["public_path"])
            row["ordered_article_body_images"] = len(images)
            row["original_related_post_thumbnails"] = related
            totals.update(expected)
            excluded += related
        browser.close()
    for asset in assets:
        asset["article_body_image_uses"] = totals[asset["public_path"]]
    columns = list(rows[0])
    if "article_body_image_uses" not in columns:
        columns.append("article_body_image_uses")
    temporary = MATRIX.with_suffix(".images.tmp")
    with temporary.open("w") as output:
        writer = csv.DictWriter(output, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(MATRIX)
    print(f"{sum(totals.values())} ordered images across {len(docs)} documents, "
          f"{len(totals)} distinct assets. {excluded} original related-post thumbnails.")


if __name__ == "__main__":
    main()
