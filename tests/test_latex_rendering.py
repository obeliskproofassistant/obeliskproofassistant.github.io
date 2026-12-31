import glob
import json
import os
import re
import unittest

SITE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(SITE_DIR, "generated", "theory_db.json")

MATH_BLOCK_RE = re.compile(r"(\\\(.*?\\\)|\\\[.*?\\\]|\$\$.*?\$\$)", re.S)
DOUBLE_BACKSLASH_CMD_RE = re.compile(r"\\\\[a-zA-Z]+")
STRAY_TEX_CMD_RE = re.compile(
    r"\\(?:frac|forall|exists|in|subseteq|cup|cap|times|iff|implies|to|mapsto|"
    r"llbracket|rrbracket|langle|rangle|vdash|models|mathcal|mathbf|mathrm|"
    r"mathsf|operatorname|alpha|beta|gamma|phi|psi|circ|Rightarrow|equiv|"
    r"neq|leq|geq|neg|land|lor|top|bot|emptyset|longleftrightarrow|longrightarrow)\b"
)


def read_entry_pages():
    """MKTD1A/entries.html (the index of names) and the page of every entry (#8217)."""
    mktd1 = os.path.join(SITE_DIR, "MKTD1A")
    pages = [os.path.join(mktd1, "entries.html")]
    for kind in ("axioms", "definitions", "rules", "statements", "theorems"):
        pages += sorted(glob.glob(os.path.join(mktd1, kind, "*.html")))
    text = ""
    for page in pages:
        with open(page, "r", encoding="utf-8") as f:
            text += f.read()
    return text


class TestLatexRendering(unittest.TestCase):
    def test_generated_pages_show_no_latex(self):
        """Operator 2026-12-24: the pages of the systems show Unicode and ASCII only."""
        with open(DB_PATH, "r", encoding="utf-8") as f:
            self.assertNotIn("latex", f.read().lower())
        for system in ("MKTD1A", "MKTD2", "MKTD3"):
            for path in glob.glob(os.path.join(SITE_DIR, system, "**", "*.html"), recursive=True):
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()
                for mark in ("MathJax", "formula-latex", "(LaTeX)", "\\href{"):
                    self.assertNotIn(mark, text, os.path.relpath(path, SITE_DIR))

    def test_html_pages_have_no_double_escaped_latex_or_missing_mathjax(self):
        html_files = sorted(glob.glob(os.path.join(SITE_DIR, "**", "*.html"), recursive=True))
        self.assertGreater(len(html_files), 40)

        for path in html_files:
            if "/.git/" in path:
                continue
            rel = os.path.relpath(path, SITE_DIR)
            with open(path, "r", encoding="utf-8") as f:
                txt = f.read()

            body = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", txt, flags=re.S | re.I)

            # 1. No double-escaped LaTeX commands like \\alpha or \\to in HTML body
            # [WHY] #8085: <pre>/<code> blocks show source code (e.g. the JS string
            # "\\unicode{x27E6}" in a code sample) and are not rendered by MathJax.
            body_no_code = re.sub(r"<(code|pre)\b[^>]*>.*?</\1>", "", body, flags=re.S | re.I)
            dbl = DOUBLE_BACKSLASH_CMD_RE.findall(body_no_code)
            self.assertEqual(
                dbl,
                [],
                f"{rel} contains double-escaped LaTeX commands (renders as line breaks): {dbl[:10]}",
            )

            # 2. If page has math blocks, it must load MathJax and configure window.MathJax
            blocks = MATH_BLOCK_RE.findall(body)
            if blocks:
                self.assertIn(
                    "window.MathJax",
                    txt,
                    f"{rel} contains {len(blocks)} math blocks but is missing window.MathJax config",
                )
                self.assertIn(
                    "tex-mml-chtml.js",
                    txt,
                    f"{rel} contains {len(blocks)} math blocks but is missing MathJax script tag",
                )
                self.assertNotIn(
                    "polyfill.io",
                    txt,
                    f"{rel} references deprecated polyfill.io script",
                )

                # 3. Every math block must have balanced unescaped TeX grouping braces
                for blk in blocks:
                    blk_unescaped = re.sub(r"\\[{}]", "", blk)
                    depth = 0
                    for brace in re.findall(r"[{}]", blk_unescaped):
                        if brace == "{":
                            depth += 1
                        else:
                            depth -= 1
                            if depth < 0:
                                self.fail(f"{rel} has unbalanced closing brace in math block: {blk}")
                    self.assertEqual(
                        depth, 0, f"{rel} has unbalanced braces in math block: {blk}"
                    )

            # 4. No stray TeX commands outside math blocks (excluding code/pre blocks)
            outside_math = MATH_BLOCK_RE.sub("", body_no_code)
            # [WHY] #8085: pages whose MathJax config enables $...$ inline math (e.g. pages rendered
            # rendered from Markdown) render $\in$ correctly; strip those spans as math too.
            if "['$', '$']" in txt:
                outside_math = re.sub(r"\$[^$\n]+\$", "", outside_math)
            outside_tags = re.sub(r"<[^>]+>", " ", outside_math)
            stray = STRAY_TEX_CMD_RE.findall(outside_tags)
            self.assertEqual(
                stray,
                [],
                f"{rel} has raw LaTeX commands outside math mode: {stray[:10]}",
            )

            # 5. No inline MathJax delimiters \(...\) inside <code> tags (skipped by skipHtmlTags)
            code_blocks = re.findall(r"<code\b[^>]*>.*?</code>", body, flags=re.S | re.I)
            # Source-code listings (class="language-...") legitimately contain "\(" (e.g. a
            # MathJax config sample); only inline <code> math is a bug.
            code_with_mathjax = [
                c for c in code_blocks
                # [WHY] a formula and its closing sign: `/\[A, B]` is the ASCII form of a conjunction, not LaTeX
                if (re.search(r"\\\(.*?\\\)", c, re.S) or re.search(r"\\\[.*?\\\]", c, re.S)) and 'class="language-' not in c
            ]
            self.assertEqual(
                code_with_mathjax,
                [],
                f"{rel} has MathJax delimiters inside <code> tags (skipped by skipHtmlTags): {code_with_mathjax[:5]}",
            )

    def test_entries_html_has_zero_leaked_ansi_escape_codes(self):
        # [WHY] until #8086 this read generated/output.html, a byte-identical copy of MKTD1A/entries.html
        txt = read_entry_pages()
        self.assertNotIn("\x1b[", txt)
        leaked = re.findall(r"\[(?:0|1)?;\d+m", txt)
        self.assertEqual(
            leaked,
            [],
            f"MKTD1A/entries.html contains leaked ANSI CSI color codes: {leaked[:10]}",
        )

    def test_four_theory_hierarchy_mu_interpretation_and_deprecated_banners(self):
        mtxt = read_entry_pages()
        # The typed interpretation notation mu_A is defined on the symbol pages; pedestal entry notes
        # in MKTD1A/entries.html were rewritten (set_theory_prover f9397a9) and no longer repeat it.
        with open(os.path.join(SITE_DIR, "MKTD1A/symbols", "index.html"), "r", encoding="utf-8") as f:
            self.assertIn("μ_", f.read())
        # [WHY] Until 2026-12-28 these two were postulates that no rule checked; they are proved in 𝒯 now
        # (set_theory_prover docs/decided/decisions.txt, mktd1/arithmetised-provability).
        with open(DB_PATH, "r", encoding="utf-8") as f:
            entries = {e["name"]: e for e in json.load(f)["entries"]}
        for name in ("thm_loeb", "thm_second_incompleteness"):
            entry = entries[name]
            self.assertEqual((entry["kind"], entry["status"]), ("Theorem", "Verified"), name)
            for axiom in entry["axioms_used"]:
                self.assertEqual((axiom, entries[axiom]["kind"]), (axiom, "Axiom"), name)
            self.assertIn("Proved in 𝒯 from the premise", entry["comment"])
            with open(os.path.join(SITE_DIR, "MKTD1A", "theorems", name + ".html"), encoding="utf-8") as f:
                page = f.read()
            self.assertIn("Proved in 𝒯 from the premise", re.sub(r"<[^>]+>", "", page))
            self.assertIn(f'derivation.html?name={name}"', page)
            self.assertGreater(os.path.getsize(os.path.join(SITE_DIR, "MKTD1A", "proofs", name + ".json")), 500)
        # Nothing on the pages of the entries is a postulate of the old kind.
        self.assertNotIn("Unchecked Pedestal Schema", mtxt)
        self.assertIn("stm_meta_conecessitation", mtxt)

        for dep_rel in [
            "embedding_anti.html",
        ]:
            dep_path = os.path.join(SITE_DIR, dep_rel)
            with open(dep_path, "r", encoding="utf-8") as f:
                dtxt = f.read()
            self.assertIn("(deprecated)", dtxt, f"{dep_rel} missing (deprecated) marker")
            self.assertIn('href="MKTD1A/entries.html"', dtxt, f"{dep_rel} missing link to the current entries page")


if __name__ == "__main__":
    unittest.main()
