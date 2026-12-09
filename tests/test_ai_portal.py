#!/usr/bin/env python3
"""
test_ai_portal.py — Regression checks for the canonical technical reference page (`reading-a-proof/index.html`).

Invariants (`reading-a-proof/index.html.dev.md`, `PROJECT.dev.md`, `FACTBOOK.md`):
  - `ai.html` and `ai_version.html` redirect to `reading-a-proof/index.html`;
  - `reading-a-proof/index.html` links to the SML-generated indexes and JSON reports
    (`generated/MKTD1/mktd1_entries.html`, `generated/MKTD2/nbg_library.html`, `generated/theory_db.json`,
    `generated/nbg_library.json`) and contains zero hardcoded stale theorem/entry counts;
  - `reading-a-proof/index.html` accurately distinguishes MKTD1 (`program/newchecker/`) and MKTD2
    (`program/dependent_typechecker.ML`, classical via `pst_dneg_elim` and `pst_peirce`) from
    the separate `.nbg` surface checker (`NBGCompiler.typeCheck`, `program/nbg_compiler.ML`)
    and untrusted previews (`repl.html` / `js/obelisk_engine.js`).
"""

import os
import re
import unittest

REPO_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CANONICAL_PAGE = "reading-a-proof/index.html"
DEV_DOC = "reading-a-proof/index.html.dev.md"
REDIRECT_PAGES = ["ai.html", "ai_version.html"]


class TestAIPortal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contents = {}
        for name in [CANONICAL_PAGE, DEV_DOC] + REDIRECT_PAGES:
            with open(os.path.join(REPO_DIR, name), "r", encoding="utf-8") as f:
                cls.contents[name] = f.read()

    def test_legacy_aliases_redirect_to_canonical_obelisk_ai(self):
        for alias in REDIRECT_PAGES:
            content = self.contents[alias]
            self.assertIn('http-equiv="refresh"', content)
            self.assertIn("url=reading-a-proof/index.html", content)
            self.assertIn('href="reading-a-proof/index.html"', content)
            self.assertLess(len(content), 1500, f"{alias} must be a lightweight redirect")

    def test_canonical_portal_links_generated_reports_without_hardcoded_counts(self):
        content = self.contents[CANONICAL_PAGE]
        for target in (
            "generated/MKTD1/mktd1_entries.html",
            "generated/MKTD2/nbg_library.html",
            "generated/theory_db.json",
            "generated/nbg_library.json",
            "generated/MKTD1/symbols/index.html",
            "../MKTD1/glossary.html",
            "../MKTD2/glossary.html",
        ):
            self.assertIn(target, content)

        # Must not contain hardcoded stale counts (AGENTS.md section 1 & PROJECT.dev.md)
        forbidden_stale_counts = [
            r"\b106 verified entries\b",
            r"\b100 type-checked records\b",
            r"\b100 machine-checked\b",
            r"\b77 derived proofs\b",
            r"\b16 conservative definitions\b",
            r"\b7 irreducible MK axioms\b",
            r"\bProver suite:\s*\d+\s*tests\b",
            r"\bWeb suite:\s*\d+\s*tests\b",
        ]
        for pat in forbidden_stale_counts:
            self.assertIsNone(
                re.search(pat, content, re.IGNORECASE),
                f"reading-a-proof/index.html must not contain hardcoded count matching {pat!r}",
            )

    def test_ai_portal_reports_dunaev_and_kuratowski_distinction(self):
        content = self.contents[CANONICAL_PAGE]
        self.assertIn("def_dunaev_ordered_pair", content)
        self.assertIn("def_kuratowski_pair.html", content)
        self.assertIn("def_dunaev_opair.html", content)

    def test_ai_portal_reports_trusted_kernels_and_architectural_boundaries(self):
        content = self.contents[CANONICAL_PAGE]
        for identifier in ("program/newchecker/", "dependent_typechecker.ML", "dependent_eval.ML",
                           "verified_theorems.ML", "NBGCompiler.typeCheck"):
            self.assertIn(identifier, content)
        self.assertIn("browser REPL", content)
        self.assertIn("JavaScript", content)

    def test_dev_md_exists_and_documents_invariants(self):
        dev_md = self.contents[DEV_DOC]
        self.assertIn("FACTBOOK.md", dev_md)
        self.assertIn("PRESENTATION_RULES.md", dev_md)
        self.assertIn("theory_db.json", dev_md)


if __name__ == "__main__":
    unittest.main()
