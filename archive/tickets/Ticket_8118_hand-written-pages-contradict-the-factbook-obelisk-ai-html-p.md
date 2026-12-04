# Ticket 8118 — Hand-written pages contradict the FACTBOOK: obelisk_ai.html, points_of_view.html

**Project:** obeliskproofassistant.github.io
**Importance:** 7/10
**State:** opened
**Labels:** goals-2026-11-30, priority:high, repo:obeliskproofassistant.github.io

## Description
Goal 2 of obeliskproofassistant.github.io/GOALS.txt: nothing false is published.

## Found on 2026-11-30
`obelisk_ai.html`:
- F is "a complete (Henkin / Lindenbaum) extension of T". FACTBOOK section 2: the theory of the
  intended model (the Henkin wording was retired on 2026-11-25).
- NBGCompiler is "a second, independent MKTD2-style typechecker ... not yet cross-checked (#8092)".
  Since #8096 it is an untrusted front end; every `.nbg` proof is elaborated and checked by
  `DependentTypeChecker`.
- It names `obelisk_kernel.py`, which does not exist.
- "Metalevel 0 vs. Metalevel +1" for object-level vs reflective formulas. FACTBOOK section 6:
  these are strata; all formulas have metalevel 1.

`points_of_view.html`: "Metalevel 0 Ontology", "Non-R.E. Henkin completion F", "Completeness
axioms for the full Henkin theory F" (3.73 and 3.74 are metatheorems, not axioms).

## Plan
Replace restated definitions by links to the glossary; rewrite the rest from FACTBOOK sections
1, 2 and 6. Decide for each page whether it stays linked from the front page or is archived
(decisions.txt, "start").

## Done when
`grep -n -i "henkin\|lindenbaum\|metalevel 0\|obelisk_kernel.py\|8092" *.html` finds nothing
in hand-written pages, and each page has been read against FACTBOOK sections 1, 2 and 6 (note
the result here).
