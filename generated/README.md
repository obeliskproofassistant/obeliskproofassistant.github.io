<!--
  AUTO-GENERATED FILE — DO NOT EDIT BY HAND (User Directives #6 & #17).
  Source: set_theory_prover/program/export_certificates_and_bundles.ML
  Generator: Poly/ML batch exporter (set_theory_prover/program/export_certificates_and_bundles.ML)
  Regenerate: cd /botworkspace/set_theory_prover/program && poly -q --use export_certificates_and_bundles.ML </dev/null
-->

# Generated Formal Reference, Proof Certificates & Export Bundles (`generated/`)

**Policy (User Directives #6 & #17):**

- Every file inside `obeliskproofassistant.github.io/generated/` is produced **exclusively** by running Standard ML (`.ML`) generator scripts in `set_theory_prover/program/` via Poly/ML (`poly -q --use ...`).
- AI processes and human operators must **never** hand-edit or Python-generate files inside `generated/`.
- Every generated artifact carries an explicit User Directive #6 provenance header stating its `.ML` source file, generator script, and exact regeneration command.

## Strict MKTD1 / MKTD3 Taxonomy (User Directives #15 & #19)

Across all generated specifications, proof certificates, and symbol pages, Obelisk uses the strict two-tier nomenclature:

1. **Logical Frameworks**: `MKTD1-framework`, `MKTD3-framework`
2. **Proof Assistant Systems / Provers**: `MKTD1-system` (`MKTD1-prover`), `MKTD3-system` (`MKTD3-prover`)
3. **Theories**: `MKTD1-theory`, `MKTD3-theory`

## Regeneration Commands

Run from `/botworkspace/set_theory_prover/program`:

```bash
# 1. Generate MKTD1 reference pages and the symbol indexes
poly -q --use html_generator.ML </dev/null

# 2. Generate the MKTD3 reference pages and proof programs
poly -q --use nbg_html_generator.ML </dev/null

# 3. Generate proof certificates, Lean 4 export, unfolded SML'97 bundle, and this README.md
poly -q --use export_certificates_and_bundles.ML </dev/null
```

## Directory Contents

- [MKTD1 reference](MKTD1/index.html) and [MKTD3 reference](MKTD3/index.html) are the entry points for the two assistants.
- Each assistant has its own `theorems/`, `proofs/`, `definitions/`, `axioms/`, and `symbols/` pages. Follow a theorem name from its outline, then follow the proof link for the checked derivation or proof program.
- The HTML outlines are at `MKTD1/outline_mktd1.html` and `MKTD3/outline_mktd3.html`. The plain-text outlines and JSON reports are in the generated root.
- `certificates/nbg_propositions_as_types.lp`: Experimental Lambdapi-format output. External checking by Lambdapi or Dedukti remains unverified.
- `certificates/recursion_theorem_zf.cert.json`: Arithmetic and induction check report with explicit helper assumptions (legacy filename; not a general ZF recursion proof).
- `export/ObeliskTheorems.lean`: Standalone Lean examples emitted from fixed proof templates. Run `lean export/ObeliskTheorems.lean` from this directory to check those examples.
- `export/obelisk_unfolded.ML`: Standalone MKTD3 SML bundle tested with Poly/ML. CakeML compatibility is checked by a source linter.
