"""Check that the locked Playwright installation can render in both engines."""

import unittest

from playwright.sync_api import sync_playwright


class BrowserTest(unittest.TestCase):
    def test_render(self):
        with sync_playwright() as playwright:
            for engine, options in [
                (playwright.chromium, {"channel": "chromium"}),
                (playwright.firefox, {}),
            ]:
                with (
                    self.subTest(browser=engine.name),
                    engine.launch(**options) as browser,
                ):
                    page = browser.new_page()
                    page.set_content("<h1>Ready</h1>")
                    self.assertTrue(
                        page.get_by_role("heading", name="Ready").is_visible()
                    )
