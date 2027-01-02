"""The page try/, where a reader writes a proof in the browser: the checker accepts the examples and refuses wrong steps at the right place,
and the page shows it."""
import functools
import http.server
import json
import shutil
import subprocess
import threading
import unittest
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = Path(__file__).resolve().parents[1]

NODE = r"""
const fs = require("fs"), zlib = require("zlib"), path = require("path"), folder = process.argv[1];
const { CheckerHost } = require(path.join(folder, "checker_host.js")), { Examiner, asFile, inAscii, inSigns } = require(path.join(folder, "proof_text.js"));
const module_ = new WebAssembly.Module(fs.readFileSync(path.join(folder, "checker.wasm")));
const library = new Uint8Array(zlib.gunzipSync(fs.readFileSync(path.join(folder, "library.bin.gz"))));
const about = JSON.parse(fs.readFileSync(path.join(folder, "checker.json"), "utf8"));
const examiner = new Examiner(() => new CheckerHost(module_).restore(library), about);
console.log(JSON.stringify(JSON.parse(fs.readFileSync(0, "utf8")).map(([source, cursor]) => ({
  ...examiner.examine(source, cursor < 0 ? source.length : cursor), file: asFile(source, about.signs), signs: inSigns(inAscii(source, about.signs), about.signs) }))));
"""

FIRST = """lemma one : ∀x A B. A ⊆ B ⟶ x ∈ A ⟶ x ∈ B   # proof; of nothing
proof
  take x A B; assume p m;
  show x∈B by subE p m;
qed;
"""
SECOND = "lemma two : ∀A. A ⊆ A\nproof\n  take A;\n  have r : ∀x. x ∈ A ⟶ x ∈ A proof take x; assume m; show by m; qed;\n  show by subI r;\nqed;\n"


@unittest.skipUnless(shutil.which("node"), "requires node")
class TestChecker(unittest.TestCase):
    def examine(self, *questions):
        result = subprocess.run(["node", "-e", NODE, str(ROOT / "try")], input=json.dumps(questions), capture_output=True, encoding="utf-8", timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def states(self, answer):
        return [(v["name"], v["state"]) for v in answer["verdicts"]]

    def test_right_proofs(self):
        whole, edited = self.examine([FIRST + SECOND, 0], [FIRST + SECOND.replace("by m;", "by r;"), 0])
        self.assertEqual(self.states(whole), [("one", "checked"), ("two", "checked")])
        self.assertEqual(whole["verdicts"][0]["statement"], "∀x A B. A ⊆ B ⟶ x ∈ A ⟶ x ∈ B")
        self.assertEqual(self.states(edited), [("one", "checked"), ("two", "refused")])

    def test_the_first_wrong_step_is_named(self):
        source = FIRST + SECOND.replace("show by subI r", "show A ⊆ A by r")
        verdict = self.examine([source, 0])[0]["verdicts"][1]
        self.assertEqual(source[verdict["at"]:verdict["to"]], "show A ⊆ A by r;")
        self.assertEqual(verdict["formulas"], [["expected", "A ⊆ A"], ["found", "∀x. x ∈ A ⟶ x ∈ A"]])

    def test_what_is_erased_cannot_be_cited(self):
        cites = "lemma three : ∀x A B. A ⊆ B ⟶ x ∈ A ⟶ x ∈ B\nproof\n  take x A B; show by one [x, A, B];\nqed;\n"
        answers = self.examine([FIRST + cites, 0], [cites, 0], [FIRST.replace("subE p m", "m") + cites, 0], [FIRST + cites, 0])
        self.assertEqual([self.states(a)[-1][1] for a in answers], ["checked", "refused", "refused", "checked"])

    def test_no_false_lemma(self):
        for source in ["lemma f : ⊥\nproof\n  show by top;\nqed;\n", "lemma f : ⊥\nproof\nqed;\n", "lemma f : ⊥\nproof\n  show by f;\nqed;\n"]:
            self.assertNotIn("checked", [state for _, state in self.states(self.examine([source, 0])[0])], source)

    def test_an_open_proof(self):
        source = "lemma one : ∀x A B. A ⊆ B ⟶ x ∈ A ⟶ x ∈ B proof\n  take x A B;\n  assume p m;\n  show x ∈"
        answer = self.examine([source, -1])[0]
        self.assertEqual(self.states(answer), [("one", "open")])
        self.assertEqual((answer["situation"]["facts"], answer["situation"]["goal"]), ([["p", "A ⊆ B"], ["m", "x ∈ A"]], "x ∈ B"))

    def test_signs(self):
        answer = self.examine(["∀x. ¬x∈A∧(A ⊆ B ∨ ⊥) ⟶ x ∈ ∅", 0])[0]
        self.assertEqual(answer["file"], "theory MKTD1A;\n\nforall x. ~ x in A /\\ (A c= B \\/ Bot) --> x in 0")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


@unittest.skipUnless(sync_playwright, "requires Playwright with Chromium")
class TestPage(unittest.TestCase):
    def test_a_proof_is_written(self):
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(f"http://127.0.0.1:{server.server_port}/try/index.html")
            state = page.locator("#state")

            def wait(words):
                page.wait_for_function("words => document.getElementById('state').textContent.startsWith(words)", arg=words, timeout=20000)
            wait("Every step so far")
            for example, words in [("russell", "The proof is accepted"), ("wrong", "One step is refused"), ("inclusion", "The proof is accepted"), ("begin", "Every step so far")]:
                page.select_option("#example", example)
                wait(words)
            page.locator("#text").press("Control+End")
            page.keyboard.type("  have k : x in B by subE p m;\n  show by subE q k;\nqed;")
            wait("All 2 proofs are accepted")
            page.keyboard.press("Control+Home")
            page.keyboard.press("Enter")
            page.keyboard.press("ArrowUp")
            page.keyboard.type("lemma t : ")
            page.click("#signs button >> nth=0")
            self.assertTrue(page.input_value("#text").startswith("lemma t : ∀"))
            self.assertEqual(errors, [])
            self.assertTrue(state.is_visible())
            browser.close()


if __name__ == "__main__":
    unittest.main()
