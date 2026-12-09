import re
import unittest
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


SITE = Path(__file__).resolve().parents[1]
CSS = SITE / "css/formula_display.css"
PAGES = ("MKTD1/theorems/lem_omega_pigeonhole.html", "MKTD3/theorems/thm_a01.html")


@unittest.skipUnless(sync_playwright, "requires Playwright with Chromium")
class TestFormulaDisplay(unittest.TestCase):
    def test_shared_default_and_toggle(self):
        stylesheet = CSS.read_text()
        declaration = re.compile(r"--latex-display:\s*(none|initial);")
        [default] = declaration.findall(stylesheet)
        starts_hidden = default == "none"
        opposite = "initial" if starts_hidden else "none"
        flipped = declaration.sub(f"--latex-display: {opposite};", stylesheet)

        with sync_playwright() as pw, pw.chromium.launch() as browser:
            for rel in PAGES:
                for override in (False, True):
                    with self.subTest(page=rel, flipped=override), browser.new_page() as page:
                        page.route("https://**", lambda route: route.abort())
                        if override:
                            page.route(CSS.as_uri(), lambda route: route.fulfill(
                                content_type="text/css", body=flipped
                            ))
                        page.goto((SITE / "generated" / rel).as_uri())
                        button = page.get_by_role("button", name="Hide LaTeX", exact=True)
                        formula = page.locator(".formula-latex").first
                        row = page.locator(".row-latex").first
                        hidden = not starts_hidden if override else starts_hidden
                        for clicks in range(3):
                            if clicks:
                                button.click()
                                hidden = not hidden
                            self.assertEqual(formula.is_visible(), not hidden)
                            if row.count():
                                self.assertEqual(row.is_visible(), not hidden)
                            self.assertEqual(button.get_attribute("aria-pressed"), str(hidden).lower())
                            self.assertEqual("active" in button.get_attribute("class").split(), hidden)
                            self.assertTrue(page.locator(".formula-unicode").first.is_visible())
                            self.assertTrue(page.locator(".formula-ansii").first.is_hidden())


if __name__ == "__main__":
    unittest.main()
