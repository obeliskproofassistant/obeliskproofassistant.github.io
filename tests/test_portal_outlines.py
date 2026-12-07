import unittest
from pathlib import Path
from urllib.parse import urljoin

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


HOME = (Path(__file__).resolve().parents[1] / "index.html").as_uri()


@unittest.skipUnless(sync_playwright, "requires Playwright with Chromium")
class TestPortalOutlines(unittest.TestCase):
    def test_outline_switch_and_full_page_entries(self):
        with sync_playwright() as pw, pw.chromium.launch() as browser:
            for width, theory in ((1280, "MKTD1"), (390, "MKTD2")):
                with self.subTest(width=width, theory=theory), browser.new_page(
                    viewport={"width": width, "height": 800}
                ) as page:
                    page.route("https://**", lambda route: route.abort())
                    page.goto(HOME)
                    frame = page.frame_locator("#portal-outline")
                    for selected in ("MKTD1", "MKTD2", "MKTD1", theory):
                        button = page.get_by_role("button", name=selected + " outline", exact=True)
                        button.click()
                        frame.locator(f'body[data-theory="{selected}"]').wait_for()
                        self.assertEqual(button.get_attribute("aria-pressed"), "true")
                        self.assertEqual(page.locator(".outline-switch [aria-pressed=true]").count(), 1)
                        self.assertEqual(page.url, HOME)
                    self.assertEqual(frame.locator('a[href^="#"]').first.get_attribute("target"), "_self")
                    link = frame.locator("a.ol-name").first
                    destination = urljoin(page.frame(name="portal-outline").url, link.get_attribute("href"))
                    link.click()
                    page.wait_for_url(destination)
                    self.assertEqual(len(page.frames), 1)
