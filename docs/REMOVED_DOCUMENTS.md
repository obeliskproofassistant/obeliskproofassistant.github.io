# Removed documents and files

The archive snapshots were removed on 2026-12-07. Historical paths below identify files in earlier Git revisions.


Removed from the website on 2026-11-24 (see `/botworkspace/workspace_config/CLARITY_PLAN_2026-11-24.md`).
Restore any of them with

    git -C /botworkspace/obeliskproofassistant.github.io log --diff-filter=D --format=%h -1 -- <path>
    git -C /botworkspace/obeliskproofassistant.github.io show <hash>^:<path>

| Path | Why |
|---|---|
| `TICKETS_SUMMARY.md`, `Obelisk Proof Assistant Updated Improvement Tickets.md` | ticket dumps; issues live in GitLab (project 6) |
| `instructions.txt`, `.cursorrules`, `question_from_another_ai_process/` | agent notes and rule copies; rules are in `/botworkspace/AGENTS.md` |
| `BUGREPORT.md`, `BUGREPORT.html` | October 2026 report of resolved items; unlinked |
| `canvas.html` | unrelated HTML5 canvas demo |
| `docs/axioms/`, `docs/audit/`, `docs/theorems/`, `docs/axioms_index.*`, `docs/DEMO_THEOREMS_COMPLETE_PROOFS.*` | unlinked hand-written copies of index entries with hand-written "Verified" labels; the generated pages under `generated/` are the source |
| `docs/TERMINOLOGY_AND_SEMANTICS.*`, `docs/glossary.*` | copies of set_theory_prover documents; the glossary is published as `glossary/<part>.html` |
| `docs/ORD_ON_STEP_BY_STEP_PROOF_AND_VERIFICATION.*` | hand-written verification status ("62/62") long out of date; the proof of Ord(On) is on its generated entry page |
| `docs/ARGON_ARCHITECTURAL_BLUEPRINT_AND_ROADMAP.*` | an AI-written internal roadmap, not documentation for readers |

## 2026-11-28: mirrored Markdown copies

`docs/ORDINAL_THEOREMS_PROOFS.md`, `docs/COMPILER_SEMANTICS_NON_COMPUTATIONAL.md` and
`docs/QUOTATION_AND_ANTIQUOTATION_IN_OBELISK.md` were hand-made copies of
`set_theory_prover/formal/ORDINAL_THEOREMS_PROOFS.md` and `set_theory_prover/docs/*.md` and had
drifted from them. The `.html` pages are now rendered straight from the sources by
`/botworkspace/tools/render_site_markdown.py`.

2026-12-04 (#8120): 206 old wish-list and ticket files moved from `tickets/` to `archive/tickets/` (excluded from the published site in `_config.yml`). `tools/check_ticket_deliverables.py` audits both folders.

## 2026-12-09: site reorganisation, leftovers

| Path | Why |
|---|---|
| `classic.html` | an older "Classic (Author)" portal; nothing linked to it |
| `stdlib/*.ob` | an unused copy of `set_theory_prover/stdlib/`; nothing on the site read it |
| `tickets/` | local ticket files. The three open ones are GitLab issues #8214-#8216 (project 6); the other five were resolved or were a dated audit report |
| `catmodels/*.tex` | sources moved to `set_theory_prover/docs/models/`; `set_theory_prover/tools/build_models.sh --publish` copies the PDFs to `catmodels/` |
| `tests/__pycache__/*.pyc` | a compiled cache that was committed before `.gitignore` excluded it |
| `generated/latex/` (175 files) | the plain LaTeX statement files are only the book's input; the generator writes them to `foundations/generated/latex/` alone (set_theory_prover `program/ast_linked_printer.ML`) |
| `generated/MKTD1A/symbols/{comma-delim,dot-delim,subst-slash,parentheses,square-brackets,delimiters-brackets}.html`, `generated/MKTD2/symbols/{comma-delim,dot-delim,parentheses,square-brackets,delimiters-brackets}.html` | punctuation pages (operator 2026-12-09: "ridiculous"): a comma, dot, slash, parenthesis or bracket has no meaning of its own. Formulas link the slash and brackets of `[t/x]` to the substitution page, the brackets of the MKTD2 pair `[A, B]` to the pair, and leave the other punctuation unlinked (set_theory_prover `program/symbol_pages.ML`, `symbol_systems.ML`, `symbol_ontology_registry.ML`, `mktd2_symbol_references.ML`) |

## 2026-12-14: Dedukti and Lambdapi export

| Path | Why |
|---|---|
| `tools/export_certificates.py`, `generated/certificates/nbg_propositions_as_types.lp`, the "LambdaPi / Dedukti export" row of `about.html` (2026-12-14) | texts in the syntax of Dedukti and CakeML that no such checker ever read; the generators in `set_theory_prover` are deleted too |

## 2026-12-14: hand-written glossary and decision pages, and the pages about all systems

| Path | Why |
|---|---|
| `glossary/full.html`, `decisions/full.html`, the hand-written `glossary/mktd[123].html` and `decisions/mktd[123].html` | one generated page for each part (mathematics and the five systems) from `set_theory_prover/docs/glossary.txt` and `docs/decisions.txt` |

## 2026-12-15: two sections of the front page

Archived by the operator's request. Restore with `git show c9f7f1cd8:about.html` (the last
revision that has them).

| Path | Why |
|---|---|
| `about.html#theory-at-a-glance` ("Theory at a Glance"), added in 755f71a82 (2026-11-08) | removed at the operator's request |
| `about.html#soundness-reports` ("Checking a soundness claim"), added in cc57ed015 (2026-12-07) | removed at the operator's request |
| `about.html`, Resources row "NBGT, BASE, MKTD1A, MKTD2, MKTD3: Obelisk has five separate formal systems ..." (first added in 4e7948a17, 2026-11-02, rewritten in 7b5c1bb57 and c82369c7d) | removed at the operator's request; restore with `git show a91484a7e:about.html` |
| `about.html#papers` ("Papers": what the papers are; the papers index stays linked from the site menu) | removed at the operator's request, 2026-12-15 |

2026-12-20: `docs/COMPILER_SEMANTICS_NON_COMPUTATIONAL.html`, whose source no longer exists (#8436), and
`generated/obelisk_pages.css`, which no page links; the stylesheet is `css/obelisk_pages.css` (#8254).
