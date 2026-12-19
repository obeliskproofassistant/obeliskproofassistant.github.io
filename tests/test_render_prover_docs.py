import importlib.util
import json
import sys
from pathlib import Path
import tempfile
import subprocess
import unittest

TOOL = Path(__file__).resolve().parents[1] / "tools/render_prover_docs.py"
spec = importlib.util.spec_from_file_location("render_prover_docs", TOOL)
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


class ProverDocRendering(unittest.TestCase):
    def test_revision_distinguishes_clean_modified_staged_and_untracked_sources(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            def git(*args):
                return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.DEVNULL, text=True).strip()
            git("init")
            source = root / "doc.md"
            source.write_text("# Original\n")
            git("add", "doc.md")
            git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                "-c", "commit.gpgsign=false", "commit", "-m", "Fixture")
            self.assertFalse(renderer.source_modified(root, source))
            # Unrelated edits do not make a committed document look modified.
            (root / "other.md").write_text("untracked")
            self.assertFalse(renderer.source_modified(root, source))
            source.write_text("# Edited\n")
            self.assertTrue(renderer.source_modified(root, source))
            git("add", "doc.md")
            self.assertTrue(renderer.source_modified(root, source))
            self.assertTrue(renderer.source_modified(root, root / "other.md"))

    def test_only_the_manifest_changes_after_an_unrelated_commit(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            docs, output = root / "docs", root / "out"
            docs.mkdir()
            for relative in renderer.PAGE_SOURCES:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("# " + path.stem + "\n")
            def git(*args):
                return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()
            git("init", "-q")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.invalid")
            git("add", "docs", "formal")
            git("commit", "-qm", "Documentation")
            def build():
                subprocess.run([sys.executable, str(TOOL), "--prover", str(root), "--output", str(output)],
                               stdout=subprocess.DEVNULL, check=True)
                return {p.name: p.read_bytes() for p in output.iterdir()}
            first = build()
            git("commit", "-qm", "Unrelated revision", "--allow-empty")
            second = build()
            self.assertEqual({name for name in first if first[name] != second[name]}, {"BUILD.json"})
            manifest = json.loads(second["BUILD.json"])
            self.assertEqual(manifest["commit"], git("rev-parse", "HEAD"))
            source = docs / "reference/bootstrap/BOOTSTRAP.md"
            source.write_text("# Changed\n")
            third = build()
            self.assertEqual({name for name in second if second[name] != third[name]},
                             {"BUILD.json", "BOOTSTRAP.html"})
            self.assertTrue(json.loads(third["BUILD.json"])["sources"]["docs/reference/bootstrap/BOOTSTRAP.md"]["working_tree"])

    def test_math_links_code_and_provenance(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "docs/reference/bootstrap/BOOTSTRAP.md"
            source.parent.mkdir(parents=True)
            source.write_text("# A & B\n\n$x_i \\to x_j$\n\n"
                              "[contract](COMPUTATION_CONTRACT.md#reading-a-computed-result) "
                              "[facts](../../../FACTBOOK.md)\n\n```text\n<not-an-element>\n```\n")
            output = renderer.render(source, root, renderer.PAGE_SOURCES, source.read_text())
            self.assertIn("<title>A &amp; B</title>", output)
            self.assertIn("$x_i \\to x_j$", output)
            self.assertNotIn("<em>i", output)
            self.assertIn('href="COMPUTATION_CONTRACT.html#reading-a-computed-result"', output)
            self.assertIn('<span title="FACTBOOK.md">facts</span>', output)
            self.assertNotIn("github.com/georgydunaev/set_theory_prover", output)
            self.assertIn("&lt;not-an-element&gt;", output)
            self.assertIn('href="BUILD.json"', output)


if __name__ == "__main__":
    unittest.main()
