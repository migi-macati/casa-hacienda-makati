"""Measure a cold homepage-to-article visit against the generated site on loopback."""
import argparse
import csv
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



def check_photo_journey(browser, origin):
    page = browser.new_page(viewport={"width": 375, "height": 812}, reduced_motion="reduce")
    try:
        page.goto(origin + "/", wait_until="networkidle")
        assert page.get_by_role("heading", level=1).inner_text() == "The house that tells Makati’s story."
        address = page.get_by_role("link", name="Locate the house on Sultana Street")
        assert "9126+Sultana+Street+Olympia+Makati" in address.get_attribute("href")
        walls = page.get_by_role("link", name="See the roofless rooms in 2021")
        comparison = page.get_by_role("link", name="Compare the 1910 and 1926 photographs")
        for link in (address, walls, comparison):
            assert link.bounding_box()["height"] >= 44
        photo = page.locator(".hero figure img")
        image = photo.bounding_box()
        ratio = photo.evaluate("(img) => img.naturalHeight / img.naturalWidth")
        assert abs(image["height"] - image["width"] * ratio) <= 1
        caption = page.locator(".hero figcaption").bounding_box()
        assert caption["y"] >= image["y"] + image["height"] - 1
        address.focus()
        page.keyboard.press("Tab")
        assert walls.evaluate("(link) => link === document.activeElement")
        page.keyboard.press("Enter")
        page.wait_for_url(origin + "/about/#olympia-walls")
        figure = page.locator("#olympia-walls")
        assert "July 12, 2021" in figure.locator("figcaption").inner_text()
        assert "masonry walls" in figure.get_by_role("img").get_attribute("alt")
        assert figure.get_by_role("img").evaluate("(img) => img.complete && img.naturalWidth > 0")
        page.go_back(wait_until="networkidle")
        walls.focus()
        page.keyboard.press("Tab")
        assert comparison.evaluate("(link) => link === document.activeElement")
        page.keyboard.press("Enter")
        page.wait_for_url(origin + "/2023/08/12/cultural-significance-no-2/#facade-comparison")
        figure = page.locator("#facade-comparison")
        assert figure.evaluate("(el) => el === document.activeElement")
        for width in (320, 375, 1280):
            page.set_viewport_size({"width": width, "height": 812})
            figure.evaluate("(el) => el.scrollIntoView({behavior: 'instant'})")
            image = figure.get_by_role("img")
            image.evaluate("(el) => el.decode()")
            box = image.bounding_box()
            assert box["y"] >= page.locator(".siteheader").bounding_box()["height"] - 1
            assert box["x"] >= 0 and box["x"] + box["width"] <= width + 1
            caption = figure.locator("figcaption")
            assert caption.evaluate("(el) => parseFloat(getComputedStyle(el).fontSize)") >= 16
            for phrase in ("garden path", "1926", "ground level", "Ronnie Seramines", "under study"):
                assert phrase in caption.aria_snapshot()
        figure.focus()
        page.keyboard.press("Tab")
        enlarge = figure.get_by_role("link", name="Open the full-size comparison")
        assert enlarge.evaluate("(el) => el === document.activeElement")
        assert enlarge.get_attribute("href") == image.get_attribute("src")
        page.keyboard.press("Tab")
        assert figure.get_by_role("link", name="See the Olympia walls in 2021").evaluate(
            "(el) => el === document.activeElement")
        page.keyboard.press("Enter")
        page.wait_for_url(origin + "/about/#olympia-walls")
        print("Mobile map, uncropped photo caption and keyboard comparison link passed.", flush=True)
    finally:
        page.close()


def check_record_guide(browser, origin):
    page = browser.new_page(viewport={"width": 375, "height": 812})
    try:
        page.goto(origin + "/", wait_until="networkidle")
        first_source = page.get_by_role("link", name="Read the orphanage’s account (1921), p. 7")
        next_source = page.get_by_role("link", name="Read the Health Service report for 1917, pp. 153–154")
        assert first_source.get_attribute("href") == "https://archive.org/details/governmentorphan00philrich/page/7/mode/1up"
        assert next_source.get_attribute("href") == "https://archive.org/details/acw9791.1917.001.umich.edu/page/153/mode/1up"
        first_source.focus()
        page.keyboard.press("Tab")
        assert next_source.evaluate("(el) => el === document.activeElement")
        jump = page.get_by_role("link", name="Read the records behind the address")
        jump.focus()
        page.keyboard.press("Enter")
        page.wait_for_url(origin + "/#olympia-records")
        guide = page.locator("#olympia-records")
        summary = guide.locator("summary")
        # Fragment navigation to a details element can focus its summary
        # or the element itself. In the latter case Tab reaches the summary.
        if not summary.evaluate("(el) => el === document.activeElement"):
            page.keyboard.press("Tab")
        assert summary.evaluate("(el) => el === document.activeElement")
        page.keyboard.press("Space")
        assert guide.evaluate("(el) => el.open")
        for marker in ("2009-120", "2009-174", "12-12-275", "Honradez Street"):
            assert marker in guide.aria_snapshot()
        labels = ["Read Resolution 2009-120 (PDF, 2 pages)",
                  "Read Resolution 2009-174 (PDF, 2 pages)",
                  "SEC case listing", "Read decision 12-12-275 (PDF, 5 pages)"]
        for label in labels:
            page.keyboard.press("Tab")
            link = guide.get_by_role("link", name=label, exact=True)
            assert link.evaluate("(el) => el === document.activeElement")
            if "PDF" in label:
                assert link.evaluate("(el) => el.href").startswith(origin + "/media/")
        print("Mobile keyboard and accessibility tree expose all three source guides.", flush=True)
    finally:
        page.close()


def check_shared_links(browser, origin):
    for width in (320, 375, 1280):
        page = browser.new_page(viewport={"width": width, "height": 812}, reduced_motion="reduce")
        try:
            for path, selector in (("/about/#olympia-walls", "#olympia-walls"),
                                   ("/#olympia-records", "#olympia-records summary"),
                                   ("/2023/08/12/cultural-significance-no-2/#facade-comparison", "#facade-comparison")):
                page.goto(origin + path, wait_until="networkidle")
                target = page.locator(selector)
                visible = target.evaluate("""el => {
                    const box = el.getBoundingClientRect();
                    const headerBottom = document.querySelector('.siteheader').getBoundingClientRect().bottom;
                    const hit = document.elementFromPoint(box.left + 10, box.top + 8);
                    return box.top >= headerBottom && box.top < innerHeight && el.contains(hit);
                }""")
                assert visible, f"Shared link covered at {width}px: {path}"
        finally:
            page.close()


def check_missing_page_links(browser, origin):
    page = browser.new_page(viewport={"width": 320, "height": 740}, reduced_motion="reduce")
    try:
        page.goto(origin + "/404.html")
        assert page.title() == "Page not found | Casa Hacienda de San Pedro Macati"
        search = page.get_by_role("link", name="Search the published articles and pages")
        search.focus()
        page.keyboard.press("Enter")
        page.wait_for_url(origin + "/#find")
        field = page.get_by_role("searchbox")
        assert field.evaluate("(el) => el === document.activeElement")
        assert field.bounding_box()["y"] >= page.locator(".siteheader").bounding_box()["height"]
        page.keyboard.type("orphanage")
        page.wait_for_function("() => /[1-9]\\d* results? found/.test(document.querySelector('#search-status').textContent)")
        page.go_back()
        photo = page.get_by_role("link", name="See the roofless rooms in the 2021 photograph")
        photo.focus()
        page.keyboard.press("Enter")
        page.wait_for_url(origin + "/about/#olympia-walls")
        assert "July 12, 2021" in page.locator("#olympia-walls figcaption").inner_text()
        print("At 320px, the 404 links reach a focused, working search and the dated photograph.", flush=True)
    finally:
        page.close()


def check_orphanage_search(browser, origin):
    cases = [
        ("226 residents", "Read the 1921 resident count", "226 residents in 1921", "governmentorphan00philrich/page/7/"),
        ("1917 deep well", "Check the 1917 repair dates", "finished on February 18", "acw9791.1917.001.umich.edu/page/153/"),
    ]
    for offline_index in (False, True):
        page = browser.new_page(viewport={"width": 375, "height": 812}, reduced_motion="reduce")
        try:
            if offline_index:
                page.route("**/search-index.json", lambda route: route.abort())
            for query, label, fact, source_page in cases:
                page.goto(origin + "/#find", wait_until="networkidle")
                if offline_index:
                    assert "temporarily unavailable" in page.locator("#search-status").inner_text()
                page.get_by_role("searchbox").fill(query)
                link = page.get_by_role("link", name=label)
                assert link.is_visible()
                link.focus()
                page.keyboard.press("Enter")
                note = page.locator("#editorial-note")
                assert note.evaluate("(el) => el === document.activeElement")
                assert note.bounding_box()["y"] >= page.locator(".siteheader").bounding_box()["height"] - 1
                assert fact in note.inner_text()
                assert source_page in note.get_by_role("link").get_attribute("href")
        finally:
            page.close()
    print("Both Casa Quinta search results reached the cited correction with and without the index.", flush=True)


def check_citation_returns(browser, origin):
    matrix = PUBLIC.parent / "ops" / "local-migration-matrix.csv"
    with matrix.open() as source:
        documents = [row for row in csv.DictReader(source) if row["kind"] != "media"]
    page = browser.new_page(viewport={"width": 375, "height": 812}, reduced_motion="reduce")
    try:
        for document in documents:
            page.goto(origin + document["public_path"], wait_until="domcontentloaded")
            ids = page.locator("article.content sup[data-fn]").evaluate_all(
                "(nodes) => nodes.map(el => el.dataset.fn)")
            assert len(ids) == int(document["ordered_source_notes"]), document["public_path"]
            for uid in ids:
                reference = page.locator(f'[id="{uid}-link"]')
                reference.focus()
                page.keyboard.press("Enter")
                page.wait_for_url(origin + document["public_path"] + "#" + uid)
                note = page.locator(f'li[id="{uid}"]')
                assert note.is_visible()
                note.locator(f'a[href="#{uid}-link"]').focus()
                page.keyboard.press("Enter")
                page.wait_for_url(origin + document["public_path"] + "#" + uid + "-link")
                assert reference.evaluate("el => document.activeElement === el")
    finally:
        page.close()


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
                check_photo_journey(browser, f"http://127.0.0.1:{server.server_port}/casa-hacienda-makati")
                check_record_guide(browser, f"http://127.0.0.1:{server.server_port}/casa-hacienda-makati")
                check_shared_links(browser, f"http://127.0.0.1:{server.server_port}/casa-hacienda-makati")
                check_missing_page_links(browser, f"http://127.0.0.1:{server.server_port}/casa-hacienda-makati")
                check_orphanage_search(browser, f"http://127.0.0.1:{server.server_port}/casa-hacienda-makati")
                check_citation_returns(browser, f"http://127.0.0.1:{server.server_port}/casa-hacienda-makati")
                browser.close()
        finally:
            server.shutdown()


if __name__ == "__main__":
    main()
