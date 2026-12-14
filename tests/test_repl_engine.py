"""The checker of the interactive page (js/obelisk_engine.js), run in Node: false statements whose
"proofs" confuse variables are refused, and the same arguments with correct variables are accepted."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parent.parent / "js" / "obelisk_engine.js"

# read the engine as the page does, then compile each source in a new session
RUN = """
const vm = require('vm'), fs = require('fs'), page = {};
vm.runInNewContext(fs.readFileSync(process.argv[1], 'utf8'), { window: page, console, performance });
const sources = JSON.parse(fs.readFileSync(0, 'utf8')) || Object.values(page.OBELISK_PRESETS).map(p => p.source);
const categories = Object.values(page.OBELISK_PRESETS).map(p => p.category);
const results = sources.map(source => {
  const engine = new page.ObeliskNBGCompiler();
  const r = engine.compileSource(source, engine.initialSession());
  return [r.status, r.error];
});
console.log(JSON.stringify({ results, categories }));
"""

# why a proof is wrong, statement, proof
FALSE = [
    ("Lam over a variable of a hypothesis", "forall (A:Class). forall (x:Class). x = A",
     "Lam (A:Class) => tapp(Lam (x:Class) => fn (h : x = A) => Lam (x:Class) => h, A) refl(A)"),
    ("unpack with a name that is in use", "forall (B:Class). (exists (x:Class). x in B) -> forall (x:Class). x in B",
     "Lam (B:Class) => fn (e : exists (x:Class). x in B) => Lam (x:Class) => unpack e as (x, h) in h"),
    ("a class with the name of a set", "(forall (x:Set). Set(x)) -> forall (x:Set). forall (x:Class). Set(x)",
     "fn (h : forall (x:Set). Set(x)) => Lam (x:Set) => Lam (x:Class) => tapp(h, x)"),
    ("a quantifier captures the argument", "(forall (x:Class). exists (y:Class). y in x) -> forall (y:Class). exists (z:Class). z in z",
     "fn (h : forall (x:Class). exists (y:Class). y in x) => Lam (y:Class) => tapp(h, y)"),
    ("a class term captures the argument", "(forall (x:Class). { y | y in x } = x) -> forall (y:Class). { z | z in z } = y",
     "fn (h : forall (x:Class). { y | y in x } = x) => Lam (y:Class) => tapp(h, y)"),
    ("ext captures the class z", "forall (z:Class). forall (B:Class). (forall (u:Class). ((u in u) <-> (u in B))) -> z = B",
     "Lam (z:Class) => Lam (B:Class) => ext(z, B)"),
]
TRUE = [
    ("Lam", "forall (A:Class). forall (x:Class). x = A -> x = A", "Lam (A:Class) => Lam (x:Class) => fn (h : x = A) => h"),
    ("Lam twice with one name", "forall (x:Class). forall (x:Class). x = x", "Lam (x:Class) => Lam (x:Class) => refl(x)"),
    ("unpack", "forall (B:Class). (exists (x:Class). x in B) -> exists (y:Class). y in B",
     "Lam (B:Class) => fn (e : exists (x:Class). x in B) => unpack e as (x, h) in pack(x, h, exists (y:Class). y in B)"),
    ("tapp renames a quantifier", "(forall (x:Class). exists (y:Class). y in x) -> forall (y:Class). exists (z:Class). z in y",
     "fn (h : forall (x:Class). exists (y:Class). y in x) => Lam (y:Class) => tapp(h, y)"),
    ("ext for a class z", "forall (z:Class). forall (B:Class). (forall (u:Class). ((u in z) <-> (u in B))) -> z = B",
     "Lam (z:Class) => Lam (B:Class) => ext(z, B)"),
]


def run(sources):
    r = subprocess.run(["node", "-e", RUN, str(ENGINE)], input=json.dumps(sources), capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-2000:])
    return json.loads(r.stdout)


def statuses(cases):
    return run(["theory MK_Impredicative;\ntheorem t : %s = %s;" % (s, p) for _, s, p in cases])["results"]


@unittest.skipUnless(shutil.which("node"), "Node is not installed")
class TestReplEngine(unittest.TestCase):
    def test_false_statements_are_refused(self):
        for (why, _, _), (status, error) in zip(FALSE, statuses(FALSE)):
            with self.subTest(why):
                self.assertEqual(status, "REJECTED")
                self.assertIn("TypeError", error)       # refused by the rules, not by the parser

    def test_true_statements_are_accepted(self):
        for (what, _, _), (status, error) in zip(TRUE, statuses(TRUE)):
            with self.subTest(what):
                self.assertEqual(status, "COMPILED", error)

    def test_presets(self):
        answer = run(None)
        for (status, error), category in zip(answer["results"], answer["categories"]):
            self.assertEqual(status, "REJECTED" if category == "FALSE_REJECTED" else "COMPILED", error)


if __name__ == "__main__":
    unittest.main()
