"""The search of the front page (js/search.js): it finds entries, MKTD1A first, and every address it can give exists."""
import functools
import http.server
import os
import re
import threading
import unittest
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = Path(__file__).resolve().parents[1]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


@unittest.skipUnless(sync_playwright, "requires Playwright with Chromium")
class TestSearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.address = f"http://127.0.0.1:{cls.server.server_port}/"
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.server.shutdown()
        cls.server.server_close()

    def page(self):
        page = self.browser.new_page()
        self.addCleanup(page.close)
        page.route(re.compile("^https://"), lambda route: route.abort())
        page.goto(self.address + "about.html")
        return page

    def test_every_result_leads_to_an_entry(self):
        found = self.page().evaluate("siteSearch.load().then(l => ({left: l.left, urls: l.found.map(e => e.url)}))")
        self.assertEqual(found["left"], [])
        self.assertGreater(len(found["urls"]), 4000)
        texts, wrong = {}, []
        for url in found["urls"]:
            path, _, anchor = url.partition("#")
            if not anchor:
                if not (ROOT / path).is_file():
                    wrong.append(url)
                continue
            if path not in texts:
                # an outline in parts leads on to the part with the anchor
                folder, name = os.path.split(path)
                parts = [ROOT / path, *(ROOT / folder).glob(name.replace(".html", "-*.html"))]
                texts[path] = set(re.findall(r'\bid="([^"]*)"', "".join(p.read_text(encoding="utf-8") for p in parts)))
            if anchor not in texts[path]:
                wrong.append(url)
        self.assertEqual(wrong, [])

    def test_the_field(self):
        page = self.page()
        page.get_by_role("searchbox").fill("cantor")
        results = page.locator("#search-results li")
        results.first.wait_for()
        self.assertIn("MKTD1A", results.first.inner_text())
        self.assertTrue(all("cantor" in text.lower() for text in results.all_inner_texts()))
        page.get_by_role("searchbox").fill("no such entry anywhere")
        page.get_by_text("Nothing found").wait_for()
        self.assertEqual(results.count(), 0)

    def test_accents_and_order_of_words_do_not_matter(self):
        names = self.page().evaluate("siteSearch.load().then(l => ['power injects', 'injects POWER', 'godel']"
                                     ".map(q => siteSearch.search(l.found, q).map(e => e.name)))")
        self.assertEqual(names[0], names[1])
        self.assertIn("thm_class_injects_into_power_class", names[0])
        self.assertTrue(names[2])


if __name__ == "__main__":
    unittest.main()
