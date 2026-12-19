"""Compare original WordPress HTML paragraphs against rendered Pages main.

Requires beautifulsoup4 and Playwright. Supply a local HTTP URL serving the
independently rebuilt, Pages-prepared main output at its actual project path.
"""
import argparse
import csv
import hashlib
import re
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "ops/local-migration-matrix.csv"


def normalize(text):
    return re.sub(r"\s+", " ", text).strip()


def typography(text):
    folded = unicodedata.normalize("NFKC", text).translate(str.maketrans({
        "’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-",
    }))
    return normalize(folded)


def source(row):
    with urlopen(row["original_url"], timeout=40) as response:
        markup = response.read()
    soup = BeautifulSoup(markup, "html.parser")
    article = soup.select_one(".wp-block-post-content")
    if article is None:
        raise ValueError("Missing published source content at " + row["original_url"])
    blocks = [normalize(p.get_text()) for p in article.select("p")]
    return hashlib.sha256(markup).hexdigest(), [p for p in blocks if p]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site")
    parser.add_argument("--chromium")
    args = parser.parse_args()
    rows = list(csv.DictReader(MATRIX.open()))
    docs = [r for r in rows if r["kind"] != "media"]
    if len(docs) != 15:
        raise ValueError("Unexpected published scope")
    with ThreadPoolExecutor(max_workers=3) as pool:
        originals = list(pool.map(source, docs))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium)
        page = browser.new_page(viewport={"width":375, "height":812})
        for row, (source_sha, blocks) in zip(docs, originals):
            url = args.site.rstrip("/") + row["public_path"]
            response = page.goto(url, wait_until="networkidle")
            if response.status != 200 or hashlib.sha256(response.body()).hexdigest() != row["pages_sha256"]:
                raise ValueError("Rendered document does not match live Pages bytes")
            body = normalize(page.locator("article.content").inner_text())
            row["original_html_sha256"] = source_sha
            row["original_paragraphs"] = len(blocks)
            row["paragraphs_found_in_mobile_text"] = sum(block in body for block in blocks)
            folded = typography(body)
            missing = [str(i) for i, block in enumerate(blocks, start=1) if typography(block) not in folded]
            row["typography_normalized_matches"] = len(blocks) - len(missing)
            row["unmatched_source_paragraph_numbers"] = " ".join(missing)
            cursor = 0
            out_of_sequence = []
            for number, block in enumerate(blocks, start=1):
                paragraph = typography(block)
                position = folded.find(paragraph, cursor)
                if position < 0:
                    out_of_sequence.append(str(number))
                else:
                    cursor = position + len(paragraph)
            row["ordered_paragraph_matches"] = len(blocks) - len(out_of_sequence)
            row["unmatched_in_sequence"] = " ".join(out_of_sequence)
            row["mobile_article_text_sha256"] = hashlib.sha256(body.encode()).hexdigest()
            print(row["public_path"], row["paragraphs_found_in_mobile_text"], "/", len(blocks), flush=True)
        browser.close()
    with MATRIX.with_suffix(".tmp").open("w") as out:
        writer = csv.DictWriter(out, fieldnames=list(docs[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    MATRIX.with_suffix(".tmp").replace(MATRIX)
    if any(row["unmatched_in_sequence"] for row in docs):
        raise SystemExit("Published paragraphs missing or out of order; see the matrix.")


if __name__ == "__main__":
    main()
