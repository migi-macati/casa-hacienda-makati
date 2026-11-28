"""Run after a verified build. Emit CSV to stdout without contacting either site."""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def records(path, key):
    return json.loads((ROOT / path).read_text())[key]


def main():
    docs = records("ops/published-search-sources.json", "documents")
    assets = records("media-manifest.json", "assets")
    sources = {a["source_path"]: a for a in records("ops/original-media-provenance.json", "assets")}
    outputs = {a["path"]: a for a in records("public/media-integrity.json", "assets")}
    if (len(docs), len(assets), len(sources), len(outputs)) != (15, 82, 82, 82):
        raise ValueError("Unexpected published inventory")
    items = []
    for doc in docs:
        path = doc["file"]
        blob = subprocess.check_output(["git", "rev-parse", "HEAD:public/" + path], cwd=ROOT, text=True).strip()
        if blob != doc["gitBlob"]:
            raise ValueError(f"Source lock mismatch for {path}")
        route = "/" + path.removesuffix("index.html")
        rendered = (ROOT / "public" / path).read_bytes()
        items.append([doc["type"], "https://casahaciendamakati.wordpress.com" + route, route,
                      blob, hashlib.sha256(rendered).hexdigest(), len(rendered)])
    for asset in assets:
        path = asset["path"]
        src_path = unquote(urlsplit(asset["source"]).path.split("/wp-content/uploads/", 1)[1])
        source = sources[src_path]
        data = (ROOT / "public" / path.lstrip("/")).read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        if sha != outputs[path]["sha256"] or len(data) != outputs[path]["bytes"]:
            raise ValueError(f"Generated integrity mismatch for {path}")
        items.append(["media", asset["source"], path, source["sha256"], sha, len(data)])
    if len({r[2] for r in items}) != 97:
        raise ValueError("Duplicate public path")
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["kind", "original_url", "public_path", "locked_source_git_blob_or_sha256",
                  "local_generated_sha256", "local_generated_bytes", "production_parity", "heritage_review"])
    for item in items:
        out.writerow([*item, "unverified", "unverified"])


if __name__ == "__main__":
    main()
