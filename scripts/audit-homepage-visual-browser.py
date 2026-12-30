#!/usr/bin/env python3
"""Check the built homepage at representative desktop/mobile sizes.
No requests to Messenger/Facebook or other third-party services are made.
"""
import functools
import http.server
import json
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def audit(origin):
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for width, height in [(320, 812), (375, 812), (768, 1024), (1280, 800)]:
                page = browser.new_page(viewport={"width": width, "height": height})
                errors, external = [], []
                page.on("pageerror", lambda err: errors.append(str(err)))
                def guard(route):
                    if route.request.url.startswith(origin + "/"):
                        route.continue_()
                    else:
                        external.append(route.request.url)
                        route.abort()
                page.route("**/*", guard)
                try:
                    res = page.goto(origin + "/", wait_until="networkidle")
                    assert res and res.status == 200
                    assert page.locator("h1").inner_text() == "The house that tells Makati’s story."
                    assert page.locator(".field-photo").count() == 2
                    for img in page.locator("img").all():
                        img.scroll_into_view_if_needed()
                        img.evaluate("(node) => node.decode()")
                    assert page.evaluate("Array.from(document.images).every(i=>i.complete && i.naturalWidth>0)")
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"Horizontal overflow at {width}px"
                    assert page.locator("ol.timeline-list>li").count() == 5
                    page.locator(".hero-contact").click()
                    page.wait_for_function("location.hash === '#contact'")
                    contact = page.locator(".messenger-link")
                    assert contact.is_visible() and contact.bounding_box()["height"] >= 44
                    assert contact.get_attribute("href") == "https://m.me/casahaciendamakati"
                    assert page.locator(".contact-fallback").get_attribute("href") == "https://facebook.com/casahaciendamakati"
                    page.locator("#find").fill("porcelain")
                    page.wait_for_function("Array.from(document.querySelectorAll('.card:not([hidden]) h3 a')).some(a=>a.href.includes('cultural-significance-no-6'))")
                    page.locator("#find").fill("")
                    assert page.locator(".card:visible").count() == 13
                    assert not errors, errors
                    assert not external, external
                    results.append({"viewport":f"{width}x{height}", "photos":2, "images":page.locator("img").count(),
                                    "overflow":False, "search":"pass", "contact":"local anchor and exact destination pass; external delivery not probed"})
                finally:
                    page.close()
        finally:
            browser.close()
    return results

def main():
    root = Path("public").resolve()
    assert (root / "search-index.json").is_file(), "Run npm run build before browser audit"
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(root)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        print(json.dumps(audit(f"http://127.0.0.1:{server.server_port}"), indent=2))
    finally:
        server.shutdown()
        server.server_close()

if __name__ == "__main__":
    main()
