"""Check actual Orca speech output during keyboard navigation on the prepared Pages build.

Run under Xvfb and a private D-Bus session with Orca, xdotool and headed
Playwright Chromium installed. Only Orca's speech-output records count.
"""
import errno
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from io import FileIO
from pathlib import Path
from subprocess import DEVNULL, Popen, TimeoutExpired, check_output, run
from tempfile import TemporaryDirectory
from threading import Thread
from time import monotonic, sleep
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "/casa-hacienda-makati"


def capture_debug(master, log):
    # Orca opens regular debug files with block buffering. A terminal makes
    # each speech record observable while focus is still on the same link.
    with FileIO(master, "r") as terminal, log.open("wb", buffering=0) as output:
        while True:
            try:
                block = terminal.read(65536)
            except OSError as error:
                if error.errno == errno.EIO:  # Linux PTY slave closed
                    return
                raise
            if not block:
                return
            output.write(block)


def speech_since(log, offset):
    if not log.exists():
        return []
    with log.open("rb") as stream:
        stream.seek(offset)
        return [line.partition("SPEECH OUTPUT:")[2].strip()
                for line in stream.read().decode(errors="replace").splitlines()
                if "SPEECH OUTPUT:" in line]


def expect_announcement(log, offset, label):
    deadline = monotonic() + 12
    while monotonic() < deadline:
        lines = speech_since(log, offset)
        if any(label.casefold() in line.casefold() for line in lines):
            print("Orca announced " + label, flush=True)
            return
        sleep(0.15)
    raise AssertionError(f"Missing Orca announcement {label!r}. Recent speech: {lines[-10:]}")


def exercise(page, origin, log):
    page.goto(origin + PROJECT + "/", wait_until="networkidle")
    page.bring_to_front()
    window = check_output(["xdotool", "search", "--onlyvisible", "--name",
                           "Casa Hacienda de San Pedro Macati"], text=True).splitlines()[-1]
    run(["xdotool", "windowfocus", "--sync", window], check=True, timeout=10)
    # Begin in the hero. Clicking its non-interactive heading gives document
    # focus without activating a link or injecting a screen-reader utterance.
    page.get_by_role("heading", level=1).click()
    for label in ("Locate the house on Sultana Street", "See the roofless rooms in 2021"):
        offset = log.stat().st_size
        run(["xdotool", "key", "Tab"], check=True)
        page.wait_for_function("label => document.activeElement.textContent.trim() === label",
                               arg=label, timeout=5000)
        expect_announcement(log, offset, label)
    run(["xdotool", "key", "Return"], check=True)
    page.wait_for_url(origin + PROJECT + "/about/#olympia-walls", timeout=10000)
    image = page.locator("#olympia-walls img")
    assert "masonry walls" in image.get_attribute("alt")
    print("Enter opened the linked 2021 photograph.", flush=True)


def main():
    with TemporaryDirectory() as temporary:
        work = Path(temporary)
        (work / PROJECT[1:]).symlink_to(ROOT / "public", target_is_directory=True)
        with ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=work)) as server:
            Thread(target=server.serve_forever, daemon=True).start()
            log = work / "orca.log"
            master, slave = os.openpty()
            capture = Thread(target=capture_debug, args=(master, log), daemon=True)
            capture.start()
            reader = Popen(["orca", "--debug-file", "/dev/stdout", "-u", str(work / "preferences")],
                           stdin=DEVNULL, stdout=slave)
            os.close(slave)
            try:
                with sync_playwright() as playwright:
                    browser = playwright.chromium.launch(headless=False,
                        args=["--force-renderer-accessibility=complete"])
                    try:
                        page = browser.new_page(viewport={"width": 375, "height": 812},
                                                reduced_motion="reduce", service_workers="block")
                        origin = f"http://127.0.0.1:{server.server_port}"
                        page.route("**/*", lambda route: route.continue_()
                                   if urlsplit(route.request.url).netloc == urlsplit(origin).netloc
                                   else route.abort())
                        deadline = monotonic() + 15
                        while not log.exists() and reader.poll() is None and monotonic() < deadline:
                            sleep(0.1)
                        if not log.exists() or reader.poll() is not None:
                            raise RuntimeError("Orca exited before the reading journey")
                        exercise(page, origin, log)
                    finally:
                        browser.close()
            finally:
                reader.terminate()
                try:
                    reader.wait(timeout=8)
                except TimeoutExpired:
                    reader.kill()
                    reader.wait()
                capture.join(timeout=3)
                server.shutdown()


if __name__ == "__main__":
    main()
