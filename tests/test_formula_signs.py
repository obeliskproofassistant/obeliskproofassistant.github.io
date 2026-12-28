"""js/formula_display.js gives the ASCII form of a formula the links of its Unicode form (linkAscii)."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest

SITE = Path(__file__).resolve().parents[1]
NODE = shutil.which("node") or "/botworkspace/installed/bin/node"
# An element is written [tag, attributes, child, ...]. The script of the site runs on this page as in a browser.
SCRIPT = """
import { readFileSync } from 'node:fs';
import { runInThisContext } from 'node:vm';
await import(process.argv[1] + '/tests/dom_for_node.mjs');
let input = '';
for await (const chunk of process.stdin) input += chunk;
const build = part => {
  if (typeof part === 'string') return part;
  const [tag, attributes, ...children] = part;
  const element = document.createElement(tag);
  for (const name in attributes) element.setAttribute(name, attributes[name]);
  element.append(...children.map(build));
  return element;
};
const page = build(['body', {}, ...JSON.parse(input)]);
const errors = [];
console.error = text => errors.push(text);
globalThis.window = globalThis;
globalThis.self = globalThis.top = globalThis;
Object.assign(document, {
  currentScript: { src: 'https://site/js/formula_display.js' },
  addEventListener() {},
  querySelector: () => null,  // no page of an entry: the script adds no buttons
  querySelectorAll: selector => page.querySelectorAll(selector),
  getElementById: id => page.querySelectorAll('[id]').find(element => element.id === id) ?? null,
});
runInThisContext(readFileSync(process.argv[1] + '/js/formula_display.js', 'utf8'));
process.stdout.write(JSON.stringify([page.children.map(child => child.outerHTML), errors]));
"""

# λ(x:Set). x ≡ x, as program/mktd3/site/formula_signs.ML of set_theory_prover writes it
SIGNS = ["span", {"id": "signs-0"},
         ["a", {"href": "../symbols/lambda-binder.html", "title": "function", "data-ascii": "fun "}, "λ"],
         "(", ["span", {"id": "term-binding-0"}, "x"], ":Set). ",
         ["a", {"href": "#term-binding-0"}, "x"], " ", ["span", {"data-ascii": "==="}, "≡"], " ",
         ["a", {"href": "#term-binding-0"}, "x"]]
ASCII = "fun (x:Set). x === x"


def show(*parts):
    result = subprocess.run([NODE, "--input-type=module", "-e", SCRIPT, str(SITE)], input=json.dumps(parts),
                            capture_output=True, text=True, timeout=100)
    if result.returncode:
        raise AssertionError(result.stderr[-2000:])
    return json.loads(result.stdout)


@unittest.skipUnless(Path(NODE).exists(), "node is not installed")
class FormulaSigns(unittest.TestCase):
    def test_copy_has_text_links_and_own_ids(self):
        (_, slot), errors = show(SIGNS, ["span", {"data-signs": "signs-0"}, ASCII])
        self.assertEqual(errors, [])
        self.assertEqual(slot, '<span data-signs="signs-0">'
                         '<a href="../symbols/lambda-binder.html" title="function" data-ascii="fun ">fun </a>'
                         '(<span id="term-binding-0-ascii">x</span>:Set). '
                         '<a href="#term-binding-0-ascii">x</a> <span data-ascii="===">===</span> '
                         '<a href="#term-binding-0-ascii">x</a></span>')

    def test_unicode_form_is_unchanged(self):
        (alone,), _ = show(SIGNS)
        (signs, _), _ = show(SIGNS, ["span", {"data-signs": "signs-0"}, ASCII])
        self.assertEqual(signs, alone)

    def test_slot_with_another_text_keeps_it(self):
        other = ["span", {"data-signs": "signs-0"}, "fun (y:Set). y === y"]
        (_, wrong, right), errors = show(SIGNS, other, ["span", {"data-signs": "signs-0"}, ASCII])
        self.assertEqual(wrong, '<span data-signs="signs-0">fun (y:Set). y === y</span>')
        self.assertEqual(errors, ["the ASCII form differs from its signs"])
        self.assertIn('href="#term-binding-0-ascii"', right)  # the next slot still gets its links


if __name__ == "__main__":
    unittest.main()
