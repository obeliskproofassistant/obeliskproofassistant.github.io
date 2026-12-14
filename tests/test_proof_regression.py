#!/usr/bin/env python3
"""Check the published theorem catalogs, formulas, certificates, and links against kernel exports."""

import unittest
import json
import os
from pathlib import Path
import re

SITE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def entry_number(name):
    """The MKTD1 number of an entry, from the order files of set_theory_prover (a sibling clone).

    [WHY] numbers are positions and change when entries are inserted; the test checks that the
    page shows the number the order files give, not a number typed here (2026-12-10)."""
    import sys
    tools = os.path.join(SITE_DIR, "..", "set_theory_prover", "tools")
    if not os.path.isdir(tools):
        raise unittest.SkipTest("set_theory_prover is not a sibling clone")
    sys.path.insert(0, tools)
    import entry_numbers
    return entry_numbers.table()[name]
GENERATED_DB_PATH = os.path.join(SITE_DIR, "generated/theory_db.json")
GENERATED_ENTRIES_PATH = os.path.join(SITE_DIR, "MKTD1/entries.html")

def entry_path(entry):
    group = {"Theorem": "theorems", "Definition": "definitions", "Definition Schema": "definitions", "Inference Rule": "rules",
             "Statement": "statements", "Axiom": "axioms"}[entry["kind"]]
    return f"{group}/{entry['id']}.html"


class TestProofRegression(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with open(GENERATED_DB_PATH, "r", encoding="utf-8") as f:
            cls.gen_db = json.load(f)
        with open(GENERATED_ENTRIES_PATH, "r", encoding="utf-8") as f:
            cls.gen_entries_html = f.read()
        # [WHY] #8217: entries.html is an index of names; the rows are on the section pages
        cls.gen_sections_html = "".join(
            section.read_text(encoding="utf-8")
            for section in sorted(Path(SITE_DIR, "MKTD1/sections").glob("sec-*.html")))
        cls.gen_entries_html += cls.gen_sections_html

    def test_ml_generated_entries_and_db_policy(self):
        """MKTD1/entries.html and generated/theory_db.json must be ML-generated with Unicode default, table-inside-a-table, and algorithmic links for all tokens."""
        self.assertIn("AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND", self.gen_entries_html)
        self.assertIn("mode-unicode", self.gen_entries_html)
        self.assertIn("hide-ansii", self.gen_entries_html)
        self.assertNotIn("mode-membership", self.gen_entries_html)
        self.assertNotIn("Explicit Term Interpretation", self.gen_entries_html)
        self.assertIn('class="external-row"', self.gen_entries_html)
        self.assertIn('class="internal-entity-table"', self.gen_entries_html)
        self.assertIn('class="sym-link"', self.gen_entries_html)
        self.assertIn(r'\href{../symbols/', self.gen_entries_html)
        self.assertIn('id="label-class-comprehension"', self.gen_entries_html)
        for tok in ("𝛂", "𝛃", "⟦", "⟧", "(", ")", "{", "}", "x", "A"):
            self.assertIn(f'>{tok}</a>', self.gen_entries_html, f"Token {tok!r} must be clickable in MKTD1/entries.html")
        theory_e = Path(SITE_DIR, "MKTD1/symbols/theory-eau.html").read_text(encoding="utf-8")
        self.assertIn("Unspecified Elementary Metatheory E in {I\\Sigma_1, PA, T, NBG, MK}", theory_e)
        clean_entries = re.sub(r"<[^>]+>", "", self.gen_entries_html)
        self.assertIn("(∃(K:Class)⊤)", clean_entries)
        for bad in ("∈Class", "∈ Class", "∈Prop", "∈ Prop", "∈Bool", "∈ Bool"):
            self.assertNotIn(bad, clean_entries, f"Forbidden pseudo-membership {bad!r} found in MKTD1/entries.html")
        self.assertGreaterEqual(len(self.gen_db["entries"]), 100)

    def test_retired_duplicate_pages_are_gone(self):
        """#8086 (operator 2026-12-04): each generated page exists once. Retired copies:
        output.html, output.txt, variant1.html, variant1.txt, variant1.md (= mktd1_entries.*),
        the former names manual.html, manual.md, manual.txt, manual_top.html, manual_the_rest.html, variant2.html, variant2.md, variant2.txt (= nbg_library.*),
        data/theory_db_raw.json and data/theory_database.json (= theory_db.json),
        mktd1_entries_body.html (= MKTD1/entries.html without its frame); in proofs/
        entry and lemma pages have canonical names. Only current entry names are published."""
        gen = os.path.join(SITE_DIR, "generated")
        for rel in ("output.html", "output.txt", "variant1.html", "variant1.txt", "variant1.md",
                    "variant2.html", "variant2.md", "variant2.txt",
                    "manual.html", "manual.md", "manual.txt", "manual_top.html", "manual_the_rest.html",
                    "data/theory_db_raw.json", "data/theory_database.json",
                    "mktd1_entries_body.html"):
            self.assertFalse(os.path.exists(os.path.join(gen, rel)), f"generated/{rel} is back")
        # Operator 2026-12-09: the system pages are at the site root (MKTD1/, MKTD2/, MKTD3/).
        self.assertEqual(list(Path(gen).rglob("*.html")), [])
        entry_ids = set(re.findall(r'\bid="([^"]+)"', Path(SITE_DIR, "MKTD1/entries.html").read_text()))
        # Operator 2026-12-09: the statement files are only the book's input, not part of the site.
        self.assertFalse(Path(gen, "latex").exists(), "generated/latex is back on the site")
        latex = Path(SITE_DIR).parent / "foundations" / "generated" / "latex"
        for entry in self.gen_db["entries"]:
            self.assertIn(entry["name"], entry_ids)
            self.assertTrue((latex / (entry["name"] + ".tex")).is_file())
            for former in entry["former_names"]:
                self.assertNotIn(former, entry_ids)
                self.assertFalse((latex / (former + ".tex")).exists())
                self.assertFalse((Path(SITE_DIR) / "MKTD1/proofs" / (former + ".html")).exists())

    def test_ml_generated_subpages_and_nbg_library(self):
        """All system subpages must exist and carry the ML provenance header and Unicode default."""
        expected_pages = [
            "MKTD1/entries.html",
            "MKTD1/entries_header.html",
            "MKTD3/library.html",
            "MKTD2/outline.html",
            "MKTD1/proofs.html",
            "MKTD1/symbols/index.html",
            "MKTD1/dependent_types.html",
            "MKTD1/metatheory.html",
            "MKTD1/sections/sec-1.html",
            "MKTD1/sections/sec-2.html",
            "MKTD1/sections/sec-3.html",
            "MKTD1/sections/sec-4.html",
            "MKTD1/sections/sec-5.html",
            "MKTD3/sections/sec-1.html",
            "MKTD3/sections/sec-2.html",
            "MKTD3/sections/sec-3.html",
            "MKTD3/sections/sec-4.html",
        ]
        # [WHY] #8086: MKTD1/entries_header.html is the frame only, and MKTD3/library.html lists
        # entry names with links; the entry tables of MKTD3 are on the mktd3_nbg-sec-*.html pages.
        pages_without_entity_table = ("MKTD1/symbols/index.html", "MKTD1/entries_header.html", "MKTD3/library.html", "MKTD2/outline.html",
                                     "MKTD1/entries.html", "MKTD1/proofs.html", "MKTD1/dependent_types.html")
        for rel in expected_pages:
            path = os.path.join(SITE_DIR, rel)
            self.assertTrue(os.path.isfile(path), f"Missing ML-generated page: {path}")
            with open(path, "r", encoding="utf-8") as f:
                html = f.read()
            if rel == "MKTD2/outline.html":
                self.assertIn('data-theory="MKTD2" class="outline-page"', html)
                self.assertIn('href="../generated/MKTD2_outline.txt"', html)
                self.assertIn('class="ol-name"', html)
            else:
                self.assertIn("AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND", html, rel)
                self.assertIn("mode-unicode", html, f"Unicode default missing in {rel}")
                self.assertIn("hide-ansii", html, f"Hide ASCII default missing in {rel}")
            for asset, attr in (("css/formula_display.css", "href"), ("js/formula_display.js", "src")):
                url = os.path.relpath(os.path.join(SITE_DIR, asset), os.path.dirname(path))
                self.assertIn(f'{attr}="{url}"', html, rel)
            self.assertNotIn("mode-membership", html, f"Forbidden CSS hack mode-membership in {rel}")
            if rel not in pages_without_entity_table:
                self.assertIn('class="internal-entity-table"', html, f"Vertical internal table missing in {rel}")
        nbg_json_path = os.path.join(SITE_DIR, "generated", "MKTD3_library.json")
        self.assertTrue(os.path.isfile(nbg_json_path))
        with open(nbg_json_path, "r", encoding="utf-8") as f:
            nbg_lib = json.load(f)
        # [WHY] #8085: counts are derived from the data instead of a frozen 225/202 that went
        # stale every time a theorem was added.
        self.assertEqual(nbg_lib["total_count"], len(nbg_lib["theorems"]))
        self.assertEqual(
            nbg_lib["derived_count"] + nbg_lib["definitional_count"] + nbg_lib.get("axiomatic_count", 0),
            nbg_lib["total_count"],
        )
        definitions = {t["name"] for t in nbg_lib["theorems"] if t["kind"] == "Definitional"}
        self.assertEqual(nbg_lib["definitional_count"], len(definitions))
        self.assertTrue({"def_mark", "def_class_map", "def_card_less_eq",
                         "def_class_injection"}.issubset(definitions))
        self.assertEqual(nbg_lib["axiomatic_count"], 7)
        for md_rel in ("MKTD1_entries.md", "proofs.md", "MKTD3_library.md"):
            md_path = os.path.join(SITE_DIR, "generated", md_rel)
            self.assertTrue(os.path.isfile(md_path), f"Missing ML-generated Markdown file: {md_path}")
        thm_a03 = next(t for t in nbg_lib["theorems"] if t["name"] == "thm_a03")
        self.assertIn("(λ(A:Prop). (λ(B:Prop). (λ(p:(A × B)). fst(p)))) ≡ (λ(A:Prop). (λ(B:Prop). fst))", thm_a03["proof_unicode"])
        self.assertIn("Π(A:Prop), Π(B:Prop), ((A × B) → A)", thm_a03["statement_unicode"])
        self.assertNotIn("rel-in\">∈", self.gen_entries_html)

    def test_database_entries_count(self):
        """Database sections and entry order must derive directly from set_theory_prover/program/types/order_sec*.txt."""
        types_dir = os.path.abspath(os.path.join(SITE_DIR, "..", "set_theory_prover", "program", "types"))
        sec_orders = {}
        for idx, sid in enumerate(s["id"] for s in self.gen_db["sections"]):
            sec_idx = idx + 1
            order_path = os.path.join(types_dir, f"order_sec{sec_idx}.txt")
            self.assertTrue(os.path.isfile(order_path), f"Missing section order file: {order_path}")
            with open(order_path, "r", encoding="utf-8") as f:
                names = [ln.strip() for ln in f if ln.strip() and not ln.strip().startswith("#")]
            for nm in names:
                self.assertRegex(nm, r"^[a-z][a-z0-9]*(?:_[a-z0-9]+)*$", f"Invalid index name {nm!r}")
            sec_orders[sid] = names

        expected_total = sum(len(v) for v in sec_orders.values())
        total_entries = sum(len(s["entries"]) for s in self.gen_db["sections"])
        self.assertEqual(total_entries, expected_total)
        self.assertEqual(self.gen_db["entry_count"], expected_total)
        for sec in self.gen_db["sections"]:
            sid = sec["id"]
            actual_names = [e["name"] for e in sec["entries"]]
            self.assertEqual(actual_names, sec_orders[sid], f"Section {sid} order does not match order_{sid.replace('-', '')}.txt")

    def test_stated_numbering_ranges_match_actual_entries(self):
        """The range printed for each section of MKTD1/entries.html must match its first and last entries."""
        for sec in self.gen_db["sections"]:
            sid = sec["id"]
            entries = sec["entries"]
            self.assertGreater(len(entries), 0, f"Section {sid} is empty")
            first_num = entries[0]["num"]
            last_num = entries[-1]["num"]
            self.assertEqual(sec["range"], f"{first_num}-{last_num}")
            html_range = f"{first_num}&ndash;{last_num}"
            self.assertIn(html_range, self.gen_entries_html, f"Missing exact range {html_range} in MKTD1/entries.html")

    def test_formula_and_kernel_ast_consistency_all_entries(self):
        """Every entry in the database must have a rendered formula and SML Kernel AST derived from the exact same kernel term."""
        def strip_redcover_sq(s: str) -> str:
            def parse(chars, idx):
                out = []
                while idx < len(chars):
                    ch = chars[idx]
                    if ch == "]":
                        return "".join(out), idx
                    elif ch == "[":
                        inside, next_idx = parse(chars, idx + 1)
                        if next_idx < len(chars) and chars[next_idx] == "]":
                            next_idx += 1
                        if "@" in inside:
                            out.append(inside.split("@", 1)[0])
                        else:
                            out.append("[" + inside + "]")
                        idx = next_idx
                    else:
                        out.append(ch)
                        idx += 1
                return "".join(out), idx
            res, _ = parse(list(s), 0)
            return res

        self.assertEqual(len(self.gen_db["entries"]), self.gen_db["entry_count"])
        for e in self.gen_db["entries"]:
            ename = e["name"]
            formula = e["formula_unicode"]
            ast = e["kernel_ast_unicode"]
            self.assertTrue(formula, f"Empty formula_unicode for {ename}")
            self.assertTrue(ast, f"Empty kernel_ast_unicode for {ename}")
            self.assertEqual(
                strip_redcover_sq(ast),
                formula,
                f"Formula vs SML Kernel AST mismatch in entry {ename} ({e['title']}): {formula!r} vs {ast!r}",
            )

        by_name = {e["name"]: e for e in self.gen_db["entries"]}
        # axm_class_comprehension must separate Judgements [(x:Variable), (𝛗:Fm)] from Side Condition ⊤
        # (HARDEST_INVARIANTS_REMINDER.md: variables are typed (x:Variable))
        eccr = by_name["axm_class_comprehension"]
        self.assertEqual(eccr["judgements_unicode"], "[(x:Variable), (𝛗:Fm)]")
        self.assertIn(eccr["side_condition_unicode"], ("", "⊤"))
        self.assertIn('<th class="field-name">Judgements (Unicode)</th>', self.gen_entries_html)

        # rul_exists_abstraction conclusion must be ((∃(⦃x⦄:⟦X⟧)⟦𝛂⟧)⟶⟦𝛃⟧), never ∃(x:Class)(φ→ψ)
        eea = by_name["rul_exists_abstraction"]
        self.assertEqual(eea["title"], "Exists Abstraction")
        # Plain-text rules separate premise and conclusion with the inference bar " ─── "
        # (html_generator.ML sInferBarSep), not the sequent turnstile.
        self.assertEqual(eea["formula_unicode"], "((⟦𝛂⟧⟶⟦𝛃⟧) ─── ((∃(⦃x⦄:⟦X⟧)⟦𝛂⟧)⟶⟦𝛃⟧))")
        self.assertNotIn("∃(x : Class) (φ → ψ)", self.gen_entries_html)

        # axm_prop_neg_elim is Negation Elimination; axm_prop_neg_intro is Negation Introduction (Reductio Ad Absurdum)
        eneg_elim = by_name["axm_prop_neg_elim"]
        self.assertEqual(eneg_elim["formula_unicode"], "((¬⟦𝛂⟧)⟶(⟦𝛂⟧⟶⊥))")
        self.assertIn("Negation Elimination", eneg_elim["comment"])
        self.assertNotIn("Negation Introduction", eneg_elim["comment"])
        eneg_intro = by_name["axm_prop_neg_intro"]
        self.assertEqual(eneg_intro["formula_unicode"], "((⟦𝛂⟧⟶⟦𝛃⟧)⟶((⟦𝛂⟧⟶¬⟦𝛃⟧)⟶¬⟦𝛂⟧))")
        self.assertIn("Negation Introduction", eneg_intro["comment"])

        # axm_regularity must preserve the exact kernel formula and axiom footprint.
        ereg = by_name["axm_regularity"]
        self.assertEqual(ereg["formula_unicode"], "(∀(X:Class)((𝒫(X)⊆X)⟶(V⊆X)))")
        self.assertEqual(ereg["axioms_used"], ["axm_regularity"])

    def test_certificate_pages_exist_and_non_empty(self):
        """Every MKTD1 entry must have a corresponding standalone certificate page."""
        for e in self.gen_db["entries"]:
            eid = e["id"]
            page_path = os.path.join(SITE_DIR, "MKTD1", entry_path(e))
            self.assertTrue(os.path.isfile(page_path), f"Certificate missing: {page_path}")
            self.assertGreater(os.path.getsize(page_path), 500, f"Certificate empty or truncated: {page_path}")

    def test_entries_links_to_all_proof_certificates(self):
        """MKTD1/entries.html must link to every standalone entry page."""
        for e in self.gen_db["entries"]:
            eid = e["id"]
            link_pattern = f'href="{entry_path(e)}"'
            self.assertIn(link_pattern, self.gen_entries_html, f"MKTD1/entries.html missing link for {eid}")

    def test_entries_sml_kernel_ast_rows_exist(self):
        """Proof terms must not be shown on lists (MKTD1/entries.html), but must be present on individual personal pages."""
        self.assertEqual(self.gen_entries_html.count('<th class="field-name">Proof Term</th>'), 0)
        self.assertEqual(self.gen_entries_html.count('<th class="field-name">SML Kernel AST</th>'), 0)
        # Verify that personal pages DO have Proof Term
        a01_page = os.path.join(SITE_DIR, "MKTD1", "axioms", "axm_prop_weakening.html")
        with open(a01_page, "r", encoding="utf-8") as f:
            a01_content = f.read()
        self.assertIn('<th class="field-name">Proof Term</th>', a01_content)

    def test_proofs_gallery_has_all_theorems_and_rules(self):
        """generated/proofs.html must contain all theorems and inference rules."""
        gen_proofs_path = os.path.join(SITE_DIR, "MKTD1", "proofs.html")
        with open(gen_proofs_path, "r", encoding="utf-8") as f:
            gen_proofs_html = f.read()
        for e in self.gen_db["entries"]:
            if e["kind"] in ("Theorem", "Inference Rule"):
                row_id = f'id="{e["id"]}"'
                self.assertIn(row_id, gen_proofs_html)

    def test_proofs_index_integrity(self):
        """generated/proofs/index.html must exist and include all their entries."""
        gen_index_path = os.path.join(SITE_DIR, "MKTD1", "proofs", "index.html")
        self.assertTrue(os.path.isfile(gen_index_path))
        with open(gen_index_path, "r", encoding="utf-8") as f:
            gen_index_content = f.read()
        for e in self.gen_db["entries"]:
            self.assertIn(f'id="{e["id"]}"', gen_index_content)

    def test_verified_entries_have_no_cheating_axioms(self):
        """Every entry in the database must be free of PCheat_prf or undefined placeholders."""
        for e in self.gen_db["entries"]:
            num = e["num"]
            cert_path = os.path.join(SITE_DIR, "MKTD1", entry_path(e))
            with open(cert_path, "r", encoding="utf-8") as f:
                cert_content = f.read()
            self.assertNotIn("PCheat_prf", cert_content, f"Entry {num} uses cheating axiom PCheat_prf!")

    def test_dependent_conditional_uses_linked_class_conditional(self):
        """Entries thm_dependent_conditional_true and thm_dependent_conditional_false (one per truth value) derive dependent typing for the class
        conditional in both notations."""
        for name in ("thm_dependent_conditional_true", "thm_dependent_conditional_false"):
            page = Path(SITE_DIR, "MKTD1/theorems", name + ".html")
            html = page.read_text(encoding="utf-8")
            for word in ("IF", "THEN", "ELSE", "FI"):
                self.assertRegex(html, f'href="../symbols/class-if-then-else.html"[^>]*>{word}</a>')
                self.assertIn(r"\href{../symbols/class-if-then-else.html}{\mathbf{" + word + "}}", html)

    def test_symbol_summaries_identify_the_checked_system(self):
        symbols = Path(SITE_DIR, "MKTD1/symbols")
        for slug, required in [
            ("stmt-sort", ("(𝒲, C ⊢ 𝛗)", "theory", "local assumptions", "conclusion")),
            ("lcewip-sort", ("nullary", "UTerm", "Term.Expression")),
            ("theory-eau", ("Earlier formulations", "unchecked postulates", "ℱ")),
            ("conditionals-if-dep", ("Book notation", "MKTD1", "class membership")),
        ]:
            with self.subTest(slug=slug):
                html = (symbols / (slug + ".html")).read_text(encoding="utf-8")
                summary = re.search(r'<p class="section-desc">(.*?)</p>', html, re.S)
                self.assertIsNotNone(summary)
                for phrase in required:
                    self.assertIn(phrase, summary[1])
        conditional = (symbols.parents[1] / "MKTD3/symbols/conditionals-if-dep.html").read_text(encoding="utf-8")
        for branch in ("true", "false"):
            self.assertIn(f'href="../theorems/thm_if_dep_{branch}_branch.html"', conditional)

    def test_retired_symbol_pages_absent(self):
        """One glyph, one meaning: page 03 (a second meaning of the antiquotation brackets) and the
        tau binder (no kernel constructor; duplicate of epsilon) are retired."""
        sym_dir = os.path.join(SITE_DIR, "MKTD1", "symbols")
        for page in ("binder-brackets.html", "tau-binder.html", "prop-bool.html", "variable-expression.html", "hygiene-ffi-fv.html", "code.html", "in-let-kw.html"):
            self.assertFalse(os.path.exists(os.path.join(sym_dir, page)), page)

    def test_personal_symbol_pages_and_links(self):
        """Directive 15: Personal symbol reference pages exist in MKTD1/symbols/ and symbols link to them."""
        sym_dir = os.path.join(SITE_DIR, "MKTD1", "symbols")
        expected_pages = [
            "index.html",
            "quotation.html",
            "antiquotation.html",
            "metalevel-brackets.html",
            "enc.html",
            "dec.html",
            "emb.html",
            "mu-interpretation.html",
            "eval.html",
            "class-type.html",
            "typing-colon.html",
            "type-sort.html",
            "fm-sort.html",
            "stmt-sort.html",
            "ctx-sort.html",
            "theory-sort.html",
            "prf-sort.html",
            # substitution-let.html was split into the four let/substitution pages (2026-11-26)
            "explicit-substitution.html",
            "binders.html",
            "conditionals-if-dep.html",
            "formula-metavariables.html",
            # punctuation pages (delimiters, parentheses, square brackets) retired 2026-12-09
            "stored-type-brackets.html",
            "variables.html",
        ]
        for page in expected_pages:
            full_path = os.path.join(sym_dir, page)
            self.assertTrue(os.path.isfile(full_path), f"Missing personal symbol page: {full_path}")
        gen_html = self.gen_entries_html
        gen_symbols = os.path.join(SITE_DIR, "MKTD1/symbols", "index.html")
        with open(gen_symbols, "r", encoding="utf-8") as f:
            sym_html = f.read()
        self.assertIn('href="../symbols/opair-op.html"', gen_html)
        self.assertIn('href="../symbols/stored-type-brackets.html"', gen_html)
        self.assertIn('href="../symbols/quotation.html"', gen_html)
        self.assertIn('href="../symbols/ifv-pred.html"', gen_html)
        self.assertIn('href="enc.html"', sym_html)
        self.assertIn('href="dec.html"', sym_html)
        self.assertIn('href="emb.html"', sym_html)
        self.assertIn('href="mu-interpretation.html"', sym_html)
        self.assertIn('href="../symbols/class-type.html"', gen_html)
        self.assertIn('href="../symbols/class-if-then-else.html"', gen_html)
        self.assertIn('href="conditionals-if-dep.html"', sym_html)

    def test_library_theorem_links_to_the_checked_proof(self):
        gen = Path(SITE_DIR, "MKTD1")
        name = "lem_omega_pigeonhole"
        outline = (gen / "outline.html").read_text()
        for theorem_name in (name, "thm_extensionality"):
            name_link = f'href="theorems/{theorem_name}.html">{theorem_name}</a>'
            row = next(line for line in outline.splitlines() if name_link in line)
            number = re.search(r'<span class="ol-num">([1-9]\d*)\s*</span>', row)
            self.assertIsNotNone(number)
            theorem = (gen / "theorems" / f"{theorem_name}.html").read_text()
            self.assertIn(f"<h1>Theorem {number.group(1)}", theorem)
            self.assertIn("Theorem details", theorem)
            self.assertIn('href="../proofs/', theorem)
            for view in ("Unicode", "LaTeX", "ASCII"):
                self.assertIn(f"Formula ({view})", theorem)

    def test_typing_colon_is_scoped_to_the_originating_theory(self):
        gen = Path(SITE_DIR)
        for theory, entry, own, other in [
            ("MKTD1", "sections/sec-1.html", "TyVariable_id", "p : A"),
            ("MKTD3", "axioms/axm_exponent.html", "p : A", "TyVariable_id"),
        ]:
            with self.subTest(theory=theory):
                colon = gen / theory / "symbols/typing-colon.html"
                page = colon.read_text()
                self.assertIn(f'data-theory="{theory}"', page)
                self.assertIn(own, page)
                self.assertNotIn(other, page)
                origin = gen / theory / entry
                url = os.path.relpath(colon, origin.parent)
                self.assertIn(f'href="{url}"', origin.read_text())
                self.assertIn(r"\href{" + url + "}", origin.read_text())

    def test_example_a_binder_tooltips_and_metalevel_badges(self):
        """Example A: Class is never free/bound; binders look like bound variables with '(binder)' suffix; metalevel badges 0/1."""
        self.assertNotIn("Bound or free Class", self.gen_entries_html)
        self.assertNotIn("Bound Class ", self.gen_entries_html)
        self.assertNotIn("Free Class ", self.gen_entries_html)
        # The binder declaration owns an anchor for uses in its scope.
        idx = self.gen_sections_html.index('id="def_empty_set"')
        def_empty_block = self.gen_sections_html[idx:idx + 3000]
        self.assertRegex(def_empty_block,
                         r'<span class="ansi-light-yellow"><span id="binding-[0-9-]+">x</span>')
        self.assertIn('<span class="metalevel-badge"', def_empty_block)
        # Personal symbol pages for distinct symbols
        sym_dir = os.path.join(SITE_DIR, "MKTD1", "symbols")
        for page in (
            "fv-op.html",
            "ifv-pred.html",
            "ffi-pred.html",
            "nfv-pred.html",
            "fresh-pred.html",
            "variable-sort.html",
            "expression-sort.html",
            "name-sort.html",
            "bool-sort.html",

            "definitional-eq.html",
        ):
            self.assertTrue(os.path.isfile(os.path.join(sym_dir, page)), f"Missing symbol page: {page}")
        self.assertTrue(Path(SITE_DIR, "MKTD3/symbols/prop-sort.html").is_file())
        by_name = {e["name"]: e for e in self.gen_db["entries"]}
        self.assertIn("¬Fm.IFV(v,𝛙)", by_name["def_class_conditional"]["formula_unicode"])
        self.assertIn("¬Ctx.IFV(v,C)", by_name["axm_meta_generalisation"]["formula_unicode"])
        # Side conditions render the variable unquoted: FFI((t:X.Expression),x,(𝛗:Fm)) (HARDEST_INVARIANTS_REMINDER.md 4)
        self.assertIn("Fm.FFI((k:Class.Expression),x,𝛗)", by_name["axm_meta_class_comprehension"]["formula_unicode"])
        self.assertEqual(by_name["rul_forall_instantiation"]["side_condition_unicode"], "Fm.FFI((t:X.Expression),x,𝛗)")

    def test_example_b_sml_kernel_ast_and_schema_of_types(self):
        """Example B: SML Kernel AST contains only the Prf_p constructor name (e.g. PA1_prf); Schema of Types holds the typed formula across 3 notations."""
        self.assertEqual(
            self.gen_entries_html.count('<th class="field-name">Schema of Types (Unicode)</th>'),
            len(self.gen_db["entries"]),
        )
        idx = self.gen_sections_html.find('id="axm_prop_weakening"')
        self.assertGreaterEqual(idx, 0)
        a01_block = self.gen_sections_html[idx:idx + 35000]
        # List pages (MKTD1/entries.html) do not show Proof Term
        self.assertNotIn('<th class="field-name">Proof Term</th>', a01_block)
        self.assertNotIn('<th class="field-name">SML Kernel AST</th>', a01_block)
        # Standalone personal page DOES show Proof Term with full functional symbol and arguments
        a01_page = os.path.join(SITE_DIR, "MKTD1", "axioms", "axm_prop_weakening.html")
        with open(a01_page, "r", encoding="utf-8") as f:
            a01_content = f.read()
        self.assertIn('<th class="field-name">Proof Term</th>', a01_content)
        # [WHY] the row prints the kernel proof value (types/entry_proofs.ML), not a typed-in string
        self.assertIn('PA1_prf', a01_content)
        self.assertIn('<th class="field-name">Schema of Types (Unicode)</th>', a01_block)
        self.assertIn('<th class="field-name">Schema of Types (LaTeX)</th>', a01_block)
        self.assertIn('<th class="field-name">Schema of Types (ASCII)</th>', a01_block)
        by_name = {e["name"]: e for e in self.gen_db["entries"]}
        self.assertTrue(by_name["axm_prop_weakening"]["prf_constructor"].startswith("PA1_prf"))
        self.assertEqual(
            by_name["axm_prop_weakening"]["schema_of_types_unicode"],
            "(⟦[𝛂@Fm.Expression]⟧⟶(⟦[𝛃@Fm.Expression]⟧⟶⟦[𝛂@Fm.Expression]⟧))",
        )

    def test_thm_universal_class_is_class_universe_proven(self):
        """#thm_universal_class_is_class_universe ('The class of all sets is a class-universe') is proven and rendered with formal proof term on its personal page, not list."""
        by_name = {e["name"]: e for e in self.gen_db["entries"]}
        self.assertIn("thm_universal_class_is_class_universe", by_name)
        universe_entry = by_name["thm_universal_class_is_class_universe"]
        self.assertEqual(universe_entry["num"], entry_number("thm_universal_class_is_class_universe"))
        self.assertEqual(universe_entry["kind"], "Theorem")
        self.assertEqual(universe_entry["formula_unicode"], "(V class-universe)")
        # thm_universal_class_is_class_universe is a theorem proved from MK axioms, not the backup axiom (#8080)
        # the field is generated from the linked kernel witness (root constructor of its proof)
        self.assertRegex(universe_entry["prf_constructor"], r"\bP[A-Za-z0-9]+_prf\b")
        self.assertNotIn("PVUniverseAx_prf", universe_entry["prf_constructor"])
        self.assertEqual(universe_entry["status"], "Verified")
        self.assertNotIn("axm_universal_class_is_class_universe_backup", universe_entry["axioms_used"])
        self.assertIn("axm_global_choice", universe_entry["axioms_used"])
        self.assertIn("axm_pair_set", universe_entry["axioms_used"])

        # In list (MKTD1/entries.html), no proof steps or proof terms are shown
        idx = self.gen_sections_html.find('id="thm_universal_class_is_class_universe"')
        self.assertGreaterEqual(idx, 0)
        list_block = self.gen_sections_html[idx:idx + 150000]
        self.assertNotIn('<th class="field-name">Formal Kernel Proof</th>', list_block)
        self.assertNotIn("Step 1 (ω ∈ V", list_block)

        # On personal page proofs/thm_universal_class_is_class_universe.html, Proof Term is displayed as a proof term, not prose steps
        theorem_path = os.path.join(SITE_DIR, "MKTD1", "theorems", "thm_universal_class_is_class_universe.html")
        with open(theorem_path, "r", encoding="utf-8") as f:
            theorem_html = f.read()
        self.assertIn('<th class="field-name">Proof Term</th>', theorem_html)
        proof_text = re.sub(r"<[^>]+>", "", theorem_html)
        self.assertIn("PMP_prf (", proof_text)
        # The row shows the summary of the real kernel witness (2026-11-28: the hand-typed tree
        # with "PUniverseDef_prf (V)" was removed; it did not match the kernel proof).
        self.assertIn('<th class="field-name">Kernel Prf Nodes</th>', theorem_html)
        self.assertIn("def_class_universe", universe_entry["defs_used"])
        self.assertNotIn("Step 1 (", theorem_html)

        # [WHY] Until 2026-11-28 this expected retired constructors such as "PUnivClassDef_prf (x)",
        # typed into a string table. A definition's proof is the kernel node PKernelDef_prf (name).
        for kdef_name in ("def_universal_class", "def_transitive_class", "def_hereditary_class",
                          "def_powerful_class", "def_pairful_class", "def_tight_class",
                          "def_class_universe", "def_universe", "def_is_proper_class"):
            self.assertTrue(
                by_name[kdef_name]["prf_constructor"].startswith('PKernelDef_prf ("' + kdef_name + '")'),
                by_name[kdef_name]["prf_constructor"])

    def test_tickets_t6_t7_w6_verification(self):
        """Verify complete implementation of tickets T6, T7, and W6."""
        # W6: build hash and date live in generated/BUILD.json (one file, #8086);
        # the provenance line at the top of each page links to it instead of embedding the stamp.
        self.assertIn('href="../generated/BUILD.json" data-build-json', self.gen_entries_html)
        self.assertNotIn("Build Hash:", self.gen_entries_html)
        with open(os.path.join(SITE_DIR, "generated", "BUILD.json"), encoding="utf-8") as fh:
            build = json.load(fh)
        self.assertTrue(build.get("commit"))
        self.assertTrue(build.get("datetime_iso"))
        generated = Path(SITE_DIR, "generated")
        fingerprint = json.loads((generated / "REPORT_FINGERPRINT.json").read_text())
        revision = fingerprint["sources"]["commit"]
        self.assertTrue(revision.startswith(build["commit"]))
        for source in ("newchecker/05_rules.ML", "newchecker/07_theorems.ML", "types/typetheory.ML"):
            self.assertTrue(build["kernel_sources"][Path(source).name].endswith(f"/blob/{revision}/program/{source}"))
        constructor = Path(SITE_DIR, "MKTD1/proofs/rule_PIdent_prf.html").read_text()
        self.assertRegex(constructor, r'data-build-source="typetheory.ML" data-source-line="[1-9][0-9]*"')
        self.assertIn("js/build_sources.js", constructor)
        for system in ("MKTD1", "MKTD2", "MKTD3"):
            for page in Path(SITE_DIR, system).rglob("*.html"):
                content = page.read_bytes()
                for stamp in (revision, f"<code>{build['commit']}</code>", build["datetime_display"]):
                    if stamp.encode() in content:
                        self.fail(f"{page.relative_to(SITE_DIR)} embeds the build stamp {stamp}")
        self.assertIn("entries.ML:L", self.gen_entries_html)
        self.assertIn("https://github.com/georgydunaev/set_theory_prover/blob/main/program/types/entries.ML#L", self.gen_entries_html)

        # W6: Changelog artifact and page
        changelog_md = os.path.join(SITE_DIR, "CHANGELOG.md")
        self.assertTrue(os.path.isfile(changelog_md), "Missing CHANGELOG.md")
        changelog_html = os.path.join(SITE_DIR, "MKTD1", "changelog.html")
        self.assertTrue(os.path.isfile(changelog_html), "Missing MKTD1/changelog.html")
        with open(changelog_html, "r", encoding="utf-8") as f:
            c_html = f.read()
        self.assertIn("1.2.0", c_html)
        self.assertIn("def_dunaev_ordered_pair", c_html)

        # T6: Glossary artifact and page
        # The glossary source is set_theory_prover/docs/glossary.txt, built by
        # program/glossary_page.ML into glossary/<part>.html (one page for each part, 2026-12-14).
        glossary_html = os.path.join(SITE_DIR, "glossary", "mktd1.html")
        self.assertTrue(os.path.isfile(glossary_html), "Missing glossary/mktd1.html")
        with open(glossary_html, "r", encoding="utf-8") as f:
            g_html = f.read()
        for anchor in ('id="sequent"', 'id="class-notions"', 'id="context"', 'id="mktd1"', 'id="status"'):
            self.assertIn(anchor, g_html)

        # T6 & T7: reading-a-proof/index.html definitions, typing rules, and 2nd worked example without bot (moved from index.html per user request)
        ai_path = os.path.join(SITE_DIR, "reading-a-proof/index.html")
        with open(ai_path, "r", encoding="utf-8") as f:
            ai_html = f.read()
        self.assertIn("variable context D", ai_html)
        self.assertIn("proof context C", ai_html)
        self.assertIn("snd(fst(compr(x. Bot, z)) hIn)", ai_html)
        self.assertIn("MKTD3/theorems/thm_inter_subset_left.html", ai_html)

    def test_tickets_t1_t2_verification(self):
        """Verify resolution of Ticket T1 (Tarski/Loeb soundness of F) and Ticket T2 (Completeness decoupling)."""
        db = self.gen_db["entries"]
        by_name = {e["name"]: e for e in db}

        # T1: Soundness of Full Theory F (rul_soundness_of_full_theory) is the kernel rule Credo.
        # (until 2026-11-28 it was classified as an axiom, axm_soundness_of_full_theory)
        self.assertIn("rul_soundness_of_full_theory", by_name)
        soundness_f = by_name["rul_soundness_of_full_theory"]
        self.assertEqual(soundness_f["num"], entry_number("rul_soundness_of_full_theory"))
        self.assertEqual(soundness_f["kind"], "Inference Rule")
        self.assertEqual(soundness_f["status"], "Primitive / Derived Rule (Kernel)")
        self.assertIn("PCredo_prf", soundness_f["prf_constructor"])
        self.assertEqual(soundness_f["axioms_used"], [])

        # T2: stm_semantic_completeness_of_full_theory and stm_negation_completeness_of_full_theory are metatheorems: they hold by the definition of F as the theory of
        # the intended model (FACTBOOK section 2); the kernel has no rule for them
        self.assertIn("stm_semantic_completeness_of_full_theory", by_name)
        sem_comp_f = by_name["stm_semantic_completeness_of_full_theory"]
        self.assertEqual(sem_comp_f["num"], entry_number("stm_semantic_completeness_of_full_theory"))
        self.assertEqual(sem_comp_f["kind"], "Statement")
        self.assertEqual(sem_comp_f["status"], "Metatheorem (Holds by the Definition of F, Not a Kernel Rule)")
        self.assertIn("no proof term", sem_comp_f["prf_constructor"])
        self.assertIn("eval", sem_comp_f["formula_unicode"])

        self.assertIn("stm_negation_completeness_of_full_theory", by_name)
        neg_comp_f = by_name["stm_negation_completeness_of_full_theory"]
        self.assertEqual(neg_comp_f["num"], entry_number("stm_negation_completeness_of_full_theory"))
        self.assertEqual(neg_comp_f["kind"], "Statement")
        self.assertEqual(neg_comp_f["status"], "Metatheorem (Holds by the Definition of F, Not a Kernel Rule)")
        self.assertIn("no proof term", neg_comp_f["prf_constructor"])
        self.assertNotIn("eval", neg_comp_f["formula_unicode"])

        # Entry count must match the database header (a frozen 118 went stale as entries were added)
        self.assertEqual(len(db), self.gen_db["entry_count"])

        # the three entries are present in MKTD1/entries.html
        self.assertIn('id="stm_semantic_completeness_of_full_theory"', self.gen_entries_html)
        self.assertIn('id="stm_negation_completeness_of_full_theory"', self.gen_entries_html)
        self.assertIn('id="rul_soundness_of_full_theory"', self.gen_entries_html)

        # Verify changelog mentions v1.3.0 and tickets T1 & T2
        changelog_html = os.path.join(SITE_DIR, "MKTD1", "changelog.html")
        with open(changelog_html, "r", encoding="utf-8") as f:
            c_html = f.read()
        self.assertIn("1.3.0", c_html)
        self.assertIn("Ticket T1", c_html)
        self.assertIn("Ticket T2", c_html)

if __name__ == "__main__":
    unittest.main()
