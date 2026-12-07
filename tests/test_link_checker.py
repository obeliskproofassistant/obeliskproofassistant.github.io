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

    def test_outline_name_must_link_to_its_own_page(self):
        outline = "generated/MKTD1/outline_mktd1"
        self.write("generated/outline_mktd1.txt", "3.10   Thm thm_extensionality\n")
        self.assertIn("missing HTML outline", [e[2] for e in self.report()["errors"]])
        self.write("generated/MKTD1/theorems/thm_extensionality.html", "statement")
        self.write(outline + ".html", '<span class="ol-name">thm_extensionality</span>')
        self.assertFalse(self.report()["ok"])
        self.write(outline + ".html", '<a class="ol-name" href="theorems/thm_extensionality.html">'
                                     'thm_extensionality</a>')
        self.assertTrue(self.report()["ok"])

    def test_mktd2_record_and_context_can_share_a_name(self):
        outline = "generated/MKTD2/outline_mktd2"
        name = "axm_extensionality"
        self.write("generated/outline_mktd2.txt", f"NBG-001  Axm {name}\nP.1  Axm {name}\n")
        tags = []
        for namespace in ("axioms", "context"):
            page = f"{namespace}/{name}.html"
            self.write("generated/MKTD2/" + page, name)
            tags.append(f'<a class="ol-name" href="{page}">{name}</a>')
        self.write(outline + ".html", "".join(tags))
        self.assertTrue(self.report()["ok"])
        self.write(outline + ".html", tags[0] * 2)
        self.assertIn("duplicate outline destination", [e[2] for e in self.report()["errors"]])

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
        self.write("generated/MKTD1/sections/sec-1.html", '<h1>Logic</h1>')
        self.assertTrue(self.report()["ok"])

    def test_unknown_dynamic_text_target_is_not_silently_certified(self):
        self.write("index.html", '<button onclick="scrollToText(\'unknown\')">go</button>')
        self.assertFalse(self.report()["ok"])


if __name__ == "__main__":
    unittest.main()
