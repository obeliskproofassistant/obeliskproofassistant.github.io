"""js/formula_display.js finds the formulas in the comment of an outline (formulaParts), which are not green."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
NODE = shutil.which("node") or "/botworkspace/installed/bin/node"
SCRIPT = """
const text = require('fs').readFileSync(process.argv[1], 'utf8');
const part = text.slice(text.indexOf('const SIGN'), text.indexOf('for (const comment of'));
const formulaParts = new Function(part + 'return formulaParts;')();
const lines = JSON.parse(require('fs').readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(lines.map(line => formulaParts(line.replace(/[{}]/g, '')).map(([t, f]) => f ? `{${t}}` : t).join(''))));
"""
# a formula stands in braces
LINES = ["# {x <= y} gives {x + z <= y + z}", "# {T(x, y) = <x, y>}, for {x} and {y} in {R^2}.", "# A set with a lower bound, and {A} is a set.",
         "# the square root of {a}", "# {isSet} and {by_cases}, see order.obt.", "# Proposition 7.2.2 (e) of C. Baer, version of 2023.",
         "# - (em : ExcludedMiddle): in MKTD3 it is a theorem.", '# "{x} divides {y}"', "# it is distributive over the sum.",
         "# an explicit proof of {a ⟶ ¬¬a} from axioms", "# {¬e} and {φ[t/x]}, if {⟨a, b⟩ ∈ r}", "# for each {a} where {x} is free, a set {a} and a proof: '{a} is provable'", "# Example: {2 · 3 = 6}, and {n ↦ f(n)}", "# the names {m₀}, …, {mₙ₋₁}", "# see Section 1.3 and Proposition 3", "# Proposition 3(i) for PA: {n}, and Proposition 2 (i): a proof"]


class CommentFormulas(unittest.TestCase):
    def test_formulas(self):
        run = subprocess.run([NODE, "-e", SCRIPT, str(SITE / "js/formula_display.js")], input=json.dumps(LINES), text=True, capture_output=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout), LINES)


if __name__ == "__main__":
    unittest.main()
