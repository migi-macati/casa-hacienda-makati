"""Refresh deployed byte evidence against the recorded local build and live manifest."""
import argparse
import csv
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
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
        return response.read(), media_type


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("built_public", type=Path, help="Pages-prepared output from the deployed main revision")
    parser.add_argument("main_sha", help="SHA used for the independently rebuilt output")
    args = parser.parse_args()
    with MATRIX.open() as source:
        rows = list(csv.DictReader(source))
    integrity, _ = fetch("/media-integrity.json", "application/json")
    inventory = json.loads(integrity)["assets"]
    manifest = {item["path"]: item for item in inventory}
    if len(rows) != 97 or len(manifest) != 82 or len({r["public_path"] for r in rows}) != 97:
        raise ValueError("Unexpected inventory")

    def verify(row):
        path = row["public_path"]
        types = {".webp": "image/webp", ".gif": "image/gif", ".pdf": "application/pdf"}
        expected_type = types[Path(path).suffix] if row["kind"] == "media" else "text/html"
        data, row["pages_content_type"] = fetch(path, expected_type)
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
    with MATRIX.with_suffix(".tmp").open("w") as output:
        writer = csv.DictWriter(output, fieldnames=list(verified[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(verified)
    MATRIX.with_suffix(".tmp").replace(MATRIX)


if __name__ == "__main__":
    main()
