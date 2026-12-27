#!/usr/bin/env python3
"""The systems are listed in one order, and MKTD1A is the one shown first (operator, 2026-12-17)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORDER = ["ZFCT", "NBGT", "MKTDS", "MKTD1A", "MKTD2", "MKTD3", "BASE", "ROCQ", "LEAN3", "LEAN4", "HoTT", "DIHoTT", "AnTT", "HiObTT", "CuAgda", "SimplexTT", "ISABELLE",
         "Metamath"]
PAGES = ["outlines", "entries", "database", "syntaxes", "rules", "models", "catmodels", "glossary", "decisions"]
TYPE_THEORY_FILES = ("HoTT", "DIHoTT", "AnTT", "HiObTT", "CuAgda", "SimplexTT")
WITHOUT_TYPE_THEORY_FILES = ["syntaxes", "models", "catmodels"]     # no such PDF of these four
WITHOUT_MKTDS = [*WITHOUT_TYPE_THEORY_FILES, "rules"]     # no such PDF of MKTDS


class TestSystemOrder(unittest.TestCase):
    def test_section_pages_list_the_systems_in_order(self):
        for page in PAGES:
            text = (ROOT / page / "index.html").read_text(encoding="utf-8")
            main = re.sub(r"(?s)<(script|style|head)\b.*?</\1>|<!--.*?-->", "", text)
            main = main.replace("MKTD1A outline", "MKTD1A outline")      # MKTD1B, the other version, is no further system
            titles = re.findall(r"(?s)<(h2|h3|button|a)\b[^>]*>(.*?)</\1>", main)
            named = [w for _, title in titles for w in re.findall(r"\w+", re.sub(r"<[^>]*>", " ", title)) if w in ORDER]
            first = list(dict.fromkeys(named))
            with self.subTest(page=page):
                self.assertEqual(first, [s for s in ORDER if not (s in TYPE_THEORY_FILES and page in WITHOUT_TYPE_THEORY_FILES)
                                         and not (s == "MKTDS" and page in WITHOUT_MKTDS)])

    def test_the_outlines_page_opens_mktd1(self):
        text = (ROOT / "outlines/index.html").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"\|\| outlineButtons\.find\(choice => choice\.dataset\.theory === '(\w+)'\)", text),
                         ["mktd1"])


if __name__ == "__main__":
    unittest.main()
