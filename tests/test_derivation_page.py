"""js/derivation.js draws a derivation of MKTD1A from its data: the sort of a part decides its link, never its characters."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest

SITE = Path(__file__).resolve().parents[1]
NODE = shutil.which("node") or "/botworkspace/installed/bin/node"
SCRIPT = """
await import(process.argv[1] + '/tests/dom_for_node.mjs');
const { drawDerivation } = await import(process.argv[1] + '/js/derivation.js');
let input = '';
for await (const chunk of process.stdin) input += chunk;
process.stdout.write(JSON.stringify(JSON.parse(input).map(d => drawDerivation(d).outerHTML)));
"""


def draw(derivations):
    result = subprocess.run([NODE, "--input-type=module", "-e", SCRIPT, str(SITE)], input=json.dumps(derivations),
                            capture_output=True, text=True, timeout=100)
    if result.returncode:
        raise AssertionError(result.stderr[-2000:])
    return json.loads(result.stdout)


@unittest.skipUnless(Path(NODE).exists(), "node is not installed")
class DerivationPage(unittest.TestCase):
    def test_lines(self):
        """Names stand among the steps; a number is the k-th name of the file, -k the same where brackets are needed."""
        html = draw([{"postulates": [], "lines": [
            {"formula": "A∧B"},
            {"context": ["[", 1, "]"]},
            {"rule": "PIdent_prf", "sequent": ["T", [2], [-1, "⟶C"]]},
            {"term": "{x|x=x}"},
            {"formula": [3, "=y"]},
            {"alias": "Cut", "premises": [1, "thm_x"], "sequent": ["T", "[]", ["f(", 4, ",", 3, ")"]]}]}])[0]
        lines = ['id="f1">§1 = <code>A∧B</code>',
                 'id="ctx-1">Γ<sub>1</sub> = <code>[<a href="#f1">§1</a>]</code>',
                 '<code>(T,<a href="#ctx-1">Γ<sub>1</sub></a>'
                 '<a href="symbols/turnstile-derivability.html">⊢</a><a href="#f1">§1</a>⟶C)</code>',
                 'id="t1">¶1 = <code>{x|x=x}</code>',
                 'id="f2">§2 = <code><a href="#t1">¶1</a>=y</code>',
                 'id="step-2"><span class="step-number" id="conclusion">2 </span>',
                 '<code>(T,[]<a href="symbols/turnstile-derivability.html">⊢</a>f(<a href="#f2">§2</a>,<a href="#t1">¶1</a>))</code>']
        places = [html.find(line) for line in lines]
        self.assertNotIn(-1, places)
        self.assertEqual(places, sorted(places))

    def test_old_form(self):
        html = draw([{
            "postulates": [], "contexts": ["[A]"],
            "steps": [{"rule": "PIdent_prf", "sequent": ["T", 1, "A"]},
                      {"alias": "Cut", "premises": [1, "thm_x"], "sequent": ["T", "[]", ["f(", 1, ")"]]},
                      {"rule": "PPedestalDef_prf", "definition": "def_x", "sequent": ["T", "[]", "B"]}],
            "formulas": ["B"]}])[0]
        for part in ('id="ctx-1">Γ<sub>1</sub> = <code>[A]</code>',
                     '<a href="proofs/rule_PIdent_prf.html">Ident</a> : <code>(T,<a href="#ctx-1">Γ<sub>1</sub></a>'
                 '<a href="symbols/turnstile-derivability.html">⊢</a>A)</code>',
                     '<a href="proofs/alias_Cut.html">Cut</a> (<a href="#step-1">1</a>, '
                     '<a href="derivation.html?name=thm_x#conclusion">thm_x</a>)',
                     '<code>(T,[]<a href="symbols/turnstile-derivability.html">⊢</a>f(<a href="#f1">§1</a>))</code>',
                     '<a href="proofs/rule_PPedestalDef_prf.html">PedestalDef</a> <a href="definitions/def_x.html">def_x</a>',
                     'id="step-3"><span class="step-number" id="conclusion">3 </span>',
                     'id="f1">§1 = <code>B</code>'):
            self.assertIn(part, html)

    def test_text_is_never_a_link(self):
        """A text that looks like a name, a number, a link or a tag is shown character by character."""
        for text in ("Γ1", "C1", "§1", "1", "thm_x", "<a href='#step-1'>1</a>", "&lt;", "T,Γ1⊢§1"):
            with self.subTest(text=text):
                html = draw([{"postulates": [], "lines": [
                    {"rule": "PIdent_prf", "sequent": [text, text, [text]]}]}])[0]
                code = re.search(r"<code>(.*)</code>", html)[1].replace('<a href="symbols/turnstile-derivability.html">⊢</a>', "⊢")
                self.assertNotIn("<", code)
                shown = code.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
                self.assertEqual(shown, f"({text},{text}⊢{text})")


if __name__ == "__main__":
    unittest.main()
