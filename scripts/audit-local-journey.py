"""Measure a cold homepage-to-article visit against the generated site on loopback."""
import argparse
import tempfile
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

PUBLIC = Path(__file__).resolve().parents[1] / "public"
ARTICLE = "/2023/08/12/cultural-significance-no-1/"


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def measure(browser, origin, width):
    context = browser.new_context(viewport={"width": width, "height": 812}, service_workers="block")
    requests, failures = [], []

    # Chromium routing disables its HTTP cache. Report this as a conservative budget.
    def restrict(route):
        if (urlsplit(route.request.url).scheme, urlsplit(route.request.url).netloc) == ("http", urlsplit(origin).netloc):
            route.continue_()
        else:
            failures.append(route.request.url)
            route.abort()

    context.route("**/*", restrict)
    page = context.new_page()
    page.on("requestfinished", lambda req: requests.append(req.sizes()["responseBodySize"]))
    page.on("requestfailed", lambda req: failures.append(req.url))
    page.on("response", lambda res: failures.append(res.url) if res.status >= 400 else None)
    try:
        for path in ("/", ARTICLE):
            response = page.goto(origin + path, wait_until="networkidle")
            if response is None or response.status != 200:
                raise RuntimeError(f"Page failed: {path}")
        if failures or not requests:
            raise RuntimeError(f"Incomplete journey: {failures}")
        return len(requests), sum(requests)
    finally:
        context.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium", help="Optional system Chromium executable")
    args = parser.parse_args()
    if not (PUBLIC / "search-index.json").is_file():
        parser.error("Run npm run build before measuring the generated site.")
    with tempfile.TemporaryDirectory() as mount:
        (Path(mount) / "casa-hacienda-makati").symlink_to(PUBLIC, target_is_directory=True)
        run_journeys(args, mount)


def run_journeys(args, mount):
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=mount)) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch(executable_path=args.chromium)
                for width in (375, 1280):
                    count, size = measure(browser, f"http://127.0.0.1:{server.server_port}/casa-hacienda-makati", width)
                    print(f"{width}px: {count} requests, {size} body bytes", flush=True)
                    if count > 16 or size > 1_600_000:
                        raise RuntimeError(f"Journey exceeded 16 requests or 1,600,000 body bytes at {width}px")
                browser.close()
        finally:
            server.shutdown()


if __name__ == "__main__":
    main()
