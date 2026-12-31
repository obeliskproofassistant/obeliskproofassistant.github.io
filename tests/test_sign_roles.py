"""js/formula_display.js gives each sign of a statement of MKTD3 and MKTDS its role, which decides its colour (signRole, variableParts)."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
NODE = shutil.which("node") or "/botworkspace/installed/bin/node"
SCRIPT = """
const text = require('fs').readFileSync(process.argv[1], 'utf8');
const part = text.slice(text.indexOf('function signRole'), text.indexOf('for (const statements of'));
const {signRole, variableParts} = new Function(part + 'return {signRole, variableParts};')();
const [links, texts] = JSON.parse(require('fs').readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify([links.map(link => signRole(...link)),
                                     texts.map(t => variableParts(t).map(([p, v]) => v ? `{${p}}` : p).join(''))]));
"""
ROLES = [("#term-binding-7", "x", "variable"), ("../glossary/math.html#judgement", "⊢", "mark"), ("#el", "(", "mark"),
         ("#Forall.form", "Π", "binder"), ("#Id.form", "=", "relation"), ("#NormedSpace.form", "NormedSpace", "type"),
         ("#LargeType.form", "LargeType_0", "type"), ("#el", "el", "function"), ("#V", "V", "function"), ("#gadd", "+", "function")]
# the signs of MKTDS and of Selector proofs, where a predicate looks like a type and a connective has its own colour
CLASS_ROLES = [("../glossary/mktds.html#metavariable", "P", "variable"), ("../glossary/mktds.html#code-of-a-name", '"Bot"', "literal"), ("#NotFree", "is not free in", "relation"),
               ("#implication", "⟶", "connective"), ("#exists_unique", "∃!", "binder"), ("#isSet", "isSet", "type"), ("#isSet", "set", "binder"),
               ("#class_term", "|", "mark"), ("#membership", "∈", "relation"), ("../MKTDS/outline.html#def_successor", "successor", "function")]
# a variable stands in braces
TEXTS = [", {hE} : ", "{c'} ⊢ (({x_1}", " : type, {A}", "0) := ", "{K}, {E}, {F}"]


class SignRoles(unittest.TestCase):
    def test_roles(self):
        given = [[role[:2] for role in ROLES] + [(*role[:2], True) for role in CLASS_ROLES], [text.replace("{", "").replace("}", "") for text in TEXTS]]
        run = subprocess.run([NODE, "-e", SCRIPT, str(SITE / "js/formula_display.js")], input=json.dumps(given), text=True, capture_output=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout), [[role[2] for role in ROLES + CLASS_ROLES], TEXTS])


if __name__ == "__main__":
    unittest.main()
