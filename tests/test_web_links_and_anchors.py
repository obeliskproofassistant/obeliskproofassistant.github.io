#!/usr/bin/env python3
"""
test_web_links_and_anchors.py — Automated Anchor, Dead Link, and Walkthrough Verification
(Tickets 7543 & 698).
"""

import importlib.util
import unittest
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
VERIFY_TOOL = REPO_DIR / "tools/check_html_links.py"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_web_links", str(VERIFY_TOOL))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestWebLinksAndAnchors(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.verifier = _load_verifier()
        cls.report = cls.verifier.run_verification(REPO_DIR)

    def test_scroll_to_text_targets_exist_in_output_html(self):
        self.assertEqual(
            self.report["scroll_to_text_errors"],
            [],
            f"scrollToText errors: {self.report['scroll_to_text_errors']}",
        )

    def test_all_local_links_pdfs_and_anchors_resolve(self):
        self.assertTrue(
            self.report["ok"],
            f"Broken links or anchors detected: {self.report['errors']}",
        )
        self.assertGreater(self.report["checked_local_references"], 20)
        self.assertGreater(self.report["checked_anchors"], 40)

    def test_ai_portal_contains_formula_vs_theorem_walkthrough(self):
        index_html = (REPO_DIR / "index.html").read_text(encoding="utf-8")
        ai_html = (REPO_DIR / "reading-a-proof/index.html").read_text(encoding="utf-8")
        self.assertIn("reading-a-proof/index.html", index_html, "index.html missing link to reading-a-proof/index.html")
        self.assertIn("NBGCompiler.typeCheck", ai_html, "reading-a-proof/index.html missing NBGCompiler.typeCheck")
        self.assertIn("False_RussellIsSet", ai_html, "reading-a-proof/index.html missing False_RussellIsSet example")
        self.assertIn("repl.html", ai_html, "reading-a-proof/index.html missing link to repl.html")

    def test_entries_html_section_and_item_anchors_exist(self):
        # [WHY] until #8086 this read generated/output.html, a byte-identical copy of mktd1_entries.html
        entries_html = (REPO_DIR / "MKTD1" / "entries.html").read_text(encoding="utf-8")
        self.assertIn('id="axm_prop_weakening"', entries_html)
        self.assertIn('id="axm_comprehension_intro"', entries_html)
        embedding_html = (REPO_DIR / "embedding.html").read_text(encoding="utf-8")
        self.assertIn("scrollTargetIntoContainer", embedding_html)

    def test_mobile_responsive_rules_keep_portals_accessible(self):
        index_html = (REPO_DIR / "index.html").read_text(encoding="utf-8")
        self.assertIn("@media (max-width: 768px)", index_html)
        repl_html = (REPO_DIR / "repl.html").read_text(encoding="utf-8")
        self.assertNotIn(".sidebar-left, .sidebar-right { display: none; }", repl_html)
        ai_html = (REPO_DIR / "reading-a-proof/index.html").read_text(encoding="utf-8")
        self.assertNotIn("nav.main-nav {\n        display: none;", ai_html)

    def test_class_comprehension_and_symbol_pages_and_ml_labels(self):
        comp_page = (REPO_DIR / "MKTD1" / "symbols" / "class-comprehension.html").read_text(encoding="utf-8")
        self.assertIn("CpKappa", comp_page)
        self.assertIn("Binder", comp_page)
        self.assertIn('id="thm_class_comprehension"', comp_page)
        theorem = (REPO_DIR / "MKTD1/theorems/thm_class_comprehension.html").read_text(encoding="utf-8")
        self.assertIn("#axm_comprehension_intro", theorem)
        self.assertIn('id="symbol-defining-axioms"', comp_page)
        entries_html = "".join(path.read_text(encoding="utf-8")
                               for path in sorted((REPO_DIR / "MKTD1/sections").glob("sec-*.html")))
        self.assertIn('id="axm_comprehension_intro"', entries_html)
        self.assertIn('id="axm_prop_verum"', entries_html)
        for token in ("{", "|", "}"):
            self.assertIn(
                f'href="../symbols/class-comprehension.html" class="sym-link" title="Class comprehension',
                entries_html,
            )
            self.assertIn(f">{token}</a>", entries_html)


if __name__ == "__main__":
    unittest.main()
