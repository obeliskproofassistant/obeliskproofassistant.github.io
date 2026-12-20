"""A section page states each record shortly; "All fields" opens the record from its own page in the row."""
import functools
import http.server
import threading
import unittest
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

SITE = Path(__file__).resolve().parents[1]
SYSTEMS = ("MKTD1", "MKTD3")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@unittest.skipUnless(sync_playwright, "requires Playwright with Chromium")
class TestRecordLinks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # [WHY] fetch does not read file: addresses, so the pages come from a server
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=SITE))
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.root = f"http://127.0.0.1:{cls.server.server_port}/"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_record_opens_and_closes_in_its_row(self):
        with sync_playwright() as pw, pw.chromium.launch() as browser:
            for system in SYSTEMS:
                section = next(path for path in sorted((SITE / system / "sections").glob("*.html"))
                               if 'record-link"' in path.read_text(encoding="utf-8"))
                with self.subTest(system=system), browser.new_page() as page:
                    page.route("https://**", lambda route: route.abort())
                    address = self.root + section.relative_to(SITE).as_posix()
                    page.goto(address)
                    name = page.locator(".external-row:has(a.record-link)").first.get_attribute("id")
                    row = page.locator(f'.external-row[id="{name}"]')
                    fields = row.locator("th.field-name")
                    short = fields.count()
                    row.locator("a.record-link").click()
                    fewer = row.get_by_role("button", name="Fewer fields")
                    fewer.wait_for()
                    self.assertEqual(page.url, address)
                    self.assertGreater(fields.count(), short)
                    repeated = page.evaluate("""() => {
                        const ids = [...document.querySelectorAll('[id]')].map(element => element.id);
                        return ids.filter((id, index) => ids.indexOf(id) !== index);
                    }""")
                    self.assertEqual(repeated, [])
                    fewer.click()
                    self.assertEqual(fields.count(), short)


if __name__ == "__main__":
    unittest.main()
