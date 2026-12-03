import importlib.util
from pathlib import Path
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "tools/render_prover_docs.py"
spec = importlib.util.spec_from_file_location("render_prover_docs", TOOL)
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


class ProverDocRendering(unittest.TestCase):
    def test_math_links_code_and_provenance(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "docs").mkdir()
            source = root / "docs" / "BOOTSTRAP.md"
            source.write_text("# A & B\n\n$x_i \\to x_j$\n\n"
                              "[contract](COMPUTATION_CONTRACT.md#reading-a-computed-result) "
                              "[facts](../FACTBOOK.md)\n\n```text\n<not-an-element>\n```\n")
            output = renderer.render(source, root, renderer.DEFAULT_PAGES, "revision123")
            self.assertIn("<title>A &amp; B</title>", output)
            self.assertIn("$x_i \\to x_j$", output)
            self.assertNotIn("<em>i", output)
            self.assertIn('href="COMPUTATION_CONTRACT.html#reading-a-computed-result"', output)
            self.assertIn("https://github.com/georgydunaev/set_theory_prover/blob/main/FACTBOOK.md", output)
            self.assertIn("&lt;not-an-element&gt;", output)
            self.assertIn("Source revision: revision123", output)
            self.assertIn("Source SHA256:", output)


if __name__ == "__main__":
    unittest.main()
