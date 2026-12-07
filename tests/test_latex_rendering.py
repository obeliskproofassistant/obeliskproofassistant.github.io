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


class TestLatexRendering(unittest.TestCase):
    def test_theory_database_has_no_double_escaped_latex(self):
        with open(DB_PATH, "r", encoding="utf-8") as f:
            db = json.load(f)

        offenders = []

        def check_obj(obj, path=""):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    check_obj(v, f"{path}.{k}")
            elif isinstance(obj, list):
                for i, v in enumerate(obj):
                    check_obj(v, f"{path}[{i}]")
            elif isinstance(obj, str) and "latex" in path.lower():
                if DOUBLE_BACKSLASH_CMD_RE.search(obj):
                    offenders.append((path, obj))

        check_obj(db)
        self.assertEqual(
            offenders,
            [],
            f"Found double-escaped LaTeX commands in generated/theory_db.json: {offenders[:5]}",
        )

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
            body_no_code_1 = re.sub(r"<(code|pre)\b[^>]*>.*?</\1>", "", body, flags=re.S | re.I)
            dbl = DOUBLE_BACKSLASH_CMD_RE.findall(body_no_code_1)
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
                    for ch in blk_unescaped:
                        if ch == "{":
                            depth += 1
                        elif ch == "}":
                            depth -= 1
                        self.assertGreaterEqual(
                            depth, 0, f"{rel} has unbalanced closing brace in math block: {blk}"
                        )
                    self.assertEqual(
                        depth, 0, f"{rel} has unbalanced braces in math block: {blk}"
                    )

            # 4. No stray TeX commands outside math blocks (excluding code/pre blocks)
            body_no_code = re.sub(r"<(code|pre)\b[^>]*>.*?</\1>", "", body, flags=re.S | re.I)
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
                if (r"\(" in c or r"\[" in c) and 'class="language-' not in c
            ]
            self.assertEqual(
                code_with_mathjax,
                [],
                f"{rel} has MathJax delimiters inside <code> tags (skipped by skipHtmlTags): {code_with_mathjax[:5]}",
            )

    def test_entries_html_has_zero_leaked_ansi_escape_codes(self):
        # [WHY] until #8086 this read generated/output.html, a byte-identical copy of mktd1_entries.html
        entries_html = os.path.join(SITE_DIR, "generated/MKTD1", "mktd1_entries.html")
        with open(entries_html, "r", encoding="utf-8") as f:
            txt = f.read()
        self.assertNotIn("\x1b[", txt)
        leaked = re.findall(r"\[(?:0|1)?;\d+m", txt)
        self.assertEqual(
            leaked,
            [],
            f"generated/MKTD1/mktd1_entries.html contains leaked ANSI CSI color codes: {leaked[:10]}",
        )

    def test_embedding_html_wires_mathjax_and_format_toggles(self):
        embedding_html = os.path.join(SITE_DIR, "embedding.html")
        with open(embedding_html, "r", encoding="utf-8") as f:
            txt = f.read()
        self.assertIn("window.MathJax", txt)
        self.assertIn("tex-mml-chtml.js", txt)
        self.assertIn("setFormatMode", txt)
        self.assertIn("typesetPromise", txt)

    def test_four_theory_hierarchy_mu_interpretation_and_deprecated_banners(self):
        entries_html = os.path.join(SITE_DIR, "generated/MKTD1", "mktd1_entries.html")
        with open(entries_html, "r", encoding="utf-8") as f:
            mtxt = f.read()
        # The catalogue's incompleteness entries use F. E has its own symbol page.
        with open(os.path.join(SITE_DIR, "generated/MKTD1", "symbols", "theory-eau.html"),
                  encoding="utf-8") as page:
            self.assertIn(r"\mathcal{E}", page.read())
        self.assertIn(r"\mathcal{F}", mtxt)
        # The typed interpretation notation mu_A is defined on the symbol pages; kernel entry notes
        # in mktd1_entries.html were rewritten (set_theory_prover f9397a9) and no longer repeat it.
        with open(os.path.join(SITE_DIR, "generated/MKTD1/symbols", "index.html"), "r", encoding="utf-8") as f:
            self.assertIn("μ_", f.read())
        for name in ("thm_loeb", "thm_second_incompleteness"):
            with open(os.path.join(SITE_DIR, "generated/MKTD1", "theorems", name + ".html"),
                      encoding="utf-8") as page:
                self.assertIn("Postulated (Unchecked Kernel Schema, Not Derived)", page.read())
        self.assertIn("axm_meta_conecessitation", mtxt)

        for dep_rel in [
            "embedding_anti.html",
            "archive/index.html",
            "archive/manual_polyml_legacy.html",
            "archive/ai_2026_10_30.html",
            "archive/classic_portal.html",
        ]:
            dep_path = os.path.join(SITE_DIR, dep_rel)
            with open(dep_path, "r", encoding="utf-8") as f:
                dtxt = f.read()
            self.assertIn("(deprecated)", dtxt, f"{dep_rel} missing (deprecated) marker")
            self.assertIn("generated/", dtxt, f"{dep_rel} missing link to canonical generated/ replacement")


if __name__ == "__main__":
    unittest.main()
