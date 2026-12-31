<!--
  Written by set_theory_prover/program/site/export_certificates_and_bundles.ML. Do not edit it by hand.
-->

# Generated data files

The programs of the repository set_theory_prover write the files of this folder. Its pages are beside it, one folder for each system.

Run in `set_theory_prover/program`:

```bash
bash ../tools/export_site.sh   # the pages and data files of all systems
poly -q --use site/export_certificates_and_bundles.ML </dev/null   # certificates/, export/ and this file
```

| File | Contents |
|---|---|
| `SYSTEM_library.json` | the entries of a system: statements, proofs, and what they use |
| `SYSTEM_outline.txt` | the outline of a system as plain text |
| `SYSTEM.obt`, `SYSTEM.mktd1`, `SYSTEM.mktd2`, `SYSTEM.mktd3`, `SYSTEM.nbgt`, `SYSTEM.mktds`, `SYSTEM.zfct` | the theory file of a system; the ending names the format |
| `theory_db.json` | the entries of MKTD1A |
| `MKTD1A_entries.md`, `proofs.md`, `symbols.md`, `MKTD3_library.md` | indexes as Markdown |
| `MKTD1A_constructor_examples.json` | for constructors of proofs, an entry that uses each |
| `notation.txt` | the notation |
| `certificates/mktd3_arithmetic.json` | 11 theorems of arithmetic over the type Nat of MKTD3, with the proof programs that its checker accepted |
| `export/ObeliskTheorems.lean` | examples in Lean 4, written from fixed templates; `lean export/ObeliskTheorems.lean` checks them |
| `export/obelisk_unfolded.ML` | the MKTD3 modules in one Standard ML file; `poly -q --error-exit < export/obelisk_unfolded.ML` checks it |
| `PEDESTAL_PASS.json` | the last passed run of the checks (tools/pedestal_pass.py) |
| `BUILD.json`, `REPORT_FINGERPRINT.json` | from which sources the files were made |
