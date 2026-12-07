"""Markdown must preserve complete formulas for MathJax, including display math."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "tools/render_prover_docs.py"
spec = importlib.util.spec_from_file_location("prover_math_renderer", TOOL)
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


class ProverMathRendering(unittest.TestCase):
    def test_inline_display_multiline_and_code(self):
        formulas = [r"$x_i \in A$", r"$$\operatorname{Eval}_{A}(x) = x_i$$",
                    "$$\\forall x \\in A,\n\\operatorname{Eval}(x) = x_i$$"]
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "sample.md"
            source.write_text("# Math\n\n" + "\n\n".join(formulas) +
                              '\n\n`$$source_code$$`\n\n```text\n$$source_code$$\n```\n')
            output = renderer.render(source, root, [], source.read_text())
        for formula in formulas:
            self.assertIn('<span class="math">' + formula + '</span>', output)
        self.assertNotIn('$<span', output)
        self.assertNotIn('<em>', output)
        self.assertIn('<code>$$source_code$$</code>', output)
        self.assertIn('<code class="language-text">$$source_code$$', output)


if __name__ == "__main__":
    unittest.main()
