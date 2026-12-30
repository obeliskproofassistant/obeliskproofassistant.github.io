"""The language button: German from js/language_de.js and back to exactly the English page.

A text without a translation is no failure (it is shown in English until the monthly run of
.claude/agents/interface-translation.md); tools/interface_translations.py lists such texts."""
from collections import Counter
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from interface_translations import PAGES, open_page, serve

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

READ_TABLE = """() => new Promise(done => {
    siteLanguage.german = (translations, same) => done([Object.entries(translations), same]);
    const script = document.createElement('script');
    script.src = '/js/language_de.js';
    document.head.append(script);
})"""
# What a visitor can read: all texts and the translated attributes, without the language button itself.
TEXTS = """() => [...document.querySelectorAll('body *')].filter(e => !e.closest('.language-switch, script, style'))
    .map(e => [e.tagName, ...[...e.childNodes].map(n => n.nodeType === 3 ? n.data.trim().replace(/\\s+/g, ' ') : '').filter(Boolean),
               e.title, e.getAttribute('aria-label'), e.getAttribute('href')].join('|'))"""


@unittest.skipIf(sync_playwright is None, "Playwright is not installed")
class TestLanguage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server, cls.site = serve()
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.server.shutdown()
        cls.server.server_close()

    def test_table(self):
        translations, same = open_page(self.browser, self.site + "about.html", "en").evaluate(READ_TABLE)
        tags = lambda text: Counter(re.findall(r"</?\d+>", text))
        for english, german in translations:
            self.assertEqual(tags(english), tags(german), english)
        table = dict(translations) | {text: text for text in same}
        self.assertEqual(len(table), len(translations) + len(same), "a text is in both lists")
        twice = [german for german, count in Counter(table.values()).items() if count > 1]
        self.assertEqual(twice, [], "the way back to English is not unique")
        # Otherwise a text that is already German would be translated a second time.
        self.assertEqual([german for german in table.values() if table.get(german, german) != german], [])

    def test_there_and_back(self):
        for address in PAGES:
            with self.subTest(address):
                page = open_page(self.browser, self.site + address, "en")
                english = page.evaluate(TEXTS)
                page.evaluate("siteLanguage.choose('de')")
                page.wait_for_function("document.documentElement.lang === 'de'")
                self.assertNotEqual(page.evaluate(TEXTS), english)
                page.evaluate("siteLanguage.choose('en')")
                self.assertEqual(page.evaluate(TEXTS), english)

    def test_portal_button(self):
        page = open_page(self.browser, self.site + "index.html", "en")
        page.click(".language-switch")
        about = page.frame_locator('iframe[src="about.html"]')
        about.get_by_text("Willkommen").wait_for()  # the other frames follow
        outlines = page.frame_locator("#outlines-pane")
        outlines.get_by_role("button", name="Knöpfe ausblenden").click()
        outlines.get_by_role("button", name="Knöpfe einblenden").wait_for()  # a text written by a script
        self.assertEqual(outlines.locator(".language-switch:visible").count(), 0)
        page.reload()
        page.get_by_role("link", name="Gliederungen").wait_for()  # the choice is remembered

    def test_changed_text_is_shown_in_english(self):
        page = open_page(self.browser, self.site + "about.html", "de")
        page.evaluate("document.querySelector('.section-content p').textContent = 'A sentence nobody has translated.'")
        page.wait_for_function("siteLanguage.report().missing.length === 1")
        self.assertEqual(page.locator(".section-content p").first.inner_text(), "A sentence nobody has translated.")


if __name__ == "__main__":
    unittest.main()
