#!/usr/bin/env python3
"""The command line and the output of repl.html, used as a reader uses them (headless Chromium)."""

import unittest
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

REPO_DIR = Path(__file__).resolve().parent.parent


@unittest.skipIf(sync_playwright is None, "playwright is not installed")
class TestReplConsole(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def setUp(self):
        self.context = self.browser.new_context(viewport={"width": 1366, "height": 768})
        self.context.route("http*://**", lambda route: route.abort())
        self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        self.open()

    def tearDown(self):
        self.context.close()
        self.assertEqual(self.errors, [])

    def open(self):
        self.page.goto((REPO_DIR / "repl.html").as_uri(), wait_until="domcontentloaded")

    def enter(self, command):
        self.page.fill("#cmdInput", command)
        self.page.press("#cmdInput", "Enter")

    def press(self, key):
        self.page.press("#cmdInput", key)
        return self.page.input_value("#cmdInput")

    def settle(self):
        """Two frames: the layout after a change of the window size or a drag."""
        self.page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")

    def output(self, what):
        return self.page.eval_on_selector("#output", f"e => e.{what}")

    def test_arrow_keys_walk_through_the_history(self):
        self.enter("help")
        self.enter("primitives")
        self.page.fill("#cmdInput", "look")
        self.assertEqual(self.press("ArrowUp"), "primitives")
        self.assertEqual(self.press("ArrowUp"), "help")
        self.assertEqual(self.press("ArrowUp"), "help")
        self.assertEqual(self.press("ArrowDown"), "primitives")
        self.assertEqual(self.press("ArrowDown"), "look")
        self.assertEqual(self.press("ArrowDown"), "look")

    def test_history_survives_a_reload(self):
        self.enter("primitives")
        self.open()
        self.assertEqual(self.press("ArrowUp"), "primitives")

    def test_output_keeps_earlier_results_and_scrolls(self):
        self.enter("help")
        self.enter("primitives")
        text = self.output("innerText")
        self.assertLess(text.index("obelisk> help"), text.index("obelisk> primitives"))
        self.assertGreater(self.output("scrollHeight"), self.output("clientHeight"))
        before = self.output("scrollTop")
        self.press("PageUp")
        self.assertLess(self.output("scrollTop"), before)
        self.enter("clear")
        self.assertEqual(self.output("innerText"), "")

    def test_compile_and_load_show_their_report(self):
        for command in ("compile", "load true_empty_no_elements"):
            self.enter("clear")
            self.enter(command)
            self.assertIn("ACCEPTED", self.output("innerText"), command)

    def test_definitions_are_kept_between_commands(self):
        self.enter(r"formula F1 = (\bot --> \bot);")
        self.enter(r"theorem T1 : F1 = (\lambda (h:Bot), h);")
        self.enter("theorem T2 : F1 = T1")
        self.enter("theorem T3 : \u2200 (A:Class), A \u2208 A \u2192 A \u2208 A = \u03bb (A:Class), \u03bb (h : A \u2208 A), h;")
        self.enter("context")
        text = self.output("textContent")
        self.assertNotIn("REJECTED", text)
        for line in ("T1 : (Bot -> Bot)", "T2 : (Bot -> Bot)", "T3 : (forall (A:Class). (A in A -> A in A))"):
            self.assertIn(line, text)

    def test_a_rejected_or_forgotten_declaration_is_not_available(self):
        self.enter("theorem Bad : Bot = fn (h:Bot) => h;")
        self.enter("theorem Worse : Bot = Bad;")
        self.assertIn("Unbound proof variable or hypothesis 'Bad'", self.output("textContent"))
        self.enter("formula F1 = Top;")
        self.enter("reset")
        self.enter("theorem T : F1 = ();")
        self.assertIn("Unknown formula 'F1'", self.output("textContent"))

    def test_a_theorem_does_not_pass_to_another_theory(self):
        self.enter("theory MK_Impredicative;")
        self.enter("theorem T : Top = ();")
        self.enter("theory NBG_Predicative;")
        self.enter("theorem U : Top = T;")
        self.assertIn("Unbound proof variable or hypothesis 'T'", self.output("textContent"))

    def test_output_is_large_enough_and_resizable(self):
        for width, height, least in ((1280, 640, 140), (1366, 768, 220), (1920, 1080, 400)):
            self.page.set_viewport_size({"width": width, "height": height})
            self.settle()
            self.assertGreaterEqual(self.output("clientHeight"), least, (width, height))
        before = self.output("clientHeight")
        box = self.page.locator("#paneDivider").bounding_box()
        self.page.mouse.move(box["x"] + 50, box["y"] + 4)
        self.page.mouse.down()
        self.page.mouse.move(box["x"] + 50, box["y"] - 96)
        self.page.mouse.up()
        self.settle()
        self.assertAlmostEqual(self.output("clientHeight"), before + 100, delta=2)


if __name__ == "__main__":
    unittest.main()
