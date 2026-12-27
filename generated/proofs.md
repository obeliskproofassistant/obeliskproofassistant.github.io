<!-- AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND.
     Source files: set_theory_prover/program/mktd1/main/all.ML,
                   set_theory_prover/program/mktd1/pedestal/typetheory.ML,
                   set_theory_prover/program/mktd1/library/foundations.ML,
                   set_theory_prover/program/mktd1/library/entries.ML
     Generator:    set_theory_prover/program/mktd1/site/MKTD1A_html_generator.ML
     Regenerate:   cd /botworkspace/set_theory_prover && bash tools/export_site.sh --only MKTD1A
-->

# Obelisk Proof Assistant — Theorems & Inference Rules Gallery (MKTD1A-system)

Agent-friendly Markdown edition of all 436 pedestal theorems and inference rules in `MKTD1A-system`.

- **Machine-Readable JSON Database:** [theory_db.json](theory_db.json)
- **MKTD3-system Formulas-as-Types Markdown:** [MKTD3_library.md](MKTD3_library.md)
- **MKTD3-system JSON Database:** [MKTD3_library.json](MKTD3_library.json)
- **Plain-Text Specification:** [MKTD1A_entries.txt](MKTD1A_entries.txt)

## 1. Propositional Logic (1.01-1.20) (1.01-1.20)

Classical propositional calculus axioms (A01-A13), each one closed statement over formulas, and Modus Ponens.

### 1.17 `rul_modus_ponens` — Modus Ponens (Inference Rule)

- **Identifier:** `rul_modus_ponens` (entry `1.17`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Pedestal)`)
- **Formula (Unicode):** `(⟦𝛂⟧, (⟦𝛂⟧⟶⟦𝛃⟧) ─── ⟦𝛃⟧)`
- **Schema of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧, (⟦[𝛂@Fm.Expression]⟧⟶⟦[𝛃@Fm.Expression]⟧) ─── ⟦[𝛃@Fm.Expression]⟧)`
- **Proof Term:** `inference rule; pedestal proof node: PMP_prf (..., ...)`
- **Judgements:** `[(𝛂:Fm), (𝛃:Fm)]`
- **Standalone Certificate:** [proofs/rul_modus_ponens.html](../MKTD1A/rules/rul_modus_ponens.html)

### 1.18 `thm_iff_conjunction` — Biconditional as a conjunction of implications (Theorem)

- **Identifier:** `thm_iff_conjunction` (entry `1.18`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((⟦𝛂⟧⟷⟦𝛃⟧)⟷((⟦𝛂⟧⟶⟦𝛃⟧)∧(⟦𝛃⟧⟶⟦𝛂⟧)))`
- **Schema of Types (Unicode):** `((⟦[𝛂@Fm.Expression]⟧⟷⟦[𝛃@Fm.Expression]⟧)⟷((⟦[𝛂@Fm.Expression]⟧⟶⟦[𝛃@Fm.Expression]⟧)∧(⟦[𝛃@Fm.Expression]⟧⟶⟦[𝛂@Fm.Expression]⟧)))`
- **Proof Term:** `PMP_prf (..., ...)  (62 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_iff_backward`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `62`
- **Judgements:** `[(𝛂:Fm), (𝛃:Fm)]`
- **Pedestal Note:** Proved from axm_prop_iff_forward, axm_prop_iff_backward and axm_prop_iff_intro (the biconditional itself is given by these three axioms, which use implication only): the biconditional (⟦𝛂⟧ ⟷ ⟦𝛃⟧) is equivalent to the conjunction of mutual implications ((⟦𝛂⟧ ⟶ ⟦𝛃⟧) ∧ (⟦𝛃⟧ ⟶ ⟦𝛂⟧)).
- **Standalone Certificate:** [proofs/thm_iff_conjunction.html](../MKTD1A/theorems/thm_iff_conjunction.html)

### 1.19 `thm_empty_conjunction` — The conjunction of no formulas (Theorem)

- **Identifier:** `thm_empty_conjunction` (entry `1.19`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(⋀[]⟷⊤)`
- **Schema of Types (Unicode):** `(⋀[]⟷⊤)`
- **Proof Term:** `PMP_prf (..., ...)  (16 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_verum, axm_prop_iff_intro`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `16`
- **Standalone Certificate:** [proofs/thm_empty_conjunction.html](../MKTD1A/theorems/thm_empty_conjunction.html)

### 1.20 `thm_empty_disjunction` — The disjunction of no formulas (Theorem)

- **Identifier:** `thm_empty_disjunction` (entry `1.20`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(⋁[]⟷⊥)`
- **Schema of Types (Unicode):** `(⋁[]⟷⊥)`
- **Proof Term:** `PMP_prf (..., ...)  (26 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_ex_falso, axm_prop_iff_intro`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `26`
- **Standalone Certificate:** [proofs/thm_empty_disjunction.html](../MKTD1A/theorems/thm_empty_disjunction.html)

## 2. Predicate Logic (2.01-2.08) (2.01-2.08)

Quantifier instantiation, uniqueness quantifiers, variable-binding abstraction rules, and non-empty discourse domain over Classes in MKTD1A-theory.

### 2.02 `rul_forall_instantiation` — Forall Instantiation (Inference Rule)

- **Identifier:** `rul_forall_instantiation` (entry `2.02`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Pedestal)`)
- **Formula (Unicode):** `((⟦𝛗[t/x]⟧⟶⟦𝛃⟧) ─── ((∀(⦃x⦄:⟦X⟧)⟦𝛗⟧)⟶⟦𝛃⟧))`
- **Schema of Types (Unicode):** `((⟦[𝛗@Fm.Expression][[t@Term.Expression]/[x@Variable.Expression]]⟧⟶⟦[𝛃@Fm.Expression]⟧) ─── ((∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛗@Fm.Expression]⟧)⟶⟦[𝛃@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; pedestal proof node: PForaL_prf (...)`
- **Judgements:** `[(t:X.Expression), (X:Type), (x:Variable), (𝛗:Fm)]`
- **Side Condition:** `Fm.FFI((t:X.Expression),x,𝛗)`
- **Pedestal Note:** Pedestal rule ForaL (the sequent left rule), shown for theorems: from a derivation of 𝛗[t/x] ⟶ 𝛃 derive (∀(x:X)𝛗) ⟶ 𝛃. Until 2026-12-05 shown as the premise-free Hilbert-style schema of Universal Instantiation ((∀(x:X)𝛗) ⟶ 𝛗[t/x], i.e., ((forall (x:X) phi) -> phi[t/x])) with substitution side condition Fm.FFI((t:X.Expression), x, 𝛗).
- **Standalone Certificate:** [proofs/rul_forall_instantiation.html](../MKTD1A/rules/rul_forall_instantiation.html)

### 2.03 `rul_exists_instantiation` — Exists Introduction (Inference Rule)

- **Identifier:** `rul_exists_instantiation` (entry `2.03`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Pedestal)`)
- **Formula (Unicode):** `(⟦𝛗[t/x]⟧ ─── (∃(⦃x⦄:⟦X⟧)⟦𝛗⟧))`
- **Schema of Types (Unicode):** `(⟦[𝛗@Fm.Expression][[t@Term.Expression]/[x@Variable.Expression]]⟧ ─── (∃([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛗@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; pedestal proof node: PExisR_prf (...)`
- **Judgements:** `[(t:X.Expression), (X:Type), (x:Variable), (𝛗:Fm)]`
- **Side Condition:** `Fm.FFI((t:X.Expression),x,𝛗)`
- **Pedestal Note:** Pedestal rule ExisR (the sequent right rule): from a derivation of 𝛗[t/x] derive ∃(x:X)𝛗. Until 2026-12-05 shown as the premise-free Hilbert-style schema of Existential Introduction (𝛗[t/x] ⟶ (∃(x:X)𝛗), i.e., (phi[t/x] -> (exists (x:X) phi))) with substitution side condition Fm.FFI((t:X.Expression), x, 𝛗). Dual to Universal Instantiation.
- **Standalone Certificate:** [proofs/rul_exists_instantiation.html](../MKTD1A/rules/rul_exists_instantiation.html)

### 2.04 `rul_forall_abstraction` — Forall Abstraction (Inference Rule)

- **Identifier:** `rul_forall_abstraction` (entry `2.04`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Pedestal)`)
- **Formula (Unicode):** `((⟦𝛃⟧⟶⟦𝛂⟧) ─── (⟦𝛃⟧⟶∀(⦃x⦄:⟦X⟧)⟦𝛂⟧))`
- **Schema of Types (Unicode):** `((⟦[𝛃@Fm.Expression]⟧⟶⟦[𝛂@Fm.Expression]⟧) ─── (⟦[𝛃@Fm.Expression]⟧⟶∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; pedestal proof node: PForaR_prf (...)`
- **Judgements:** `[(X:Type), (x:Variable), (𝛂:Fm), (𝛃:Fm)]`
- **Side Condition:** `NFV(X,x,(𝛃:Fm)) ∧ (¬Ctx.IFV(x,C))`
- **Pedestal Note:** Bernays' first quantifier rule, stated for theorems (empty context C = []); the second side condition is for the pedestal rule with a context C.
- **Standalone Certificate:** [proofs/rul_forall_abstraction.html](../MKTD1A/rules/rul_forall_abstraction.html)

### 2.05 `rul_exists_abstraction` — Exists Abstraction (Inference Rule)

- **Identifier:** `rul_exists_abstraction` (entry `2.05`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Pedestal)`)
- **Formula (Unicode):** `((⟦𝛂⟧⟶⟦𝛃⟧) ─── ((∃(⦃x⦄:⟦X⟧)⟦𝛂⟧)⟶⟦𝛃⟧))`
- **Schema of Types (Unicode):** `((⟦[𝛂@Fm.Expression]⟧⟶⟦[𝛃@Fm.Expression]⟧) ─── ((∃([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧)⟶⟦[𝛃@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; pedestal proof node: PExisL_prf (...)`
- **Judgements:** `[(X:Type), (x:Variable), (𝛂:Fm), (𝛃:Fm)]`
- **Side Condition:** `NFV(X,x,(𝛃:Fm)) ∧ (¬Ctx.IFV(x,C))`
- **Pedestal Note:** Bernays' second quantifier rule, stated for theorems (empty context C = []); the second side condition is for the pedestal rule with a context C.
- **Standalone Certificate:** [proofs/rul_exists_abstraction.html](../MKTD1A/rules/rul_exists_abstraction.html)

### 2.06 `rul_generalisation` — Generalisation (admissible rule) (Inference Rule)

- **Identifier:** `rul_generalisation` (entry `2.06`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Pedestal)`)
- **Formula (Unicode):** `(⟦𝛂⟧ ─── (∀(⦃x⦄:⟦X⟧)⟦𝛂⟧))`
- **Schema of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧ ─── (∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; pedestal proof node: PForaR_prf (...)`
- **Judgements:** `[(x:Variable), (X:Type), (𝛂:Fm)]`
- **Pedestal Note:** Stated for theorems (empty context, where ¬Ctx.IFV(x, []) holds trivially). It is derivable from axm_prop_verum and rul_forall_abstraction with 𝛃 := ⊤. For a non-empty context C see axm_meta_generalisation, which requires ¬Ctx.IFV(v, C).
- **Standalone Certificate:** [proofs/rul_generalisation.html](../MKTD1A/rules/rul_generalisation.html)

## 3. Set/Class-Theoretic Foundations (3.01-3.817) (3.01-3.817)

Impredicative Morse-Kelley (MKTD1A-theory) class comprehension, sethood, ordinals, Dunaev pairs, cardinals, universes, and reflection.

### 3.04 `thm_class_comprehension` — Class comprehension (Theorem)

- **Identifier:** `thm_class_comprehension` (entry `3.04`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(𝛗:Fm)∀(x:Class)((x∈{x|⟦𝛗⟧})⟷((x set)∧⟦𝛗⟧)))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈{[x@Class.Expression]|⟦[𝛗@Fm.Expression]⟧})⟷(([x@Class.Expression] set)∧⟦[𝛗@Fm.Expression]⟧)))`
- **Proof Term:** `PForaR_prf (...)  (70 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro`
- **Definitions Used:** `def_is_set`
- **Pedestal Prf Nodes:** `70`
- **Pedestal Note:** Derived from axm_comprehension_elim, axm_comprehension_intro and def_is_set (a member of a class is a set). At an arbitrary class k, thm_class_comprehension_at_class gives (k ∈ {x | 𝛗}) ⟷ ((k set) ∧ (let x = k in 𝛗)).
- **Standalone Certificate:** [proofs/thm_class_comprehension.html](../MKTD1A/theorems/thm_class_comprehension.html)

### 3.05 `thm_class_comprehension_at_class` — Class comprehension at an arbitrary class (Theorem)

- **Identifier:** `thm_class_comprehension_at_class` (entry `3.05`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(𝛗:Fm)∀(k:Class)((k∈{x|⟦𝛗⟧})⟷((k set)∧(let x = k in ⟦𝛗⟧))))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])∀([k@Variable]:[Class@Type])(([k@Class.Expression]∈{[x@Class.Expression]|⟦[𝛗@Fm.Expression]⟧})⟷(([k@Class.Expression] set)∧(let x = [k@Class.Expression] in ⟦[𝛗@Fm.Expression]⟧))))`
- **Proof Term:** `PForaR_prf (...)  (1249 pedestal proof nodes)`
- **Axioms Used:** `axm_zeta, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_backward, axm_equal_elements, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim`
- **Definitions Used:** `def_class_eq, def_is_set, def_subclass`
- **Pedestal Prf Nodes:** `1249 (expanded: 1981)`
- **Standalone Certificate:** [proofs/thm_class_comprehension_at_class.html](../MKTD1A/theorems/thm_class_comprehension_at_class.html)

### 3.09 `thm_set_in_universal_class` — Every set is a member of V (Theorem)

- **Identifier:** `thm_set_in_universal_class` (entry `3.09`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)((x set)⟶(x∈V)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶([x@Class.Expression]∈V)))`
- **Proof Term:** `PForaR_prf (...)  (122 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_is_set, def_universal_class, def_class_eq, def_subclass`
- **Pedestal Prf Nodes:** `122 (expanded: 229)`
- **Standalone Certificate:** [proofs/thm_set_in_universal_class.html](../MKTD1A/theorems/thm_set_in_universal_class.html)

### 3.10 `thm_not_in_self` — No class is a member of itself (Theorem)

- **Identifier:** `thm_not_in_self` (entry `3.10`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)¬(x∈x))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])¬([x@Class.Expression]∈[x@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (1034 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_universal_class, def_class_eq, def_subclass, def_power_class`
- **Pedestal Prf Nodes:** `1034 (expanded: 1690)`
- **Standalone Certificate:** [proofs/thm_not_in_self.html](../MKTD1A/theorems/thm_not_in_self.html)

### 3.11 `thm_v_is_proper_class` — V is a proper class (Theorem)

- **Identifier:** `thm_v_is_proper_class` (entry `3.11`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(V proper)`
- **Schema of Types (Unicode):** `(V proper)`
- **Proof Term:** `PMP_prf (..., ...)  (1073 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_universal_class, def_class_eq, def_subclass, def_power_class, def_is_proper_class`
- **Pedestal Prf Nodes:** `1073 (expanded: 1957)`
- **Standalone Certificate:** [proofs/thm_v_is_proper_class.html](../MKTD1A/theorems/thm_v_is_proper_class.html)

### 3.13 `thm_empty_set_is_subclass` — Example: “The empty class is a subclass of any class” statement (Theorem)

- **Identifier:** `thm_empty_set_is_subclass` (entry `3.13`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(∅⊆X))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(∅⊆[X@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (162 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_ex_falso`
- **Definitions Used:** `def_empty_set, def_class_eq, def_subclass, def_is_set`
- **Pedestal Prf Nodes:** `162 (expanded: 269)`
- **Pedestal Note:** Derived theorem in MKTD1A from def_subclass, def_empty_set, and axm_prop_ex_falso; checked in MKTD3 as thm_26_emptyset_is_subclass and thm_95_emptyset_subset_all.
- **Standalone Certificate:** [proofs/thm_empty_set_is_subclass.html](../MKTD1A/theorems/thm_empty_set_is_subclass.html)

### 3.15 `thm_left_in_sound` — “Membership respects equality in right argument (container class)” (Theorem)

- **Identifier:** `thm_left_in_sound` (entry `3.15`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X=Y)⟶∀(z:Class)((z∈X)⟷(z∈Y))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression]=[Y@Class.Expression])⟶∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈[X@Class.Expression])⟷([z@Class.Expression]∈[Y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (108 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro`
- **Definitions Used:** `def_class_eq, def_subclass`
- **Pedestal Prf Nodes:** `108`
- **Pedestal Note:** Derived from def_class_eq and def_subclass. Its name refers to X = Y on the left of ⟶, not to the side of ∈ on which X and Y stand.
- **Standalone Certificate:** [proofs/thm_left_in_sound.html](../MKTD1A/theorems/thm_left_in_sound.html)

### 3.16 `thm_right_in_sound` — “Membership respects equality in left argument (element)” (Theorem)

- **Identifier:** `thm_right_in_sound` (entry `3.16`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X=Y)⟶∀(W:Class)((X∈W)⟷(Y∈W))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression]=[Y@Class.Expression])⟶∀([W@Variable]:[Class@Type])(([X@Class.Expression]∈[W@Class.Expression])⟷([Y@Class.Expression]∈[W@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (123 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_backward, axm_equal_elements, axm_prop_iff_intro`
- **Definitions Used:** `def_class_eq`
- **Pedestal Prf Nodes:** `123`
- **Pedestal Note:** Derived from axm_equal_elements, used at X, Y and at Y, X. The names thm_left_in_sound and thm_right_in_sound do not refer to the side of ∈ on which X and Y stand.
- **Standalone Certificate:** [proofs/thm_right_in_sound.html](../MKTD1A/theorems/thm_right_in_sound.html)

### 3.17 `thm_extensionality` — “Extensionality” (Theorem)

- **Identifier:** `thm_extensionality` (entry `3.17`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((∀(z:Class)((z∈X)⟷(z∈Y)))⟶(X=Y)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈[X@Class.Expression])⟷([z@Class.Expression]∈[Y@Class.Expression])))⟶([X@Class.Expression]=[Y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (125 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward`
- **Definitions Used:** `def_class_eq, def_subclass`
- **Pedestal Prf Nodes:** `125`
- **Pedestal Note:** Derived from the definition of class equality, (A = B) ⟷ ((A ⊆ B) ∧ (B ⊆ A)), and def_subclass. Its converse is thm_left_in_sound.
- **Standalone Certificate:** [proofs/thm_extensionality.html](../MKTD1A/theorems/thm_extensionality.html)

### 3.18 `thm_intensionality` — “Intensionality”(admissible) (Theorem)

- **Identifier:** `thm_intensionality` (entry `3.18`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)(((X set)∧(Y set))⟶((∀(W:Class)((X∈W)⟷(Y∈W)))⟶(X=Y))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((([X@Class.Expression] set)∧([Y@Class.Expression] set))⟶((∀([W@Variable]:[Class@Type])(([X@Class.Expression]∈[W@Class.Expression])⟷([Y@Class.Expression]∈[W@Class.Expression])))⟶([X@Class.Expression]=[Y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (391 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_class_eq, def_is_set`
- **Pedestal Prf Nodes:** `391`
- **Pedestal Note:** Take W := {u | u = X}. X is a set, so X ∈ W; hence Y ∈ W, that is Y = X.
- **Standalone Certificate:** [proofs/thm_intensionality.html](../MKTD1A/theorems/thm_intensionality.html)

### 3.21 `thm_power_member_subclass` — A member of the power class of a is a subclass of a (Theorem)

- **Identifier:** `thm_power_member_subclass` (entry `3.21`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(x∈𝒫(A))(x⊆A))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀(x∈𝒫([A@Class.Expression]))([x@Class.Expression]⊆[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (341 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_is_set, def_power_class, def_class_eq, def_subclass`
- **Pedestal Prf Nodes:** `341 (expanded: 555)`
- **Standalone Certificate:** [proofs/thm_power_member_subclass.html](../MKTD1A/theorems/thm_power_member_subclass.html)

### 3.27 `thm_ordinals_is_ordinal` — The class of all ordinals is an ordinal class (Theorem)

- **Identifier:** `thm_ordinals_is_ordinal` (entry `3.27`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isOrdClass(ON)`
- **Schema of Types (Unicode):** `isOrdClass(ON)`
- **Proof Term:** `PMP_prf (..., ...)  (712 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim`
- **Definitions Used:** `def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_ordinal_class, def_transitive_class`
- **Pedestal Prf Nodes:** `712 (expanded: 1033)`
- **Pedestal Note:** Pedestal proof term (thm_on_is_ordinal and thm_on_is_transitive : Thm); combined with thm_not_in_self, this directly yields the Burali-Forti properness theorem (thm_burali_forti_on_proper : Proper(ON)).
- **Standalone Certificate:** [proofs/thm_ordinals_is_ordinal.html](../MKTD1A/theorems/thm_ordinals_is_ordinal.html)

### 3.28 `thm_on_member_subclass` — A member of ON is a subclass of ON (Theorem)

- **Identifier:** `thm_on_member_subclass` (entry `3.28`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B∈ON)(B⊆ON))`
- **Schema of Types (Unicode):** `(∀(B∈ON)([B@Class.Expression]⊆ON))`
- **Proof Term:** `PAlias_prf ("fwd") (...)  (557 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim`
- **Definitions Used:** `def_transitive_class, def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_ordinal_class`
- **Pedestal Prf Nodes:** `557 (expanded: 771)`
- **Standalone Certificate:** [proofs/thm_on_member_subclass.html](../MKTD1A/theorems/thm_on_member_subclass.html)

### 3.29 `thm_burali_forti_on_proper` — ON is a proper class (Burali-Forti) (Theorem)

- **Identifier:** `thm_burali_forti_on_proper` (entry `3.29`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(ON proper)`
- **Schema of Types (Unicode):** `(ON proper)`
- **Proof Term:** `PMP_prf (..., ...)  (1194 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_ordinal_class, def_transitive_class, def_universal_class, def_power_class, def_is_proper_class`
- **Pedestal Prf Nodes:** `1194 (expanded: 2989)`
- **Standalone Certificate:** [proofs/thm_burali_forti_on_proper.html](../MKTD1A/theorems/thm_burali_forti_on_proper.html)

### 3.71 `thm_simple_conditional_true` — simple_if at true (polymorphic non-dependent conditional over Type) (Theorem)

- **Identifier:** `thm_simple_conditional_true` (entry `3.71`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(⟦CIF ⊤ THEN A ELSE B FI⟧=A))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(⟦CIF ⊤ THEN [A@Class.Expression] ELSE [B@Class.Expression] FI⟧=[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (497 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_verum`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set`
- **Pedestal Prf Nodes:** `497`
- **Pedestal Note:** The polymorphic conditional simple_if(T, b, t1, t2) on the elements of a type T: in MKTD1A a type is a class and Bool is {⊤, ⊥}, so its computation rules are those of the class conditional def_class_conditional. This is the rule for b = ⊤ (the rule for b = ⊥ is thm_simple_conditional_false), derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_simple_conditional_true.html](../MKTD1A/theorems/thm_simple_conditional_true.html)

### 3.72 `thm_simple_conditional_false` — simple_if at false (polymorphic non-dependent conditional over Type) (Theorem)

- **Identifier:** `thm_simple_conditional_false` (entry `3.72`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(⟦CIF ⊥ THEN A ELSE B FI⟧=B))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(⟦CIF ⊥ THEN [A@Class.Expression] ELSE [B@Class.Expression] FI⟧=[B@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (498 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set`
- **Pedestal Prf Nodes:** `498`
- **Pedestal Note:** The second computation rule of the polymorphic conditional (the first is thm_simple_conditional_true): with b = ⊥ the conditional selects its second branch; derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_simple_conditional_false.html](../MKTD1A/theorems/thm_simple_conditional_false.html)

### 3.73 `thm_dependent_conditional_true` — if_dep at true (dependent conditional over (Bool → Type)) (Theorem)

- **Identifier:** `thm_dependent_conditional_true` (entry `3.73`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(y:Class)∀(X:Class)∀(Y:Class)((x∈X)⟶(⟦CIF ⊤ THEN x ELSE y FI⟧∈⟦CIF ⊤ THEN X ELSE Y FI⟧)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([x@Class.Expression]∈[X@Class.Expression])⟶(⟦CIF ⊤ THEN [x@Class.Expression] ELSE [y@Class.Expression] FI⟧∈⟦CIF ⊤ THEN [X@Class.Expression] ELSE [Y@Class.Expression] FI⟧)))`
- **Proof Term:** `PForaR_prf (...)  (2234 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_verum, axm_equal_elements`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set`
- **Pedestal Prf Nodes:** `2234 (expanded: 2692)`
- **Pedestal Note:** The dependent version of thm_simple_conditional_true: the type T(b) of the result depends on the Boolean b. For the family T(⊤) = X, T(⊥) = Y the selected element lies in the selected type CIF b THEN X ELSE Y FI; derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_dependent_conditional_true.html](../MKTD1A/theorems/thm_dependent_conditional_true.html)

### 3.74 `thm_dependent_conditional_false` — if_dep at false (dependent conditional over (Bool → Type)) (Theorem)

- **Identifier:** `thm_dependent_conditional_false` (entry `3.74`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(y:Class)∀(X:Class)∀(Y:Class)((y∈Y)⟶(⟦CIF ⊥ THEN x ELSE y FI⟧∈⟦CIF ⊥ THEN X ELSE Y FI⟧)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([y@Class.Expression]∈[Y@Class.Expression])⟶(⟦CIF ⊥ THEN [x@Class.Expression] ELSE [y@Class.Expression] FI⟧∈⟦CIF ⊥ THEN [X@Class.Expression] ELSE [Y@Class.Expression] FI⟧)))`
- **Proof Term:** `PForaR_prf (...)  (2238 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set`
- **Pedestal Prf Nodes:** `2238 (expanded: 2696)`
- **Pedestal Note:** The second branch of the dependent conditional (the first is thm_dependent_conditional_true): for b = ⊥ the selected element y lies in the selected type CIF ⊥ THEN X ELSE Y FI = Y; derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_dependent_conditional_false.html](../MKTD1A/theorems/thm_dependent_conditional_false.html)

### 3.77 `thm_inter_of_equals_right` — The intersection of two equal classes is the second (Theorem)

- **Identifier:** `thm_inter_of_equals_right` (entry `3.77`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A=B)⟶((A∩B)=B)))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression]=[B@Class.Expression])⟶(([A@Class.Expression]∩[B@Class.Expression])=[B@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1074 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_binary_intersection`
- **Pedestal Prf Nodes:** `1074 (expanded: 1716)`
- **Standalone Certificate:** [proofs/thm_inter_of_equals_right.html](../MKTD1A/theorems/thm_inter_of_equals_right.html)

### 3.78 `thm_inter_of_equals_left` — The intersection of two equal classes is the first (Theorem)

- **Identifier:** `thm_inter_of_equals_left` (entry `3.78`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A=B)⟶((A∩B)=A)))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression]=[B@Class.Expression])⟶(([A@Class.Expression]∩[B@Class.Expression])=[A@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (487 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_binary_intersection`
- **Pedestal Prf Nodes:** `487 (expanded: 2630)`
- **Standalone Certificate:** [proofs/thm_inter_of_equals_left.html](../MKTD1A/theorems/thm_inter_of_equals_left.html)

### 3.96 `thm_family_evaluation` — Evaluation on the domain is the union of the fibre (Theorem)

- **Identifier:** `thm_family_evaluation` (entry `3.96`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(x∈Dom(F))(F(x)=⋃{s|(x,s)∈F}))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀(x∈Dom([F@Class.Expression]))([F@Class.Expression]([x@Class.Expression])=⋃{[s@Class.Expression]|([x@Class.Expression],[s@Class.Expression])∈[F@Class.Expression]}))`
- **Proof Term:** `PForaR_prf (...)  (974 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_value_at_arg, def_big_domain, def_class_eq, def_subclass, def_is_set`
- **Pedestal Prf Nodes:** `974 (expanded: 1509)`
- **Pedestal Note:** For every class F, x ∈ Dom(F) supplies a witness s with (x, s) ∈ F by def_big_domain. The conditional in def_value_at_arg therefore selects the union of the fibre at x.
- **Standalone Certificate:** [proofs/thm_family_evaluation.html](../MKTD1A/theorems/thm_family_evaluation.html)

### 3.97 `thm_sigma_model` — “Dependent Sum (Sigma-Type)” model over a family (Theorem)

- **Identifier:** `thm_sigma_model` (entry `3.97`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(x:Class)∀(y:Class)((F family)⟶(((x∈Dom(F))∧(y∈F(x)))⟷((x,y)∈{s|∃(a:Class)∃(b:Class)((s=(a,b))∧(a∈Dom(F))∧(b∈F(a)))}))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(([F@Class.Expression] family)⟶((([x@Class.Expression]∈Dom([F@Class.Expression]))∧([y@Class.Expression]∈[F@Class.Expression]([x@Class.Expression])))⟷(([x@Class.Expression],[y@Class.Expression])∈{[s@Class.Expression]|∃([a@Variable]:[Class@Type])∃([b@Variable]:[Class@Type])(([s@Class.Expression]=([a@Class.Expression],[b@Class.Expression]))∧([a@Class.Expression]∈Dom([F@Class.Expression]))∧([b@Class.Expression]∈[F@Class.Expression]([a@Class.Expression])))}))))`
- **Proof Term:** `PForaR_prf (...)  (2808 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Pedestal Prf Nodes:** `2808 (expanded: 18467151)`
- **Pedestal Note:** This is the explicit comprehension construction. The membership criterion for the named class Sigma(F) appears in thm_dependent_sum_pairs for arbitrary F. (→) x and y are sets, so (x, y) is a set and lies in the comprehension class with a := x, b := y. (←) Comprehension gives (x, y) = (a, b), and injectivity of the Dunaev pair (thm_dunaev_first_projection, thm_dunaev_second_projection) gives x = a and y = b.
- **Standalone Certificate:** [proofs/thm_sigma_model.html](../MKTD1A/theorems/thm_sigma_model.html)

### 3.100 `thm_set_valued_domain` — The domain and the set-valued domain of a set-valued class are equal (Theorem)

- **Identifier:** `thm_set_valued_domain` (entry `3.100`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)((F set-valued)⟶(dom(F)=Dom(F))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(([F@Class.Expression] set-valued)⟶(dom([F@Class.Expression])=Dom([F@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (918 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued`
- **Pedestal Prf Nodes:** `918 (expanded: 7213)`
- **Standalone Certificate:** [proofs/thm_set_valued_domain.html](../MKTD1A/theorems/thm_set_valued_domain.html)

### 3.101 `thm_class_map_by_image` — Class maps in terms of the domain and the image (Theorem)

- **Identifier:** `thm_class_map_by_image` (entry `3.101`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(A:Class)∀(B:Class)((G:A→B)⟷(((G class-function)∧(Dom(G)=A))∧(G[A]⊆B))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([G@Class.Expression]:[A@Class.Expression]→[B@Class.Expression])⟷((([G@Class.Expression] class-function)∧(Dom([G@Class.Expression])=[A@Class.Expression]))∧([G@Class.Expression][[A@Class.Expression]]⊆[B@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (12956 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range`
- **Pedestal Prf Nodes:** `12956 (expanded: 11322648)`
- **Standalone Certificate:** [proofs/thm_class_map_by_image.html](../MKTD1A/theorems/thm_class_map_by_image.html)

### 3.103 `thm_card_less_eq_iff_injection_on_superdomain` — Equivalence of exact-domain and extended injection witnesses (Theorem)

- **Identifier:** `thm_card_less_eq_iff_injection_on_superdomain` (entry `3.103`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A≼B)⟷(∃(F:Class)((((F class-function)∧(A⊆Dom(F)))∧(F[A]⊆B))∧(F injective)))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression]≼[B@Class.Expression])⟷(∃([F@Variable]:[Class@Type])(((([F@Class.Expression] class-function)∧([A@Class.Expression]⊆Dom([F@Class.Expression])))∧([F@Class.Expression][[A@Class.Expression]]⊆[B@Class.Expression]))∧([F@Class.Expression] injective)))))`
- **Proof Term:** `PForaR_prf (...)  (18111 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `18111 (expanded: 154298211)`
- **Standalone Certificate:** [proofs/thm_card_less_eq_iff_injection_on_superdomain.html](../MKTD1A/theorems/thm_card_less_eq_iff_injection_on_superdomain.html)

### 3.108 `thm_size_limitation` — Limitation of size (Theorem)

- **Identifier:** `thm_size_limitation` (entry `3.108`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X∈V)⟷(|X|≺|V|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression]∈V)⟷(|[X@Class.Expression]|≺|V|)))`
- **Proof Term:** `PForaR_prf (...)  (18 pedestal proof nodes)`
- **Axioms Used:** `axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `18`
- **Pedestal Note:** Derived from axm_size_limitation_elim and axm_size_limitation_intro.
- **Standalone Certificate:** [proofs/thm_size_limitation.html](../MKTD1A/theorems/thm_size_limitation.html)

### 3.119 `thm_universal_class_inductive` — Class of all sets is successor-inductive (Peano-inductive) (Theorem)

- **Identifier:** `thm_universal_class_inductive` (entry `3.119`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isIndClass(V)`
- **Schema of Types (Unicode):** `isIndClass(V)`
- **Proof Term:** `PMP_prf (..., ...)  (5250 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_verum, axm_pair_set, axm_tarski_universes, axm_equal_elements`
- **Definitions Used:** `def_empty_set, def_class_eq, def_subclass, def_is_set, def_universal_class, def_unordered_pair, def_pairful_class, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_singleton_set, def_binary_union, def_successor, def_inductive_class`
- **Pedestal Prf Nodes:** `5250 (expanded: 13211)`
- **Pedestal Note:** Pedestal proof thm_3_58_v_inductive: ∅ ∈ V (axm_omega_is_set, axm_heredity); for a ∈ V, V is pairful (PairSetAx) and closed under ⋃ (thm_union), so a ∪ {a} = ⋃{a, {a}} ∈ V; folded with def_inductive_class.
- **Standalone Certificate:** [proofs/thm_universal_class_inductive.html](../MKTD1A/theorems/thm_universal_class_inductive.html)

### 3.120 `thm_omega_inductive` — Intersection of all successor-inductive (Peano-inductive) classes is a successor-inductive class itself (ω is the ⊆-least successor-inductive class) (Theorem)

- **Identifier:** `thm_omega_inductive` (entry `3.120`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isIndClass(ω)`
- **Schema of Types (Unicode):** `isIndClass(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (136 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_equal_elements`
- **Definitions Used:** `def_successor, def_subclass, def_class_eq, def_inductive_class, def_omega`
- **Pedestal Prf Nodes:** `136 (expanded: 6844)`
- **Pedestal Note:** isIndClass(ω) follows from def_omega and def_inductive_class alone: def_omega has no (x set) guard, so ∅ ∈ ω and closure under successor hold directly. Together with def_omega, ω is the ⊆-least inductive class.
- **Standalone Certificate:** [proofs/thm_omega_inductive.html](../MKTD1A/theorems/thm_omega_inductive.html)

### 3.121 `thm_ordinals_inductive` — Class of all ordinal numbers is successor-inductive (Peano-inductive) (Theorem)

- **Identifier:** `thm_ordinals_inductive` (entry `3.121`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isIndClass(ON)`
- **Schema of Types (Unicode):** `isIndClass(ON)`
- **Proof Term:** `PMP_prf (..., ...)  (2818 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_exponent, axm_equal_elements`
- **Definitions Used:** `def_empty_set, def_class_eq, def_subclass, def_is_set, def_transitive_class, def_ordinal_class, def_class_of_ordinals, def_power_class, def_binary_union, def_singleton_set, def_successor, def_inductive_class`
- **Pedestal Prf Nodes:** `2818 (expanded: 9154)`
- **Pedestal Note:** No union axiom is needed: for a transitive set a, a ∪ {a} ⊆ 𝒫(a), so a ∪ {a} is a set by axm_exponent and axm_heredity, and it is an ordinal.
- **Standalone Certificate:** [proofs/thm_ordinals_inductive.html](../MKTD1A/theorems/thm_ordinals_inductive.html)

### 3.122 `thm_omega_transitive` — ω is transitive (Theorem)

- **Identifier:** `thm_omega_transitive` (entry `3.122`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isTransClass(ω)`
- **Schema of Types (Unicode):** `isTransClass(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (3669 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_equal_elements`
- **Definitions Used:** `def_empty_set, def_class_eq, def_subclass, def_is_set, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_binary_union, def_singleton_set`
- **Pedestal Prf Nodes:** `3669 (expanded: 14448)`
- **Pedestal Note:** Pedestal proof term (thm_3_61_omega_transitive : Thm): proved by Peano induction on the inductive class { a : Class | (a in ω) /\ ((a c= ω) /\ (a ordinal)) } via def_omega.
- **Standalone Certificate:** [proofs/thm_omega_transitive.html](../MKTD1A/theorems/thm_omega_transitive.html)

### 3.123 `thm_omega_ordinal` — ω is ordinal (Theorem)

- **Identifier:** `thm_omega_ordinal` (entry `3.123`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isOrdClass(ω)`
- **Schema of Types (Unicode):** `isOrdClass(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (7361 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_equal_elements`
- **Definitions Used:** `def_empty_set, def_class_eq, def_subclass, def_is_set, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_binary_union, def_singleton_set`
- **Pedestal Prf Nodes:** `7361 (expanded: 28919)`
- **Pedestal Note:** Pedestal proof term (thm_3_62_omega_ordinal : Thm): proved by Peano induction on { a : Class | (a in ω) /\ ((a c= ω) /\ (a ordinal)) } showing both isTransClass(ω) and that every element of ω is a transitive ordinal.
- **Standalone Certificate:** [proofs/thm_omega_ordinal.html](../MKTD1A/theorems/thm_omega_ordinal.html)

### 3.124 `thm_omega_in_ordinals` — ω is in the class of all ordinal numbers (sets) (Theorem)

- **Identifier:** `thm_omega_in_ordinals` (entry `3.124`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(ω∈ON)`
- **Schema of Types (Unicode):** `(ω∈ON)`
- **Proof Term:** `PMP_prf (..., ...)  (7488 pedestal proof nodes)`
- **Axioms Used:** `axm_omega_is_set, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_ex_falso, axm_heredity, axm_equal_elements`
- **Definitions Used:** `def_empty_set, def_class_eq, def_subclass, def_is_set, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_binary_union, def_singleton_set, def_class_of_ordinals`
- **Pedestal Prf Nodes:** `7488 (expanded: 29153)`
- **Pedestal Note:** Pedestal proof term (thm_3_63_omega_in_on : Thm): combines axm_omega_is_set (POmegaSetAx_prf) with isOrdClass(ω) (thm_3_62_omega_ordinal) via def_class_of_ordinals.
- **Standalone Certificate:** [proofs/thm_omega_in_ordinals.html](../MKTD1A/theorems/thm_omega_in_ordinals.html)

### 3.126 `thm_omega_cardinal` — ω is cardinal (Theorem)

- **Identifier:** `thm_omega_cardinal` (entry `3.126`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isCard(ω)`
- **Schema of Types (Unicode):** `isCard(ω)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (21 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_omega_is_set, axm_prop_iff_forward, axm_prop_ex_falso, axm_heredity, axm_equal_elements, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_cardinal, def_class_eq, def_subclass, def_is_set, def_empty_set, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_binary_union, def_singleton_set, def_class_of_ordinals, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_set2, def_set1, def_set0, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_unary_intersection, def_binary_intersection, def_cardinality, def_class_injection`
- **Pedestal Prf Nodes:** `21 (expanded: 421133914)`
- **Pedestal Note:** By def_is_cardinal with K := ω it suffices that |ω| = ω (def_cardinality). |ω| ⊆ ω because the identity on ω witnesses ω ≼ ω. ω ⊆ |ω| uses two inductions: every ordinal a satisfies n ∈ a or a ⊆ n for each n ∈ ω (EpsIndAx), and the finite pigeonhole principle ¬(ω ≼ n) for n ∈ ω.
- **Standalone Certificate:** [proofs/thm_omega_cardinal.html](../MKTD1A/theorems/thm_omega_cardinal.html)

### 3.127 `thm_set_less_than_universal_class` — Every set is strictly smaller than the universal class (Theorem)

- **Identifier:** `thm_set_less_than_universal_class` (entry `3.127`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B∈V)(B≺V))`
- **Schema of Types (Unicode):** `(∀(B∈V)([B@Class.Expression]≺V))`
- **Proof Term:** `PForaR_prf (...)  (7041 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_verum, axm_prop_neg_elim, axm_prop_excluded_middle, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_at_most_one, def_injective`
- **Pedestal Prf Nodes:** `7041 (expanded: 79268637)`
- **Standalone Certificate:** [proofs/thm_set_less_than_universal_class.html](../MKTD1A/theorems/thm_set_less_than_universal_class.html)

### 3.128 `thm_cardinality_of_universal_class` — The cardinality of the universal class (Theorem)

- **Identifier:** `thm_cardinality_of_universal_class` (entry `3.128`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(|V|=ON)`
- **Schema of Types (Unicode):** `(|V|=ON)`
- **Proof Term:** `PAlias_prf ("eq_trans") (...)  (1857 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_verum, axm_prop_neg_elim, axm_prop_excluded_middle, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_cardinality, def_class_eq, def_subclass, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less, def_card_less_eq, def_universal_class, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_at_most_one, def_injective`
- **Pedestal Prf Nodes:** `1857 (expanded: 79271791)`
- **Standalone Certificate:** [proofs/thm_cardinality_of_universal_class.html](../MKTD1A/theorems/thm_cardinality_of_universal_class.html)

### 3.129 `thm_ordinals_cardinal` — ON is a cardinal class (Theorem)

- **Identifier:** `thm_ordinals_cardinal` (entry `3.129`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isCard(ON)`
- **Schema of Types (Unicode):** `isCard(ON)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (20 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_verum, axm_prop_neg_elim, axm_prop_excluded_middle, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_is_cardinal, def_cardinality, def_class_eq, def_subclass, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less, def_card_less_eq, def_universal_class, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_at_most_one, def_injective`
- **Pedestal Prf Nodes:** `20 (expanded: 79271810)`
- **Pedestal Note:** Witness K := V in def_is_cardinal. No ordinal a satisfies V ≼ a: such an a is a set, hence a ∈ V, and thm_set_less_than_universal_class gives a ≺ V, a contradiction. So the intersection in def_cardinality is taken over the empty class, and |V| = ON.
- **Standalone Certificate:** [proofs/thm_ordinals_cardinal.html](../MKTD1A/theorems/thm_ordinals_cardinal.html)

### 3.130 `thm_universal_class_not_cardinal` — Class of all sets is not a cardinal class (Theorem)

- **Identifier:** `thm_universal_class_not_cardinal` (entry `3.130`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(¬isCard(V))`
- **Schema of Types (Unicode):** `(¬isCard(V))`
- **Proof Term:** `PNegR_prf (...)  (8975 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_pair_set, axm_prop_verum, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_equal_elements, axm_prop_neg_elim`
- **Definitions Used:** `def_is_cardinal, def_universal_class, def_class_eq, def_subclass, def_is_set, def_unordered_pair, def_pairful_class, def_empty_set, def_singleton_set, def_cardinality, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_transitive_class`
- **Pedestal Prf Nodes:** `8975 (expanded: 17227)`
- **Pedestal Note:** Pedestal proof term (thm_3_67_v_not_cardinal : Thm): proved from first principles by constructing {{emptyset}} in V, showing {{emptyset}} is not transitive and hence not in ON, whereas |K| c= ON for every class K.
- **Standalone Certificate:** [proofs/thm_universal_class_not_cardinal.html](../MKTD1A/theorems/thm_universal_class_not_cardinal.html)

### 3.133 `thm_omega_not_class_preuniverse` — Omega fails pair closure (Theorem)

- **Identifier:** `thm_omega_not_class_preuniverse` (entry `3.133`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(¬(ω class-preuniverse))`
- **Schema of Types (Unicode):** `(¬(ω class-preuniverse))`
- **Proof Term:** `PNegR_prf (...)  (3801 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_neg_elim`
- **Definitions Used:** `def_is_set, def_unordered_pair, def_class_eq, def_subclass, def_binary_union, def_successor, def_inductive_class, def_omega, def_singleton, def_transitive_class, def_ordinal_class, def_empty_set, def_singleton_set, def_pairful_class, def_class_preuniverse`
- **Pedestal Prf Nodes:** `3801 (expanded: 144368)`
- **Standalone Certificate:** [proofs/thm_omega_not_class_preuniverse.html](../MKTD1A/theorems/thm_omega_not_class_preuniverse.html)

### 3.134 `thm_universal_tightness_iff_proper_class_injections` — Tightness of V in terms of injections into proper classes (Theorem)

- **Identifier:** `thm_universal_tightness_iff_proper_class_injections` (entry `3.134`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(isTight(V)⟷(∀(B:Class)((B proper)⟶(V≼B))))`
- **Schema of Types (Unicode):** `(isTight(V)⟷(∀([B@Variable]:[Class@Type])(([B@Class.Expression] proper)⟶(V≼[B@Class.Expression]))))`
- **Proof Term:** `PMP_prf (..., ...)  (482 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_verum, axm_prop_neg_elim, axm_prop_excluded_middle, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_tight_class, def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_at_most_one, def_injective`
- **Pedestal Prf Nodes:** `482 (expanded: 79269574)`
- **Standalone Certificate:** [proofs/thm_universal_tightness_iff_proper_class_injections.html](../MKTD1A/theorems/thm_universal_tightness_iff_proper_class_injections.html)

### 3.135 `thm_universal_tightness_implies_ordinal_injection` — Tightness of V gives an injection of all sets into the ordinals (Theorem)

- **Identifier:** `thm_universal_tightness_implies_ordinal_injection` (entry `3.135`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(isTight(V)⟶(V≼ON))`
- **Schema of Types (Unicode):** `(isTight(V)⟶(V≼ON))`
- **Proof Term:** `PImplR_prf (...)  (27 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_verum, axm_prop_neg_elim, axm_prop_excluded_middle, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_tight_class, def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_at_most_one, def_injective, def_class_of_ordinals, def_ordinal_class, def_transitive_class`
- **Pedestal Prf Nodes:** `27 (expanded: 79272588)`
- **Standalone Certificate:** [proofs/thm_universal_tightness_implies_ordinal_injection.html](../MKTD1A/theorems/thm_universal_tightness_implies_ordinal_injection.html)

### 3.136 `thm_tightness_implies_union` — Tightness of V gives the union axiom, without Tarski's axiom (Theorem)

- **Identifier:** `thm_tightness_implies_union` (entry `3.136`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(isTight(V)⟶∀(x:Class)((x set)⟶(⋃x set)))`
- **Schema of Types (Unicode):** `(isTight(V)⟶∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶(⋃[x@Class.Expression] set)))`
- **Proof Term:** `PImplR_prf (...)  (52964 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set`
- **Definitions Used:** `def_card_less_eq, def_tight_class, def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_at_most_one, def_injective, def_kuratowski_pair`
- **Pedestal Prf Nodes:** `52964 (expanded: 1811915628)`
- **Standalone Certificate:** [proofs/thm_tightness_implies_union.html](../MKTD1A/theorems/thm_tightness_implies_union.html)

### 3.137 `thm_union_iff_tightness` — The union axiom and the tightness of V are equivalent, without Tarski's axiom (Theorem)

- **Identifier:** `thm_union_iff_tightness` (entry `3.137`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((∀(x:Class)((x set)⟶(⋃x set)))⟷isTight(V))`
- **Schema of Types (Unicode):** `((∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶(⋃[x@Class.Expression] set)))⟷isTight(V))`
- **Proof Term:** `PMP_prf (..., ...)  (2565 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_exponent, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less_eq, def_tight_class, def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_at_most_one, def_injective, def_kuratowski_pair, def_family, def_has_concentrated_values, def_exists_unique, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_cardinality, def_unary_intersection, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `2565 (expanded: 98325783863)`
- **Standalone Certificate:** [proofs/thm_union_iff_tightness.html](../MKTD1A/theorems/thm_union_iff_tightness.html)

### 3.138 `thm_epsilon_induction_iff_regularity` — Regularity is equivalent to ∈-induction (Theorem)

- **Identifier:** `thm_epsilon_induction_iff_regularity` (entry `3.138`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((∀(X:Class)((𝒫(X)⊆X)⟶(V⊆X)))⟷(∀(A:Class)((∃(x:Class)(x∈A))⟶∃(x∈A)(∀(y∈x)(¬(y∈A))))))`
- **Schema of Types (Unicode):** `((∀([X@Variable]:[Class@Type])((𝒫([X@Class.Expression])⊆[X@Class.Expression])⟶(V⊆[X@Class.Expression])))⟷(∀([A@Variable]:[Class@Type])((∃([x@Variable]:[Class@Type])([x@Class.Expression]∈[A@Class.Expression]))⟶∃(x∈[A@Class.Expression])(∀(y∈[x@Class.Expression])(¬([y@Class.Expression]∈[A@Class.Expression]))))))`
- **Proof Term:** `PMP_prf (..., ...)  (1995 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_verum`
- **Definitions Used:** `def_subclass, def_is_set, def_power_class, def_class_eq, def_universal_class`
- **Pedestal Prf Nodes:** `1995 (expanded: 2651)`
- **Standalone Certificate:** [proofs/thm_epsilon_induction_iff_regularity.html](../MKTD1A/theorems/thm_epsilon_induction_iff_regularity.html)

### 3.139 `thm_regularity` — Regularity: every nonempty class has a member disjoint from it (Theorem)

- **Identifier:** `thm_regularity` (entry `3.139`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)((∃(x:Class)(x∈A))⟶∃(x∈A)(∀(y∈x)(¬(y∈A)))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])((∃([x@Variable]:[Class@Type])([x@Class.Expression]∈[A@Class.Expression]))⟶∃(x∈[A@Class.Expression])(∀(y∈[x@Class.Expression])(¬([y@Class.Expression]∈[A@Class.Expression])))))`
- **Proof Term:** `PAlias_prf ("fwd") (...)  (14 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_subclass, def_is_set, def_power_class, def_class_eq, def_universal_class`
- **Pedestal Prf Nodes:** `14 (expanded: 2664)`
- **Standalone Certificate:** [proofs/thm_regularity.html](../MKTD1A/theorems/thm_regularity.html)

### 3.140 `thm_universal_class_is_class_universe` — The class of all sets is a class-universe (Theorem)

- **Identifier:** `thm_universal_class_is_class_universe` (entry `3.140`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(V class-universe)`
- **Schema of Types (Unicode):** `(V class-universe)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (1396 pedestal proof nodes)`
- **Axioms Used:** `axm_omega_is_set, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_exponent, axm_prop_neg_elim, axm_prop_excluded_middle, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_tarski_universes, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_universe, def_is_set, def_universal_class, def_class_eq, def_subclass, def_class_preuniverse, def_transitive_class, def_hereditary_class, def_powerful_class, def_tight_class, def_card_less, def_card_less_eq, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_at_most_one, def_injective, def_family, def_has_concentrated_values, def_exists_unique, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_cardinality, def_unary_intersection, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `1396 (expanded: 96532768902)`
- **Pedestal Note:** The proof unfolds def_class_universe into ω ∈ V (axm_omega_is_set) and (V class-preuniverse) (def_class_preuniverse), proving each closure part: V is transitive; hereditary (axm_heredity); powerful (axm_exponent); tight (thm_universal_class_is_tight: global choice enumerates V by the ordinals, thm_universe_injects_into_ordinals); pairful (pair sets, def_unordered_pair).
- **Standalone Certificate:** [proofs/thm_universal_class_is_class_universe.html](../MKTD1A/theorems/thm_universal_class_is_class_universe.html)

### 3.143 `thm_transitive_class_induction` — General form of the transfinite ∈-induction principle on a transitive class (Theorem)

- **Identifier:** `thm_transitive_class_induction` (entry `3.143`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)((isTransClass(K)∧((K∩𝒫(A))⊆A))⟶(K⊆A)))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((isTransClass([K@Class.Expression])∧(([K@Class.Expression]∩𝒫([A@Class.Expression]))⊆[A@Class.Expression]))⟶([K@Class.Expression]⊆[A@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1866 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_regularity`
- **Definitions Used:** `def_is_set, def_universal_class, def_class_eq, def_subclass, def_power_class, def_transitive_class, def_binary_intersection`
- **Pedestal Prf Nodes:** `1866 (expanded: 2950)`
- **Pedestal Note:** Proved from axm_regularity applied to W = {x | (x ∈ K) ⟶ (x ∈ A)}. This is ∈-induction, not the successor induction of def_inductive_class.
- **Standalone Certificate:** [proofs/thm_transitive_class_induction.html](../MKTD1A/theorems/thm_transitive_class_induction.html)

### 3.144 `rul_soundness_of_full_theory` — Soundness of the theory ℱ (Inference Rule)

- **Identifier:** `rul_soundness_of_full_theory` (entry `3.144`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Pedestal)`)
- **Formula (Unicode):** `((ℱ,[]⊢𝛂) ─── ⟦𝛂⟧)`
- **Schema of Types (Unicode):** `((ℱ,[]⊢[𝛂@Fm.Expression]) ─── ⟦[𝛂@Fm.Expression]⟧)`
- **Proof Term:** `inference rule; pedestal proof node: PCredo_prf (...)`
- **Pedestal Note:** ⟦φ⟧ means that φ is true in the fixed intended model M. rul_soundness_of_full_theory-stm_negation_completeness_of_full_theory and axm_meta_conecessitation are reflective formulas (they mention derivability), so they never occur inside a class comprehension or a definition, which take only object-level formulas (Fm₀). For this reason the diagonal lemma cannot produce a liar sentence or a Löb fixed point ψ ⟷ ((ℱ, [] ⊢ ψ) ⟶ φ).
- **Standalone Certificate:** [proofs/rul_soundness_of_full_theory.html](../MKTD1A/rules/rul_soundness_of_full_theory.html)

### 3.148 `thm_dunaev_first_projection` — First projection of Dunaev's tagged ordered pair (Theorem)

- **Identifier:** `thm_dunaev_first_projection` (entry `3.148`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(pr1((A,B))=A))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(pr1(([A@Class.Expression],[B@Class.Expression]))=[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (74298 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_first_projection, def_tagged_projection`
- **Pedestal Prf Nodes:** `74298 (expanded: 729020)`
- **Pedestal Note:** The first component is recovered by the tag 1 = {∅}, also when A and B are proper classes. With thm_dunaev_second_projection this gives injectivity of the pair: (A, B) = (C, D) ⟶ ((A = C) ∧ (B = D)).
- **Standalone Certificate:** [proofs/thm_dunaev_first_projection.html](../MKTD1A/theorems/thm_dunaev_first_projection.html)

### 3.149 `thm_dunaev_second_projection` — Second projection of Dunaev's tagged ordered pair (Theorem)

- **Identifier:** `thm_dunaev_second_projection` (entry `3.149`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(pr2((A,B))=B))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(pr2(([A@Class.Expression],[B@Class.Expression]))=[B@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (88590 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_second_projection, def_tagged_projection`
- **Pedestal Prf Nodes:** `88590 (expanded: 788530)`
- **Pedestal Note:** The second component is recovered by the tag 2 = {∅, {∅}}, also when A and B are proper classes. With thm_dunaev_first_projection this gives injectivity of the pair.
- **Standalone Certificate:** [proofs/thm_dunaev_second_projection.html](../MKTD1A/theorems/thm_dunaev_second_projection.html)

### 3.150 `thm_dunaev_opair_injective` — Dunaev pairs are injective (Theorem)

- **Identifier:** `thm_dunaev_opair_injective` (entry `3.150`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)∀(C:Class)∀(D:Class)(((A,B)=(C,D))⟶((A=C)∧(B=D))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([C@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])((([A@Class.Expression],[B@Class.Expression])=([C@Class.Expression],[D@Class.Expression]))⟶(([A@Class.Expression]=[C@Class.Expression])∧([B@Class.Expression]=[D@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (249092 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class`
- **Pedestal Prf Nodes:** `249092 (expanded: 2682460)`
- **Standalone Certificate:** [proofs/thm_dunaev_opair_injective.html](../MKTD1A/theorems/thm_dunaev_opair_injective.html)

### 3.153 `thm_empty_limit_ordinal` — The empty ordinal is a limit ordinal (Theorem)

- **Identifier:** `thm_empty_limit_ordinal` (entry `3.153`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isLimitOrd(∅)`
- **Schema of Types (Unicode):** `isLimitOrd(∅)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (488 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_equal_elements, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_prop_neg_elim`
- **Definitions Used:** `def_successor, def_subclass, def_class_eq, def_limit_ordinal, def_empty_set, def_is_set, def_transitive_class, def_ordinal_class`
- **Pedestal Prf Nodes:** `488 (expanded: 3045)`
- **Standalone Certificate:** [proofs/thm_empty_limit_ordinal.html](../MKTD1A/theorems/thm_empty_limit_ordinal.html)

### 3.156 `thm_identity_class_function` — The identity is a class function with domain V fixing every set (Theorem)

- **Identifier:** `thm_identity_class_function` (entry `3.156`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((IdentityClassFunction class-function)∧(Dom(IdentityClassFunction)=V)∧∀(a∈V)(IdentityClassFunction(a)=a))`
- **Schema of Types (Unicode):** `((IdentityClassFunction class-function)∧(Dom(IdentityClassFunction)=V)∧∀(a∈V)(IdentityClassFunction([a@Class.Expression])=[a@Class.Expression]))`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (19200 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_class_function, def_family, def_has_concentrated_values, def_identity_class_function, def_class_eq, def_big_domain, def_is_set, def_subclass, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_is_set_valued, def_single_valued, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection`
- **Pedestal Prf Nodes:** `19200 (expanded: 57784461)`
- **Standalone Certificate:** [proofs/thm_identity_class_function.html](../MKTD1A/theorems/thm_identity_class_function.html)

### 3.162 `thm_universe_inter_on_is_ordinal` — The ordinal trace of a class-universe is an ordinal (Theorem)

- **Identifier:** `thm_universe_inter_on_is_ordinal` (entry `3.162`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶isOrdClass((U∩ON))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶isOrdClass(([U@Class.Expression]∩ON))))`
- **Proof Term:** `PForaR_prf (...)  (2347 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_ordinal_class, def_transitive_class, def_binary_intersection`
- **Pedestal Prf Nodes:** `2347 (expanded: 3524)`
- **Pedestal Note:** A class-universe U is transitive and ON is an ordinal, so U ∩ ON is a transitive class of ordinals, hence an ordinal. A companion lemma gives ∅ ∈ U ∩ ON, so U ∩ ON is not empty.
- **Standalone Certificate:** [proofs/thm_universe_inter_on_is_ordinal.html](../MKTD1A/theorems/thm_universe_inter_on_is_ordinal.html)

### 3.163 `thm_universe_union_closed_from_indexed_union` — A transitive class closed under indexed unions is closed under unary union (Theorem)

- **Identifier:** `thm_universe_union_closed_from_indexed_union` (entry `3.163`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((isTransClass(U)∧isIndexedUnionClosed(U))⟶∀(x∈U)(⋃x∈U)))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((isTransClass([U@Class.Expression])∧isIndexedUnionClosed([U@Class.Expression]))⟶∀(x∈[U@Class.Expression])(⋃[x@Class.Expression]∈[U@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (89 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_regularity`
- **Definitions Used:** `def_is_set, def_universal_class, def_class_eq, def_subclass, def_relational_image, def_transitive_class, def_indexed_union_closed, def_unary_union, def_class_function, def_family, def_has_concentrated_values, def_identity_class_function, def_big_domain, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_exists_unique, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_is_set_valued, def_single_valued, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection`
- **Pedestal Prf Nodes:** `89 (expanded: 173363337)`
- **Pedestal Note:** Apply indexed-union closure to the identity class-function on V. Its image of x is x.
- **Standalone Certificate:** [proofs/thm_universe_union_closed_from_indexed_union.html](../MKTD1A/theorems/thm_universe_union_closed_from_indexed_union.html)

### 3.164 `thm_transitive_successor_sub_power` — The successor of a transitive class is contained in its power class (Theorem)

- **Identifier:** `thm_transitive_successor_sub_power` (entry `3.164`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)(isTransClass(a)⟶((a∪{a})⊆𝒫(a))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])(isTransClass([a@Class.Expression])⟶(([a@Class.Expression]∪{[a@Class.Expression]})⊆𝒫([a@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1479 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_disj_elim`
- **Definitions Used:** `def_subclass, def_is_set, def_power_class, def_class_eq, def_binary_union, def_transitive_class, def_singleton_set`
- **Pedestal Prf Nodes:** `1479 (expanded: 2335)`
- **Standalone Certificate:** [proofs/thm_transitive_successor_sub_power.html](../MKTD1A/theorems/thm_transitive_successor_sub_power.html)

### 3.165 `thm_von_neumann_stage_zero` — The von Neumann stage at zero is empty (Theorem)

- **Identifier:** `thm_von_neumann_stage_zero` (entry `3.165`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)(isVStageSequence(V)⟶(V(∅)=∅)))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])(isVStageSequence([V@Class.Expression])⟶([V@Class.Expression](∅)=∅)))`
- **Proof Term:** `PForaR_prf (...)  (1496 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_ex_falso, axm_prop_neg_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_unary_union, def_von_neumann_stage_laws, def_empty_set, def_transitive_class, def_ordinal_class`
- **Pedestal Prf Nodes:** `1496 (expanded: 2727)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_zero.html](../MKTD1A/theorems/thm_von_neumann_stage_zero.html)

### 3.166 `thm_von_neumann_stage_successor` — The von Neumann stage at a successor is the power class of the previous stage (Theorem)

- **Identifier:** `thm_von_neumann_stage_successor` (entry `3.166`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)(isVStageSequence(V)⟶∀(A:Class)(((A∈ON)∧(V(A) set))⟶(V((A∪{A}))=𝒫(V(A))))))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])(isVStageSequence([V@Class.Expression])⟶∀([A@Variable]:[Class@Type])((([A@Class.Expression]∈ON)∧([V@Class.Expression]([A@Class.Expression]) set))⟶([V@Class.Expression](([A@Class.Expression]∪{[A@Class.Expression]}))=𝒫([V@Class.Expression]([A@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (18413 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_disj_elim, axm_tarski_universes, axm_heredity`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_unary_union, def_von_neumann_stage_laws, def_binary_union, def_ordinal_class, def_transitive_class, def_singleton_set, def_class_of_ordinals, def_power_class, def_class_preuniverse, def_class_universe, def_universe, def_powerful_class`
- **Pedestal Prf Nodes:** `18413 (expanded: 31300)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_successor.html](../MKTD1A/theorems/thm_von_neumann_stage_successor.html)

### 3.167 `thm_von_neumann_stage_limit` — The von Neumann stage at a limit is the union of the earlier stages (Theorem)

- **Identifier:** `thm_von_neumann_stage_limit` (entry `3.167`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)(isVStageSequence(V)⟶∀(A:Class)((isNonemptyLimitOrd(A)∧∀(B∈A)(V(B) set))⟶(V(A)=⋃{Y|∃(B∈A)(Y=V(B))}))))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])(isVStageSequence([V@Class.Expression])⟶∀([A@Variable]:[Class@Type])((isNonemptyLimitOrd([A@Class.Expression])∧∀(B∈[A@Class.Expression])([V@Class.Expression]([B@Class.Expression]) set))⟶([V@Class.Expression]([A@Class.Expression])=⋃{[Y@Class.Expression]|∃(B∈[A@Class.Expression])([Y@Class.Expression]=[V@Class.Expression]([B@Class.Expression]))}))))`
- **Proof Term:** `PForaR_prf (...)  (11738 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_unary_union, def_von_neumann_stage_laws, def_successor, def_limit_ordinal, def_nonempty_limit_ordinal_class, def_ordinal_class, def_transitive_class, def_binary_union, def_singleton_set`
- **Pedestal Prf Nodes:** `11738 (expanded: 55404)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_limit.html](../MKTD1A/theorems/thm_von_neumann_stage_limit.html)

### 3.168 `thm_universe_inter_on_is_limit_ordinal` — The ordinal trace of a class-universe is a nonempty limit ordinal (Theorem)

- **Identifier:** `thm_universe_inter_on_is_limit_ordinal` (entry `3.168`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶isNonemptyLimitOrd((U∩ON))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶isNonemptyLimitOrd(([U@Class.Expression]∩ON))))`
- **Proof Term:** `PForaR_prf (...)  (10420 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_disj_elim, axm_equal_elements, axm_prop_ex_falso`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_ordinal_class, def_transitive_class, def_binary_intersection, def_hereditary_class, def_powerful_class, def_power_class, def_binary_union, def_singleton_set, def_successor, def_limit_ordinal, def_empty_set, def_nonempty_limit_ordinal_class`
- **Pedestal Prf Nodes:** `10420 (expanded: 22781)`
- **Pedestal Note:** The trace contains zero. For each ordinal a in the trace, thm_transitive_successor_sub_power bounds its successor by the power class of a. Power closure and heredity put this successor in U, and it is an ordinal.
- **Standalone Certificate:** [proofs/thm_universe_inter_on_is_limit_ordinal.html](../MKTD1A/theorems/thm_universe_inter_on_is_limit_ordinal.html)

### 3.169 `thm_von_neumann_stage_sub_universe` — The limit stage at the ordinal trace lies inside a transitive class containing the earlier stages (Theorem)

- **Identifier:** `thm_von_neumann_stage_sub_universe` (entry `3.169`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)∀(U:Class)((isVStageSequence(V)∧(isTransClass(U)∧(isNonemptyLimitOrd((U∩ON))∧MapsInto(V,(U∩ON),U))))⟶(V((U∩ON))⊆U)))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])∀([U@Variable]:[Class@Type])((isVStageSequence([V@Class.Expression])∧(isTransClass([U@Class.Expression])∧(isNonemptyLimitOrd(([U@Class.Expression]∩ON))∧MapsInto([V@Class.Expression],([U@Class.Expression]∩ON),[U@Class.Expression]))))⟶([V@Class.Expression](([U@Class.Expression]∩ON))⊆[U@Class.Expression])))`
- **Proof Term:** `PMP_prf (..., ...)  (1043 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_unary_union, def_von_neumann_stage_laws, def_successor, def_limit_ordinal, def_nonempty_limit_ordinal_class, def_ordinal_class, def_transitive_class, def_binary_union, def_singleton_set, def_maps_into`
- **Pedestal Prf Nodes:** `1043 (expanded: 56889)`
- **Pedestal Note:** The limit clause gives V(U ∩ ON) = ⋃{V(B) | B ∈ U ∩ ON}. Each V(B) is in U, and U is transitive, so V(U ∩ ON) ⊆ U.
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_sub_universe.html](../MKTD1A/theorems/thm_von_neumann_stage_sub_universe.html)

### 3.170 `thm_universe_sub_von_neumann_stage` — Stage and rank bounds put every member of a class in its limit stage (Theorem)

- **Identifier:** `thm_universe_sub_von_neumann_stage` (entry `3.170`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)∀(R:Class)∀(U:Class)((isVStageSequence(V)∧(SetRankLaws(R,V)∧(isNonemptyLimitOrd((U∩ON))∧(MapsInto(V,(U∩ON),U)∧MapsInto(R,U,U)))))⟶(U⊆V((U∩ON)))))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])∀([U@Variable]:[Class@Type])((isVStageSequence([V@Class.Expression])∧(SetRankLaws([R@Class.Expression],[V@Class.Expression])∧(isNonemptyLimitOrd(([U@Class.Expression]∩ON))∧(MapsInto([V@Class.Expression],([U@Class.Expression]∩ON),[U@Class.Expression])∧MapsInto([R@Class.Expression],[U@Class.Expression],[U@Class.Expression])))))⟶([U@Class.Expression]⊆[V@Class.Expression](([U@Class.Expression]∩ON)))))`
- **Proof Term:** `PMP_prf (..., ...)  (2483 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_is_set, def_subclass, def_class_eq, def_successor, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_rank_laws, def_class_of_ordinals, def_binary_intersection, def_nonempty_limit_ordinal_class, def_limit_ordinal, def_von_neumann_stage_laws, def_ordinal_class, def_transitive_class, def_maps_into`
- **Pedestal Prf Nodes:** `2483 (expanded: 4341174)`
- **Pedestal Note:** Every a ∈ U has its rank R(a) in U ∩ ON, so R(a) ∪ {R(a)} ∈ U ∩ ON (a limit ordinal), and a ∈ V(R(a) ∪ {R(a)}) ⊆ V(U ∩ ON). Hence U ⊆ V(U ∩ ON).
- **Standalone Certificate:** [proofs/thm_universe_sub_von_neumann_stage.html](../MKTD1A/theorems/thm_universe_sub_von_neumann_stage.html)

### 3.171 `thm_universe_eq_von_neumann_stage_inter_on` — A class-universe with stage and rank bounds equals the canonical stage at its ordinal trace (Theorem)

- **Identifier:** `thm_universe_eq_von_neumann_stage_inter_on` (entry `3.171`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((isVStageSequence(VStageGraph)∧(SetRankLaws(SetRankGraph,VStageGraph)∧((U class-universe)∧(MapsInto(VStageGraph,(U∩ON),U)∧MapsInto(SetRankGraph,U,U)))))⟶(isNonemptyLimitOrd((U∩ON))∧(U=VStageGraph((U∩ON))))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((isVStageSequence(VStageGraph)∧(SetRankLaws(SetRankGraph,VStageGraph)∧(([U@Class.Expression] class-universe)∧(MapsInto(VStageGraph,([U@Class.Expression]∩ON),[U@Class.Expression])∧MapsInto(SetRankGraph,[U@Class.Expression],[U@Class.Expression])))))⟶(isNonemptyLimitOrd(([U@Class.Expression]∩ON))∧([U@Class.Expression]=VStageGraph(([U@Class.Expression]∩ON))))))`
- **Proof Term:** `PMP_prf (..., ...)  (3662 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_disj_elim, axm_equal_elements, axm_prop_ex_falso, axm_prop_excluded_middle, axm_prop_neg_elim`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_ordinal_class, def_transitive_class, def_binary_intersection, def_hereditary_class, def_powerful_class, def_power_class, def_binary_union, def_singleton_set, def_successor, def_limit_ordinal, def_empty_set, def_nonempty_limit_ordinal_class, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_set_rank_laws, def_von_neumann_stage_laws, def_maps_into`
- **Pedestal Prf Nodes:** `3662 (expanded: 4466539)`
- **Pedestal Note:** Apply thm_von_neumann_stage_sub_universe and thm_universe_sub_von_neumann_stage at the nonempty limit ordinal given by thm_universe_inter_on_is_limit_ordinal. The two inclusions give equality by extensionality.
- **Standalone Certificate:** [proofs/thm_universe_eq_von_neumann_stage_inter_on.html](../MKTD1A/theorems/thm_universe_eq_von_neumann_stage_inter_on.html)

### 3.180 `thm_transfinite_approx_coherence` — Recursion approximations agree on their common ordinal domain (Theorem)

- **Identifier:** `thm_transfinite_approx_coherence` (entry `3.180`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(h:Class)∀(A:Class)((TransfiniteApprox(G,g)∧(TransfiniteApprox(G,h)∧(GraphAgree(g,h)∧(A∈(Dom(g)∩Dom(h))))))⟶((Restrict(g,A)=Restrict(h,A))∧((g(A)=G(Restrict(g,A)))∧(g(A)=h(A))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])∧(TransfiniteApprox([G@Class.Expression],[h@Class.Expression])∧(GraphAgree([g@Class.Expression],[h@Class.Expression])∧([A@Class.Expression]∈(Dom([g@Class.Expression])∩Dom([h@Class.Expression]))))))⟶((Restrict([g@Class.Expression],[A@Class.Expression])=Restrict([h@Class.Expression],[A@Class.Expression]))∧(([g@Class.Expression]([A@Class.Expression])=[G@Class.Expression](Restrict([g@Class.Expression],[A@Class.Expression])))∧([g@Class.Expression]([A@Class.Expression])=[h@Class.Expression]([A@Class.Expression]))))))`
- **Proof Term:** `PMP_prf (..., ...)  (28122 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_iff_intro, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_recursion_law, def_transfinite_approximation, def_class_of_ordinals, def_class_eq, def_subclass, def_is_set, def_ordinal_class, def_binary_intersection, def_transitive_class, def_universal_class, def_power_class, def_domain_restriction, def_graph_agreement`
- **Pedestal Prf Nodes:** `28122 (expanded: 46567)`
- **Pedestal Note:** Proved by ∈-induction (EpsIndAx) on the ordinals B ∈ Dom(g) ∩ Dom(h) at which g and h agree. Dom(g) ∩ Dom(h) is transitive, so agreement below A gives Restrict(g, A) = Restrict(h, A), and hence g(A) = G(Restrict(g, A)) = h(A).
- **Standalone Certificate:** [proofs/thm_transfinite_approx_coherence.html](../MKTD1A/theorems/thm_transfinite_approx_coherence.html)

### 3.181 `thm_transfinite_recursion_equation` — Recursion approximations are sets and supply the global recursion equation (Theorem)

- **Identifier:** `thm_transfinite_recursion_equation` (entry `3.181`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(F:Class)∀(A:Class)((TransfiniteApprox(G,g)⟶((g set)∧(g⊆TransfiniteRec(G))))∧(((∀(B∈ON)(∃(h:Class)(TransfiniteApprox(G,h)∧((B∈Dom(h))∧((F(B)=h(B))∧(Restrict(F,B)=Restrict(h,B)))))))∧(A∈ON))⟶(F(A)=G(Restrict(F,A))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])⟶(([g@Class.Expression] set)∧([g@Class.Expression]⊆TransfiniteRec([G@Class.Expression]))))∧(((∀(B∈ON)(∃([h@Variable]:[Class@Type])(TransfiniteApprox([G@Class.Expression],[h@Class.Expression])∧(([B@Class.Expression]∈Dom([h@Class.Expression]))∧(([F@Class.Expression]([B@Class.Expression])=[h@Class.Expression]([B@Class.Expression]))∧(Restrict([F@Class.Expression],[B@Class.Expression])=Restrict([h@Class.Expression],[B@Class.Expression])))))))∧([A@Class.Expression]∈ON))⟶([F@Class.Expression]([A@Class.Expression])=[G@Class.Expression](Restrict([F@Class.Expression],[A@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (1027 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_iff_intro, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim`
- **Definitions Used:** `def_recursion_law, def_transfinite_approximation, def_set_function, def_is_set, def_unary_union, def_class_eq, def_subclass, def_transfinite_recursion_graph`
- **Pedestal Prf Nodes:** `1027 (expanded: 2463)`
- **Pedestal Note:** Every G-approximation g is a set and a subclass of TransfiniteRec(G) = ⋃{g | TransfiniteApprox(G, g)}. If every ordinal B has an approximation h with B ∈ Dom(h) that agrees with F at B and below B, then F(A) = G(Restrict(F, A)) for every A ∈ ON.
- **Standalone Certificate:** [proofs/thm_transfinite_recursion_equation.html](../MKTD1A/theorems/thm_transfinite_recursion_equation.html)

### 3.182 `thm_transfinite_recursion_uniqueness` — Uniqueness of the transfinite recursion class-function (Theorem)

- **Identifier:** `thm_transfinite_recursion_uniqueness` (entry `3.182`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(F:Class)∀(H:Class)∀(A:Class)(((RecursionLaw(F,G,ON)∧RecursionLaw(H,G,ON))∧(GraphAgree(F,H)∧(A∈ON)))⟶((Restrict(F,A)=Restrict(H,A))∧(F(A)=H(A)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(((RecursionLaw([F@Class.Expression],[G@Class.Expression],ON)∧RecursionLaw([H@Class.Expression],[G@Class.Expression],ON))∧(GraphAgree([F@Class.Expression],[H@Class.Expression])∧([A@Class.Expression]∈ON)))⟶((Restrict([F@Class.Expression],[A@Class.Expression])=Restrict([H@Class.Expression],[A@Class.Expression]))∧([F@Class.Expression]([A@Class.Expression])=[H@Class.Expression]([A@Class.Expression])))))`
- **Proof Term:** `PMP_prf (..., ...)  (20100 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_ordinal_class, def_transitive_class, def_universal_class, def_power_class, def_domain_restriction, def_recursion_law, def_graph_agreement`
- **Pedestal Prf Nodes:** `20100 (expanded: 30158)`
- **Pedestal Note:** Proved by ∈-induction (EpsIndAx) on the ordinals at which F and H agree: ON is transitive, so agreement below A gives Restrict(F, A) = Restrict(H, A), and then F(A) = H(A).
- **Standalone Certificate:** [proofs/thm_transfinite_recursion_uniqueness.html](../MKTD1A/theorems/thm_transfinite_recursion_uniqueness.html)

### 3.183 `thm_von_neumann_hierarchy_by_transfinite_recursion` — Base value and unfolding of the von Neumann step generator (Theorem)

- **Identifier:** `thm_von_neumann_hierarchy_by_transfinite_recursion` (entry `3.183`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(V:Class)∀(A:Class)(((∀(b:Class)¬(b∈Dom(F)))⟶(VonNeumannStepG(F)=∅))∧(((V(A)=VonNeumannStepG(F))∧((Dom(F)=A)∧FamEqOver(F,V,A)))⟶((VonNeumannStepG(F)=⋃{y|∃(b∈A)(y=𝒫(V(b)))})∧(V(A)=⋃{y|∃(b∈A)(y=𝒫(V(b)))})))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([V@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(((∀([b@Variable]:[Class@Type])¬([b@Class.Expression]∈Dom([F@Class.Expression])))⟶(VonNeumannStepG([F@Class.Expression])=∅))∧((([V@Class.Expression]([A@Class.Expression])=VonNeumannStepG([F@Class.Expression]))∧((Dom([F@Class.Expression])=[A@Class.Expression])∧FamEqOver([F@Class.Expression],[V@Class.Expression],[A@Class.Expression])))⟶((VonNeumannStepG([F@Class.Expression])=⋃{[y@Class.Expression]|∃(b∈[A@Class.Expression])([y@Class.Expression]=𝒫([V@Class.Expression]([b@Class.Expression])))})∧([V@Class.Expression]([A@Class.Expression])=⋃{[y@Class.Expression]|∃(b∈[A@Class.Expression])([y@Class.Expression]=𝒫([V@Class.Expression]([b@Class.Expression])))})))))`
- **Proof Term:** `PMP_prf (..., ...)  (16645 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_neg_elim, axm_prop_ex_falso`
- **Definitions Used:** `def_von_neumann_step_generator, def_class_eq, def_subclass, def_is_set, def_unary_union, def_empty_set, def_power_class, def_family_equality_over`
- **Pedestal Prf Nodes:** `16645 (expanded: 28308)`
- **Pedestal Note:** (1) VonNeumannStepG(f) = ∅ when Dom(f) is empty. (2) If Dom(f) = A, f agrees with V on A, and V(A) = VonNeumannStepG(f), then V(A) = ⋃{𝒫(V(b)) | b ∈ A}. The proof unfolds def_von_neumann_step_generator and uses P = Q ⟶ 𝒫(P) = 𝒫(Q).
- **Standalone Certificate:** [proofs/thm_von_neumann_hierarchy_by_transfinite_recursion.html](../MKTD1A/theorems/thm_von_neumann_hierarchy_by_transfinite_recursion.html)

### 3.184 `thm_union` — The union of a set is a set (Theorem)

- **Identifier:** `thm_union` (entry `3.184`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)((x set)⟶(⋃x set)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶(⋃[x@Class.Expression] set)))`
- **Proof Term:** `PForaR_prf (...)  (769 pedestal proof nodes)`
- **Axioms Used:** `axm_tarski_universes, axm_heredity, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_unary_union, def_class_eq, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Pedestal Prf Nodes:** `769 (expanded: 983)`
- **Pedestal Note:** Proved from Tarski's axiom (axm_tarski_universes): a set x lies in a universe u; u is transitive, so the union of x is a subclass of u, and a subclass of a set is a set (axm_heredity). Without Tarski's axiom it follows if V is tight (thm_tightness_implies_union), but not from the other class axioms (docs/explain/papers/math/union_and_size.tex).
- **Standalone Certificate:** [proofs/thm_union.html](../MKTD1A/theorems/thm_union.html)

### 3.185 `rul_omnis` — Omnis: ℱ records every derivation (Inference Rule)

- **Identifier:** `rul_omnis` (entry `3.185`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Pedestal)`)
- **Formula (Unicode):** `(⟦𝛂⟧ ─── (ℱ,[]⊢𝛂))`
- **Schema of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧ ─── (ℱ,[]⊢[𝛂@Fm.Expression]))`
- **Proof Term:** `inference rule; pedestal proof node: POmnis_prf (...)`
- **Pedestal Note:** Pedestal rule Omnis (POmnis_prf): from a derivation of (𝒲, C ⊢ φ) in that theory, derive (ℱ, [] ⊢ Holds(𝒲, C, φ)). Shown for 𝒲 = ℱ and C = []. It is the converse of Credo (rul_soundness_of_full_theory); both are rules, not implications inside ℱ.
- **Standalone Certificate:** [proofs/rul_omnis.html](../MKTD1A/rules/rul_omnis.html)

### 3.186 `thm_projections_of_pair` — Projections of a Dunaev pair: pr1((A, B)) = A and pr2((A, B)) = B (Theorem)

- **Identifier:** `thm_projections_of_pair` (entry `3.186`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((pr1((A,B))=A)∧(pr2((A,B))=B)))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((pr1(([A@Class.Expression],[B@Class.Expression]))=[A@Class.Expression])∧(pr2(([A@Class.Expression],[B@Class.Expression]))=[B@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (27 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_first_projection, def_tagged_projection, def_second_projection`
- **Pedestal Prf Nodes:** `27 (expanded: 1517575)`
- **Pedestal Note:** Conjoin thm_dunaev_first_projection and thm_dunaev_second_projection for the same classes A and B.
- **Standalone Certificate:** [proofs/thm_projections_of_pair.html](../MKTD1A/theorems/thm_projections_of_pair.html)

### 3.188 `thm_dependent_sum_pairs` — Pairs in Sigma(B): introduction of the Sigma-type and its converse (Theorem)

- **Identifier:** `thm_dependent_sum_pairs` (entry `3.188`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(x:Class)∀(y:Class)(((x∈Dom(F))∧(y∈F(x)))⟷((x,y)∈Sigma(F))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])((([x@Class.Expression]∈Dom([F@Class.Expression]))∧([y@Class.Expression]∈[F@Class.Expression]([x@Class.Expression])))⟷(([x@Class.Expression],[y@Class.Expression])∈Sigma([F@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (2019 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_dependent_sum, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Pedestal Prf Nodes:** `2019 (expanded: 10419413)`
- **Pedestal Note:** Pedestal proof thm_sigma_pair. (->) x and y are sets, so (x, y) is a set and lies in Sigma(F) with a := x, b := y. (<-) Sigma(F) gives (x, y) = (a, b), and injectivity of the Dunaev pair gives x = a, y = b. Same statement as thm_sigma_model, without the family hypothesis and about the named class Sigma(F).
- **Standalone Certificate:** [proofs/thm_dependent_sum_pairs.html](../MKTD1A/theorems/thm_dependent_sum_pairs.html)

### 3.189 `thm_dependent_sum_projections` — Projections out of Sigma(B): elimination and eta of the Sigma-type (Theorem)

- **Identifier:** `thm_dependent_sum_projections` (entry `3.189`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(p∈Sigma(F))(((pr1(p)∈Dom(F))∧(pr2(p)∈F(pr1(p))))∧(p=(pr1(p),pr2(p)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀(p∈Sigma([F@Class.Expression]))(((pr1([p@Class.Expression])∈Dom([F@Class.Expression]))∧(pr2([p@Class.Expression])∈[F@Class.Expression](pr1([p@Class.Expression]))))∧([p@Class.Expression]=(pr1([p@Class.Expression]),pr2([p@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (18821 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_is_set, def_dependent_sum, def_class_eq, def_subclass, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_universal_class, def_pairful_class, def_power_class, def_second_projection, def_value_at_arg, def_unary_union`
- **Pedestal Prf Nodes:** `18821 (expanded: 10347565)`
- **Pedestal Note:** Pedestal proof thm_sigma_proj. An element p of Sigma(F) is a pair (a, b); by thm_projections_of_pair pr1(p) = a and pr2(p) = b, so pr1(p) is in Dom(F), pr2(p) is in F(pr1(p)), and p = (pr1(p), pr2(p)). Beta of the Sigma-type is thm_projections_of_pair.
- **Standalone Certificate:** [proofs/thm_dependent_sum_projections.html](../MKTD1A/theorems/thm_dependent_sum_projections.html)

### 3.190 `thm_evaluation_at_unique_pair` — Value f(x) when (x, y) is the only pair in f with first coordinate x (Theorem)

- **Identifier:** `thm_evaluation_at_unique_pair` (entry `3.190`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(f:Class)∀(x:Class)∀(y:Class)((((x,y)∈f)∧((y set)∧∀(z:Class)(((x,z)∈f)⟶(z=y))))⟶(f(x)=y)))`
- **Schema of Types (Unicode):** `(∀([f@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(((([x@Class.Expression],[y@Class.Expression])∈[f@Class.Expression])∧(([y@Class.Expression] set)∧∀([z@Variable]:[Class@Type])((([x@Class.Expression],[z@Class.Expression])∈[f@Class.Expression])⟶([z@Class.Expression]=[y@Class.Expression]))))⟶([f@Class.Expression]([x@Class.Expression])=[y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (2333 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_value_at_arg, def_class_eq, def_subclass, def_is_set, def_unary_union`
- **Pedestal Prf Nodes:** `2333 (expanded: 3831)`
- **Pedestal Note:** Pedestal proof thm_eval_unique_pair. The condition of def_value_at_arg holds with witness y (conditional law, derived from IfDef), so f(x) is the union of { s | (x, s) in f } = {y}, which is y. y must be a set: a proper class is not a member of { s | ... }.
- **Standalone Certificate:** [proofs/thm_evaluation_at_unique_pair.html](../MKTD1A/theorems/thm_evaluation_at_unique_pair.html)

### 3.194 `thm_dependent_product_application` — Application of an element of Pi(B): elimination of the Pi-type (Theorem)

- **Identifier:** `thm_dependent_product_application` (entry `3.194`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(f:Class)∀(x:Class)(((f∈Pi(F))∧(x∈Dom(F)))⟶(((x,f(x))∈f)∧(f(x)∈F(x)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])((([f@Class.Expression]∈Pi([F@Class.Expression]))∧([x@Class.Expression]∈Dom([F@Class.Expression])))⟶((([x@Class.Expression],[f@Class.Expression]([x@Class.Expression]))∈[f@Class.Expression])∧([f@Class.Expression]([x@Class.Expression])∈[F@Class.Expression]([x@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (3608 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_regularity, axm_prop_excluded_middle, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_dependent_product, def_total_on, def_single_valued, def_subclass, def_class_eq, def_value_at_arg, def_unary_union, def_dependent_sum, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Pedestal Prf Nodes:** `3608 (expanded: 31633766)`
- **Pedestal Note:** Pedestal proof thm_pi_app. For x in Dom(F), totality gives a pair (x, y) in f; f ⊆ Sigma(F) gives y in F(x); single-valuedness and thm_evaluation_at_unique_pair give f(x) = y.
- **Standalone Certificate:** [proofs/thm_dependent_product_application.html](../MKTD1A/theorems/thm_dependent_product_application.html)

### 3.195 `thm_dependent_product_lambda` — Lambda abstraction into Pi(B) and beta: introduction and computation of the Pi-type (Theorem)

- **Identifier:** `thm_dependent_product_lambda` (entry `3.195`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(t:Class)(((t set)∧(TotalOn((t∩Sigma(F)),Dom(F))∧isSingleValued(t)))⟶(((t∩Sigma(F))∈Pi(F))∧FamEqOver((t∩Sigma(F)),t,Dom(F)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([t@Class.Expression] set)∧(TotalOn(([t@Class.Expression]∩Sigma([F@Class.Expression])),Dom([F@Class.Expression]))∧isSingleValued([t@Class.Expression])))⟶((([t@Class.Expression]∩Sigma([F@Class.Expression]))∈Pi([F@Class.Expression]))∧FamEqOver(([t@Class.Expression]∩Sigma([F@Class.Expression])),[t@Class.Expression],Dom([F@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (5300 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_regularity, axm_prop_excluded_middle, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_dependent_product, def_total_on, def_single_valued, def_subclass, def_class_eq, def_binary_intersection, def_family_equality_over, def_value_at_arg, def_unary_union, def_dependent_sum, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Pedestal Prf Nodes:** `5300 (expanded: 20857558)`
- **Pedestal Note:** Let L = t ∩ Sigma(F). TotalOn(L, Dom(F)) supplies a pair (x, y) in L at every index x. Membership in Sigma(F) gives y in F(x). Since t is single-valued and contains L, both L(x) and t(x) equal y. Thus L belongs to Pi(F) and FamEqOver(L, t, Dom(F)) holds.
- **Standalone Certificate:** [proofs/thm_dependent_product_lambda.html](../MKTD1A/theorems/thm_dependent_product_lambda.html)

### 3.196 `thm_dependent_product_extensionality` — Extensionality of Pi(B): eta of the Pi-type (Theorem)

- **Identifier:** `thm_dependent_product_extensionality` (entry `3.196`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(f:Class)∀(g:Class)((((f∈Pi(F))∧(g∈Pi(F)))∧FamEq(f,g))⟶(f=g)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])(((([f@Class.Expression]∈Pi([F@Class.Expression]))∧([g@Class.Expression]∈Pi([F@Class.Expression])))∧FamEq([f@Class.Expression],[g@Class.Expression]))⟶([f@Class.Expression]=[g@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (221 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_prop_iff_intro, axm_prop_excluded_middle, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_class_eq, def_subclass, def_pure_graph, def_family, def_exists_unique, def_has_concentrated_values, def_family_equality, def_is_set, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_family_equality_over, def_binary_intersection, def_value_at_arg, def_unary_union, def_at_most_one, def_is_singleton, def_flat_values, def_is_proper_class, def_class_function, def_set_function, def_dependent_product, def_total_on, def_single_valued, def_first_projection, def_tagged_projection, def_second_projection, def_is_set_valued, def_dependent_sum, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_family_membership, def_family_membership_over`
- **Pedestal Prf Nodes:** `221 (expanded: 862244452)`
- **Standalone Certificate:** [proofs/thm_dependent_product_extensionality.html](../MKTD1A/theorems/thm_dependent_product_extensionality.html)

### 3.200 `thm_w_type_introduction` — Trees (a, f) are in WType(B): introduction of the W-type (sup) (Theorem)

- **Identifier:** `thm_w_type_introduction` (entry `3.200`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(a:Class)∀(f:Class)(((a∈Dom(F))∧(f∈Arrow(F(a),WType(F))))⟶((a,f)∈WType(F))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])((([a@Class.Expression]∈Dom([F@Class.Expression]))∧([f@Class.Expression]∈Arrow([F@Class.Expression]([a@Class.Expression]),WType([F@Class.Expression]))))⟶(([a@Class.Expression],[f@Class.Expression])∈WType([F@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (2421 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_w_type, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_w_closed, def_function_space`
- **Pedestal Prf Nodes:** `2421 (expanded: 970174)`
- **Pedestal Note:** Pedestal proof thm_w_intro. (a, f) is a set (Dunaev pair of sets). For any WClosed class X, WType(F) ⊆ X, so f is also a set function from F(a) into X, and closure of X gives (a, f) in X. Hence WType(F) itself is WClosed.
- **Standalone Certificate:** [proofs/thm_w_type_introduction.html](../MKTD1A/theorems/thm_w_type_introduction.html)

### 3.201 `thm_w_type_induction` — Induction over WType(B): elimination of the W-type into propositions (Theorem)

- **Identifier:** `thm_w_type_induction` (entry `3.201`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(P:Class)(WClosed(F,P)⟶(WType(F)⊆P)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([P@Variable]:[Class@Type])(WClosed([F@Class.Expression],[P@Class.Expression])⟶(WType([F@Class.Expression])⊆[P@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (379 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_w_type, def_class_eq`
- **Pedestal Prf Nodes:** `379 (expanded: 593)`
- **Pedestal Note:** Pedestal proof thm_w_induction: unfold def_w_type. A property P that holds of (a, f) whenever f maps the branches of a into P holds of every element of WType(F). The recursion rule with its computation equation is not yet formalised (it needs founded class recursion beyond ON).
- **Standalone Certificate:** [proofs/thm_w_type_induction.html](../MKTD1A/theorems/thm_w_type_induction.html)

### 3.202 `thm_w_type_inversion` — Every element of WType(B) is a tree (a, f): inversion of the W-type (Theorem)

- **Identifier:** `thm_w_type_inversion` (entry `3.202`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(w∈WType(F))(∃(a:Class)∃(f:Class)((w=(a,f))∧((a∈Dom(F))∧(f∈Arrow(F(a),WType(F)))))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀(w∈WType([F@Class.Expression]))(∃([a@Variable]:[Class@Type])∃([f@Variable]:[Class@Type])(([w@Class.Expression]=([a@Class.Expression],[f@Class.Expression]))∧(([a@Class.Expression]∈Dom([F@Class.Expression]))∧([f@Class.Expression]∈Arrow([F@Class.Expression]([a@Class.Expression]),WType([F@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (5812 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_subclass, def_w_type, def_class_eq, def_w_closed, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_function_space`
- **Pedestal Prf Nodes:** `5812 (expanded: 1948940)`
- **Pedestal Note:** Pedestal proof thm_w_inversion. The class Q of elements of WType(F) that have the stated form is WClosed (by thm_w_type_introduction), so WType(F) ⊆ Q by thm_w_type_induction. Injectivity of the tree constructor (a, f) is injectivity of the Dunaev pair (thm_dunaev_first_projection, thm_dunaev_second_projection).
- **Standalone Certificate:** [proofs/thm_w_type_inversion.html](../MKTD1A/theorems/thm_w_type_inversion.html)

### 3.205 `thm_w_type_recursion` — Recursion on a W-type: every algebra has a homomorphism from the W-type (Theorem)

- **Identifier:** `thm_w_type_recursion` (entry `3.205`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(X:Class)∀(a:Class)((∀(x:Class)∀(k:Class)(((x∈Dom(F))∧(k∈Arrow(F(x),X)))⟶(a((x,k))∈X)))⟶∃(H:Class)(((H class-function)∧(Dom(H)=WType(F)))∧WAlgHom(F,X,a,H))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])((∀([x@Variable]:[Class@Type])∀([k@Variable]:[Class@Type])((([x@Class.Expression]∈Dom([F@Class.Expression]))∧([k@Class.Expression]∈Arrow([F@Class.Expression]([x@Class.Expression]),[X@Class.Expression])))⟶([a@Class.Expression](([x@Class.Expression],[k@Class.Expression]))∈[X@Class.Expression])))⟶∃([H@Variable]:[Class@Type])((([H@Class.Expression] class-function)∧(Dom([H@Class.Expression])=WType([F@Class.Expression])))∧WAlgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[H@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (133814479 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle`
- **Definitions Used:** `def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_w_type, def_w_closed, def_function_space, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_total_on, def_w_algebra_hom, def_maps_into, def_w_recursion_law`
- **Pedestal Prf Nodes:** `133814479 (expanded: 482836776358)`
- **Standalone Certificate:** [proofs/thm_w_type_recursion.html](../MKTD1A/theorems/thm_w_type_recursion.html)

### 3.206 `thm_w_type_recursion_unique` — Uniqueness of recursion on a W-type (Theorem)

- **Identifier:** `thm_w_type_recursion_unique` (entry `3.206`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(X:Class)∀(a:Class)∀(H:Class)∀(G:Class)((WAlgHom(F,X,a,H)∧WAlgHom(F,X,a,G))⟶FamEqOver(H,G,WType(F))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([G@Variable]:[Class@Type])((WAlgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[H@Class.Expression])∧WAlgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[G@Class.Expression]))⟶FamEqOver([H@Class.Expression],[G@Class.Expression],WType([F@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (543923 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_family_equality_over, def_is_set, def_subclass, def_w_type, def_class_eq, def_w_closed, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_function_space, def_w_recursion_law, def_w_algebra_hom, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_total_on, def_maps_into`
- **Pedestal Prf Nodes:** `543923 (expanded: 2254646730)`
- **Standalone Certificate:** [proofs/thm_w_type_recursion_unique.html](../MKTD1A/theorems/thm_w_type_recursion_unique.html)

### 3.209 `thm_exists_via_epsilon` — Existential quantifier over sets through epsilon (Theorem)

- **Identifier:** `thm_exists_via_epsilon` (entry `3.209`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(𝛗:Fm)((∃(x:Class)((x set)∧⟦𝛗⟧))⟷(let x = εx.⟦𝛗⟧ in ((x set)∧⟦𝛗⟧))))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])((∃([x@Variable]:[Class@Type])(([x@Class.Expression] set)∧⟦[𝛗@Fm.Expression]⟧))⟷(let x = ε[x@Class.Expression].⟦[𝛗@Fm.Expression]⟧ in (([x@Class.Expression] set)∧⟦[𝛗@Fm.Expression]⟧))))`
- **Proof Term:** `PForaR_prf (...)  (430 pedestal proof nodes)`
- **Axioms Used:** `axm_zeta, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_is_set`
- **Pedestal Prf Nodes:** `430 (expanded: 674)`
- **Standalone Certificate:** [proofs/thm_exists_via_epsilon.html](../MKTD1A/theorems/thm_exists_via_epsilon.html)

### 3.210 `thm_forall_via_epsilon` — Universal quantifier over sets through epsilon (Theorem)

- **Identifier:** `thm_forall_via_epsilon` (entry `3.210`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(𝛗:Fm)((∀(x:Class)((x set)⟶⟦𝛗⟧))⟷(let x = εx.¬⟦𝛗⟧ in ((x set)⟶⟦𝛗⟧))))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])((∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶⟦[𝛗@Fm.Expression]⟧))⟷(let x = ε[x@Class.Expression].¬⟦[𝛗@Fm.Expression]⟧ in (([x@Class.Expression] set)⟶⟦[𝛗@Fm.Expression]⟧))))`
- **Proof Term:** `PForaR_prf (...)  (801 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_zeta, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_global_choice, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_is_set, def_class_eq, def_subclass`
- **Pedestal Prf Nodes:** `801 (expanded: 1289)`
- **Standalone Certificate:** [proofs/thm_forall_via_epsilon.html](../MKTD1A/theorems/thm_forall_via_epsilon.html)

### 3.211 `thm_exists_via_class_epsilon` — Existential quantifier over classes through the class epsilon (Theorem)

- **Identifier:** `thm_exists_via_class_epsilon` (entry `3.211`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∃(x:Class)(x⊆P))⟷(x⊆P)⦇ϵx.x⊆P/x⦈))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∃([x@Variable]:[Class@Type])([x@Class.Expression]⊆[P@Class.Expression]))⟷([x@Class.Expression]⊆[P@Class.Expression])⦇ϵ[x@Class.Expression].[x@Class.Expression]⊆[P@Class.Expression]/x⦈))`
- **Proof Term:** `PForaR_prf (...)  (38 pedestal proof nodes)`
- **Axioms Used:** `axm_sigma, axm_prop_iff_forward, axm_class_epsilon, axm_prop_iff_intro`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `38`
- **Standalone Certificate:** [proofs/thm_exists_via_class_epsilon.html](../MKTD1A/theorems/thm_exists_via_class_epsilon.html)

### 3.212 `thm_forall_via_class_epsilon` — Universal quantifier over classes through the class epsilon (Theorem)

- **Identifier:** `thm_forall_via_class_epsilon` (entry `3.212`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∀(x:Class)(x⊆P))⟷(x⊆P)⦇ϵx.¬(x⊆P)/x⦈))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∀([x@Variable]:[Class@Type])([x@Class.Expression]⊆[P@Class.Expression]))⟷([x@Class.Expression]⊆[P@Class.Expression])⦇ϵ[x@Class.Expression].¬([x@Class.Expression]⊆[P@Class.Expression])/x⦈))`
- **Proof Term:** `PForaR_prf (...)  (118 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_sigma, axm_class_epsilon, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_iff_backward, axm_prop_iff_intro`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `118`
- **Standalone Certificate:** [proofs/thm_forall_via_class_epsilon.html](../MKTD1A/theorems/thm_forall_via_class_epsilon.html)

### 3.213 `rul_in_t` — InT: transfer of a derivation from ℱ to 𝒯 (Inference Rule)

- **Identifier:** `rul_in_t` (entry `3.213`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Pedestal)`)
- **Formula (Unicode):** `((ℱ,C⊢𝛗) ─── (𝒯,C⊢𝛗))`
- **Schema of Types (Unicode):** `((ℱ,[C@Ctx.Expression]⊢[𝛗@Fm.Expression]) ─── (𝒯,[C@Ctx.Expression]⊢[𝛗@Fm.Expression]))`
- **Proof Term:** `inference rule; pedestal proof node: PInT_prf (...)`
- **Side Condition:** `The supplied proof uses neither rul_omnis nor rul_soundness_of_full_theory and cites no unchecked postulate at any step.`
- **Pedestal Note:** The pedestal checks every branch of the supplied proof, including earlier results it uses. The transfer preserves the context and conclusion.
- **Standalone Certificate:** [proofs/rul_in_t.html](../MKTD1A/rules/rul_in_t.html)

### 3.215 `thm_unordered_set_pair` — Sethood and members of an unordered pair (Theorem)

- **Identifier:** `thm_unordered_set_pair` (entry `3.215`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a set)∧(b set))⟶(({a,b} set)∧∀(z:Class)((z∈{a,b})⟷((z=a)∨(z=b))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression] set)∧([b@Class.Expression] set))⟶(({[a@Class.Expression],[b@Class.Expression]} set)∧∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈{[a@Class.Expression],[b@Class.Expression]})⟷(([z@Class.Expression]=[a@Class.Expression])∨([z@Class.Expression]=[b@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (1267 pedestal proof nodes)`
- **Axioms Used:** `axm_pair_set, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements`
- **Definitions Used:** `def_unordered_pair, def_is_set, def_class_eq, def_subclass`
- **Pedestal Prf Nodes:** `1267 (expanded: 2183)`
- **Pedestal Note:** PairSetAx gives sethood. The definition of the unordered pair gives its members.
- **Standalone Certificate:** [proofs/thm_unordered_set_pair.html](../MKTD1A/theorems/thm_unordered_set_pair.html)

### 3.216 `thm_singleton_is_set` — The singleton of a set is a set (Theorem)

- **Identifier:** `thm_singleton_is_set` (entry `3.216`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)((a set)⟶({a} set)))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])(([a@Class.Expression] set)⟶({[a@Class.Expression]} set)))`
- **Proof Term:** `PForaR_prf (...)  (2201 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_equal_elements, axm_pair_set`
- **Definitions Used:** `def_is_set, def_unordered_pair, def_class_eq, def_subclass, def_singleton_set`
- **Pedestal Prf Nodes:** `2201 (expanded: 5911)`
- **Standalone Certificate:** [proofs/thm_singleton_is_set.html](../MKTD1A/theorems/thm_singleton_is_set.html)

### 3.217 `thm_class_function_agreement` — Membership agreement of class functions (Theorem)

- **Identifier:** `thm_class_function_agreement` (entry `3.217`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(H:Class)((G class-function)⟶((H class-function)⟶GraphAgree(G,H))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])(([G@Class.Expression] class-function)⟶(([H@Class.Expression] class-function)⟶GraphAgree([G@Class.Expression],[H@Class.Expression]))))`
- **Proof Term:** `PMP_prf (..., ...)  (85 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_omega_is_set, axm_heredity, axm_pair_set`
- **Definitions Used:** `def_pure_graph, def_family, def_class_function, def_exists_unique, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_graph_agreement`
- **Pedestal Prf Nodes:** `85 (expanded: 50694413)`
- **Standalone Certificate:** [proofs/thm_class_function_agreement.html](../MKTD1A/theorems/thm_class_function_agreement.html)

### 3.218 `thm_approx_coherence_on_overlap` — Coherence of ordinal approximations on their common domain (Theorem)

- **Identifier:** `thm_approx_coherence_on_overlap` (entry `3.218`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(h:Class)((TransfiniteApprox(G,g)∧TransfiniteApprox(G,h))⟶(FamEqOver(g,h,(Dom(g)∩Dom(h)))∧∀(A∈(Dom(g)∩Dom(h)))(Restrict(g,A)=Restrict(h,A)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])∧TransfiniteApprox([G@Class.Expression],[h@Class.Expression]))⟶(FamEqOver([g@Class.Expression],[h@Class.Expression],(Dom([g@Class.Expression])∩Dom([h@Class.Expression])))∧∀(A∈(Dom([g@Class.Expression])∩Dom([h@Class.Expression])))(Restrict([g@Class.Expression],[A@Class.Expression])=Restrict([h@Class.Expression],[A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (163 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_iff_intro, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_omega_is_set, axm_heredity, axm_pair_set`
- **Definitions Used:** `def_family_equality_over, def_recursion_law, def_transfinite_approximation, def_class_of_ordinals, def_class_eq, def_subclass, def_is_set, def_ordinal_class, def_binary_intersection, def_transitive_class, def_universal_class, def_power_class, def_domain_restriction, def_graph_agreement, def_pure_graph, def_family, def_class_function, def_exists_unique, def_has_concentrated_values, def_big_domain, def_is_proper_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_set_function`
- **Pedestal Prf Nodes:** `163 (expanded: 101483387)`
- **Standalone Certificate:** [proofs/thm_approx_coherence_on_overlap.html](../MKTD1A/theorems/thm_approx_coherence_on_overlap.html)

### 3.219 `thm_approximation_unique` — At most one recursion approximation on a given domain (Theorem)

- **Identifier:** `thm_approximation_unique` (entry `3.219`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(A:Class)!(f:Class)ApproxOn(G,f,A))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])!([f@Variable]:[Class@Type])ApproxOn([G@Class.Expression],[f@Class.Expression],[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (4193 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_prop_iff_intro, axm_prop_excluded_middle, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_at_most_one, def_class_eq, def_subclass, def_pure_graph, def_family, def_exists_unique, def_has_concentrated_values, def_family_equality, def_is_set, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_family_equality_over, def_binary_intersection, def_value_at_arg, def_unary_union, def_is_singleton, def_flat_values, def_is_proper_class, def_class_function, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_domain_restriction, def_graph_agreement, def_first_projection, def_tagged_projection, def_second_projection, def_is_set_valued`
- **Pedestal Prf Nodes:** `4193 (expanded: 132707779)`
- **Standalone Certificate:** [proofs/thm_approximation_unique.html](../MKTD1A/theorems/thm_approximation_unique.html)

### 3.220 `thm_recursion_graph_unique` — At most one global recursion solution on the ordinals (Theorem)

- **Identifier:** `thm_recursion_graph_unique` (entry `3.220`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)!(F:Class)RecSolution(G,F))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])!([F@Variable]:[Class@Type])RecSolution([G@Class.Expression],[F@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (297 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_prop_iff_intro, axm_prop_excluded_middle, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_at_most_one, def_class_eq, def_subclass, def_pure_graph, def_family, def_exists_unique, def_has_concentrated_values, def_family_equality, def_is_set, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_family_equality_over, def_binary_intersection, def_value_at_arg, def_unary_union, def_is_singleton, def_flat_values, def_is_proper_class, def_class_function, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_domain_restriction, def_recursion_law, def_graph_agreement, def_first_projection, def_tagged_projection, def_second_projection, def_is_set_valued, def_recursion_solution`
- **Pedestal Prf Nodes:** `297 (expanded: 132686871)`
- **Standalone Certificate:** [proofs/thm_recursion_graph_unique.html](../MKTD1A/theorems/thm_recursion_graph_unique.html)

### 3.221 `thm_set_by_ordinal_injection_bounds` — Sethood from ordinal injection bounds (Theorem)

- **Identifier:** `thm_set_by_ordinal_injection_bounds` (entry `3.221`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)((D set)⟶((∀(a∈ON)((D≼a)⟶(X≼a)))⟶(X set))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([D@Class.Expression] set)⟶((∀(a∈ON)(([D@Class.Expression]≼[a@Class.Expression])⟶([X@Class.Expression]≼[a@Class.Expression])))⟶([X@Class.Expression] set))))`
- **Proof Term:** `PForaR_prf (...)  (572 pedestal proof nodes)`
- **Axioms Used:** `axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection`
- **Pedestal Prf Nodes:** `572 (expanded: 33974168)`
- **Standalone Certificate:** [proofs/thm_set_by_ordinal_injection_bounds.html](../MKTD1A/theorems/thm_set_by_ordinal_injection_bounds.html)

### 3.222 `thm_subclass_implies_card_less_eq` — Class inclusion gives a cardinal comparison (Theorem)

- **Identifier:** `thm_subclass_implies_card_less_eq` (entry `3.222`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)((X⊆D)⟶(X≼D)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([X@Class.Expression]⊆[D@Class.Expression])⟶([X@Class.Expression]≼[D@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (17112 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `17112 (expanded: 120328772)`
- **Standalone Certificate:** [proofs/thm_subclass_implies_card_less_eq.html](../MKTD1A/theorems/thm_subclass_implies_card_less_eq.html)

### 3.223 `thm_card_less_eq_transitive` — Transitivity of cardinal comparison (Theorem)

- **Identifier:** `thm_card_less_eq_transitive` (entry `3.223`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)∀(a:Class)((X≼D)⟶((D≼a)⟶(X≼a))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])(([X@Class.Expression]≼[D@Class.Expression])⟶(([D@Class.Expression]≼[a@Class.Expression])⟶([X@Class.Expression]≼[a@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (21617 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `21617 (expanded: 335465210)`
- **Standalone Certificate:** [proofs/thm_card_less_eq_transitive.html](../MKTD1A/theorems/thm_card_less_eq_transitive.html)

### 3.224 `thm_card_le_implies_cardinal_le` — Non-strict cardinal order: A <~ B implies |A| <~ |B| (Theorem)

- **Identifier:** `thm_card_le_implies_cardinal_le` (entry `3.224`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)((X≼D)⟶(|X|≼|D|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([X@Class.Expression]≼[D@Class.Expression])⟶(|[X@Class.Expression]|≼|[D@Class.Expression]|)))`
- **Proof Term:** `PForaR_prf (...)  (60 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_binary_intersection, def_unary_intersection`
- **Pedestal Prf Nodes:** `60 (expanded: 455799512)`
- **Standalone Certificate:** [proofs/thm_card_le_implies_cardinal_le.html](../MKTD1A/theorems/thm_card_le_implies_cardinal_le.html)

### 3.225 `thm_set_from_injection_into_set` — Sethood from an injection into a set (Theorem)

- **Identifier:** `thm_set_from_injection_into_set` (entry `3.225`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)((X≼D)⟶((D set)⟶(X set))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([X@Class.Expression]≼[D@Class.Expression])⟶(([D@Class.Expression] set)⟶([X@Class.Expression] set))))`
- **Proof Term:** `PForaR_prf (...)  (86 pedestal proof nodes)`
- **Axioms Used:** `axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `86 (expanded: 369439462)`
- **Standalone Certificate:** [proofs/thm_set_from_injection_into_set.html](../MKTD1A/theorems/thm_set_from_injection_into_set.html)

### 3.226 `thm_proper_class_iff_cardinality_ordinals` — Proper classes have exactly the default ordinal cardinal (Theorem)

- **Identifier:** `thm_proper_class_iff_cardinality_ordinals` (entry `3.226`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X proper)⟷(|X|=ON)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] proper)⟷(|[X@Class.Expression]|=ON)))`
- **Proof Term:** `PForaR_prf (...)  (7267 pedestal proof nodes)`
- **Axioms Used:** `axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_excluded_middle, axm_regularity, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_is_proper_class, def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_binary_intersection, def_cardinality, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `7267 (expanded: 859221227)`
- **Standalone Certificate:** [proofs/thm_proper_class_iff_cardinality_ordinals.html](../MKTD1A/theorems/thm_proper_class_iff_cardinality_ordinals.html)

### 3.227 `thm_set_image` — Set images under class evaluation (Theorem)

- **Identifier:** `thm_set_image` (entry `3.227`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(D:Class)((D set)⟶(F[D] set)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([D@Class.Expression] set)⟶([F@Class.Expression][[D@Class.Expression]] set)))`
- **Proof Term:** `PForaR_prf (...)  (22771 pedestal proof nodes)`
- **Axioms Used:** `axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `22771 (expanded: 210924502)`
- **Standalone Certificate:** [proofs/thm_set_image.html](../MKTD1A/theorems/thm_set_image.html)

### 3.228 `thm_set_restriction` — Restricting a class function to a set (Theorem)

- **Identifier:** `thm_set_restriction` (entry `3.228`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(D:Class)((F class-function)⟶((D set)⟶(Restrict(F,D) set))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([F@Class.Expression] class-function)⟶(([D@Class.Expression] set)⟶(Restrict([F@Class.Expression],[D@Class.Expression]) set))))`
- **Proof Term:** `PForaR_prf (...)  (26243 pedestal proof nodes)`
- **Axioms Used:** `axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_domain_restriction`
- **Pedestal Prf Nodes:** `26243 (expanded: 237220933)`
- **Standalone Certificate:** [proofs/thm_set_restriction.html](../MKTD1A/theorems/thm_set_restriction.html)

### 3.229 `thm_set_domain` — Domain of a set of graph entries (Theorem)

- **Identifier:** `thm_set_domain` (entry `3.229`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(D:Class)((D set)⟶(Dom(D) set)))`
- **Schema of Types (Unicode):** `(∀([D@Variable]:[Class@Type])(([D@Class.Expression] set)⟶(Dom([D@Class.Expression]) set)))`
- **Proof Term:** `PForaR_prf (...)  (22966 pedestal proof nodes)`
- **Axioms Used:** `axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `22966 (expanded: 221547715)`
- **Standalone Certificate:** [proofs/thm_set_domain.html](../MKTD1A/theorems/thm_set_domain.html)

### 3.230 `thm_dependent_type_sizes` — Sethood of dependent sums and products (Theorem)

- **Identifier:** `thm_dependent_type_sizes` (entry `3.230`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)((Dom(F) set)⟶((F set-valued)⟶((Sigma(F) set)∧(Pi(F) set)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])((Dom([F@Class.Expression]) set)⟶(([F@Class.Expression] set-valued)⟶((Sigma([F@Class.Expression]) set)∧(Pi([F@Class.Expression]) set)))))`
- **Proof Term:** `PForaR_prf (...)  (87748 pedestal proof nodes)`
- **Axioms Used:** `axm_heredity, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_subclass, def_is_set, def_dependent_sum, def_class_eq, def_unary_union, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_dependent_product, def_total_on`
- **Pedestal Prf Nodes:** `87748 (expanded: 843698126)`
- **Standalone Certificate:** [proofs/thm_dependent_type_sizes.html](../MKTD1A/theorems/thm_dependent_type_sizes.html)

### 3.231 `thm_dependent_product_characterization` — Characterization of dependent product members as fibrewise typed set functions (Theorem)

- **Identifier:** `thm_dependent_product_characterization` (entry `3.231`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(f:Class)((f∈Pi(F))⟷((f function)∧FamIn(f,F))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])(([f@Class.Expression]∈Pi([F@Class.Expression]))⟷(([f@Class.Expression] function)∧FamIn([f@Class.Expression],[F@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (19310 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_dependent_product, def_total_on, def_single_valued, def_subclass, def_class_eq, def_set_function, def_pure_graph, def_family, def_class_function, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_universal_class, def_pairful_class, def_power_class, def_second_projection, def_value_at_arg, def_unary_union, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_big_domain, def_is_set_valued, def_dependent_sum, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_family_membership, def_family_membership_over, def_binary_intersection, def_flat_values, def_is_proper_class`
- **Pedestal Prf Nodes:** `19310 (expanded: 390143500)`
- **Standalone Certificate:** [proofs/thm_dependent_product_characterization.html](../MKTD1A/theorems/thm_dependent_product_characterization.html)

### 3.232 `thm_dependent_product_abstraction` — Unique dependent product abstraction of a typed class function on a set domain (Theorem)

- **Identifier:** `thm_dependent_product_abstraction` (entry `3.232`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(F:Class)((((F class-function)∧(Dom(G) set))∧((Dom(G)⊆Dom(F))∧FamInOver(F,G,Dom(G))))⟶∃!(f:Class)((f∈Pi(G))∧FamEqOver(f,F,Dom(G)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])(((([F@Class.Expression] class-function)∧(Dom([G@Class.Expression]) set))∧((Dom([G@Class.Expression])⊆Dom([F@Class.Expression]))∧FamInOver([F@Class.Expression],[G@Class.Expression],Dom([G@Class.Expression]))))⟶∃!([f@Variable]:[Class@Type])(([f@Class.Expression]∈Pi([G@Class.Expression]))∧FamEqOver([f@Class.Expression],[F@Class.Expression],Dom([G@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (51531 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_exists_unique, def_is_set, def_dependent_product, def_total_on, def_single_valued, def_subclass, def_class_eq, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_at_most_one, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_domain_restriction, def_dependent_sum, def_family_membership_over, def_family_equality_over, def_family_equality, def_is_singleton, def_set_function, def_family_membership`
- **Pedestal Prf Nodes:** `51531 (expanded: 3515255988)`
- **Standalone Certificate:** [proofs/thm_dependent_product_abstraction.html](../MKTD1A/theorems/thm_dependent_product_abstraction.html)

### 3.233 `thm_empty_recursion_approximation` — The empty recursion approximation (Theorem)

- **Identifier:** `thm_empty_recursion_approximation` (entry `3.233`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)ApproxOn(G,∅,∅))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])ApproxOn([G@Class.Expression],∅,∅))`
- **Proof Term:** `PForaR_prf (...)  (5258 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_iff_intro, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_neg_elim, axm_prop_ex_falso, axm_equal_elements`
- **Definitions Used:** `def_approximation_on, def_recursion_law, def_transfinite_approximation, def_set_function, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_empty_set, def_flat_values, def_pure_graph, def_is_set_valued, def_successor, def_inductive_class, def_omega, def_class_of_ordinals, def_transitive_class, def_ordinal_class`
- **Pedestal Prf Nodes:** `5258 (expanded: 27368)`
- **Standalone Certificate:** [proofs/thm_empty_recursion_approximation.html](../MKTD1A/theorems/thm_empty_recursion_approximation.html)

### 3.239 `thm_m_root` — The root of an M-tree has an admissible label (Theorem)

- **Identifier:** `thm_m_root` (entry `3.239`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(t∈MType(F))(t(∅)∈Dom(F)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀(t∈MType([F@Class.Expression]))([t@Class.Expression](∅)∈Dom([F@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (399 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_is_set, def_m_type, def_class_eq, def_subclass, def_m_invariant`
- **Pedestal Prf Nodes:** `399 (expanded: 613)`
- **Standalone Certificate:** [proofs/thm_m_root.html](../MKTD1A/theorems/thm_m_root.html)

### 3.240 `thm_m_branch` — Every enabled branch of an M-tree is an M-tree (Theorem)

- **Identifier:** `thm_m_branch` (entry `3.240`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(t:Class)∀(b:Class)((t∈MType(F))⟶((b∈F(t(∅)))⟶(MTail(t,(t(∅),b))∈MType(F)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])(([t@Class.Expression]∈MType([F@Class.Expression]))⟶(([b@Class.Expression]∈[F@Class.Expression]([t@Class.Expression](∅)))⟶(MTail([t@Class.Expression],([t@Class.Expression](∅),[b@Class.Expression]))∈MType([F@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (885 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_is_set, def_m_type, def_class_eq, def_subclass, def_m_invariant`
- **Pedestal Prf Nodes:** `885 (expanded: 1313)`
- **Standalone Certificate:** [proofs/thm_m_branch.html](../MKTD1A/theorems/thm_m_branch.html)

### 3.241 `thm_successor_recursion_approximation` — Unique successor extension of a recursion approximation (Theorem)

- **Identifier:** `thm_successor_recursion_approximation` (entry `3.241`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(A:Class)((G class-function)⟶((Dom(G)=V)⟶(ApproxOn(G,g,A)⟶∃!(h:Class)(ApproxOn(G,h,Succ(A))∧((Restrict(h,A)=g)∧(h(A)=G(g))))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(([G@Class.Expression] class-function)⟶((Dom([G@Class.Expression])=V)⟶(ApproxOn([G@Class.Expression],[g@Class.Expression],[A@Class.Expression])⟶∃!([h@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[h@Class.Expression],Succ([A@Class.Expression]))∧((Restrict([h@Class.Expression],[A@Class.Expression])=[g@Class.Expression])∧([h@Class.Expression]([A@Class.Expression])=[G@Class.Expression]([g@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (1890 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_iff_intro, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_exponent, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_pair_set, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_exists_unique, def_recursion_law, def_transfinite_approximation, def_class_eq, def_successor, def_subclass, def_inductive_class, def_empty_set, def_is_set, def_transitive_class, def_ordinal_class, def_class_of_ordinals, def_power_class, def_binary_union, def_singleton_set, def_domain_restriction, def_pure_graph, def_family, def_class_function, def_has_concentrated_values, def_big_domain, def_is_proper_class, def_universal_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_set1, def_set0, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_set_function, def_single_valued, def_flat_values, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_singleton, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_approximation_on, def_family_equality, def_family_equality_over, def_is_singleton, def_graph_agreement`
- **Pedestal Prf Nodes:** `1890 (expanded: 628457241)`
- **Standalone Certificate:** [proofs/thm_successor_recursion_approximation.html](../MKTD1A/theorems/thm_successor_recursion_approximation.html)

### 3.242 `thm_limit_recursion_approximation` — Unique recursion approximation on a set limit ordinal (Theorem)

- **Identifier:** `thm_limit_recursion_approximation` (entry `3.242`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(A∈ON)(isLimitOrd(A)⟶((∀(x∈A)(∃(f:Class)ApproxOn(G,f,x)))⟶∃!(h:Class)(ApproxOn(G,h,A)∧∀(x∈A)(∀(f:Class)(ApproxOn(G,f,x)⟶(Restrict(h,x)=f)))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀(A∈ON)(isLimitOrd([A@Class.Expression])⟶((∀(x∈[A@Class.Expression])(∃([f@Variable]:[Class@Type])ApproxOn([G@Class.Expression],[f@Class.Expression],[x@Class.Expression])))⟶∃!([h@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[h@Class.Expression],[A@Class.Expression])∧∀(x∈[A@Class.Expression])(∀([f@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[f@Class.Expression],[x@Class.Expression])⟶(Restrict([h@Class.Expression],[x@Class.Expression])=[f@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (183 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_iff_intro, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_global_choice, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_exists_unique, def_approximation_on, def_recursion_law, def_transfinite_approximation, def_class_eq, def_subclass, def_is_set, def_domain_restriction, def_pure_graph, def_family, def_class_function, def_has_concentrated_values, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_set_function, def_transitive_class, def_ordinal_class, def_class_of_ordinals, def_binary_intersection, def_graph_agreement, def_single_valued, def_flat_values, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_singleton, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_limit_ordinal, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `183 (expanded: 819821864)`
- **Standalone Certificate:** [proofs/thm_limit_recursion_approximation.html](../MKTD1A/theorems/thm_limit_recursion_approximation.html)

### 3.243 `thm_ordinal_recursion_approximation` — Unique recursion approximation on every set ordinal (Theorem)

- **Identifier:** `thm_ordinal_recursion_approximation` (entry `3.243`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)((G class-function)⟶((Dom(G)=V)⟶∀(A∈ON)(∃!(f:Class)ApproxOn(G,f,A)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])(([G@Class.Expression] class-function)⟶((Dom([G@Class.Expression])=V)⟶∀(A∈ON)(∃!([f@Variable]:[Class@Type])ApproxOn([G@Class.Expression],[f@Class.Expression],[A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (2549 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_equal_elements, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_global_choice, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_exists_unique, def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_approximation_on, def_recursion_law, def_transfinite_approximation, def_domain_restriction, def_pure_graph, def_family, def_class_function, def_has_concentrated_values, def_big_domain, def_is_proper_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_set_function, def_graph_agreement, def_single_valued, def_flat_values, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_singleton, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `2549 (expanded: 1315572302)`
- **Standalone Certificate:** [proofs/thm_ordinal_recursion_approximation.html](../MKTD1A/theorems/thm_ordinal_recursion_approximation.html)

### 3.244 `thm_transfinite_recursion` — Existence and uniqueness of transfinite recursion on the ordinals (Theorem)

- **Identifier:** `thm_transfinite_recursion` (entry `3.244`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)(((G class-function)∧(Dom(G)=V))⟶∃!(F:Class)RecSolution(G,F)))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])((([G@Class.Expression] class-function)∧(Dom([G@Class.Expression])=V))⟶∃!([F@Variable]:[Class@Type])RecSolution([G@Class.Expression],[F@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (62162 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `62162 (expanded: 40713077795)`
- **Standalone Certificate:** [proofs/thm_transfinite_recursion.html](../MKTD1A/theorems/thm_transfinite_recursion.html)

### 3.245 `thm_von_neumann_stage_graph_is_class_function` — The canonical stage graph is a class function on the ordinals (Theorem)

- **Identifier:** `thm_von_neumann_stage_graph_is_class_function` (entry `3.245`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((VStageGraph class-function)∧(Dom(VStageGraph)=ON))`
- **Schema of Types (Unicode):** `((VStageGraph class-function)∧(Dom(VStageGraph)=ON))`
- **Proof Term:** `PAlias_prf ("and_elim") (...)  (7 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_powerful_class`
- **Pedestal Prf Nodes:** `7 (expanded: 43312187571)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_graph_is_class_function.html](../MKTD1A/theorems/thm_von_neumann_stage_graph_is_class_function.html)

### 3.246 `thm_von_neumann_stage_graph_laws` — The canonical stage graph satisfies the stage laws (Theorem)

- **Identifier:** `thm_von_neumann_stage_graph_laws` (entry `3.246`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isVStageSequence(VStageGraph)`
- **Schema of Types (Unicode):** `isVStageSequence(VStageGraph)`
- **Proof Term:** `PAlias_prf ("use") (...)  (17 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_verum, axm_regularity, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_von_neumann_stage_laws, def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_ordinal_class, def_transitive_class, def_universal_class, def_power_class, def_binary_intersection, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph`
- **Pedestal Prf Nodes:** `17 (expanded: 43739634025)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_graph_laws.html](../MKTD1A/theorems/thm_von_neumann_stage_graph_laws.html)

### 3.247 `thm_every_set_in_von_neumann_stage` — Every set is included in a stage of the cumulative hierarchy (Theorem)

- **Identifier:** `thm_every_set_in_von_neumann_stage` (entry `3.247`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)((x set)⟶∃(a∈ON)(x⊆VStageGraph(a))))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶∃(a∈ON)([x@Class.Expression]⊆VStageGraph([a@Class.Expression]))))`
- **Proof Term:** `PAlias_prf ("use") (...)  (17 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_tarski_universes, axm_heredity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_exponent, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_is_set, def_universal_class, def_class_eq, def_subclass, def_power_class, def_class_of_ordinals, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws`
- **Pedestal Prf Nodes:** `17 (expanded: 43734093194)`
- **Standalone Certificate:** [proofs/thm_every_set_in_von_neumann_stage.html](../MKTD1A/theorems/thm_every_set_in_von_neumann_stage.html)

### 3.248 `thm_set_rank_graph_is_class_function` — The canonical rank graph is a class function on all sets (Theorem)

- **Identifier:** `thm_set_rank_graph_is_class_function` (entry `3.248`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((SetRankGraph class-function)∧(Dom(SetRankGraph)=V))`
- **Schema of Types (Unicode):** `((SetRankGraph class-function)∧(Dom(SetRankGraph)=V))`
- **Proof Term:** `PAlias_prf ("and_elim") (...)  (7 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws`
- **Pedestal Prf Nodes:** `7 (expanded: 828586593387)`
- **Standalone Certificate:** [proofs/thm_set_rank_graph_is_class_function.html](../MKTD1A/theorems/thm_set_rank_graph_is_class_function.html)

### 3.249 `thm_set_rank_is_least_stage` — The rank of a set is the least ordinal whose stage includes the set (Theorem)

- **Identifier:** `thm_set_rank_is_least_stage` (entry `3.249`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)((x set)⟶(((SetRankGraph(x)∈ON)∧(x⊆VStageGraph(SetRankGraph(x))))∧∀(b:Class)(((b∈ON)∧(x⊆VStageGraph(b)))⟶(SetRankGraph(x)⊆b)))))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶(((SetRankGraph([x@Class.Expression])∈ON)∧([x@Class.Expression]⊆VStageGraph(SetRankGraph([x@Class.Expression]))))∧∀([b@Variable]:[Class@Type])((([b@Class.Expression]∈ON)∧([x@Class.Expression]⊆VStageGraph([b@Class.Expression])))⟶(SetRankGraph([x@Class.Expression])⊆[b@Class.Expression])))))`
- **Proof Term:** `PAlias_prf ("and_elim") (...)  (7 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws`
- **Pedestal Prf Nodes:** `7 (expanded: 828586593387)`
- **Standalone Certificate:** [proofs/thm_set_rank_is_least_stage.html](../MKTD1A/theorems/thm_set_rank_is_least_stage.html)

### 3.250 `thm_set_rank_graph_laws` — The canonical rank graph satisfies the rank laws (Theorem)

- **Identifier:** `thm_set_rank_graph_laws` (entry `3.250`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `SetRankLaws(SetRankGraph,VStageGraph)`
- **Schema of Types (Unicode):** `SetRankLaws(SetRankGraph,VStageGraph)`
- **Proof Term:** `PAlias_prf ("use") (...)  (17 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_tarski_universes, axm_heredity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_regularity, axm_pair_set, axm_exponent, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_is_set, def_successor, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_rank_laws, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Pedestal Prf Nodes:** `17 (expanded: 1133477637729)`
- **Standalone Certificate:** [proofs/thm_set_rank_graph_laws.html](../MKTD1A/theorems/thm_set_rank_graph_laws.html)

### 3.251 `thm_set_rank_emptyset` — The rank of the empty set is 0 (Theorem)

- **Identifier:** `thm_set_rank_emptyset` (entry `3.251`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(SetRankGraph(∅)=∅)`
- **Schema of Types (Unicode):** `(SetRankGraph(∅)=∅)`
- **Proof Term:** `PAlias_prf ("eq_trans") (...)  (1152 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_tarski_universes, axm_heredity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_regularity, axm_pair_set, axm_exponent, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_is_set, def_successor, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_rank_laws, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Pedestal Prf Nodes:** `1152 (expanded: 1133479074927)`
- **Standalone Certificate:** [proofs/thm_set_rank_emptyset.html](../MKTD1A/theorems/thm_set_rank_emptyset.html)

### 3.252 `thm_set_rank_singleton` — The rank of a singleton is the successor of the rank of its element (Theorem)

- **Identifier:** `thm_set_rank_singleton` (entry `3.252`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(y:Class)((y set)⟶(SetRankGraph({y})=(SetRankGraph(y)∪{SetRankGraph(y)}))))`
- **Schema of Types (Unicode):** `(∀([y@Variable]:[Class@Type])(([y@Class.Expression] set)⟶(SetRankGraph({[y@Class.Expression]})=(SetRankGraph([y@Class.Expression])∪{SetRankGraph([y@Class.Expression])}))))`
- **Proof Term:** `PForaR_prf (...)  (3336 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_tarski_universes, axm_heredity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_regularity, axm_pair_set, axm_exponent, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_is_set, def_successor, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_rank_laws, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Pedestal Prf Nodes:** `3336 (expanded: 1962068501818)`
- **Standalone Certificate:** [proofs/thm_set_rank_singleton.html](../MKTD1A/theorems/thm_set_rank_singleton.html)

### 3.253 `thm_set_rank_one` — The rank of the singleton of the empty set is 1 (Theorem)

- **Identifier:** `thm_set_rank_one` (entry `3.253`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(SetRankGraph({∅})=(∅∪{∅}))`
- **Schema of Types (Unicode):** `(SetRankGraph({∅})=(∅∪{∅}))`
- **Proof Term:** `PAlias_prf ("rewrite") (...)  (6748 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_tarski_universes, axm_heredity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_regularity, axm_pair_set, axm_exponent, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_is_set, def_successor, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_rank_laws, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Pedestal Prf Nodes:** `6748 (expanded: 3095547607366)`
- **Standalone Certificate:** [proofs/thm_set_rank_one.html](../MKTD1A/theorems/thm_set_rank_one.html)

### 3.254 `thm_set_rank_two` — The rank of the singleton of the singleton of the empty set is 2 (Theorem)

- **Identifier:** `thm_set_rank_two` (entry `3.254`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(SetRankGraph({{∅}})=((∅∪{∅})∪{(∅∪{∅})}))`
- **Schema of Types (Unicode):** `(SetRankGraph({{∅}})=((∅∪{∅})∪{(∅∪{∅})}))`
- **Proof Term:** `PAlias_prf ("rewrite") (...)  (5613 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_tarski_universes, axm_heredity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_regularity, axm_pair_set, axm_exponent, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_is_set, def_successor, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_rank_laws, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Pedestal Prf Nodes:** `5613 (expanded: 5057616145731)`
- **Standalone Certificate:** [proofs/thm_set_rank_two.html](../MKTD1A/theorems/thm_set_rank_two.html)

### 3.255 `thm_class_universe_indexed_union_closed` — Every class-universe is closed under indexed unions (Theorem)

- **Identifier:** `thm_class_universe_indexed_union_closed` (entry `3.255`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶isIndexedUnionClosed(U)))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶isIndexedUnionClosed([U@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (87687 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_indexed_union_closed, def_tight_class, def_class_universe, def_class_preuniverse, def_subclass, def_is_set, def_unary_union, def_class_eq, def_transitive_class, def_card_less, def_card_less_eq, def_relational_image, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_valued_range, def_kuratowski_pair, def_pairful_class, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_universe, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `87687 (expanded: 2000228832)`
- **Standalone Certificate:** [proofs/thm_class_universe_indexed_union_closed.html](../MKTD1A/theorems/thm_class_universe_indexed_union_closed.html)

### 3.256 `thm_class_universe_eq_von_neumann_stage` — Every class-universe is the stage at its class of ordinals (Theorem)

- **Identifier:** `thm_class_universe_eq_von_neumann_stage` (entry `3.256`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶(U=VStageGraph((U∩ON)))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶([U@Class.Expression]=VStageGraph(([U@Class.Expression]∩ON)))))`
- **Proof Term:** `PForaR_prf (...)  (80 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_disj_elim, axm_equal_elements, axm_prop_ex_falso, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_verum, axm_regularity, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_ordinal_class, def_transitive_class, def_binary_intersection, def_hereditary_class, def_powerful_class, def_power_class, def_binary_union, def_singleton_set, def_successor, def_limit_ordinal, def_empty_set, def_nonempty_limit_ordinal_class, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_set_rank_laws, def_von_neumann_stage_laws, def_maps_into, def_universal_class, def_relational_image, def_set2, def_set1, def_set0, def_inductive_class, def_omega, def_universe, def_pairful_class, def_indexed_union_closed, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph, def_tight_class, def_kuratowski_pair`
- **Pedestal Prf Nodes:** `80 (expanded: 1179386693746)`
- **Standalone Certificate:** [proofs/thm_class_universe_eq_von_neumann_stage.html](../MKTD1A/theorems/thm_class_universe_eq_von_neumann_stage.html)

### 3.257 `thm_hf_not_class_universe` — The stage at omega is not a class-universe (Theorem)

- **Identifier:** `thm_hf_not_class_universe` (entry `3.257`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(¬(VStageGraph(ω) class-universe))`
- **Schema of Types (Unicode):** `(¬(VStageGraph(ω) class-universe))`
- **Proof Term:** `PNegR_prf (...)  (51 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_heredity, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_union, def_von_neumann_stage_laws, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph`
- **Pedestal Prf Nodes:** `51 (expanded: 43739671901)`
- **Standalone Certificate:** [proofs/thm_hf_not_class_universe.html](../MKTD1A/theorems/thm_hf_not_class_universe.html)

### 3.258 `thm_cardinality_injects` — Every cardinality injects into its class (global choice) (Theorem)

- **Identifier:** `thm_cardinality_injects` (entry `3.258`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(|X|≼X))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(|[X@Class.Expression]|≼[X@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (87634 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `87634 (expanded: 42263674097)`
- **Standalone Certificate:** [proofs/thm_cardinality_injects.html](../MKTD1A/theorems/thm_cardinality_injects.html)

### 3.259 `thm_universe_injects_into_ordinals` — The universal class injects into the ordinals (global choice) (Theorem)

- **Identifier:** `thm_universe_injects_into_ordinals` (entry `3.259`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(V≼ON)`
- **Schema of Types (Unicode):** `(V≼ON)`
- **Proof Term:** `PAlias_prf ("use") (...)  (492026 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `492026 (expanded: 52995132234)`
- **Standalone Certificate:** [proofs/thm_universe_injects_into_ordinals.html](../MKTD1A/theorems/thm_universe_injects_into_ordinals.html)

### 3.260 `thm_card_less_order` — Cardinal order: |A| < |B| exactly when A < B (Theorem)

- **Identifier:** `thm_card_less_order` (entry `3.260`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((|X|≺|Y|)⟷(X≺Y)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((|[X@Class.Expression]|≺|[Y@Class.Expression]|)⟷([X@Class.Expression]≺[Y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (151 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `151 (expanded: 98680169669)`
- **Standalone Certificate:** [proofs/thm_card_less_order.html](../MKTD1A/theorems/thm_card_less_order.html)

### 3.261 `thm_cardinality_sub_ordinals` — Every cardinality is a class of ordinals (Theorem)

- **Identifier:** `thm_cardinality_sub_ordinals` (entry `3.261`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(|X|⊆ON))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(|[X@Class.Expression]|⊆ON))`
- **Proof Term:** `PForaR_prf (...)  (536 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_binary_intersection, def_class_eq, def_cardinality`
- **Pedestal Prf Nodes:** `536 (expanded: 964)`
- **Standalone Certificate:** [proofs/thm_cardinality_sub_ordinals.html](../MKTD1A/theorems/thm_cardinality_sub_ordinals.html)

### 3.262 `thm_class_le_iff_cardinality_sub` — X injects into Y exactly when |X| is a subclass of |Y| (Theorem)

- **Identifier:** `thm_class_le_iff_cardinality_sub` (entry `3.262`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X≼Y)⟷(|X|⊆|Y|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression]≼[Y@Class.Expression])⟷(|[X@Class.Expression]|⊆|[Y@Class.Expression]|)))`
- **Proof Term:** `PForaR_prf (...)  (191 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `191 (expanded: 98680169589)`
- **Standalone Certificate:** [proofs/thm_class_le_iff_cardinality_sub.html](../MKTD1A/theorems/thm_class_le_iff_cardinality_sub.html)

### 3.263 `thm_cantor_bernstein` — Cantor-Bernstein for classes: mutual injections give equal cardinalities (Theorem)

- **Identifier:** `thm_cantor_bernstein` (entry `3.263`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X≼Y)⟶((Y≼X)⟶(|X|=|Y|))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression]≼[Y@Class.Expression])⟶(([Y@Class.Expression]≼[X@Class.Expression])⟶(|[X@Class.Expression]|=|[Y@Class.Expression]|))))`
- **Proof Term:** `PForaR_prf (...)  (103 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `103 (expanded: 670941465)`
- **Standalone Certificate:** [proofs/thm_cantor_bernstein.html](../MKTD1A/theorems/thm_cantor_bernstein.html)

### 3.264 `thm_cardinality_eq_iff` — |X| = |Y| exactly when X and Y inject into each other (Theorem)

- **Identifier:** `thm_cardinality_eq_iff` (entry `3.264`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((|X|=|Y|)⟷((X≼Y)∧(Y≼X))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((|[X@Class.Expression]|=|[Y@Class.Expression]|)⟷(([X@Class.Expression]≼[Y@Class.Expression])∧([Y@Class.Expression]≼[X@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (211 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `211 (expanded: 198031280851)`
- **Standalone Certificate:** [proofs/thm_cardinality_eq_iff.html](../MKTD1A/theorems/thm_cardinality_eq_iff.html)

### 3.265 `thm_cardinality_idempotent` — The cardinality of |X| is |X| (Theorem)

- **Identifier:** `thm_cardinality_idempotent` (entry `3.265`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(||X||=|X|))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(||[X@Class.Expression]||=|[X@Class.Expression]|))`
- **Proof Term:** `PForaR_prf (...)  (64 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `64 (expanded: 98224381056)`
- **Standalone Certificate:** [proofs/thm_cardinality_idempotent.html](../MKTD1A/theorems/thm_cardinality_idempotent.html)

### 3.266 `thm_cardinal_iff_own_cardinality` — C is a cardinal exactly when |C| = C (Theorem)

- **Identifier:** `thm_cardinal_iff_own_cardinality` (entry `3.266`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(isCard(X)⟷(|X|=X)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(isCard([X@Class.Expression])⟷(|[X@Class.Expression]|=[X@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (3061 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_cardinal, def_subclass, def_class_eq, def_cardinality, def_is_set, def_card_less_eq, def_class_map, def_unary_intersection, def_binary_intersection, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `3061 (expanded: 98224410730)`
- **Standalone Certificate:** [proofs/thm_cardinal_iff_own_cardinality.html](../MKTD1A/theorems/thm_cardinal_iff_own_cardinality.html)

### 3.267 `thm_cardinality_is_cardinal` — Every cardinality is a cardinal (Theorem)

- **Identifier:** `thm_cardinality_is_cardinal` (entry `3.267`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)isCard(|X|))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])isCard(|[X@Class.Expression]|))`
- **Proof Term:** `PForaR_prf (...)  (46 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_cardinal, def_subclass, def_class_eq, def_cardinality, def_is_set, def_card_less_eq, def_class_map, def_unary_intersection, def_binary_intersection, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `46 (expanded: 196448791830)`
- **Standalone Certificate:** [proofs/thm_cardinality_is_cardinal.html](../MKTD1A/theorems/thm_cardinality_is_cardinal.html)

### 3.268 `thm_set_cardinality_in_on` — The cardinality of a set is an ordinal in ON (Theorem)

- **Identifier:** `thm_set_cardinality_in_on` (entry `3.268`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X set)⟶(|X|∈ON)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(|[X@Class.Expression]|∈ON)))`
- **Proof Term:** `PForaR_prf (...)  (33 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_transitive_class, def_class_of_ordinals, def_ordinal_class, def_universal_class, def_power_class, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `33 (expanded: 979616648)`
- **Standalone Certificate:** [proofs/thm_set_cardinality_in_on.html](../MKTD1A/theorems/thm_set_cardinality_in_on.html)

### 3.269 `thm_class_size_comparable` — Any two classes are comparable in size (global choice) (Theorem)

- **Identifier:** `thm_class_size_comparable` (entry `3.269`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X≼Y)∨(Y≼X)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression]≼[Y@Class.Expression])∨([Y@Class.Expression]≼[X@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (135 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `135 (expanded: 202997266805)`
- **Standalone Certificate:** [proofs/thm_class_size_comparable.html](../MKTD1A/theorems/thm_class_size_comparable.html)

### 3.270 `thm_class_less_iff_cardinality_member` — X < Y exactly when |X| is a member of |Y| (Theorem)

- **Identifier:** `thm_class_less_iff_cardinality_member` (entry `3.270`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X≺Y)⟷(|X|∈|Y|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression]≺[Y@Class.Expression])⟷(|[X@Class.Expression]|∈|[Y@Class.Expression]|)))`
- **Proof Term:** `PForaR_prf (...)  (1152 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_power_class, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `1152 (expanded: 400357606918)`
- **Standalone Certificate:** [proofs/thm_class_less_iff_cardinality_member.html](../MKTD1A/theorems/thm_class_less_iff_cardinality_member.html)

### 3.271 `thm_smaller_class_is_set` — A class smaller than some class is a set (Theorem)

- **Identifier:** `thm_smaller_class_is_set` (entry `3.271`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X≺Y)⟶(X set)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression]≺[Y@Class.Expression])⟶([X@Class.Expression] set)))`
- **Proof Term:** `PForaR_prf (...)  (312 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `312 (expanded: 99539392089)`
- **Standalone Certificate:** [proofs/thm_smaller_class_is_set.html](../MKTD1A/theorems/thm_smaller_class_is_set.html)

### 3.272 `thm_cardinal_induction` — Induction on cardinals (Theorem)

- **Identifier:** `thm_cardinal_induction` (entry `3.272`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∀(k∈ON)(isCard(k)⟶((∀(m∈k)(isCard(m)⟶(m∈P)))⟶(k∈P))))⟶∀(k∈ON)(isCard(k)⟶(k∈P))))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∀(k∈ON)(isCard([k@Class.Expression])⟶((∀(m∈[k@Class.Expression])(isCard([m@Class.Expression])⟶([m@Class.Expression]∈[P@Class.Expression])))⟶([k@Class.Expression]∈[P@Class.Expression]))))⟶∀(k∈ON)(isCard([k@Class.Expression])⟶([k@Class.Expression]∈[P@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (2478 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class`
- **Pedestal Prf Nodes:** `2478 (expanded: 6497)`
- **Standalone Certificate:** [proofs/thm_cardinal_induction.html](../MKTD1A/theorems/thm_cardinal_induction.html)

### 3.273 `thm_induction_on_set_size` — Induction on the size of sets (Theorem)

- **Identifier:** `thm_induction_on_set_size` (entry `3.273`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∀(X:Class)((X set)⟶((∀(Y:Class)((Y set)⟶((Y≺X)⟶(Y∈P))))⟶(X∈P))))⟶∀(X:Class)((X set)⟶(X∈P))))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∀([X@Variable]:[Class@Type])(([X@Class.Expression] set)⟶((∀([Y@Variable]:[Class@Type])(([Y@Class.Expression] set)⟶(([Y@Class.Expression]≺[X@Class.Expression])⟶([Y@Class.Expression]∈[P@Class.Expression]))))⟶([X@Class.Expression]∈[P@Class.Expression]))))⟶∀([X@Variable]:[Class@Type])(([X@Class.Expression] set)⟶([X@Class.Expression]∈[P@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (2505 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_excluded_middle, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `2505 (expanded: 401337230056)`
- **Standalone Certificate:** [proofs/thm_induction_on_set_size.html](../MKTD1A/theorems/thm_induction_on_set_size.html)

### 3.274 `thm_least_size_member` — Every nonempty class has a member of least size (Theorem)

- **Identifier:** `thm_least_size_member` (entry `3.274`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∃(X:Class)(X∈P))⟶∃(X∈P)(∀(Y∈P)(X≼Y))))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∃([X@Variable]:[Class@Type])([X@Class.Expression]∈[P@Class.Expression]))⟶∃(X∈[P@Class.Expression])(∀(Y∈[P@Class.Expression])([X@Class.Expression]≼[Y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1695 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `1695 (expanded: 103578276890)`
- **Standalone Certificate:** [proofs/thm_least_size_member.html](../MKTD1A/theorems/thm_least_size_member.html)

### 3.275 `thm_cantor_no_injection` — Cantor: the power class of a set X does not inject into X (Theorem)

- **Identifier:** `thm_cantor_no_injection` (entry `3.275`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X set)⟶¬(𝒫(X)≼X)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] set)⟶¬(𝒫([X@Class.Expression])≼[X@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (14466 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity`
- **Definitions Used:** `def_card_less_eq, def_is_set, def_at_most_one, def_injective, def_subclass, def_class_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range`
- **Pedestal Prf Nodes:** `14466 (expanded: 418959267)`
- **Standalone Certificate:** [proofs/thm_cantor_no_injection.html](../MKTD1A/theorems/thm_cantor_no_injection.html)

### 3.276 `thm_cantor` — Cantor for classes: X < P(X) exactly when X is a set (Theorem)

- **Identifier:** `thm_cantor` (entry `3.276`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X≺𝒫(X))⟷(X set)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression]≺𝒫([X@Class.Expression]))⟷([X@Class.Expression] set)))`
- **Proof Term:** `PForaR_prf (...)  (85 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_is_set, def_at_most_one, def_injective, def_subclass, def_class_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_cardinality, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `85 (expanded: 99958351439)`
- **Standalone Certificate:** [proofs/thm_cantor.html](../MKTD1A/theorems/thm_cantor.html)

### 3.277 `thm_class_injects_into_power_class` — Every class injects into its power class (Theorem)

- **Identifier:** `thm_class_injects_into_power_class` (entry `3.277`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(X≼𝒫(X)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])([X@Class.Expression]≼𝒫([X@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (18966 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `18966 (expanded: 120337850)`
- **Standalone Certificate:** [proofs/thm_class_injects_into_power_class.html](../MKTD1A/theorems/thm_class_injects_into_power_class.html)

### 3.278 `thm_proper_classes_same_cardinality` — All proper classes have the same cardinality (Theorem)

- **Identifier:** `thm_proper_classes_same_cardinality` (entry `3.278`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X proper)⟶((Y proper)⟶(|X|=|Y|))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression] proper)⟶(([Y@Class.Expression] proper)⟶(|[X@Class.Expression]|=|[Y@Class.Expression]|))))`
- **Proof Term:** `PForaR_prf (...)  (539 pedestal proof nodes)`
- **Axioms Used:** `axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_excluded_middle, axm_regularity, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_is_proper_class, def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_binary_intersection, def_cardinality, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `539 (expanded: 1718443419)`
- **Standalone Certificate:** [proofs/thm_proper_classes_same_cardinality.html](../MKTD1A/theorems/thm_proper_classes_same_cardinality.html)

### 3.279 `thm_proper_power_class_same_cardinality` — A proper class has the cardinality of its power class (Theorem)

- **Identifier:** `thm_proper_power_class_same_cardinality` (entry `3.279`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X proper)⟶(|𝒫(X)|=|X|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] proper)⟶(|𝒫([X@Class.Expression])|=|[X@Class.Expression]|)))`
- **Proof Term:** `PForaR_prf (...)  (627 pedestal proof nodes)`
- **Axioms Used:** `axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_excluded_middle, axm_regularity, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_is_proper_class, def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_binary_intersection, def_cardinality, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `627 (expanded: 2208220817)`
- **Standalone Certificate:** [proofs/thm_proper_power_class_same_cardinality.html](../MKTD1A/theorems/thm_proper_power_class_same_cardinality.html)

### 3.280 `thm_no_largest_set_size` — For every set there is a strictly larger set (Theorem)

- **Identifier:** `thm_no_largest_set_size` (entry `3.280`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X set)⟶∃(Y:Class)((Y set)∧(X≺Y))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] set)⟶∃([Y@Variable]:[Class@Type])(([Y@Class.Expression] set)∧([X@Class.Expression]≺[Y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (56 pedestal proof nodes)`
- **Axioms Used:** `axm_tarski_universes, axm_heredity, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_exponent, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_powerful_class, def_card_less, def_card_less_eq, def_is_set, def_at_most_one, def_injective, def_subclass, def_class_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_cardinality, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `56 (expanded: 99958351814)`
- **Standalone Certificate:** [proofs/thm_no_largest_set_size.html](../MKTD1A/theorems/thm_no_largest_set_size.html)

### 3.281 `thm_set_cardinals_proper` — The class of the cardinals that are sets is proper (Theorem)

- **Identifier:** `thm_set_cardinals_proper` (entry `3.281`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `({k|(k∈ON)∧isCard(k)} proper)`
- **Schema of Types (Unicode):** `({[k@Class.Expression]|([k@Class.Expression]∈ON)∧isCard([k@Class.Expression])} proper)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (829 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_tarski_universes, axm_pair_set, axm_exponent, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_proper_class, def_card_less_eq, def_is_set, def_at_most_one, def_injective, def_subclass, def_class_eq, def_class_map, def_big_domain, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_family, def_has_concentrated_values, def_exists_unique, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_cardinality, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_powerful_class, def_is_cardinal`
- **Pedestal Prf Nodes:** `829 (expanded: 254572548430)`
- **Standalone Certificate:** [proofs/thm_set_cardinals_proper.html](../MKTD1A/theorems/thm_set_cardinals_proper.html)

### 3.282 `thm_power_class_monotone` — Power classes preserve the order of sizes (Theorem)

- **Identifier:** `thm_power_class_monotone` (entry `3.282`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X≼Y)⟶(𝒫(X)≼𝒫(Y))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression]≼[Y@Class.Expression])⟶(𝒫([X@Class.Expression])≼𝒫([Y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (46744 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_card_less, def_cardinality, def_binary_intersection, def_unary_intersection`
- **Pedestal Prf Nodes:** `46744 (expanded: 478457988)`
- **Standalone Certificate:** [proofs/thm_power_class_monotone.html](../MKTD1A/theorems/thm_power_class_monotone.html)

### 3.283 `thm_power_class_cardinality_cong` — Power classes preserve equality of cardinalities (Theorem)

- **Identifier:** `thm_power_class_cardinality_cong` (entry `3.283`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((|X|=|Y|)⟶(|𝒫(X)|=|𝒫(Y)|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((|[X@Class.Expression]|=|[Y@Class.Expression]|)⟶(|𝒫([X@Class.Expression])|=|𝒫([Y@Class.Expression])|)))`
- **Proof Term:** `PForaR_prf (...)  (198 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `198 (expanded: 595050758722)`
- **Standalone Certificate:** [proofs/thm_power_class_cardinality_cong.html](../MKTD1A/theorems/thm_power_class_cardinality_cong.html)

### 3.287 `thm_successor_cardinal_ordinal` — The successor cardinal is an ordinal class (Theorem)

- **Identifier:** `thm_successor_cardinal_ordinal` (entry `3.287`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)isOrdClass(SuccCard(X)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])isOrdClass(SuccCard([X@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (3664 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_ordinal_class, def_transitive_class, def_subclass, def_is_set, def_successor_cardinal, def_class_eq, def_class_of_ordinals, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `3664 (expanded: 455799770)`
- **Standalone Certificate:** [proofs/thm_successor_cardinal_ordinal.html](../MKTD1A/theorems/thm_successor_cardinal_ordinal.html)

### 3.288 `thm_successor_cardinal_set` — Hartogs: the ordinals that inject into a set form a set (Theorem)

- **Identifier:** `thm_successor_cardinal_set` (entry `3.288`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X set)⟶(SuccCard(X) set)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(SuccCard([X@Class.Expression]) set)))`
- **Proof Term:** `PForaR_prf (...)  (2090 pedestal proof nodes)`
- **Axioms Used:** `axm_heredity, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_subclass, def_is_set, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_successor_cardinal, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_powerful_class`
- **Pedestal Prf Nodes:** `2090 (expanded: 6338923232)`
- **Standalone Certificate:** [proofs/thm_successor_cardinal_set.html](../MKTD1A/theorems/thm_successor_cardinal_set.html)

### 3.289 `thm_successor_cardinal_in_on` — The successor cardinal of a set is an ordinal in ON (Theorem)

- **Identifier:** `thm_successor_cardinal_in_on` (entry `3.289`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X set)⟶(SuccCard(X)∈ON)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(SuccCard([X@Class.Expression])∈ON)))`
- **Proof Term:** `PForaR_prf (...)  (177 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_is_set, def_class_of_ordinals, def_class_eq, def_subclass, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_ordinal_class, def_successor_cardinal, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_powerful_class`
- **Pedestal Prf Nodes:** `177 (expanded: 6794723284)`
- **Standalone Certificate:** [proofs/thm_successor_cardinal_in_on.html](../MKTD1A/theorems/thm_successor_cardinal_in_on.html)

### 3.290 `thm_successor_cardinal_is_cardinal` — The successor cardinal is a cardinal (Theorem)

- **Identifier:** `thm_successor_cardinal_is_cardinal` (entry `3.290`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)isCard(SuccCard(X)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])isCard(SuccCard([X@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (3330 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_cardinal, def_subclass, def_class_eq, def_cardinality, def_is_set, def_card_less_eq, def_class_map, def_unary_intersection, def_binary_intersection, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_family_equality, def_family_equality_over, def_is_singleton, def_successor_cardinal, def_powerful_class`
- **Pedestal Prf Nodes:** `3330 (expanded: 291844469562)`
- **Standalone Certificate:** [proofs/thm_successor_cardinal_is_cardinal.html](../MKTD1A/theorems/thm_successor_cardinal_is_cardinal.html)

### 3.291 `thm_successor_cardinal_of_proper_class` — The successor cardinal of a proper class is ON (Theorem)

- **Identifier:** `thm_successor_cardinal_of_proper_class` (entry `3.291`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X proper)⟶(SuccCard(X)=ON)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] proper)⟶(SuccCard([X@Class.Expression])=ON)))`
- **Proof Term:** `PForaR_prf (...)  (1544 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_successor_cardinal, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_card_less, def_binary_intersection, def_cardinality, def_unary_intersection, def_class_of_ordinals, def_ordinal_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `1544 (expanded: 43578692078)`
- **Standalone Certificate:** [proofs/thm_successor_cardinal_of_proper_class.html](../MKTD1A/theorems/thm_successor_cardinal_of_proper_class.html)

### 3.292 `thm_set_less_than_successor_cardinal` — Every set is smaller than its successor cardinal (Theorem)

- **Identifier:** `thm_set_less_than_successor_cardinal` (entry `3.292`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X set)⟶(X≺SuccCard(X))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] set)⟶([X@Class.Expression]≺SuccCard([X@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (480 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_regularity, axm_heredity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_power_class, def_successor_cardinal, def_class_of_ordinals, def_transitive_class, def_binary_intersection, def_ordinal_class, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_powerful_class`
- **Pedestal Prf Nodes:** `480 (expanded: 13589448949)`
- **Standalone Certificate:** [proofs/thm_set_less_than_successor_cardinal.html](../MKTD1A/theorems/thm_set_less_than_successor_cardinal.html)

### 3.293 `thm_successor_cardinal_least` — The successor cardinal of X injects into every class larger than X (Theorem)

- **Identifier:** `thm_successor_cardinal_least` (entry `3.293`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X≺Y)⟶(SuccCard(X)≼Y)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression]≺[Y@Class.Expression])⟶(SuccCard([X@Class.Expression])≼[Y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (2716 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_successor_cardinal, def_cardinality, def_unary_intersection, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `2716 (expanded: 48100077161)`
- **Standalone Certificate:** [proofs/thm_successor_cardinal_least.html](../MKTD1A/theorems/thm_successor_cardinal_least.html)

### 3.294 `thm_less_iff_successor_cardinal_le` — For a set X: X < Y exactly when SuccCard(X) injects into Y (Theorem)

- **Identifier:** `thm_less_iff_successor_cardinal_le` (entry `3.294`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X set)⟶((X≺Y)⟷(SuccCard(X)≼Y))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(([X@Class.Expression]≺[Y@Class.Expression])⟷(SuccCard([X@Class.Expression])≼[Y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (176 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_regularity, axm_heredity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_power_class, def_successor_cardinal, def_class_of_ordinals, def_transitive_class, def_binary_intersection, def_ordinal_class, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `176 (expanded: 62024991493)`
- **Standalone Certificate:** [proofs/thm_less_iff_successor_cardinal_le.html](../MKTD1A/theorems/thm_less_iff_successor_cardinal_le.html)

### 3.295 `thm_less_successor_cardinal_iff` — For a set X: Y < SuccCard(X) exactly when Y injects into X (Theorem)

- **Identifier:** `thm_less_successor_cardinal_iff` (entry `3.295`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((X set)⟶((Y≺SuccCard(X))⟷(Y≼X))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(([Y@Class.Expression]≺SuccCard([X@Class.Expression]))⟷([Y@Class.Expression]≼[X@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (275 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_regularity, axm_heredity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_power_class, def_successor_cardinal, def_class_of_ordinals, def_transitive_class, def_binary_intersection, def_ordinal_class, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `275 (expanded: 62024991592)`
- **Standalone Certificate:** [proofs/thm_less_successor_cardinal_iff.html](../MKTD1A/theorems/thm_less_successor_cardinal_iff.html)

### 3.297 `thm_pair_in_class_product` — (a, b) is in A x B exactly when a is in A and b is in B (Theorem)

- **Identifier:** `thm_pair_in_class_product` (entry `3.297`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)∀(a:Class)∀(b:Class)(((a,b)∈ClassProduct(A,B))⟷((a∈A)∧(b∈B))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression],[b@Class.Expression])∈ClassProduct([A@Class.Expression],[B@Class.Expression]))⟷(([a@Class.Expression]∈[A@Class.Expression])∧([b@Class.Expression]∈[B@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1604 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_class_product, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class`
- **Pedestal Prf Nodes:** `1604 (expanded: 6333907)`
- **Standalone Certificate:** [proofs/thm_pair_in_class_product.html](../MKTD1A/theorems/thm_pair_in_class_product.html)

### 3.298 `thm_class_product_set` — The product of two sets is a set (Theorem)

- **Identifier:** `thm_class_product_set` (entry `3.298`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A set)⟶((B set)⟶(ClassProduct(A,B) set))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression] set)⟶(([B@Class.Expression] set)⟶(ClassProduct([A@Class.Expression],[B@Class.Expression]) set))))`
- **Proof Term:** `PForaR_prf (...)  (43178 pedestal proof nodes)`
- **Axioms Used:** `axm_heredity, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_subclass, def_is_set, def_unary_union, def_class_eq, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product`
- **Pedestal Prf Nodes:** `43178 (expanded: 443737607)`
- **Standalone Certificate:** [proofs/thm_class_product_set.html](../MKTD1A/theorems/thm_class_product_set.html)

### 3.301 `thm_w_recursion_no_branches` — Recursion at a tree without branches (Theorem)

- **Identifier:** `thm_w_recursion_no_branches` (entry `3.301`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(X:Class)∀(a:Class)∀(H:Class)∀(l:Class)(WAlgHom(F,X,a,H)⟶((l∈Dom(F))⟶((F(l)=set0)⟶(H((l,∅))=a((l,∅)))))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([l@Variable]:[Class@Type])(WAlgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[H@Class.Expression])⟶(([l@Class.Expression]∈Dom([F@Class.Expression]))⟶(([F@Class.Expression]([l@Class.Expression])=set0)⟶([H@Class.Expression](([l@Class.Expression],∅))=[a@Class.Expression](([l@Class.Expression],∅)))))))`
- **Proof Term:** `PForaR_prf (...)  (3177 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_prop_ex_falso`
- **Definitions Used:** `def_w_recursion_law, def_w_algebra_hom, def_subclass, def_class_eq, def_function_space, def_is_set, def_total_on, def_set0, def_successor, def_inductive_class, def_omega, def_set1, def_set2, def_set3, def_empty_set, def_single_valued`
- **Pedestal Prf Nodes:** `3177 (expanded: 243677)`
- **Standalone Certificate:** [proofs/thm_w_recursion_no_branches.html](../MKTD1A/theorems/thm_w_recursion_no_branches.html)

### 3.302 `thm_w_recursion_one_branch` — Recursion at a tree with one branch (Theorem)

- **Identifier:** `thm_w_recursion_one_branch` (entry `3.302`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(X:Class)∀(a:Class)∀(H:Class)∀(l:Class)∀(c:Class)(WAlgHom(F,X,a,H)⟶((l∈Dom(F))⟶((F(l)=set1)⟶((c∈WType(F))⟶(H((l,OneBranch(c)))=a((l,OneBranch(H(c))))))))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([l@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(WAlgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[H@Class.Expression])⟶(([l@Class.Expression]∈Dom([F@Class.Expression]))⟶(([F@Class.Expression]([l@Class.Expression])=set1)⟶(([c@Class.Expression]∈WType([F@Class.Expression]))⟶([H@Class.Expression](([l@Class.Expression],OneBranch([c@Class.Expression])))=[a@Class.Expression](([l@Class.Expression],OneBranch([H@Class.Expression]([c@Class.Expression]))))))))))`
- **Proof Term:** `PForaR_prf (...)  (13906 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_pair_set, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_w_recursion_law, def_w_algebra_hom, def_subclass, def_class_eq, def_function_space, def_is_set, def_total_on, def_one_branch, def_unordered_pair, def_singleton_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_singleton, def_universal_class, def_pairful_class, def_single_valued, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_maps_into`
- **Pedestal Prf Nodes:** `13906 (expanded: 198732438)`
- **Standalone Certificate:** [proofs/thm_w_recursion_one_branch.html](../MKTD1A/theorems/thm_w_recursion_one_branch.html)

### 3.303 `thm_w_recursion_two_branches` — Recursion at a tree with two branches (Theorem)

- **Identifier:** `thm_w_recursion_two_branches` (entry `3.303`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(X:Class)∀(a:Class)∀(H:Class)∀(l:Class)∀(c:Class)∀(d:Class)(WAlgHom(F,X,a,H)⟶((l∈Dom(F))⟶((F(l)=set2)⟶((c∈WType(F))⟶((d∈WType(F))⟶(H((l,TwoBranches(c,d)))=a((l,TwoBranches(H(c),H(d)))))))))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([l@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])∀([d@Variable]:[Class@Type])(WAlgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[H@Class.Expression])⟶(([l@Class.Expression]∈Dom([F@Class.Expression]))⟶(([F@Class.Expression]([l@Class.Expression])=set2)⟶(([c@Class.Expression]∈WType([F@Class.Expression]))⟶(([d@Class.Expression]∈WType([F@Class.Expression]))⟶([H@Class.Expression](([l@Class.Expression],TwoBranches([c@Class.Expression],[d@Class.Expression])))=[a@Class.Expression](([l@Class.Expression],TwoBranches([H@Class.Expression]([c@Class.Expression]),[H@Class.Expression]([d@Class.Expression])))))))))))`
- **Proof Term:** `PForaR_prf (...)  (16212 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_pair_set, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_w_recursion_law, def_w_algebra_hom, def_subclass, def_class_eq, def_function_space, def_is_set, def_total_on, def_two_branches, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_single_valued, def_universal_class, def_pairful_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_maps_into`
- **Pedestal Prf Nodes:** `16212 (expanded: 933921295)`
- **Standalone Certificate:** [proofs/thm_w_recursion_two_branches.html](../MKTD1A/theorems/thm_w_recursion_two_branches.html)

### 3.313 `thm_step_program` — An atomic step is a program (Theorem)

- **Identifier:** `thm_step_program` (entry `3.313`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(r∈StateRelations(S))(StepProgram(r)∈Programs(S)))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀(r∈StateRelations([S@Class.Expression]))(StepProgram([r@Class.Expression])∈Programs([S@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1516 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_step_program, def_class_eq, def_programs, def_subclass, def_is_set, def_w_type, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_w_closed, def_function_space, def_big_domain, def_program_signature, def_label_branches, def_set3, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_program_labels`
- **Pedestal Prf Nodes:** `1516 (expanded: 93524357)`
- **Standalone Certificate:** [proofs/thm_step_program.html](../MKTD1A/theorems/thm_step_program.html)

### 3.314 `thm_sequence_program` — A sequence of programs is a program (Theorem)

- **Identifier:** `thm_sequence_program` (entry `3.314`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(c:Class)∀(d:Class)((c∈Programs(S))⟶((d∈Programs(S))⟶(SequenceProgram(c,d)∈Programs(S)))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])∀([d@Variable]:[Class@Type])(([c@Class.Expression]∈Programs([S@Class.Expression]))⟶(([d@Class.Expression]∈Programs([S@Class.Expression]))⟶(SequenceProgram([c@Class.Expression],[d@Class.Expression])∈Programs([S@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (1551 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_sequence_program, def_class_eq, def_programs, def_subclass, def_is_set, def_w_type, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_w_closed, def_function_space, def_big_domain, def_program_signature, def_label_branches, def_set3, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_program_labels, def_two_branches`
- **Pedestal Prf Nodes:** `1551 (expanded: 208835633)`
- **Standalone Certificate:** [proofs/thm_sequence_program.html](../MKTD1A/theorems/thm_sequence_program.html)

### 3.315 `thm_if_program` — An if of programs is a program (Theorem)

- **Identifier:** `thm_if_program` (entry `3.315`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(b:Class)∀(c:Class)∀(d:Class)((b∈𝒫(S))⟶((c∈Programs(S))⟶((d∈Programs(S))⟶(IfProgram(b,c,d)∈Programs(S))))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])∀([d@Variable]:[Class@Type])(([b@Class.Expression]∈𝒫([S@Class.Expression]))⟶(([c@Class.Expression]∈Programs([S@Class.Expression]))⟶(([d@Class.Expression]∈Programs([S@Class.Expression]))⟶(IfProgram([b@Class.Expression],[c@Class.Expression],[d@Class.Expression])∈Programs([S@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (1581 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_if_program, def_class_eq, def_programs, def_subclass, def_is_set, def_w_type, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_w_closed, def_function_space, def_big_domain, def_program_signature, def_label_branches, def_set3, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_program_labels, def_two_branches`
- **Pedestal Prf Nodes:** `1581 (expanded: 208727107)`
- **Standalone Certificate:** [proofs/thm_if_program.html](../MKTD1A/theorems/thm_if_program.html)

### 3.316 `thm_while_program` — A while of a program is a program (Theorem)

- **Identifier:** `thm_while_program` (entry `3.316`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(b:Class)∀(c:Class)((b∈𝒫(S))⟶((c∈Programs(S))⟶(WhileProgram(b,c)∈Programs(S)))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(([b@Class.Expression]∈𝒫([S@Class.Expression]))⟶(([c@Class.Expression]∈Programs([S@Class.Expression]))⟶(WhileProgram([b@Class.Expression],[c@Class.Expression])∈Programs([S@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (1551 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_while_program, def_class_eq, def_programs, def_subclass, def_is_set, def_w_type, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_w_closed, def_function_space, def_big_domain, def_program_signature, def_label_branches, def_set3, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_program_labels, def_one_branch`
- **Pedestal Prf Nodes:** `1551 (expanded: 131996716)`
- **Standalone Certificate:** [proofs/thm_while_program.html](../MKTD1A/theorems/thm_while_program.html)

### 3.317 `thm_if_program_injective` — The parts of an if can be read off the program (Theorem)

- **Identifier:** `thm_if_program_injective` (entry `3.317`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(b:Class)∀(c:Class)∀(d:Class)∀(p:Class)∀(q:Class)∀(r:Class)((c set)⟶((d set)⟶((IfProgram(b,c,d)=IfProgram(p,q,r))⟶((b=p)∧(c=q)∧(d=r))))))`
- **Schema of Types (Unicode):** `(∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])∀([d@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])∀([r@Variable]:[Class@Type])(([c@Class.Expression] set)⟶(([d@Class.Expression] set)⟶((IfProgram([b@Class.Expression],[c@Class.Expression],[d@Class.Expression])=IfProgram([p@Class.Expression],[q@Class.Expression],[r@Class.Expression]))⟶(([b@Class.Expression]=[p@Class.Expression])∧([c@Class.Expression]=[q@Class.Expression])∧([d@Class.Expression]=[r@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (2944 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_if_program, def_two_branches, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3`
- **Pedestal Prf Nodes:** `2944 (expanded: 71997258)`
- **Standalone Certificate:** [proofs/thm_if_program_injective.html](../MKTD1A/theorems/thm_if_program_injective.html)

### 3.318 `thm_if_program_distinct` — An if is no atomic step, no sequence and no while (Theorem)

- **Identifier:** `thm_if_program_distinct` (entry `3.318`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(r:Class)∀(b:Class)∀(c:Class)∀(d:Class)∀(p:Class)∀(q:Class)((¬(StepProgram(r)=IfProgram(b,p,q)))∧(¬(SequenceProgram(c,d)=IfProgram(b,p,q)))∧¬(WhileProgram(b,c)=IfProgram(b,p,q))))`
- **Schema of Types (Unicode):** `(∀([r@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])∀([d@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])((¬(StepProgram([r@Class.Expression])=IfProgram([b@Class.Expression],[p@Class.Expression],[q@Class.Expression])))∧(¬(SequenceProgram([c@Class.Expression],[d@Class.Expression])=IfProgram([b@Class.Expression],[p@Class.Expression],[q@Class.Expression])))∧¬(WhileProgram([b@Class.Expression],[c@Class.Expression])=IfProgram([b@Class.Expression],[p@Class.Expression],[q@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (8637 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_step_program, def_class_eq, def_if_program, def_subclass, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_sequence_program, def_while_program, def_set3, def_inductive_class, def_omega, def_singleton`
- **Pedestal Prf Nodes:** `8637 (expanded: 16903805)`
- **Standalone Certificate:** [proofs/thm_if_program_distinct.html](../MKTD1A/theorems/thm_if_program_distinct.html)

### 3.328 `thm_meaning_is_relation` — The meaning of a program is a relation on states (Theorem)

- **Identifier:** `thm_meaning_is_relation` (entry `3.328`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(c:Class)((S set)⟶((c∈Programs(S))⟶(Sem(S)(c)∈StateRelations(S)))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(([S@Class.Expression] set)⟶(([c@Class.Expression]∈Programs([S@Class.Expression]))⟶(Sem([S@Class.Expression])([c@Class.Expression])∈StateRelations([S@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (451 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle`
- **Definitions Used:** `def_maps_into, def_w_algebra_hom, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_w_type, def_w_closed, def_function_space, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_total_on, def_w_recursion_law, def_program_algebra, def_program_step, def_relation_composition, def_relation_choice, def_loop_relation, def_loop_closed, def_program_signature, def_label_branches, def_set3, def_program_labels, def_state_relations, def_class_product, def_program_semantics, def_family_equality, def_family_equality_over, def_is_singleton, def_programs`
- **Pedestal Prf Nodes:** `451 (expanded: 634913689703)`
- **Standalone Certificate:** [proofs/thm_meaning_is_relation.html](../MKTD1A/theorems/thm_meaning_is_relation.html)

### 3.329 `thm_meaning_of_step` — Meaning of an atomic step (Theorem)

- **Identifier:** `thm_meaning_of_step` (entry `3.329`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(r:Class)((S set)⟶((r∈StateRelations(S))⟶(Sem(S)(StepProgram(r))=r))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([r@Variable]:[Class@Type])(([S@Class.Expression] set)⟶(([r@Class.Expression]∈StateRelations([S@Class.Expression]))⟶(Sem([S@Class.Expression])(StepProgram([r@Class.Expression]))=[r@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (5063 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_step_program, def_class_eq, def_subclass, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_w_recursion_law, def_w_algebra_hom, def_function_space, def_total_on, def_set0, def_successor, def_inductive_class, def_omega, def_set1, def_set2, def_set3, def_empty_set, def_single_valued, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_exists_unique, def_at_most_one, def_flat_values, def_is_proper_class, def_power_class, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_w_type, def_w_closed, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_maps_into, def_program_algebra, def_program_step, def_relation_composition, def_relation_choice, def_loop_relation, def_loop_closed, def_program_signature, def_label_branches, def_program_labels, def_state_relations, def_class_product, def_program_semantics, def_family_equality, def_family_equality_over, def_is_singleton, def_programs`
- **Pedestal Prf Nodes:** `5063 (expanded: 635032442677)`
- **Standalone Certificate:** [proofs/thm_meaning_of_step.html](../MKTD1A/theorems/thm_meaning_of_step.html)

### 3.330 `thm_meaning_of_sequence` — Meaning of a sequence (Theorem)

- **Identifier:** `thm_meaning_of_sequence` (entry `3.330`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(c:Class)∀(d:Class)((S set)⟶((c∈Programs(S))⟶((d∈Programs(S))⟶(Sem(S)(SequenceProgram(c,d))=RelationComposition(Sem(S)(c),Sem(S)(d)))))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])∀([d@Variable]:[Class@Type])(([S@Class.Expression] set)⟶(([c@Class.Expression]∈Programs([S@Class.Expression]))⟶(([d@Class.Expression]∈Programs([S@Class.Expression]))⟶(Sem([S@Class.Expression])(SequenceProgram([c@Class.Expression],[d@Class.Expression]))=RelationComposition(Sem([S@Class.Expression])([c@Class.Expression]),Sem([S@Class.Expression])([d@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (6265 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_heredity, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_sequence_program, def_class_eq, def_subclass, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_w_recursion_law, def_w_algebra_hom, def_function_space, def_total_on, def_two_branches, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_single_valued, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_maps_into, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_exists_unique, def_at_most_one, def_flat_values, def_is_proper_class, def_is_set_valued, def_pure_graph, def_w_type, def_w_closed, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_program_algebra, def_program_step, def_relation_composition, def_relation_choice, def_loop_relation, def_loop_closed, def_program_signature, def_label_branches, def_program_labels, def_state_relations, def_class_product, def_program_semantics, def_family_equality, def_family_equality_over, def_is_singleton, def_programs`
- **Pedestal Prf Nodes:** `6265 (expanded: 8259435147363)`
- **Standalone Certificate:** [proofs/thm_meaning_of_sequence.html](../MKTD1A/theorems/thm_meaning_of_sequence.html)

### 3.331 `thm_meaning_of_if` — Meaning of an if (Theorem)

- **Identifier:** `thm_meaning_of_if` (entry `3.331`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(b:Class)∀(c:Class)∀(d:Class)((S set)⟶((b∈𝒫(S))⟶((c∈Programs(S))⟶((d∈Programs(S))⟶(Sem(S)(IfProgram(b,c,d))=RelationChoice(b,Sem(S)(c),Sem(S)(d))))))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])∀([d@Variable]:[Class@Type])(([S@Class.Expression] set)⟶(([b@Class.Expression]∈𝒫([S@Class.Expression]))⟶(([c@Class.Expression]∈Programs([S@Class.Expression]))⟶(([d@Class.Expression]∈Programs([S@Class.Expression]))⟶(Sem([S@Class.Expression])(IfProgram([b@Class.Expression],[c@Class.Expression],[d@Class.Expression]))=RelationChoice([b@Class.Expression],Sem([S@Class.Expression])([c@Class.Expression]),Sem([S@Class.Expression])([d@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (6527 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_heredity, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_if_program, def_class_eq, def_subclass, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_w_recursion_law, def_w_algebra_hom, def_function_space, def_total_on, def_two_branches, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_single_valued, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_maps_into, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_exists_unique, def_at_most_one, def_flat_values, def_is_proper_class, def_is_set_valued, def_pure_graph, def_w_type, def_w_closed, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_program_algebra, def_program_step, def_relation_composition, def_relation_choice, def_loop_relation, def_loop_closed, def_program_signature, def_label_branches, def_program_labels, def_state_relations, def_class_product, def_program_semantics, def_family_equality, def_family_equality_over, def_is_singleton, def_programs`
- **Pedestal Prf Nodes:** `6527 (expanded: 8259437498518)`
- **Standalone Certificate:** [proofs/thm_meaning_of_if.html](../MKTD1A/theorems/thm_meaning_of_if.html)

### 3.332 `thm_meaning_of_while` — Meaning of a while (Theorem)

- **Identifier:** `thm_meaning_of_while` (entry `3.332`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(b:Class)∀(c:Class)((S set)⟶((b∈𝒫(S))⟶((c∈Programs(S))⟶(Sem(S)(WhileProgram(b,c))=LoopRelation(S,b,Sem(S)(c)))))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(([S@Class.Expression] set)⟶(([b@Class.Expression]∈𝒫([S@Class.Expression]))⟶(([c@Class.Expression]∈Programs([S@Class.Expression]))⟶(Sem([S@Class.Expression])(WhileProgram([b@Class.Expression],[c@Class.Expression]))=LoopRelation([S@Class.Expression],[b@Class.Expression],Sem([S@Class.Expression])([c@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (9482 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_heredity, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_while_program, def_class_eq, def_subclass, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_w_recursion_law, def_w_algebra_hom, def_function_space, def_total_on, def_one_branch, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_singleton, def_universal_class, def_pairful_class, def_single_valued, def_first_projection, def_tagged_projection, def_second_projection, def_maps_into, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_exists_unique, def_at_most_one, def_flat_values, def_is_proper_class, def_is_set_valued, def_pure_graph, def_w_type, def_w_closed, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_program_algebra, def_program_step, def_relation_composition, def_relation_choice, def_loop_relation, def_loop_closed, def_program_signature, def_label_branches, def_program_labels, def_state_relations, def_class_product, def_program_semantics, def_family_equality, def_family_equality_over, def_is_singleton, def_programs`
- **Pedestal Prf Nodes:** `9482 (expanded: 3178902211353)`
- **Standalone Certificate:** [proofs/thm_meaning_of_while.html](../MKTD1A/theorems/thm_meaning_of_while.html)

### 3.333 `thm_outcomes_of_if` — The program if and the class conditional (Theorem)

- **Identifier:** `thm_outcomes_of_if` (entry `3.333`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(b:Class)∀(c:Class)∀(d:Class)∀(s:Class)((S set)⟶((b∈𝒫(S))⟶((c∈Programs(S))⟶((d∈Programs(S))⟶(Outcomes(Sem(S)(IfProgram(b,c,d)),s)=⟦CIF (s∈b) THEN Outcomes(Sem(S)(c),s) ELSE Outcomes(Sem(S)(d),s) FI⟧))))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])∀([d@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])(([S@Class.Expression] set)⟶(([b@Class.Expression]∈𝒫([S@Class.Expression]))⟶(([c@Class.Expression]∈Programs([S@Class.Expression]))⟶(([d@Class.Expression]∈Programs([S@Class.Expression]))⟶(Outcomes(Sem([S@Class.Expression])(IfProgram([b@Class.Expression],[c@Class.Expression],[d@Class.Expression])),[s@Class.Expression])=⟦CIF ([s@Class.Expression]∈[b@Class.Expression]) THEN Outcomes(Sem([S@Class.Expression])([c@Class.Expression]),[s@Class.Expression]) ELSE Outcomes(Sem([S@Class.Expression])([d@Class.Expression]),[s@Class.Expression]) FI⟧))))))`
- **Proof Term:** `PForaR_prf (...)  (2920 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_heredity, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_subclass, def_class_eq, def_if_program, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_w_recursion_law, def_w_algebra_hom, def_function_space, def_total_on, def_two_branches, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_single_valued, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_maps_into, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_exists_unique, def_at_most_one, def_flat_values, def_is_proper_class, def_is_set_valued, def_pure_graph, def_w_type, def_w_closed, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_program_algebra, def_program_step, def_relation_composition, def_relation_choice, def_loop_relation, def_loop_closed, def_program_signature, def_label_branches, def_program_labels, def_state_relations, def_class_product, def_program_semantics, def_family_equality, def_family_equality_over, def_is_singleton, def_programs, def_outcomes`
- **Pedestal Prf Nodes:** `2920 (expanded: 16519007245341)`
- **Standalone Certificate:** [proofs/thm_outcomes_of_if.html](../MKTD1A/theorems/thm_outcomes_of_if.html)

### 3.335 `thm_while_unfolded` — A while is an if (Theorem)

- **Identifier:** `thm_while_unfolded` (entry `3.335`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(b:Class)∀(c:Class)((S set)⟶((b∈𝒫(S))⟶((c∈Programs(S))⟶(Sem(S)(WhileProgram(b,c))=Sem(S)(IfProgram(b,SequenceProgram(c,WhileProgram(b,c)),SkipProgram(S))))))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(([S@Class.Expression] set)⟶(([b@Class.Expression]∈𝒫([S@Class.Expression]))⟶(([c@Class.Expression]∈Programs([S@Class.Expression]))⟶(Sem([S@Class.Expression])(WhileProgram([b@Class.Expression],[c@Class.Expression]))=Sem([S@Class.Expression])(IfProgram([b@Class.Expression],SequenceProgram([c@Class.Expression],WhileProgram([b@Class.Expression],[c@Class.Expression])),SkipProgram([S@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (15431 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_heredity, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_while_program, def_class_eq, def_subclass, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_w_recursion_law, def_w_algebra_hom, def_function_space, def_total_on, def_one_branch, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_singleton, def_universal_class, def_pairful_class, def_single_valued, def_first_projection, def_tagged_projection, def_second_projection, def_maps_into, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_exists_unique, def_at_most_one, def_flat_values, def_is_proper_class, def_is_set_valued, def_pure_graph, def_w_type, def_w_closed, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_program_algebra, def_program_step, def_relation_composition, def_relation_choice, def_loop_relation, def_loop_closed, def_program_signature, def_label_branches, def_program_labels, def_state_relations, def_class_product, def_program_semantics, def_family_equality, def_family_equality_over, def_is_singleton, def_programs, def_identity_relation, def_skip_program, def_step_program, def_sequence_program, def_two_branches, def_if_program`
- **Pedestal Prf Nodes:** `15431 (expanded: 41945098559589)`
- **Standalone Certificate:** [proofs/thm_while_unfolded.html](../MKTD1A/theorems/thm_while_unfolded.html)

### 3.336 `thm_composition_associative` — Composition of relations is associative (Theorem)

- **Identifier:** `thm_composition_associative` (entry `3.336`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(p:Class)∀(q:Class)∀(r:Class)(RelationComposition(RelationComposition(p,q),r)=RelationComposition(p,RelationComposition(q,r))))`
- **Schema of Types (Unicode):** `(∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])∀([r@Variable]:[Class@Type])(RelationComposition(RelationComposition([p@Class.Expression],[q@Class.Expression]),[r@Class.Expression])=RelationComposition([p@Class.Expression],RelationComposition([q@Class.Expression],[r@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (2556 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_relation_composition, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection`
- **Pedestal Prf Nodes:** `2556 (expanded: 164739912)`
- **Standalone Certificate:** [proofs/thm_composition_associative.html](../MKTD1A/theorems/thm_composition_associative.html)

### 3.338 `thm_substitution_composition` — The composition of two substitutions is a substitution (Theorem)

- **Identifier:** `thm_substitution_composition` (entry `3.338`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(s:Class)∀(t:Class)((s∈Substitutions)⟶((t∈Substitutions)⟶(RelationComposition(s,t)∈Substitutions))))`
- **Schema of Types (Unicode):** `(∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])(([s@Class.Expression]∈Substitutions)⟶(([t@Class.Expression]∈Substitutions)⟶(RelationComposition([s@Class.Expression],[t@Class.Expression])∈Substitutions))))`
- **Proof Term:** `PForaR_prf (...)  (424 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_is_set, def_substitutions, def_class_eq, def_subclass, def_function_space, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_relation_composition, def_ordinal_class, def_class_of_ordinals`
- **Pedestal Prf Nodes:** `424 (expanded: 960781123)`
- **Standalone Certificate:** [proofs/thm_substitution_composition.html](../MKTD1A/theorems/thm_substitution_composition.html)

### 3.339 `thm_substitution_identity` — The identity is neutral for substitutions (Theorem)

- **Identifier:** `thm_substitution_identity` (entry `3.339`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(s∈Substitutions)((RelationComposition(s,IdentityRelation(ω))=s)∧(RelationComposition(IdentityRelation(ω),s)=s)))`
- **Schema of Types (Unicode):** `(∀(s∈Substitutions)((RelationComposition([s@Class.Expression],IdentityRelation(ω))=[s@Class.Expression])∧(RelationComposition(IdentityRelation(ω),[s@Class.Expression])=[s@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (727 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_function_space, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_relation_composition, def_ordinal_class, def_class_of_ordinals, def_identity_relation, def_set3`
- **Pedestal Prf Nodes:** `727 (expanded: 3673352131)`
- **Standalone Certificate:** [proofs/thm_substitution_identity.html](../MKTD1A/theorems/thm_substitution_identity.html)

### 3.342 `thm_substitution_has_size` — A substitution of finitely many coordinates has values below some size (Theorem)

- **Identifier:** `thm_substitution_has_size` (entry `3.342`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(s:Class)∀(n:Class)((s∈Substitutions)⟶((n∈CubeSizes)⟶((RelationComposition(Cut(n),s)=s)⟶∃(m∈CubeSizes)(RelationComposition(s,Cut(m))=s)))))`
- **Schema of Types (Unicode):** `(∀([s@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])(([s@Class.Expression]∈Substitutions)⟶(([n@Class.Expression]∈CubeSizes)⟶((RelationComposition(Cut([n@Class.Expression]),[s@Class.Expression])=[s@Class.Expression])⟶∃(m∈CubeSizes)(RelationComposition([s@Class.Expression],Cut([m@Class.Expression]))=[s@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (1039 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_neg_elim, axm_prop_verum, axm_prop_excluded_middle, axm_regularity, axm_omega_is_set, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_omega, def_successor, def_class_eq, def_inductive_class, def_set0, def_set1, def_set2, def_set3, def_cube_sizes, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_power_class, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_singleton, def_total_on, def_function_space, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_second_projection, def_single_valued, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_relation_composition, def_cut`
- **Pedestal Prf Nodes:** `1039 (expanded: 3059176790)`
- **Standalone Certificate:** [proofs/thm_substitution_has_size.html](../MKTD1A/theorems/thm_substitution_has_size.html)

### 3.345 `thm_open_box_stable` — An open box is closed under every further substitution (Theorem)

- **Identifier:** `thm_open_box_stable` (entry `3.345`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(n:Class)∀(w:Class)∀(s:Class)∀(t:Class)((s∈OpenBox(n,w))⟶((t∈Substitutions)⟶(RelationComposition(s,t)∈OpenBox(n,w)))))`
- **Schema of Types (Unicode):** `(∀([n@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])(([s@Class.Expression]∈OpenBox([n@Class.Expression],[w@Class.Expression]))⟶(([t@Class.Expression]∈Substitutions)⟶(RelationComposition([s@Class.Expression],[t@Class.Expression])∈OpenBox([n@Class.Expression],[w@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (1307 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_is_set, def_open_box, def_class_eq, def_subclass, def_walls, def_substitutions, def_function_space, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_relation_composition, def_ordinal_class, def_class_of_ordinals`
- **Pedestal Prf Nodes:** `1307 (expanded: 982142256)`
- **Standalone Certificate:** [proofs/thm_open_box_stable.html](../MKTD1A/theorems/thm_open_box_stable.html)

### 3.356 `thm_cube_fills_its_walls` — A cube fills the box of its own walls (Theorem)

- **Identifier:** `thm_cube_fills_its_walls` (entry `3.356`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(n:Class)∀(w:Class)∀(a:Class)(CubicalSet(X,A)⟶((a∈X)⟶(HasSize(A,n,a)⟶(BoxContents(X,A,n,w,CubeOnBox(A,n,w,a))∧Filler(X,A,n,w,CubeOnBox(A,n,w,a),a))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])(CubicalSet([X@Class.Expression],[A@Class.Expression])⟶(([a@Class.Expression]∈[X@Class.Expression])⟶(HasSize([A@Class.Expression],[n@Class.Expression],[a@Class.Expression])⟶(BoxContents([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],[w@Class.Expression],CubeOnBox([A@Class.Expression],[n@Class.Expression],[w@Class.Expression],[a@Class.Expression]))∧Filler([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],[w@Class.Expression],CubeOnBox([A@Class.Expression],[n@Class.Expression],[w@Class.Expression],[a@Class.Expression]),[a@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (5587 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_box_contents, def_is_set, def_function_space, def_class_eq, def_subclass, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_ordinal_class, def_class_of_ordinals, def_cube_on_box, def_substitution_action, def_cubical_set, def_walls, def_relation_composition, def_moves_compose, def_cut, def_set3, def_cube_sizes, def_has_size, def_filler, def_has_walls`
- **Pedestal Prf Nodes:** `5587 (expanded: 19677861820)`
- **Standalone Certificate:** [proofs/thm_cube_fills_its_walls.html](../MKTD1A/theorems/thm_cube_fills_its_walls.html)

### 3.361 `thm_join_contents` — Two fillers of a box are the ends of a box with one more direction (Theorem)

- **Identifier:** `thm_join_contents` (entry `3.361`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(n:Class)∀(w:Class)∀(b:Class)∀(x:Class)∀(y:Class)(TwoFillers(X,A,n,w,b,x,y)⟶BoxContents(X,A,Succ(n),w,Join(A,n,w,b,x,y))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(TwoFillers([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[x@Class.Expression],[y@Class.Expression])⟶BoxContents([X@Class.Expression],[A@Class.Expression],Succ([n@Class.Expression]),[w@Class.Expression],Join([A@Class.Expression],[n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[x@Class.Expression],[y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (26629 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_box_contents, def_is_set, def_function_space, def_class_eq, def_subclass, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_ordinal_class, def_class_of_ordinals, def_join, def_walls, def_substitution_action, def_cubical_set, def_two_fillers, def_filler, def_has_walls, def_join_law, def_relation_composition, def_moves_compose, def_cut, def_set3, def_cube_sizes, def_has_size`
- **Pedestal Prf Nodes:** `26629 (expanded: 93786608326)`
- **Standalone Certificate:** [proofs/thm_join_contents.html](../MKTD1A/theorems/thm_join_contents.html)

### 3.362 `thm_kan_coherence` — Coherence: two fillers of a box are joined by a path that is constant on the box (Theorem)

- **Identifier:** `thm_kan_coherence` (entry `3.362`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(n:Class)∀(w:Class)∀(b:Class)∀(x:Class)∀(y:Class)(KanComplex(X,A)⟶((w∈Walls(n))⟶(TwoFillers(X,A,n,w,b,x,y)⟶∃(z:Class)(PathOfCubes(X,A,n,x,y,z)∧Filler(X,A,Succ(n),w,Join(A,n,w,b,x,y),z)∧HasWalls(A,n,w,b,z))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(KanComplex([X@Class.Expression],[A@Class.Expression])⟶(([w@Class.Expression]∈Walls([n@Class.Expression]))⟶(TwoFillers([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[x@Class.Expression],[y@Class.Expression])⟶∃([z@Variable]:[Class@Type])(PathOfCubes([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],[x@Class.Expression],[y@Class.Expression],[z@Class.Expression])∧Filler([X@Class.Expression],[A@Class.Expression],Succ([n@Class.Expression]),[w@Class.Expression],Join([A@Class.Expression],[n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[x@Class.Expression],[y@Class.Expression]),[z@Class.Expression])∧HasWalls([A@Class.Expression],[n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[z@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (5563 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_kan_complex, def_is_set, def_cube_sizes, def_class_eq, def_subclass, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_empty_set, def_binary_union, def_singleton_set, def_set1, def_set0, def_singleton, def_set2, def_set3, def_two_fillers, def_walls, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_power_class, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_box_contents, def_function_space, def_class_product, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_class_of_ordinals, def_join, def_substitution_action, def_cubical_set, def_filler, def_has_walls, def_join_law, def_relation_composition, def_moves_compose, def_cut, def_has_size, def_path_of_cubes`
- **Pedestal Prf Nodes:** `5563 (expanded: 101712230131)`
- **Standalone Certificate:** [proofs/thm_kan_coherence.html](../MKTD1A/theorems/thm_kan_coherence.html)

### 3.370 `thm_given_cube_not_filler` — A new cube is no given cube (Theorem)

- **Identifier:** `thm_given_cube_not_filler` (entry `3.370`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(k:Class)∀(n:Class)∀(w:Class)∀(b:Class)∀(s:Class)¬(GivenCube(k)=FillCube(n,w,b,s)))`
- **Schema of Types (Unicode):** `(∀([k@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])¬(GivenCube([k@Class.Expression])=FillCube([n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[s@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (937 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_neg_elim, axm_prop_disj_elim, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_regularity`
- **Definitions Used:** `def_class_eq, def_empty_set, def_subclass, def_is_set, def_singleton_set, def_set0, def_set1, def_successor, def_binary_union, def_unordered_pair, def_set2, def_universal_class, def_pairful_class, def_power_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_given_cube, def_fill_cube`
- **Pedestal Prf Nodes:** `937 (expanded: 2821998)`
- **Standalone Certificate:** [proofs/thm_given_cube_not_filler.html](../MKTD1A/theorems/thm_given_cube_not_filler.html)

### 3.371 `thm_moved_filler_action` — A moved filler is moved by composition (Theorem)

- **Identifier:** `thm_moved_filler_action` (entry `3.371`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(n:Class)∀(w:Class)∀(b:Class)∀(s:Class)∀(t:Class)(NewCube(X,A,n,w,b,s)⟶((t∈Substitutions)⟶(FreeAction(A)((MovedFiller(n,w,b,s),t))=MovedFiller(n,w,b,RelationComposition(s,t))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])(NewCube([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[s@Class.Expression])⟶(([t@Class.Expression]∈Substitutions)⟶(FreeAction([A@Class.Expression])((MovedFiller([n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[s@Class.Expression]),[t@Class.Expression]))=MovedFiller([n@Class.Expression],[w@Class.Expression],[b@Class.Expression],RelationComposition([s@Class.Expression],[t@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (6802 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_moved_filler, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_value_at_arg, def_unary_union, def_open_box, def_walls, def_substitutions, def_function_space, def_class_product, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_relation_composition, def_ordinal_class, def_class_of_ordinals, def_box_contents, def_new_cube, def_free_action, def_given_cube, def_fill_cube, def_set3`
- **Pedestal Prf Nodes:** `6802 (expanded: 2551287866)`
- **Standalone Certificate:** [proofs/thm_moved_filler_action.html](../MKTD1A/theorems/thm_moved_filler_action.html)

### 3.372 `thm_free_closed` — The free Kan complex is closed under fillers (Theorem)

- **Identifier:** `thm_free_closed` (entry `3.372`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)FreeClosed(K,A,FreeKan(K,A)))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])FreeClosed([K@Class.Expression],[A@Class.Expression],FreeKan([K@Class.Expression],[A@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1105 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_free_closed, def_is_set, def_free_kan, def_class_eq, def_subclass, def_given_cube, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_moved_filler, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube`
- **Pedestal Prf Nodes:** `1105 (expanded: 18645524)`
- **Standalone Certificate:** [proofs/thm_free_closed.html](../MKTD1A/theorems/thm_free_closed.html)

### 3.373 `thm_free_induction` — Induction over the free Kan complex (Theorem)

- **Identifier:** `thm_free_induction` (entry `3.373`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(P:Class)(FreeClosed(K,A,P)⟶∀(x∈FreeKan(K,A))(x∈P)))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([P@Variable]:[Class@Type])(FreeClosed([K@Class.Expression],[A@Class.Expression],[P@Class.Expression])⟶∀(x∈FreeKan([K@Class.Expression],[A@Class.Expression]))([x@Class.Expression]∈[P@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (80 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_free_kan, def_class_eq`
- **Pedestal Prf Nodes:** `80 (expanded: 683)`
- **Standalone Certificate:** [proofs/thm_free_induction.html](../MKTD1A/theorems/thm_free_induction.html)

### 3.374 `thm_free_cases` — Every cube of the free Kan complex is given or a moved filler (Theorem)

- **Identifier:** `thm_free_cases` (entry `3.374`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(x∈FreeKan(K,A))((∃(k0∈K)(x=GivenCube(k0)))∨∃(n0:Class)∃(w0:Class)∃(b0:Class)∃(s0:Class)(NewCube(FreeKan(K,A),A,n0,w0,b0,s0)∧(x=MovedFiller(n0,w0,b0,s0)))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀(x∈FreeKan([K@Class.Expression],[A@Class.Expression]))((∃(k0∈[K@Class.Expression])([x@Class.Expression]=GivenCube([k0@Class.Expression])))∨∃([n0@Variable]:[Class@Type])∃([w0@Variable]:[Class@Type])∃([b0@Variable]:[Class@Type])∃([s0@Variable]:[Class@Type])(NewCube(FreeKan([K@Class.Expression],[A@Class.Expression]),[A@Class.Expression],[n0@Class.Expression],[w0@Class.Expression],[b0@Class.Expression],[s0@Class.Expression])∧([x@Class.Expression]=MovedFiller([n0@Class.Expression],[w0@Class.Expression],[b0@Class.Expression],[s0@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (1669 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_is_set, def_subclass, def_free_kan, def_class_eq, def_free_closed, def_given_cube, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_moved_filler, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube`
- **Pedestal Prf Nodes:** `1669 (expanded: 74593385)`
- **Standalone Certificate:** [proofs/thm_free_cases.html](../MKTD1A/theorems/thm_free_cases.html)

### 3.375 `thm_free_given_action` — The action on given cubes is the old one (Theorem)

- **Identifier:** `thm_free_given_action` (entry `3.375`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(k:Class)∀(s:Class)(CubicalSet(K,A)⟶((k∈K)⟶((s∈Substitutions)⟶(FreeAction(A)((GivenCube(k),s))=GivenCube(A((k,s))))))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([k@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])(CubicalSet([K@Class.Expression],[A@Class.Expression])⟶(([k@Class.Expression]∈[K@Class.Expression])⟶(([s@Class.Expression]∈Substitutions)⟶(FreeAction([A@Class.Expression])((GivenCube([k@Class.Expression]),[s@Class.Expression]))=GivenCube([A@Class.Expression](([k@Class.Expression],[s@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (290 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_value_at_arg, def_class_eq, def_subclass, def_is_set, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_free_action, def_given_cube, def_relation_composition, def_moved_filler, def_open_box, def_walls, def_fill_cube, def_set3, def_substitution_action, def_cubical_set`
- **Pedestal Prf Nodes:** `290 (expanded: 420714138)`
- **Standalone Certificate:** [proofs/thm_free_given_action.html](../MKTD1A/theorems/thm_free_given_action.html)

### 3.376 `thm_free_cubical_set` — The free Kan complex is a cubical set (Theorem)

- **Identifier:** `thm_free_cubical_set` (entry `3.376`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)(CubicalSet(K,A)⟶CubicalSet(FreeKan(K,A),FreeAction(A))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(CubicalSet([K@Class.Expression],[A@Class.Expression])⟶CubicalSet(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (54674 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_cubical_set, def_substitution_action, def_is_set, def_subclass, def_free_kan, def_class_eq, def_free_closed, def_given_cube, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_moved_filler, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube, def_free_action, def_relation_composition, def_open_box, def_walls, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_identity_relation, def_moves_compose, def_has_size, def_cut, def_cube_sizes`
- **Pedestal Prf Nodes:** `54674 (expanded: 41966059670)`
- **Standalone Certificate:** [proofs/thm_free_cubical_set.html](../MKTD1A/theorems/thm_free_cubical_set.html)

### 3.377 `thm_free_filler` — Every box of the free Kan complex has its added filler (Theorem)

- **Identifier:** `thm_free_filler` (entry `3.377`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(n:Class)∀(w:Class)∀(b:Class)((n∈CubeSizes)⟶((w∈Walls(n))⟶(BoxContents(FreeKan(K,A),FreeAction(A),n,w,b)⟶Filler(FreeKan(K,A),FreeAction(A),n,w,b,MovedFiller(n,w,b,Cut(n)))))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])(([n@Class.Expression]∈CubeSizes)⟶(([w@Class.Expression]∈Walls([n@Class.Expression]))⟶(BoxContents(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[n@Class.Expression],[w@Class.Expression],[b@Class.Expression])⟶Filler(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[n@Class.Expression],[w@Class.Expression],[b@Class.Expression],MovedFiller([n@Class.Expression],[w@Class.Expression],[b@Class.Expression],Cut([n@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (5145 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_filler, def_has_walls, def_free_closed, def_is_set, def_free_kan, def_class_eq, def_subclass, def_given_cube, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_moved_filler, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_cut, def_cube_sizes, def_relation_composition, def_has_size, def_open_box, def_walls, def_free_action`
- **Pedestal Prf Nodes:** `5145 (expanded: 35114093996)`
- **Standalone Certificate:** [proofs/thm_free_filler.html](../MKTD1A/theorems/thm_free_filler.html)

### 3.378 `thm_free_kan_complex` — The free Kan complex is a Kan complex (Theorem)

- **Identifier:** `thm_free_kan_complex` (entry `3.378`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)(CubicalSet(K,A)⟶KanComplex(FreeKan(K,A),FreeAction(A))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(CubicalSet([K@Class.Expression],[A@Class.Expression])⟶KanComplex(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (146 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_kan_complex, def_cubical_set, def_substitution_action, def_is_set, def_subclass, def_free_kan, def_class_eq, def_free_closed, def_given_cube, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_moved_filler, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube, def_free_action, def_relation_composition, def_open_box, def_walls, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_identity_relation, def_moves_compose, def_has_size, def_cut, def_cube_sizes, def_filler, def_has_walls`
- **Pedestal Prf Nodes:** `146 (expanded: 77080153842)`
- **Standalone Certificate:** [proofs/thm_free_kan_complex.html](../MKTD1A/theorems/thm_free_kan_complex.html)

### 3.379 `thm_free_coherence` — Every filler in the free Kan complex is joined to the added one (Theorem)

- **Identifier:** `thm_free_coherence` (entry `3.379`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(n:Class)∀(w:Class)∀(b:Class)∀(x:Class)(CubicalSet(K,A)⟶(BoxIn(FreeKan(K,A),FreeAction(A),n,w,b)⟶(Filler(FreeKan(K,A),FreeAction(A),n,w,b,x)⟶∃(z:Class)(PathOfCubes(FreeKan(K,A),FreeAction(A),n,MovedFiller(n,w,b,Cut(n)),x,z)∧HasWalls(FreeAction(A),n,w,b,z))))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])(CubicalSet([K@Class.Expression],[A@Class.Expression])⟶(BoxIn(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[n@Class.Expression],[w@Class.Expression],[b@Class.Expression])⟶(Filler(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[x@Class.Expression])⟶∃([z@Variable]:[Class@Type])(PathOfCubes(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[n@Class.Expression],MovedFiller([n@Class.Expression],[w@Class.Expression],[b@Class.Expression],Cut([n@Class.Expression])),[x@Class.Expression],[z@Class.Expression])∧HasWalls(FreeAction([A@Class.Expression]),[n@Class.Expression],[w@Class.Expression],[b@Class.Expression],[z@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (588 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_kan_complex, def_is_set, def_cube_sizes, def_class_eq, def_subclass, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_empty_set, def_binary_union, def_singleton_set, def_set1, def_set0, def_singleton, def_set2, def_set3, def_two_fillers, def_walls, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_power_class, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_box_contents, def_function_space, def_class_product, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_class_of_ordinals, def_join, def_substitution_action, def_cubical_set, def_filler, def_has_walls, def_join_law, def_relation_composition, def_moves_compose, def_cut, def_has_size, def_path_of_cubes, def_free_kan, def_free_closed, def_given_cube, def_moved_filler, def_new_cube, def_fill_cube, def_free_action, def_identity_relation, def_box_in`
- **Pedestal Prf Nodes:** `588 (expanded: 255872538223)`
- **Standalone Certificate:** [proofs/thm_free_coherence.html](../MKTD1A/theorems/thm_free_coherence.html)

### 3.393 `thm_image_of_box` — A cubical map sends contents of boxes to contents of boxes (Theorem)

- **Identifier:** `thm_image_of_box` (entry `3.393`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(Y:Class)∀(B:Class)∀(n:Class)∀(q0:Class)∀(b0:Class)∀(k0:Class)((n∈CubeSizes)⟶(BoxContents(X,A,n,q0,b0)⟶(CubicalMap(X,A,Y,B,k0)⟶(BoxContents(Y,B,n,q0,ImageOfBox(n,q0,b0,k0))∧∀(r∈OpenBox(n,q0))(ImageOfBox(n,q0,b0,k0)(r)=k0(b0(r))))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([q0@Variable]:[Class@Type])∀([b0@Variable]:[Class@Type])∀([k0@Variable]:[Class@Type])(([n@Class.Expression]∈CubeSizes)⟶(BoxContents([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],[q0@Class.Expression],[b0@Class.Expression])⟶(CubicalMap([X@Class.Expression],[A@Class.Expression],[Y@Class.Expression],[B@Class.Expression],[k0@Class.Expression])⟶(BoxContents([Y@Class.Expression],[B@Class.Expression],[n@Class.Expression],[q0@Class.Expression],ImageOfBox([n@Class.Expression],[q0@Class.Expression],[b0@Class.Expression],[k0@Class.Expression]))∧∀(r∈OpenBox([n@Class.Expression],[q0@Class.Expression]))(ImageOfBox([n@Class.Expression],[q0@Class.Expression],[b0@Class.Expression],[k0@Class.Expression])([r@Class.Expression])=[k0@Class.Expression]([b0@Class.Expression]([r@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (81301 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_box_contents, def_is_set, def_function_space, def_class_eq, def_subclass, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_ordinal_class, def_class_of_ordinals, def_image_of_box, def_cubical_map, def_walls, def_relation_composition, def_cut, def_set3, def_cube_sizes`
- **Pedestal Prf Nodes:** `81301 (expanded: 11095805517)`
- **Standalone Certificate:** [proofs/thm_image_of_box.html](../MKTD1A/theorems/thm_image_of_box.html)

### 3.394 `thm_free_universal` — Freeness: a map to a Kan complex with chosen fillers has exactly one extension (Theorem)

- **Identifier:** `thm_free_universal` (entry `3.394`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(Y:Class)∀(B:Class)∀(f:Class)∀(c:Class)(ExtensionData(K,A,Y,B,f,c)⟶∃(h:Class)(FreeExtension(K,A,Y,B,f,c,h)∧∀(g:Class)∀(x:Class)(FreeExtension(K,A,Y,B,f,c,g)⟶((x∈FreeKan(K,A))⟶(g(x)=h(x)))))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(ExtensionData([K@Class.Expression],[A@Class.Expression],[Y@Class.Expression],[B@Class.Expression],[f@Class.Expression],[c@Class.Expression])⟶∃([h@Variable]:[Class@Type])(FreeExtension([K@Class.Expression],[A@Class.Expression],[Y@Class.Expression],[B@Class.Expression],[f@Class.Expression],[c@Class.Expression],[h@Class.Expression])∧∀([g@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])(FreeExtension([K@Class.Expression],[A@Class.Expression],[Y@Class.Expression],[B@Class.Expression],[f@Class.Expression],[c@Class.Expression],[g@Class.Expression])⟶(([x@Class.Expression]∈FreeKan([K@Class.Expression],[A@Class.Expression]))⟶([g@Class.Expression]([x@Class.Expression])=[h@Class.Expression]([x@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (404 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_neg_elim, axm_prop_excluded_middle, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_free_extension, def_cubical_map, def_is_set, def_subclass, def_extension, def_class_eq, def_extension_closed, def_given_value, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_given_cube, def_set3, def_extension_data, def_filled_value, def_moved_filler, def_lifted_box, def_free_closed, def_free_kan, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube, def_substitution_action, def_cubical_set, def_filler, def_has_walls, def_filler_choice, def_related_box, def_uniquely_related, def_box_in, def_relation_composition, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_substitutions, def_open_box, def_powerful_class, def_ordinal_class, def_class_of_ordinals, def_walls, def_free_action, def_moves_compose, def_cut, def_cube_sizes, def_preserves_fillers, def_has_size, def_image_of_box`
- **Pedestal Prf Nodes:** `404 (expanded: 19804148073979)`
- **Standalone Certificate:** [proofs/thm_free_universal.html](../MKTD1A/theorems/thm_free_universal.html)

### 3.397 `thm_kan_filler_choice` — A Kan complex has a choice of fillers (Theorem)

- **Identifier:** `thm_kan_filler_choice` (entry `3.397`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(Y:Class)∀(B:Class)(KanComplex(Y,B)⟶FillerChoice(Y,B,ChosenFillers(Y,B))))`
- **Schema of Types (Unicode):** `(∀([Y@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(KanComplex([Y@Class.Expression],[B@Class.Expression])⟶FillerChoice([Y@Class.Expression],[B@Class.Expression],ChosenFillers([Y@Class.Expression],[B@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (307025 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle`
- **Definitions Used:** `def_filler_choice, def_kan_complex, def_filler, def_value_at_arg, def_class_eq, def_subclass, def_is_set, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_chosen_fillers, def_box_contents, def_chosen_filler, def_has_walls, def_has_size, def_cut, def_open_box, def_walls`
- **Pedestal Prf Nodes:** `307025 (expanded: 455505232)`
- **Standalone Certificate:** [proofs/thm_kan_filler_choice.html](../MKTD1A/theorems/thm_kan_filler_choice.html)

### 3.398 `thm_free_extends_to_kan` — Every map to a Kan complex extends to the free Kan complex (Theorem)

- **Identifier:** `thm_free_extends_to_kan` (entry `3.398`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(Y:Class)∀(B:Class)∀(f:Class)(CubicalSet(K,A)⟶(KanComplex(Y,B)⟶(CubicalMap(K,A,Y,B,f)⟶∃(h:Class)(CubicalMap(FreeKan(K,A),FreeAction(A),Y,B,h)∧∀(k∈K)(h(GivenCube(k))=f(k)))))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])(CubicalSet([K@Class.Expression],[A@Class.Expression])⟶(KanComplex([Y@Class.Expression],[B@Class.Expression])⟶(CubicalMap([K@Class.Expression],[A@Class.Expression],[Y@Class.Expression],[B@Class.Expression],[f@Class.Expression])⟶∃([h@Variable]:[Class@Type])(CubicalMap(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[Y@Class.Expression],[B@Class.Expression],[h@Class.Expression])∧∀(k∈[K@Class.Expression])([h@Class.Expression](GivenCube([k@Class.Expression]))=[f@Class.Expression]([k@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (492 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_neg_elim, axm_prop_excluded_middle, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_free_extension, def_cubical_map, def_is_set, def_subclass, def_extension, def_class_eq, def_extension_closed, def_given_value, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_given_cube, def_set3, def_extension_data, def_filled_value, def_moved_filler, def_lifted_box, def_free_closed, def_free_kan, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube, def_substitution_action, def_cubical_set, def_filler, def_has_walls, def_filler_choice, def_related_box, def_uniquely_related, def_box_in, def_relation_composition, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_substitutions, def_open_box, def_powerful_class, def_ordinal_class, def_class_of_ordinals, def_walls, def_free_action, def_moves_compose, def_cut, def_cube_sizes, def_preserves_fillers, def_has_size, def_image_of_box, def_kan_complex, def_chosen_fillers, def_chosen_filler`
- **Pedestal Prf Nodes:** `492 (expanded: 24253329819300)`
- **Standalone Certificate:** [proofs/thm_free_extends_to_kan.html](../MKTD1A/theorems/thm_free_extends_to_kan.html)

### 3.400 `thm_point_cubical_set` — A point is a cubical set (Theorem)

- **Identifier:** `thm_point_cubical_set` (entry `3.400`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `CubicalSet({set0},PointAction)`
- **Schema of Types (Unicode):** `CubicalSet({set0},PointAction)`
- **Proof Term:** `PAlias_prf ("use") (...)  (16628 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_cubical_set, def_substitution_action, def_subclass, def_class_eq, def_is_set, def_singleton, def_set0, def_successor, def_inductive_class, def_omega, def_set1, def_set2, def_set3, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_value_at_arg, def_unary_union, def_empty_set, def_power_class, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_second_projection, def_single_valued, def_point_action, def_substitutions, def_function_space, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_ordinal_class, def_class_of_ordinals, def_identity_relation, def_moves_compose, def_relation_composition, def_has_size, def_cut, def_cube_sizes`
- **Pedestal Prf Nodes:** `16628 (expanded: 2524270777)`
- **Standalone Certificate:** [proofs/thm_point_cubical_set.html](../MKTD1A/theorems/thm_point_cubical_set.html)

### 3.401 `thm_free_point_has_new_cube` — The free Kan complex on a point has a cube that is not given (Theorem)

- **Identifier:** `thm_free_point_has_new_cube` (entry `3.401`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∃(x∈FreeKan({set0},PointAction))(∀(k:Class)¬(x=GivenCube(k))))`
- **Schema of Types (Unicode):** `(∃(x∈FreeKan({set0},PointAction))(∀([k@Variable]:[Class@Type])¬([x@Class.Expression]=GivenCube([k@Class.Expression]))))`
- **Proof Term:** `PExisR_prf (...)  (7555 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_filler, def_has_walls, def_free_closed, def_is_set, def_free_kan, def_class_eq, def_subclass, def_given_cube, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_moved_filler, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_cut, def_cube_sizes, def_relation_composition, def_has_size, def_open_box, def_walls, def_free_action, def_powerful_class, def_cube_on_box, def_substitution_action, def_cubical_set, def_moves_compose, def_identity_relation, def_point_action`
- **Pedestal Prf Nodes:** `7555 (expanded: 104610529465)`
- **Standalone Certificate:** [proofs/thm_free_point_has_new_cube.html](../MKTD1A/theorems/thm_free_point_has_new_cube.html)

### 3.406 `thm_prepend_in_substitutions` — Prepend gives a substitution (Theorem)

- **Identifier:** `thm_prepend_in_substitutions` (entry `3.406`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(c:Class)∀(s:Class)((c∈ω)⟶((s∈Substitutions)⟶(Prepend(c,s)∈Substitutions))))`
- **Schema of Types (Unicode):** `(∀([c@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])(([c@Class.Expression]∈ω)⟶(([s@Class.Expression]∈Substitutions)⟶(Prepend([c@Class.Expression],[s@Class.Expression])∈Substitutions))))`
- **Proof Term:** `PForaR_prf (...)  (4844 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_is_set, def_substitutions, def_class_eq, def_subclass, def_function_space, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_ordinal_class, def_class_of_ordinals, def_prepend, def_set3, def_shift_map`
- **Pedestal Prf Nodes:** `4844 (expanded: 2362633903)`
- **Standalone Certificate:** [proofs/thm_prepend_in_substitutions.html](../MKTD1A/theorems/thm_prepend_in_substitutions.html)

### 3.407 `thm_prepend_eta` — A substitution is its value at the direction 2 and the rest (Theorem)

- **Identifier:** `thm_prepend_eta` (entry `3.407`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(v:Class)∀(s∈Substitutions)(((set2,v)∈s)⟶(s=Prepend(v,RelationComposition(ShiftMap,s)))))`
- **Schema of Types (Unicode):** `(∀([v@Variable]:[Class@Type])∀(s∈Substitutions)(((set2,[v@Class.Expression])∈[s@Class.Expression])⟶([s@Class.Expression]=Prepend([v@Class.Expression],RelationComposition(ShiftMap,[s@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (2237 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_function_space, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_prepend, def_set3, def_shift_map, def_relation_composition`
- **Pedestal Prf Nodes:** `2237 (expanded: 4398704571)`
- **Standalone Certificate:** [proofs/thm_prepend_eta.html](../MKTD1A/theorems/thm_prepend_eta.html)

### 3.408 `thm_shift_prepend` — The rest of Prepend(v, s) is s (Theorem)

- **Identifier:** `thm_shift_prepend` (entry `3.408`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(v:Class)∀(s:Class)((v∈ω)⟶((s∈Substitutions)⟶(RelationComposition(ShiftMap,Prepend(v,s))=s))))`
- **Schema of Types (Unicode):** `(∀([v@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])(([v@Class.Expression]∈ω)⟶(([s@Class.Expression]∈Substitutions)⟶(RelationComposition(ShiftMap,Prepend([v@Class.Expression],[s@Class.Expression]))=[s@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (705 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_function_space, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_relation_composition, def_ordinal_class, def_class_of_ordinals, def_shift_map, def_set3, def_prepend`
- **Pedestal Prf Nodes:** `705 (expanded: 5947413522)`
- **Standalone Certificate:** [proofs/thm_shift_prepend.html](../MKTD1A/theorems/thm_shift_prepend.html)

### 3.409 `thm_prepend_then` — Composition after Prepend (Theorem)

- **Identifier:** `thm_prepend_then` (entry `3.409`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(v:Class)∀(l:Class)∀(s:Class)∀(t:Class)((v∈ω)⟶((s∈Substitutions)⟶((t∈Substitutions)⟶(((v,l)∈t)⟶(RelationComposition(Prepend(v,s),t)=Prepend(l,RelationComposition(s,t))))))))`
- **Schema of Types (Unicode):** `(∀([v@Variable]:[Class@Type])∀([l@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])(([v@Class.Expression]∈ω)⟶(([s@Class.Expression]∈Substitutions)⟶(([t@Class.Expression]∈Substitutions)⟶((([v@Class.Expression],[l@Class.Expression])∈[t@Class.Expression])⟶(RelationComposition(Prepend([v@Class.Expression],[s@Class.Expression]),[t@Class.Expression])=Prepend([l@Class.Expression],RelationComposition([s@Class.Expression],[t@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (8232 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_is_set, def_function_space, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_relation_composition, def_ordinal_class, def_class_of_ordinals, def_shift_map, def_set3, def_prepend`
- **Pedestal Prf Nodes:** `8232 (expanded: 31863465903)`
- **Standalone Certificate:** [proofs/thm_prepend_then.html](../MKTD1A/theorems/thm_prepend_then.html)

### 3.410 `thm_lifted_map_in_substitutions` — A lifted substitution is a substitution (Theorem)

- **Identifier:** `thm_lifted_map_in_substitutions` (entry `3.410`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(s∈Substitutions)(LiftedMap(s)∈Substitutions))`
- **Schema of Types (Unicode):** `(∀(s∈Substitutions)(LiftedMap([s@Class.Expression])∈Substitutions))`
- **Proof Term:** `PForaR_prf (...)  (213 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_backward, axm_equal_elements, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_lifted_map, def_class_eq, def_is_set, def_substitutions, def_subclass, def_function_space, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_ordinal_class, def_class_of_ordinals, def_prepend, def_set3, def_shift_map, def_relation_composition`
- **Pedestal Prf Nodes:** `213 (expanded: 4108941560)`
- **Standalone Certificate:** [proofs/thm_lifted_map_in_substitutions.html](../MKTD1A/theorems/thm_lifted_map_in_substitutions.html)

### 3.411 `thm_lifted_map_prepend` — A lifted substitution followed by Prepend (Theorem)

- **Identifier:** `thm_lifted_map_prepend` (entry `3.411`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(v:Class)∀(s:Class)∀(t:Class)((v∈ω)⟶((s∈Substitutions)⟶((t∈Substitutions)⟶(RelationComposition(LiftedMap(s),Prepend(v,t))=Prepend(v,RelationComposition(s,t)))))))`
- **Schema of Types (Unicode):** `(∀([v@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])(([v@Class.Expression]∈ω)⟶(([s@Class.Expression]∈Substitutions)⟶(([t@Class.Expression]∈Substitutions)⟶(RelationComposition(LiftedMap([s@Class.Expression]),Prepend([v@Class.Expression],[t@Class.Expression]))=Prepend([v@Class.Expression],RelationComposition([s@Class.Expression],[t@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (8504 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_lifted_map, def_relation_composition, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_function_space, def_value_at_arg, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_shift_map, def_set3, def_prepend`
- **Pedestal Prf Nodes:** `8504 (expanded: 60093168458)`
- **Standalone Certificate:** [proofs/thm_lifted_map_prepend.html](../MKTD1A/theorems/thm_lifted_map_prepend.html)

### 3.412 `thm_lifted_map_then` — Lifting preserves composition (Theorem)

- **Identifier:** `thm_lifted_map_then` (entry `3.412`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(s:Class)∀(t:Class)((s∈Substitutions)⟶((t∈Substitutions)⟶(RelationComposition(LiftedMap(s),LiftedMap(t))=LiftedMap(RelationComposition(s,t))))))`
- **Schema of Types (Unicode):** `(∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])(([s@Class.Expression]∈Substitutions)⟶(([t@Class.Expression]∈Substitutions)⟶(RelationComposition(LiftedMap([s@Class.Expression]),LiftedMap([t@Class.Expression]))=LiftedMap(RelationComposition([s@Class.Expression],[t@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (3280 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_lifted_map, def_subclass, def_class_eq, def_relation_composition, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_prepend, def_function_space, def_value_at_arg, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_shift_map, def_set3`
- **Pedestal Prf Nodes:** `3280 (expanded: 62168980184)`
- **Standalone Certificate:** [proofs/thm_lifted_map_then.html](../MKTD1A/theorems/thm_lifted_map_then.html)

### 3.413 `thm_lifted_map_identity` — Lifting preserves the identity (Theorem)

- **Identifier:** `thm_lifted_map_identity` (entry `3.413`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(LiftedMap(IdentityRelation(ω))=IdentityRelation(ω))`
- **Schema of Types (Unicode):** `(LiftedMap(IdentityRelation(ω))=IdentityRelation(ω))`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (4405 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_lifted_map, def_class_eq, def_subclass, def_is_set, def_function_space, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_relation_composition, def_ordinal_class, def_class_of_ordinals, def_identity_relation, def_set3, def_shift_map, def_prepend`
- **Pedestal Prf Nodes:** `4405 (expanded: 22923080159)`
- **Standalone Certificate:** [proofs/thm_lifted_map_identity.html](../MKTD1A/theorems/thm_lifted_map_identity.html)

### 3.414 `thm_end_then` — A point of a path, moved (Theorem)

- **Identifier:** `thm_end_then` (entry `3.414`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(v:Class)∀(l:Class)∀(t:Class)((v∈ω)⟶((t∈Substitutions)⟶(((v,l)∈t)⟶(RelationComposition(AtEnd(v),t)=Prepend(l,t))))))`
- **Schema of Types (Unicode):** `(∀([v@Variable]:[Class@Type])∀([l@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])(([v@Class.Expression]∈ω)⟶(([t@Class.Expression]∈Substitutions)⟶((([v@Class.Expression],[l@Class.Expression])∈[t@Class.Expression])⟶(RelationComposition(AtEnd([v@Class.Expression]),[t@Class.Expression])=Prepend([l@Class.Expression],[t@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (2745 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_eq, def_at_end, def_relation_composition, def_is_set, def_function_space, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_identity_relation, def_set3, def_prepend, def_shift_map`
- **Pedestal Prf Nodes:** `2745 (expanded: 39899912892)`
- **Standalone Certificate:** [proofs/thm_end_then.html](../MKTD1A/theorems/thm_end_then.html)

### 3.415 `thm_lifted_map_end` — A lifted substitution, at a point of the path (Theorem)

- **Identifier:** `thm_lifted_map_end` (entry `3.415`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(v:Class)∀(s:Class)((v∈ω)⟶((s∈Substitutions)⟶(RelationComposition(LiftedMap(s),AtEnd(v))=Prepend(v,s)))))`
- **Schema of Types (Unicode):** `(∀([v@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])(([v@Class.Expression]∈ω)⟶(([s@Class.Expression]∈Substitutions)⟶(RelationComposition(LiftedMap([s@Class.Expression]),AtEnd([v@Class.Expression]))=Prepend([v@Class.Expression],[s@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (5129 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_at_end, def_subclass, def_class_eq, def_relation_composition, def_is_set, def_lifted_map, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_function_space, def_value_at_arg, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_shift_map, def_set3, def_prepend, def_identity_relation`
- **Pedestal Prf Nodes:** `5129 (expanded: 68129619971)`
- **Standalone Certificate:** [proofs/thm_lifted_map_end.html](../MKTD1A/theorems/thm_lifted_map_end.html)

### 3.416 `thm_shift_cut` — The shift and the cut (Theorem)

- **Identifier:** `thm_shift_cut` (entry `3.416`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(n∈CubeSizes)(RelationComposition(ShiftMap,Cut(Succ(n)))=RelationComposition(Cut(n),ShiftMap)))`
- **Schema of Types (Unicode):** `(∀(n∈CubeSizes)(RelationComposition(ShiftMap,Cut(Succ([n@Class.Expression])))=RelationComposition(Cut([n@Class.Expression]),ShiftMap)))`
- **Proof Term:** `PForaR_prf (...)  (3831 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_function_space, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_relation_composition, def_ordinal_class, def_class_of_ordinals, def_cut, def_set3, def_cube_sizes, def_shift_map`
- **Pedestal Prf Nodes:** `3831 (expanded: 36127045751)`
- **Standalone Certificate:** [proofs/thm_shift_cut.html](../MKTD1A/theorems/thm_shift_cut.html)

### 3.417 `thm_lifted_cut` — The lifted cut is the cut at the next size (Theorem)

- **Identifier:** `thm_lifted_cut` (entry `3.417`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(n∈CubeSizes)(LiftedMap(Cut(n))=Cut(Succ(n))))`
- **Schema of Types (Unicode):** `(∀(n∈CubeSizes)(LiftedMap(Cut([n@Class.Expression]))=Cut(Succ([n@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (3495 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_exponent, axm_tarski_universes, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_lifted_map, def_class_eq, def_subclass, def_is_set, def_function_space, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_total_on, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_relation_composition, def_ordinal_class, def_class_of_ordinals, def_cut, def_set3, def_cube_sizes, def_shift_map, def_prepend`
- **Pedestal Prf Nodes:** `3495 (expanded: 77421928594)`
- **Standalone Certificate:** [proofs/thm_lifted_cut.html](../MKTD1A/theorems/thm_lifted_cut.html)

### 3.430 `thm_end_of_moved_path` — The end of a moved path is the moved end (Theorem)

- **Identifier:** `thm_end_of_moved_path` (entry `3.430`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(z0:Class)∀(g0:Class)∀(e:Class)(CubicalSet(X,A)⟶((z0∈X)⟶((g0∈Substitutions)⟶((e∈set2)⟶(A((A((z0,LiftedMap(g0))),AtEnd(e)))=A((A((z0,AtEnd(e))),g0))))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([z0@Variable]:[Class@Type])∀([g0@Variable]:[Class@Type])∀([e@Variable]:[Class@Type])(CubicalSet([X@Class.Expression],[A@Class.Expression])⟶(([z0@Class.Expression]∈[X@Class.Expression])⟶(([g0@Class.Expression]∈Substitutions)⟶(([e@Class.Expression]∈set2)⟶([A@Class.Expression](([A@Class.Expression](([z0@Class.Expression],LiftedMap([g0@Class.Expression]))),AtEnd([e@Class.Expression])))=[A@Class.Expression](([A@Class.Expression](([z0@Class.Expression],AtEnd([e@Class.Expression]))),[g0@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (5160 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_backward, axm_equal_elements, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_moves_compose, def_substitution_action, def_cubical_set, def_lifted_map, def_class_eq, def_is_set, def_substitutions, def_subclass, def_function_space, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_ordinal_class, def_class_of_ordinals, def_prepend, def_set3, def_shift_map, def_relation_composition, def_at_end, def_identity_relation`
- **Pedestal Prf Nodes:** `5160 (expanded: 226279776871)`
- **Standalone Certificate:** [proofs/thm_end_of_moved_path.html](../MKTD1A/theorems/thm_end_of_moved_path.html)

### 3.431 `thm_paths_cubical_set` — The paths to a point are a cubical set (Theorem)

- **Identifier:** `thm_paths_cubical_set` (entry `3.431`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(a:Class)(CubicalSet(X,A)⟶(StillPoint(X,A,a)⟶CubicalSet(PathsTo(X,A,a),PathAction(A)))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])(CubicalSet([X@Class.Expression],[A@Class.Expression])⟶(StillPoint([X@Class.Expression],[A@Class.Expression],[a@Class.Expression])⟶CubicalSet(PathsTo([X@Class.Expression],[A@Class.Expression],[a@Class.Expression]),PathAction([A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (17846 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_cubical_set, def_substitution_action, def_value_at_arg, def_class_eq, def_subclass, def_is_set, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_path_action, def_lifted_map, def_relation_composition, def_prepend, def_substitutions, def_function_space, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_ordinal_class, def_class_of_ordinals, def_set3, def_shift_map, def_paths_to, def_moves_compose, def_at_end, def_identity_relation, def_still_point, def_has_size, def_cut, def_cube_sizes`
- **Pedestal Prf Nodes:** `17846 (expanded: 613469804019)`
- **Standalone Certificate:** [proofs/thm_paths_cubical_set.html](../MKTD1A/theorems/thm_paths_cubical_set.html)

### 3.433 `thm_start_map_cubical` — The start of a path is a cubical map (Theorem)

- **Identifier:** `thm_start_map_cubical` (entry `3.433`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(a:Class)(CubicalSet(X,A)⟶CubicalMap(PathsTo(X,A,a),PathAction(A),X,A,StartMap(A))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])(CubicalSet([X@Class.Expression],[A@Class.Expression])⟶CubicalMap(PathsTo([X@Class.Expression],[A@Class.Expression],[a@Class.Expression]),PathAction([A@Class.Expression]),[X@Class.Expression],[A@Class.Expression],StartMap([A@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (4333 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_cubical_map, def_substitution_action, def_cubical_set, def_at_end, def_class_eq, def_is_set, def_substitutions, def_subclass, def_function_space, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_ordinal_class, def_class_of_ordinals, def_prepend, def_set3, def_shift_map, def_identity_relation, def_relation_composition, def_start_map, def_paths_to, def_path_action, def_lifted_map, def_moves_compose`
- **Pedestal Prf Nodes:** `4333 (expanded: 355154109918)`
- **Standalone Certificate:** [proofs/thm_start_map_cubical.html](../MKTD1A/theorems/thm_start_map_cubical.html)

### 3.438 `thm_sphere_filling` — In a Kan complex that contracts every sphere has a filler (Theorem)

- **Identifier:** `thm_sphere_filling` (entry `3.438`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(a:Class)∀(k0:Class)∀(n:Class)∀(b:Class)(KanComplex(X,A)⟶(Contraction(X,A,a,k0)⟶((n∈CubeSizes)⟶(BoxContents(X,A,n,NoWall,b)⟶∃(z:Class)Filler(X,A,n,NoWall,b,z))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([k0@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])(KanComplex([X@Class.Expression],[A@Class.Expression])⟶(Contraction([X@Class.Expression],[A@Class.Expression],[a@Class.Expression],[k0@Class.Expression])⟶(([n@Class.Expression]∈CubeSizes)⟶(BoxContents([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],NoWall,[b@Class.Expression])⟶∃([z@Variable]:[Class@Type])Filler([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],NoWall,[b@Class.Expression],[z@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (21254 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_kan_complex, def_is_set, def_cube_sizes, def_class_eq, def_subclass, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_empty_set, def_binary_union, def_singleton_set, def_set1, def_set0, def_singleton, def_set2, def_set3, def_walls, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_power_class, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_class_of_ordinals, def_wall_above, def_pairful_class, def_no_wall, def_box_contents, def_function_space, def_class_product, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_tube, def_shift_map, def_relation_composition, def_tube_data, def_tube_value, def_at_end, def_prepend, def_fits_end, def_substitution_action, def_cubical_set, def_path_family, def_identity_relation, def_moves_compose, def_lifted_map, def_cut, def_has_size, def_paths_to, def_path_action, def_still_point, def_contraction, def_image_of_box, def_cubical_map, def_filler, def_has_walls, def_fills_tube`
- **Pedestal Prf Nodes:** `21254 (expanded: 3234738055707)`
- **Standalone Certificate:** [proofs/thm_sphere_filling.html](../MKTD1A/theorems/thm_sphere_filling.html)

### 3.441 `thm_path_fillers_choice` — The boxes of paths in the free Kan complex have chosen fillers (Theorem)

- **Identifier:** `thm_path_fillers_choice` (entry `3.441`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(a:Class)(CubicalSet(K,A)⟶(StillPoint(FreeKan(K,A),FreeAction(A),a)⟶FillerChoice(PathsTo(FreeKan(K,A),FreeAction(A),a),PathAction(FreeAction(A)),PathFillers(A,a)))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])(CubicalSet([K@Class.Expression],[A@Class.Expression])⟶(StillPoint(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[a@Class.Expression])⟶FillerChoice(PathsTo(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[a@Class.Expression]),PathAction(FreeAction([A@Class.Expression])),PathFillers([A@Class.Expression],[a@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (6990 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_filler_choice, def_filler, def_value_at_arg, def_class_eq, def_subclass, def_is_set, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_path_fillers, def_path_filler, def_cut, def_free_action, def_given_cube, def_start_map, def_image_of_box, def_open_box, def_walls, def_moved_filler, def_fill_cube, def_path_filler_from, def_lifted_wall, def_tube, def_tube_value, def_at_end, def_prepend, def_relation_composition, def_free_path_box, def_box_contents, def_has_walls, def_filler_starts_at, def_has_size, def_paths_to, def_fills_tube, def_class_of_ordinals, def_ordinal_class, def_cube_sizes, def_set3, def_wall_above, def_function_space, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_shift_map, def_tube_data, def_lifted_map, def_powerful_class, def_fits_end, def_substitution_action, def_cubical_set, def_path_family, def_identity_relation, def_moves_compose, def_path_action, def_free_kan, def_free_closed, def_new_cube, def_still_point, def_cubical_map`
- **Pedestal Prf Nodes:** `6990 (expanded: 98334291127304)`
- **Standalone Certificate:** [proofs/thm_path_fillers_choice.html](../MKTD1A/theorems/thm_path_fillers_choice.html)

### 3.445 `thm_free_contraction` — A contraction of the given cubes extends to the free Kan complex (Theorem)

- **Identifier:** `thm_free_contraction` (entry `3.445`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(a:Class)∀(f:Class)(CubicalSet(K,A)⟶(ContractsInFree(K,A,a,f)⟶Contraction(FreeKan(K,A),FreeAction(A),a,FreeContraction(K,A,a,f)))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])(CubicalSet([K@Class.Expression],[A@Class.Expression])⟶(ContractsInFree([K@Class.Expression],[A@Class.Expression],[a@Class.Expression],[f@Class.Expression])⟶Contraction(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[a@Class.Expression],FreeContraction([K@Class.Expression],[A@Class.Expression],[a@Class.Expression],[f@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (41197 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_contraction, def_contracts_in_free, def_free_extension, def_cubical_map, def_subclass, def_class_eq, def_free_contraction, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_preserves_fillers, def_image_of_box, def_open_box, def_walls, def_extension, def_extension_closed, def_given_value, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_given_cube, def_set3, def_extension_data, def_filled_value, def_moved_filler, def_lifted_box, def_free_closed, def_free_kan, def_total_on, def_function_space, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube, def_substitution_action, def_cubical_set, def_filler, def_has_walls, def_filler_choice, def_related_box, def_uniquely_related, def_box_in, def_relation_composition, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_substitutions, def_powerful_class, def_ordinal_class, def_class_of_ordinals, def_free_action, def_moves_compose, def_cut, def_cube_sizes, def_has_size, def_path_action, def_lifted_map, def_prepend, def_shift_map, def_paths_to, def_at_end, def_identity_relation, def_still_point, def_path_fillers, def_path_filler, def_start_map, def_path_filler_from, def_lifted_wall, def_tube, def_tube_value, def_free_path_box, def_filler_starts_at, def_fills_tube, def_wall_above, def_tube_data, def_fits_end, def_path_family, def_contracted_cubes`
- **Pedestal Prf Nodes:** `41197 (expanded: 3851209050933458)`
- **Standalone Certificate:** [proofs/thm_free_contraction.html](../MKTD1A/theorems/thm_free_contraction.html)

### 3.446 `thm_free_spheres` — Every sphere in the free Kan complex has a filler, if the given cubes contract (Theorem)

- **Identifier:** `thm_free_spheres` (entry `3.446`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)∀(a:Class)∀(f:Class)∀(n:Class)∀(b:Class)(CubicalSet(K,A)⟶(ContractsInFree(K,A,a,f)⟶((n∈CubeSizes)⟶(BoxContents(FreeKan(K,A),FreeAction(A),n,NoWall,b)⟶∃(z:Class)Filler(FreeKan(K,A),FreeAction(A),n,NoWall,b,z))))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])(CubicalSet([K@Class.Expression],[A@Class.Expression])⟶(ContractsInFree([K@Class.Expression],[A@Class.Expression],[a@Class.Expression],[f@Class.Expression])⟶(([n@Class.Expression]∈CubeSizes)⟶(BoxContents(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[n@Class.Expression],NoWall,[b@Class.Expression])⟶∃([z@Variable]:[Class@Type])Filler(FreeKan([K@Class.Expression],[A@Class.Expression]),FreeAction([A@Class.Expression]),[n@Class.Expression],NoWall,[b@Class.Expression],[z@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (189 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_kan_complex, def_is_set, def_cube_sizes, def_class_eq, def_subclass, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_empty_set, def_binary_union, def_singleton_set, def_set1, def_set0, def_singleton, def_set2, def_set3, def_walls, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_power_class, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_class_of_ordinals, def_wall_above, def_pairful_class, def_no_wall, def_box_contents, def_function_space, def_class_product, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_tube, def_shift_map, def_relation_composition, def_tube_data, def_tube_value, def_at_end, def_prepend, def_fits_end, def_substitution_action, def_cubical_set, def_path_family, def_identity_relation, def_moves_compose, def_lifted_map, def_cut, def_has_size, def_paths_to, def_path_action, def_still_point, def_contraction, def_image_of_box, def_cubical_map, def_filler, def_has_walls, def_fills_tube, def_free_kan, def_free_closed, def_given_cube, def_moved_filler, def_new_cube, def_fill_cube, def_free_action, def_contracts_in_free, def_free_extension, def_free_contraction, def_preserves_fillers, def_extension, def_extension_closed, def_given_value, def_extension_data, def_filled_value, def_lifted_box, def_filler_choice, def_related_box, def_uniquely_related, def_box_in, def_path_fillers, def_path_filler, def_start_map, def_path_filler_from, def_lifted_wall, def_free_path_box, def_filler_starts_at, def_contracted_cubes`
- **Pedestal Prf Nodes:** `189 (expanded: 3854520869143193)`
- **Standalone Certificate:** [proofs/thm_free_spheres.html](../MKTD1A/theorems/thm_free_spheres.html)

### 3.447 `thm_parallel_cubes` — Coherence: two cubes with the same surface are joined by a path that is constant on it (Theorem)

- **Identifier:** `thm_parallel_cubes` (entry `3.447`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(a:Class)∀(k0:Class)∀(n:Class)∀(b:Class)∀(x:Class)∀(y:Class)(KanComplex(X,A)⟶(Contraction(X,A,a,k0)⟶(TwoFillers(X,A,n,NoWall,b,x,y)⟶∃(z:Class)(PathOfCubes(X,A,n,x,y,z)∧HasWalls(A,n,NoWall,b,z))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([k0@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(KanComplex([X@Class.Expression],[A@Class.Expression])⟶(Contraction([X@Class.Expression],[A@Class.Expression],[a@Class.Expression],[k0@Class.Expression])⟶(TwoFillers([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],NoWall,[b@Class.Expression],[x@Class.Expression],[y@Class.Expression])⟶∃([z@Variable]:[Class@Type])(PathOfCubes([X@Class.Expression],[A@Class.Expression],[n@Class.Expression],[x@Class.Expression],[y@Class.Expression],[z@Class.Expression])∧HasWalls([A@Class.Expression],[n@Class.Expression],NoWall,[b@Class.Expression],[z@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (2920 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_kan_complex, def_is_set, def_cube_sizes, def_class_eq, def_subclass, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_empty_set, def_binary_union, def_singleton_set, def_set1, def_set0, def_singleton, def_set2, def_set3, def_walls, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_power_class, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_class_of_ordinals, def_wall_above, def_pairful_class, def_no_wall, def_box_contents, def_function_space, def_class_product, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_tube, def_shift_map, def_relation_composition, def_tube_data, def_tube_value, def_at_end, def_prepend, def_fits_end, def_substitution_action, def_cubical_set, def_path_family, def_identity_relation, def_moves_compose, def_lifted_map, def_cut, def_has_size, def_paths_to, def_path_action, def_still_point, def_contraction, def_image_of_box, def_cubical_map, def_filler, def_has_walls, def_fills_tube, def_two_fillers, def_join, def_join_law, def_path_of_cubes`
- **Pedestal Prf Nodes:** `2920 (expanded: 3336426403336)`
- **Standalone Certificate:** [proofs/thm_parallel_cubes.html](../MKTD1A/theorems/thm_parallel_cubes.html)

### 3.451 `thm_chain_cubical_set` — The chain is a cubical set (Theorem)

- **Identifier:** `thm_chain_cubical_set` (entry `3.451`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `CubicalSet(Chain,ChainAction)`
- **Schema of Types (Unicode):** `CubicalSet(Chain,ChainAction)`
- **Proof Term:** `PAlias_prf ("use") (...)  (18016 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_cubical_set, def_substitution_action, def_is_set, def_chain, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_value_at_arg, def_unary_union, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_chain_action, def_chain_point, def_set3, def_total_on, def_function_space, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_identity_relation, def_moves_compose, def_relation_composition, def_cube_sizes, def_cut, def_at_end, def_prepend, def_shift_map, def_has_size`
- **Pedestal Prf Nodes:** `18016 (expanded: 42182427889)`
- **Standalone Certificate:** [proofs/thm_chain_cubical_set.html](../MKTD1A/theorems/thm_chain_cubical_set.html)

### 3.456 `thm_point_of_path_moved` — A point of a path, moved by a substitution (Theorem)

- **Identifier:** `thm_point_of_path_moved` (entry `3.456`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(q0:Class)∀(v:Class)∀(g0:Class)∀(m:Class)(CubicalSet(X,A)⟶((q0∈X)⟶(HasSize(A,Succ(set2),q0)⟶((v∈ω)⟶((g0∈Substitutions)⟶(((v,m)∈g0)⟶(A((A((q0,AtEnd(v))),g0))=A((q0,AtEnd(m)))))))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([q0@Variable]:[Class@Type])∀([v@Variable]:[Class@Type])∀([g0@Variable]:[Class@Type])∀([m@Variable]:[Class@Type])(CubicalSet([X@Class.Expression],[A@Class.Expression])⟶(([q0@Class.Expression]∈[X@Class.Expression])⟶(HasSize([A@Class.Expression],Succ(set2),[q0@Class.Expression])⟶(([v@Class.Expression]∈ω)⟶(([g0@Class.Expression]∈Substitutions)⟶((([v@Class.Expression],[m@Class.Expression])∈[g0@Class.Expression])⟶([A@Class.Expression](([A@Class.Expression](([q0@Class.Expression],AtEnd([v@Class.Expression]))),[g0@Class.Expression]))=[A@Class.Expression](([q0@Class.Expression],AtEnd([m@Class.Expression])))))))))))`
- **Proof Term:** `PForaR_prf (...)  (7558 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_backward, axm_equal_elements, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_excluded_middle, axm_global_choice`
- **Definitions Used:** `def_moves_compose, def_substitution_action, def_cubical_set, def_at_end, def_class_eq, def_is_set, def_substitutions, def_subclass, def_function_space, def_class_product, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_ordinal_class, def_class_of_ordinals, def_prepend, def_set3, def_shift_map, def_identity_relation, def_relation_composition, def_has_size, def_cut, def_cube_sizes`
- **Pedestal Prf Nodes:** `7558 (expanded: 171566518467)`
- **Standalone Certificate:** [proofs/thm_point_of_path_moved.html](../MKTD1A/theorems/thm_point_of_path_moved.html)

### 3.458 `thm_chain_paths` — The paths from the points of the chain to 0 (Theorem)

- **Identifier:** `thm_chain_paths` (entry `3.458`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(l∈ω)(PathToBase(l,ChainPaths(l))∧(ChainPaths(Succ(l))=NextPath(l,ChainPaths(l)))))`
- **Schema of Types (Unicode):** `(∀(l∈ω)(PathToBase([l@Class.Expression],ChainPaths([l@Class.Expression]))∧(ChainPaths(Succ([l@Class.Expression]))=NextPath([l@Class.Expression],ChainPaths([l@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (10084 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_omega, def_successor, def_class_eq, def_inductive_class, def_set0, def_set1, def_set2, def_set3, def_chain_paths, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_path_to_base, def_still_point, def_paths_to, def_cubical_set, def_substitution_action, def_free_kan, def_free_closed, def_given_cube, def_moved_filler, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube, def_free_action, def_relation_composition, def_open_box, def_walls, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_identity_relation, def_moves_compose, def_has_size, def_cut, def_cube_sizes, def_chain, def_chain_action, def_chain_point, def_at_end, def_prepend, def_shift_map, def_path_action, def_lifted_map, def_next_path, def_square_to_base, def_filler, def_has_walls, def_filler_starts_at, def_chain_square, def_path_filler_from, def_fills_tube, def_wall_above, def_tube_data, def_powerful_class, def_tube, def_tube_value, def_fits_end, def_path_family, def_free_path_box, def_lifted_wall, def_cube_on_box`
- **Pedestal Prf Nodes:** `10084 (expanded: 438400183469860766)`
- **Standalone Certificate:** [proofs/thm_chain_paths.html](../MKTD1A/theorems/thm_chain_paths.html)

### 3.460 `thm_chain_contracts` — The chain contracts in its free Kan complex (Theorem)

- **Identifier:** `thm_chain_contracts` (entry `3.460`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `ContractsInFree(Chain,ChainAction,GivenCube((set0,set0)),ChainContraction)`
- **Schema of Types (Unicode):** `ContractsInFree(Chain,ChainAction,GivenCube((set0,set0)),ChainContraction)`
- **Proof Term:** `PAlias_prf ("use") (...)  (20325 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_contracts_in_free, def_cubical_set, def_substitution_action, def_is_set, def_subclass, def_free_kan, def_class_eq, def_free_closed, def_given_cube, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set3, def_moved_filler, def_total_on, def_function_space, def_value_at_arg, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_single_valued, def_box_contents, def_new_cube, def_fill_cube, def_free_action, def_relation_composition, def_open_box, def_walls, def_substitutions, def_class_product, def_relational_image, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_ordinal_class, def_class_of_ordinals, def_identity_relation, def_moves_compose, def_has_size, def_cut, def_cube_sizes, def_chain, def_chain_action, def_chain_point, def_at_end, def_prepend, def_shift_map, def_still_point, def_path_action, def_lifted_map, def_paths_to, def_cubical_map, def_chain_contraction, def_chain_square, def_cube_on_box, def_path_filler_from, def_lifted_wall, def_tube, def_tube_value, def_square_to_base, def_filler, def_has_walls, def_filler_starts_at, def_fills_tube, def_wall_above, def_tube_data, def_powerful_class, def_fits_end, def_path_family, def_free_path_box, def_path_to_base, def_chain_paths, def_next_path`
- **Pedestal Prf Nodes:** `20325 (expanded: 10088503129897133937)`
- **Standalone Certificate:** [proofs/thm_chain_contracts.html](../MKTD1A/theorems/thm_chain_contracts.html)

### 3.461 `thm_chain_spheres` — Every sphere of composites of paths has a filler (Theorem)

- **Identifier:** `thm_chain_spheres` (entry `3.461`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(n:Class)∀(b:Class)((n∈CubeSizes)⟶(BoxContents(FreeKan(Chain,ChainAction),FreeAction(ChainAction),n,NoWall,b)⟶∃(z:Class)Filler(FreeKan(Chain,ChainAction),FreeAction(ChainAction),n,NoWall,b,z))))`
- **Schema of Types (Unicode):** `(∀([n@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])(([n@Class.Expression]∈CubeSizes)⟶(BoxContents(FreeKan(Chain,ChainAction),FreeAction(ChainAction),[n@Class.Expression],NoWall,[b@Class.Expression])⟶∃([z@Variable]:[Class@Type])Filler(FreeKan(Chain,ChainAction),FreeAction(ChainAction),[n@Class.Expression],NoWall,[b@Class.Expression],[z@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (93 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_kan_complex, def_is_set, def_cube_sizes, def_class_eq, def_subclass, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_empty_set, def_binary_union, def_singleton_set, def_set1, def_set0, def_singleton, def_set2, def_set3, def_walls, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_power_class, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_class_of_ordinals, def_wall_above, def_pairful_class, def_no_wall, def_box_contents, def_function_space, def_class_product, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_tube, def_shift_map, def_relation_composition, def_tube_data, def_tube_value, def_at_end, def_prepend, def_fits_end, def_substitution_action, def_cubical_set, def_path_family, def_identity_relation, def_moves_compose, def_lifted_map, def_cut, def_has_size, def_paths_to, def_path_action, def_still_point, def_contraction, def_image_of_box, def_cubical_map, def_filler, def_has_walls, def_fills_tube, def_free_kan, def_free_closed, def_given_cube, def_moved_filler, def_new_cube, def_fill_cube, def_free_action, def_contracts_in_free, def_free_extension, def_free_contraction, def_preserves_fillers, def_extension, def_extension_closed, def_given_value, def_extension_data, def_filled_value, def_lifted_box, def_filler_choice, def_related_box, def_uniquely_related, def_box_in, def_path_fillers, def_path_filler, def_start_map, def_path_filler_from, def_lifted_wall, def_free_path_box, def_filler_starts_at, def_contracted_cubes, def_chain, def_chain_action, def_chain_point, def_chain_contraction, def_chain_square, def_cube_on_box, def_square_to_base, def_path_to_base, def_chain_paths, def_next_path`
- **Pedestal Prf Nodes:** `93 (expanded: 10092357692948705109)`
- **Standalone Certificate:** [proofs/thm_chain_spheres.html](../MKTD1A/theorems/thm_chain_spheres.html)

### 3.462 `thm_chain_coherence` — General coherence for composites of paths (Theorem)

- **Identifier:** `thm_chain_coherence` (entry `3.462`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(n:Class)∀(b:Class)∀(x:Class)∀(y:Class)((n∈CubeSizes)⟶(BoxContents(FreeKan(Chain,ChainAction),FreeAction(ChainAction),n,NoWall,b)⟶((Filler(FreeKan(Chain,ChainAction),FreeAction(ChainAction),n,NoWall,b,x)∧Filler(FreeKan(Chain,ChainAction),FreeAction(ChainAction),n,NoWall,b,y))⟶∃(z:Class)(PathOfCubes(FreeKan(Chain,ChainAction),FreeAction(ChainAction),n,x,y,z)∧HasWalls(FreeAction(ChainAction),n,NoWall,b,z))))))`
- **Schema of Types (Unicode):** `(∀([n@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(([n@Class.Expression]∈CubeSizes)⟶(BoxContents(FreeKan(Chain,ChainAction),FreeAction(ChainAction),[n@Class.Expression],NoWall,[b@Class.Expression])⟶((Filler(FreeKan(Chain,ChainAction),FreeAction(ChainAction),[n@Class.Expression],NoWall,[b@Class.Expression],[x@Class.Expression])∧Filler(FreeKan(Chain,ChainAction),FreeAction(ChainAction),[n@Class.Expression],NoWall,[b@Class.Expression],[y@Class.Expression]))⟶∃([z@Variable]:[Class@Type])(PathOfCubes(FreeKan(Chain,ChainAction),FreeAction(ChainAction),[n@Class.Expression],[x@Class.Expression],[y@Class.Expression],[z@Class.Expression])∧HasWalls(FreeAction(ChainAction),[n@Class.Expression],NoWall,[b@Class.Expression],[z@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (296 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_kan_complex, def_is_set, def_cube_sizes, def_class_eq, def_subclass, def_successor, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_empty_set, def_binary_union, def_singleton_set, def_set1, def_set0, def_singleton, def_set2, def_set3, def_walls, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_power_class, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_class_of_ordinals, def_wall_above, def_pairful_class, def_no_wall, def_box_contents, def_function_space, def_class_product, def_relational_image, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_single_valued, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_set_valued_domain, def_is_set_valued, def_class_function, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_total_on, def_substitutions, def_open_box, def_powerful_class, def_tube, def_shift_map, def_relation_composition, def_tube_data, def_tube_value, def_at_end, def_prepend, def_fits_end, def_substitution_action, def_cubical_set, def_path_family, def_identity_relation, def_moves_compose, def_lifted_map, def_cut, def_has_size, def_paths_to, def_path_action, def_still_point, def_contraction, def_image_of_box, def_cubical_map, def_filler, def_has_walls, def_fills_tube, def_two_fillers, def_join, def_join_law, def_path_of_cubes, def_free_kan, def_free_closed, def_given_cube, def_moved_filler, def_new_cube, def_fill_cube, def_free_action, def_chain, def_chain_action, def_chain_point, def_contracts_in_free, def_free_extension, def_free_contraction, def_preserves_fillers, def_extension, def_extension_closed, def_given_value, def_extension_data, def_filled_value, def_lifted_box, def_filler_choice, def_related_box, def_uniquely_related, def_box_in, def_path_fillers, def_path_filler, def_start_map, def_path_filler_from, def_lifted_wall, def_free_path_box, def_filler_starts_at, def_contracted_cubes, def_chain_contraction, def_chain_square, def_cube_on_box, def_square_to_base, def_path_to_base, def_chain_paths, def_next_path`
- **Pedestal Prf Nodes:** `296 (expanded: 10092357920967968198)`
- **Standalone Certificate:** [proofs/thm_chain_coherence.html](../MKTD1A/theorems/thm_chain_coherence.html)

### 3.463 `thm_class_product_monotone` — Products preserve the order of sizes (Theorem)

- **Identifier:** `thm_class_product_monotone` (entry `3.463`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)∀(C:Class)∀(D:Class)((A≼C)⟶((B≼D)⟶(ClassProduct(A,B)≼ClassProduct(C,D)))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([C@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([A@Class.Expression]≼[C@Class.Expression])⟶(([B@Class.Expression]≼[D@Class.Expression])⟶(ClassProduct([A@Class.Expression],[B@Class.Expression])≼ClassProduct([C@Class.Expression],[D@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (25912 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product`
- **Pedestal Prf Nodes:** `25912 (expanded: 318933538)`
- **Standalone Certificate:** [proofs/thm_class_product_monotone.html](../MKTD1A/theorems/thm_class_product_monotone.html)

### 3.464 `thm_class_product_cardinality_cong` — Multiplication is well defined on cardinalities (Theorem)

- **Identifier:** `thm_class_product_cardinality_cong` (entry `3.464`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)∀(C:Class)∀(D:Class)((|A|=|C|)⟶((|B|=|D|)⟶(|ClassProduct(A,B)|=|ClassProduct(C,D)|))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([C@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])((|[A@Class.Expression]|=|[C@Class.Expression]|)⟶((|[B@Class.Expression]|=|[D@Class.Expression]|)⟶(|ClassProduct([A@Class.Expression],[B@Class.Expression])|=|ClassProduct([C@Class.Expression],[D@Class.Expression])|))))`
- **Proof Term:** `PForaR_prf (...)  (348 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `348 (expanded: 793433932286)`
- **Standalone Certificate:** [proofs/thm_class_product_cardinality_cong.html](../MKTD1A/theorems/thm_class_product_cardinality_cong.html)

### 3.465 `thm_class_product_commutative` — Multiplication of cardinalities is commutative (Theorem)

- **Identifier:** `thm_class_product_commutative` (entry `3.465`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(|ClassProduct(A,B)|=|ClassProduct(B,A)|))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(|ClassProduct([A@Class.Expression],[B@Class.Expression])|=|ClassProduct([B@Class.Expression],[A@Class.Expression])|))`
- **Proof Term:** `PForaR_prf (...)  (93 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product`
- **Pedestal Prf Nodes:** `93 (expanded: 994777553)`
- **Standalone Certificate:** [proofs/thm_class_product_commutative.html](../MKTD1A/theorems/thm_class_product_commutative.html)

### 3.466 `thm_class_product_associative` — Multiplication of cardinalities is associative (Theorem)

- **Identifier:** `thm_class_product_associative` (entry `3.466`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)∀(C:Class)(|ClassProduct(ClassProduct(A,B),C)|=|ClassProduct(A,ClassProduct(B,C))|))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([C@Variable]:[Class@Type])(|ClassProduct(ClassProduct([A@Class.Expression],[B@Class.Expression]),[C@Class.Expression])|=|ClassProduct([A@Class.Expression],ClassProduct([B@Class.Expression],[C@Class.Expression]))|))`
- **Proof Term:** `PForaR_prf (...)  (393 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product`
- **Pedestal Prf Nodes:** `393 (expanded: 3182804727)`
- **Standalone Certificate:** [proofs/thm_class_product_associative.html](../MKTD1A/theorems/thm_class_product_associative.html)

### 3.467 `thm_class_injects_into_product` — A injects into its product with a nonempty class (Theorem)

- **Identifier:** `thm_class_injects_into_product` (entry `3.467`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((∃(b:Class)(b∈B))⟶(A≼ClassProduct(A,B))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((∃([b@Variable]:[Class@Type])([b@Class.Expression]∈[B@Class.Expression]))⟶([A@Class.Expression]≼ClassProduct([A@Class.Expression],[B@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (17215 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product`
- **Pedestal Prf Nodes:** `17215 (expanded: 129345240)`
- **Standalone Certificate:** [proofs/thm_class_injects_into_product.html](../MKTD1A/theorems/thm_class_injects_into_product.html)

### 3.468 `thm_class_product_singleton` — One is neutral for multiplication of cardinalities (Theorem)

- **Identifier:** `thm_class_product_singleton` (entry `3.468`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(b:Class)((b set)⟶(|ClassProduct(A,{b})|=|A|)))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])(([b@Class.Expression] set)⟶(|ClassProduct([A@Class.Expression],{[b@Class.Expression]})|=|[A@Class.Expression]|)))`
- **Proof Term:** `PForaR_prf (...)  (42044 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product`
- **Pedestal Prf Nodes:** `42044 (expanded: 957805992)`
- **Standalone Certificate:** [proofs/thm_class_product_singleton.html](../MKTD1A/theorems/thm_class_product_singleton.html)

### 3.469 `thm_class_product_empty` — The product with the empty set is empty (Theorem)

- **Identifier:** `thm_class_product_empty` (entry `3.469`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)(ClassProduct(A,∅)=∅))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])(ClassProduct([A@Class.Expression],∅)=∅))`
- **Proof Term:** `PForaR_prf (...)  (442 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_equal_elements, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_class_eq, def_subclass, def_empty_set, def_is_set, def_class_product, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_universal_class, def_pairful_class, def_power_class, def_second_projection`
- **Pedestal Prf Nodes:** `442 (expanded: 7298245)`
- **Standalone Certificate:** [proofs/thm_class_product_empty.html](../MKTD1A/theorems/thm_class_product_empty.html)

### 3.470 `thm_class_product_proper` — The product of a proper class and a nonempty class is proper (Theorem)

- **Identifier:** `thm_class_product_proper` (entry `3.470`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A proper)⟶((∃(b:Class)(b∈B))⟶(ClassProduct(A,B) proper))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression] proper)⟶((∃([b@Variable]:[Class@Type])([b@Class.Expression]∈[B@Class.Expression]))⟶(ClassProduct([A@Class.Expression],[B@Class.Expression]) proper))))`
- **Proof Term:** `PForaR_prf (...)  (133 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_is_proper_class, def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_class_map, def_big_domain, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product`
- **Pedestal Prf Nodes:** `133 (expanded: 498784833)`
- **Standalone Certificate:** [proofs/thm_class_product_proper.html](../MKTD1A/theorems/thm_class_product_proper.html)

### 3.472 `thm_class_sum_set` — The disjoint sum of two sets is a set (Theorem)

- **Identifier:** `thm_class_sum_set` (entry `3.472`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A set)⟶((B set)⟶(ClassSum(A,B) set))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression] set)⟶(([B@Class.Expression] set)⟶(ClassSum([A@Class.Expression],[B@Class.Expression]) set))))`
- **Proof Term:** `PForaR_prf (...)  (2331 pedestal proof nodes)`
- **Axioms Used:** `axm_heredity, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_prop_verum, axm_prop_excluded_middle, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_equal_elements, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_subclass, def_class_sum, def_class_eq, def_is_set, def_binary_union, def_unary_union, def_unordered_pair, def_card_less, def_card_less_eq, def_universal_class, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product`
- **Pedestal Prf Nodes:** `2331 (expanded: 1775028461)`
- **Standalone Certificate:** [proofs/thm_class_sum_set.html](../MKTD1A/theorems/thm_class_sum_set.html)

### 3.473 `thm_class_sum_monotone` — Disjoint sums preserve the order of sizes (Theorem)

- **Identifier:** `thm_class_sum_monotone` (entry `3.473`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)∀(C:Class)∀(D:Class)((A≼C)⟶((B≼D)⟶(ClassSum(A,B)≼ClassSum(C,D)))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([C@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([A@Class.Expression]≼[C@Class.Expression])⟶(([B@Class.Expression]≼[D@Class.Expression])⟶(ClassSum([A@Class.Expression],[B@Class.Expression])≼ClassSum([C@Class.Expression],[D@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (58872 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product`
- **Pedestal Prf Nodes:** `58872 (expanded: 448935917)`
- **Standalone Certificate:** [proofs/thm_class_sum_monotone.html](../MKTD1A/theorems/thm_class_sum_monotone.html)

### 3.474 `thm_class_sum_cardinality_cong` — Addition is well defined on cardinalities (Theorem)

- **Identifier:** `thm_class_sum_cardinality_cong` (entry `3.474`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)∀(C:Class)∀(D:Class)((|A|=|C|)⟶((|B|=|D|)⟶(|ClassSum(A,B)|=|ClassSum(C,D)|))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([C@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])((|[A@Class.Expression]|=|[C@Class.Expression]|)⟶((|[B@Class.Expression]|=|[D@Class.Expression]|)⟶(|ClassSum([A@Class.Expression],[B@Class.Expression])|=|ClassSum([C@Class.Expression],[D@Class.Expression])|))))`
- **Proof Term:** `PForaR_prf (...)  (348 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `348 (expanded: 793693937044)`
- **Standalone Certificate:** [proofs/thm_class_sum_cardinality_cong.html](../MKTD1A/theorems/thm_class_sum_cardinality_cong.html)

### 3.475 `thm_class_sum_commutative` — Addition of cardinalities is commutative (Theorem)

- **Identifier:** `thm_class_sum_commutative` (entry `3.475`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(|ClassSum(A,B)|=|ClassSum(B,A)|))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(|ClassSum([A@Class.Expression],[B@Class.Expression])|=|ClassSum([B@Class.Expression],[A@Class.Expression])|))`
- **Proof Term:** `PForaR_prf (...)  (93 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product`
- **Pedestal Prf Nodes:** `93 (expanded: 1254782793)`
- **Standalone Certificate:** [proofs/thm_class_sum_commutative.html](../MKTD1A/theorems/thm_class_sum_commutative.html)

### 3.476 `thm_class_sum_associative` — Addition of cardinalities is associative (Theorem)

- **Identifier:** `thm_class_sum_associative` (entry `3.476`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)∀(C:Class)(|ClassSum(ClassSum(A,B),C)|=|ClassSum(A,ClassSum(B,C))|))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([C@Variable]:[Class@Type])(|ClassSum(ClassSum([A@Class.Expression],[B@Class.Expression]),[C@Class.Expression])|=|ClassSum([A@Class.Expression],ClassSum([B@Class.Expression],[C@Class.Expression]))|))`
- **Proof Term:** `PForaR_prf (...)  (393 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `393 (expanded: 2993800980741)`
- **Standalone Certificate:** [proofs/thm_class_sum_associative.html](../MKTD1A/theorems/thm_class_sum_associative.html)

### 3.477 `thm_class_sum_empty` — Zero is neutral for addition of cardinalities (Theorem)

- **Identifier:** `thm_class_sum_empty` (entry `3.477`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)(|ClassSum(A,∅)|=|A|))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])(|ClassSum([A@Class.Expression],∅)|=|[A@Class.Expression]|))`
- **Proof Term:** `PForaR_prf (...)  (49233 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product`
- **Pedestal Prf Nodes:** `49233 (expanded: 1054145345)`
- **Standalone Certificate:** [proofs/thm_class_sum_empty.html](../MKTD1A/theorems/thm_class_sum_empty.html)

### 3.478 `thm_exhaustion_by_rank` — Exhaustion by rank: a class ranked by ordinals injects into K if K injects into none of its initial segments (Theorem)

- **Identifier:** `thm_exhaustion_by_rank` (entry `3.478`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(W:Class)∀(R:Class)((K∈ON)⟶((∀(w∈W)(R(w)∈ON))⟶((∀(w∈W)(¬(K≼{v|(v∈W)∧(R(v)⊆R(w))})))⟶(W≼K)))))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([W@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])(([K@Class.Expression]∈ON)⟶((∀(w∈[W@Class.Expression])([R@Class.Expression]([w@Class.Expression])∈ON))⟶((∀(w∈[W@Class.Expression])(¬([K@Class.Expression]≼{[v@Class.Expression]|([v@Class.Expression]∈[W@Class.Expression])∧([R@Class.Expression]([v@Class.Expression])⊆[R@Class.Expression]([w@Class.Expression]))})))⟶([W@Class.Expression]≼[K@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (101136 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `101136 (expanded: 43276315767)`
- **Standalone Certificate:** [proofs/thm_exhaustion_by_rank.html](../MKTD1A/theorems/thm_exhaustion_by_rank.html)

### 3.479 `thm_product_injects_into_ordinal_product` — The product of two ordinals injects into their ordinal product (Theorem)

- **Identifier:** `thm_product_injects_into_ordinal_product` (entry `3.479`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(ClassProduct(a,b)≼OrdProd(a,b))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(ClassProduct([a@Class.Expression],[b@Class.Expression])≼OrdProd([a@Class.Expression],[b@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (24135 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_ordinal_product, def_ordinal_iteration_solution, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_cardinality, def_unary_intersection, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_class_product`
- **Pedestal Prf Nodes:** `24135 (expanded: 30120641224860)`
- **Standalone Certificate:** [proofs/thm_product_injects_into_ordinal_product.html](../MKTD1A/theorems/thm_product_injects_into_ordinal_product.html)

### 3.480 `thm_omega_closed_under_sum` — The ordinal sum of two natural numbers is a natural number (Theorem)

- **Identifier:** `thm_omega_closed_under_sum` (entry `3.480`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(m:Class)∀(n:Class)(((m∈ω)∧(n∈ω))⟶(OrdSum(m,n)∈ω)))`
- **Schema of Types (Unicode):** `(∀([m@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])((([m@Class.Expression]∈ω)∧([n@Class.Expression]∈ω))⟶(OrdSum([m@Class.Expression],[n@Class.Expression])∈ω)))`
- **Proof Term:** `PForaR_prf (...)  (1786 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_omega, def_successor, def_subclass, def_class_eq, def_inductive_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `1786 (expanded: 9775868457481)`
- **Standalone Certificate:** [proofs/thm_omega_closed_under_sum.html](../MKTD1A/theorems/thm_omega_closed_under_sum.html)

### 3.481 `thm_omega_closed_under_product` — The ordinal product of two natural numbers is a natural number (Theorem)

- **Identifier:** `thm_omega_closed_under_product` (entry `3.481`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(m:Class)∀(n:Class)(((m∈ω)∧(n∈ω))⟶(OrdProd(m,n)∈ω)))`
- **Schema of Types (Unicode):** `(∀([m@Variable]:[Class@Type])∀([n@Variable]:[Class@Type])((([m@Class.Expression]∈ω)∧([n@Class.Expression]∈ω))⟶(OrdProd([m@Class.Expression],[n@Class.Expression])∈ω)))`
- **Proof Term:** `PForaR_prf (...)  (1807 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_omega, def_successor, def_subclass, def_class_eq, def_inductive_class, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `1807 (expanded: 39367439090204)`
- **Standalone Certificate:** [proofs/thm_omega_closed_under_product.html](../MKTD1A/theorems/thm_omega_closed_under_product.html)

### 3.482 `thm_infinite_ordinal_square` — An infinite ordinal has as many pairs as elements (Theorem)

- **Identifier:** `thm_infinite_ordinal_square` (entry `3.482`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈ON)((ω⊆a)⟶(ClassProduct(a,a)≼a)))`
- **Schema of Types (Unicode):** `(∀(a∈ON)((ω⊆[a@Class.Expression])⟶(ClassProduct([a@Class.Expression],[a@Class.Expression])≼[a@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (5181 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum`
- **Pedestal Prf Nodes:** `5181 (expanded: 109857099369412)`
- **Standalone Certificate:** [proofs/thm_infinite_ordinal_square.html](../MKTD1A/theorems/thm_infinite_ordinal_square.html)

### 3.483 `thm_infinite_class_square` — An infinite class has the size of its square (Theorem)

- **Identifier:** `thm_infinite_class_square` (entry `3.483`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((ω≼X)⟶(|ClassProduct(X,X)|=|X|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])((ω≼[X@Class.Expression])⟶(|ClassProduct([X@Class.Expression],[X@Class.Expression])|=|[X@Class.Expression]|)))`
- **Proof Term:** `PForaR_prf (...)  (2430 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum`
- **Pedestal Prf Nodes:** `2430 (expanded: 110114098848677)`
- **Standalone Certificate:** [proofs/thm_infinite_class_square.html](../MKTD1A/theorems/thm_infinite_class_square.html)

### 3.484 `thm_infinite_class_product` — An infinite class absorbs a smaller nonempty factor (Theorem)

- **Identifier:** `thm_infinite_class_product` (entry `3.484`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((ω≼X)⟶((Y≼X)⟶((∃(y:Class)(y∈Y))⟶(|ClassProduct(X,Y)|=|X|)))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((ω≼[X@Class.Expression])⟶(([Y@Class.Expression]≼[X@Class.Expression])⟶((∃([y@Variable]:[Class@Type])([y@Class.Expression]∈[Y@Class.Expression]))⟶(|ClassProduct([X@Class.Expression],[Y@Class.Expression])|=|[X@Class.Expression]|)))))`
- **Proof Term:** `PForaR_prf (...)  (301 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum`
- **Pedestal Prf Nodes:** `301 (expanded: 110313705144047)`
- **Standalone Certificate:** [proofs/thm_infinite_class_product.html](../MKTD1A/theorems/thm_infinite_class_product.html)

### 3.485 `thm_infinite_class_sum` — An infinite class absorbs a smaller summand (Theorem)

- **Identifier:** `thm_infinite_class_sum` (entry `3.485`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((ω≼X)⟶((Y≼X)⟶(|ClassSum(X,Y)|=|X|))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((ω≼[X@Class.Expression])⟶(([Y@Class.Expression]≼[X@Class.Expression])⟶(|ClassSum([X@Class.Expression],[Y@Class.Expression])|=|[X@Class.Expression]|))))`
- **Proof Term:** `PForaR_prf (...)  (59462 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product, def_ordinal_class, def_class_of_ordinals, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal`
- **Pedestal Prf Nodes:** `59462 (expanded: 110314411075509)`
- **Standalone Certificate:** [proofs/thm_infinite_class_sum.html](../MKTD1A/theorems/thm_infinite_class_sum.html)

### 3.486 `thm_infinite_class_union` — An infinite class absorbs the union with a smaller class (Theorem)

- **Identifier:** `thm_infinite_class_union` (entry `3.486`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((ω≼X)⟶((Y≼X)⟶(|(X∪Y)|=|X|))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((ω≼[X@Class.Expression])⟶(([Y@Class.Expression]≼[X@Class.Expression])⟶(|([X@Class.Expression]∪[Y@Class.Expression])|=|[X@Class.Expression]|))))`
- **Proof Term:** `PForaR_prf (...)  (59955 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product, def_ordinal_class, def_class_of_ordinals, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal`
- **Pedestal Prf Nodes:** `59955 (expanded: 110314881282910)`
- **Standalone Certificate:** [proofs/thm_infinite_class_union.html](../MKTD1A/theorems/thm_infinite_class_union.html)

### 3.487 `thm_infinite_union_bound` — A union of at most X classes, each of size at most X, has size at most X, for X infinite (Theorem)

- **Identifier:** `thm_infinite_union_bound` (entry `3.487`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(I:Class)((ω≼X)⟶((I≼X)⟶((∀(x∈I)(x≼X))⟶(⋃I≼X)))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([I@Variable]:[Class@Type])((ω≼[X@Class.Expression])⟶(([I@Class.Expression]≼[X@Class.Expression])⟶((∀(x∈[I@Class.Expression])([x@Class.Expression]≼[X@Class.Expression]))⟶(⋃[I@Class.Expression]≼[X@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (97330 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product, def_set_function, def_card_less, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_of_ordinals, def_ordinal_class, def_recursion_solution, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum`
- **Pedestal Prf Nodes:** `97330 (expanded: 110314521257865)`
- **Standalone Certificate:** [proofs/thm_infinite_union_bound.html](../MKTD1A/theorems/thm_infinite_union_bound.html)

### 3.488 `thm_countable_union` — A countable union of countable sets is countable (Theorem)

- **Identifier:** `thm_countable_union` (entry `3.488`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(I:Class)((I≼ω)⟶((∀(x∈I)(x≼ω))⟶(⋃I≼ω))))`
- **Schema of Types (Unicode):** `(∀([I@Variable]:[Class@Type])(([I@Class.Expression]≼ω)⟶((∀(x∈[I@Class.Expression])([x@Class.Expression]≼ω))⟶(⋃[I@Class.Expression]≼ω))))`
- **Proof Term:** `PForaR_prf (...)  (97 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product, def_set_function, def_card_less, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_of_ordinals, def_ordinal_class, def_recursion_solution, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum`
- **Pedestal Prf Nodes:** `97 (expanded: 110314641586732)`
- **Standalone Certificate:** [proofs/thm_countable_union.html](../MKTD1A/theorems/thm_countable_union.html)

### 3.489 `thm_successor_cardinal_regular` — The successor of an infinite cardinal is regular (Theorem)

- **Identifier:** `thm_successor_cardinal_regular` (entry `3.489`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(B:Class)((ω≼X)⟶((B⊆SuccCard(X))⟶((B≺SuccCard(X))⟶(⋃B∈SuccCard(X))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((ω≼[X@Class.Expression])⟶(([B@Class.Expression]⊆SuccCard([X@Class.Expression]))⟶(([B@Class.Expression]≺SuccCard([X@Class.Expression]))⟶(⋃[B@Class.Expression]∈SuccCard([X@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (2373 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_tarski_universes, axm_heredity, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_exponent, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_successor_cardinal, def_class_eq, def_subclass, def_class_of_ordinals, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_binary_intersection, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_product, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum, def_powerful_class`
- **Pedestal Prf Nodes:** `2373 (expanded: 110775830568402)`
- **Standalone Certificate:** [proofs/thm_successor_cardinal_regular.html](../MKTD1A/theorems/thm_successor_cardinal_regular.html)

### 3.490 `thm_functions_agreeing_sub` — Class functions that agree on their domain: one inclusion (Theorem)

- **Identifier:** `thm_functions_agreeing_sub` (entry `3.490`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(f:Class)∀(g:Class)((((f class-function)∧(g class-function))∧((Dom(f)=X)∧(Dom(g)=X)))⟶((∀(x∈X)(f(x)=g(x)))⟶(f⊆g))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])(((([f@Class.Expression] class-function)∧([g@Class.Expression] class-function))∧((Dom([f@Class.Expression])=[X@Class.Expression])∧(Dom([g@Class.Expression])=[X@Class.Expression])))⟶((∀(x∈[X@Class.Expression])([f@Class.Expression]([x@Class.Expression])=[g@Class.Expression]([x@Class.Expression])))⟶([f@Class.Expression]⊆[g@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (5953 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_omega_is_set, axm_heredity, axm_pair_set`
- **Definitions Used:** `def_subclass, def_pure_graph, def_family, def_class_function, def_graph_agreement, def_exists_unique, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one`
- **Pedestal Prf Nodes:** `5953 (expanded: 54365612)`
- **Standalone Certificate:** [proofs/thm_functions_agreeing_sub.html](../MKTD1A/theorems/thm_functions_agreeing_sub.html)

### 3.491 `thm_functions_extensional` — Functions from X to A with the same values are equal (Theorem)

- **Identifier:** `thm_functions_extensional` (entry `3.491`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(f:Class)∀(g:Class)(((f∈Functions(X,A))∧(g∈Functions(X,A)))⟶((∀(x∈X)(f(x)=g(x)))⟶(f=g))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])((([f@Class.Expression]∈Functions([X@Class.Expression],[A@Class.Expression]))∧([g@Class.Expression]∈Functions([X@Class.Expression],[A@Class.Expression])))⟶((∀(x∈[X@Class.Expression])([f@Class.Expression]([x@Class.Expression])=[g@Class.Expression]([x@Class.Expression])))⟶([f@Class.Expression]=[g@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (3315 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_omega_is_set, axm_heredity, axm_pair_set`
- **Definitions Used:** `def_class_eq, def_subclass, def_pure_graph, def_family, def_class_function, def_graph_agreement, def_exists_unique, def_has_concentrated_values, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_set_function, def_functions_class`
- **Pedestal Prf Nodes:** `3315 (expanded: 108736249)`
- **Standalone Certificate:** [proofs/thm_functions_extensional.html](../MKTD1A/theorems/thm_functions_extensional.html)

### 3.492 `thm_power_class_injects_into_functions` — There are at least as many functions from X to A as subsets of X (Theorem)

- **Identifier:** `thm_power_class_injects_into_functions` (entry `3.492`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(p:Class)∀(q:Class)((X set)⟶((((p∈A)∧(q∈A))∧¬(p=q))⟶(𝒫(X)≼Functions(X,A)))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(((([p@Class.Expression]∈[A@Class.Expression])∧([q@Class.Expression]∈[A@Class.Expression]))∧¬([p@Class.Expression]=[q@Class.Expression]))⟶(𝒫([X@Class.Expression])≼Functions([X@Class.Expression],[A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (348907 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_functions_class, def_set_function, def_card_less, def_cardinality, def_binary_intersection, def_unary_intersection, def_maps_into`
- **Pedestal Prf Nodes:** `348907 (expanded: 2780608593)`
- **Standalone Certificate:** [proofs/thm_power_class_injects_into_functions.html](../MKTD1A/theorems/thm_power_class_injects_into_functions.html)

### 3.493 `thm_functions_inject_into_power_of_square` — A function into A as a subset of the square (Theorem)

- **Identifier:** `thm_functions_inject_into_power_of_square` (entry `3.493`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)((X set)⟶((A≼𝒫(X))⟶(Functions(X,A)≼𝒫(ClassProduct(X,X))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(([A@Class.Expression]≼𝒫([X@Class.Expression]))⟶(Functions([X@Class.Expression],[A@Class.Expression])≼𝒫(ClassProduct([X@Class.Expression],[X@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (31716 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_card_less, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_product, def_graph_agreement, def_set_function, def_functions_class, def_maps_into`
- **Pedestal Prf Nodes:** `31716 (expanded: 873966059)`
- **Standalone Certificate:** [proofs/thm_functions_inject_into_power_of_square.html](../MKTD1A/theorems/thm_functions_inject_into_power_of_square.html)

### 3.494 `thm_infinite_functions_cardinality` — The functions from an infinite set X to A are as many as the subsets of X (Theorem)

- **Identifier:** `thm_infinite_functions_cardinality` (entry `3.494`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(p:Class)∀(q:Class)(((ω≼X)∧(X set))⟶((((p∈A)∧(q∈A))∧¬(p=q))⟶((A≼𝒫(X))⟶(|Functions(X,A)|=|𝒫(X)|)))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])(((ω≼[X@Class.Expression])∧([X@Class.Expression] set))⟶(((([p@Class.Expression]∈[A@Class.Expression])∧([q@Class.Expression]∈[A@Class.Expression]))∧¬([p@Class.Expression]=[q@Class.Expression]))⟶(([A@Class.Expression]≼𝒫([X@Class.Expression]))⟶(|Functions([X@Class.Expression],[A@Class.Expression])|=|𝒫([X@Class.Expression])|)))))`
- **Proof Term:** `PForaR_prf (...)  (306 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_card_less, def_class_product, def_graph_agreement, def_set_function, def_functions_class, def_maps_into, def_class_of_ordinals, def_ordinal_class, def_recursion_solution, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum`
- **Pedestal Prf Nodes:** `306 (expanded: 110317269569142)`
- **Standalone Certificate:** [proofs/thm_infinite_functions_cardinality.html](../MKTD1A/theorems/thm_infinite_functions_cardinality.html)

### 3.495 `thm_koenig` — The inequality of Koenig: a sum is smaller than the product of larger factors (Theorem)

- **Identifier:** `thm_koenig` (entry `3.495`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(G:Class)(((Dom(F) set)∧(Dom(G)=Dom(F)))⟶((∀(x∈Dom(F))(F(x)≺G(x)))⟶(Sigma(F)≺Pi(G)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([G@Variable]:[Class@Type])(((Dom([F@Class.Expression]) set)∧(Dom([G@Class.Expression])=Dom([F@Class.Expression])))⟶((∀(x∈Dom([F@Class.Expression]))([F@Class.Expression]([x@Class.Expression])≺[G@Class.Expression]([x@Class.Expression])))⟶(Sigma([F@Class.Expression])≺Pi([G@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (1215718 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_global_choice, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_is_set, def_class_map, def_class_eq, def_subclass, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_dependent_sum, def_dependent_product, def_total_on, def_set_function, def_family_membership, def_family_membership_over, def_binary_intersection, def_cardinality, def_unary_intersection`
- **Pedestal Prf Nodes:** `1215718 (expanded: 12663325821)`
- **Standalone Certificate:** [proofs/thm_koenig.html](../MKTD1A/theorems/thm_koenig.html)

### 3.496 `thm_koenig_cofinality` — The inequality of Koenig for a class covered by smaller classes (Theorem)

- **Identifier:** `thm_koenig_cofinality` (entry `3.496`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(A:Class)(((S set)∧(A⊆⋃S))⟶((∀(x∈S)(x≺A))⟶(A≺Functions(S,A)))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((([S@Class.Expression] set)∧([A@Class.Expression]⊆⋃[S@Class.Expression]))⟶((∀(x∈[S@Class.Expression])([x@Class.Expression]≺[A@Class.Expression]))⟶([A@Class.Expression]≺Functions([S@Class.Expression],[A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (618494 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_is_set, def_unary_union, def_class_eq, def_subclass, def_relational_image, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_set_valued_range, def_functions_class, def_set_function, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_binary_intersection, def_unary_intersection, def_maps_into`
- **Pedestal Prf Nodes:** `618494 (expanded: 4639051950)`
- **Standalone Certificate:** [proofs/thm_koenig_cofinality.html](../MKTD1A/theorems/thm_koenig_cofinality.html)

### 3.497 `thm_functions_monotone_values` — The cardinal power is monotone in the base (Theorem)

- **Identifier:** `thm_functions_monotone_values` (entry `3.497`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(B:Class)((X set)⟶((A≼B)⟶(Functions(X,A)≼Functions(X,B)))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(([A@Class.Expression]≼[B@Class.Expression])⟶(Functions([X@Class.Expression],[A@Class.Expression])≼Functions([X@Class.Expression],[B@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (226490 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_functions_class, def_set_function, def_maps_into, def_card_less, def_cardinality, def_binary_intersection, def_unary_intersection, def_graph_agreement`
- **Pedestal Prf Nodes:** `226490 (expanded: 2659475061)`
- **Standalone Certificate:** [proofs/thm_functions_monotone_values.html](../MKTD1A/theorems/thm_functions_monotone_values.html)

### 3.498 `thm_functions_monotone_domain` — The cardinal power is monotone in the exponent (Theorem)

- **Identifier:** `thm_functions_monotone_domain` (entry `3.498`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)∀(A:Class)((Y set)⟶((X≼Y)⟶((∃(y:Class)(y∈A))⟶(Functions(X,A)≼Functions(Y,A))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(([Y@Class.Expression] set)⟶(([X@Class.Expression]≼[Y@Class.Expression])⟶((∃([y@Variable]:[Class@Type])([y@Class.Expression]∈[A@Class.Expression]))⟶(Functions([X@Class.Expression],[A@Class.Expression])≼Functions([Y@Class.Expression],[A@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (247997 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_functions_class, def_set_function, def_maps_into, def_card_less, def_cardinality, def_binary_intersection, def_unary_intersection, def_graph_agreement`
- **Pedestal Prf Nodes:** `247997 (expanded: 1937658857)`
- **Standalone Certificate:** [proofs/thm_functions_monotone_domain.html](../MKTD1A/theorems/thm_functions_monotone_domain.html)

### 3.499 `thm_functions_size_cong` — The size of the class of functions depends only on the sizes of the two classes (Theorem)

- **Identifier:** `thm_functions_size_cong` (entry `3.499`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)∀(A:Class)∀(B:Class)(((X set)∧(Y set))⟶(((|X|=|Y|)∧(|A|=|B|))⟶((∃(y:Class)(y∈A))⟶(|Functions(X,A)|=|Functions(Y,B)|)))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((([X@Class.Expression] set)∧([Y@Class.Expression] set))⟶(((|[X@Class.Expression]|=|[Y@Class.Expression]|)∧(|[A@Class.Expression]|=|[B@Class.Expression]|))⟶((∃([y@Variable]:[Class@Type])([y@Class.Expression]∈[A@Class.Expression]))⟶(|Functions([X@Class.Expression],[A@Class.Expression])|=|Functions([Y@Class.Expression],[B@Class.Expression])|)))))`
- **Proof Term:** `PForaR_prf (...)  (1421 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_functions_class, def_set_function, def_maps_into, def_card_less, def_graph_agreement, def_class_of_ordinals, def_ordinal_class, def_recursion_solution, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `1421 (expanded: 1000726513540)`
- **Standalone Certificate:** [proofs/thm_functions_size_cong.html](../MKTD1A/theorems/thm_functions_size_cong.html)

### 3.500 `thm_functions_into_product` — The power of a product is the product of the powers (Theorem)

- **Identifier:** `thm_functions_into_product` (entry `3.500`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(A:Class)∀(B:Class)((X set)⟶(|Functions(X,ClassProduct(A,B))|=|ClassProduct(Functions(X,A),Functions(X,B))|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(|Functions([X@Class.Expression],ClassProduct([A@Class.Expression],[B@Class.Expression]))|=|ClassProduct(Functions([X@Class.Expression],[A@Class.Expression]),Functions([X@Class.Expression],[B@Class.Expression]))|)))`
- **Proof Term:** `PForaR_prf (...)  (733683 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product, def_functions_class, def_set_function, def_maps_into, def_card_less, def_graph_agreement`
- **Pedestal Prf Nodes:** `733683 (expanded: 8341748115)`
- **Standalone Certificate:** [proofs/thm_functions_into_product.html](../MKTD1A/theorems/thm_functions_into_product.html)

### 3.501 `thm_functions_on_product` — The power of a power: a function of two arguments is a function to functions (Theorem)

- **Identifier:** `thm_functions_on_product` (entry `3.501`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)∀(A:Class)(((X set)∧(Y set))⟶(|Functions(ClassProduct(X,Y),A)|=|Functions(Y,Functions(X,A))|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((([X@Class.Expression] set)∧([Y@Class.Expression] set))⟶(|Functions(ClassProduct([X@Class.Expression],[Y@Class.Expression]),[A@Class.Expression])|=|Functions([Y@Class.Expression],Functions([X@Class.Expression],[A@Class.Expression]))|)))`
- **Proof Term:** `PForaR_prf (...)  (1963914 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_functions_class, def_set_function, def_maps_into, def_class_product, def_card_less, def_graph_agreement`
- **Pedestal Prf Nodes:** `1963914 (expanded: 22731289538)`
- **Standalone Certificate:** [proofs/thm_functions_on_product.html](../MKTD1A/theorems/thm_functions_on_product.html)

### 3.502 `thm_functions_on_sum` — The power with a sum as exponent is the product of the powers (Theorem)

- **Identifier:** `thm_functions_on_sum` (entry `3.502`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)∀(A:Class)(((X set)∧(Y set))⟶(|Functions(ClassSum(X,Y),A)|=|ClassProduct(Functions(X,A),Functions(Y,A))|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((([X@Class.Expression] set)∧([Y@Class.Expression] set))⟶(|Functions(ClassSum([X@Class.Expression],[Y@Class.Expression]),[A@Class.Expression])|=|ClassProduct(Functions([X@Class.Expression],[A@Class.Expression]),Functions([Y@Class.Expression],[A@Class.Expression]))|)))`
- **Proof Term:** `PForaR_prf (...)  (909050 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product, def_functions_class, def_set_function, def_maps_into, def_class_sum, def_card_less, def_graph_agreement`
- **Pedestal Prf Nodes:** `909050 (expanded: 27072483888)`
- **Standalone Certificate:** [proofs/thm_functions_on_sum.html](../MKTD1A/theorems/thm_functions_on_sum.html)

### 3.503 `thm_two_valued_functions` — The functions from X to a class of two sets are as many as the subsets of X (Theorem)

- **Identifier:** `thm_two_valued_functions` (entry `3.503`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(p:Class)∀(q:Class)((X set)⟶((((p set)∧(q set))∧¬(p=q))⟶(|Functions(X,{p,q})|=|𝒫(X)|))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])(([X@Class.Expression] set)⟶(((([p@Class.Expression] set)∧([q@Class.Expression] set))∧¬([p@Class.Expression]=[q@Class.Expression]))⟶(|Functions([X@Class.Expression],{[p@Class.Expression],[q@Class.Expression]})|=|𝒫([X@Class.Expression])|))))`
- **Proof Term:** `PForaR_prf (...)  (22607 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_graph_agreement, def_set_function, def_functions_class, def_maps_into, def_card_less`
- **Pedestal Prf Nodes:** `22607 (expanded: 3680623781)`
- **Standalone Certificate:** [proofs/thm_two_valued_functions.html](../MKTD1A/theorems/thm_two_valued_functions.html)

### 3.504 `thm_cardinal_induction_by_cases` — Induction on cardinals: zero, successor, limit (Theorem)

- **Identifier:** `thm_cardinal_induction_by_cases` (entry `3.504`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∅∈P)⟶((∀(k∈ON)(isCard(k)⟶((k∈P)⟶(SuccCard(k)∈P))))⟶((∀(k∈ON)(isLimitCard(k)⟶((∀(m∈k)(isCard(m)⟶(m∈P)))⟶(k∈P))))⟶∀(k∈ON)(isCard(k)⟶(k∈P))))))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∅∈[P@Class.Expression])⟶((∀(k∈ON)(isCard([k@Class.Expression])⟶(([k@Class.Expression]∈[P@Class.Expression])⟶(SuccCard([k@Class.Expression])∈[P@Class.Expression]))))⟶((∀(k∈ON)(isLimitCard([k@Class.Expression])⟶((∀(m∈[k@Class.Expression])(isCard([m@Class.Expression])⟶([m@Class.Expression]∈[P@Class.Expression])))⟶([k@Class.Expression]∈[P@Class.Expression]))))⟶∀(k∈ON)(isCard([k@Class.Expression])⟶([k@Class.Expression]∈[P@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (976 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_successor_cardinal, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_limit_cardinal`
- **Pedestal Prf Nodes:** `976 (expanded: 120337608)`
- **Standalone Certificate:** [proofs/thm_cardinal_induction_by_cases.html](../MKTD1A/theorems/thm_cardinal_induction_by_cases.html)

### 3.505 `thm_in_own_successor_cardinal` — An ordinal is a member of its successor cardinal (Theorem)

- **Identifier:** `thm_in_own_successor_cardinal` (entry `3.505`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X∈ON)(X∈SuccCard(X)))`
- **Schema of Types (Unicode):** `(∀(X∈ON)([X@Class.Expression]∈SuccCard([X@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (450 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_is_set, def_successor_cardinal, def_class_eq, def_subclass, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `450 (expanded: 120329435)`
- **Standalone Certificate:** [proofs/thm_in_own_successor_cardinal.html](../MKTD1A/theorems/thm_in_own_successor_cardinal.html)

### 3.506 `thm_limit_cardinal_closed` — A limit cardinal is closed under the successor cardinal (Theorem)

- **Identifier:** `thm_limit_cardinal_closed` (entry `3.506`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(k∈ON)(isLimitCard(k)⟶∀(m:Class)(((m∈k)∧isCard(m))⟶(SuccCard(m)∈k))))`
- **Schema of Types (Unicode):** `(∀(k∈ON)(isLimitCard([k@Class.Expression])⟶∀([m@Variable]:[Class@Type])((([m@Class.Expression]∈[k@Class.Expression])∧isCard([m@Class.Expression]))⟶(SuccCard([m@Class.Expression])∈[k@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (2719 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_size_limitation_intro, axm_size_limitation_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_successor_cardinal, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_powerful_class, def_limit_cardinal, def_is_cardinal, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `2719 (expanded: 1238795039910)`
- **Standalone Certificate:** [proofs/thm_limit_cardinal_closed.html](../MKTD1A/theorems/thm_limit_cardinal_closed.html)

### 3.507 `thm_functions_into_successor_bounded` — Functions into a successor cardinal are bounded (Theorem)

- **Identifier:** `thm_functions_into_successor_bounded` (entry `3.507`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((ω≼X)⟶(((Y set)∧(Y≺SuccCard(X)))⟶(Functions(Y,SuccCard(X))≼ClassProduct(Functions(Y,X),SuccCard(X))))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((ω≼[X@Class.Expression])⟶((([Y@Class.Expression] set)∧([Y@Class.Expression]≺SuccCard([X@Class.Expression])))⟶(Functions([Y@Class.Expression],SuccCard([X@Class.Expression]))≼ClassProduct(Functions([Y@Class.Expression],[X@Class.Expression]),SuccCard([X@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (17690036 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_product, def_functions_class, def_set_function, def_maps_into, def_successor_cardinal, def_ordinal_class, def_class_of_ordinals, def_card_less, def_cardinality, def_binary_intersection, def_unary_intersection, def_recursion_solution, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum, def_powerful_class`
- **Pedestal Prf Nodes:** `17690036 (expanded: 79842741285872425)`
- **Standalone Certificate:** [proofs/thm_functions_into_successor_bounded.html](../MKTD1A/theorems/thm_functions_into_successor_bounded.html)

### 3.508 `thm_hausdorff_formula` — Hausdorff's formula for the power of a successor cardinal (Theorem)

- **Identifier:** `thm_hausdorff_formula` (entry `3.508`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)(((ω≼X)∧(X set))⟶(((ω≼Y)∧(Y set))⟶(|Functions(Y,SuccCard(X))|=|ClassProduct(Functions(Y,X),SuccCard(X))|))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(((ω≼[X@Class.Expression])∧([X@Class.Expression] set))⟶(((ω≼[Y@Class.Expression])∧([Y@Class.Expression] set))⟶(|Functions([Y@Class.Expression],SuccCard([X@Class.Expression]))|=|ClassProduct(Functions([Y@Class.Expression],[X@Class.Expression]),SuccCard([X@Class.Expression]))|))))`
- **Proof Term:** `PForaR_prf (...)  (403463 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_product, def_functions_class, def_maps_into, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum, def_successor_cardinal, def_powerful_class`
- **Pedestal Prf Nodes:** `403463 (expanded: 80064015602758682)`
- **Standalone Certificate:** [proofs/thm_hausdorff_formula.html](../MKTD1A/theorems/thm_hausdorff_formula.html)

### 3.509 `thm_aleph_power` — The infinite powers of the first successor cardinals above omega (Theorem)

- **Identifier:** `thm_aleph_power` (entry `3.509`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(Y:Class)(((F(∅)=ω)∧∀(x∈ω)(F((x∪{x}))=SuccCard(F(x))))⟶(((ω≼Y)∧(Y set))⟶∀(x∈ω)(|Functions(Y,F(x))|=|ClassProduct(𝒫(Y),F(x))|))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((([F@Class.Expression](∅)=ω)∧∀(x∈ω)([F@Class.Expression](([x@Class.Expression]∪{[x@Class.Expression]}))=SuccCard([F@Class.Expression]([x@Class.Expression]))))⟶(((ω≼[Y@Class.Expression])∧([Y@Class.Expression] set))⟶∀(x∈ω)(|Functions([Y@Class.Expression],[F@Class.Expression]([x@Class.Expression]))|=|ClassProduct(𝒫([Y@Class.Expression]),[F@Class.Expression]([x@Class.Expression]))|))))`
- **Proof Term:** `PForaR_prf (...)  (50744 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_omega, def_successor, def_subclass, def_class_eq, def_inductive_class, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_set1, def_set0, def_empty_set, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_product, def_functions_class, def_maps_into, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_is_cardinal, def_class_sum, def_successor_cardinal, def_powerful_class`
- **Pedestal Prf Nodes:** `50744 (expanded: 160571345564158916)`
- **Standalone Certificate:** [proofs/thm_aleph_power.html](../MKTD1A/theorems/thm_aleph_power.html)

### 3.511 `thm_aleph_sequence_exists` — The sequence of the alephs exists (Theorem)

- **Identifier:** `thm_aleph_sequence_exists` (entry `3.511`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∃(F:Class)isAlephSequence(F))`
- **Schema of Types (Unicode):** `(∃([F@Variable]:[Class@Type])isAlephSequence([F@Class.Expression]))`
- **Proof Term:** `PExisR_prf (...)  (34850 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_aleph_sequence, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_successor_cardinal, def_powerful_class`
- **Pedestal Prf Nodes:** `34850 (expanded: 776468525453)`
- **Standalone Certificate:** [proofs/thm_aleph_sequence_exists.html](../MKTD1A/theorems/thm_aleph_sequence_exists.html)

### 3.512 `thm_aleph_is_cardinal` — Every aleph is a cardinal that includes omega (Theorem)

- **Identifier:** `thm_aleph_is_cardinal` (entry `3.512`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(b:Class)(isAlephSequence(F)⟶((b∈ON)⟶(((F(b)∈ON)∧isCard(F(b)))∧(ω⊆F(b))))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])(isAlephSequence([F@Class.Expression])⟶(([b@Class.Expression]∈ON)⟶((([F@Class.Expression]([b@Class.Expression])∈ON)∧isCard([F@Class.Expression]([b@Class.Expression])))∧(ω⊆[F@Class.Expression]([b@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (2457 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_heredity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_aleph_sequence, def_binary_union, def_unary_union, def_successor_cardinal, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_powerful_class, def_is_cardinal, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection`
- **Pedestal Prf Nodes:** `2457 (expanded: 1021157733914)`
- **Standalone Certificate:** [proofs/thm_aleph_is_cardinal.html](../MKTD1A/theorems/thm_aleph_is_cardinal.html)

### 3.513 `thm_aleph_strictly_increasing` — The sequence of the alephs is strictly increasing (Theorem)

- **Identifier:** `thm_aleph_strictly_increasing` (entry `3.513`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(b:Class)∀(c:Class)(isAlephSequence(F)⟶((b∈ON)⟶((c∈b)⟶(F(c)∈F(b))))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(isAlephSequence([F@Class.Expression])⟶(([b@Class.Expression]∈ON)⟶(([c@Class.Expression]∈[b@Class.Expression])⟶([F@Class.Expression]([c@Class.Expression])∈[F@Class.Expression]([b@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (179 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_aleph_sequence, def_is_set, def_successor_cardinal, def_class_eq, def_subclass, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_cardinality, def_unary_intersection, def_card_less, def_powerful_class`
- **Pedestal Prf Nodes:** `179 (expanded: 20715494132)`
- **Standalone Certificate:** [proofs/thm_aleph_strictly_increasing.html](../MKTD1A/theorems/thm_aleph_strictly_increasing.html)

### 3.514 `thm_infinite_cardinal_is_aleph` — Every cardinal that includes omega is an aleph (Theorem)

- **Identifier:** `thm_infinite_cardinal_is_aleph` (entry `3.514`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(K:Class)(isAlephSequence(F)⟶((((K∈ON)∧isCard(K))∧(ω⊆K))⟶∃(b∈ON)(K=F(b)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([K@Variable]:[Class@Type])(isAlephSequence([F@Class.Expression])⟶(((([K@Class.Expression]∈ON)∧isCard([K@Class.Expression]))∧(ω⊆[K@Class.Expression]))⟶∃(b∈ON)([K@Class.Expression]=[F@Class.Expression]([b@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (11087 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_excluded_middle, axm_equal_elements, axm_prop_disj_elim, axm_heredity, axm_size_limitation_intro, axm_size_limitation_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_aleph_sequence, def_binary_union, def_unary_union, def_successor_cardinal, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_powerful_class, def_is_cardinal, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_class_injection`
- **Pedestal Prf Nodes:** `11087 (expanded: 1440218783410)`
- **Standalone Certificate:** [proofs/thm_infinite_cardinal_is_aleph.html](../MKTD1A/theorems/thm_infinite_cardinal_is_aleph.html)

### 3.515 `thm_closed_class_is_tight` — A transitive class closed under pairs, powers and indexed unions is tight (Theorem)

- **Identifier:** `thm_closed_class_is_tight` (entry `3.515`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((isTransClass(U)∧(isPairful(U)∧(isPowerful(U)∧isIndexedUnionClosed(U))))⟶isTight(U)))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((isTransClass([U@Class.Expression])∧(isPairful([U@Class.Expression])∧(isPowerful([U@Class.Expression])∧isIndexedUnionClosed([U@Class.Expression]))))⟶isTight([U@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (4021 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_tight_class, def_card_less, def_card_less_eq, def_is_set, def_at_most_one, def_injective, def_subclass, def_class_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_powerful_class, def_indexed_union_closed, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_cardinality, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws, def_maps_into`
- **Pedestal Prf Nodes:** `4021 (expanded: 23974049647869)`
- **Standalone Certificate:** [proofs/thm_closed_class_is_tight.html](../MKTD1A/theorems/thm_closed_class_is_tight.html)

### 3.516 `thm_class_universe_iff_grothendieck` — The class-universes are the Grothendieck universes that contain omega (Theorem)

- **Identifier:** `thm_class_universe_iff_grothendieck` (entry `3.516`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟷((ω∈U)∧(isTransClass(U)∧(isPairful(U)∧(isPowerful(U)∧isIndexedUnionClosed(U)))))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟷((ω∈[U@Class.Expression])∧(isTransClass([U@Class.Expression])∧(isPairful([U@Class.Expression])∧(isPowerful([U@Class.Expression])∧isIndexedUnionClosed([U@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (932 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_hereditary_class, def_is_set, def_power_class, def_class_eq, def_subclass, def_transitive_class, def_powerful_class, def_tight_class, def_card_less, def_card_less_eq, def_at_most_one, def_injective, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_indexed_union_closed, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_cardinality, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws, def_maps_into, def_kuratowski_pair`
- **Pedestal Prf Nodes:** `932 (expanded: 23976049877845)`
- **Standalone Certificate:** [proofs/thm_class_universe_iff_grothendieck.html](../MKTD1A/theorems/thm_class_universe_iff_grothendieck.html)

### 3.517 `thm_class_universe_cardinality` — The cardinality of a universe is its class of ordinals (Theorem)

- **Identifier:** `thm_class_universe_cardinality` (entry `3.517`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶(|U|=(U∩ON))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶(|[U@Class.Expression]|=([U@Class.Expression]∩ON))))`
- **Proof Term:** `PForaR_prf (...)  (9989 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_powerful_class, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws, def_indexed_union_closed, def_maps_into, def_hereditary_class, def_tight_class, def_kuratowski_pair`
- **Pedestal Prf Nodes:** `9989 (expanded: 108440908306842)`
- **Standalone Certificate:** [proofs/thm_class_universe_cardinality.html](../MKTD1A/theorems/thm_class_universe_cardinality.html)

### 3.518 `thm_class_universe_strong_limit` — The cardinality of a universe is a strong limit (Theorem)

- **Identifier:** `thm_class_universe_strong_limit` (entry `3.518`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶∀(x∈U)(|𝒫(x)|∈|U|)))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶∀(x∈[U@Class.Expression])(|𝒫([x@Class.Expression])|∈|[U@Class.Expression]|)))`
- **Proof Term:** `PForaR_prf (...)  (407 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_verum, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_card_less, def_is_set, def_universal_class, def_class_eq, def_subclass, def_power_class, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_cardinality, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_tight_class, def_powerful_class`
- **Pedestal Prf Nodes:** `407 (expanded: 400357607324)`
- **Standalone Certificate:** [proofs/thm_class_universe_strong_limit.html](../MKTD1A/theorems/thm_class_universe_strong_limit.html)

### 3.519 `thm_class_universe_regular` — The cardinality of a universe is regular (Theorem)

- **Identifier:** `thm_class_universe_regular` (entry `3.519`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶∀(B:Class)((B⊆|U|)⟶((B≺|U|)⟶(⋃B∈|U|)))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶∀([B@Variable]:[Class@Type])(([B@Class.Expression]⊆|[U@Class.Expression]|)⟶(([B@Class.Expression]≺|[U@Class.Expression]|)⟶(⋃[B@Class.Expression]∈|[U@Class.Expression]|)))))`
- **Proof Term:** `PForaR_prf (...)  (3867 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_powerful_class, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws, def_indexed_union_closed, def_maps_into, def_hereditary_class, def_tight_class, def_kuratowski_pair, def_identity_class_function`
- **Pedestal Prf Nodes:** `3867 (expanded: 638236885201221)`
- **Standalone Certificate:** [proofs/thm_class_universe_regular.html](../MKTD1A/theorems/thm_class_universe_regular.html)

### 3.520 `thm_inaccessible_above_ordinal` — Every ordinal lies below the cardinality of a universe (Theorem)

- **Identifier:** `thm_inaccessible_above_ordinal` (entry `3.520`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈ON)(∃(U:Class)((U universe)∧(a∈|U|))))`
- **Schema of Types (Unicode):** `(∀(a∈ON)(∃([U@Variable]:[Class@Type])(([U@Class.Expression] universe)∧([a@Class.Expression]∈|[U@Class.Expression]|))))`
- **Proof Term:** `PForaR_prf (...)  (788 pedestal proof nodes)`
- **Axioms Used:** `axm_tarski_universes, axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_class_eq, def_subclass, def_cardinality, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_of_ordinals, def_ordinal_class, def_card_less, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_powerful_class, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws, def_indexed_union_closed, def_maps_into, def_hereditary_class, def_tight_class, def_kuratowski_pair`
- **Pedestal Prf Nodes:** `788 (expanded: 108440908308057)`
- **Standalone Certificate:** [proofs/thm_inaccessible_above_ordinal.html](../MKTD1A/theorems/thm_inaccessible_above_ordinal.html)

### 3.522 `thm_inaccessible_stage_is_class_universe` — The stage at a strongly inaccessible cardinal is a universe (Theorem)

- **Identifier:** `thm_inaccessible_stage_is_class_universe` (entry `3.522`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)(isInaccessible(K)⟶(VStageGraph(K) class-universe)))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])(isInaccessible([K@Class.Expression])⟶(VStageGraph([K@Class.Expression]) class-universe)))`
- **Proof Term:** `PForaR_prf (...)  (878640 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_hereditary_class, def_is_set, def_power_class, def_class_eq, def_subclass, def_transitive_class, def_powerful_class, def_tight_class, def_card_less, def_card_less_eq, def_at_most_one, def_injective, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_indexed_union_closed, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_cardinality, def_unary_intersection, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws, def_maps_into, def_kuratowski_pair, def_inaccessible, def_is_cardinal, def_class_product, def_class_injection, def_ordinal_product, def_ordinal_iteration_solution, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_class_sum`
- **Pedestal Prf Nodes:** `878640 (expanded: 1515043890535364)`
- **Standalone Certificate:** [proofs/thm_inaccessible_stage_is_class_universe.html](../MKTD1A/theorems/thm_inaccessible_stage_is_class_universe.html)

### 3.523 `thm_class_universe_cardinality_inaccessible` — The cardinality of a universe that is a set is strongly inaccessible (Theorem)

- **Identifier:** `thm_class_universe_cardinality_inaccessible` (entry `3.523`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)(((U class-universe)∧(U set))⟶isInaccessible(|U|)))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((([U@Class.Expression] class-universe)∧([U@Class.Expression] set))⟶isInaccessible(|[U@Class.Expression]|)))`
- **Proof Term:** `PForaR_prf (...)  (1671 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_size_limitation_intro, axm_size_limitation_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice`
- **Definitions Used:** `def_inaccessible, def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_transitive_class, def_class_of_ordinals, def_ordinal_class, def_universal_class, def_power_class, def_unary_intersection, def_is_proper_class, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_is_cardinal, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_powerful_class, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws, def_indexed_union_closed, def_maps_into, def_hereditary_class, def_tight_class, def_kuratowski_pair, def_identity_class_function`
- **Pedestal Prf Nodes:** `1671 (expanded: 856215069850521)`
- **Standalone Certificate:** [proofs/thm_class_universe_cardinality_inaccessible.html](../MKTD1A/theorems/thm_class_universe_cardinality_inaccessible.html)

### 3.524 `thm_omega_sub_hf` — Every numeral is hereditarily finite (Theorem)

- **Identifier:** `thm_omega_sub_hf` (entry `3.524`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(ω⊆VStageGraph(ω))`
- **Schema of Types (Unicode):** `(ω⊆VStageGraph(ω))`
- **Proof Term:** `PAlias_prf ("use") (...)  (17 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_heredity, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_von_neumann_stage_laws, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph`
- **Pedestal Prf Nodes:** `17 (expanded: 130364051015)`
- **Standalone Certificate:** [proofs/thm_omega_sub_hf.html](../MKTD1A/theorems/thm_omega_sub_hf.html)

### 3.525 `thm_hf_empty_member` — The empty set is hereditarily finite (Theorem)

- **Identifier:** `thm_hf_empty_member` (entry `3.525`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∅∈VStageGraph(ω))`
- **Schema of Types (Unicode):** `(∅∈VStageGraph(ω))`
- **Proof Term:** `PMP_prf (..., ...)  (63 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_equal_elements, axm_comprehension_intro, axm_comprehension_elim, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_heredity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_inductive_class, def_successor, def_subclass, def_class_eq, def_omega, def_is_set, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_von_neumann_stage_laws, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph`
- **Pedestal Prf Nodes:** `63 (expanded: 130364057920)`
- **Standalone Certificate:** [proofs/thm_hf_empty_member.html](../MKTD1A/theorems/thm_hf_empty_member.html)

### 3.526 `thm_hf_succ_closed` — The hereditarily finite sets are closed under successor (Theorem)

- **Identifier:** `thm_hf_succ_closed` (entry `3.526`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈VStageGraph(ω))(Succ(a)∈VStageGraph(ω)))`
- **Schema of Types (Unicode):** `(∀(a∈VStageGraph(ω))(Succ([a@Class.Expression])∈VStageGraph(ω)))`
- **Proof Term:** `PForaR_prf (...)  (38874 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_excluded_middle, axm_heredity, axm_prop_verum, axm_regularity, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_unary_union, def_class_eq, def_subclass, def_von_neumann_stage_laws, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_universal_class, def_power_class, def_binary_intersection, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph`
- **Pedestal Prf Nodes:** `38874 (expanded: 1565224285647)`
- **Standalone Certificate:** [proofs/thm_hf_succ_closed.html](../MKTD1A/theorems/thm_hf_succ_closed.html)

### 3.527 `thm_hf_pair_closed` — The hereditarily finite sets are closed under ordered pairs (Theorem)

- **Identifier:** `thm_hf_pair_closed` (entry `3.527`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈VStageGraph(ω))∧(b∈VStageGraph(ω)))⟶((a,b)∈VStageGraph(ω))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈VStageGraph(ω))∧([b@Class.Expression]∈VStageGraph(ω)))⟶(([a@Class.Expression],[b@Class.Expression])∈VStageGraph(ω))))`
- **Proof Term:** `PForaR_prf (...)  (328928 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_excluded_middle, axm_heredity, axm_prop_verum, axm_regularity, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_is_set, def_unary_union, def_class_eq, def_subclass, def_von_neumann_stage_laws, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_universal_class, def_power_class, def_binary_intersection, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph`
- **Pedestal Prf Nodes:** `328928 (expanded: 13255976165503)`
- **Standalone Certificate:** [proofs/thm_hf_pair_closed.html](../MKTD1A/theorems/thm_hf_pair_closed.html)

### 3.531 `thm_name_codes_closed` — The codes of names are closed under adding a character (Theorem)

- **Identifier:** `thm_name_codes_closed` (entry `3.531`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isNameClosed(NameCodes)`
- **Schema of Types (Unicode):** `isNameClosed(NameCodes)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (14640 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_name_closed, def_is_set, def_name_codes, def_class_eq, def_subclass, def_inductive_class, def_successor, def_omega, def_one_bit_longer, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Pedestal Prf Nodes:** `14640 (expanded: 25142701)`
- **Standalone Certificate:** [proofs/thm_name_codes_closed.html](../MKTD1A/theorems/thm_name_codes_closed.html)

### 3.532 `thm_name_codes_induction` — Induction on codes of names (Theorem)

- **Identifier:** `thm_name_codes_induction` (entry `3.532`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(N:Class)(isNameClosed(N)⟶(NameCodes⊆N)))`
- **Schema of Types (Unicode):** `(∀([N@Variable]:[Class@Type])(isNameClosed([N@Class.Expression])⟶(NameCodes⊆[N@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (375 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_name_codes, def_class_eq`
- **Pedestal Prf Nodes:** `375 (expanded: 589)`
- **Standalone Certificate:** [proofs/thm_name_codes_induction.html](../MKTD1A/theorems/thm_name_codes_induction.html)

### 3.546 `thm_syntax_codes_closed` — Formation steps on codes of terms and formulas (Theorem)

- **Identifier:** `thm_syntax_codes_closed` (entry `3.546`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `SyntaxClosed(TermCodes,FormulaCodes,ArgumentCodes)`
- **Schema of Types (Unicode):** `SyntaxClosed(TermCodes,FormulaCodes,ArgumentCodes)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (173470 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `173470 (expanded: 69289119)`
- **Standalone Certificate:** [proofs/thm_syntax_codes_closed.html](../MKTD1A/theorems/thm_syntax_codes_closed.html)

### 3.547 `thm_syntax_code_induction` — Induction on codes of terms and formulas (Theorem)

- **Identifier:** `thm_syntax_code_induction` (entry `3.547`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(T:Class)∀(F:Class)∀(L:Class)(SyntaxClosed(T,F,L)⟶(((TermCodes⊆T)∧(FormulaCodes⊆F))∧(ArgumentCodes⊆L))))`
- **Schema of Types (Unicode):** `(∀([T@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([L@Variable]:[Class@Type])(SyntaxClosed([T@Class.Expression],[F@Class.Expression],[L@Class.Expression])⟶(((TermCodes⊆[T@Class.Expression])∧(FormulaCodes⊆[F@Class.Expression]))∧(ArgumentCodes⊆[L@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1153 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_term_codes, def_class_eq, def_formula_codes, def_argument_codes`
- **Pedestal Prf Nodes:** `1153 (expanded: 1795)`
- **Standalone Certificate:** [proofs/thm_syntax_code_induction.html](../MKTD1A/theorems/thm_syntax_code_induction.html)

### 3.548 `thm_syntax_codes_in_hf` — The codes of terms and formulas are hereditarily finite (Theorem)

- **Identifier:** `thm_syntax_codes_in_hf` (entry `3.548`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(((TermCodes⊆VStageGraph(ω))∧(FormulaCodes⊆VStageGraph(ω)))∧(ArgumentCodes⊆VStageGraph(ω)))`
- **Schema of Types (Unicode):** `(((TermCodes⊆VStageGraph(ω))∧(FormulaCodes⊆VStageGraph(ω)))∧(ArgumentCodes⊆VStageGraph(ω)))`
- **Proof Term:** `PAlias_prf ("use") (...)  (137260 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_excluded_middle, axm_heredity, axm_prop_verum, axm_regularity, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_subclass, def_is_set, def_term_codes, def_class_eq, def_formula_codes, def_argument_codes, def_syntax_closed, def_unary_closed, def_unary_union, def_von_neumann_stage_laws, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_universal_class, def_power_class, def_binary_intersection, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_name_codes, def_name_closed, def_one_bit_longer, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_formula_binder_closed, def_variable_codes, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `137260 (expanded: 3358537606077054)`
- **Standalone Certificate:** [proofs/thm_syntax_codes_in_hf.html](../MKTD1A/theorems/thm_syntax_codes_in_hf.html)

### 3.557 `thm_not_free_codes_closed` — Rules for a name that is not free in a code (Theorem)

- **Identifier:** `thm_not_free_codes_closed` (entry `3.557`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)NotFreeClosed(x,NotFreeCodes(x)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])NotFreeClosed([x@Class.Expression],NotFreeCodes([x@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (247265 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_not_free_closed, def_other_name_closed, def_is_set, def_not_free_codes, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_unary_closed, def_binary_intersection, def_binary_closed, def_ternary_closed, def_atom_closed, def_not_free_formula_binder_closed, def_not_free_binder_closed, def_not_free_named_binder_closed, def_not_free_binding_closed, def_not_free_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `247265 (expanded: 84834670)`
- **Standalone Certificate:** [proofs/thm_not_free_codes_closed.html](../MKTD1A/theorems/thm_not_free_codes_closed.html)

### 3.558 `thm_not_free_codes_induction` — Induction on codes in which a name is not free (Theorem)

- **Identifier:** `thm_not_free_codes_induction` (entry `3.558`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(R:Class)(NotFreeClosed(x,R)⟶(NotFreeCodes(x)⊆R)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])(NotFreeClosed([x@Class.Expression],[R@Class.Expression])⟶(NotFreeCodes([x@Class.Expression])⊆[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (392 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_not_free_codes, def_class_eq`
- **Pedestal Prf Nodes:** `392 (expanded: 606)`
- **Standalone Certificate:** [proofs/thm_not_free_codes_induction.html](../MKTD1A/theorems/thm_not_free_codes_induction.html)

### 3.559 `thm_not_free_codes_are_codes` — A code in which a name is not free is a code (Theorem)

- **Identifier:** `thm_not_free_codes_are_codes` (entry `3.559`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(c∈NotFreeCodes(x))((c∈TermCodes)∨((c∈FormulaCodes)∨(c∈ArgumentCodes))))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀(c∈NotFreeCodes([x@Class.Expression]))(([c@Class.Expression]∈TermCodes)∨(([c@Class.Expression]∈FormulaCodes)∨([c@Class.Expression]∈ArgumentCodes))))`
- **Proof Term:** `PForaR_prf (...)  (40329 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_subclass, def_not_free_codes, def_class_eq, def_not_free_closed, def_other_name_closed, def_unary_closed, def_syntax_closed, def_term_codes, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_binary_intersection, def_not_free_formula_binder_closed, def_not_free_binder_closed, def_variable_codes, def_not_free_named_binder_closed, def_not_free_binding_closed, def_not_free_term_binder_closed`
- **Pedestal Prf Nodes:** `40329 (expanded: 4604139492)`
- **Standalone Certificate:** [proofs/thm_not_free_codes_are_codes.html](../MKTD1A/theorems/thm_not_free_codes_are_codes.html)

### 3.578 `thm_substitution_pairs_closed` — Rules for substitution in codes (Theorem)

- **Identifier:** `thm_substitution_pairs_closed` (entry `3.578`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(s:Class)SubstitutionClosed(x,s,SubstitutionPairs(x,s)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])SubstitutionClosed([x@Class.Expression],[s@Class.Expression],SubstitutionPairs([x@Class.Expression],[s@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (417915 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_substitution_closed, def_variable_substitution, def_is_set, def_substitution_pairs, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_set9, def_connective_compatible, def_nullary_compatible, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_unary_compatible, def_tagged_related, def_related_in, def_binary_compatible, def_ternary_compatible, def_symbol_compatible, def_formula_binder_compatible, def_binder_compatible, def_scope_substitution, def_named_binder_compatible, def_binding_compatible, def_term_binder_compatible, def_list_compatible`
- **Pedestal Prf Nodes:** `417915 (expanded: 205434729)`
- **Standalone Certificate:** [proofs/thm_substitution_pairs_closed.html](../MKTD1A/theorems/thm_substitution_pairs_closed.html)

### 3.579 `thm_substitution_pairs_induction` — Induction on substitutions in codes (Theorem)

- **Identifier:** `thm_substitution_pairs_induction` (entry `3.579`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(s:Class)∀(R:Class)(SubstitutionClosed(x,s,R)⟶(SubstitutionPairs(x,s)⊆R)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])(SubstitutionClosed([x@Class.Expression],[s@Class.Expression],[R@Class.Expression])⟶(SubstitutionPairs([x@Class.Expression],[s@Class.Expression])⊆[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (409 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_substitution_pairs, def_class_eq`
- **Pedestal Prf Nodes:** `409 (expanded: 623)`
- **Standalone Certificate:** [proofs/thm_substitution_pairs_induction.html](../MKTD1A/theorems/thm_substitution_pairs_induction.html)

### 3.580 `thm_substitution_pairs_same_sort` — Substitution in codes keeps the sort (Theorem)

- **Identifier:** `thm_substitution_pairs_same_sort` (entry `3.580`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(s:Class)∀(z∈SubstitutionPairs(x,s))(∃(c:Class)∃(d:Class)((z=(c,d))∧(((c∈TermCodes)∧(d∈TermCodes))∨(((c∈FormulaCodes)∧(d∈FormulaCodes))∨((c∈ArgumentCodes)∧(d∈ArgumentCodes)))))))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀(z∈SubstitutionPairs([x@Class.Expression],[s@Class.Expression]))(∃([c@Variable]:[Class@Type])∃([d@Variable]:[Class@Type])(([z@Class.Expression]=([c@Class.Expression],[d@Class.Expression]))∧((([c@Class.Expression]∈TermCodes)∧([d@Class.Expression]∈TermCodes))∨((([c@Class.Expression]∈FormulaCodes)∧([d@Class.Expression]∈FormulaCodes))∨(([c@Class.Expression]∈ArgumentCodes)∧([d@Class.Expression]∈ArgumentCodes)))))))`
- **Proof Term:** `PForaR_prf (...)  (48873 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_is_set, def_subclass, def_substitution_pairs, def_class_eq, def_substitution_closed, def_variable_substitution, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_unary_closed, def_syntax_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_connective_compatible, def_nullary_compatible, def_unary_compatible, def_tagged_related, def_related_in, def_binary_compatible, def_ternary_compatible, def_symbol_compatible, def_formula_binder_compatible, def_binder_compatible, def_variable_codes, def_scope_substitution, def_named_binder_compatible, def_binding_compatible, def_term_binder_compatible, def_list_compatible`
- **Pedestal Prf Nodes:** `48873 (expanded: 9519205958)`
- **Standalone Certificate:** [proofs/thm_substitution_pairs_same_sort.html](../MKTD1A/theorems/thm_substitution_pairs_same_sort.html)

### 3.581 `thm_substitution_not_free` — Substitution for a name that is not free changes nothing (Theorem)

- **Identifier:** `thm_substitution_not_free` (entry `3.581`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(s:Class)∀(c∈NotFreeCodes(x))((c,c)∈SubstitutionPairs(x,s)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀(c∈NotFreeCodes([x@Class.Expression]))(([c@Class.Expression],[c@Class.Expression])∈SubstitutionPairs([x@Class.Expression],[s@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (101964 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle, axm_prop_neg_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_not_free_codes, def_class_eq, def_not_free_closed, def_other_name_closed, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_unary_closed, def_binary_intersection, def_binary_closed, def_ternary_closed, def_atom_closed, def_not_free_formula_binder_closed, def_not_free_binder_closed, def_not_free_named_binder_closed, def_not_free_binding_closed, def_not_free_term_binder_closed, def_list_closed, def_variable_substitution, def_substitution_closed, def_substitution_pairs, def_connective_compatible, def_nullary_compatible, def_unary_compatible, def_tagged_related, def_related_in, def_binary_compatible, def_ternary_compatible, def_symbol_compatible, def_formula_binder_compatible, def_binder_compatible, def_scope_substitution, def_named_binder_compatible, def_binding_compatible, def_term_binder_compatible, def_list_compatible`
- **Pedestal Prf Nodes:** `101964 (expanded: 12378560929)`
- **Standalone Certificate:** [proofs/thm_substitution_not_free.html](../MKTD1A/theorems/thm_substitution_not_free.html)

### 3.584 `thm_context_codes_closed` — The codes of contexts are closed under adding a formula (Theorem)

- **Identifier:** `thm_context_codes_closed` (entry `3.584`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isContextClosed(ContextCodes)`
- **Schema of Types (Unicode):** `isContextClosed(ContextCodes)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (1342 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_context_closed, def_is_set, def_context_codes, def_class_eq, def_subclass, def_inductive_class, def_successor, def_omega, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Pedestal Prf Nodes:** `1342 (expanded: 975296)`
- **Standalone Certificate:** [proofs/thm_context_codes_closed.html](../MKTD1A/theorems/thm_context_codes_closed.html)

### 3.585 `thm_context_codes_induction` — Induction on codes of contexts (Theorem)

- **Identifier:** `thm_context_codes_induction` (entry `3.585`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(R:Class)(isContextClosed(R)⟶(ContextCodes⊆R)))`
- **Schema of Types (Unicode):** `(∀([R@Variable]:[Class@Type])(isContextClosed([R@Class.Expression])⟶(ContextCodes⊆[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (375 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_context_codes, def_class_eq`
- **Pedestal Prf Nodes:** `375 (expanded: 589)`
- **Standalone Certificate:** [proofs/thm_context_codes_induction.html](../MKTD1A/theorems/thm_context_codes_induction.html)

### 3.587 `thm_sequent_codes_in_hf` — The codes of sequents are hereditarily finite (Theorem)

- **Identifier:** `thm_sequent_codes_in_hf` (entry `3.587`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(SequentCodes⊆VStageGraph(ω))`
- **Schema of Types (Unicode):** `(SequentCodes⊆VStageGraph(ω))`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (880 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_excluded_middle, axm_heredity, axm_prop_verum, axm_regularity, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation_intro, axm_size_limitation_elim, axm_global_choice`
- **Definitions Used:** `def_subclass, def_is_set, def_sequent_codes, def_class_eq, def_unary_union, def_von_neumann_stage_laws, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_universal_class, def_power_class, def_binary_intersection, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_card_less, def_card_less_eq, def_class_map, def_big_domain, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality, def_family_equality_over, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_context_codes, def_context_closed, def_term_codes, def_formula_codes, def_argument_codes, def_syntax_closed, def_unary_closed, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_name_codes, def_name_closed, def_one_bit_longer, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_formula_binder_closed, def_variable_codes, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `880 (expanded: 6743717528544955)`
- **Standalone Certificate:** [proofs/thm_sequent_codes_in_hf.html](../MKTD1A/theorems/thm_sequent_codes_in_hf.html)

### 3.590 `thm_context_member_pairs_closed` — Rules for a formula in a context (Theorem)

- **Identifier:** `thm_context_member_pairs_closed` (entry `3.590`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `ContextMemberClosed(ContextMemberPairs)`
- **Schema of Types (Unicode):** `ContextMemberClosed(ContextMemberPairs)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (1703 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_context_member_closed, def_is_set, def_context_member_pairs, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Pedestal Prf Nodes:** `1703 (expanded: 3868221)`
- **Standalone Certificate:** [proofs/thm_context_member_pairs_closed.html](../MKTD1A/theorems/thm_context_member_pairs_closed.html)

### 3.591 `thm_context_member_pairs_induction` — Induction on the place of a formula in a context (Theorem)

- **Identifier:** `thm_context_member_pairs_induction` (entry `3.591`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(R:Class)(ContextMemberClosed(R)⟶(ContextMemberPairs⊆R)))`
- **Schema of Types (Unicode):** `(∀([R@Variable]:[Class@Type])(ContextMemberClosed([R@Class.Expression])⟶(ContextMemberPairs⊆[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (375 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_context_member_pairs, def_class_eq`
- **Pedestal Prf Nodes:** `375 (expanded: 589)`
- **Standalone Certificate:** [proofs/thm_context_member_pairs_induction.html](../MKTD1A/theorems/thm_context_member_pairs_induction.html)

### 3.593 `thm_context_inclusion_reflexive` — A context is included in itself (Theorem)

- **Identifier:** `thm_context_inclusion_reflexive` (entry `3.593`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(g:Class)ContextInclusion(g,g))`
- **Schema of Types (Unicode):** `(∀([g@Variable]:[Class@Type])ContextInclusion([g@Class.Expression],[g@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (47 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward`
- **Definitions Used:** `def_context_inclusion`
- **Pedestal Prf Nodes:** `47`
- **Standalone Certificate:** [proofs/thm_context_inclusion_reflexive.html](../MKTD1A/theorems/thm_context_inclusion_reflexive.html)

### 3.594 `thm_context_inclusion_transitive` — Inclusion of contexts is transitive (Theorem)

- **Identifier:** `thm_context_inclusion_transitive` (entry `3.594`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(g:Class)∀(h:Class)∀(k:Class)((ContextInclusion(g,h)∧ContextInclusion(h,k))⟶ContextInclusion(g,k)))`
- **Schema of Types (Unicode):** `(∀([g@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])∀([k@Variable]:[Class@Type])((ContextInclusion([g@Class.Expression],[h@Class.Expression])∧ContextInclusion([h@Class.Expression],[k@Class.Expression]))⟶ContextInclusion([g@Class.Expression],[k@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (149 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward`
- **Definitions Used:** `def_context_inclusion`
- **Pedestal Prf Nodes:** `149`
- **Standalone Certificate:** [proofs/thm_context_inclusion_transitive.html](../MKTD1A/theorems/thm_context_inclusion_transitive.html)

### 3.595 `thm_context_inclusion_cons` — A context is included in the context with one more formula (Theorem)

- **Identifier:** `thm_context_inclusion_cons` (entry `3.595`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(q:Class)∀(g:Class)(((q∈FormulaCodes)∧(g∈ContextCodes))⟶ContextInclusion(g,(q,g))))`
- **Schema of Types (Unicode):** `(∀([q@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])((([q@Class.Expression]∈FormulaCodes)∧([g@Class.Expression]∈ContextCodes))⟶ContextInclusion([g@Class.Expression],([q@Class.Expression],[g@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (129 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_context_inclusion, def_context_member_closed, def_is_set, def_context_member_pairs, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Pedestal Prf Nodes:** `129 (expanded: 3868349)`
- **Standalone Certificate:** [proofs/thm_context_inclusion_cons.html](../MKTD1A/theorems/thm_context_inclusion_cons.html)

### 3.597 `thm_implication_code_is_formula` — The code of an implication is the code of a formula (Theorem)

- **Identifier:** `thm_implication_code_is_formula` (entry `3.597`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(p:Class)∀(q:Class)(((p∈FormulaCodes)∧(q∈FormulaCodes))⟶(ImplicationCode(p,q)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])((([p@Class.Expression]∈FormulaCodes)∧([q@Class.Expression]∈FormulaCodes))⟶(ImplicationCode([p@Class.Expression],[q@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (432 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_implication_code, def_class_eq, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `432 (expanded: 69289794)`
- **Standalone Certificate:** [proofs/thm_implication_code_is_formula.html](../MKTD1A/theorems/thm_implication_code_is_formula.html)

### 3.603 `thm_derivable_identity` — Identity rule on codes (Theorem)

- **Identifier:** `thm_derivable_identity` (entry `3.603`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(R:Class)∀(g:Class)∀(p:Class)((PropositionalRules(R)∧((g∈ContextCodes)∧(p∈FormulaCodes)))⟶(((p,g),p)∈R)))`
- **Schema of Types (Unicode):** `(∀([R@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((PropositionalRules([R@Class.Expression])∧(([g@Class.Expression]∈ContextCodes)∧([p@Class.Expression]∈FormulaCodes)))⟶((([p@Class.Expression],[g@Class.Expression]),[p@Class.Expression])∈[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (237 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_assumption_rule, def_propositional_rules, def_context_closed, def_is_set, def_context_codes, def_class_eq, def_subclass, def_inductive_class, def_successor, def_omega, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_context_member_closed, def_context_member_pairs`
- **Pedestal Prf Nodes:** `237 (expanded: 4843752)`
- **Standalone Certificate:** [proofs/thm_derivable_identity.html](../MKTD1A/theorems/thm_derivable_identity.html)

### 3.604 `thm_derivable_cut` — Cut rule on codes (Theorem)

- **Identifier:** `thm_derivable_cut` (entry `3.604`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(R:Class)∀(g:Class)∀(p:Class)∀(q:Class)((PropositionalRules(R)∧((g∈ContextCodes)∧((p∈FormulaCodes)∧((q∈FormulaCodes)∧(((g,p)∈R)∧(((p,g),q)∈R))))))⟶((g,q)∈R)))`
- **Schema of Types (Unicode):** `(∀([R@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])((PropositionalRules([R@Class.Expression])∧(([g@Class.Expression]∈ContextCodes)∧(([p@Class.Expression]∈FormulaCodes)∧(([q@Class.Expression]∈FormulaCodes)∧((([g@Class.Expression],[p@Class.Expression])∈[R@Class.Expression])∧((([p@Class.Expression],[g@Class.Expression]),[q@Class.Expression])∈[R@Class.Expression]))))))⟶(([g@Class.Expression],[q@Class.Expression])∈[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (377 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward`
- **Definitions Used:** `def_detachment_rule, def_propositional_rules, def_discharge_rule`
- **Pedestal Prf Nodes:** `377`
- **Standalone Certificate:** [proofs/thm_derivable_cut.html](../MKTD1A/theorems/thm_derivable_cut.html)

### 3.605 `thm_derivable_undischarge` — An implication gives its conclusion from one more assumption, on codes (Theorem)

- **Identifier:** `thm_derivable_undischarge` (entry `3.605`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(R:Class)∀(g:Class)∀(p:Class)∀(q:Class)((PropositionalRules(R)∧((g∈ContextCodes)∧((p∈FormulaCodes)∧((q∈FormulaCodes)∧((g,ImplicationCode(p,q))∈R)))))⟶(((p,g),q)∈R)))`
- **Schema of Types (Unicode):** `(∀([R@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])((PropositionalRules([R@Class.Expression])∧(([g@Class.Expression]∈ContextCodes)∧(([p@Class.Expression]∈FormulaCodes)∧(([q@Class.Expression]∈FormulaCodes)∧(([g@Class.Expression],ImplicationCode([p@Class.Expression],[q@Class.Expression]))∈[R@Class.Expression])))))⟶((([p@Class.Expression],[g@Class.Expression]),[q@Class.Expression])∈[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (596 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_detachment_rule, def_propositional_rules, def_context_closed, def_is_set, def_context_codes, def_class_eq, def_subclass, def_inductive_class, def_successor, def_omega, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_inclusion_rule, def_implication_code, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_context_inclusion, def_context_member_closed, def_context_member_pairs, def_assumption_rule`
- **Pedestal Prf Nodes:** `596 (expanded: 79953078)`
- **Standalone Certificate:** [proofs/thm_derivable_undischarge.html](../MKTD1A/theorems/thm_derivable_undischarge.html)

### 3.607 `thm_universal_code_is_formula` — The code of a universally quantified formula is the code of a formula (Theorem)

- **Identifier:** `thm_universal_code_is_formula` (entry `3.607`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(p:Class)(((x∈NameCodes)∧(p∈FormulaCodes))⟶(UniversalCode(x,p)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧([p@Class.Expression]∈FormulaCodes))⟶(UniversalCode([x@Class.Expression],[p@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (457 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_universal_code, def_class_eq, def_binary_closed, def_formula_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_term_binder_closed, def_list_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `457 (expanded: 70323319)`
- **Standalone Certificate:** [proofs/thm_universal_code_is_formula.html](../MKTD1A/theorems/thm_universal_code_is_formula.html)

### 3.609 `thm_existential_code_is_formula` — The code of an existentially quantified formula is the code of a formula (Theorem)

- **Identifier:** `thm_existential_code_is_formula` (entry `3.609`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(p:Class)(((x∈NameCodes)∧(p∈FormulaCodes))⟶(ExistentialCode(x,p)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧([p@Class.Expression]∈FormulaCodes))⟶(ExistentialCode([x@Class.Expression],[p@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (463 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_existential_code, def_class_eq, def_binary_closed, def_formula_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_term_binder_closed, def_list_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `463 (expanded: 70323325)`
- **Standalone Certificate:** [proofs/thm_existential_code_is_formula.html](../MKTD1A/theorems/thm_existential_code_is_formula.html)

### 3.611 `thm_not_free_in_empty_context` — No name is free in the empty context (Theorem)

- **Identifier:** `thm_not_free_in_empty_context` (entry `3.611`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(y:Class)NotFreeInContext(y,∅))`
- **Schema of Types (Unicode):** `(∀([y@Variable]:[Class@Type])NotFreeInContext([y@Class.Expression],∅))`
- **Proof Term:** `PForaR_prf (...)  (71 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_prop_neg_elim, axm_omega_is_set, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_not_free_in_context, def_is_set, def_subclass, def_context_member_pairs, def_class_eq, def_context_member_closed, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class`
- **Pedestal Prf Nodes:** `71 (expanded: 18510852)`
- **Standalone Certificate:** [proofs/thm_not_free_in_empty_context.html](../MKTD1A/theorems/thm_not_free_in_empty_context.html)

### 3.612 `thm_not_free_in_longer_context` — A name that is not free in a formula and in a context is not free in the context with the formula in front (Theorem)

- **Identifier:** `thm_not_free_in_longer_context` (entry `3.612`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(y:Class)∀(q:Class)∀(g:Class)(((q∈NotFreeCodes(y))∧NotFreeInContext(y,g))⟶NotFreeInContext(y,(q,g))))`
- **Schema of Types (Unicode):** `(∀([y@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])((([q@Class.Expression]∈NotFreeCodes([y@Class.Expression]))∧NotFreeInContext([y@Class.Expression],[g@Class.Expression]))⟶NotFreeInContext([y@Class.Expression],([q@Class.Expression],[g@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (406 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_not_free_in_context, def_is_set, def_subclass, def_context_member_pairs, def_class_eq, def_context_member_closed, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class`
- **Pedestal Prf Nodes:** `406 (expanded: 32262972)`
- **Standalone Certificate:** [proofs/thm_not_free_in_longer_context.html](../MKTD1A/theorems/thm_not_free_in_longer_context.html)

### 3.620 `thm_derivable_instance_left` — Rule for a universal assumption on codes (Theorem)

- **Identifier:** `thm_derivable_instance_left` (entry `3.620`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(R:Class)∀(g:Class)∀(x:Class)∀(s:Class)∀(p:Class)∀(q:Class)∀(r:Class)((PropositionalRules(R)∧(QuantifierRules(R)∧((g∈ContextCodes)∧((r∈FormulaCodes)∧(TermInstance(x,s,p,q)∧(((q,g),r)∈R))))))⟶(((UniversalCode(x,p),g),r)∈R)))`
- **Schema of Types (Unicode):** `(∀([R@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])∀([r@Variable]:[Class@Type])((PropositionalRules([R@Class.Expression])∧(QuantifierRules([R@Class.Expression])∧(([g@Class.Expression]∈ContextCodes)∧(([r@Class.Expression]∈FormulaCodes)∧(TermInstance([x@Class.Expression],[s@Class.Expression],[p@Class.Expression],[q@Class.Expression])∧((([q@Class.Expression],[g@Class.Expression]),[r@Class.Expression])∈[R@Class.Expression]))))))⟶(((UniversalCode([x@Class.Expression],[p@Class.Expression]),[g@Class.Expression]),[r@Class.Expression])∈[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1969 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_equal_elements, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_detachment_rule, def_propositional_rules, def_context_closed, def_is_set, def_context_codes, def_class_eq, def_subclass, def_inductive_class, def_successor, def_omega, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_code, def_binary_closed, def_formula_binder_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_term_binder_closed, def_list_closed, def_variable_codes, def_term_instance, def_inclusion_rule, def_implication_code, def_context_inclusion, def_context_member_closed, def_context_member_pairs, def_discharge_rule, def_instance_rule, def_quantifier_rules, def_assumption_rule`
- **Pedestal Prf Nodes:** `1969 (expanded: 432546336)`
- **Standalone Certificate:** [proofs/thm_derivable_instance_left.html](../MKTD1A/theorems/thm_derivable_instance_left.html)

### 3.622 `thm_negation_code_is_formula` — The code of the negation of a formula is the code of a formula (Theorem)

- **Identifier:** `thm_negation_code_is_formula` (entry `3.622`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(p∈FormulaCodes)(NegationCode(p)∈FormulaCodes))`
- **Schema of Types (Unicode):** `(∀(p∈FormulaCodes)(NegationCode([p@Class.Expression])∈FormulaCodes))`
- **Proof Term:** `PForaR_prf (...)  (398 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_negation_code, def_class_eq, def_unary_closed, def_connective_closed, def_syntax_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `398 (expanded: 69289760)`
- **Standalone Certificate:** [proofs/thm_negation_code_is_formula.html](../MKTD1A/theorems/thm_negation_code_is_formula.html)

### 3.625 `thm_conjunction_code_is_formula` — The code of a conjunction of formulas is the code of a formula (Theorem)

- **Identifier:** `thm_conjunction_code_is_formula` (entry `3.625`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(p:Class)∀(q:Class)(((p∈FormulaCodes)∧(q∈FormulaCodes))⟶(ConjunctionCode(p,q)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])((([p@Class.Expression]∈FormulaCodes)∧([q@Class.Expression]∈FormulaCodes))⟶(ConjunctionCode([p@Class.Expression],[q@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (438 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_conjunction_code, def_class_eq, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `438 (expanded: 69289800)`
- **Standalone Certificate:** [proofs/thm_conjunction_code_is_formula.html](../MKTD1A/theorems/thm_conjunction_code_is_formula.html)

### 3.626 `thm_empty_conjunction_code_is_formula` — EmptyConjunctionCode is the code of a formula (Theorem)

- **Identifier:** `thm_empty_conjunction_code_is_formula` (entry `3.626`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(EmptyConjunctionCode∈FormulaCodes)`
- **Schema of Types (Unicode):** `(EmptyConjunctionCode∈FormulaCodes)`
- **Proof Term:** `PAlias_prf ("rewrite") (...)  (325 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_empty_conjunction_code, def_class_eq, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `325 (expanded: 69289687)`
- **Standalone Certificate:** [proofs/thm_empty_conjunction_code_is_formula.html](../MKTD1A/theorems/thm_empty_conjunction_code_is_formula.html)

### 3.629 `thm_disjunction_code_is_formula` — The code of a disjunction of formulas is the code of a formula (Theorem)

- **Identifier:** `thm_disjunction_code_is_formula` (entry `3.629`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(p:Class)∀(q:Class)(((p∈FormulaCodes)∧(q∈FormulaCodes))⟶(DisjunctionCode(p,q)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])((([p@Class.Expression]∈FormulaCodes)∧([q@Class.Expression]∈FormulaCodes))⟶(DisjunctionCode([p@Class.Expression],[q@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (444 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_disjunction_code, def_class_eq, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `444 (expanded: 69289806)`
- **Standalone Certificate:** [proofs/thm_disjunction_code_is_formula.html](../MKTD1A/theorems/thm_disjunction_code_is_formula.html)

### 3.630 `thm_empty_disjunction_code_is_formula` — EmptyDisjunctionCode is the code of a formula (Theorem)

- **Identifier:** `thm_empty_disjunction_code_is_formula` (entry `3.630`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(EmptyDisjunctionCode∈FormulaCodes)`
- **Schema of Types (Unicode):** `(EmptyDisjunctionCode∈FormulaCodes)`
- **Proof Term:** `PAlias_prf ("rewrite") (...)  (331 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_empty_disjunction_code, def_class_eq, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `331 (expanded: 69289693)`
- **Standalone Certificate:** [proofs/thm_empty_disjunction_code_is_formula.html](../MKTD1A/theorems/thm_empty_disjunction_code_is_formula.html)

### 3.632 `thm_biconditional_code_is_formula` — The code of a biconditional between two formulas is the code of a formula (Theorem)

- **Identifier:** `thm_biconditional_code_is_formula` (entry `3.632`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(p:Class)∀(q:Class)(((p∈FormulaCodes)∧(q∈FormulaCodes))⟶(BiconditionalCode(p,q)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])((([p@Class.Expression]∈FormulaCodes)∧([q@Class.Expression]∈FormulaCodes))⟶(BiconditionalCode([p@Class.Expression],[q@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (450 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_biconditional_code, def_class_eq, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `450 (expanded: 69289812)`
- **Standalone Certificate:** [proofs/thm_biconditional_code_is_formula.html](../MKTD1A/theorems/thm_biconditional_code_is_formula.html)

### 3.634 `thm_falsity_code_is_formula` — FalsityCode is the code of a formula (Theorem)

- **Identifier:** `thm_falsity_code_is_formula` (entry `3.634`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(FalsityCode∈FormulaCodes)`
- **Schema of Types (Unicode):** `(FalsityCode∈FormulaCodes)`
- **Proof Term:** `PAlias_prf ("rewrite") (...)  (313 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_falsity_code, def_class_eq, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `313 (expanded: 69289675)`
- **Standalone Certificate:** [proofs/thm_falsity_code_is_formula.html](../MKTD1A/theorems/thm_falsity_code_is_formula.html)

### 3.636 `thm_truth_code_is_formula` — TruthCode is the code of a formula (Theorem)

- **Identifier:** `thm_truth_code_is_formula` (entry `3.636`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(TruthCode∈FormulaCodes)`
- **Schema of Types (Unicode):** `(TruthCode∈FormulaCodes)`
- **Proof Term:** `PAlias_prf ("rewrite") (...)  (319 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_truth_code, def_class_eq, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `319 (expanded: 69289681)`
- **Standalone Certificate:** [proofs/thm_truth_code_is_formula.html](../MKTD1A/theorems/thm_truth_code_is_formula.html)

### 3.643 `thm_propositional_axiom_is_formula` — The axioms for the connectives are codes of formulas (Theorem)

- **Identifier:** `thm_propositional_axiom_is_formula` (entry `3.643`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(z:Class)(PropositionalAxiom(z)⟶(z∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([z@Variable]:[Class@Type])(PropositionalAxiom([z@Class.Expression])⟶([z@Class.Expression]∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (6756 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_propositional_axiom, def_implication_axiom, def_class_eq, def_implication_code, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_conjunction_axiom, def_conjunction_code, def_empty_conjunction_code, def_disjunction_axiom, def_disjunction_code, def_empty_disjunction_code, def_negation_axiom, def_negation_code, def_falsity_code, def_truth_code, def_biconditional_axiom, def_biconditional_code`
- **Pedestal Prf Nodes:** `6756 (expanded: 3880238892)`
- **Standalone Certificate:** [proofs/thm_propositional_axiom_is_formula.html](../MKTD1A/theorems/thm_propositional_axiom_is_formula.html)

### 3.672 `thm_variable_code_is_term` — The code of a variable is the code of a term (Theorem)

- **Identifier:** `thm_variable_code_is_term` (entry `3.672`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x∈NameCodes)(VariableCode(x)∈TermCodes))`
- **Schema of Types (Unicode):** `(∀(x∈NameCodes)(VariableCode([x@Class.Expression])∈TermCodes))`
- **Proof Term:** `PForaR_prf (...)  (339 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_variable_code, def_class_eq, def_unary_closed, def_syntax_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `339 (expanded: 69289701)`
- **Standalone Certificate:** [proofs/thm_variable_code_is_term.html](../MKTD1A/theorems/thm_variable_code_is_term.html)

### 3.674 `thm_membership_code_is_formula` — The code of a membership between two terms is the code of a formula (Theorem)

- **Identifier:** `thm_membership_code_is_formula` (entry `3.674`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(s:Class)∀(t:Class)(((s∈TermCodes)∧(t∈TermCodes))⟶(MembershipCode(s,t)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([s@Class.Expression]∈TermCodes)∧([t@Class.Expression]∈TermCodes))⟶(MembershipCode([s@Class.Expression],[t@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (439 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_membership_code, def_class_eq, def_binary_closed, def_atom_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `439 (expanded: 69289801)`
- **Standalone Certificate:** [proofs/thm_membership_code_is_formula.html](../MKTD1A/theorems/thm_membership_code_is_formula.html)

### 3.676 `thm_sethood_code_is_formula` — The code of the statement that a term is a set is the code of a formula (Theorem)

- **Identifier:** `thm_sethood_code_is_formula` (entry `3.676`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(s∈TermCodes)(SethoodCode(s)∈FormulaCodes))`
- **Schema of Types (Unicode):** `(∀(s∈TermCodes)(SethoodCode([s@Class.Expression])∈FormulaCodes))`
- **Proof Term:** `PForaR_prf (...)  (680 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_sethood_code, def_class_eq, def_binary_closed, def_atom_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_sethood_name, def_bits_0110, def_bits_10, def_bit_0, def_bit_1, def_bits_01, def_bits_1001, def_one_bit_longer, def_bits_0111, def_bits_11, def_bits_0011, def_bits_00, def_bits_0101, def_bits_0100, def_name_closed, def_name_codes`
- **Pedestal Prf Nodes:** `680 (expanded: 419007880)`
- **Standalone Certificate:** [proofs/thm_sethood_code_is_formula.html](../MKTD1A/theorems/thm_sethood_code_is_formula.html)

### 3.678 `thm_equality_code_is_formula` — The code of an equality between two terms is the code of a formula (Theorem)

- **Identifier:** `thm_equality_code_is_formula` (entry `3.678`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(s:Class)∀(t:Class)(((s∈TermCodes)∧(t∈TermCodes))⟶(EqualityCode(s,t)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([s@Class.Expression]∈TermCodes)∧([t@Class.Expression]∈TermCodes))⟶(EqualityCode([s@Class.Expression],[t@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (857 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_equality_code, def_class_eq, def_binary_closed, def_atom_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_equality_name, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0111, def_bits_11, def_bits_0001, def_name_closed, def_name_codes`
- **Pedestal Prf Nodes:** `857 (expanded: 376691200)`
- **Standalone Certificate:** [proofs/thm_equality_code_is_formula.html](../MKTD1A/theorems/thm_equality_code_is_formula.html)

### 3.680 `thm_comprehension_code_is_term` — The code of a comprehension is the code of a term (Theorem)

- **Identifier:** `thm_comprehension_code_is_term` (entry `3.680`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(p:Class)(((x∈NameCodes)∧(p∈FormulaCodes))⟶(ComprehensionCode(x,p)∈TermCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧([p@Class.Expression]∈FormulaCodes))⟶(ComprehensionCode([x@Class.Expression],[p@Class.Expression])∈TermCodes)))`
- **Proof Term:** `PForaR_prf (...)  (475 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_comprehension_code, def_class_eq, def_binary_closed, def_term_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_list_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `475 (expanded: 70323337)`
- **Standalone Certificate:** [proofs/thm_comprehension_code_is_term.html](../MKTD1A/theorems/thm_comprehension_code_is_term.html)

### 3.682 `thm_epsilon_code_is_term` — The code of a chosen set is the code of a term (Theorem)

- **Identifier:** `thm_epsilon_code_is_term` (entry `3.682`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(p:Class)(((x∈NameCodes)∧(p∈FormulaCodes))⟶(EpsilonCode(x,p)∈TermCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧([p@Class.Expression]∈FormulaCodes))⟶(EpsilonCode([x@Class.Expression],[p@Class.Expression])∈TermCodes)))`
- **Proof Term:** `PForaR_prf (...)  (481 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_epsilon_code, def_class_eq, def_binary_closed, def_term_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_list_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `481 (expanded: 70323343)`
- **Standalone Certificate:** [proofs/thm_epsilon_code_is_term.html](../MKTD1A/theorems/thm_epsilon_code_is_term.html)

### 3.684 `thm_class_epsilon_code_is_term` — The code of a chosen class is the code of a term (Theorem)

- **Identifier:** `thm_class_epsilon_code_is_term` (entry `3.684`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(p:Class)(((x∈NameCodes)∧(p∈FormulaCodes))⟶(ClassEpsilonCode(x,p)∈TermCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧([p@Class.Expression]∈FormulaCodes))⟶(ClassEpsilonCode([x@Class.Expression],[p@Class.Expression])∈TermCodes)))`
- **Proof Term:** `PForaR_prf (...)  (487 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_class_epsilon_code, def_class_eq, def_binary_closed, def_term_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_list_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `487 (expanded: 70323349)`
- **Standalone Certificate:** [proofs/thm_class_epsilon_code_is_term.html](../MKTD1A/theorems/thm_class_epsilon_code_is_term.html)

### 3.686 `thm_formula_substitution_code_is_formula` — The code of an explicit substitution in a formula is the code of a formula (Theorem)

- **Identifier:** `thm_formula_substitution_code_is_formula` (entry `3.686`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(s:Class)∀(p:Class)(((x∈NameCodes)∧((s∈TermCodes)∧(p∈FormulaCodes)))⟶(FormulaSubstitutionCode(x,s,p)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧(([s@Class.Expression]∈TermCodes)∧([p@Class.Expression]∈FormulaCodes)))⟶(FormulaSubstitutionCode([x@Class.Expression],[s@Class.Expression],[p@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (541 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_formula_substitution_code, def_class_eq, def_ternary_closed, def_formula_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_atom_closed, def_argument_codes, def_term_binder_closed, def_list_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `541 (expanded: 70323403)`
- **Standalone Certificate:** [proofs/thm_formula_substitution_code_is_formula.html](../MKTD1A/theorems/thm_formula_substitution_code_is_formula.html)

### 3.688 `thm_term_substitution_code_is_term` — The code of an explicit substitution in a term is the code of a term (Theorem)

- **Identifier:** `thm_term_substitution_code_is_term` (entry `3.688`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(s:Class)∀(t:Class)(((x∈NameCodes)∧((s∈TermCodes)∧(t∈TermCodes)))⟶(TermSubstitutionCode(x,s,t)∈TermCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧(([s@Class.Expression]∈TermCodes)∧([t@Class.Expression]∈TermCodes)))⟶(TermSubstitutionCode([x@Class.Expression],[s@Class.Expression],[t@Class.Expression])∈TermCodes)))`
- **Proof Term:** `PForaR_prf (...)  (553 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_term_substitution_code, def_class_eq, def_ternary_closed, def_term_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_list_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `553 (expanded: 70323415)`
- **Standalone Certificate:** [proofs/thm_term_substitution_code_is_term.html](../MKTD1A/theorems/thm_term_substitution_code_is_term.html)

### 3.690 `thm_formula_let_code_is_formula` — The code of a let in a formula is the code of a formula (Theorem)

- **Identifier:** `thm_formula_let_code_is_formula` (entry `3.690`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(s:Class)∀(p:Class)(((x∈NameCodes)∧((s∈TermCodes)∧(p∈FormulaCodes)))⟶(FormulaLetCode(x,s,p)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧(([s@Class.Expression]∈TermCodes)∧([p@Class.Expression]∈FormulaCodes)))⟶(FormulaLetCode([x@Class.Expression],[s@Class.Expression],[p@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (553 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_formula_let_code, def_class_eq, def_ternary_closed, def_formula_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_atom_closed, def_argument_codes, def_term_binder_closed, def_list_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `553 (expanded: 70323415)`
- **Standalone Certificate:** [proofs/thm_formula_let_code_is_formula.html](../MKTD1A/theorems/thm_formula_let_code_is_formula.html)

### 3.692 `thm_term_let_code_is_term` — The code of a let in a term is the code of a term (Theorem)

- **Identifier:** `thm_term_let_code_is_term` (entry `3.692`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(s:Class)∀(t:Class)(((x∈NameCodes)∧((s∈TermCodes)∧(t∈TermCodes)))⟶(TermLetCode(x,s,t)∈TermCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧(([s@Class.Expression]∈TermCodes)∧([t@Class.Expression]∈TermCodes)))⟶(TermLetCode([x@Class.Expression],[s@Class.Expression],[t@Class.Expression])∈TermCodes)))`
- **Proof Term:** `PForaR_prf (...)  (565 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_term_let_code, def_class_eq, def_ternary_closed, def_term_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_list_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `565 (expanded: 70323427)`
- **Standalone Certificate:** [proofs/thm_term_let_code_is_term.html](../MKTD1A/theorems/thm_term_let_code_is_term.html)

### 3.694 `thm_conditional_code_is_term` — The code of a conditional term is the code of a term (Theorem)

- **Identifier:** `thm_conditional_code_is_term` (entry `3.694`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(p:Class)∀(s:Class)∀(t:Class)(((p∈FormulaCodes)∧((s∈TermCodes)∧(t∈TermCodes)))⟶(ConditionalCode(p,s,t)∈TermCodes)))`
- **Schema of Types (Unicode):** `(∀([p@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([p@Class.Expression]∈FormulaCodes)∧(([s@Class.Expression]∈TermCodes)∧([t@Class.Expression]∈TermCodes)))⟶(ConditionalCode([p@Class.Expression],[s@Class.Expression],[t@Class.Expression])∈TermCodes)))`
- **Proof Term:** `PForaR_prf (...)  (471 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_conditional_code, def_class_eq, def_ternary_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed`
- **Pedestal Prf Nodes:** `471 (expanded: 69289833)`
- **Standalone Certificate:** [proofs/thm_conditional_code_is_term.html](../MKTD1A/theorems/thm_conditional_code_is_term.html)

### 3.696 `thm_at_most_one_code_is_formula` — The code of a statement 'at most one' is the code of a formula (Theorem)

- **Identifier:** `thm_at_most_one_code_is_formula` (entry `3.696`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(p:Class)(((x∈NameCodes)∧(p∈FormulaCodes))⟶(AtMostOneCode(x,p)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧([p@Class.Expression]∈FormulaCodes))⟶(AtMostOneCode([x@Class.Expression],[p@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (506 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_at_most_one_code, def_class_eq, def_ternary_closed, def_formula_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_atom_closed, def_argument_codes, def_term_binder_closed, def_list_closed, def_at_most_one_name, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0001, def_one_bit_longer, def_bits_0111, def_bits_11, def_bits_1101, def_bits_0110, def_bits_10, def_bits_1111, def_bits_0011, def_bits_1110, def_bits_0101, def_name_closed, def_name_codes, def_variable_codes`
- **Pedestal Prf Nodes:** `506 (expanded: 430267062)`
- **Standalone Certificate:** [proofs/thm_at_most_one_code_is_formula.html](../MKTD1A/theorems/thm_at_most_one_code_is_formula.html)

### 3.698 `thm_exists_unique_code_is_formula` — The code of a statement 'exactly one' is the code of a formula (Theorem)

- **Identifier:** `thm_exists_unique_code_is_formula` (entry `3.698`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(p:Class)(((x∈NameCodes)∧(p∈FormulaCodes))⟶(ExistsUniqueCode(x,p)∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧([p@Class.Expression]∈FormulaCodes))⟶(ExistsUniqueCode([x@Class.Expression],[p@Class.Expression])∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (506 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_exists_unique_code, def_class_eq, def_ternary_closed, def_formula_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_atom_closed, def_argument_codes, def_term_binder_closed, def_list_closed, def_exists_unique_name, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0111, def_bits_11, def_bits_1000, def_bits_10, def_bits_0110, def_bits_1001, def_bits_0011, def_bits_1110, def_bits_0001, def_name_closed, def_name_codes, def_variable_codes`
- **Pedestal Prf Nodes:** `506 (expanded: 541861413)`
- **Standalone Certificate:** [proofs/thm_exists_unique_code_is_formula.html](../MKTD1A/theorems/thm_exists_unique_code_is_formula.html)

### 3.700 `thm_description_code_is_term` — The code of a description is the code of a term (Theorem)

- **Identifier:** `thm_description_code_is_term` (entry `3.700`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(p:Class)(((x∈NameCodes)∧(p∈FormulaCodes))⟶(DescriptionCode(x,p)∈TermCodes)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([x@Class.Expression]∈NameCodes)∧([p@Class.Expression]∈FormulaCodes))⟶(DescriptionCode([x@Class.Expression],[p@Class.Expression])∈TermCodes)))`
- **Proof Term:** `PForaR_prf (...)  (518 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_description_code, def_class_eq, def_ternary_closed, def_term_binder_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_binary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_list_closed, def_description_name, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_0101, def_bits_0111, def_bits_11, def_bits_0011, def_bits_0010, def_bits_1001, def_bits_0000, def_bits_1111, def_bits_1110, def_name_closed, def_name_codes, def_variable_codes`
- **Pedestal Prf Nodes:** `518 (expanded: 504651684)`
- **Standalone Certificate:** [proofs/thm_description_code_is_term.html](../MKTD1A/theorems/thm_description_code_is_term.html)

### 3.713 `thm_logical_axiom_is_formula` — The axioms with a letter for a formula or a term are codes of formulas (Theorem)

- **Identifier:** `thm_logical_axiom_is_formula` (entry `3.713`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(z:Class)(LogicalAxiom(z)⟶(z∈FormulaCodes)))`
- **Schema of Types (Unicode):** `(∀([z@Variable]:[Class@Type])(LogicalAxiom([z@Class.Expression])⟶([z@Class.Expression]∈FormulaCodes)))`
- **Proof Term:** `PForaR_prf (...)  (8041 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_logical_axiom, def_propositional_axiom, def_implication_axiom, def_class_eq, def_implication_code, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_is_set, def_term_codes, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_conjunction_axiom, def_conjunction_code, def_empty_conjunction_code, def_disjunction_axiom, def_disjunction_code, def_empty_disjunction_code, def_negation_axiom, def_negation_code, def_falsity_code, def_truth_code, def_biconditional_axiom, def_biconditional_code, def_comprehension_axiom, def_universal_code, def_variable_codes, def_membership_code, def_variable_code, def_comprehension_code, def_sethood_code, def_sethood_name, def_bits_0110, def_bits_10, def_bit_0, def_bit_1, def_bits_01, def_bits_1001, def_one_bit_longer, def_bits_0111, def_bits_11, def_bits_0011, def_bits_00, def_bits_0101, def_bits_0100, def_name_closed, def_name_codes, def_choice_axiom, def_existential_code, def_epsilon_code, def_formula_substitution_code, def_class_epsilon_code, def_formula_substitution_axiom, def_term_substitution_axiom, def_equality_code, def_equality_name, def_bits_0001, def_term_substitution_code, def_formula_let_axiom, def_formula_let_code, def_term_let_axiom, def_term_let_code, def_fresh_for_terms, def_conditional_axiom, def_conditional_code, def_at_most_one_axiom, def_at_most_one_code, def_at_most_one_name, def_bits_1101, def_bits_1111, def_bits_1110, def_exists_unique_axiom, def_exists_unique_code, def_exists_unique_name, def_bits_1000, def_description_axiom, def_description_code, def_description_name, def_bits_0010, def_bits_0000`
- **Pedestal Prf Nodes:** `8041 (expanded: 15926317489)`
- **Standalone Certificate:** [proofs/thm_logical_axiom_is_formula.html](../MKTD1A/theorems/thm_logical_axiom_is_formula.html)

### 3.718 `thm_derivable_sequents_closed` — The derivable sequents are closed under all rules (Theorem)

- **Identifier:** `thm_derivable_sequents_closed` (entry `3.718`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(D:Class)DerivationRules(D,DerivableSequents(D)))`
- **Schema of Types (Unicode):** `(∀([D@Variable]:[Class@Type])DerivationRules([D@Class.Expression],DerivableSequents([D@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (10126 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_derivation_rules, def_axiom_rule, def_is_set, def_derivable_sequents, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_propositional_rules, def_assumption_rule, def_inclusion_rule, def_detachment_rule, def_discharge_rule, def_implication_code, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_quantifier_rules, def_instance_rule, def_term_instance, def_generalization_rule, def_universal_code, def_variable_codes, def_fresh_instance, def_witness_rule, def_existential_code, def_choice_of_name_rule`
- **Pedestal Prf Nodes:** `10126 (expanded: 218648634)`
- **Standalone Certificate:** [proofs/thm_derivable_sequents_closed.html](../MKTD1A/theorems/thm_derivable_sequents_closed.html)

### 3.719 `thm_derivable_sequents_induction` — Induction on derivable sequents (Theorem)

- **Identifier:** `thm_derivable_sequents_induction` (entry `3.719`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(D:Class)∀(R:Class)(DerivationRules(D,R)⟶(DerivableSequents(D)⊆R)))`
- **Schema of Types (Unicode):** `(∀([D@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])(DerivationRules([D@Class.Expression],[R@Class.Expression])⟶(DerivableSequents([D@Class.Expression])⊆[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (392 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_derivable_sequents, def_class_eq`
- **Pedestal Prf Nodes:** `392 (expanded: 606)`
- **Standalone Certificate:** [proofs/thm_derivable_sequents_induction.html](../MKTD1A/theorems/thm_derivable_sequents_induction.html)

### 3.720 `thm_derivable_sequents_monotone` — More axioms derive more sequents (Theorem)

- **Identifier:** `thm_derivable_sequents_monotone` (entry `3.720`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(D:Class)∀(E:Class)((D⊆E)⟶(DerivableSequents(D)⊆DerivableSequents(E))))`
- **Schema of Types (Unicode):** `(∀([D@Variable]:[Class@Type])∀([E@Variable]:[Class@Type])(([D@Class.Expression]⊆[E@Class.Expression])⟶(DerivableSequents([D@Class.Expression])⊆DerivableSequents([E@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (2293 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_subclass, def_is_set, def_derivable_sequents, def_class_eq, def_derivation_rules, def_axiom_rule, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_propositional_rules, def_assumption_rule, def_inclusion_rule, def_detachment_rule, def_discharge_rule, def_implication_code, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_quantifier_rules, def_instance_rule, def_term_instance, def_generalization_rule, def_universal_code, def_variable_codes, def_fresh_instance, def_witness_rule, def_existential_code, def_choice_of_name_rule`
- **Pedestal Prf Nodes:** `2293 (expanded: 1967840595)`
- **Standalone Certificate:** [proofs/thm_derivable_sequents_monotone.html](../MKTD1A/theorems/thm_derivable_sequents_monotone.html)

### 3.721 `thm_provable_axiom` — An axiom is provable, on codes (Theorem)

- **Identifier:** `thm_provable_axiom` (entry `3.721`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(D:Class)∀(p:Class)(((p∈FormulaCodes)∧(LogicalAxiom(p)∨(p∈D)))⟶Provable(D,p)))`
- **Schema of Types (Unicode):** `(∀([D@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])((([p@Class.Expression]∈FormulaCodes)∧(LogicalAxiom([p@Class.Expression])∨([p@Class.Expression]∈[D@Class.Expression])))⟶Provable([D@Class.Expression],[p@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (157 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_provable, def_axiom_rule, def_derivation_rules, def_is_set, def_derivable_sequents, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_propositional_rules, def_assumption_rule, def_inclusion_rule, def_detachment_rule, def_discharge_rule, def_implication_code, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_quantifier_rules, def_instance_rule, def_term_instance, def_generalization_rule, def_universal_code, def_variable_codes, def_fresh_instance, def_witness_rule, def_existential_code, def_choice_of_name_rule, def_context_closed, def_context_codes`
- **Pedestal Prf Nodes:** `157 (expanded: 219624085)`
- **Standalone Certificate:** [proofs/thm_provable_axiom.html](../MKTD1A/theorems/thm_provable_axiom.html)

### 3.722 `thm_provable_detachment` — Provability is closed under modus ponens, on codes (Theorem)

- **Identifier:** `thm_provable_detachment` (entry `3.722`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(D:Class)∀(p:Class)∀(q:Class)(((p∈FormulaCodes)∧((q∈FormulaCodes)∧(Provable(D,ImplicationCode(p,q))∧Provable(D,p))))⟶Provable(D,q)))`
- **Schema of Types (Unicode):** `(∀([D@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])∀([q@Variable]:[Class@Type])((([p@Class.Expression]∈FormulaCodes)∧(([q@Class.Expression]∈FormulaCodes)∧(Provable([D@Class.Expression],ImplicationCode([p@Class.Expression],[q@Class.Expression]))∧Provable([D@Class.Expression],[p@Class.Expression]))))⟶Provable([D@Class.Expression],[q@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (300 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_provable, def_detachment_rule, def_propositional_rules, def_derivation_rules, def_axiom_rule, def_is_set, def_derivable_sequents, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_assumption_rule, def_inclusion_rule, def_discharge_rule, def_implication_code, def_binary_closed, def_connective_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_quantifier_rules, def_instance_rule, def_term_instance, def_generalization_rule, def_universal_code, def_variable_codes, def_fresh_instance, def_witness_rule, def_existential_code, def_choice_of_name_rule, def_context_closed, def_context_codes`
- **Pedestal Prf Nodes:** `300 (expanded: 219624228)`
- **Standalone Certificate:** [proofs/thm_provable_detachment.html](../MKTD1A/theorems/thm_provable_detachment.html)

### 3.733 `thm_code_term_pairs_closed` — Rules for code terms (Theorem)

- **Identifier:** `thm_code_term_pairs_closed` (entry `3.733`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isCodeTermClosed(CodeTermPairs)`
- **Schema of Types (Unicode):** `isCodeTermClosed(CodeTermPairs)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (549672 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_code_term_closed, def_is_set, def_code_term_pairs, def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_empty_set_code, def_binary_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_name_closed, def_name_codes, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pair_code, def_bits_1111`
- **Pedestal Prf Nodes:** `549672 (expanded: 9518559698)`
- **Standalone Certificate:** [proofs/thm_code_term_pairs_closed.html](../MKTD1A/theorems/thm_code_term_pairs_closed.html)

### 3.734 `thm_code_term_pairs_induction` — Induction on code terms (Theorem)

- **Identifier:** `thm_code_term_pairs_induction` (entry `3.734`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(R:Class)(isCodeTermClosed(R)⟶(CodeTermPairs⊆R)))`
- **Schema of Types (Unicode):** `(∀([R@Variable]:[Class@Type])(isCodeTermClosed([R@Class.Expression])⟶(CodeTermPairs⊆[R@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (375 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward`
- **Definitions Used:** `def_subclass, def_is_set, def_code_term_pairs, def_class_eq`
- **Pedestal Prf Nodes:** `375 (expanded: 589)`
- **Standalone Certificate:** [proofs/thm_code_term_pairs_induction.html](../MKTD1A/theorems/thm_code_term_pairs_induction.html)

### 3.735 `thm_code_term_is_term` — A code term is the code of a term (Theorem)

- **Identifier:** `thm_code_term_is_term` (entry `3.735`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(c:Class)∀(t:Class)(((c,t)∈CodeTermPairs)⟶(t∈TermCodes)))`
- **Schema of Types (Unicode):** `(∀([c@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([c@Class.Expression],[t@Class.Expression])∈CodeTermPairs)⟶([t@Class.Expression]∈TermCodes)))`
- **Proof Term:** `PForaR_prf (...)  (920640 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_subclass, def_code_term_pairs, def_class_eq, def_code_term_closed, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_empty_set_code, def_binary_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_name_closed, def_name_codes, def_universal_class, def_pairful_class, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pair_code, def_bits_1111`
- **Pedestal Prf Nodes:** `920640 (expanded: 19413264452)`
- **Standalone Certificate:** [proofs/thm_code_term_is_term.html](../MKTD1A/theorems/thm_code_term_is_term.html)

### 3.736 `thm_code_term_not_free` — No name is free in a code term (Theorem)

- **Identifier:** `thm_code_term_not_free` (entry `3.736`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(c:Class)∀(t:Class)(((c,t)∈CodeTermPairs)⟶(t∈NotFreeCodes(x))))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([c@Class.Expression],[t@Class.Expression])∈CodeTermPairs)⟶([t@Class.Expression]∈NotFreeCodes([x@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1297931 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_subclass, def_code_term_pairs, def_class_eq, def_code_term_closed, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_empty_set_code, def_binary_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_name_closed, def_name_codes, def_universal_class, def_pairful_class, def_not_free_closed, def_other_name_closed, def_not_free_codes, def_binary_intersection, def_not_free_formula_binder_closed, def_not_free_binder_closed, def_not_free_named_binder_closed, def_not_free_binding_closed, def_not_free_term_binder_closed, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pair_code, def_bits_1111`
- **Pedestal Prf Nodes:** `1297931 (expanded: 32345971693)`
- **Standalone Certificate:** [proofs/thm_code_term_not_free.html](../MKTD1A/theorems/thm_code_term_not_free.html)

### 3.737 `thm_code_term_of_pair` — A code term of a pair is made from code terms of its parts (Theorem)

- **Identifier:** `thm_code_term_of_pair` (entry `3.737`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(t:Class)((((a,b),t)∈CodeTermPairs)⟶∃(s:Class)∃(u:Class)((t=PairCode(s,u))∧(((a,s)∈CodeTermPairs)∧((b,u)∈CodeTermPairs)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])(((([a@Class.Expression],[b@Class.Expression]),[t@Class.Expression])∈CodeTermPairs)⟶∃([s@Variable]:[Class@Type])∃([u@Variable]:[Class@Type])(([t@Class.Expression]=PairCode([s@Class.Expression],[u@Class.Expression]))∧((([a@Class.Expression],[s@Class.Expression])∈CodeTermPairs)∧(([b@Class.Expression],[u@Class.Expression])∈CodeTermPairs)))))`
- **Proof Term:** `PForaR_prf (...)  (799084 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_is_set, def_subclass, def_code_term_pairs, def_class_eq, def_code_term_closed, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_empty_set_code, def_binary_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_name_closed, def_name_codes, def_universal_class, def_pairful_class, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pair_code, def_bits_1111`
- **Pedestal Prf Nodes:** `799084 (expanded: 276224659436)`
- **Standalone Certificate:** [proofs/thm_code_term_of_pair.html](../MKTD1A/theorems/thm_code_term_of_pair.html)

### 3.738 `thm_code_term_unique` — A set has at most one code term (Theorem)

- **Identifier:** `thm_code_term_unique` (entry `3.738`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isSingleValued(CodeTermPairs)`
- **Schema of Types (Unicode):** `isSingleValued(CodeTermPairs)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (759955 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_single_valued, def_is_set, def_subclass, def_code_term_pairs, def_class_eq, def_code_term_closed, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_empty_set_code, def_binary_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_name_closed, def_name_codes, def_universal_class, def_pairful_class, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pair_code, def_bits_1111, def_big_domain`
- **Pedestal Prf Nodes:** `759955 (expanded: 5819904234726202531)`
- **Standalone Certificate:** [proofs/thm_code_term_unique.html](../MKTD1A/theorems/thm_code_term_unique.html)

### 3.739 `thm_name_codes_have_code_terms` — The code of a name has a code term (Theorem)

- **Identifier:** `thm_name_codes_have_code_terms` (entry `3.739`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(NameCodes⊆Dom(CodeTermPairs))`
- **Schema of Types (Unicode):** `(NameCodes⊆Dom(CodeTermPairs))`
- **Proof Term:** `PAlias_prf ("use") (...)  (45109 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_subclass, def_is_set, def_name_codes, def_class_eq, def_name_closed, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_code_term_closed, def_code_term_pairs, def_empty_set_code, def_binary_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_pair_code, def_bits_1111`
- **Pedestal Prf Nodes:** `45109 (expanded: 476040255283)`
- **Standalone Certificate:** [proofs/thm_name_codes_have_code_terms.html](../MKTD1A/theorems/thm_name_codes_have_code_terms.html)

### 3.740 `thm_variable_codes_have_code_terms` — The code of a variable has a code term (Theorem)

- **Identifier:** `thm_variable_codes_have_code_terms` (entry `3.740`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(VariableCodes⊆Dom(CodeTermPairs))`
- **Schema of Types (Unicode):** `(VariableCodes⊆Dom(CodeTermPairs))`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (1229 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_subclass, def_is_set, def_variable_codes, def_class_eq, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_code_term_closed, def_code_term_pairs, def_empty_set_code, def_binary_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_name_closed, def_name_codes, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_pair_code, def_bits_1111`
- **Pedestal Prf Nodes:** `1229 (expanded: 514122700533)`
- **Standalone Certificate:** [proofs/thm_variable_codes_have_code_terms.html](../MKTD1A/theorems/thm_variable_codes_have_code_terms.html)

### 3.741 `thm_syntax_codes_have_code_terms` — The codes of terms, formulas and argument lists have code terms (Theorem)

- **Identifier:** `thm_syntax_codes_have_code_terms` (entry `3.741`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(((TermCodes⊆Dom(CodeTermPairs))∧(FormulaCodes⊆Dom(CodeTermPairs)))∧(ArgumentCodes⊆Dom(CodeTermPairs)))`
- **Schema of Types (Unicode):** `(((TermCodes⊆Dom(CodeTermPairs))∧(FormulaCodes⊆Dom(CodeTermPairs)))∧(ArgumentCodes⊆Dom(CodeTermPairs)))`
- **Proof Term:** `PAlias_prf ("use") (...)  (26292 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_subclass, def_is_set, def_term_codes, def_class_eq, def_formula_codes, def_argument_codes, def_syntax_closed, def_unary_closed, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_code_term_closed, def_code_term_pairs, def_empty_set_code, def_binary_closed, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_name_closed, def_name_codes, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_pair_code, def_bits_1111, def_variable_codes`
- **Pedestal Prf Nodes:** `26292 (expanded: 12548369161106)`
- **Standalone Certificate:** [proofs/thm_syntax_codes_have_code_terms.html](../MKTD1A/theorems/thm_syntax_codes_have_code_terms.html)

### 3.742 `thm_context_codes_have_code_terms` — The code of a context has a code term (Theorem)

- **Identifier:** `thm_context_codes_have_code_terms` (entry `3.742`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(ContextCodes⊆Dom(CodeTermPairs))`
- **Schema of Types (Unicode):** `(ContextCodes⊆Dom(CodeTermPairs))`
- **Proof Term:** `PAlias_prf ("use") (...)  (612 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_subclass, def_is_set, def_context_codes, def_class_eq, def_context_closed, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_code_term_closed, def_code_term_pairs, def_empty_set_code, def_binary_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_name_closed, def_name_codes, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_pair_code, def_bits_1111, def_variable_codes`
- **Pedestal Prf Nodes:** `612 (expanded: 12586451605869)`
- **Standalone Certificate:** [proofs/thm_context_codes_have_code_terms.html](../MKTD1A/theorems/thm_context_codes_have_code_terms.html)

### 3.743 `thm_sequent_codes_have_code_terms` — The code of a sequent has a code term (Theorem)

- **Identifier:** `thm_sequent_codes_have_code_terms` (entry `3.743`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(SequentCodes⊆Dom(CodeTermPairs))`
- **Schema of Types (Unicode):** `(SequentCodes⊆Dom(CodeTermPairs))`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (741 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_subclass, def_is_set, def_sequent_codes, def_class_eq, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_code_term_closed, def_code_term_pairs, def_empty_set_code, def_binary_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_formula_binder_closed, def_term_binder_closed, def_list_closed, def_bits_0100, def_bits_00, def_bit_0, def_bits_01, def_bit_1, def_bits_0101, def_one_bit_longer, def_bits_0110, def_bits_10, def_bits_1101, def_bits_11, def_bits_0111, def_bits_0000, def_bits_1001, def_bits_0011, def_name_closed, def_name_codes, def_numeral_codes_1_to_6, def_numeral_code, def_bits_0001, def_bits_0010, def_numeral_codes_7_to_11, def_bits_1000, def_numeral_codes_12_to_16, def_numeral_codes_17_to_21, def_numeral_codes_22_to_26, def_pair_code, def_bits_1111, def_context_codes, def_context_closed, def_variable_codes`
- **Pedestal Prf Nodes:** `741 (expanded: 25153861990822)`
- **Standalone Certificate:** [proofs/thm_sequent_codes_have_code_terms.html](../MKTD1A/theorems/thm_sequent_codes_have_code_terms.html)

### 3.753 `thm_ordinal_iteration_solution` — The iteration of S from a set solves its recursion (Theorem)

- **Identifier:** `thm_ordinal_iteration_solution` (entry `3.753`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(a:Class)((a set)⟶OrdIterationSolution(S,a,OrdIteration(S,a))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])(([a@Class.Expression] set)⟶OrdIterationSolution([S@Class.Expression],[a@Class.Expression],OrdIteration([S@Class.Expression],[a@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (15731 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration_solution, def_ordinal_iteration`
- **Pedestal Prf Nodes:** `15731 (expanded: 43841104647)`
- **Standalone Certificate:** [proofs/thm_ordinal_iteration_solution.html](../MKTD1A/theorems/thm_ordinal_iteration_solution.html)

### 3.754 `thm_ordinal_iteration_in_on` — An iteration of a map on the ordinals has ordinal values (Theorem)

- **Identifier:** `thm_ordinal_iteration_in_on` (entry `3.754`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(a∈ON)((∀(x∈ON)(S(x)∈ON))⟶∀(b∈ON)(OrdIteration(S,a)(b)∈ON)))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀(a∈ON)((∀(x∈ON)([S@Class.Expression]([x@Class.Expression])∈ON))⟶∀(b∈ON)(OrdIteration([S@Class.Expression],[a@Class.Expression])([b@Class.Expression])∈ON)))`
- **Proof Term:** `PForaR_prf (...)  (25624 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration`
- **Pedestal Prf Nodes:** `25624 (expanded: 44052061805)`
- **Standalone Certificate:** [proofs/thm_ordinal_iteration_in_on.html](../MKTD1A/theorems/thm_ordinal_iteration_in_on.html)

### 3.755 `thm_ordinal_iteration_members` — The members of a value of an iteration (Theorem)

- **Identifier:** `thm_ordinal_iteration_members` (entry `3.755`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(S:Class)∀(a∈ON)((∀(x∈ON)(S(x)∈ON))⟶∀(b∈ON)(∀(z:Class)((z∈OrdIteration(S,a)(b))⟷((z∈a)∨∃(c∈b)(z∈S(OrdIteration(S,a)(c))))))))`
- **Schema of Types (Unicode):** `(∀([S@Variable]:[Class@Type])∀(a∈ON)((∀(x∈ON)([S@Class.Expression]([x@Class.Expression])∈ON))⟶∀(b∈ON)(∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈OrdIteration([S@Class.Expression],[a@Class.Expression])([b@Class.Expression]))⟷(([z@Class.Expression]∈[a@Class.Expression])∨∃(c∈[b@Class.Expression])([z@Class.Expression]∈[S@Class.Expression](OrdIteration([S@Class.Expression],[a@Class.Expression])([c@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (3967 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration`
- **Pedestal Prf Nodes:** `3967 (expanded: 175786340333)`
- **Standalone Certificate:** [proofs/thm_ordinal_iteration_members.html](../MKTD1A/theorems/thm_ordinal_iteration_members.html)

### 3.756 `thm_ordinal_sum_in_on` — The sum of two ordinals is an ordinal (Theorem)

- **Identifier:** `thm_ordinal_sum_in_on` (entry `3.756`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(OrdSum(a,b)∈ON)))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(OrdSum([a@Class.Expression],[b@Class.Expression])∈ON)))`
- **Proof Term:** `PForaR_prf (...)  (620 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_sum, def_class_eq, def_is_set, def_subclass, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `620 (expanded: 44063931198)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_in_on.html](../MKTD1A/theorems/thm_ordinal_sum_in_on.html)

### 3.757 `thm_ordinal_sum_members` — The members of a + b: the members of a and a + c for c < b (Theorem)

- **Identifier:** `thm_ordinal_sum_members` (entry `3.757`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶∀(z:Class)((z∈OrdSum(a,b))⟷((z∈a)∨∃(c∈b)(z=OrdSum(a,c))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈OrdSum([a@Class.Expression],[b@Class.Expression]))⟷(([z@Class.Expression]∈[a@Class.Expression])∨∃(c∈[b@Class.Expression])([z@Class.Expression]=OrdSum([a@Class.Expression],[c@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (19170 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_sum, def_class_eq, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `19170 (expanded: 880703027566)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_members.html](../MKTD1A/theorems/thm_ordinal_sum_members.html)

### 3.758 `thm_ordinal_sum_zero` — a + 0 = a (Theorem)

- **Identifier:** `thm_ordinal_sum_zero` (entry `3.758`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈ON)(OrdSum(a,∅)=a))`
- **Schema of Types (Unicode):** `(∀(a∈ON)(OrdSum([a@Class.Expression],∅)=[a@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (425 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `425 (expanded: 1761406078440)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_zero.html](../MKTD1A/theorems/thm_ordinal_sum_zero.html)

### 3.759 `thm_ordinal_zero_sum` — 0 + b = b (Theorem)

- **Identifier:** `thm_ordinal_zero_sum` (entry `3.759`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(b∈ON)(OrdSum(∅,b)=b))`
- **Schema of Types (Unicode):** `(∀(b∈ON)(OrdSum(∅,[b@Class.Expression])=[b@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (4827 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `4827 (expanded: 1761406088419)`
- **Standalone Certificate:** [proofs/thm_ordinal_zero_sum.html](../MKTD1A/theorems/thm_ordinal_zero_sum.html)

### 3.760 `thm_ordinal_sum_successor` — a + (b + 1) = (a + b) + 1 (Theorem)

- **Identifier:** `thm_ordinal_sum_successor` (entry `3.760`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(OrdSum(a,(b∪{b}))=(OrdSum(a,b)∪{OrdSum(a,b)}))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(OrdSum([a@Class.Expression],([b@Class.Expression]∪{[b@Class.Expression]}))=(OrdSum([a@Class.Expression],[b@Class.Expression])∪{OrdSum([a@Class.Expression],[b@Class.Expression])}))))`
- **Proof Term:** `PForaR_prf (...)  (9313 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `9313 (expanded: 8014462239372)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_successor.html](../MKTD1A/theorems/thm_ordinal_sum_successor.html)

### 3.761 `thm_ordinal_sum_one` — a + 1 is the successor of a (Theorem)

- **Identifier:** `thm_ordinal_sum_one` (entry `3.761`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈ON)(OrdSum(a,(∅∪{∅}))=(a∪{a})))`
- **Schema of Types (Unicode):** `(∀(a∈ON)(OrdSum([a@Class.Expression],(∅∪{∅}))=([a@Class.Expression]∪{[a@Class.Expression]})))`
- **Proof Term:** `PForaR_prf (...)  (2694 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `2694 (expanded: 9775868351603)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_one.html](../MKTD1A/theorems/thm_ordinal_sum_one.html)

### 3.762 `thm_ordinal_sum_limit` — a + b is the union of a + c over c < b, for a limit b > 0 (Theorem)

- **Identifier:** `thm_ordinal_sum_limit` (entry `3.762`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(isLimitOrd(b)⟶((∅∈b)⟶(OrdSum(a,b)=⋃{y|∃(c∈b)(y=OrdSum(a,c))})))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(isLimitOrd([b@Class.Expression])⟶((∅∈[b@Class.Expression])⟶(OrdSum([a@Class.Expression],[b@Class.Expression])=⋃{[y@Class.Expression]|∃(c∈[b@Class.Expression])([y@Class.Expression]=OrdSum([a@Class.Expression],[c@Class.Expression]))})))))`
- **Proof Term:** `PForaR_prf (...)  (5430 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map, def_limit_ordinal`
- **Pedestal Prf Nodes:** `5430 (expanded: 5416410020026)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_limit.html](../MKTD1A/theorems/thm_ordinal_sum_limit.html)

### 3.763 `thm_ordinal_sum_right_monotone` — If b < c, then a + b < a + c (Theorem)

- **Identifier:** `thm_ordinal_sum_right_monotone` (entry `3.763`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((b∈c)⟶(OrdSum(a,b)∈OrdSum(a,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(([b@Class.Expression]∈[c@Class.Expression])⟶(OrdSum([a@Class.Expression],[b@Class.Expression])∈OrdSum([a@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (176 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_sum, def_class_eq, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `176 (expanded: 880703027741)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_right_monotone.html](../MKTD1A/theorems/thm_ordinal_sum_right_monotone.html)

### 3.764 `thm_ordinal_sum_reflects_order` — If a + b < a + c, then b < c (Theorem)

- **Identifier:** `thm_ordinal_sum_reflects_order` (entry `3.764`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((OrdSum(a,b)∈OrdSum(a,c))⟶(b∈c))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶((OrdSum([a@Class.Expression],[b@Class.Expression])∈OrdSum([a@Class.Expression],[c@Class.Expression]))⟶([b@Class.Expression]∈[c@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (3044 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `3044 (expanded: 924774051300)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_reflects_order.html](../MKTD1A/theorems/thm_ordinal_sum_reflects_order.html)

### 3.765 `thm_ordinal_sum_left_cancellation` — If a + b = a + c, then b = c (Theorem)

- **Identifier:** `thm_ordinal_sum_left_cancellation` (entry `3.765`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((OrdSum(a,b)=OrdSum(a,c))⟶(b=c))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶((OrdSum([a@Class.Expression],[b@Class.Expression])=OrdSum([a@Class.Expression],[c@Class.Expression]))⟶([b@Class.Expression]=[c@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1060 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `1060 (expanded: 1761406075385)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_left_cancellation.html](../MKTD1A/theorems/thm_ordinal_sum_left_cancellation.html)

### 3.766 `thm_ordinal_sum_left_monotone` — If a <= b, then a + c <= b + c (Theorem)

- **Identifier:** `thm_ordinal_sum_left_monotone` (entry `3.766`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((a⊆b)⟶(OrdSum(a,c)⊆OrdSum(b,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(([a@Class.Expression]⊆[b@Class.Expression])⟶(OrdSum([a@Class.Expression],[c@Class.Expression])⊆OrdSum([b@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (6529 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `6529 (expanded: 4535706962815)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_left_monotone.html](../MKTD1A/theorems/thm_ordinal_sum_left_monotone.html)

### 3.767 `thm_ordinal_sum_contains_left` — a <= a + b (Theorem)

- **Identifier:** `thm_ordinal_sum_contains_left` (entry `3.767`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(a⊆OrdSum(a,b))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶([a@Class.Expression]⊆OrdSum([a@Class.Expression],[b@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (108 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_subclass, def_ordinal_sum, def_class_eq, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `108 (expanded: 880703027673)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_contains_left.html](../MKTD1A/theorems/thm_ordinal_sum_contains_left.html)

### 3.768 `thm_ordinal_sum_contains_right` — b <= a + b (Theorem)

- **Identifier:** `thm_ordinal_sum_contains_right` (entry `3.768`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(b⊆OrdSum(a,b))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶([b@Class.Expression]⊆OrdSum([a@Class.Expression],[b@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (5267 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `5267 (expanded: 2730236974554)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_contains_right.html](../MKTD1A/theorems/thm_ordinal_sum_contains_right.html)

### 3.769 `thm_ordinal_sum_associative` — (a + b) + c = a + (b + c) (Theorem)

- **Identifier:** `thm_ordinal_sum_associative` (entry `3.769`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶(OrdSum(OrdSum(a,b),c)=OrdSum(a,OrdSum(b,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(OrdSum(OrdSum([a@Class.Expression],[b@Class.Expression]),[c@Class.Expression])=OrdSum([a@Class.Expression],OrdSum([b@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (13276 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `13276 (expanded: 12682360927875)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_associative.html](../MKTD1A/theorems/thm_ordinal_sum_associative.html)

### 3.770 `thm_ordinal_sum_is_limit` — a + b is a limit if b > 0 is a limit (Theorem)

- **Identifier:** `thm_ordinal_sum_is_limit` (entry `3.770`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(isLimitOrd(b)⟶((∅∈b)⟶isLimitOrd(OrdSum(a,b))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(isLimitOrd([b@Class.Expression])⟶((∅∈[b@Class.Expression])⟶isLimitOrd(OrdSum([a@Class.Expression],[b@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (6073 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_equal_elements, axm_comprehension_intro, axm_comprehension_elim, axm_prop_verum, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_successor, def_subclass, def_class_eq, def_limit_ordinal, def_class_of_ordinals, def_is_set, def_ordinal_sum, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_ordinal_class, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `6073 (expanded: 17834387469689)`
- **Standalone Certificate:** [proofs/thm_ordinal_sum_is_limit.html](../MKTD1A/theorems/thm_ordinal_sum_is_limit.html)

### 3.771 `thm_ordinal_subtraction` — If a <= b, then a + c = b for some ordinal c (Theorem)

- **Identifier:** `thm_ordinal_subtraction` (entry `3.771`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶((a⊆b)⟶∃(c∈ON)(OrdSum(a,c)=b))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(([a@Class.Expression]⊆[b@Class.Expression])⟶∃(c∈ON)(OrdSum([a@Class.Expression],[c@Class.Expression])=[b@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (717 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `717 (expanded: 3655003953509)`
- **Standalone Certificate:** [proofs/thm_ordinal_subtraction.html](../MKTD1A/theorems/thm_ordinal_subtraction.html)

### 3.772 `thm_ordinal_product_in_on` — The product of two ordinals is an ordinal (Theorem)

- **Identifier:** `thm_ordinal_product_in_on` (entry `3.772`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(OrdProd(a,b)∈ON)))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(OrdProd([a@Class.Expression],[b@Class.Expression])∈ON)))`
- **Proof Term:** `PForaR_prf (...)  (658 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_product, def_class_eq, def_is_set, def_subclass, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `658 (expanded: 176254295667)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_in_on.html](../MKTD1A/theorems/thm_ordinal_product_in_on.html)

### 3.773 `thm_ordinal_product_one_step` — The members of a b: the members of a c + a for c < b (Theorem)

- **Identifier:** `thm_ordinal_product_one_step` (entry `3.773`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶∀(z:Class)((z∈OrdProd(a,b))⟷((z∈∅)∨∃(c∈b)(z∈OrdSum(OrdProd(a,c),a))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈OrdProd([a@Class.Expression],[b@Class.Expression]))⟷(([z@Class.Expression]∈∅)∨∃(c∈[b@Class.Expression])([z@Class.Expression]∈OrdSum(OrdProd([a@Class.Expression],[c@Class.Expression]),[a@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (2891 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_product, def_class_eq, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `2891 (expanded: 1144765128731)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_one_step.html](../MKTD1A/theorems/thm_ordinal_product_one_step.html)

### 3.774 `thm_ordinal_product_members` — The members of a b: a c + r for c < b and r < a (Theorem)

- **Identifier:** `thm_ordinal_product_members` (entry `3.774`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶∀(z:Class)((z∈OrdProd(a,b))⟷(∃(c∈b)(∃(r∈a)(z=OrdSum(OrdProd(a,c),r)))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈OrdProd([a@Class.Expression],[b@Class.Expression]))⟷(∃(c∈[b@Class.Expression])(∃(r∈[a@Class.Expression])([z@Class.Expression]=OrdSum(OrdProd([a@Class.Expression],[c@Class.Expression]),[r@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (4329 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_product, def_class_eq, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `4329 (expanded: 4403444914896)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_members.html](../MKTD1A/theorems/thm_ordinal_product_members.html)

### 3.775 `thm_ordinal_product_zero` — a 0 = 0 (Theorem)

- **Identifier:** `thm_ordinal_product_zero` (entry `3.775`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈ON)(OrdProd(a,∅)=∅))`
- **Schema of Types (Unicode):** `(∀(a∈ON)(OrdProd([a@Class.Expression],∅)=∅))`
- **Proof Term:** `PForaR_prf (...)  (484 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `484 (expanded: 4403444926982)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_zero.html](../MKTD1A/theorems/thm_ordinal_product_zero.html)

### 3.776 `thm_ordinal_zero_product` — 0 a = 0 (Theorem)

- **Identifier:** `thm_ordinal_zero_product` (entry `3.776`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈ON)(OrdProd(∅,a)=∅))`
- **Schema of Types (Unicode):** `(∀(a∈ON)(OrdProd(∅,[a@Class.Expression])=∅))`
- **Proof Term:** `PForaR_prf (...)  (483 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `483 (expanded: 4403444926981)`
- **Standalone Certificate:** [proofs/thm_ordinal_zero_product.html](../MKTD1A/theorems/thm_ordinal_zero_product.html)

### 3.777 `thm_ordinal_product_successor` — a (b + 1) = a b + a (Theorem)

- **Identifier:** `thm_ordinal_product_successor` (entry `3.777`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(OrdProd(a,(b∪{b}))=OrdSum(OrdProd(a,b),a))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(OrdProd([a@Class.Expression],([b@Class.Expression]∪{[b@Class.Expression]}))=OrdSum(OrdProd([a@Class.Expression],[b@Class.Expression]),[a@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (7195 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `7195 (expanded: 25188125566052)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_successor.html](../MKTD1A/theorems/thm_ordinal_product_successor.html)

### 3.778 `thm_ordinal_product_one` — a 1 = a (Theorem)

- **Identifier:** `thm_ordinal_product_one` (entry `3.778`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈ON)(OrdProd(a,(∅∪{∅}))=a))`
- **Schema of Types (Unicode):** `(∀(a∈ON)(OrdProd([a@Class.Expression],(∅∪{∅}))=[a@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (3182 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `3182 (expanded: 31352983667143)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_one.html](../MKTD1A/theorems/thm_ordinal_product_one.html)

### 3.779 `thm_ordinal_one_product` — 1 b = b (Theorem)

- **Identifier:** `thm_ordinal_one_product` (entry `3.779`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(b∈ON)(OrdProd((∅∪{∅}),b)=b))`
- **Schema of Types (Unicode):** `(∀(b∈ON)(OrdProd((∅∪{∅}),[b@Class.Expression])=[b@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (10972 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `10972 (expanded: 12682217782920)`
- **Standalone Certificate:** [proofs/thm_ordinal_one_product.html](../MKTD1A/theorems/thm_ordinal_one_product.html)

### 3.780 `thm_ordinal_product_limit` — a b is the union of a c over c < b, for a limit b (Theorem)

- **Identifier:** `thm_ordinal_product_limit` (entry `3.780`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(isLimitOrd(b)⟶(OrdProd(a,b)=⋃{y|∃(c∈b)(y=OrdProd(a,c))}))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(isLimitOrd([b@Class.Expression])⟶(OrdProd([a@Class.Expression],[b@Class.Expression])=⋃{[y@Class.Expression]|∃(c∈[b@Class.Expression])([y@Class.Expression]=OrdProd([a@Class.Expression],[c@Class.Expression]))}))))`
- **Proof Term:** `PForaR_prf (...)  (4505 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_limit_ordinal`
- **Pedestal Prf Nodes:** `4505 (expanded: 22193478908104)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_limit.html](../MKTD1A/theorems/thm_ordinal_product_limit.html)

### 3.781 `thm_ordinal_product_right_monotone` — If a > 0 and b < c, then a b < a c (Theorem)

- **Identifier:** `thm_ordinal_product_right_monotone` (entry `3.781`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((∅∈a)⟶((b∈c)⟶(OrdProd(a,b)∈OrdProd(a,c))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶((∅∈[a@Class.Expression])⟶(([b@Class.Expression]∈[c@Class.Expression])⟶(OrdProd([a@Class.Expression],[b@Class.Expression])∈OrdProd([a@Class.Expression],[c@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (382 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map, def_ordinal_product, def_ordinal_product_map`
- **Pedestal Prf Nodes:** `382 (expanded: 6341105289626)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_right_monotone.html](../MKTD1A/theorems/thm_ordinal_product_right_monotone.html)

### 3.782 `thm_ordinal_product_right_weakly_monotone` — If b <= c, then a b <= a c (Theorem)

- **Identifier:** `thm_ordinal_product_right_weakly_monotone` (entry `3.782`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((b⊆c)⟶(OrdProd(a,b)⊆OrdProd(a,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(([b@Class.Expression]⊆[c@Class.Expression])⟶(OrdProd([a@Class.Expression],[b@Class.Expression])⊆OrdProd([a@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (592 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_subclass, def_ordinal_product, def_class_eq, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `592 (expanded: 8806889830626)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_right_weakly_monotone.html](../MKTD1A/theorems/thm_ordinal_product_right_weakly_monotone.html)

### 3.783 `thm_ordinal_product_left_monotone` — If a <= b, then a c <= b c (Theorem)

- **Identifier:** `thm_ordinal_product_left_monotone` (entry `3.783`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((a⊆b)⟶(OrdProd(a,c)⊆OrdProd(b,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(([a@Class.Expression]⊆[b@Class.Expression])⟶(OrdProd([a@Class.Expression],[c@Class.Expression])⊆OrdProd([b@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (7327 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `7327 (expanded: 23074822067412)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_left_monotone.html](../MKTD1A/theorems/thm_ordinal_product_left_monotone.html)

### 3.784 `thm_ordinal_product_left_cancellation` — If a > 0 and a b = a c, then b = c (Theorem)

- **Identifier:** `thm_ordinal_product_left_cancellation` (entry `3.784`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((∅∈a)⟶((OrdProd(a,b)=OrdProd(a,c))⟶(b=c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶((∅∈[a@Class.Expression])⟶((OrdProd([a@Class.Expression],[b@Class.Expression])=OrdProd([a@Class.Expression],[c@Class.Expression]))⟶([b@Class.Expression]=[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (927 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map, def_ordinal_product, def_ordinal_product_map`
- **Pedestal Prf Nodes:** `927 (expanded: 12682210599372)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_left_cancellation.html](../MKTD1A/theorems/thm_ordinal_product_left_cancellation.html)

### 3.785 `thm_ordinal_product_contains_right` — If a > 0, then b <= a b (Theorem)

- **Identifier:** `thm_ordinal_product_contains_right` (entry `3.785`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶((∅∈a)⟶(b⊆OrdProd(a,b)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶((∅∈[a@Class.Expression])⟶([b@Class.Expression]⊆OrdProd([a@Class.Expression],[b@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (6258 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map, def_ordinal_product, def_ordinal_product_map`
- **Pedestal Prf Nodes:** `6258 (expanded: 19375824493615)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_contains_right.html](../MKTD1A/theorems/thm_ordinal_product_contains_right.html)

### 3.786 `thm_ordinal_product_distributive` — a (b + c) = a b + a c (Theorem)

- **Identifier:** `thm_ordinal_product_distributive` (entry `3.786`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶(OrdProd(a,OrdSum(b,c))=OrdSum(OrdProd(a,b),OrdProd(a,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(OrdProd([a@Class.Expression],OrdSum([b@Class.Expression],[c@Class.Expression]))=OrdSum(OrdProd([a@Class.Expression],[b@Class.Expression]),OrdProd([a@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (23064 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `23064 (expanded: 63367839401203)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_distributive.html](../MKTD1A/theorems/thm_ordinal_product_distributive.html)

### 3.787 `thm_ordinal_product_associative` — (a b) c = a (b c) (Theorem)

- **Identifier:** `thm_ordinal_product_associative` (entry `3.787`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶(OrdProd(OrdProd(a,b),c)=OrdProd(a,OrdProd(b,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(OrdProd(OrdProd([a@Class.Expression],[b@Class.Expression]),[c@Class.Expression])=OrdProd([a@Class.Expression],OrdProd([b@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (27848 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_product, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `27848 (expanded: 189443090037623)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_associative.html](../MKTD1A/theorems/thm_ordinal_product_associative.html)

### 3.788 `thm_ordinal_product_is_limit` — a b is a limit if b is a limit (Theorem)

- **Identifier:** `thm_ordinal_product_is_limit` (entry `3.788`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(isLimitOrd(b)⟶isLimitOrd(OrdProd(a,b)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(isLimitOrd([b@Class.Expression])⟶isLimitOrd(OrdProd([a@Class.Expression],[b@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (8918 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_equal_elements, axm_comprehension_intro, axm_comprehension_elim, axm_prop_verum, axm_regularity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_successor, def_subclass, def_class_eq, def_limit_ordinal, def_class_of_ordinals, def_is_set, def_ordinal_product, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_ordinal_class, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `8918 (expanded: 37518367236957)`
- **Standalone Certificate:** [proofs/thm_ordinal_product_is_limit.html](../MKTD1A/theorems/thm_ordinal_product_is_limit.html)

### 3.789 `thm_ordinal_division` — Division with remainder: b = a q + r with r < a (Theorem)

- **Identifier:** `thm_ordinal_division` (entry `3.789`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶((∅∈a)⟶∃(q∈ON)(∃(r∈a)(b=OrdSum(OrdProd(a,q),r))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶((∅∈[a@Class.Expression])⟶∃(q∈ON)(∃(r∈[a@Class.Expression])([b@Class.Expression]=OrdSum(OrdProd([a@Class.Expression],[q@Class.Expression]),[r@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (3871 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_product, def_class_eq, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_subclass, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `3871 (expanded: 43155093972703)`
- **Standalone Certificate:** [proofs/thm_ordinal_division.html](../MKTD1A/theorems/thm_ordinal_division.html)

### 3.790 `thm_ordinal_division_unique` — Quotient and remainder are unique (Theorem)

- **Identifier:** `thm_ordinal_division_unique` (entry `3.790`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶∀(r:Class)∀(s:Class)((((r∈a)∧(s∈a))∧(OrdSum(OrdProd(a,b),r)=OrdSum(OrdProd(a,c),s)))⟶((b=c)∧(r=s)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶∀([r@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])(((([r@Class.Expression]∈[a@Class.Expression])∧([s@Class.Expression]∈[a@Class.Expression]))∧(OrdSum(OrdProd([a@Class.Expression],[b@Class.Expression]),[r@Class.Expression])=OrdSum(OrdProd([a@Class.Expression],[c@Class.Expression]),[s@Class.Expression])))⟶(([b@Class.Expression]=[c@Class.Expression])∧([r@Class.Expression]=[s@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (5067 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_sum, def_ordinal_iteration_solution, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_iteration, def_ordinal_successor_map, def_ordinal_product, def_ordinal_product_map`
- **Pedestal Prf Nodes:** `5067 (expanded: 12858493853120)`
- **Standalone Certificate:** [proofs/thm_ordinal_division_unique.html](../MKTD1A/theorems/thm_ordinal_division_unique.html)

### 3.791 `thm_ordinal_power_in_on` — The power of two ordinals is an ordinal (Theorem)

- **Identifier:** `thm_ordinal_power_in_on` (entry `3.791`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(OrdPow(a,b)∈ON)))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(OrdPow([a@Class.Expression],[b@Class.Expression])∈ON)))`
- **Proof Term:** `PForaR_prf (...)  (692 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_prop_verum, axm_regularity, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_power, def_subclass, def_class_eq, def_successor, def_ordinal_iteration, def_is_set, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `692 (expanded: 572828934818)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_in_on.html](../MKTD1A/theorems/thm_ordinal_power_in_on.html)

### 3.792 `thm_ordinal_power_one_step` — The members of a^b: 0 and the members of a^c a for c < b (Theorem)

- **Identifier:** `thm_ordinal_power_one_step` (entry `3.792`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶∀(z:Class)((z∈OrdPow(a,b))⟷((z∈(∅∪{∅}))∨∃(c∈b)(z∈OrdProd(OrdPow(a,c),a))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈OrdPow([a@Class.Expression],[b@Class.Expression]))⟷(([z@Class.Expression]∈(∅∪{∅}))∨∃(c∈[b@Class.Expression])([z@Class.Expression]∈OrdProd(OrdPow([a@Class.Expression],[c@Class.Expression]),[a@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (2959 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_power, def_subclass, def_class_eq, def_successor, def_ordinal_iteration, def_is_set, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `2959 (expanded: 3259832211853)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_one_step.html](../MKTD1A/theorems/thm_ordinal_power_one_step.html)

### 3.793 `thm_ordinal_power_zero` — a^0 = 1 (Theorem)

- **Identifier:** `thm_ordinal_power_zero` (entry `3.793`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈ON)(OrdPow(a,∅)=(∅∪{∅})))`
- **Schema of Types (Unicode):** `(∀(a∈ON)(OrdPow([a@Class.Expression],∅)=(∅∪{∅})))`
- **Proof Term:** `PForaR_prf (...)  (425 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_power, def_successor, def_ordinal_iteration, def_is_set, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `425 (expanded: 6519664447014)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_zero.html](../MKTD1A/theorems/thm_ordinal_power_zero.html)

### 3.794 `thm_ordinal_power_successor` — If a > 0, then a^(b + 1) = a^b a (Theorem)

- **Identifier:** `thm_ordinal_power_successor` (entry `3.794`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶((∅∈a)⟶(OrdPow(a,(b∪{b}))=OrdProd(OrdPow(a,b),a)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶((∅∈[a@Class.Expression])⟶(OrdPow([a@Class.Expression],([b@Class.Expression]∪{[b@Class.Expression]}))=OrdProd(OrdPow([a@Class.Expression],[b@Class.Expression]),[a@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (9249 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_power, def_successor, def_ordinal_iteration, def_is_set, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `9249 (expanded: 66807970824087)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_successor.html](../MKTD1A/theorems/thm_ordinal_power_successor.html)

### 3.795 `thm_ordinal_power_one` — If a > 0, then a^1 = a (Theorem)

- **Identifier:** `thm_ordinal_power_one` (entry `3.795`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a∈ON)((∅∈a)⟶(OrdPow(a,(∅∪{∅}))=a)))`
- **Schema of Types (Unicode):** `(∀(a∈ON)((∅∈[a@Class.Expression])⟶(OrdPow([a@Class.Expression],(∅∪{∅}))=[a@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (3191 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_power, def_successor, def_ordinal_iteration, def_is_set, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `3191 (expanded: 86009874978948)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_one.html](../MKTD1A/theorems/thm_ordinal_power_one.html)

### 3.796 `thm_ordinal_one_power` — 1^b = 1 (Theorem)

- **Identifier:** `thm_ordinal_one_power` (entry `3.796`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(b∈ON)(OrdPow((∅∪{∅}),b)=(∅∪{∅})))`
- **Schema of Types (Unicode):** `(∀(b∈ON)(OrdPow((∅∪{∅}),[b@Class.Expression])=(∅∪{∅})))`
- **Proof Term:** `PForaR_prf (...)  (4114 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_power, def_successor, def_ordinal_iteration, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `4114 (expanded: 38445477103970)`
- **Standalone Certificate:** [proofs/thm_ordinal_one_power.html](../MKTD1A/theorems/thm_ordinal_one_power.html)

### 3.797 `thm_ordinal_power_limit` — a^b is the union of a^c over c < b, for a limit b > 0 (Theorem)

- **Identifier:** `thm_ordinal_power_limit` (entry `3.797`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(isLimitOrd(b)⟶((∅∈b)⟶(OrdPow(a,b)=⋃{y|∃(c∈b)(y=OrdPow(a,c))})))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(isLimitOrd([b@Class.Expression])⟶((∅∈[b@Class.Expression])⟶(OrdPow([a@Class.Expression],[b@Class.Expression])=⋃{[y@Class.Expression]|∃(c∈[b@Class.Expression])([y@Class.Expression]=OrdPow([a@Class.Expression],[c@Class.Expression]))})))))`
- **Proof Term:** `PForaR_prf (...)  (4744 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_ordinal_power, def_successor, def_ordinal_iteration, def_is_set, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map, def_limit_ordinal`
- **Pedestal Prf Nodes:** `4744 (expanded: 27224315625441)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_limit.html](../MKTD1A/theorems/thm_ordinal_power_limit.html)

### 3.798 `thm_ordinal_power_right_weakly_monotone` — If b <= c, then a^b <= a^c (Theorem)

- **Identifier:** `thm_ordinal_power_right_weakly_monotone` (entry `3.798`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((b⊆c)⟶(OrdPow(a,b)⊆OrdPow(a,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(([b@Class.Expression]⊆[c@Class.Expression])⟶(OrdPow([a@Class.Expression],[b@Class.Expression])⊆OrdPow([a@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (351 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_subclass, def_ordinal_power, def_class_eq, def_successor, def_ordinal_iteration, def_is_set, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `351 (expanded: 9779496635907)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_right_weakly_monotone.html](../MKTD1A/theorems/thm_ordinal_power_right_weakly_monotone.html)

### 3.799 `thm_ordinal_power_right_monotone` — If a > 1 and b < c, then a^b < a^c (Theorem)

- **Identifier:** `thm_ordinal_power_right_monotone` (entry `3.799`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶(((∅∪{∅})∈a)⟶((b∈c)⟶(OrdPow(a,b)∈OrdPow(a,c))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(((∅∪{∅})∈[a@Class.Expression])⟶(([b@Class.Expression]∈[c@Class.Expression])⟶(OrdPow([a@Class.Expression],[b@Class.Expression])∈OrdPow([a@Class.Expression],[c@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (1456 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_ordinal_power, def_subclass, def_class_eq, def_successor, def_ordinal_iteration, def_is_set, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `1456 (expanded: 45359411297789)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_right_monotone.html](../MKTD1A/theorems/thm_ordinal_power_right_monotone.html)

### 3.800 `thm_ordinal_power_left_monotone` — If a <= b, then a^c <= b^c (Theorem)

- **Identifier:** `thm_ordinal_power_left_monotone` (entry `3.800`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶((a⊆b)⟶(OrdPow(a,c)⊆OrdPow(b,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(([a@Class.Expression]⊆[b@Class.Expression])⟶(OrdPow([a@Class.Expression],[c@Class.Expression])⊆OrdPow([b@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (5013 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_power, def_successor, def_ordinal_iteration, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `5013 (expanded: 43379695350455)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_left_monotone.html](../MKTD1A/theorems/thm_ordinal_power_left_monotone.html)

### 3.801 `thm_ordinal_power_left_cancellation` — If a > 1 and a^b = a^c, then b = c (Theorem)

- **Identifier:** `thm_ordinal_power_left_cancellation` (entry `3.801`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶(((∅∪{∅})∈a)⟶((OrdPow(a,b)=OrdPow(a,c))⟶(b=c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(((∅∪{∅})∈[a@Class.Expression])⟶((OrdPow([a@Class.Expression],[b@Class.Expression])=OrdPow([a@Class.Expression],[c@Class.Expression]))⟶([b@Class.Expression]=[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (927 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_power, def_successor, def_ordinal_iteration, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `927 (expanded: 90718822615698)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_left_cancellation.html](../MKTD1A/theorems/thm_ordinal_power_left_cancellation.html)

### 3.802 `thm_ordinal_power_contains_exponent` — If a > 1, then b <= a^b (Theorem)

- **Identifier:** `thm_ordinal_power_contains_exponent` (entry `3.802`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(((∅∪{∅})∈a)⟶(b⊆OrdPow(a,b)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(((∅∪{∅})∈[a@Class.Expression])⟶([b@Class.Expression]⊆OrdPow([a@Class.Expression],[b@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (6258 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_power, def_successor, def_ordinal_iteration, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `6258 (expanded: 137223891796406)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_contains_exponent.html](../MKTD1A/theorems/thm_ordinal_power_contains_exponent.html)

### 3.803 `thm_ordinal_power_of_sum` — a^(b + c) = a^b a^c (Theorem)

- **Identifier:** `thm_ordinal_power_of_sum` (entry `3.803`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶(OrdPow(a,OrdSum(b,c))=OrdProd(OrdPow(a,b),OrdPow(a,c)))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(OrdPow([a@Class.Expression],OrdSum([b@Class.Expression],[c@Class.Expression]))=OrdProd(OrdPow([a@Class.Expression],[b@Class.Expression]),OrdPow([a@Class.Expression],[c@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (36352 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_power, def_successor, def_ordinal_iteration, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `36352 (expanded: 507843591651665)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_of_sum.html](../MKTD1A/theorems/thm_ordinal_power_of_sum.html)

### 3.804 `thm_ordinal_power_of_product` — a^(b c) = (a^b)^c (Theorem)

- **Identifier:** `thm_ordinal_power_of_product` (entry `3.804`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)∀(c:Class)((((a∈ON)∧(b∈ON))∧(c∈ON))⟶(OrdPow(a,OrdProd(b,c))=OrdPow(OrdPow(a,b),c))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])∀([c@Variable]:[Class@Type])(((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))∧([c@Class.Expression]∈ON))⟶(OrdPow([a@Class.Expression],OrdProd([b@Class.Expression],[c@Class.Expression]))=OrdPow(OrdPow([a@Class.Expression],[b@Class.Expression]),[c@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (26048 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_verum, axm_prop_iff_forward, axm_regularity, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_is_set, def_subclass, def_universal_class, def_class_eq, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_ordinal_power, def_successor, def_ordinal_iteration, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `26048 (expanded: 1287843224408946)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_of_product.html](../MKTD1A/theorems/thm_ordinal_power_of_product.html)

### 3.805 `thm_ordinal_power_is_limit` — a^b is a limit if a > 1 and b > 0 is a limit (Theorem)

- **Identifier:** `thm_ordinal_power_is_limit` (entry `3.805`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a∈ON)∧(b∈ON))⟶(isLimitOrd(b)⟶((∅∈b)⟶(((∅∪{∅})∈a)⟶isLimitOrd(OrdPow(a,b)))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression]∈ON)∧([b@Class.Expression]∈ON))⟶(isLimitOrd([b@Class.Expression])⟶((∅∈[b@Class.Expression])⟶(((∅∪{∅})∈[a@Class.Expression])⟶isLimitOrd(OrdPow([a@Class.Expression],[b@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (9625 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_equal_elements, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_verum, axm_regularity, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_successor, def_subclass, def_class_eq, def_limit_ordinal, def_class_of_ordinals, def_is_set, def_ordinal_power, def_ordinal_iteration, def_ordinal_iteration_solution, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_ordinal_class, def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_set2, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_domain_restriction, def_graph_agreement, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_unary_intersection, def_injective, def_family_equality, def_family_equality_over, def_is_singleton, def_ordinal_iteration_step, def_ordinal_power_map, def_ordinal_product, def_ordinal_product_map, def_ordinal_sum, def_ordinal_successor_map`
- **Pedestal Prf Nodes:** `9625 (expanded: 203860783340061)`
- **Standalone Certificate:** [proofs/thm_ordinal_power_is_limit.html](../MKTD1A/theorems/thm_ordinal_power_is_limit.html)

### 3.806 `thm_class_injects_into_sum` — A injects into A + B (Theorem)

- **Identifier:** `thm_class_injects_into_sum` (entry `3.806`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(A≼ClassSum(A,B)))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])([A@Class.Expression]≼ClassSum([A@Class.Expression],[B@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (17729 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product`
- **Pedestal Prf Nodes:** `17729 (expanded: 129357139)`
- **Standalone Certificate:** [proofs/thm_class_injects_into_sum.html](../MKTD1A/theorems/thm_class_injects_into_sum.html)

### 3.807 `thm_union_injects_into_sum` — The union of two classes injects into their disjoint sum (Theorem)

- **Identifier:** `thm_union_injects_into_sum` (entry `3.807`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A∪B)≼ClassSum(A,B)))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression]∪[B@Class.Expression])≼ClassSum([A@Class.Expression],[B@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (27739 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product`
- **Pedestal Prf Nodes:** `27739 (expanded: 143769853)`
- **Standalone Certificate:** [proofs/thm_union_injects_into_sum.html](../MKTD1A/theorems/thm_union_injects_into_sum.html)

### 3.808 `thm_class_product_distributive` — Multiplication of cardinalities distributes over addition (Theorem)

- **Identifier:** `thm_class_product_distributive` (entry `3.808`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)∀(C:Class)(|ClassProduct(A,ClassSum(B,C))|=|ClassSum(ClassProduct(A,B),ClassProduct(A,C))|))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])∀([C@Variable]:[Class@Type])(|ClassProduct([A@Class.Expression],ClassSum([B@Class.Expression],[C@Class.Expression]))|=|ClassSum(ClassProduct([A@Class.Expression],[B@Class.Expression]),ClassProduct([A@Class.Expression],[C@Class.Expression]))|))`
- **Proof Term:** `PForaR_prf (...)  (122 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_class_eq, def_subclass, def_cardinality, def_is_set, def_binary_intersection, def_unary_intersection, def_card_less_eq, def_class_map, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective, def_class_sum, def_class_product`
- **Pedestal Prf Nodes:** `122 (expanded: 1456279868)`
- **Standalone Certificate:** [proofs/thm_class_product_distributive.html](../MKTD1A/theorems/thm_class_product_distributive.html)

### 3.809 `thm_universal_class_is_tight` — The universal class is tight (Theorem)

- **Identifier:** `thm_universal_class_is_tight` (entry `3.809`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isTight(V)`
- **Schema of Types (Unicode):** `isTight(V)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (2495 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_heredity, axm_prop_verum, axm_prop_neg_elim, axm_prop_excluded_middle, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_global_choice, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_tight_class, def_card_less, def_card_less_eq, def_is_set, def_universal_class, def_class_eq, def_subclass, def_is_set_valued, def_class_function, def_class_map, def_big_domain, def_is_proper_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_at_most_one, def_injective, def_family, def_has_concentrated_values, def_exists_unique, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_recursion_solution, def_set_function, def_recursion_law, def_transfinite_approximation, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_graph_agreement, def_cardinality, def_unary_intersection, def_family_equality, def_family_equality_over, def_is_singleton`
- **Pedestal Prf Nodes:** `2495 (expanded: 96532766544)`
- **Standalone Certificate:** [proofs/thm_universal_class_is_tight.html](../MKTD1A/theorems/thm_universal_class_is_tight.html)

### 3.810 `thm_m_bisimulation` — Coinduction: a bisimulation on an M-type relates only equal trees (Theorem)

- **Identifier:** `thm_m_bisimulation` (entry `3.810`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(R:Class)((∀(t:Class)∀(u:Class)(((t,u)∈R)⟶((t∈MType(F))∧((u∈MType(F))∧((t(∅)=u(∅))∧∀(b∈F(t(∅)))((MTail(t,(t(∅),b)),MTail(u,(u(∅),b)))∈R))))))⟶∀(t:Class)∀(u:Class)(((t,u)∈R)⟶(t=u))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])((∀([t@Variable]:[Class@Type])∀([u@Variable]:[Class@Type])((([t@Class.Expression],[u@Class.Expression])∈[R@Class.Expression])⟶(([t@Class.Expression]∈MType([F@Class.Expression]))∧(([u@Class.Expression]∈MType([F@Class.Expression]))∧(([t@Class.Expression](∅)=[u@Class.Expression](∅))∧∀(b∈[F@Class.Expression]([t@Class.Expression](∅)))((MTail([t@Class.Expression],([t@Class.Expression](∅),[b@Class.Expression])),MTail([u@Class.Expression],([u@Class.Expression](∅),[b@Class.Expression])))∈[R@Class.Expression]))))))⟶∀([t@Variable]:[Class@Type])∀([u@Variable]:[Class@Type])((([t@Class.Expression],[u@Class.Expression])∈[R@Class.Expression])⟶([t@Class.Expression]=[u@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (54693 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_regularity, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set, def_m_type, def_pure_graph, def_m_invariant, def_m_paths, def_m_keys_enabled, def_big_domain, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_family, def_class_function, def_set_function, def_is_set_valued, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_m_tail`
- **Pedestal Prf Nodes:** `54693 (expanded: 114352357)`
- **Standalone Certificate:** [proofs/thm_m_bisimulation.html](../MKTD1A/theorems/thm_m_bisimulation.html)

### 3.812 `thm_m_corecursion` — Existence of corecursion into an M-type whose fibres are sets (Theorem)

- **Identifier:** `thm_m_corecursion` (entry `3.812`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(X:Class)∀(a:Class)∀(s:Class)(((F set-valued)∧∀(x∈X)((a(x)∈Dom(F))∧∀(b∈F(a(x)))(s(x)(b)∈X)))⟶∃(H:Class)(((H class-function)∧(Dom(H)=X))∧MCoalgHom(F,X,a,s,H))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])((([F@Class.Expression] set-valued)∧∀(x∈[X@Class.Expression])(([a@Class.Expression]([x@Class.Expression])∈Dom([F@Class.Expression]))∧∀(b∈[F@Class.Expression]([a@Class.Expression]([x@Class.Expression])))([s@Class.Expression]([x@Class.Expression])([b@Class.Expression])∈[X@Class.Expression])))⟶∃([H@Variable]:[Class@Type])((([H@Class.Expression] class-function)∧(Dom([H@Class.Expression])=[X@Class.Expression]))∧MCoalgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[s@Class.Expression],[H@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (35366419 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_equal_elements, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation_intro, axm_size_limitation_elim`
- **Definitions Used:** `def_class_function, def_family, def_has_concentrated_values, def_is_set, def_big_domain, def_class_eq, def_subclass, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_is_set_valued, def_pure_graph, def_m_coalgebra_hom, def_m_type, def_m_invariant, def_m_paths, def_m_tail, def_set_function, def_m_keys_enabled, def_card_less, def_card_less_eq, def_class_map, def_set_valued_domain, def_relational_image, def_set_valued_range, def_cardinality, def_binary_intersection, def_unary_intersection, def_injective, def_class_of_ordinals, def_ordinal_class`
- **Pedestal Prf Nodes:** `35366419 (expanded: 93903291452)`
- **Standalone Certificate:** [proofs/thm_m_corecursion.html](../MKTD1A/theorems/thm_m_corecursion.html)

### 3.813 `thm_m_corecursion_unique` — Uniqueness of corecursion into an M-type (Theorem)

- **Identifier:** `thm_m_corecursion_unique` (entry `3.813`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(X:Class)∀(a:Class)∀(s:Class)∀(H:Class)∀(G:Class)((MCoalgHom(F,X,a,s,H)∧MCoalgHom(F,X,a,s,G))⟶FamEqOver(H,G,X)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([G@Variable]:[Class@Type])((MCoalgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[s@Class.Expression],[H@Class.Expression])∧MCoalgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[s@Class.Expression],[G@Class.Expression]))⟶FamEqOver([H@Class.Expression],[G@Class.Expression],[X@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (80 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_regularity, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle`
- **Definitions Used:** `def_family_equality_over, def_class_eq, def_subclass, def_is_set, def_m_type, def_pure_graph, def_m_invariant, def_m_paths, def_m_keys_enabled, def_big_domain, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_family, def_class_function, def_set_function, def_is_set_valued, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_m_tail, def_m_coalgebra_hom`
- **Pedestal Prf Nodes:** `80 (expanded: 332932214)`
- **Standalone Certificate:** [proofs/thm_m_corecursion_unique.html](../MKTD1A/theorems/thm_m_corecursion_unique.html)

### 3.815 `thm_set1_singleton` — The ordinal one is the singleton of the empty set (Theorem)

- **Identifier:** `thm_set1_singleton` (entry `3.815`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(set1={set0})`
- **Schema of Types (Unicode):** `(set1={set0})`
- **Proof Term:** `PAlias_prf ("use") (...)  (3088 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_prop_iff_backward, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_set1, def_successor, def_set0, def_singleton_set, def_is_set, def_binary_union, def_empty_set`
- **Pedestal Prf Nodes:** `3088 (expanded: 20354)`
- **Standalone Certificate:** [proofs/thm_set1_singleton.html](../MKTD1A/theorems/thm_set1_singleton.html)

### 3.816 `thm_set2_pair` — The ordinal two is the pair of zero and one (Theorem)

- **Identifier:** `thm_set2_pair` (entry `3.816`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(set2={set0,set1})`
- **Schema of Types (Unicode):** `(set2={set0,set1})`
- **Proof Term:** `PAlias_prf ("use") (...)  (15183 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_prop_iff_backward, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_is_set, def_binary_union, def_empty_set, def_unordered_pair`
- **Pedestal Prf Nodes:** `15183 (expanded: 71551)`
- **Standalone Certificate:** [proofs/thm_set2_pair.html](../MKTD1A/theorems/thm_set2_pair.html)

### 3.817 `thm_numeral_tags_distinct` — The three Dunaev pair tags are pairwise distinct (Theorem)

- **Identifier:** `thm_numeral_tags_distinct` (entry `3.817`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((¬(set0=set1))∧((¬(set0=set2))∧¬(set1=set2)))`
- **Schema of Types (Unicode):** `((¬(set0=set1))∧((¬(set0=set2))∧¬(set1=set2)))`
- **Proof Term:** `PConjR_prf (..., ...)  (37394 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_neg_elim, axm_prop_disj_elim, axm_pair_set, axm_prop_verum, axm_equal_elements, axm_regularity`
- **Definitions Used:** `def_class_eq, def_empty_set, def_subclass, def_is_set, def_singleton_set, def_set0, def_set1, def_successor, def_binary_union, def_unordered_pair, def_set2, def_universal_class, def_pairful_class, def_power_class`
- **Pedestal Prf Nodes:** `37394 (expanded: 137747)`
- **Standalone Certificate:** [proofs/thm_numeral_tags_distinct.html](../MKTD1A/theorems/thm_numeral_tags_distinct.html)

## 4. Metalogical Laws (4.01-4.05) (4.01-4.05)

Explicit substitution, context encoding, co-necessitation, and reflected comprehension.

### 4.05 `thm_reduced_var_subst_laws` — Hit, miss, self and diagonal laws of SubstVar(t, x, v) (Theorem)

- **Identifier:** `thm_reduced_var_subst_laws` (entry `4.05`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((∀(t:Class)∀(x:Class)∀(v:Class)(((v=x)⟶(SubstVar(t,x,v)=t))∧((¬(v=x))⟶(SubstVar(t,x,v)=v))))∧((∀(x:Class)∀(v:Class)(SubstVar(x,x,v)=v))∧∀(a:Class)∀(x:Class)(SubstVar(a,x,x)=a)))`
- **Schema of Types (Unicode):** `((∀([t@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([v@Variable]:[Class@Type])((([v@Class.Expression]=[x@Class.Expression])⟶(SubstVar([t@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[t@Class.Expression]))∧((¬([v@Class.Expression]=[x@Class.Expression]))⟶(SubstVar([t@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[v@Class.Expression]))))∧((∀([x@Variable]:[Class@Type])∀([v@Variable]:[Class@Type])(SubstVar([x@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[v@Class.Expression]))∧∀([a@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])(SubstVar([a@Class.Expression],[x@Class.Expression],[x@Class.Expression])=[a@Class.Expression])))`
- **Proof Term:** `PConjR_prf (..., ...)  (2826 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_excluded_middle`
- **Definitions Used:** `def_reduced_var_subst, def_class_eq, def_subclass, def_is_set`
- **Pedestal Prf Nodes:** `2826 (expanded: 4324)`
- **Pedestal Note:** Pedestal theorem thm_reduced_var_subst_laws, for arbitrary classes: the hit law (v = x) -> (SubstVar(t, x, v) = t), the miss law (~(v = x)) -> (SubstVar(t, x, v) = v), SubstVar(x, x, v) = v and SubstVar(a, x, x) = a.
- **Standalone Certificate:** [proofs/thm_reduced_var_subst_laws.html](../MKTD1A/theorems/thm_reduced_var_subst_laws.html)

## 5. Incompleteness-Related Statements (5.01-5.32) (5.01-5.32)

Formalized Löb's theorem and Gödel's second incompleteness theorem.

### 5.28 `thm_code_of_variable_x` — The code of a variable, written out (Theorem)

- **Identifier:** `thm_code_of_variable_x` (entry `5.28`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(Enc(‹x›)=(set8,Bits0111(Bits1000(∅))))`
- **Schema of Types (Unicode):** `(Enc(‹[x@Class.Expression]›)=(set8,Bits0111(Bits1000(∅))))`
- **Proof Term:** `PEncAx_prf  (1 pedestal proof node)`
- **Axioms Used:** `axm_enc_variable`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/thm_code_of_variable_x.html](../MKTD1A/theorems/thm_code_of_variable_x.html)

### 5.29 `thm_code_of_no_self_member` — The code of a formula with a binder, by the code of its variable (Theorem)

- **Identifier:** `thm_code_of_no_self_member` (entry `5.29`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(Enc(‹∀(x:Class)¬(x∈x)›)=(set10,(Enc(‹x›),(set2,(set7,(Enc(‹x›),Enc(‹x›)))))))`
- **Schema of Types (Unicode):** `(Enc(‹∀([x@Variable]:[Class@Type])¬([x@Class.Expression]∈[x@Class.Expression])›)=(set10,(Enc(‹[x@Class.Expression]›),(set2,(set7,(Enc(‹[x@Class.Expression]›),Enc(‹[x@Class.Expression]›)))))))`
- **Proof Term:** `PAlias_prf ("use") (...)  (1956 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_prop_iff_backward, axm_enc_bot, axm_enc_forall, axm_comprehension_intro, axm_comprehension_elim, axm_enc_neg, axm_enc_in`
- **Definitions Used:** `def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_is_set, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union`
- **Pedestal Prf Nodes:** `1956 (expanded: 3489085)`
- **Standalone Certificate:** [proofs/thm_code_of_no_self_member.html](../MKTD1A/theorems/thm_code_of_no_self_member.html)

### 5.30 `thm_code_of_no_self_member_is_formula_code` — The code of a formula with a binder is a member of FormulaCodes (Theorem)

- **Identifier:** `thm_code_of_no_self_member_is_formula_code` (entry `5.30`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(Enc(‹∀(x:Class)¬(x∈x)›)∈FormulaCodes)`
- **Schema of Types (Unicode):** `(Enc(‹∀([x@Variable]:[Class@Type])¬([x@Class.Expression]∈[x@Class.Expression])›)∈FormulaCodes)`
- **Proof Term:** `PAlias_prf ("use") (...)  (28635 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_equal_elements, axm_prop_iff_intro, axm_enc_bot, axm_enc_forall, axm_comprehension_intro, axm_comprehension_elim, axm_enc_variable, axm_enc_neg, axm_enc_in, axm_heredity, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_class_eq, def_subclass, def_dunaev_ordered_pair, def_mark, def_is_set, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_binary_closed, def_formula_binder_closed, def_syntax_closed, def_unary_closed, def_term_codes, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_set8, def_set7, def_set6, def_set5, def_set4, def_set3, def_formula_codes, def_set9, def_connective_closed, def_set25, def_set24, def_set23, def_set22, def_set21, def_set20, def_set19, def_set18, def_set17, def_set16, def_set15, def_set14, def_set13, def_set12, def_set11, def_set10, def_set26, def_ternary_closed, def_atom_closed, def_argument_codes, def_term_binder_closed, def_list_closed, def_variable_codes, def_bits_0111, def_bits_11, def_bit_1, def_bits_01, def_bit_0, def_bits_1000, def_bits_00, def_bits_10, def_one_bit_longer, def_name_closed, def_name_codes`
- **Pedestal Prf Nodes:** `28635 (expanded: 537991638)`
- **Standalone Certificate:** [proofs/thm_code_of_no_self_member_is_formula_code.html](../MKTD1A/theorems/thm_code_of_no_self_member_is_formula_code.html)

### 5.31 `thm_loeb` — Löb's theorem (Theorem)

- **Identifier:** `thm_loeb` (entry `5.31`, kind: `Theorem`, status: `Postulated (Unchecked Pedestal Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)(ℱ,[]⊢‹(𝒯,[]⊢‹(𝒯,[]⊢𝛗)⟶⟦𝛗⟧›)⟶(𝒯,[]⊢𝛗)›))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])(ℱ,[]⊢‹(𝒯,[]⊢‹(𝒯,[]⊢[𝛗@Fm.Expression])⟶⟦[𝛗@Fm.Expression]⟧›)⟶(𝒯,[]⊢[𝛗@Fm.Expression])›))`
- **Proof Term:** `PPedestalDef_prf ("thm_loeb")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: thm_loeb (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Not derived: the pedestal accepts this statement as an unchecked postulate of the same name, and every entry that uses it shows Depends on Unchecked. Stated in ℱ (#8194): it says that Löb's theorem holds for the r.e. base theory 𝒯. It is not a derivation in 𝒯 itself: 𝒯 has no derivability conditions D1-D3 for Holds(𝒯, .), and without them the statement read in 𝒯 is false in some structure. In the model it is true because replacing every Holds(𝒯, .) by ⊤ maps 𝒯-derivations to 𝒯-derivations (docs/reference/models/mktd1_model.tex). An informal outline, not connected to the pedestal, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/thm_loeb.html](../MKTD1A/theorems/thm_loeb.html)

### 5.32 `thm_second_incompleteness` — Gödel's second incompleteness theorem (Theorem)

- **Identifier:** `thm_second_incompleteness` (entry `5.32`, kind: `Theorem`, status: `Postulated (Unchecked Pedestal Schema, Not Derived)`)
- **Formula (Unicode):** `(ℱ,[]⊢‹(¬(𝒯,[]⊢‹⊥›))⟶¬(𝒯,[]⊢‹¬(𝒯,[]⊢‹⊥›)›)›)`
- **Schema of Types (Unicode):** `(ℱ,[]⊢‹(¬(𝒯,[]⊢‹⊥›))⟶¬(𝒯,[]⊢‹¬(𝒯,[]⊢‹⊥›)›)›)`
- **Proof Term:** `PPedestalDef_prf ("thm_second_incompleteness")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: thm_second_incompleteness (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Not derived: the pedestal accepts this statement as an unchecked postulate of the same name, and it depends on thm_loeb. It is about the r.e. base theory 𝒯 and is stated in ℱ, as thm_loeb (#8194, 2026-12-05); it does not apply to ℱ, which is not r.e. An informal outline, not connected to the pedestal, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/thm_second_incompleteness.html](../MKTD1A/theorems/thm_second_incompleteness.html)

