"""Exercise the native PDF viewers with a deterministic, local document."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from threading import Thread
from time import monotonic
import unittest

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright
from reportlab.pdfgen.canvas import Canvas

sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / ".apm/skills/pdf-highlight/scripts")
)
from pdf_highlight import pdf_highlight_url


def highlighted_lines(png: bytes) -> int:
    # The PDF is monochrome. Exclude viewer chrome and thumbnails, then look
    # for broad bands of tinted pixels, independent of the browser's hue.
    image = Image.open(BytesIO(png)).convert("RGB")
    red, green, blue = image.crop((100, 110, 900, 520)).split()
    high = ImageChops.lighter(ImageChops.lighter(red, green), blue)
    low = ImageChops.darker(ImageChops.darker(red, green), blue)
    tint = ImageChops.subtract(high, low).point(lambda value: 255 if value > 20 else 0)
    rows = tint.resize((1, tint.height), Image.Resampling.BOX)
    # Allow for black glyphs inside the highlight. Require 100 tinted pixels
    # across at least 12 consecutive rows to exclude thin viewer borders.
    height = count = 0
    for value in rows.get_flattened_data():
        height = height + 1 if value >= 255 / 8 else 0
        if height == 12:
            count += 1
    return count


class PDFViewerTest(unittest.TestCase):
    def test_multiline_selection(self):
        with TemporaryDirectory() as directory, sync_playwright() as playwright:
            (Path(directory) / "favicon.ico").touch()
            pdf = Canvas(str(Path(directory) / "sample.pdf"), pagesize=(600, 760))
            pdf.drawString(60, 700, "Cover")
            pdf.showPage()
            pdf.setFont("Helvetica", 20)
            pdf.drawString(60, 660, "Before 220-kV line from Sittling")
            pdf.drawString(60, 620, "to Altheim was overloaded after")
            pdf.save()

            handler = partial(SimpleHTTPRequestHandler, directory=directory)
            with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
                thread = Thread(target=server.serve_forever)
                thread.start()
                try:
                    url = pdf_highlight_url(
                        f"http://127.0.0.1:{server.server_port}/sample.pdf",
                        2,
                        "220-kV line from Sittling\nto Altheim was overloaded",
                    )
                    for engine, options in [
                        (playwright.chromium, {"channel": "chromium"}),
                        (
                            playwright.firefox,
                            {"firefox_user_prefs": {"pdfjs.disabled": False}},
                        ),
                    ]:
                        with (
                            self.subTest(browser=engine.name),
                            engine.launch(**options) as browser,
                        ):
                            page = browser.new_page(
                                viewport={"width": 960, "height": 720}
                            )
                            page.goto(url, wait_until="commit")
                            deadline = monotonic() + 15
                            while highlighted_lines(page.screenshot()) != 2:
                                if monotonic() >= deadline:
                                    self.fail(
                                        f"{engine.name} did not highlight both lines"
                                    )
                                page.wait_for_timeout(200)
                finally:
                    server.shutdown()
                    thread.join()
