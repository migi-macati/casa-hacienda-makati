"""Compare published headings, footnotes and citation destinations to verified Pages HTML.

Run from the repository after verify-pages-matrix.py. Requires lxml. The command
records differences before returning a nonzero status for incomplete link parity.
"""
import csv
import hashlib
import re
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

from lxml import html

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "ops/local-migration-matrix.csv"
ORIGINAL = "https://casahaciendamakati.wordpress.com"
PAGES = "https://migi-macati.github.io/casa-hacienda-makati"
PUBLISHER_NOTE = "f6108b4c-e2f6-443c-a916-4b442c5b6b84"
PUBLISHER_URL = "https://pacificwrecks.com/airfield/philippines/nichols/1945/aerial-manila-nichols-nielson.html"


def normalize(text):
    text = unicodedata.normalize("NFKC", text)
    return " ".join(text.translate(str.maketrans("“”‘’–—", "\"\"''--")).split())


def read_article(row, original):
    url = (ORIGINAL if original else PAGES) + row["public_path"]
    with urlopen(url, timeout=40) as response:
        if response.status != 200 or response.geturl() != url:
            raise ValueError("Unexpected response: " + url)
        body = response.read()
    if not original and hashlib.sha256(body).hexdigest() != row["pages_sha256"]:
        raise ValueError("Run deployed matrix verification for the current main: " + url)
    doc = html.fromstring(body, parser=html.HTMLParser(encoding="utf-8"))
    article, = doc.find_class("wp-block-post-content") if original else doc.xpath("//article")
    for cls in ("wp-block-newspack-blocks-carousel", "sd-sharing"):
        for widget in article.find_class(cls):
            widget.drop_tree()
    return article


def outline(article):
    headings = []
    for h in article.xpath(".//h1|.//h2|.//h3|.//h4|.//h5|.//h6"):
        if not h.xpath("ancestor::*[@data-chm-restored-footnotes or @id='editorial-note']"):
            headings.append((h.tag, normalize(h.text_content())))
    return headings


def notes(article):
    result = {}
    for sup in article.xpath(".//sup[@data-fn]"):
        uid = sup.attrib["data-fn"]
        if uid in result:
            raise ValueError("Duplicate citation: " + uid)
        ref, = sup.xpath("./a[@href=$target and @id=$back]", target="#" + uid, back=uid + "-link")
        dest, = article.xpath(".//li[@id=$uid]", uid=uid)
        back, = dest.xpath(".//a[@href=$target]", target="#" + ref.attrib["id"])
        back.drop_tree()
        result[uid] = (normalize(dest.text_content()), dest.xpath(".//a/@href"))
    return result


def compare(row):
    original, deployed = (read_article(row, flag) for flag in (True, False))
    headings = outline(original)
    expected = [("h2" if level == "h1" else level, title) for level, title in headings]
    if expected != outline(deployed):
        raise ValueError("Heading order, text or level differs: " + row["public_path"])
    source, live = notes(original), notes(deployed)
    if list(source) != list(live):
        raise ValueError("Footnote references differ: " + row["public_path"])
    missing, repaired = [], []
    for number, uid in enumerate(source, 1):
        before, urls = source[uid]
        after, targets = live[uid]
        if before != after:
            raise ValueError("Footnote text differs: " + row["public_path"] + "#" + uid)
        if urls != targets:
            if (uid == PUBLISHER_NOTE and targets == [PUBLISHER_URL] and len(urls) == 1
                    and re.fullmatch(re.escape(PUBLISHER_URL.replace("/airfield/", "/airfields/"))
                                     + r"(?:\?fbclid=[\w-]+)?", urls[0])):
                repaired.append(str(number))
            else:
                missing.append(str(number))
    row.update(ordered_original_headings=len(headings), ordered_source_notes=len(source),
               original_note_hrefs=sum(len(urls) for _, urls in source.values()),
               note_numbers_with_publisher_url_repair=" ".join(repaired),
               note_numbers_with_unmatched_hrefs=" ".join(missing))


def main():
    with MATRIX.open() as source:
        rows = list(csv.DictReader(source))
    published = [r for r in rows if r["kind"] != "media"]
    if len(published) != 15 or len(rows) != 97:
        raise ValueError("Unexpected public inventory")
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(compare, published))
    tmp = MATRIX.with_suffix(".notes.tmp")
    with tmp.open("w") as output:
        writer = csv.DictWriter(output, fieldnames=list(published[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(MATRIX)
    for row in published:
        if row["note_numbers_with_unmatched_hrefs"]:
            print(row["public_path"], "unmatched links in notes", row["note_numbers_with_unmatched_hrefs"])
    print(sum(r["ordered_original_headings"] for r in published), "ordered headings;",
          sum(r["ordered_source_notes"] for r in published), "ordered notes")
    if any(r["note_numbers_with_unmatched_hrefs"] for r in published):
        raise SystemExit("Citation-link parity incomplete")


if __name__ == "__main__":
    main()
