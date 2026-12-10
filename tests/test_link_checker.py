"""Small site fixtures for URL resolution and anchor validation."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "check_html_links", Path(__file__).resolve().parents[1] / "tools/check_html_links.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class LinkCheckerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def report(self):
        return checker.run_verification(self.root)

    def outline(self, system, html):
        """Store MKTDn/MKTDn_outline.html and publish it as the symlink MKTDn/outline.html."""
        self.write(f"{system}/{system}_outline.html", html)
        link = self.root / system / "outline.html"
        if not link.is_symlink():
            link.symlink_to(f"{system}_outline.html")

    def test_outline_name_must_link_to_its_own_page(self):
        self.write("generated/MKTD1_outline.txt", "1      Thm thm_outline_example\n")
        self.assertIn("missing HTML outline", [e[2] for e in self.report()["errors"]])
        self.write("MKTD1/theorems/thm_outline_example.html", "statement")
        self.outline("MKTD1", '<span class="ol-name">thm_outline_example</span>')
        self.assertFalse(self.report()["ok"])
        self.outline("MKTD1", '<a class="ol-name" href="theorems/thm_outline_example.html">'
                              'thm_outline_example</a>')
        self.assertTrue(self.report()["ok"], self.report())

    def test_mktd3_record_and_context_can_share_a_name(self):
        name = "axm_extensionality"
        self.write("generated/MKTD3_outline.txt", f"1  Axm {name}\n2  Axm {name}\n")
        page = f"axioms/{name}.html"
        self.write("MKTD3/" + page, name)
        tag = f'<a class="ol-name" href="{page}">{name}</a>'
        self.outline("MKTD3", tag * 2)
        self.assertTrue(self.report()["ok"], self.report())
        self.outline("MKTD3", tag + tag.replace("axioms/", "context/"))
        self.assertFalse(self.report()["ok"])

    def test_schema_rows_and_short_names(self):
        name = "thm_forall_inst"
        self.write("generated/MKTD2_outline.txt", f"1  Thm Schema {name}\n")
        self.write(f"MKTD2/theorems/{name}.html", name)
        self.outline("MKTD2", f'<a class="ol-name" href="theorems/{name}.html">{name}</a>')
        self.assertTrue(self.report()["ok"], self.report())
        self.write("MKTD2/entries.html", "stored under its short name")
        self.assertIn("top page stored under its short name", [e[2] for e in self.report()["errors"]])

    def test_mktd1_variables_and_definition_schemata(self):
        rows = [("Notation", "typing-colon", "symbols"), ("Metavar", "formula-metavariables", "symbols"),
                ("Var", "variables", "symbols"), ("Param", "theory-wau", "symbols"),
                ("Def Schema", "def_exists_unique_binder", "definitions")]
        plain, links = [], []
        for position, (kind, name, directory) in enumerate(rows, 1):
            href = f"{directory}/{name}.html"
            self.write("MKTD1/" + href, name)
            plain.append(f"{position}  {kind} {name}\n")
            links.append(f'<a class="ol-name" href="{href}">{name}</a>')
        self.write("generated/MKTD1_outline.txt", "".join(plain))
        self.outline("MKTD1", "".join(links))
        self.assertTrue(self.report()["ok"], self.report())

    def test_symbol_rows_with_notation_and_comments(self):
        """Symb rows count; their Notation lines and '#' comments are not rows (2026-12-09)."""
        self.write("generated/MKTD1_outline.txt",
                   "1      Symb In : Class \u00d7 Class \u2192 Fm\n"
                   "       Notation In   x \u2208 y\n"
                   "         # membership: the only primitive predicate\n"
                   "2      Thm thm_outline_example\n")
        self.write("MKTD1/theorems/thm_outline_example.html", "statement")
        self.write("MKTD1/symbols/in-pred.html", "membership")
        symbol = '<a class="ol-name" href="symbols/in-pred.html">In</a>'
        theorem = '<a class="ol-name" href="theorems/thm_outline_example.html">thm_outline_example</a>'
        self.outline("MKTD1", symbol + "Notation In" + theorem)
        self.assertTrue(self.report()["ok"], self.report())
        plain = self.root / "generated/MKTD1_outline.txt"
        plain.write_text(plain.read_text().replace("2      Thm", "3      Thm"))
        self.assertIn("expected outline position 2, found 3", [e[2] for e in self.report()["errors"]])
        self.outline("MKTD1", theorem)  # the symbol row has no name link
        self.assertFalse(self.report()["ok"])

    def test_single_double_unquoted_attributes_and_anchors(self):
        self.write("index.html", """<a href='other.html#yes'>one</a>
          <a href="other.html#old">two</a><a href=other.html#yes>three</a>
          <a href='#local'>self</a><h2 id=local>Heading</h2>""")
        self.write("other.html", '<h2 id="yes">yes</h2><a name="old"></a>')
        report = self.report()
        self.assertTrue(report["ok"], report)
        self.assertEqual(report["checked_anchors"], 4)

    def test_missing_file_and_missing_anchor_are_distinct(self):
        self.write("index.html", '<a href="absent.html">file</a><a href="#no">anchor</a>')
        self.assertEqual({e[2] for e in self.report()["errors"]}, {"missing file", "missing anchor"})

    def test_percent_encoding_entities_query_and_directory_index(self):
        self.write("index.html", """<a href='/sub/'>directory</a>
          <a href='a%20b.html?q=x&amp;p=y#caf%C3%A9'>encoded</a>""")
        self.write("a b.html", '<h1 id="café">target</h1>')
        self.write("sub/index.html", '<a href="../a%20b.html#caf%C3%A9">back</a>')
        self.assertTrue(self.report()["ok"], self.report())

    def test_external_links_and_pdf_fragments(self):
        self.write("index.html", """<a href='https://example.invalid/#missing'>external</a>
          <img src='//example.invalid/a.png'><a href='mailto:a@b'>mail</a>
          <img src='data:image/png;base64,a'><a href='book.pdf#page=2'>pdf</a>""")
        self.write("book.pdf", "test placeholder")
        self.assertTrue(self.report()["ok"])
        self.assertEqual(self.report()["checked_local_references"], 1)

    def test_text_fragment_is_not_an_id_but_preceding_id_is(self):
        self.write("index.html", """<h1 id='exists'>hi</h1>
          <a href='#:~:text=hi'>text</a><a href='#exists:~:text=hi'>both</a>
          <a href='#missing:~:text=hi'>bad</a>""")
        report = self.report()
        self.assertEqual(report["checked_anchors"], 2)
        self.assertEqual(report["errors"], [("index.html", "#missing:~:text=hi", "missing anchor")])

    def test_archives_and_script_strings_are_not_scanned(self):
        self.write("frozen/old.html", '<a href="gone.html">gone</a>')
        self.write("archive/old.html", '<a href="gone.html">gone</a>')
        self.write("index.html", '<script>const x = \'<a href="dynamic.html">\';</script>')
        self.assertTrue(self.report()["ok"])

    def test_file_urls_and_paths_outside_site_are_rejected(self):
        self.write("index.html", '<a href="file:///tmp/a">file</a><a href="../outside">escape</a>')
        self.assertEqual(len(self.report()["errors"]), 2)

    def test_section_button_requires_generated_section(self):
        self.write("embedding.html", '<button onclick="scrollToText(\'1. Logic\')">go</button>')
        self.assertEqual(len(self.report()["scroll_to_text_errors"]), 1)
        self.write("MKTD1/sections/sec-1.html", '<h1>Logic</h1>')
        self.assertTrue(self.report()["ok"])

    def test_unknown_dynamic_text_target_is_not_silently_certified(self):
        self.write("index.html", '<button onclick="scrollToText(\'unknown\')">go</button>')
        self.assertFalse(self.report()["ok"])


if __name__ == "__main__":
    unittest.main()
