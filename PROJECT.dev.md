# PROJECT.dev.md: obeliskproofassistant.github.io

Workspace rules: `/botworkspace/AGENTS.md`. Display rules for generated pages:
`/botworkspace/set_theory_prover/docs/want/PRESENTATION_RULES.md`. This is a sensitive project: change
it only when the user names it or approves.

## Commands

| Task | Command |
|---|---|
| Locate an entry or former name and see which prover revision produced the local reports | From the sibling prover checkout, `python3 tools/theorem_lookup.py --provenance thm_universal_class_is_class_universe`. Omit the name to inspect provenance alone. |
| Regenerate the pages of the systems and `generated/` | in `set_theory_prover`: `bash tools/regen_site_detached.sh`; what it runs, and how to regenerate one system: `set_theory_prover/PROJECT.dev.md`, "Commands" |
| Render the pages of `docs/` (explanations, bootstrap) to HTML | `python3 tools/render_prover_docs.py` (install `tools/requirements-docs.txt`; selected current contracts) |
| Render the pages of the projects beside Obelisk (`hyperdoctrine/`, `theory-chain/`) from their own repositories | `python3 tools/render_project_pages.py`; never edit these two folders by hand |
| Renew the checker of the page `try/` (`checker.wasm`, `library.bin.gz`, `checker_host.js`, `checker.json`; never edit these four by hand) | in `set_theory_prover`: `python3 tools/browser_checker.py --site ../obeliskproofassistant.github.io`; how it works: `program/browser/README.md` there. The other files of `try/` are made by hand. |
| Check local links | `python3 tools/check_html_links.py` |
| Run the site tests | `python3 -B -m unittest discover -s tests`. Install `tools/requirements-docs.txt` for the renderer tests. The formula-display test uses Playwright, Chromium and system fonts. |
| List interface texts without a German translation | `python3 tools/interface_translations.py` (needs Playwright) |
| Rebuild `foundations.pdf` | build `/botworkspace/foundations/001_foundations.tex` (see `foundations/PROJECT.dev.md`) and copy the PDF here |

## Languages

The interface is in English and German (operator, 2026-12-30); everything generated, the outlines, PDFs, code and comments
are English only.

- **Write English only.** `js/language.js` looks up each text of the page in `js/language_de.js` by its English wording,
  and shows the English text if it finds none. So a changed text is English until the next translation, never wrong.
- **Once a month** the agent `.claude/agents/interface-translation.md` translates what is new or changed. It also has the
  vocabulary.
- **Which pages:** those listed in `PAGES` of `tools/interface_translations.py`: the portal, `about.html` and the frame of
  the outlines page. To add a page, load `js/language.js` in it, add a button with the class `language-switch`
  (hidden, `translate="no"`), and list it there.
- `translate="no"` keeps an element as it is (names, addresses, file formats).
- The first visit is in English; the choice is kept in the browser (`localStorage`, `opa_language`).

## Rules for this repository

- Use one URL per resource. When a path changes, update every caller and remove the old file, redirect, and sitemap entry. Add backward compatibility only when explicitly requested.
- Name each calculus explicitly as MKTD1A, MKTD2, MKTD3, and name all that apply. MKTD1 without a letter means MKTD1A and MKTD1B together; MKTD1B, the second form of the class theory of MKTD1A, is listed on the outlines page only. Every page that offers a choice of system (outlines, entries, syntaxes, rules, models, catmodels, decisions, glossary, tutorials, database, references) lists all three; NBGT and BASE are listed on the outlines, entries, syntaxes, rules, models and database pages (`formalisations/` is the exception: it offers Rocq and Lean, not a system); MKTDS on the outlines, entries, database, decisions and glossary pages; the theories ZFCT, ROCQ, LEAN3, LEAN4, ISABELLE and Metamath, which have no pedestal here, are listed on the outlines, entries, database, syntaxes, rules, models, catmodels, glossary and decisions pages; HoTT, DIHoTT, AnTT, HiObTT and CuAgda, also without a pedestal, on the same pages except syntaxes, models and catmodels; MKTD2 pages are under `MKTD2/` (their own generator writes them, `tools/publish_pages.py` places them). The order everywhere is Mathematics, ZFCT, NBGT, MKTDS, MKTD1A, MKTD2, MKTD3, BASE, ROCQ, LEAN3, LEAN4, HoTT, DIHoTT, AnTT, HiObTT, CuAgda, SimplexTT, and a page that shows one system at a time starts with MKTD1A.

- The libraries Analysis, Functional analysis, Differential geometry and Thesis (the author's master thesis) are theories over MKTD3, Constructible sets is one over ZFCT, and Selector proofs is one over MKTDS; they are no systems and are listed on the outlines page only, after the systems. Their folders `Analysis/`, `FunctionalAnalysis/`, `DifferentialGeometry/`, `Thesis/`, `ConstructibleSets/` and `SelectorProofs/` are written by `set_theory_prover/tools/library_outlines.py`; never edit them by hand.
- Never edit `NBGT/`, `MKTDS/`, `BASE/`, `MKTD1A/`, `MKTD2/`, `MKTD3/`, `ZFCT/`, `ROCQ/`, `LEAN3/`, `LEAN4/`, `HoTT/`, `DIHoTT/`, `AnTT/`, `HiObTT/`, `CuAgda/`, `SimplexTT/`, `ISABELLE/`, `Metamath/` or `generated/` by hand.
- When reading formulas, prefer the text mirrors `generated/*.txt` over the multi-megabyte HTML
  pages.
- The search on the front page (`js/search.js`) reads `generated/theory_db.json` and `generated/*_library.json`; a new system
  is added to its list `SYSTEMS`. The libraries over MKTD3 (Analysis and others) publish no such list, so they are not in it.
- Hand-written pages must not state counts or "verified" status; link to generated pages instead.
- Commit generated output separately from hand-written changes, naming the `set_theory_prover`
  commit it was generated from.

Use ordinary links for repeated navigation. Across the site, a destination page may have at most one navigation button, including a link styled as a button. Buttons that operate controls on the current page can be repeated.
