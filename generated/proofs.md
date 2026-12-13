<!-- AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND.
     Source files: set_theory_prover/program/newchecker.ML,
                   set_theory_prover/program/types/typetheory.ML,
                   set_theory_prover/program/types/foundations.ML,
                   set_theory_prover/program/types/entries.ML
     Generator:    set_theory_prover/program/site/MKTD1_html_generator.ML
     Regenerate:   cd /botworkspace/set_theory_prover/program && poly -q --use export_MKTD1.ML
-->

# Obelisk Proof Assistant — Theorems & Inference Rules Gallery (MKTD1-system)

Agent-friendly Markdown edition of all 119 kernel theorems and inference rules in `MKTD1-system`.

- **Machine-Readable JSON Database:** [theory_db.json](theory_db.json)
- **MKTD3-system Formulas-as-Types Markdown:** [MKTD3_library.md](MKTD3_library.md)
- **MKTD3-system JSON Database:** [MKTD3_library.json](MKTD3_library.json)
- **Plain-Text Specification:** [MKTD1_entries.txt](MKTD1_entries.txt)

## 1. Propositional Logic (1.01-1.18) (1.01-1.18)

Classical propositional calculus axioms (A01-A13), each one closed statement over formulas, and Modus Ponens.

### 1.17 `rul_modus_ponens` — Modus Ponens (Inference Rule)

- **Identifier:** `rul_modus_ponens` (entry `1.17`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛂⟧, (⟦𝛂⟧⟶⟦𝛃⟧) ─── ⟦𝛃⟧)`
- **Schema of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧, (⟦[𝛂@Fm.Expression]⟧⟶⟦[𝛃@Fm.Expression]⟧) ─── ⟦[𝛃@Fm.Expression]⟧)`
- **Proof Term:** `inference rule; kernel proof node: PMP_prf (..., ...)`
- **Judgements:** `[(𝛂:Fm), (𝛃:Fm)]`
- **Standalone Certificate:** [proofs/rul_modus_ponens.html](../MKTD1/rules/rul_modus_ponens.html)

### 1.18 `thm_iff_conjunction` — Biconditional as a conjunction of implications (Theorem)

- **Identifier:** `thm_iff_conjunction` (entry `1.18`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((⟦𝛂⟧⟷⟦𝛃⟧)⟷((⟦𝛂⟧⟶⟦𝛃⟧)∧(⟦𝛃⟧⟶⟦𝛂⟧)))`
- **Schema of Types (Unicode):** `((⟦[𝛂@Fm.Expression]⟧⟷⟦[𝛃@Fm.Expression]⟧)⟷((⟦[𝛂@Fm.Expression]⟧⟶⟦[𝛃@Fm.Expression]⟧)∧(⟦[𝛃@Fm.Expression]⟧⟶⟦[𝛂@Fm.Expression]⟧)))`
- **Proof Term:** `PMP_prf (..., ...)  (62 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_iff_backward`
- **Definitions Used:** `(none)`
- **Kernel Prf Nodes:** `62`
- **Judgements:** `[(𝛂:Fm), (𝛃:Fm)]`
- **Kernel Note:** Proved from axm_prop_iff_forward, axm_prop_iff_backward and axm_prop_iff_intro (the biconditional itself is given by these three axioms, which use implication only): the biconditional (⟦𝛂⟧ ⟷ ⟦𝛃⟧) is equivalent to the conjunction of mutual implications ((⟦𝛂⟧ ⟶ ⟦𝛃⟧) ∧ (⟦𝛃⟧ ⟶ ⟦𝛂⟧)).
- **Standalone Certificate:** [proofs/thm_iff_conjunction.html](../MKTD1/theorems/thm_iff_conjunction.html)

## 2. Predicate Logic (2.01-2.08) (2.01-2.08)

Quantifier instantiation, uniqueness quantifiers, variable-binding abstraction rules, and non-empty discourse domain over Classes in MKTD1-theory.

### 2.02 `rul_forall_instantiation` — Forall Instantiation (Inference Rule)

- **Identifier:** `rul_forall_instantiation` (entry `2.02`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((⟦𝛗[t/x]⟧⟶⟦𝛃⟧) ─── ((∀(⦃x⦄:⟦X⟧)⟦𝛗⟧)⟶⟦𝛃⟧))`
- **Schema of Types (Unicode):** `((⟦[𝛗@Fm.Expression][[t@Term.Expression]/[x@Variable.Expression]]⟧⟶⟦[𝛃@Fm.Expression]⟧) ─── ((∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛗@Fm.Expression]⟧)⟶⟦[𝛃@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PForaL_prf (...)`
- **Judgements:** `[(t:X.Expression), (X:Type), (x:Variable), (𝛗:Fm)]`
- **Side Condition:** `Fm.FFI((t:X.Expression),x,𝛗)`
- **Kernel Note:** Kernel rule ForaL (the sequent left rule), shown for theorems: from a derivation of 𝛗[t/x] ⟶ 𝛃 derive (∀(x:X)𝛗) ⟶ 𝛃. Until 2026-12-05 shown as the premise-free Hilbert-style schema of Universal Instantiation ((∀(x:X)𝛗) ⟶ 𝛗[t/x], i.e., ((forall (x:X) phi) -> phi[t/x])) with substitution side condition Fm.FFI((t:X.Expression), x, 𝛗).
- **Standalone Certificate:** [proofs/rul_forall_instantiation.html](../MKTD1/rules/rul_forall_instantiation.html)

### 2.03 `rul_exists_instantiation` — Exists Introduction (Inference Rule)

- **Identifier:** `rul_exists_instantiation` (entry `2.03`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛗[t/x]⟧ ─── (∃(⦃x⦄:⟦X⟧)⟦𝛗⟧))`
- **Schema of Types (Unicode):** `(⟦[𝛗@Fm.Expression][[t@Term.Expression]/[x@Variable.Expression]]⟧ ─── (∃([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛗@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PExisR_prf (...)`
- **Judgements:** `[(t:X.Expression), (X:Type), (x:Variable), (𝛗:Fm)]`
- **Side Condition:** `Fm.FFI((t:X.Expression),x,𝛗)`
- **Kernel Note:** Kernel rule ExisR (the sequent right rule): from a derivation of 𝛗[t/x] derive ∃(x:X)𝛗. Until 2026-12-05 shown as the premise-free Hilbert-style schema of Existential Introduction (𝛗[t/x] ⟶ (∃(x:X)𝛗), i.e., (phi[t/x] -> (exists (x:X) phi))) with substitution side condition Fm.FFI((t:X.Expression), x, 𝛗). Dual to Universal Instantiation.
- **Standalone Certificate:** [proofs/rul_exists_instantiation.html](../MKTD1/rules/rul_exists_instantiation.html)

### 2.04 `rul_forall_abstraction` — Forall Abstraction (Inference Rule)

- **Identifier:** `rul_forall_abstraction` (entry `2.04`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((⟦𝛃⟧⟶⟦𝛂⟧) ─── (⟦𝛃⟧⟶∀(⦃x⦄:⟦X⟧)⟦𝛂⟧))`
- **Schema of Types (Unicode):** `((⟦[𝛃@Fm.Expression]⟧⟶⟦[𝛂@Fm.Expression]⟧) ─── (⟦[𝛃@Fm.Expression]⟧⟶∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PForaR_prf (...)`
- **Judgements:** `[(X:Type), (x:Variable), (𝛂:Fm), (𝛃:Fm)]`
- **Side Condition:** `NFV(X,x,(𝛃:Fm)) ∧ (¬Ctx.IFV(x,C))`
- **Kernel Note:** Bernays' first quantifier rule, stated for theorems (empty context C = []); the second side condition is for the kernel rule with a context C.
- **Standalone Certificate:** [proofs/rul_forall_abstraction.html](../MKTD1/rules/rul_forall_abstraction.html)

### 2.05 `rul_exists_abstraction` — Exists Abstraction (Inference Rule)

- **Identifier:** `rul_exists_abstraction` (entry `2.05`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((⟦𝛂⟧⟶⟦𝛃⟧) ─── ((∃(⦃x⦄:⟦X⟧)⟦𝛂⟧)⟶⟦𝛃⟧))`
- **Schema of Types (Unicode):** `((⟦[𝛂@Fm.Expression]⟧⟶⟦[𝛃@Fm.Expression]⟧) ─── ((∃([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧)⟶⟦[𝛃@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PExisL_prf (...)`
- **Judgements:** `[(X:Type), (x:Variable), (𝛂:Fm), (𝛃:Fm)]`
- **Side Condition:** `NFV(X,x,(𝛃:Fm)) ∧ (¬Ctx.IFV(x,C))`
- **Kernel Note:** Bernays' second quantifier rule, stated for theorems (empty context C = []); the second side condition is for the kernel rule with a context C.
- **Standalone Certificate:** [proofs/rul_exists_abstraction.html](../MKTD1/rules/rul_exists_abstraction.html)

### 2.06 `rul_generalisation` — Generalisation (admissible rule) (Inference Rule)

- **Identifier:** `rul_generalisation` (entry `2.06`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛂⟧ ─── (∀(⦃x⦄:⟦X⟧)⟦𝛂⟧))`
- **Schema of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧ ─── (∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PForaR_prf (...)`
- **Judgements:** `[(x:Variable), (X:Type), (𝛂:Fm)]`
- **Kernel Note:** Stated for theorems (empty context, where ¬Ctx.IFV(x, []) holds trivially). It is derivable from axm_prop_verum and rul_forall_abstraction with 𝛃 := ⊤. For a non-empty context C see axm_meta_generalisation, which requires ¬Ctx.IFV(v, C).
- **Standalone Certificate:** [proofs/rul_generalisation.html](../MKTD1/rules/rul_generalisation.html)

## 3. Set/Class-Theoretic Foundations (3.01-3.215) (3.01-3.215)

Impredicative Morse-Kelley (MKTD1-theory) class comprehension, sethood, ordinals, Dunaev pairs, cardinals, universes, and reflection.

### 3.07 `thm_empty_set_is_subclass` — Example: “The empty class is a subclass of any class” statement (Theorem)

- **Identifier:** `thm_empty_set_is_subclass` (entry `3.07`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(∅⊆X))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(∅⊆[X@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (153 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_ex_falso`
- **Definitions Used:** `def_empty_set, def_subclass`
- **Kernel Prf Nodes:** `153`
- **Kernel Note:** Derived theorem in MKTD1 from def_subclass, def_empty_set, and axm_prop_ex_falso; checked in MKTD3 as thm_26_emptyset_is_subclass and thm_95_emptyset_subset_all.
- **Standalone Certificate:** [proofs/thm_empty_set_is_subclass.html](../MKTD1/theorems/thm_empty_set_is_subclass.html)

### 3.10 `thm_extensionality` — “Extensionality” (Theorem)

- **Identifier:** `thm_extensionality` (entry `3.10`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((∀(z:Class)((z∈X)⟷(z∈Y)))⟶(X=Y)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈[X@Class.Expression])⟷([z@Class.Expression]∈[Y@Class.Expression])))⟶([X@Class.Expression]=[Y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (225 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward`
- **Definitions Used:** `def_class_eq, def_subclass`
- **Kernel Prf Nodes:** `225`
- **Kernel Note:** Derived from the definition of class equality, (A = B) ⟷ ((A ⊆ B) ∧ (B ⊆ A)), and def_subclass. Its converse is axm_left_in_sound.
- **Standalone Certificate:** [proofs/thm_extensionality.html](../MKTD1/theorems/thm_extensionality.html)

### 3.11 `thm_intensionality` — “Intensionality”(admissible) (Theorem)

- **Identifier:** `thm_intensionality` (entry `3.11`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)(((X set)∧(Y set))⟶((∀(W:Class)((X∈W)⟷(Y∈W)))⟶(X=Y))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((([X@Class.Expression] set)∧([Y@Class.Expression] set))⟶((∀([W@Variable]:[Class@Type])(([X@Class.Expression]∈[W@Class.Expression])⟷([Y@Class.Expression]∈[W@Class.Expression])))⟶([X@Class.Expression]=[Y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (433 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension`
- **Definitions Used:** `def_subclass, def_class_eq`
- **Kernel Prf Nodes:** `433`
- **Kernel Note:** Take W := {u | u = X}. X is a set, so X ∈ W; hence Y ∈ W, that is Y = X.
- **Standalone Certificate:** [proofs/thm_intensionality.html](../MKTD1/theorems/thm_intensionality.html)

### 3.19 `thm_ordinals_is_ordinal` — The class of all ordinals is an ordinal class (Theorem)

- **Identifier:** `thm_ordinals_is_ordinal` (entry `3.19`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ord(On)`
- **Schema of Types (Unicode):** `Ord(On)`
- **Proof Term:** `PMP_prf (..., ...)  (845 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension`
- **Definitions Used:** `def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass`
- **Kernel Prf Nodes:** `845`
- **Kernel Note:** Kernel proof term (thm_on_is_ordinal and thm_on_is_transitive : Thm); combined with thm_not_in_self, this directly yields the Burali-Forti properness theorem (thm_burali_forti_on_proper : Proper(On)).
- **Standalone Certificate:** [proofs/thm_ordinals_is_ordinal.html](../MKTD1/theorems/thm_ordinals_is_ordinal.html)

### 3.37 `thm_simple_conditional_true` — simple_if at true (polymorphic non-dependent conditional over Type) (Theorem)

- **Identifier:** `thm_simple_conditional_true` (entry `3.37`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(⟦IF ⊤ THEN A ELSE B FI⟧=A))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(⟦IF ⊤ THEN [A@Class.Expression] ELSE [B@Class.Expression] FI⟧=[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (559 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_verum`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `559`
- **Kernel Note:** The polymorphic conditional simple_if(T, b, t1, t2) on the elements of a type T: in MKTD1 a type is a class and Bool is {⊤, ⊥}, so its computation rules are those of the class conditional def_class_conditional. This is the rule for b = ⊤ (the rule for b = ⊥ is thm_simple_conditional_false), derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_simple_conditional_true.html](../MKTD1/theorems/thm_simple_conditional_true.html)

### 3.38 `thm_simple_conditional_false` — simple_if at false (polymorphic non-dependent conditional over Type) (Theorem)

- **Identifier:** `thm_simple_conditional_false` (entry `3.38`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(⟦IF ⊥ THEN A ELSE B FI⟧=B))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(⟦IF ⊥ THEN [A@Class.Expression] ELSE [B@Class.Expression] FI⟧=[B@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (560 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `560`
- **Kernel Note:** The second computation rule of the polymorphic conditional (the first is thm_simple_conditional_true): with b = ⊥ the conditional selects its second branch; derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_simple_conditional_false.html](../MKTD1/theorems/thm_simple_conditional_false.html)

### 3.39 `thm_dependent_conditional_true` — if_dep at true (dependent conditional over (Bool → Type)) (Theorem)

- **Identifier:** `thm_dependent_conditional_true` (entry `3.39`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(y:Class)∀(X:Class)∀(Y:Class)((x∈X)⟶(⟦IF ⊤ THEN x ELSE y FI⟧∈⟦IF ⊤ THEN X ELSE Y FI⟧)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([x@Class.Expression]∈[X@Class.Expression])⟶(⟦IF ⊤ THEN [x@Class.Expression] ELSE [y@Class.Expression] FI⟧∈⟦IF ⊤ THEN [X@Class.Expression] ELSE [Y@Class.Expression] FI⟧)))`
- **Proof Term:** `PForaR_prf (...)  (2594 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_verum, axm_right_in_sound, axm_left_in_sound, axm_prop_iff_intro`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `2594`
- **Kernel Note:** The dependent version of thm_simple_conditional_true: the type T(b) of the result depends on the Boolean b. For the family T(⊤) = X, T(⊥) = Y the selected element lies in the selected type IF b THEN X ELSE Y FI; derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_dependent_conditional_true.html](../MKTD1/theorems/thm_dependent_conditional_true.html)

### 3.40 `thm_dependent_conditional_false` — if_dep at false (dependent conditional over (Bool → Type)) (Theorem)

- **Identifier:** `thm_dependent_conditional_false` (entry `3.40`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(y:Class)∀(X:Class)∀(Y:Class)((y∈Y)⟶(⟦IF ⊥ THEN x ELSE y FI⟧∈⟦IF ⊥ THEN X ELSE Y FI⟧)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([y@Class.Expression]∈[Y@Class.Expression])⟶(⟦IF ⊥ THEN [x@Class.Expression] ELSE [y@Class.Expression] FI⟧∈⟦IF ⊥ THEN [X@Class.Expression] ELSE [Y@Class.Expression] FI⟧)))`
- **Proof Term:** `PForaR_prf (...)  (2598 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_left_in_sound, axm_prop_iff_intro`
- **Definitions Used:** `def_class_eq, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `2598`
- **Kernel Note:** The second branch of the dependent conditional (the first is thm_dependent_conditional_true): for b = ⊥ the selected element y lies in the selected type IF ⊥ THEN X ELSE Y FI = Y; derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_dependent_conditional_false.html](../MKTD1/theorems/thm_dependent_conditional_false.html)

### 3.57 `thm_family_evaluation` — Evaluation on the domain is the union of the fibre (Theorem)

- **Identifier:** `thm_family_evaluation` (entry `3.57`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(x∈Dom(F))(F(x)=⋃{s|(x,s)∈F}))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀(x∈Dom([F@Class.Expression]))([F@Class.Expression]([x@Class.Expression])=⋃{[s@Class.Expression]|([x@Class.Expression],[s@Class.Expression])∈[F@Class.Expression]}))`
- **Proof Term:** `PForaR_prf (...)  (1147 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_value_at_arg, def_big_domain, def_class_eq, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `1147`
- **Kernel Note:** For every class F, x ∈ Dom(F) supplies a witness s with (x, s) ∈ F by def_big_domain. The conditional in def_value_at_arg therefore selects the union of the fibre at x.
- **Standalone Certificate:** [proofs/thm_family_evaluation.html](../MKTD1/theorems/thm_family_evaluation.html)

### 3.58 `thm_sigma_model` — “Dependent Sum (Sigma-Type)” model over a family (Theorem)

- **Identifier:** `thm_sigma_model` (entry `3.58`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(x:Class)∀(y:Class)((F family)⟶(((x∈Dom(F))∧(y∈F(x)))⟷((x,y)∈{s|∃(a:Class)∃(b:Class)((s=(a,b))∧((a∈Dom(F))∧(b∈F(a))))}))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(([F@Class.Expression] family)⟶((([x@Class.Expression]∈Dom([F@Class.Expression]))∧([y@Class.Expression]∈[F@Class.Expression]([x@Class.Expression])))⟷(([x@Class.Expression],[y@Class.Expression])∈{[s@Class.Expression]|∃([a@Variable]:[Class@Type])∃([b@Variable]:[Class@Type])(([s@Class.Expression]=([a@Class.Expression],[b@Class.Expression]))∧(([a@Class.Expression]∈Dom([F@Class.Expression]))∧([b@Class.Expression]∈[F@Class.Expression]([a@Class.Expression]))))}))))`
- **Proof Term:** `PForaR_prf (...)  (1799712 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_value_at_arg`
- **Kernel Prf Nodes:** `1799712 (expanded: 7322358)`
- **Kernel Note:** This is the explicit comprehension construction. The membership criterion for the named class Sigma(F) appears in thm_dependent_sum_pairs for arbitrary F. (→) x and y are sets, so (x, y) is a set and lies in the comprehension class with a := x, b := y. (←) Comprehension gives (x, y) = (a, b), and injectivity of the Dunaev pair (thm_dunaev_first_projection, thm_dunaev_second_projection) gives x = a and y = b.
- **Standalone Certificate:** [proofs/thm_sigma_model.html](../MKTD1/theorems/thm_sigma_model.html)

### 3.62 `thm_card_less_eq_iff_injection_on_superdomain` — Equivalence of exact-domain and extended injection witnesses (Theorem)

- **Identifier:** `thm_card_less_eq_iff_injection_on_superdomain` (entry `3.62`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A≼B)⟷(∃(F:Class)((((F class-function)∧(A⊆Dom(F)))∧(F[A]⊆B))∧(F injective)))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression]≼[B@Class.Expression])⟷(∃([F@Variable]:[Class@Type])(((([F@Class.Expression] class-function)∧([A@Class.Expression]⊆Dom([F@Class.Expression])))∧([F@Class.Expression][[A@Class.Expression]]⊆[B@Class.Expression]))∧([F@Class.Expression] injective)))))`
- **Proof Term:** `PForaR_prf (...)  (16249977 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_subclass, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective`
- **Kernel Prf Nodes:** `16249977 (expanded: 125503429)`
- **Standalone Certificate:** [proofs/thm_card_less_eq_iff_injection_on_superdomain.html](../MKTD1/theorems/thm_card_less_eq_iff_injection_on_superdomain.html)

### 3.77 `thm_universal_class_inductive` — Class of all sets is successor-inductive (Peano-inductive) (Theorem)

- **Identifier:** `thm_universal_class_inductive` (entry `3.77`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ind(V)`
- **Schema of Types (Unicode):** `Ind(V)`
- **Proof Term:** `PMP_prf (..., ...)  (5255 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_verum, axm_pair_set, axm_tarski_universes, axm_prop_iff_intro, axm_right_in_sound`
- **Definitions Used:** `def_empty_set, def_subclass, def_universal_class, def_unordered_pair, def_pairful_class, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_singleton_set, def_class_eq, def_is_set, def_binary_union, def_inductive_class, def_successor`
- **Kernel Prf Nodes:** `5255 (expanded: 8025)`
- **Kernel Note:** Kernel proof thm_3_58_v_inductive: ∅ ∈ V (axm_omega_is_set, axm_heredity); for a ∈ V, V is pairful (PairSetAx) and closed under ⋃ (thm_union), so a ∪ {a} = ⋃{a, {a}} ∈ V; folded with def_inductive_class.
- **Standalone Certificate:** [proofs/thm_universal_class_inductive.html](../MKTD1/theorems/thm_universal_class_inductive.html)

### 3.78 `thm_omega_inductive` — Intersection of all successor-inductive (Peano-inductive) classes is a successor-inductive class itself (ω is the ⊆-least successor-inductive class) (Theorem)

- **Identifier:** `thm_omega_inductive` (entry `3.78`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ind(ω)`
- **Schema of Types (Unicode):** `Ind(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (256 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_right_in_sound, axm_prop_iff_intro`
- **Definitions Used:** `def_inductive_class, def_successor, def_subclass, def_class_eq, def_omega`
- **Kernel Prf Nodes:** `256 (expanded: 5152)`
- **Kernel Note:** Ind(ω) follows from def_omega and def_inductive_class alone: def_omega has no (x set) guard, so ∅ ∈ ω and closure under successor hold directly. Together with def_omega, ω is the ⊆-least inductive class.
- **Standalone Certificate:** [proofs/thm_omega_inductive.html](../MKTD1/theorems/thm_omega_inductive.html)

### 3.79 `thm_ordinals_inductive` — Class of all ordinal numbers is successor-inductive (Peano-inductive) (Theorem)

- **Identifier:** `thm_ordinals_inductive` (entry `3.79`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ind(On)`
- **Schema of Types (Unicode):** `Ind(On)`
- **Proof Term:** `PMP_prf (..., ...)  (2992 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_iff_intro, axm_prop_disj_elim, axm_exponent, axm_right_in_sound`
- **Definitions Used:** `def_empty_set, def_subclass, def_transitive_class, def_ordinal_class, def_class_of_ordinals, def_power_class, def_binary_union, def_class_eq, def_singleton_set, def_is_set, def_inductive_class, def_successor`
- **Kernel Prf Nodes:** `2992 (expanded: 6226)`
- **Kernel Note:** No union axiom is needed: for a transitive set a, a ∪ {a} ⊆ 𝒫(a), so a ∪ {a} is a set by axm_exponent and axm_heredity, and it is an ordinal.
- **Standalone Certificate:** [proofs/thm_ordinals_inductive.html](../MKTD1/theorems/thm_ordinals_inductive.html)

### 3.80 `thm_omega_transitive` — ω is transitive (Theorem)

- **Identifier:** `thm_omega_transitive` (entry `3.80`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Tr(ω)`
- **Schema of Types (Unicode):** `Tr(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (3838 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_right_in_sound, axm_prop_iff_intro`
- **Definitions Used:** `def_empty_set, def_subclass, def_inductive_class, def_successor, def_class_eq, def_omega, def_transitive_class, def_ordinal_class, def_is_set, def_binary_union, def_singleton_set`
- **Kernel Prf Nodes:** `3838 (expanded: 10670)`
- **Kernel Note:** Kernel proof term (thm_3_61_omega_transitive : Thm): proved by Peano induction on the inductive class { a : Class | (a in ω) /\ ((a c= ω) /\ (a ordinal)) } via def_omega.
- **Standalone Certificate:** [proofs/thm_omega_transitive.html](../MKTD1/theorems/thm_omega_transitive.html)

### 3.81 `thm_omega_ordinal` — ω is ordinal (Theorem)

- **Identifier:** `thm_omega_ordinal` (entry `3.81`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ord(ω)`
- **Schema of Types (Unicode):** `Ord(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (7719 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_right_in_sound, axm_prop_iff_intro`
- **Definitions Used:** `def_empty_set, def_subclass, def_inductive_class, def_successor, def_class_eq, def_omega, def_transitive_class, def_ordinal_class, def_is_set, def_binary_union, def_singleton_set`
- **Kernel Prf Nodes:** `7719 (expanded: 21383)`
- **Kernel Note:** Kernel proof term (thm_3_62_omega_ordinal : Thm): proved by Peano induction on { a : Class | (a in ω) /\ ((a c= ω) /\ (a ordinal)) } showing both Tr(ω) and that every element of ω is a transitive ordinal.
- **Standalone Certificate:** [proofs/thm_omega_ordinal.html](../MKTD1/theorems/thm_omega_ordinal.html)

### 3.82 `thm_omega_in_ordinals` — ω is in the class of all ordinal numbers (sets) (Theorem)

- **Identifier:** `thm_omega_in_ordinals` (entry `3.82`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(ω∈On)`
- **Schema of Types (Unicode):** `(ω∈On)`
- **Proof Term:** `PMP_prf (..., ...)  (7817 kernel proof nodes)`
- **Axioms Used:** `axm_omega_is_set, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_ex_falso, axm_heredity, axm_right_in_sound, axm_prop_iff_intro`
- **Definitions Used:** `def_empty_set, def_subclass, def_inductive_class, def_successor, def_class_eq, def_omega, def_transitive_class, def_ordinal_class, def_is_set, def_binary_union, def_singleton_set, def_class_of_ordinals`
- **Kernel Prf Nodes:** `7817 (expanded: 21481)`
- **Kernel Note:** Kernel proof term (thm_3_63_omega_in_on : Thm): combines axm_omega_is_set (POmegaSetAx_prf) with Ord(ω) (thm_3_62_omega_ordinal) via def_class_of_ordinals.
- **Standalone Certificate:** [proofs/thm_omega_in_ordinals.html](../MKTD1/theorems/thm_omega_in_ordinals.html)

### 3.84 `thm_omega_cardinal` — ω is cardinal (Theorem)

- **Identifier:** `thm_omega_cardinal` (entry `3.84`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Card(ω)`
- **Schema of Types (Unicode):** `Card(ω)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (41 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_omega_is_set, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_ex_falso, axm_heredity, axm_right_in_sound, axm_prop_iff_intro, axm_prop_disj_elim, axm_pair_set, axm_exponent, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_is_cardinal, def_class_eq, def_subclass, def_empty_set, def_inductive_class, def_successor, def_omega, def_transitive_class, def_ordinal_class, def_is_set, def_binary_union, def_singleton_set, def_class_of_ordinals, def_card_less_eq, def_class_map, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_set1, def_set0, def_unordered_pair, def_power_class, def_big_domain, def_universal_class, def_pairful_class, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_unary_union, def_pure_graph, def_is_set_valued, def_relational_image, def_injective, def_unary_intersection, def_binary_intersection, def_cardinality, def_class_injection`
- **Kernel Prf Nodes:** `41 (expanded: 182927423)`
- **Kernel Note:** By def_is_cardinal with K := ω it suffices that |ω| = ω (def_cardinality). |ω| ⊆ ω because the identity on ω witnesses ω ≼ ω. ω ⊆ |ω| uses two inductions: every ordinal a satisfies n ∈ a or a ⊆ n for each n ∈ ω (EpsIndAx), and the finite pigeonhole principle ¬(ω ≼ n) for n ∈ ω.
- **Standalone Certificate:** [proofs/thm_omega_cardinal.html](../MKTD1/theorems/thm_omega_cardinal.html)

### 3.85 `thm_set_less_than_universal_class` — Every set is strictly smaller than the universal class (Theorem)

- **Identifier:** `thm_set_less_than_universal_class` (entry `3.85`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B∈V)(B≺V))`
- **Schema of Types (Unicode):** `(∀(B∈V)([B@Class.Expression]≺V))`
- **Proof Term:** `PForaR_prf (...)  (6800 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_iff_intro, axm_heredity, axm_prop_verum, axm_prop_neg_elim`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_universal_class, def_subclass, def_class_eq, def_is_set_valued, def_class_function, def_class_map, def_relational_image, def_at_most_one, def_injective`
- **Kernel Prf Nodes:** `6800 (expanded: 7245)`
- **Standalone Certificate:** [proofs/thm_set_less_than_universal_class.html](../MKTD1/theorems/thm_set_less_than_universal_class.html)

### 3.86 `thm_cardinality_of_universal_class` — The cardinality of the universal class (Theorem)

- **Identifier:** `thm_cardinality_of_universal_class` (entry `3.86`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(|V|=On)`
- **Schema of Types (Unicode):** `(|V|=On)`
- **Proof Term:** `PMP_prf (..., ...)  (1747 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_heredity, axm_prop_neg_elim, axm_prop_ex_falso`
- **Definitions Used:** `def_cardinality, def_binary_intersection, def_is_set, def_subclass, def_universal_class, def_card_less, def_card_less_eq, def_class_eq, def_is_set_valued, def_class_function, def_class_map, def_relational_image, def_at_most_one, def_injective, def_unary_intersection`
- **Kernel Prf Nodes:** `1747 (expanded: 8991)`
- **Standalone Certificate:** [proofs/thm_cardinality_of_universal_class.html](../MKTD1/theorems/thm_cardinality_of_universal_class.html)

### 3.87 `thm_ordinals_cardinal` — On is a cardinal class (Theorem)

- **Identifier:** `thm_ordinals_cardinal` (entry `3.87`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Card(On)`
- **Schema of Types (Unicode):** `Card(On)`
- **Proof Term:** `PMP_prf (..., ...)  (38 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_heredity, axm_prop_neg_elim, axm_prop_ex_falso`
- **Definitions Used:** `def_cardinality, def_binary_intersection, def_is_set, def_subclass, def_universal_class, def_card_less, def_card_less_eq, def_class_eq, def_is_set_valued, def_class_function, def_class_map, def_relational_image, def_at_most_one, def_injective, def_unary_intersection, def_is_cardinal`
- **Kernel Prf Nodes:** `38 (expanded: 9028)`
- **Kernel Note:** Witness K := V in def_is_cardinal. No ordinal a satisfies V ≼ a: such an a is a set, hence a ∈ V, and thm_set_less_than_universal_class gives a ≺ V, a contradiction. So the intersection in def_cardinality is taken over the empty class, and |V| = On.
- **Standalone Certificate:** [proofs/thm_ordinals_cardinal.html](../MKTD1/theorems/thm_ordinals_cardinal.html)

### 3.88 `thm_universal_class_not_cardinal` — Class of all sets is not a cardinal class (Theorem)

- **Identifier:** `thm_universal_class_not_cardinal` (entry `3.88`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(¬Card(V))`
- **Schema of Types (Unicode):** `(¬Card(V))`
- **Proof Term:** `PNegR_prf (...)  (8858 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_pair_set, axm_prop_verum, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_right_in_sound, axm_prop_iff_intro, axm_prop_neg_elim`
- **Definitions Used:** `def_is_cardinal, def_universal_class, def_unordered_pair, def_pairful_class, def_empty_set, def_subclass, def_singleton_set, def_class_eq, def_cardinality, def_binary_intersection, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class`
- **Kernel Prf Nodes:** `8858 (expanded: 9466)`
- **Kernel Note:** Kernel proof term (thm_3_67_v_not_cardinal : Thm): proved from first principles by constructing {{emptyset}} in V, showing {{emptyset}} is not transitive and hence not in On, whereas |K| c= On for every class K.
- **Standalone Certificate:** [proofs/thm_universal_class_not_cardinal.html](../MKTD1/theorems/thm_universal_class_not_cardinal.html)

### 3.91 `thm_omega_not_class_preuniverse` — Omega fails pair closure (Theorem)

- **Identifier:** `thm_omega_not_class_preuniverse` (entry `3.91`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(¬(ω class-preuniverse))`
- **Schema of Types (Unicode):** `(¬(ω class-preuniverse))`
- **Proof Term:** `PNegR_prf (...)  (5709 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_right_in_sound, axm_prop_neg_elim, axm_prop_disj_elim`
- **Definitions Used:** `def_unordered_pair, def_subclass, def_transitive_class, def_ordinal_class, def_empty_set, def_inductive_class, def_successor, def_class_eq, def_omega, def_is_set, def_binary_union, def_singleton_set, def_pairful_class, def_class_preuniverse`
- **Kernel Prf Nodes:** `5709 (expanded: 108487)`
- **Standalone Certificate:** [proofs/thm_omega_not_class_preuniverse.html](../MKTD1/theorems/thm_omega_not_class_preuniverse.html)

### 3.92 `thm_universal_tightness_iff_proper_class_injections` — Tightness of V in terms of injections into proper classes (Theorem)

- **Identifier:** `thm_universal_tightness_iff_proper_class_injections` (entry `3.92`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(Tight(V)⟷(∀(B:Class)((B proper)⟶(V≼B))))`
- **Schema of Types (Unicode):** `(Tight(V)⟷(∀([B@Variable]:[Class@Type])(([B@Class.Expression] proper)⟶(V≼[B@Class.Expression]))))`
- **Proof Term:** `PMP_prf (..., ...)  (1254 kernel proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity`
- **Definitions Used:** `def_is_proper_class, def_tight_class, def_subclass, def_universal_class, def_is_set, def_card_less, def_card_less_eq, def_class_eq, def_is_set_valued, def_class_function, def_class_map, def_relational_image, def_at_most_one, def_injective`
- **Kernel Prf Nodes:** `1254 (expanded: 8498)`
- **Standalone Certificate:** [proofs/thm_universal_tightness_iff_proper_class_injections.html](../MKTD1/theorems/thm_universal_tightness_iff_proper_class_injections.html)

### 3.93 `thm_universal_tightness_implies_ordinal_injection` — Tightness of V gives an injection of all sets into the ordinals (Theorem)

- **Identifier:** `thm_universal_tightness_implies_ordinal_injection` (entry `3.93`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(Tight(V)⟶(V≼On))`
- **Schema of Types (Unicode):** `(Tight(V)⟶(V≼On))`
- **Proof Term:** `PImplR_prf (...)  (1212 kernel proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_regularity`
- **Definitions Used:** `def_is_proper_class, def_tight_class, def_subclass, def_universal_class, def_is_set, def_card_less, def_card_less_eq, def_class_eq, def_is_set_valued, def_class_function, def_class_map, def_relational_image, def_at_most_one, def_injective, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_power_class`
- **Kernel Prf Nodes:** `1212 (expanded: 10553)`
- **Standalone Certificate:** [proofs/thm_universal_tightness_implies_ordinal_injection.html](../MKTD1/theorems/thm_universal_tightness_implies_ordinal_injection.html)

### 3.94 `thm_universal_class_is_class_universe` — The class of all sets is a class-universe (Theorem)

- **Identifier:** `thm_universal_class_is_class_universe` (entry `3.94`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(V class-universe)`
- **Schema of Types (Unicode):** `(V class-universe)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (1295 kernel proof nodes)`
- **Axioms Used:** `axm_omega_is_set, axm_prop_verum, axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_heredity, axm_exponent, axm_prop_excluded_middle, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_right_in_sound, axm_tarski_universes, axm_regularity, axm_global_choice, axm_size_limitation`
- **Definitions Used:** `def_class_universe, def_universal_class, def_class_preuniverse, def_is_set, def_subclass, def_transitive_class, def_hereditary_class, def_powerful_class, def_is_proper_class, def_tight_class, def_card_less, def_card_less_eq, def_class_eq, def_is_set_valued, def_class_function, def_class_map, def_relational_image, def_at_most_one, def_injective, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_universe, def_big_domain, def_pairful_class, def_flat_values, def_value_at_arg, def_pure_graph, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_first_projection, def_tagged_projection, def_second_projection, def_graph_agreement, def_cardinality, def_unary_intersection, def_family_equality_over, def_family_equality, def_is_singleton`
- **Kernel Prf Nodes:** `1295 (expanded: 428891038933)`
- **Kernel Note:** The proof unfolds def_class_universe into ω ∈ V (axm_omega_is_set) and (V class-preuniverse) (def_class_preuniverse), proving each closure part: V is transitive; hereditary (axm_heredity); powerful (axm_exponent); tight (thm_universal_class_is_tight: global choice enumerates V by the ordinals, thm_universe_injects_into_ordinals); pairful (pair sets, def_unordered_pair).
- **Standalone Certificate:** [proofs/thm_universal_class_is_class_universe.html](../MKTD1/theorems/thm_universal_class_is_class_universe.html)

### 3.97 `thm_transitive_class_induction` — General form of the transfinite ∈-induction principle on a transitive class (Theorem)

- **Identifier:** `thm_transitive_class_induction` (entry `3.97`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)((Tr(K)∧((K∩𝒫(A))⊆A))⟶(K⊆A)))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((Tr([K@Class.Expression])∧(([K@Class.Expression]∩𝒫([A@Class.Expression]))⊆[A@Class.Expression]))⟶([K@Class.Expression]⊆[A@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1943 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_verum, axm_class_comprehension, axm_left_in_sound, axm_prop_iff_intro, axm_regularity`
- **Definitions Used:** `def_is_set, def_universal_class, def_power_class, def_transitive_class, def_subclass, def_binary_intersection`
- **Kernel Prf Nodes:** `1943`
- **Kernel Note:** Proved from axm_regularity applied to W = {x | (x ∈ K) ⟶ (x ∈ A)}. This is ∈-induction, not the successor induction of def_inductive_class.
- **Standalone Certificate:** [proofs/thm_transitive_class_induction.html](../MKTD1/theorems/thm_transitive_class_induction.html)

### 3.98 `rul_soundness_of_full_theory` — Soundness of the theory ℱ (Inference Rule)

- **Identifier:** `rul_soundness_of_full_theory` (entry `3.98`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((ℱ,[]⊢𝛂) ─── ⟦𝛂⟧)`
- **Schema of Types (Unicode):** `((ℱ,[]⊢[𝛂@Fm.Expression]) ─── ⟦[𝛂@Fm.Expression]⟧)`
- **Proof Term:** `inference rule; kernel proof node: PCredo_prf (...)`
- **Kernel Note:** ⟦φ⟧ means that φ is true in the fixed intended model M. rul_soundness_of_full_theory-stm_negation_completeness_of_full_theory and axm_meta_conecessitation are reflective formulas (they mention derivability), so they never occur inside a class comprehension or a definition, which take only object-level formulas (Fm₀). For this reason the diagonal lemma cannot produce a liar sentence or a Löb fixed point ψ ⟷ ((ℱ, [] ⊢ ψ) ⟶ φ).
- **Standalone Certificate:** [proofs/rul_soundness_of_full_theory.html](../MKTD1/rules/rul_soundness_of_full_theory.html)

### 3.102 `thm_dunaev_first_projection` — First projection of Dunaev's tagged ordered pair (Theorem)

- **Identifier:** `thm_dunaev_first_projection` (entry `3.102`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(pr1((A,B))=A))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(pr1(([A@Class.Expression],[B@Class.Expression]))=[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (103132 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_first_projection, def_tagged_projection`
- **Kernel Prf Nodes:** `103132 (expanded: 495088)`
- **Kernel Note:** The first component is recovered by the tag 1 = {∅}, also when A and B are proper classes. With thm_dunaev_second_projection this gives injectivity of the pair: (A, B) = (C, D) ⟶ ((A = C) ∧ (B = D)).
- **Standalone Certificate:** [proofs/thm_dunaev_first_projection.html](../MKTD1/theorems/thm_dunaev_first_projection.html)

### 3.103 `thm_dunaev_second_projection` — Second projection of Dunaev's tagged ordered pair (Theorem)

- **Identifier:** `thm_dunaev_second_projection` (entry `3.103`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(pr2((A,B))=B))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(pr2(([A@Class.Expression],[B@Class.Expression]))=[B@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (144154 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_second_projection, def_tagged_projection`
- **Kernel Prf Nodes:** `144154 (expanded: 536414)`
- **Kernel Note:** The second component is recovered by the tag 2 = {∅, {∅}}, also when A and B are proper classes. With thm_dunaev_first_projection this gives injectivity of the pair.
- **Standalone Certificate:** [proofs/thm_dunaev_second_projection.html](../MKTD1/theorems/thm_dunaev_second_projection.html)

### 3.106 `thm_empty_limit_ordinal` — The empty ordinal is a limit ordinal (Theorem)

- **Identifier:** `thm_empty_limit_ordinal` (entry `3.106`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `LimitOrd(∅)`
- **Schema of Types (Unicode):** `LimitOrd(∅)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (455 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_right_in_sound, axm_prop_iff_intro, axm_class_comprehension, axm_prop_ex_falso, axm_prop_neg_elim`
- **Definitions Used:** `def_limit_ordinal, def_successor, def_subclass, def_class_eq, def_empty_set, def_transitive_class, def_ordinal_class`
- **Kernel Prf Nodes:** `455 (expanded: 2087)`
- **Standalone Certificate:** [proofs/thm_empty_limit_ordinal.html](../MKTD1/theorems/thm_empty_limit_ordinal.html)

### 3.109 `thm_identity_class_function` — The identity is a class function with domain V fixing every set (Theorem)

- **Identifier:** `thm_identity_class_function` (entry `3.109`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((IdentityClassFunction class-function)∧((Dom(IdentityClassFunction)=V)∧∀(a∈V)(IdentityClassFunction(a)=a)))`
- **Schema of Types (Unicode):** `((IdentityClassFunction class-function)∧((Dom(IdentityClassFunction)=V)∧∀(a∈V)(IdentityClassFunction([a@Class.Expression])=[a@Class.Expression])))`
- **Proof Term:** `PAlias_prf ("rewrite") (...)  (13865662 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_identity_class_function, def_class_eq, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_subclass, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_is_set_valued`
- **Kernel Prf Nodes:** `13865662 (expanded: 79129798)`
- **Standalone Certificate:** [proofs/thm_identity_class_function.html](../MKTD1/theorems/thm_identity_class_function.html)

### 3.115 `thm_universe_inter_on_is_ordinal` — The ordinal trace of a class-universe is an ordinal (Theorem)

- **Identifier:** `thm_universe_inter_on_is_ordinal` (entry `3.115`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶Ord((U∩On))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶Ord(([U@Class.Expression]∩On))))`
- **Proof Term:** `PForaR_prf (...)  (2632 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_iff_intro`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_binary_intersection`
- **Kernel Prf Nodes:** `2632`
- **Kernel Note:** A class-universe U is transitive and On is an ordinal, so U ∩ On is a transitive class of ordinals, hence an ordinal. A companion lemma gives ∅ ∈ U ∩ On, so U ∩ On is not empty.
- **Standalone Certificate:** [proofs/thm_universe_inter_on_is_ordinal.html](../MKTD1/theorems/thm_universe_inter_on_is_ordinal.html)

### 3.116 `thm_universe_union_closed_from_indexed_union` — A transitive class closed under indexed unions is closed under unary union (Theorem)

- **Identifier:** `thm_universe_union_closed_from_indexed_union` (entry `3.116`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((Tr(U)∧IndexedUnionClosed(U))⟶∀(x∈U)(⋃x∈U)))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((Tr([U@Class.Expression])∧IndexedUnionClosed([U@Class.Expression]))⟶∀(x∈[U@Class.Expression])(⋃[x@Class.Expression]∈[U@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (106 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_verum, axm_class_comprehension, axm_left_in_sound, axm_right_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_is_set, def_universal_class, def_subclass, def_relational_image, def_class_eq, def_transitive_class, def_indexed_union_closed, def_unary_union, def_identity_class_function, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_pairful_class, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_is_set_valued`
- **Kernel Prf Nodes:** `106 (expanded: 237395863)`
- **Kernel Note:** Apply indexed-union closure to the identity class-function on V. Its image of x is x.
- **Standalone Certificate:** [proofs/thm_universe_union_closed_from_indexed_union.html](../MKTD1/theorems/thm_universe_union_closed_from_indexed_union.html)

### 3.117 `thm_transitive_successor_sub_power` — The successor of a transitive class is contained in its power class (Theorem)

- **Identifier:** `thm_transitive_successor_sub_power` (entry `3.117`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)(Tr(a)⟶((a∪{a})⊆𝒫(a))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])(Tr([a@Class.Expression])⟶(([a@Class.Expression]∪{[a@Class.Expression]})⊆𝒫([a@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1451 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_disj_elim`
- **Definitions Used:** `def_subclass, def_power_class, def_binary_union, def_transitive_class, def_class_eq, def_singleton_set`
- **Kernel Prf Nodes:** `1451`
- **Standalone Certificate:** [proofs/thm_transitive_successor_sub_power.html](../MKTD1/theorems/thm_transitive_successor_sub_power.html)

### 3.118 `thm_von_neumann_stage_zero` — The von Neumann stage at zero is empty (Theorem)

- **Identifier:** `thm_von_neumann_stage_zero` (entry `3.118`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)(VStageLaws(V)⟶(V(∅)=∅)))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])(VStageLaws([V@Class.Expression])⟶([V@Class.Expression](∅)=∅)))`
- **Proof Term:** `PForaR_prf (...)  (1516 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_neg_elim`
- **Definitions Used:** `def_class_eq, def_subclass, def_unary_union, def_von_neumann_stage_laws, def_empty_set, def_transitive_class, def_ordinal_class`
- **Kernel Prf Nodes:** `1516 (expanded: 1668)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_zero.html](../MKTD1/theorems/thm_von_neumann_stage_zero.html)

### 3.119 `thm_von_neumann_stage_successor` — The von Neumann stage at a successor is the power class of the previous stage (Theorem)

- **Identifier:** `thm_von_neumann_stage_successor` (entry `3.119`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)(VStageLaws(V)⟶∀(A:Class)(((A∈On)∧(V(A) set))⟶(V((A∪{A}))=𝒫(V(A))))))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])(VStageLaws([V@Class.Expression])⟶∀([A@Variable]:[Class@Type])((([A@Class.Expression]∈On)∧([V@Class.Expression]([A@Class.Expression]) set))⟶([V@Class.Expression](([A@Class.Expression]∪{[A@Class.Expression]}))=𝒫([V@Class.Expression]([A@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (21895 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_right_in_sound, axm_prop_disj_elim, axm_tarski_universes, axm_heredity`
- **Definitions Used:** `def_class_eq, def_subclass, def_unary_union, def_von_neumann_stage_laws, def_binary_union, def_ordinal_class, def_transitive_class, def_is_set, def_singleton_set, def_class_of_ordinals, def_power_class, def_class_preuniverse, def_class_universe, def_universe, def_powerful_class`
- **Kernel Prf Nodes:** `21895 (expanded: 23845)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_successor.html](../MKTD1/theorems/thm_von_neumann_stage_successor.html)

### 3.120 `thm_von_neumann_stage_limit` — The von Neumann stage at a limit is the union of the earlier stages (Theorem)

- **Identifier:** `thm_von_neumann_stage_limit` (entry `3.120`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)(VStageLaws(V)⟶∀(A:Class)((NonemptyLimitOrd(A)∧∀(B∈A)(V(B) set))⟶(V(A)=⋃{Y|∃(B∈A)(Y=V(B))}))))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])(VStageLaws([V@Class.Expression])⟶∀([A@Variable]:[Class@Type])((NonemptyLimitOrd([A@Class.Expression])∧∀(B∈[A@Class.Expression])([V@Class.Expression]([B@Class.Expression]) set))⟶([V@Class.Expression]([A@Class.Expression])=⋃{[Y@Class.Expression]|∃(B∈[A@Class.Expression])([Y@Class.Expression]=[V@Class.Expression]([B@Class.Expression]))}))))`
- **Proof Term:** `PForaR_prf (...)  (15026 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_right_in_sound`
- **Definitions Used:** `def_class_eq, def_subclass, def_unary_union, def_von_neumann_stage_laws, def_limit_ordinal, def_successor, def_nonempty_limit_ordinal_class, def_is_set, def_ordinal_class, def_transitive_class, def_binary_union, def_singleton_set`
- **Kernel Prf Nodes:** `15026 (expanded: 42770)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_limit.html](../MKTD1/theorems/thm_von_neumann_stage_limit.html)

### 3.121 `thm_universe_inter_on_is_limit_ordinal` — The ordinal trace of a class-universe is a nonempty limit ordinal (Theorem)

- **Identifier:** `thm_universe_inter_on_is_limit_ordinal` (entry `3.121`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶NonemptyLimitOrd((U∩On))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶NonemptyLimitOrd(([U@Class.Expression]∩On))))`
- **Proof Term:** `PForaR_prf (...)  (11502 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_iff_intro, axm_prop_disj_elim, axm_right_in_sound, axm_prop_ex_falso`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_binary_intersection, def_hereditary_class, def_powerful_class, def_power_class, def_binary_union, def_class_eq, def_singleton_set, def_limit_ordinal, def_successor, def_empty_set, def_nonempty_limit_ordinal_class`
- **Kernel Prf Nodes:** `11502 (expanded: 16034)`
- **Kernel Note:** The trace contains zero. For each ordinal a in the trace, thm_transitive_successor_sub_power bounds its successor by the power class of a. Power closure and heredity put this successor in U, and it is an ordinal.
- **Standalone Certificate:** [proofs/thm_universe_inter_on_is_limit_ordinal.html](../MKTD1/theorems/thm_universe_inter_on_is_limit_ordinal.html)

### 3.122 `thm_von_neumann_stage_sub_universe` — The limit stage at the ordinal trace lies inside a transitive class containing the earlier stages (Theorem)

- **Identifier:** `thm_von_neumann_stage_sub_universe` (entry `3.122`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)∀(U:Class)((VStageLaws(V)∧(Tr(U)∧(NonemptyLimitOrd((U∩On))∧MapsInto(V,(U∩On),U))))⟶(V((U∩On))⊆U)))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])∀([U@Variable]:[Class@Type])((VStageLaws([V@Class.Expression])∧(Tr([U@Class.Expression])∧(NonemptyLimitOrd(([U@Class.Expression]∩On))∧MapsInto([V@Class.Expression],([U@Class.Expression]∩On),[U@Class.Expression]))))⟶([V@Class.Expression](([U@Class.Expression]∩On))⊆[U@Class.Expression])))`
- **Proof Term:** `PMP_prf (..., ...)  (1212 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_right_in_sound`
- **Definitions Used:** `def_class_eq, def_subclass, def_unary_union, def_von_neumann_stage_laws, def_limit_ordinal, def_successor, def_nonempty_limit_ordinal_class, def_is_set, def_ordinal_class, def_transitive_class, def_binary_union, def_singleton_set, def_maps_into`
- **Kernel Prf Nodes:** `1212 (expanded: 43981)`
- **Kernel Note:** The limit clause gives V(U ∩ On) = ⋃{V(B) | B ∈ U ∩ On}. Each V(B) is in U, and U is transitive, so V(U ∩ On) ⊆ U.
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_sub_universe.html](../MKTD1/theorems/thm_von_neumann_stage_sub_universe.html)

### 3.123 `thm_universe_sub_von_neumann_stage` — Stage and rank bounds put every member of a class in its limit stage (Theorem)

- **Identifier:** `thm_universe_sub_von_neumann_stage` (entry `3.123`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)∀(R:Class)∀(U:Class)((VStageLaws(V)∧(SetRankLaws(R,V)∧(NonemptyLimitOrd((U∩On))∧(MapsInto(V,(U∩On),U)∧MapsInto(R,U,U)))))⟶(U⊆V((U∩On)))))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])∀([U@Variable]:[Class@Type])((VStageLaws([V@Class.Expression])∧(SetRankLaws([R@Class.Expression],[V@Class.Expression])∧(NonemptyLimitOrd(([U@Class.Expression]∩On))∧(MapsInto([V@Class.Expression],([U@Class.Expression]∩On),[U@Class.Expression])∧MapsInto([R@Class.Expression],[U@Class.Expression],[U@Class.Expression])))))⟶([U@Class.Expression]⊆[V@Class.Expression](([U@Class.Expression]∩On)))))`
- **Proof Term:** `PMP_prf (..., ...)  (2790 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_prop_iff_intro`
- **Definitions Used:** `def_is_set, def_set_rank_laws, def_subclass, def_class_eq, def_successor, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_class_of_ordinals, def_binary_intersection, def_nonempty_limit_ordinal_class, def_limit_ordinal, def_von_neumann_stage_laws, def_ordinal_class, def_transitive_class, def_maps_into`
- **Kernel Prf Nodes:** `2790 (expanded: 3286138)`
- **Kernel Note:** Every a ∈ U has its rank R(a) in U ∩ On, so R(a) ∪ {R(a)} ∈ U ∩ On (a limit ordinal), and a ∈ V(R(a) ∪ {R(a)}) ⊆ V(U ∩ On). Hence U ⊆ V(U ∩ On).
- **Standalone Certificate:** [proofs/thm_universe_sub_von_neumann_stage.html](../MKTD1/theorems/thm_universe_sub_von_neumann_stage.html)

### 3.124 `thm_universe_eq_von_neumann_stage_inter_on` — A class-universe with stage and rank bounds equals the canonical stage at its ordinal trace (Theorem)

- **Identifier:** `thm_universe_eq_von_neumann_stage_inter_on` (entry `3.124`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((VStageLaws(VStageGraph)∧(SetRankLaws(SetRankGraph,VStageGraph)∧((U class-universe)∧(MapsInto(VStageGraph,(U∩On),U)∧MapsInto(SetRankGraph,U,U)))))⟶(NonemptyLimitOrd((U∩On))∧(U=VStageGraph((U∩On))))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((VStageLaws(VStageGraph)∧(SetRankLaws(SetRankGraph,VStageGraph)∧(([U@Class.Expression] class-universe)∧(MapsInto(VStageGraph,([U@Class.Expression]∩On),[U@Class.Expression])∧MapsInto(SetRankGraph,[U@Class.Expression],[U@Class.Expression])))))⟶(NonemptyLimitOrd(([U@Class.Expression]∩On))∧([U@Class.Expression]=VStageGraph(([U@Class.Expression]∩On))))))`
- **Proof Term:** `PMP_prf (..., ...)  (4178 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_iff_intro, axm_prop_disj_elim, axm_right_in_sound, axm_prop_ex_falso, axm_prop_excluded_middle, axm_prop_neg_elim`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_binary_intersection, def_hereditary_class, def_powerful_class, def_power_class, def_binary_union, def_class_eq, def_singleton_set, def_limit_ordinal, def_successor, def_empty_set, def_nonempty_limit_ordinal_class, def_set_rank_laws, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_von_neumann_stage_laws, def_maps_into`
- **Kernel Prf Nodes:** `4178 (expanded: 3378394)`
- **Kernel Note:** Apply thm_von_neumann_stage_sub_universe and thm_universe_sub_von_neumann_stage at the nonempty limit ordinal given by thm_universe_inter_on_is_limit_ordinal. The two inclusions give equality by extensionality.
- **Standalone Certificate:** [proofs/thm_universe_eq_von_neumann_stage_inter_on.html](../MKTD1/theorems/thm_universe_eq_von_neumann_stage_inter_on.html)

### 3.133 `thm_transfinite_approx_coherence` — Recursion approximations agree on their common ordinal domain (Theorem)

- **Identifier:** `thm_transfinite_approx_coherence` (entry `3.133`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(h:Class)∀(A:Class)((TransfiniteApprox(G,g)∧(TransfiniteApprox(G,h)∧(GraphAgree(g,h)∧(A∈(Dom(g)∩Dom(h))))))⟶((Restrict(g,A)=Restrict(h,A))∧((g(A)=G(Restrict(g,A)))∧(g(A)=h(A))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])∧(TransfiniteApprox([G@Class.Expression],[h@Class.Expression])∧(GraphAgree([g@Class.Expression],[h@Class.Expression])∧([A@Class.Expression]∈(Dom([g@Class.Expression])∩Dom([h@Class.Expression]))))))⟶((Restrict([g@Class.Expression],[A@Class.Expression])=Restrict([h@Class.Expression],[A@Class.Expression]))∧(([g@Class.Expression]([A@Class.Expression])=[G@Class.Expression](Restrict([g@Class.Expression],[A@Class.Expression])))∧([g@Class.Expression]([A@Class.Expression])=[h@Class.Expression]([A@Class.Expression]))))))`
- **Proof Term:** `PMP_prf (..., ...)  (30024 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_left_in_sound, axm_class_comprehension, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_transfinite_approximation, def_recursion_law, def_class_of_ordinals, def_ordinal_class, def_binary_intersection, def_is_set, def_transitive_class, def_subclass, def_universal_class, def_power_class, def_domain_restriction, def_class_eq, def_graph_agreement`
- **Kernel Prf Nodes:** `30024 (expanded: 35549)`
- **Kernel Note:** Proved by ∈-induction (EpsIndAx) on the ordinals B ∈ Dom(g) ∩ Dom(h) at which g and h agree. Dom(g) ∩ Dom(h) is transitive, so agreement below A gives Restrict(g, A) = Restrict(h, A), and hence g(A) = G(Restrict(g, A)) = h(A).
- **Standalone Certificate:** [proofs/thm_transfinite_approx_coherence.html](../MKTD1/theorems/thm_transfinite_approx_coherence.html)

### 3.134 `thm_transfinite_recursion_equation` — Recursion approximations are sets and supply the global recursion equation (Theorem)

- **Identifier:** `thm_transfinite_recursion_equation` (entry `3.134`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(F:Class)∀(A:Class)((TransfiniteApprox(G,g)⟶((g set)∧(g⊆TransfiniteRec(G))))∧(((∀(B∈On)(∃(h:Class)(TransfiniteApprox(G,h)∧((B∈Dom(h))∧((F(B)=h(B))∧(Restrict(F,B)=Restrict(h,B)))))))∧(A∈On))⟶(F(A)=G(Restrict(F,A))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])⟶(([g@Class.Expression] set)∧([g@Class.Expression]⊆TransfiniteRec([G@Class.Expression]))))∧(((∀(B∈On)(∃([h@Variable]:[Class@Type])(TransfiniteApprox([G@Class.Expression],[h@Class.Expression])∧(([B@Class.Expression]∈Dom([h@Class.Expression]))∧(([F@Class.Expression]([B@Class.Expression])=[h@Class.Expression]([B@Class.Expression]))∧(Restrict([F@Class.Expression],[B@Class.Expression])=Restrict([h@Class.Expression],[B@Class.Expression])))))))∧([A@Class.Expression]∈On))⟶([F@Class.Expression]([A@Class.Expression])=[G@Class.Expression](Restrict([F@Class.Expression],[A@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (1256 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_class_comprehension, axm_left_in_sound`
- **Definitions Used:** `def_transfinite_approximation, def_recursion_law, def_set_function, def_is_set, def_unary_union, def_transfinite_recursion_graph, def_subclass, def_class_eq`
- **Kernel Prf Nodes:** `1256 (expanded: 2231)`
- **Kernel Note:** Every G-approximation g is a set and a subclass of TransfiniteRec(G) = ⋃{g | TransfiniteApprox(G, g)}. If every ordinal B has an approximation h with B ∈ Dom(h) that agrees with F at B and below B, then F(A) = G(Restrict(F, A)) for every A ∈ On.
- **Standalone Certificate:** [proofs/thm_transfinite_recursion_equation.html](../MKTD1/theorems/thm_transfinite_recursion_equation.html)

### 3.135 `thm_transfinite_recursion_uniqueness` — Uniqueness of the transfinite recursion class-function (Theorem)

- **Identifier:** `thm_transfinite_recursion_uniqueness` (entry `3.135`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(F:Class)∀(H:Class)∀(A:Class)(((RecursionLaw(F,G,On)∧RecursionLaw(H,G,On))∧(GraphAgree(F,H)∧(A∈On)))⟶((Restrict(F,A)=Restrict(H,A))∧(F(A)=H(A)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(((RecursionLaw([F@Class.Expression],[G@Class.Expression],On)∧RecursionLaw([H@Class.Expression],[G@Class.Expression],On))∧(GraphAgree([F@Class.Expression],[H@Class.Expression])∧([A@Class.Expression]∈On)))⟶((Restrict([F@Class.Expression],[A@Class.Expression])=Restrict([H@Class.Expression],[A@Class.Expression]))∧([F@Class.Expression]([A@Class.Expression])=[H@Class.Expression]([A@Class.Expression])))))`
- **Proof Term:** `PMP_prf (..., ...)  (21644 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_verum, axm_prop_iff_intro, axm_regularity`
- **Definitions Used:** `def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_universal_class, def_power_class, def_domain_restriction, def_class_eq, def_recursion_law, def_graph_agreement`
- **Kernel Prf Nodes:** `21644`
- **Kernel Note:** Proved by ∈-induction (EpsIndAx) on the ordinals at which F and H agree: On is transitive, so agreement below A gives Restrict(F, A) = Restrict(H, A), and then F(A) = H(A).
- **Standalone Certificate:** [proofs/thm_transfinite_recursion_uniqueness.html](../MKTD1/theorems/thm_transfinite_recursion_uniqueness.html)

### 3.136 `thm_von_neumann_hierarchy_by_transfinite_recursion` — Base value and unfolding of the von Neumann step generator (Theorem)

- **Identifier:** `thm_von_neumann_hierarchy_by_transfinite_recursion` (entry `3.136`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(V:Class)∀(A:Class)(((∀(b:Class)¬(b∈Dom(F)))⟶(VonNeumannStepG(F)=∅))∧(((V(A)=VonNeumannStepG(F))∧((Dom(F)=A)∧FamEqOver(F,V,A)))⟶((VonNeumannStepG(F)=⋃{y|∃(b∈A)(y=𝒫(V(b)))})∧(V(A)=⋃{y|∃(b∈A)(y=𝒫(V(b)))})))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([V@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(((∀([b@Variable]:[Class@Type])¬([b@Class.Expression]∈Dom([F@Class.Expression])))⟶(VonNeumannStepG([F@Class.Expression])=∅))∧((([V@Class.Expression]([A@Class.Expression])=VonNeumannStepG([F@Class.Expression]))∧((Dom([F@Class.Expression])=[A@Class.Expression])∧FamEqOver([F@Class.Expression],[V@Class.Expression],[A@Class.Expression])))⟶((VonNeumannStepG([F@Class.Expression])=⋃{[y@Class.Expression]|∃(b∈[A@Class.Expression])([y@Class.Expression]=𝒫([V@Class.Expression]([b@Class.Expression])))})∧([V@Class.Expression]([A@Class.Expression])=⋃{[y@Class.Expression]|∃(b∈[A@Class.Expression])([y@Class.Expression]=𝒫([V@Class.Expression]([b@Class.Expression])))})))))`
- **Proof Term:** `PMP_prf (..., ...)  (17496 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso`
- **Definitions Used:** `def_von_neumann_step_generator, def_unary_union, def_subclass, def_empty_set, def_class_eq, def_power_class, def_family_equality_over`
- **Kernel Prf Nodes:** `17496`
- **Kernel Note:** (1) VonNeumannStepG(f) = ∅ when Dom(f) is empty. (2) If Dom(f) = A, f agrees with V on A, and V(A) = VonNeumannStepG(f), then V(A) = ⋃{𝒫(V(b)) | b ∈ A}. The proof unfolds def_von_neumann_step_generator and uses P = Q ⟶ 𝒫(P) = 𝒫(Q).
- **Standalone Certificate:** [proofs/thm_von_neumann_hierarchy_by_transfinite_recursion.html](../MKTD1/theorems/thm_von_neumann_hierarchy_by_transfinite_recursion.html)

### 3.137 `thm_union` — The union of a set is a set (Theorem)

- **Identifier:** `thm_union` (entry `3.137`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)((x set)⟶(⋃x set)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶(⋃[x@Class.Expression] set)))`
- **Proof Term:** `PForaR_prf (...)  (987 kernel proof nodes)`
- **Axioms Used:** `axm_tarski_universes, axm_heredity, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro`
- **Definitions Used:** `def_subclass, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe`
- **Kernel Prf Nodes:** `987`
- **Kernel Note:** Proved from Tarski's axiom (axm_tarski_universes): a set x lies in a universe u; u is transitive, so the union of x is a subclass of u, and a subclass of a set is a set (axm_heredity). Azriel Levy derives the same statement without Tarski's axiom, from limitation of size, powerset, heredity and pairing (foundations/080_azriel_levi_union_thm.tex).
- **Standalone Certificate:** [proofs/thm_union.html](../MKTD1/theorems/thm_union.html)

### 3.138 `rul_omnis` — Omnis: ℱ records every derivation (Inference Rule)

- **Identifier:** `rul_omnis` (entry `3.138`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛂⟧ ─── (ℱ,[]⊢𝛂))`
- **Schema of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧ ─── (ℱ,[]⊢[𝛂@Fm.Expression]))`
- **Proof Term:** `inference rule; kernel proof node: POmnis_prf (...)`
- **Kernel Note:** Kernel rule Omnis (POmnis_prf): from a derivation of (𝒲, C ⊢ φ) in that theory, derive (ℱ, [] ⊢ Holds(𝒲, C, φ)). Shown for 𝒲 = ℱ and C = []. It is the converse of Credo (rul_soundness_of_full_theory); both are rules, not implications inside ℱ.
- **Standalone Certificate:** [proofs/rul_omnis.html](../MKTD1/rules/rul_omnis.html)

### 3.139 `thm_projections_of_pair` — Projections of a Dunaev pair: pr1((A, B)) = A and pr2((A, B)) = B (Theorem)

- **Identifier:** `thm_projections_of_pair` (entry `3.139`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((pr1((A,B))=A)∧(pr2((A,B))=B)))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((pr1(([A@Class.Expression],[B@Class.Expression]))=[A@Class.Expression])∧(pr2(([A@Class.Expression],[B@Class.Expression]))=[B@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (27 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_first_projection, def_tagged_projection, def_second_projection`
- **Kernel Prf Nodes:** `27 (expanded: 1031527)`
- **Kernel Note:** Conjoin thm_dunaev_first_projection and thm_dunaev_second_projection for the same classes A and B.
- **Standalone Certificate:** [proofs/thm_projections_of_pair.html](../MKTD1/theorems/thm_projections_of_pair.html)

### 3.141 `thm_dependent_sum_pairs` — Pairs in Sigma(B): introduction of the Sigma-type and its converse (Theorem)

- **Identifier:** `thm_dependent_sum_pairs` (entry `3.141`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(x:Class)∀(y:Class)(((x∈Dom(F))∧(y∈F(x)))⟷((x,y)∈Sigma(F))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])((([x@Class.Expression]∈Dom([F@Class.Expression]))∧([y@Class.Expression]∈[F@Class.Expression]([x@Class.Expression])))⟷(([x@Class.Expression],[y@Class.Expression])∈Sigma([F@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1800296 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_dependent_sum, def_class_eq, def_dunaev_ordered_pair, def_mark, def_subclass, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_value_at_arg`
- **Kernel Prf Nodes:** `1800296 (expanded: 7322942)`
- **Kernel Note:** Kernel proof thm_sigma_pair. (->) x and y are sets, so (x, y) is a set and lies in Sigma(F) with a := x, b := y. (
- **Standalone Certificate:** [proofs/thm_dependent_sum_pairs.html](../MKTD1/theorems/thm_dependent_sum_pairs.html)

### 3.142 `thm_dependent_sum_projections` — Projections out of Sigma(B): elimination and eta of the Sigma-type (Theorem)

- **Identifier:** `thm_dependent_sum_projections` (entry `3.142`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(p∈Sigma(F))(((pr1(p)∈Dom(F))∧(pr2(p)∈F(pr1(p))))∧(p=(pr1(p),pr2(p)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀(p∈Sigma([F@Class.Expression]))(((pr1([p@Class.Expression])∈Dom([F@Class.Expression]))∧(pr2([p@Class.Expression])∈[F@Class.Expression](pr1([p@Class.Expression]))))∧([p@Class.Expression]=(pr1([p@Class.Expression]),pr2([p@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (2088870 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_dependent_sum, def_subclass, def_class_eq, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_second_projection, def_value_at_arg, def_unary_union`
- **Kernel Prf Nodes:** `2088870 (expanded: 7246500)`
- **Kernel Note:** Kernel proof thm_sigma_proj. An element p of Sigma(F) is a pair (a, b); by thm_projections_of_pair pr1(p) = a and pr2(p) = b, so pr1(p) is in Dom(F), pr2(p) is in F(pr1(p)), and p = (pr1(p), pr2(p)). Beta of the Sigma-type is thm_projections_of_pair.
- **Standalone Certificate:** [proofs/thm_dependent_sum_projections.html](../MKTD1/theorems/thm_dependent_sum_projections.html)

### 3.143 `thm_evaluation_at_unique_pair` — Value f(x) when (x, y) is the only pair in f with first coordinate x (Theorem)

- **Identifier:** `thm_evaluation_at_unique_pair` (entry `3.143`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(f:Class)∀(x:Class)∀(y:Class)((((x,y)∈f)∧((y set)∧∀(z:Class)(((x,z)∈f)⟶(z=y))))⟶(f(x)=y)))`
- **Schema of Types (Unicode):** `(∀([f@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(((([x@Class.Expression],[y@Class.Expression])∈[f@Class.Expression])∧(([y@Class.Expression] set)∧∀([z@Variable]:[Class@Type])((([x@Class.Expression],[z@Class.Expression])∈[f@Class.Expression])⟶([z@Class.Expression]=[y@Class.Expression]))))⟶([f@Class.Expression]([x@Class.Expression])=[y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (2847 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_left_in_sound, axm_prop_iff_intro`
- **Definitions Used:** `def_value_at_arg, def_class_eq, def_subclass, def_is_set, def_unary_union`
- **Kernel Prf Nodes:** `2847`
- **Kernel Note:** Kernel proof thm_eval_unique_pair. The condition of def_value_at_arg holds with witness y (conditional law, derived from IfDef), so f(x) is the union of { s | (x, s) in f } = {y}, which is y. y must be a set: a proper class is not a member of { s | ... }.
- **Standalone Certificate:** [proofs/thm_evaluation_at_unique_pair.html](../MKTD1/theorems/thm_evaluation_at_unique_pair.html)

### 3.147 `thm_dependent_product_application` — Application of an element of Pi(B): elimination of the Pi-type (Theorem)

- **Identifier:** `thm_dependent_product_application` (entry `3.147`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(f:Class)∀(x:Class)(((f∈Pi(F))∧(x∈Dom(F)))⟶(((x,f(x))∈f)∧(f(x)∈F(x)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])((([f@Class.Expression]∈Pi([F@Class.Expression]))∧([x@Class.Expression]∈Dom([F@Class.Expression])))⟶((([x@Class.Expression],[f@Class.Expression]([x@Class.Expression]))∈[f@Class.Expression])∧([f@Class.Expression]([x@Class.Expression])∈[F@Class.Expression]([x@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (264750 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_dependent_product, def_total_on, def_single_valued, def_subclass, def_class_eq, def_value_at_arg, def_is_set, def_unary_union, def_dependent_sum, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class`
- **Kernel Prf Nodes:** `264750 (expanded: 22253089)`
- **Kernel Note:** Kernel proof thm_pi_app. For x in Dom(F), totality gives a pair (x, y) in f; f ⊆ Sigma(F) gives y in F(x); single-valuedness and thm_evaluation_at_unique_pair give f(x) = y.
- **Standalone Certificate:** [proofs/thm_dependent_product_application.html](../MKTD1/theorems/thm_dependent_product_application.html)

### 3.148 `thm_dependent_product_lambda` — Lambda abstraction into Pi(B) and beta: introduction and computation of the Pi-type (Theorem)

- **Identifier:** `thm_dependent_product_lambda` (entry `3.148`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(t:Class)(((t set)∧(TotalOn((t∩Sigma(F)),Dom(F))∧SingleValued(t)))⟶(((t∩Sigma(F))∈Pi(F))∧FamEqOver((t∩Sigma(F)),t,Dom(F)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([t@Class.Expression] set)∧(TotalOn(([t@Class.Expression]∩Sigma([F@Class.Expression])),Dom([F@Class.Expression]))∧SingleValued([t@Class.Expression])))⟶((([t@Class.Expression]∩Sigma([F@Class.Expression]))∈Pi([F@Class.Expression]))∧FamEqOver(([t@Class.Expression]∩Sigma([F@Class.Expression])),[t@Class.Expression],Dom([F@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (5618 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_heredity, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_dependent_product, def_total_on, def_single_valued, def_subclass, def_class_eq, def_binary_intersection, def_family_equality_over, def_value_at_arg, def_is_set, def_unary_union, def_dependent_sum, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class`
- **Kernel Prf Nodes:** `5618 (expanded: 14659496)`
- **Kernel Note:** Let L = t ∩ Sigma(F). TotalOn(L, Dom(F)) supplies a pair (x, y) in L at every index x. Membership in Sigma(F) gives y in F(x). Since t is single-valued and contains L, both L(x) and t(x) equal y. Thus L belongs to Pi(F) and FamEqOver(L, t, Dom(F)) holds.
- **Standalone Certificate:** [proofs/thm_dependent_product_lambda.html](../MKTD1/theorems/thm_dependent_product_lambda.html)

### 3.149 `thm_dependent_product_extensionality` — Extensionality of Pi(B): eta of the Pi-type (Theorem)

- **Identifier:** `thm_dependent_product_extensionality` (entry `3.149`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(f:Class)∀(g:Class)((((f∈Pi(F))∧(g∈Pi(F)))∧FamEq(f,g))⟶(f=g)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])(((([f@Class.Expression]∈Pi([F@Class.Expression]))∧([g@Class.Expression]∈Pi([F@Class.Expression])))∧FamEq([f@Class.Expression],[g@Class.Expression]))⟶([f@Class.Expression]=[g@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (529928 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_class_eq, def_subclass, def_dependent_sum, def_dependent_product, def_total_on, def_single_valued, def_value_at_arg, def_is_set, def_unary_union, def_family_equality_over, def_family_equality, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class`
- **Kernel Prf Nodes:** `529928 (expanded: 89557188)`
- **Kernel Note:** Kernel proof thm_pi_ext. Every element of f in Pi(F) is a pair (a, b) with b = f(a) = g(a), and (a, g(a)) is in g (thm_dependent_product_application), so f ⊆ g; symmetrically g ⊆ f. With thm_dependent_product_lambda this gives eta: f equals the abstraction of its own values.
- **Standalone Certificate:** [proofs/thm_dependent_product_extensionality.html](../MKTD1/theorems/thm_dependent_product_extensionality.html)

### 3.153 `thm_w_type_introduction` — Trees (a, f) are in WType(B): introduction of the W-type (sup) (Theorem)

- **Identifier:** `thm_w_type_introduction` (entry `3.153`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(a:Class)∀(f:Class)(((a∈Dom(F))∧(f∈Arrow(F(a),WType(F))))⟶((a,f)∈WType(F))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])((([a@Class.Expression]∈Dom([F@Class.Expression]))∧([f@Class.Expression]∈Arrow([F@Class.Expression]([a@Class.Expression]),WType([F@Class.Expression]))))⟶(([a@Class.Expression],[f@Class.Expression])∈WType([F@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (2389 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_w_type, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_w_closed, def_function_space, def_total_on, def_single_valued`
- **Kernel Prf Nodes:** `2389 (expanded: 829003)`
- **Kernel Note:** Kernel proof thm_w_intro. (a, f) is a set (Dunaev pair of sets). For any WClosed class X, WType(F) ⊆ X, so f is also a set function from F(a) into X, and closure of X gives (a, f) in X. Hence WType(F) itself is WClosed.
- **Standalone Certificate:** [proofs/thm_w_type_introduction.html](../MKTD1/theorems/thm_w_type_introduction.html)

### 3.154 `thm_w_type_induction` — Induction over WType(B): elimination of the W-type into propositions (Theorem)

- **Identifier:** `thm_w_type_induction` (entry `3.154`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(P:Class)(WClosed(F,P)⟶(WType(F)⊆P)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([P@Variable]:[Class@Type])(WClosed([F@Class.Expression],[P@Class.Expression])⟶(WType([F@Class.Expression])⊆[P@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (377 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro`
- **Definitions Used:** `def_subclass, def_w_type`
- **Kernel Prf Nodes:** `377`
- **Kernel Note:** Kernel proof thm_w_induction: unfold def_w_type. A property P that holds of (a, f) whenever f maps the branches of a into P holds of every element of WType(F). The recursion rule with its computation equation is not yet formalised (it needs founded class recursion beyond On).
- **Standalone Certificate:** [proofs/thm_w_type_induction.html](../MKTD1/theorems/thm_w_type_induction.html)

### 3.155 `thm_w_type_inversion` — Every element of WType(B) is a tree (a, f): inversion of the W-type (Theorem)

- **Identifier:** `thm_w_type_inversion` (entry `3.155`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(w∈WType(F))(∃(a:Class)∃(f:Class)((w=(a,f))∧((a∈Dom(F))∧(f∈Arrow(F(a),WType(F)))))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀(w∈WType([F@Class.Expression]))(∃([a@Variable]:[Class@Type])∃([f@Variable]:[Class@Type])(([w@Class.Expression]=([a@Class.Expression],[f@Class.Expression]))∧(([a@Class.Expression]∈Dom([F@Class.Expression]))∧([f@Class.Expression]∈Arrow([F@Class.Expression]([a@Class.Expression]),WType([F@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (5541 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes`
- **Definitions Used:** `def_subclass, def_w_type, def_w_closed, def_dunaev_ordered_pair, def_mark, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_function_space, def_total_on, def_single_valued`
- **Kernel Prf Nodes:** `5541 (expanded: 1691337)`
- **Kernel Note:** Kernel proof thm_w_inversion. The class Q of elements of WType(F) that have the stated form is WClosed (by thm_w_type_introduction), so WType(F) ⊆ Q by thm_w_type_induction. Injectivity of the tree constructor (a, f) is injectivity of the Dunaev pair (thm_dunaev_first_projection, thm_dunaev_second_projection).
- **Standalone Certificate:** [proofs/thm_w_type_inversion.html](../MKTD1/theorems/thm_w_type_inversion.html)

### 3.158 `thm_exists_via_epsilon` — Existential quantifier over sets through epsilon (Theorem)

- **Identifier:** `thm_exists_via_epsilon` (entry `3.158`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∃(x:Class)((x set)∧(x∈P)))⟷((εx.x∈P set)∧(εx.x∈P∈P))))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∃([x@Variable]:[Class@Type])(([x@Class.Expression] set)∧([x@Class.Expression]∈[P@Class.Expression])))⟷((ε[x@Class.Expression].[x@Class.Expression]∈[P@Class.Expression] set)∧(ε[x@Class.Expression].[x@Class.Expression]∈[P@Class.Expression]∈[P@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (87 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_global_choice, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro`
- **Definitions Used:** `(none)`
- **Kernel Prf Nodes:** `87`
- **Standalone Certificate:** [proofs/thm_exists_via_epsilon.html](../MKTD1/theorems/thm_exists_via_epsilon.html)

### 3.159 `thm_forall_via_epsilon` — Universal quantifier over sets through epsilon (Theorem)

- **Identifier:** `thm_forall_via_epsilon` (entry `3.159`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∀(x:Class)((x set)⟶(x∈P)))⟷((εx.¬(x∈P) set)⟶(εx.¬(x∈P)∈P))))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶([x@Class.Expression]∈[P@Class.Expression])))⟷((ε[x@Class.Expression].¬([x@Class.Expression]∈[P@Class.Expression]) set)⟶(ε[x@Class.Expression].¬([x@Class.Expression]∈[P@Class.Expression])∈[P@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (222 kernel proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_class_comprehension, axm_global_choice, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_iff_intro`
- **Definitions Used:** `(none)`
- **Kernel Prf Nodes:** `222`
- **Standalone Certificate:** [proofs/thm_forall_via_epsilon.html](../MKTD1/theorems/thm_forall_via_epsilon.html)

### 3.160 `thm_exists_via_class_epsilon` — Existential quantifier over classes through the class epsilon (Theorem)

- **Identifier:** `thm_exists_via_class_epsilon` (entry `3.160`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∃(x:Class)(x⊆P))⟷(x⊆P)⦇ϵx.x⊆P/x⦈))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∃([x@Variable]:[Class@Type])([x@Class.Expression]⊆[P@Class.Expression]))⟷([x@Class.Expression]⊆[P@Class.Expression])⦇ϵ[x@Class.Expression].[x@Class.Expression]⊆[P@Class.Expression]/x⦈))`
- **Proof Term:** `PForaR_prf (...)  (74 kernel proof nodes)`
- **Axioms Used:** `axm_class_epsilon, axm_sigma, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro`
- **Definitions Used:** `(none)`
- **Kernel Prf Nodes:** `74`
- **Standalone Certificate:** [proofs/thm_exists_via_class_epsilon.html](../MKTD1/theorems/thm_exists_via_class_epsilon.html)

### 3.161 `thm_forall_via_class_epsilon` — Universal quantifier over classes through the class epsilon (Theorem)

- **Identifier:** `thm_forall_via_class_epsilon` (entry `3.161`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(P:Class)((∀(x:Class)(x⊆P))⟷(x⊆P)⦇ϵx.¬(x⊆P)/x⦈))`
- **Schema of Types (Unicode):** `(∀([P@Variable]:[Class@Type])((∀([x@Variable]:[Class@Type])([x@Class.Expression]⊆[P@Class.Expression]))⟷([x@Class.Expression]⊆[P@Class.Expression])⦇ϵ[x@Class.Expression].¬([x@Class.Expression]⊆[P@Class.Expression])/x⦈))`
- **Proof Term:** `PForaR_prf (...)  (194 kernel proof nodes)`
- **Axioms Used:** `axm_sigma, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_excluded_middle, axm_class_epsilon, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_prop_iff_intro`
- **Definitions Used:** `(none)`
- **Kernel Prf Nodes:** `194`
- **Standalone Certificate:** [proofs/thm_forall_via_class_epsilon.html](../MKTD1/theorems/thm_forall_via_class_epsilon.html)

### 3.162 `rul_in_t` — InT: transfer of a derivation from ℱ to 𝒯 (Inference Rule)

- **Identifier:** `rul_in_t` (entry `3.162`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((ℱ,C⊢𝛗) ─── (𝒯,C⊢𝛗))`
- **Schema of Types (Unicode):** `((ℱ,[C@Ctx.Expression]⊢[𝛗@Fm.Expression]) ─── (𝒯,[C@Ctx.Expression]⊢[𝛗@Fm.Expression]))`
- **Proof Term:** `inference rule; kernel proof node: PInT_prf (...)`
- **Side Condition:** `The supplied proof uses neither rul_omnis nor rul_soundness_of_full_theory and cites no unchecked postulate at any step.`
- **Kernel Note:** The kernel checks every branch of the supplied proof, including earlier results it uses. The transfer preserves the context and conclusion.
- **Standalone Certificate:** [proofs/rul_in_t.html](../MKTD1/rules/rul_in_t.html)

### 3.164 `thm_unordered_set_pair` — Sethood and members of an unordered pair (Theorem)

- **Identifier:** `thm_unordered_set_pair` (entry `3.164`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a set)∧(b set))⟶(({a,b} set)∧∀(z:Class)((z∈{a,b})⟷((z=a)∨(z=b))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression] set)∧([b@Class.Expression] set))⟶(({[a@Class.Expression],[b@Class.Expression]} set)∧∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈{[a@Class.Expression],[b@Class.Expression]})⟷(([z@Class.Expression]=[a@Class.Expression])∨([z@Class.Expression]=[b@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (1870 kernel proof nodes)`
- **Axioms Used:** `axm_pair_set, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_right_in_sound, axm_prop_disj_elim`
- **Definitions Used:** `def_unordered_pair, def_class_eq, def_is_set`
- **Kernel Prf Nodes:** `1870`
- **Kernel Note:** PairSetAx gives sethood. The definition of the unordered pair gives its members.
- **Standalone Certificate:** [proofs/thm_unordered_set_pair.html](../MKTD1/theorems/thm_unordered_set_pair.html)

### 3.165 `thm_class_function_agreement` — Membership agreement of class functions (Theorem)

- **Identifier:** `thm_class_function_agreement` (entry `3.165`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(H:Class)((G class-function)⟶((H class-function)⟶GraphAgree(G,H))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])(([G@Class.Expression] class-function)⟶(([H@Class.Expression] class-function)⟶GraphAgree([G@Class.Expression],[H@Class.Expression]))))`
- **Proof Term:** `PMP_prf (..., ...)  (105 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_omega_is_set, axm_heredity, axm_pair_set`
- **Definitions Used:** `def_pure_graph, def_family, def_class_function, def_exists_unique, def_has_concentrated_values, def_big_domain, def_is_proper_class, def_universal_class, def_is_set, def_power_class, def_subclass, def_value_at_arg, def_class_eq, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_graph_agreement`
- **Kernel Prf Nodes:** `105 (expanded: 36763433)`
- **Standalone Certificate:** [proofs/thm_class_function_agreement.html](../MKTD1/theorems/thm_class_function_agreement.html)

### 3.166 `thm_approx_coherence_on_overlap` — Coherence of ordinal approximations on their common domain (Theorem)

- **Identifier:** `thm_approx_coherence_on_overlap` (entry `3.166`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(h:Class)((TransfiniteApprox(G,g)∧TransfiniteApprox(G,h))⟶(FamEqOver(g,h,(Dom(g)∩Dom(h)))∧∀(A∈(Dom(g)∩Dom(h)))(Restrict(g,A)=Restrict(h,A)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])∧TransfiniteApprox([G@Class.Expression],[h@Class.Expression]))⟶(FamEqOver([g@Class.Expression],[h@Class.Expression],(Dom([g@Class.Expression])∩Dom([h@Class.Expression])))∧∀(A∈(Dom([g@Class.Expression])∩Dom([h@Class.Expression])))(Restrict([g@Class.Expression],[A@Class.Expression])=Restrict([h@Class.Expression],[A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (183 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_left_in_sound, axm_class_comprehension, axm_prop_verum, axm_regularity, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_omega_is_set, axm_heredity, axm_pair_set`
- **Definitions Used:** `def_family_equality_over, def_transfinite_approximation, def_recursion_law, def_class_of_ordinals, def_ordinal_class, def_binary_intersection, def_is_set, def_transitive_class, def_subclass, def_universal_class, def_power_class, def_domain_restriction, def_class_eq, def_graph_agreement, def_pure_graph, def_family, def_class_function, def_exists_unique, def_has_concentrated_values, def_big_domain, def_is_proper_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_set_function`
- **Kernel Prf Nodes:** `183 (expanded: 73599955)`
- **Standalone Certificate:** [proofs/thm_approx_coherence_on_overlap.html](../MKTD1/theorems/thm_approx_coherence_on_overlap.html)

### 3.167 `thm_approximation_unique` — At most one recursion approximation on a given domain (Theorem)

- **Identifier:** `thm_approximation_unique` (entry `3.167`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(A:Class)!(f:Class)ApproxOn(G,f,A))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])!([f@Variable]:[Class@Type])ApproxOn([G@Class.Expression],[f@Class.Expression],[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (4578 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_right_in_sound, axm_prop_iff_intro, axm_prop_excluded_middle, axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_at_most_one, def_class_eq, def_subclass, def_pure_graph, def_family, def_exists_unique, def_has_concentrated_values, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_family_equality_over, def_family_equality, def_value_at_arg, def_unary_union, def_is_singleton, def_flat_values, def_is_proper_class, def_class_function, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_class_of_ordinals, def_ordinal_class, def_binary_intersection, def_transitive_class, def_domain_restriction, def_graph_agreement, def_first_projection, def_tagged_projection, def_second_projection, def_is_set_valued`
- **Kernel Prf Nodes:** `4578 (expanded: 92330247)`
- **Standalone Certificate:** [proofs/thm_approximation_unique.html](../MKTD1/theorems/thm_approximation_unique.html)

### 3.168 `thm_recursion_graph_unique` — At most one global recursion solution on the ordinals (Theorem)

- **Identifier:** `thm_recursion_graph_unique` (entry `3.168`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)!(F:Class)RecSolution(G,F))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])!([F@Variable]:[Class@Type])RecSolution([G@Class.Expression],[F@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (437 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_right_in_sound, axm_prop_iff_intro, axm_prop_excluded_middle, axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_at_most_one, def_class_eq, def_subclass, def_pure_graph, def_family, def_exists_unique, def_has_concentrated_values, def_big_domain, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_family_equality_over, def_family_equality, def_value_at_arg, def_unary_union, def_is_singleton, def_flat_values, def_is_proper_class, def_class_function, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_domain_restriction, def_recursion_law, def_graph_agreement, def_first_projection, def_tagged_projection, def_second_projection, def_is_set_valued, def_recursion_solution`
- **Kernel Prf Nodes:** `437 (expanded: 92311867)`
- **Standalone Certificate:** [proofs/thm_recursion_graph_unique.html](../MKTD1/theorems/thm_recursion_graph_unique.html)

### 3.169 `thm_set_by_ordinal_injection_bounds` — Sethood from ordinal injection bounds (Theorem)

- **Identifier:** `thm_set_by_ordinal_injection_bounds` (entry `3.169`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)((D set)⟶((∀(a∈On)((D≼a)⟶(X≼a)))⟶(X set))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([D@Class.Expression] set)⟶((∀(a∈On)(([D@Class.Expression]≼[a@Class.Expression])⟶([X@Class.Expression]≼[a@Class.Expression])))⟶([X@Class.Expression] set))))`
- **Proof Term:** `PForaR_prf (...)  (1027 kernel proof nodes)`
- **Axioms Used:** `axm_size_limitation, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim`
- **Definitions Used:** `def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_subclass, def_cardinality, def_class_eq, def_binary_intersection, def_is_set, def_unary_intersection`
- **Kernel Prf Nodes:** `1027 (expanded: 3982)`
- **Standalone Certificate:** [proofs/thm_set_by_ordinal_injection_bounds.html](../MKTD1/theorems/thm_set_by_ordinal_injection_bounds.html)

### 3.170 `thm_subclass_implies_card_less_eq` — Class inclusion gives a cardinal comparison (Theorem)

- **Identifier:** `thm_subclass_implies_card_less_eq` (entry `3.170`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)((X⊆D)⟶(X≼D)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([X@Class.Expression]⊆[D@Class.Expression])⟶([X@Class.Expression]≼[D@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (12549886 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_is_set_valued, def_relational_image, def_injective`
- **Kernel Prf Nodes:** `12549886 (expanded: 98276413)`
- **Standalone Certificate:** [proofs/thm_subclass_implies_card_less_eq.html](../MKTD1/theorems/thm_subclass_implies_card_less_eq.html)

### 3.171 `thm_card_less_eq_transitive` — Transitivity of cardinal comparison (Theorem)

- **Identifier:** `thm_card_less_eq_transitive` (entry `3.171`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)∀(a:Class)((X≼D)⟶((D≼a)⟶(X≼a))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])(([X@Class.Expression]≼[D@Class.Expression])⟶(([D@Class.Expression]≼[a@Class.Expression])⟶([X@Class.Expression]≼[a@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (23662465 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective`
- **Kernel Prf Nodes:** `23662465 (expanded: 179969322)`
- **Standalone Certificate:** [proofs/thm_card_less_eq_transitive.html](../MKTD1/theorems/thm_card_less_eq_transitive.html)

### 3.172 `thm_card_le_implies_cardinal_le` — Non-strict cardinal order: A (Theorem)

- **Identifier:** `thm_card_le_implies_cardinal_le` (entry `3.172`, kind: `Theorem`, status: `Stated (No Kernel Proof Linked)`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)((X≼D)⟶(|X|≼|D|)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([X@Class.Expression]≼[D@Class.Expression])⟶(|[X@Class.Expression]|≼|[D@Class.Expression]|)))`
- **Proof Term:** `(no kernel proof term linked yet)`
- **Standalone Certificate:** [proofs/thm_card_le_implies_cardinal_le.html](../MKTD1/theorems/thm_card_le_implies_cardinal_le.html)

### 3.173 `thm_set_from_injection_into_set` — Sethood from an injection into a set (Theorem)

- **Identifier:** `thm_set_from_injection_into_set` (entry `3.173`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(D:Class)((X≼D)⟶((D set)⟶(X set))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([X@Class.Expression]≼[D@Class.Expression])⟶(([D@Class.Expression] set)⟶([X@Class.Expression] set))))`
- **Proof Term:** `PForaR_prf (...)  (86 kernel proof nodes)`
- **Axioms Used:** `axm_size_limitation, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_regularity`
- **Definitions Used:** `def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_subclass, def_cardinality, def_class_eq, def_binary_intersection, def_is_set, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective`
- **Kernel Prf Nodes:** `86 (expanded: 179973388)`
- **Standalone Certificate:** [proofs/thm_set_from_injection_into_set.html](../MKTD1/theorems/thm_set_from_injection_into_set.html)

### 3.174 `thm_proper_class_iff_cardinality_ordinals` — Proper classes have exactly the default ordinal cardinal (Theorem)

- **Identifier:** `thm_proper_class_iff_cardinality_ordinals` (entry `3.174`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)((X proper)⟷(|X|=On)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(([X@Class.Expression] proper)⟷(|[X@Class.Expression]|=On)))`
- **Proof Term:** `PForaR_prf (...)  (2144067 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_size_limitation, axm_prop_verum, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_class_eq, def_subclass, def_binary_intersection, def_is_set, def_cardinality, def_unary_intersection, def_is_proper_class, def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_value_at_arg, def_pure_graph, def_injective`
- **Kernel Prf Nodes:** `2144067 (expanded: 460367253)`
- **Standalone Certificate:** [proofs/thm_proper_class_iff_cardinality_ordinals.html](../MKTD1/theorems/thm_proper_class_iff_cardinality_ordinals.html)

### 3.175 `thm_set_image` — Set images under class evaluation (Theorem)

- **Identifier:** `thm_set_image` (entry `3.175`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(D:Class)((D set)⟶(F[D] set)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([D@Class.Expression] set)⟶([F@Class.Expression][[D@Class.Expression]] set)))`
- **Proof Term:** `PForaR_prf (...)  (18485184 kernel proof nodes)`
- **Axioms Used:** `axm_size_limitation, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_regularity, axm_global_choice`
- **Definitions Used:** `def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_subclass, def_cardinality, def_class_eq, def_binary_intersection, def_is_set, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective`
- **Kernel Prf Nodes:** `18485184 (expanded: 141858505)`
- **Standalone Certificate:** [proofs/thm_set_image.html](../MKTD1/theorems/thm_set_image.html)

### 3.176 `thm_set_restriction` — Restricting a class function to a set (Theorem)

- **Identifier:** `thm_set_restriction` (entry `3.176`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(D:Class)((F class-function)⟶((D set)⟶(Restrict(F,D) set))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([D@Variable]:[Class@Type])(([F@Class.Expression] class-function)⟶(([D@Class.Expression] set)⟶(Restrict([F@Class.Expression],[D@Class.Expression]) set))))`
- **Proof Term:** `PForaR_prf (...)  (89201695 kernel proof nodes)`
- **Axioms Used:** `axm_size_limitation, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_regularity, axm_global_choice, axm_prop_excluded_middle`
- **Definitions Used:** `def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_subclass, def_cardinality, def_class_eq, def_binary_intersection, def_is_set, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_domain_restriction, def_pure_graph, def_first_projection, def_tagged_projection, def_second_projection, def_value_at_arg, def_at_most_one, def_flat_values, def_is_proper_class, def_injective`
- **Kernel Prf Nodes:** `89201695 (expanded: 302605036)`
- **Standalone Certificate:** [proofs/thm_set_restriction.html](../MKTD1/theorems/thm_set_restriction.html)

### 3.177 `thm_set_domain` — Domain of a set of graph entries (Theorem)

- **Identifier:** `thm_set_domain` (entry `3.177`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(D:Class)((D set)⟶(Dom(D) set)))`
- **Schema of Types (Unicode):** `(∀([D@Variable]:[Class@Type])(([D@Class.Expression] set)⟶(Dom([D@Class.Expression]) set)))`
- **Proof Term:** `PForaR_prf (...)  (18486219 kernel proof nodes)`
- **Axioms Used:** `axm_size_limitation, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_regularity, axm_global_choice`
- **Definitions Used:** `def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_subclass, def_cardinality, def_class_eq, def_binary_intersection, def_is_set, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_first_projection, def_tagged_projection, def_second_projection, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective`
- **Kernel Prf Nodes:** `18486219 (expanded: 180026002)`
- **Standalone Certificate:** [proofs/thm_set_domain.html](../MKTD1/theorems/thm_set_domain.html)

### 3.178 `thm_dependent_type_sizes` — Sethood of dependent sums and products (Theorem)

- **Identifier:** `thm_dependent_type_sizes` (entry `3.178`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)((Dom(F) set)⟶((F set-valued)⟶((Sigma(F) set)∧(Pi(F) set)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])((Dom([F@Class.Expression]) set)⟶(([F@Class.Expression] set-valued)⟶((Sigma([F@Class.Expression]) set)∧(Pi([F@Class.Expression]) set)))))`
- **Proof Term:** `PForaR_prf (...)  (73904172 kernel proof nodes)`
- **Axioms Used:** `axm_heredity, axm_class_comprehension, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_size_limitation, axm_prop_verum, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_regularity, axm_global_choice`
- **Definitions Used:** `def_subclass, def_dependent_sum, def_unary_union, def_is_set, def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_cardinality, def_class_eq, def_binary_intersection, def_unary_intersection, def_is_set_valued, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_pairful_class, def_relational_image, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective, def_dependent_product, def_total_on, def_single_valued`
- **Kernel Prf Nodes:** `73904172 (expanded: 567404036)`
- **Standalone Certificate:** [proofs/thm_dependent_type_sizes.html](../MKTD1/theorems/thm_dependent_type_sizes.html)

### 3.179 `thm_dependent_product_characterization` — Characterization of dependent product members as fibrewise typed set functions (Theorem)

- **Identifier:** `thm_dependent_product_characterization` (entry `3.179`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(f:Class)((f∈Pi(F))⟷((f function)∧((Dom(f)=Dom(F))∧FamIn(f,F)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])(([f@Class.Expression]∈Pi([F@Class.Expression]))⟷(([f@Class.Expression] function)∧((Dom([f@Class.Expression])=Dom([F@Class.Expression]))∧FamIn([f@Class.Expression],[F@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (14965572 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_set_function, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dependent_product, def_total_on, def_single_valued, def_subclass, def_class_eq, def_value_at_arg, def_is_set, def_unary_union, def_dependent_sum, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_big_domain, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_is_set_valued, def_family_membership, def_family_membership_over, def_first_projection, def_tagged_projection, def_second_projection`
- **Kernel Prf Nodes:** `14965572 (expanded: 245200797)`
- **Standalone Certificate:** [proofs/thm_dependent_product_characterization.html](../MKTD1/theorems/thm_dependent_product_characterization.html)

### 3.180 `thm_dependent_product_abstraction` — Unique dependent product abstraction of a typed class function on a set domain (Theorem)

- **Identifier:** `thm_dependent_product_abstraction` (entry `3.180`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(F:Class)((((F class-function)∧(Dom(G) set))∧((Dom(G)⊆Dom(F))∧FamIn(F,G)))⟶∃!(f:Class)((f∈Pi(G))∧FamEqOver(f,F,Dom(G)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])(((([F@Class.Expression] class-function)∧(Dom([G@Class.Expression]) set))∧((Dom([G@Class.Expression])⊆Dom([F@Class.Expression]))∧FamIn([F@Class.Expression],[G@Class.Expression])))⟶∃!([f@Variable]:[Class@Type])(([f@Class.Expression]∈Pi([G@Class.Expression]))∧FamEqOver([f@Class.Expression],[F@Class.Expression],Dom([G@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (108913130 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_size_limitation, axm_prop_verum, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_regularity, axm_global_choice, axm_prop_excluded_middle`
- **Definitions Used:** `def_exists_unique, def_dependent_product, def_total_on, def_single_valued, def_subclass, def_class_eq, def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_cardinality, def_binary_intersection, def_is_set, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_domain_restriction, def_pure_graph, def_first_projection, def_tagged_projection, def_second_projection, def_value_at_arg, def_at_most_one, def_flat_values, def_is_proper_class, def_injective, def_dependent_sum, def_family_membership_over, def_family_membership, def_family_equality_over, def_family_equality, def_set_function`
- **Kernel Prf Nodes:** `108913130 (expanded: 935538271)`
- **Standalone Certificate:** [proofs/thm_dependent_product_abstraction.html](../MKTD1/theorems/thm_dependent_product_abstraction.html)

### 3.181 `thm_empty_recursion_approximation` — The empty recursion approximation (Theorem)

- **Identifier:** `thm_empty_recursion_approximation` (entry `3.181`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)ApproxOn(G,∅,∅))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])ApproxOn([G@Class.Expression],∅,∅))`
- **Proof Term:** `PForaR_prf (...)  (4324 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_left_in_sound, axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_right_in_sound`
- **Definitions Used:** `def_approximation_on, def_transfinite_approximation, def_recursion_law, def_set_function, def_class_function, def_family, def_has_concentrated_values, def_big_domain, def_empty_set, def_flat_values, def_pure_graph, def_is_set_valued, def_inductive_class, def_successor, def_subclass, def_class_eq, def_omega, def_is_set, def_class_of_ordinals, def_transitive_class, def_ordinal_class`
- **Kernel Prf Nodes:** `4324 (expanded: 18519)`
- **Standalone Certificate:** [proofs/thm_empty_recursion_approximation.html](../MKTD1/theorems/thm_empty_recursion_approximation.html)

### 3.186 `thm_m_root` — The root of an M-tree has an admissible label (Theorem)

- **Identifier:** `thm_m_root` (entry `3.186`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(t∈MType(F))(t(∅)∈Dom(F)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀(t∈MType([F@Class.Expression]))([t@Class.Expression](∅)∈Dom([F@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (397 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro`
- **Definitions Used:** `def_m_type, def_m_invariant`
- **Kernel Prf Nodes:** `397`
- **Standalone Certificate:** [proofs/thm_m_root.html](../MKTD1/theorems/thm_m_root.html)

### 3.187 `thm_m_branch` — Every enabled branch of an M-tree is an M-tree (Theorem)

- **Identifier:** `thm_m_branch` (entry `3.187`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(t:Class)∀(b:Class)((t∈MType(F))⟶((b∈F(t(∅)))⟶(MTail(t,(t(∅),b))∈MType(F)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])(([t@Class.Expression]∈MType([F@Class.Expression]))⟶(([b@Class.Expression]∈[F@Class.Expression]([t@Class.Expression](∅)))⟶(MTail([t@Class.Expression],([t@Class.Expression](∅),[b@Class.Expression]))∈MType([F@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (901 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro`
- **Definitions Used:** `def_m_type, def_m_invariant, def_is_set`
- **Kernel Prf Nodes:** `901`
- **Standalone Certificate:** [proofs/thm_m_branch.html](../MKTD1/theorems/thm_m_branch.html)

### 3.188 `thm_successor_recursion_approximation` — Unique successor extension of a recursion approximation (Theorem)

- **Identifier:** `thm_successor_recursion_approximation` (entry `3.188`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(A:Class)((G class-function)⟶((Dom(G)=V)⟶(ApproxOn(G,g,A)⟶∃!(h:Class)(ApproxOn(G,h,Succ(A))∧((Restrict(h,A)=g)∧(h(A)=G(g))))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(([G@Class.Expression] class-function)⟶((Dom([G@Class.Expression])=V)⟶(ApproxOn([G@Class.Expression],[g@Class.Expression],[A@Class.Expression])⟶∃!([h@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[h@Class.Expression],Succ([A@Class.Expression]))∧((Restrict([h@Class.Expression],[A@Class.Expression])=[g@Class.Expression])∧([h@Class.Expression]([A@Class.Expression])=[G@Class.Expression]([g@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (2710 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_left_in_sound, axm_right_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_disj_elim, axm_exponent, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_pair_set, axm_tarski_universes, axm_size_limitation, axm_global_choice`
- **Definitions Used:** `def_exists_unique, def_transfinite_approximation, def_recursion_law, def_class_eq, def_inductive_class, def_successor, def_subclass, def_empty_set, def_transitive_class, def_ordinal_class, def_class_of_ordinals, def_power_class, def_binary_union, def_singleton_set, def_is_set, def_domain_restriction, def_pure_graph, def_family, def_class_function, def_has_concentrated_values, def_big_domain, def_is_proper_class, def_universal_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_set1, def_set0, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_set_function, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_flat_values, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_binary_intersection, def_unary_intersection, def_relational_image, def_injective, def_approximation_on, def_family_equality_over, def_family_equality, def_is_singleton, def_graph_agreement`
- **Kernel Prf Nodes:** `2710 (expanded: 472822076)`
- **Standalone Certificate:** [proofs/thm_successor_recursion_approximation.html](../MKTD1/theorems/thm_successor_recursion_approximation.html)

### 3.189 `thm_limit_recursion_approximation` — Unique recursion approximation on a set limit ordinal (Theorem)

- **Identifier:** `thm_limit_recursion_approximation` (entry `3.189`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(A∈On)(LimitOrd(A)⟶((∀(x∈A)(∃(f:Class)ApproxOn(G,f,x)))⟶∃!(h:Class)(ApproxOn(G,h,A)∧∀(x∈A)(∀(f:Class)(ApproxOn(G,f,x)⟶(Restrict(h,x)=f)))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀(A∈On)(LimitOrd([A@Class.Expression])⟶((∀(x∈[A@Class.Expression])(∃([f@Variable]:[Class@Type])ApproxOn([G@Class.Expression],[f@Class.Expression],[x@Class.Expression])))⟶∃!([h@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[h@Class.Expression],[A@Class.Expression])∧∀(x∈[A@Class.Expression])(∀([f@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[f@Class.Expression],[x@Class.Expression])⟶(Restrict([h@Class.Expression],[x@Class.Expression])=[f@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (263 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_right_in_sound, axm_left_in_sound, axm_class_comprehension, axm_prop_excluded_middle, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_global_choice, axm_exponent, axm_tarski_universes, axm_size_limitation`
- **Definitions Used:** `def_exists_unique, def_approximation_on, def_transfinite_approximation, def_recursion_law, def_class_eq, def_subclass, def_domain_restriction, def_is_set, def_pure_graph, def_family, def_class_function, def_has_concentrated_values, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_set_function, def_transitive_class, def_ordinal_class, def_class_of_ordinals, def_binary_intersection, def_graph_agreement, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_flat_values, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_unary_intersection, def_relational_image, def_injective, def_limit_ordinal, def_family_equality_over, def_family_equality, def_is_singleton`
- **Kernel Prf Nodes:** `263 (expanded: 611692611)`
- **Standalone Certificate:** [proofs/thm_limit_recursion_approximation.html](../MKTD1/theorems/thm_limit_recursion_approximation.html)

### 3.190 `thm_ordinal_recursion_approximation` — Unique recursion approximation on every set ordinal (Theorem)

- **Identifier:** `thm_ordinal_recursion_approximation` (entry `3.190`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)((G class-function)⟶((Dom(G)=V)⟶∀(A∈On)(∃!(f:Class)ApproxOn(G,f,A)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])(([G@Class.Expression] class-function)⟶((Dom([G@Class.Expression])=V)⟶∀(A∈On)(∃!([f@Variable]:[Class@Type])ApproxOn([G@Class.Expression],[f@Class.Expression],[A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (2536 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_verum, axm_left_in_sound, axm_prop_iff_intro, axm_regularity, axm_right_in_sound, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_global_choice, axm_exponent, axm_tarski_universes, axm_size_limitation`
- **Definitions Used:** `def_exists_unique, def_subclass, def_is_set, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_approximation_on, def_transfinite_approximation, def_recursion_law, def_class_eq, def_domain_restriction, def_pure_graph, def_family, def_class_function, def_has_concentrated_values, def_big_domain, def_is_proper_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_tagged_element, def_singleton_set, def_unordered_pair, def_dunaev_ordered_pair, def_mark, def_set2, def_successor, def_set1, def_set0, def_binary_union, def_empty_set, def_pairful_class, def_second_projection, def_unary_union, def_is_set_valued, def_at_most_one, def_set_function, def_graph_agreement, def_inductive_class, def_omega, def_class_preuniverse, def_class_universe, def_universe, def_flat_values, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_unary_intersection, def_relational_image, def_injective, def_family_equality_over, def_family_equality, def_is_singleton`
- **Kernel Prf Nodes:** `2536 (expanded: 992184314)`
- **Standalone Certificate:** [proofs/thm_ordinal_recursion_approximation.html](../MKTD1/theorems/thm_ordinal_recursion_approximation.html)

### 3.191 `thm_transfinite_recursion` — Existence and uniqueness of transfinite recursion on the ordinals (Theorem)

- **Identifier:** `thm_transfinite_recursion` (entry `3.191`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)(((G class-function)∧(Dom(G)=V))⟶∃!(F:Class)RecSolution(G,F)))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])((([G@Class.Expression] class-function)∧(Dom([G@Class.Expression])=V))⟶∃!([F@Variable]:[Class@Type])RecSolution([G@Class.Expression],[F@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (48389611 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_is_set_valued, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_pure_graph, def_is_proper_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_at_most_one, def_graph_agreement, def_flat_values, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_unary_intersection, def_relational_image, def_injective, def_family_equality_over, def_family_equality, def_is_singleton`
- **Kernel Prf Nodes:** `48389611 (expanded: 68989156989)`
- **Standalone Certificate:** [proofs/thm_transfinite_recursion.html](../MKTD1/theorems/thm_transfinite_recursion.html)

### 3.192 `thm_von_neumann_stage_graph_is_class_function` — The canonical stage graph is a class function on the ordinals (Theorem)

- **Identifier:** `thm_von_neumann_stage_graph_is_class_function` (entry `3.192`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((VStageGraph class-function)∧(Dom(VStageGraph)=On))`
- **Schema of Types (Unicode):** `((VStageGraph class-function)∧(Dom(VStageGraph)=On))`
- **Proof Term:** `PAlias_prf ("and_elim1") (...)  (7 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_is_set_valued, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_pure_graph, def_is_proper_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_at_most_one, def_graph_agreement, def_flat_values, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_unary_intersection, def_relational_image, def_injective, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_powerful_class`
- **Kernel Prf Nodes:** `7 (expanded: 73299123805)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_graph_is_class_function.html](../MKTD1/theorems/thm_von_neumann_stage_graph_is_class_function.html)

### 3.193 `thm_von_neumann_stage_graph_laws` — The canonical stage graph satisfies the stage laws (Theorem)

- **Identifier:** `thm_von_neumann_stage_graph_laws` (entry `3.193`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `VStageLaws(VStageGraph)`
- **Schema of Types (Unicode):** `VStageLaws(VStageGraph)`
- **Proof Term:** `PAlias_prf ("use") (...)  (17 kernel proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_heredity, axm_prop_verum, axm_prop_iff_intro, axm_regularity, axm_right_in_sound, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_pair_set, axm_tarski_universes, axm_exponent, axm_size_limitation, axm_global_choice`
- **Definitions Used:** `def_von_neumann_stage_laws, def_class_of_ordinals, def_class_eq, def_subclass, def_is_set, def_ordinal_class, def_transitive_class, def_universal_class, def_power_class, def_binary_intersection, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_pairful_class, def_first_projection, def_tagged_projection, def_unary_union, def_class_preuniverse, def_class_universe, def_universe, def_second_projection, def_inductive_class, def_omega, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_big_domain, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph`
- **Kernel Prf Nodes:** `17 (expanded: 73585977765)`
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_graph_laws.html](../MKTD1/theorems/thm_von_neumann_stage_graph_laws.html)

### 3.194 `thm_every_set_in_von_neumann_stage` — Every set is included in a stage of the cumulative hierarchy (Theorem)

- **Identifier:** `thm_every_set_in_von_neumann_stage` (entry `3.194`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)((x set)⟶∃(a∈On)(x⊆VStageGraph(a))))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶∃(a∈On)([x@Class.Expression]⊆VStageGraph([a@Class.Expression]))))`
- **Proof Term:** `PAlias_prf ("use") (...)  (17 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_iff_intro, axm_prop_verum, axm_regularity, axm_tarski_universes, axm_heredity, axm_size_limitation, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_pair_set, axm_right_in_sound, axm_exponent, axm_omega_is_set, axm_global_choice, axm_prop_excluded_middle`
- **Definitions Used:** `def_universal_class, def_subclass, def_power_class, def_class_of_ordinals, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_is_set, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_class_eq, def_binary_intersection, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_inductive_class, def_omega, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_first_projection, def_tagged_projection, def_second_projection, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws`
- **Kernel Prf Nodes:** `17 (expanded: 73582865443)`
- **Standalone Certificate:** [proofs/thm_every_set_in_von_neumann_stage.html](../MKTD1/theorems/thm_every_set_in_von_neumann_stage.html)

### 3.195 `thm_set_rank_graph_is_class_function` — The canonical rank graph is a class function on all sets (Theorem)

- **Identifier:** `thm_set_rank_graph_is_class_function` (entry `3.195`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((SetRankGraph class-function)∧(Dom(SetRankGraph)=V))`
- **Schema of Types (Unicode):** `((SetRankGraph class-function)∧(Dom(SetRankGraph)=V))`
- **Proof Term:** `PAlias_prf ("and_elim1") (...)  (7 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_size_limitation, axm_global_choice`
- **Definitions Used:** `def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_first_projection, def_tagged_projection, def_second_projection, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws`
- **Kernel Prf Nodes:** `7 (expanded: 1911602881891)`
- **Standalone Certificate:** [proofs/thm_set_rank_graph_is_class_function.html](../MKTD1/theorems/thm_set_rank_graph_is_class_function.html)

### 3.196 `thm_set_rank_is_least_stage` — The rank of a set is the least ordinal whose stage includes the set (Theorem)

- **Identifier:** `thm_set_rank_is_least_stage` (entry `3.196`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)((x set)⟶(((SetRankGraph(x)∈On)∧(x⊆VStageGraph(SetRankGraph(x))))∧∀(b:Class)(((b∈On)∧(x⊆VStageGraph(b)))⟶(SetRankGraph(x)⊆b)))))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶(((SetRankGraph([x@Class.Expression])∈On)∧([x@Class.Expression]⊆VStageGraph(SetRankGraph([x@Class.Expression]))))∧∀([b@Variable]:[Class@Type])((([b@Class.Expression]∈On)∧([x@Class.Expression]⊆VStageGraph([b@Class.Expression])))⟶(SetRankGraph([x@Class.Expression])⊆[b@Class.Expression])))))`
- **Proof Term:** `PAlias_prf ("and_elim2") (...)  (7 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_size_limitation, axm_global_choice`
- **Definitions Used:** `def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_intersection, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_first_projection, def_tagged_projection, def_second_projection, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_von_neumann_stage_laws, def_set_rank_graph, def_set_rank_laws`
- **Kernel Prf Nodes:** `7 (expanded: 1911602881891)`
- **Standalone Certificate:** [proofs/thm_set_rank_is_least_stage.html](../MKTD1/theorems/thm_set_rank_is_least_stage.html)

### 3.197 `thm_set_rank_graph_laws` — The canonical rank graph satisfies the rank laws (Theorem)

- **Identifier:** `thm_set_rank_graph_laws` (entry `3.197`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `SetRankLaws(SetRankGraph,VStageGraph)`
- **Schema of Types (Unicode):** `SetRankLaws(SetRankGraph,VStageGraph)`
- **Proof Term:** `PAlias_prf ("use") (...)  (17 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_prop_iff_intro, axm_tarski_universes, axm_heredity, axm_size_limitation, axm_prop_verum, axm_pair_set, axm_exponent, axm_omega_is_set, axm_regularity, axm_global_choice`
- **Definitions Used:** `def_set_rank_laws, def_subclass, def_class_eq, def_successor, def_unary_union, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_first_projection, def_tagged_projection, def_second_projection, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Kernel Prf Nodes:** `17 (expanded: 2425842187108)`
- **Standalone Certificate:** [proofs/thm_set_rank_graph_laws.html](../MKTD1/theorems/thm_set_rank_graph_laws.html)

### 3.198 `thm_set_rank_emptyset` — The rank of the empty set is 0 (Theorem)

- **Identifier:** `thm_set_rank_emptyset` (entry `3.198`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(SetRankGraph(∅)=∅)`
- **Schema of Types (Unicode):** `(SetRankGraph(∅)=∅)`
- **Proof Term:** `PAlias_prf ("eq_trans") (...)  (1292 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_prop_iff_intro, axm_tarski_universes, axm_heredity, axm_size_limitation, axm_prop_verum, axm_pair_set, axm_exponent, axm_omega_is_set, axm_regularity, axm_global_choice`
- **Definitions Used:** `def_set_rank_laws, def_subclass, def_class_eq, def_successor, def_unary_union, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_first_projection, def_tagged_projection, def_second_projection, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Kernel Prf Nodes:** `1292 (expanded: 2425843274439)`
- **Standalone Certificate:** [proofs/thm_set_rank_emptyset.html](../MKTD1/theorems/thm_set_rank_emptyset.html)

### 3.199 `thm_set_rank_singleton` — The rank of a singleton is the successor of the rank of its element (Theorem)

- **Identifier:** `thm_set_rank_singleton` (entry `3.199`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(y:Class)((y set)⟶(SetRankGraph({y})=(SetRankGraph(y)∪{SetRankGraph(y)}))))`
- **Schema of Types (Unicode):** `(∀([y@Variable]:[Class@Type])(([y@Class.Expression] set)⟶(SetRankGraph({[y@Class.Expression]})=(SetRankGraph([y@Class.Expression])∪{SetRankGraph([y@Class.Expression])}))))`
- **Proof Term:** `PForaR_prf (...)  (2140244 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_prop_iff_intro, axm_tarski_universes, axm_heredity, axm_size_limitation, axm_prop_verum, axm_pair_set, axm_exponent, axm_omega_is_set, axm_regularity, axm_global_choice`
- **Definitions Used:** `def_set_rank_laws, def_subclass, def_class_eq, def_successor, def_unary_union, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_first_projection, def_tagged_projection, def_second_projection, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Kernel Prf Nodes:** `2140244 (expanded: 4337448296203)`
- **Standalone Certificate:** [proofs/thm_set_rank_singleton.html](../MKTD1/theorems/thm_set_rank_singleton.html)

### 3.200 `thm_set_rank_one` — The rank of the singleton of the empty set is 1 (Theorem)

- **Identifier:** `thm_set_rank_one` (entry `3.200`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(SetRankGraph({∅})=(∅∪{∅}))`
- **Schema of Types (Unicode):** `(SetRankGraph({∅})=(∅∪{∅}))`
- **Proof Term:** `PAlias_prf ("rewrite") (...)  (2157474 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_prop_iff_intro, axm_tarski_universes, axm_heredity, axm_size_limitation, axm_prop_verum, axm_pair_set, axm_exponent, axm_omega_is_set, axm_regularity, axm_global_choice`
- **Definitions Used:** `def_set_rank_laws, def_subclass, def_class_eq, def_successor, def_unary_union, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_first_projection, def_tagged_projection, def_second_projection, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Kernel Prf Nodes:** `2157474 (expanded: 6763291593363)`
- **Standalone Certificate:** [proofs/thm_set_rank_one.html](../MKTD1/theorems/thm_set_rank_one.html)

### 3.201 `thm_set_rank_two` — The rank of the singleton of the singleton of the empty set is 2 (Theorem)

- **Identifier:** `thm_set_rank_two` (entry `3.201`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(SetRankGraph({{∅}})=((∅∪{∅})∪{(∅∪{∅})}))`
- **Schema of Types (Unicode):** `(SetRankGraph({{∅}})=((∅∪{∅})∪{(∅∪{∅})}))`
- **Proof Term:** `PAlias_prf ("rewrite") (...)  (2157455 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_prop_iff_intro, axm_tarski_universes, axm_heredity, axm_size_limitation, axm_prop_verum, axm_pair_set, axm_exponent, axm_omega_is_set, axm_regularity, axm_global_choice`
- **Definitions Used:** `def_set_rank_laws, def_subclass, def_class_eq, def_successor, def_unary_union, def_value_at_arg, def_is_set, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_class_of_ordinals, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_ordinal_class, def_card_less, def_universal_class, def_card_less_eq, def_class_map, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_set2, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_big_domain, def_pairful_class, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_injective, def_von_neumann_stage_laws, def_first_projection, def_tagged_projection, def_second_projection, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph`
- **Kernel Prf Nodes:** `2157455 (expanded: 11100739920342)`
- **Standalone Certificate:** [proofs/thm_set_rank_two.html](../MKTD1/theorems/thm_set_rank_two.html)

### 3.202 `thm_class_universe_indexed_union_closed` — Every class-universe is closed under indexed unions (Theorem)

- **Identifier:** `thm_class_universe_indexed_union_closed` (entry `3.202`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶IndexedUnionClosed(U)))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶IndexedUnionClosed([U@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (60560693 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_iff_intro, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_global_choice, axm_prop_excluded_middle`
- **Definitions Used:** `def_indexed_union_closed, def_tight_class, def_class_universe, def_class_preuniverse, def_subclass, def_unary_union, def_transitive_class, def_card_less, def_card_less_eq, def_relational_image, def_is_set_valued, def_class_function, def_class_map, def_kuratowski_pair, def_class_eq, def_pairful_class, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_universe, def_big_domain, def_universal_class, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_injective`
- **Kernel Prf Nodes:** `60560693 (expanded: 1287543848)`
- **Standalone Certificate:** [proofs/thm_class_universe_indexed_union_closed.html](../MKTD1/theorems/thm_class_universe_indexed_union_closed.html)

### 3.203 `thm_class_universe_eq_von_neumann_stage` — Every class-universe is the stage at its class of ordinals (Theorem)

- **Identifier:** `thm_class_universe_eq_von_neumann_stage` (entry `3.203`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶(U=VStageGraph((U∩On)))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶([U@Class.Expression]=VStageGraph(([U@Class.Expression]∩On)))))`
- **Proof Term:** `PForaR_prf (...)  (80 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_iff_intro, axm_prop_disj_elim, axm_right_in_sound, axm_prop_ex_falso, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_verum, axm_regularity, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_size_limitation, axm_global_choice`
- **Definitions Used:** `def_class_universe, def_class_preuniverse, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_binary_intersection, def_hereditary_class, def_powerful_class, def_power_class, def_binary_union, def_class_eq, def_singleton_set, def_limit_ordinal, def_successor, def_empty_set, def_nonempty_limit_ordinal_class, def_set_rank_laws, def_unary_union, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_unordered_pair, def_von_neumann_stage_laws, def_maps_into, def_universal_class, def_relational_image, def_set2, def_set1, def_set0, def_inductive_class, def_omega, def_universe, def_pairful_class, def_indexed_union_closed, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_big_domain, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_is_set_valued, def_first_projection, def_tagged_projection, def_second_projection, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_unary_intersection, def_injective, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph, def_set_rank_graph, def_tight_class, def_kuratowski_pair`
- **Kernel Prf Nodes:** `80 (expanded: 2500917732022)`
- **Standalone Certificate:** [proofs/thm_class_universe_eq_von_neumann_stage.html](../MKTD1/theorems/thm_class_universe_eq_von_neumann_stage.html)

### 3.204 `thm_hf_not_class_universe` — The stage at omega is not a class-universe (Theorem)

- **Identifier:** `thm_hf_not_class_universe` (entry `3.204`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(¬(VStageGraph(ω) class-universe))`
- **Schema of Types (Unicode):** `(¬(VStageGraph(ω) class-universe))`
- **Proof Term:** `PNegR_prf (...)  (71 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_verum, axm_left_in_sound, axm_prop_iff_intro, axm_regularity, axm_prop_excluded_middle, axm_heredity, axm_right_in_sound, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_pair_set, axm_tarski_universes, axm_exponent, axm_size_limitation, axm_global_choice`
- **Definitions Used:** `def_subclass, def_is_set, def_universal_class, def_power_class, def_transitive_class, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_unary_union, def_von_neumann_stage_laws, def_class_eq, def_value_at_arg, def_is_proper_class, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_pairful_class, def_first_projection, def_tagged_projection, def_class_preuniverse, def_class_universe, def_universe, def_second_projection, def_inductive_class, def_omega, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_unary_intersection, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_big_domain, def_relational_image, def_is_set_valued, def_at_most_one, def_flat_values, def_pure_graph, def_injective, def_powerful_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton, def_von_neumann_step_generator, def_von_neumann_stage_graph`
- **Kernel Prf Nodes:** `71 (expanded: 73586004986)`
- **Standalone Certificate:** [proofs/thm_hf_not_class_universe.html](../MKTD1/theorems/thm_hf_not_class_universe.html)

### 3.205 `thm_cardinality_injects` — Every cardinality injects into its class (global choice) (Theorem)

- **Identifier:** `thm_cardinality_injects` (entry `3.205`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(|X|≼X))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(|[X@Class.Expression]|≼[X@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (122838355 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_is_set_valued, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_pure_graph, def_is_proper_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_at_most_one, def_graph_agreement, def_flat_values, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_unary_intersection, def_relational_image, def_injective, def_family_equality_over, def_family_equality, def_is_singleton`
- **Kernel Prf Nodes:** `122838355 (expanded: 71028170604)`
- **Standalone Certificate:** [proofs/thm_cardinality_injects.html](../MKTD1/theorems/thm_cardinality_injects.html)

### 3.206 `thm_universe_injects_into_ordinals` — The universal class injects into the ordinals (global choice) (Theorem)

- **Identifier:** `thm_universe_injects_into_ordinals` (entry `3.206`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(V≼On)`
- **Schema of Types (Unicode):** `(V≼On)`
- **Proof Term:** `PAlias_prf ("use") (...)  (9924288977 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_global_choice, axm_prop_excluded_middle, axm_size_limitation`
- **Definitions Used:** `def_exists_unique, def_recursion_solution, def_class_function, def_family, def_has_concentrated_values, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_is_set_valued, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_pure_graph, def_is_proper_class, def_value_at_arg, def_first_projection, def_tagged_projection, def_second_projection, def_at_most_one, def_graph_agreement, def_flat_values, def_card_less, def_card_less_eq, def_class_map, def_cardinality, def_unary_intersection, def_relational_image, def_injective, def_family_equality_over, def_family_equality, def_is_singleton`
- **Kernel Prf Nodes:** `9924288977 (expanded: 357220384944)`
- **Standalone Certificate:** [proofs/thm_universe_injects_into_ordinals.html](../MKTD1/theorems/thm_universe_injects_into_ordinals.html)

### 3.207 `thm_card_less_order` — Cardinal order: |A| (Theorem)

- **Identifier:** `thm_card_less_order` (entry `3.207`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((|X|≺|Y|)⟷(X≺Y)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((|[X@Class.Expression]|≺|[Y@Class.Expression]|)⟷([X@Class.Expression]≺[Y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (207 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_left_in_sound, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_size_limitation, axm_global_choice`
- **Definitions Used:** `def_card_less, def_card_less_eq, def_class_map, def_class_function, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_subclass, def_class_eq, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_is_set, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_universal_class, def_pairful_class, def_at_most_one, def_flat_values, def_is_proper_class, def_value_at_arg, def_pure_graph, def_is_set_valued, def_relational_image, def_injective, def_cardinality, def_binary_intersection, def_unary_intersection, def_class_of_ordinals, def_ordinal_class, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_domain_restriction, def_first_projection, def_tagged_projection, def_second_projection, def_graph_agreement, def_family_equality_over, def_family_equality, def_is_singleton`
- **Kernel Prf Nodes:** `207 (expanded: 430186187422)`
- **Standalone Certificate:** [proofs/thm_card_less_order.html](../MKTD1/theorems/thm_card_less_order.html)

### 3.208 `thm_universal_class_is_tight` — The universal class is tight (Theorem)

- **Identifier:** `thm_universal_class_is_tight` (entry `3.208`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Tight(V)`
- **Schema of Types (Unicode):** `Tight(V)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (2137023 kernel proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_iff_intro, axm_prop_verum, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_heredity, axm_pair_set, axm_right_in_sound, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_regularity, axm_global_choice, axm_size_limitation`
- **Definitions Used:** `def_is_proper_class, def_tight_class, def_subclass, def_universal_class, def_is_set, def_card_less, def_card_less_eq, def_class_eq, def_is_set_valued, def_class_function, def_class_map, def_relational_image, def_at_most_one, def_injective, def_family, def_has_concentrated_values, def_exists_unique, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_power_class, def_inductive_class, def_omega, def_unary_union, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_big_domain, def_pairful_class, def_flat_values, def_value_at_arg, def_pure_graph, def_recursion_solution, def_set_function, def_transfinite_approximation, def_recursion_law, def_approximation_on, def_binary_intersection, def_class_of_ordinals, def_ordinal_class, def_domain_restriction, def_first_projection, def_tagged_projection, def_second_projection, def_graph_agreement, def_cardinality, def_unary_intersection, def_family_equality_over, def_family_equality, def_is_singleton`
- **Kernel Prf Nodes:** `2137023 (expanded: 428891037639)`
- **Standalone Certificate:** [proofs/thm_universal_class_is_tight.html](../MKTD1/theorems/thm_universal_class_is_tight.html)

### 3.209 `thm_m_bisimulation` — Coinduction: a bisimulation on an M-type relates only equal trees (Theorem)

- **Identifier:** `thm_m_bisimulation` (entry `3.209`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(R:Class)((∀(t:Class)∀(u:Class)(((t,u)∈R)⟶((t∈MType(F))∧((u∈MType(F))∧((t(∅)=u(∅))∧∀(b∈F(t(∅)))((MTail(t,(t(∅),b)),MTail(u,(u(∅),b)))∈R))))))⟶∀(t:Class)∀(u:Class)(((t,u)∈R)⟶(t=u))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])((∀([t@Variable]:[Class@Type])∀([u@Variable]:[Class@Type])((([t@Class.Expression],[u@Class.Expression])∈[R@Class.Expression])⟶(([t@Class.Expression]∈MType([F@Class.Expression]))∧(([u@Class.Expression]∈MType([F@Class.Expression]))∧(([t@Class.Expression](∅)=[u@Class.Expression](∅))∧∀(b∈[F@Class.Expression]([t@Class.Expression](∅)))((MTail([t@Class.Expression],([t@Class.Expression](∅),[b@Class.Expression])),MTail([u@Class.Expression],([u@Class.Expression](∅),[b@Class.Expression])))∈[R@Class.Expression]))))))⟶∀([t@Variable]:[Class@Type])∀([u@Variable]:[Class@Type])((([t@Class.Expression],[u@Class.Expression])∈[R@Class.Expression])⟶([t@Class.Expression]=[u@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (19350107 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_right_in_sound, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_regularity, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle`
- **Definitions Used:** `def_class_eq, def_subclass, def_m_type, def_pure_graph, def_m_invariant, def_m_paths, def_big_domain, def_is_set, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_family, def_class_function, def_set_function, def_is_set_valued, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_m_tail`
- **Kernel Prf Nodes:** `19350107 (expanded: 79105827)`
- **Standalone Certificate:** [proofs/thm_m_bisimulation.html](../MKTD1/theorems/thm_m_bisimulation.html)

### 3.211 `thm_m_corecursion_unique` — Uniqueness of corecursion into an M-type (Theorem)

- **Identifier:** `thm_m_corecursion_unique` (entry `3.211`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(X:Class)∀(a:Class)∀(s:Class)∀(H:Class)∀(G:Class)((MCoalgHom(F,X,a,s,H)∧MCoalgHom(F,X,a,s,G))⟶FamEqOver(H,G,X)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([G@Variable]:[Class@Type])((MCoalgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[s@Class.Expression],[H@Class.Expression])∧MCoalgHom([F@Class.Expression],[X@Class.Expression],[a@Class.Expression],[s@Class.Expression],[G@Class.Expression]))⟶FamEqOver([H@Class.Expression],[G@Class.Expression],[X@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (795 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_right_in_sound, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_regularity, axm_exponent, axm_tarski_universes, axm_prop_excluded_middle`
- **Definitions Used:** `def_family_equality_over, def_class_eq, def_subclass, def_m_type, def_pure_graph, def_m_invariant, def_m_paths, def_big_domain, def_is_set, def_value_at_arg, def_unary_union, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_family, def_class_function, def_set_function, def_is_set_valued, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_m_tail, def_m_coalgebra_hom`
- **Kernel Prf Nodes:** `795 (expanded: 125500363)`
- **Standalone Certificate:** [proofs/thm_m_corecursion_unique.html](../MKTD1/theorems/thm_m_corecursion_unique.html)

### 3.213 `thm_set1_singleton` — The ordinal one is the singleton of the empty set (Theorem)

- **Identifier:** `thm_set1_singleton` (entry `3.213`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(set1={set0})`
- **Schema of Types (Unicode):** `(set1={set0})`
- **Proof Term:** `PAlias_prf ("use") (...)  (14490 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_subclass, def_class_eq, def_set1, def_successor, def_set0, def_singleton_set, def_binary_union, def_empty_set`
- **Kernel Prf Nodes:** `14490`
- **Standalone Certificate:** [proofs/thm_set1_singleton.html](../MKTD1/theorems/thm_set1_singleton.html)

### 3.214 `thm_set2_pair` — The ordinal two is the pair of zero and one (Theorem)

- **Identifier:** `thm_set2_pair` (entry `3.214`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(set2={set0,set1})`
- **Schema of Types (Unicode):** `(set2={set0,set1})`
- **Proof Term:** `PAlias_prf ("use") (...)  (49547 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_iff_intro, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_subclass, def_class_eq, def_set2, def_successor, def_set1, def_set0, def_singleton_set, def_binary_union, def_empty_set, def_unordered_pair`
- **Kernel Prf Nodes:** `49547`
- **Standalone Certificate:** [proofs/thm_set2_pair.html](../MKTD1/theorems/thm_set2_pair.html)

### 3.215 `thm_numeral_tags_distinct` — The three Dunaev pair tags are pairwise distinct (Theorem)

- **Identifier:** `thm_numeral_tags_distinct` (entry `3.215`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((¬(set0=set1))∧((¬(set0=set2))∧¬(set1=set2)))`
- **Schema of Types (Unicode):** `((¬(set0=set1))∧((¬(set0=set2))∧¬(set1=set2)))`
- **Proof Term:** `PAndR_prf (..., ...)  (92323 kernel proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_neg_elim, axm_prop_iff_intro, axm_prop_disj_elim, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_regularity`
- **Definitions Used:** `def_class_eq, def_empty_set, def_subclass, def_singleton_set, def_set0, def_set1, def_successor, def_binary_union, def_unordered_pair, def_set2, def_universal_class, def_pairful_class, def_is_set, def_power_class`
- **Kernel Prf Nodes:** `92323 (expanded: 92779)`
- **Standalone Certificate:** [proofs/thm_numeral_tags_distinct.html](../MKTD1/theorems/thm_numeral_tags_distinct.html)

## 4. Metalogical Laws (4.01-4.06) (4.01-4.06)

Explicit substitution, context encoding, co-necessitation, and reflected comprehension.

### 4.06 `thm_reduced_var_subst_laws` — Hit, miss, self and diagonal laws of SubstVar(t, x, v) (Theorem)

- **Identifier:** `thm_reduced_var_subst_laws` (entry `4.06`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((∀(t:Class)∀(x:Class)∀(v:Class)(((v=x)⟶(SubstVar(t,x,v)=t))∧((¬(v=x))⟶(SubstVar(t,x,v)=v))))∧((∀(x:Class)∀(v:Class)(SubstVar(x,x,v)=v))∧∀(a:Class)∀(x:Class)(SubstVar(a,x,x)=a)))`
- **Schema of Types (Unicode):** `((∀([t@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([v@Variable]:[Class@Type])((([v@Class.Expression]=[x@Class.Expression])⟶(SubstVar([t@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[t@Class.Expression]))∧((¬([v@Class.Expression]=[x@Class.Expression]))⟶(SubstVar([t@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[v@Class.Expression]))))∧((∀([x@Variable]:[Class@Type])∀([v@Variable]:[Class@Type])(SubstVar([x@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[v@Class.Expression]))∧∀([a@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])(SubstVar([a@Class.Expression],[x@Class.Expression],[x@Class.Expression])=[a@Class.Expression])))`
- **Proof Term:** `PAndR_prf (..., ...)  (3196 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_prop_iff_forward, axm_prop_iff_backward, axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_excluded_middle`
- **Definitions Used:** `def_reduced_var_subst, def_subclass, def_is_set, def_class_eq`
- **Kernel Prf Nodes:** `3196`
- **Kernel Note:** Kernel theorem thm_reduced_var_subst_laws, for arbitrary classes: the hit law (v = x) -> (SubstVar(t, x, v) = t), the miss law (~(v = x)) -> (SubstVar(t, x, v) = v), SubstVar(x, x, v) = v and SubstVar(a, x, x) = a.
- **Standalone Certificate:** [proofs/thm_reduced_var_subst_laws.html](../MKTD1/theorems/thm_reduced_var_subst_laws.html)

## 5. Incompleteness-Related Statements (5.01-5.02) (5.01-5.02)

Formalized Löb's theorem and Gödel's second incompleteness theorem.

### 5.01 `thm_loeb` — Löb's theorem (Theorem)

- **Identifier:** `thm_loeb` (entry `5.01`, kind: `Theorem`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)(ℱ,[]⊢‹(𝒯,[]⊢‹(𝒯,[]⊢𝛗)⟶⟦𝛗⟧›)⟶(𝒯,[]⊢𝛗)›))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])(ℱ,[]⊢‹(𝒯,[]⊢‹(𝒯,[]⊢[𝛗@Fm.Expression])⟶⟦[𝛗@Fm.Expression]⟧›)⟶(𝒯,[]⊢[𝛗@Fm.Expression])›))`
- **Proof Term:** `PKernelDef_prf ("thm_loeb")  (1 kernel proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: thm_loeb (this entry)`
- **Kernel Prf Nodes:** `1`
- **Kernel Note:** Not derived: the kernel accepts this statement as an unchecked postulate of the same name, and every entry that uses it shows Depends on Unchecked. Stated in ℱ (since 2026-12-05, #8194; before, in an unspecified elementary metatheory ℰ): it says that Löb's theorem holds for the r.e. base theory 𝒯. It is not a derivation in 𝒯 itself: 𝒯 has no derivability conditions D1-D3 for Holds(𝒯, .), and without them the statement read in 𝒯 is false in some structure. In the model it is true because replacing every Holds(𝒯, .) by ⊤ maps 𝒯-derivations to 𝒯-derivations (docs/models/mktd1_model.tex). An informal outline, not connected to the kernel, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/thm_loeb.html](../MKTD1/theorems/thm_loeb.html)

### 5.02 `thm_second_incompleteness` — Gödel's second incompleteness theorem (Theorem)

- **Identifier:** `thm_second_incompleteness` (entry `5.02`, kind: `Theorem`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(ℱ,[]⊢‹(¬(𝒯,[]⊢‹⊥›))⟶¬(𝒯,[]⊢‹¬(𝒯,[]⊢‹⊥›)›)›)`
- **Schema of Types (Unicode):** `(ℱ,[]⊢‹(¬(𝒯,[]⊢‹⊥›))⟶¬(𝒯,[]⊢‹¬(𝒯,[]⊢‹⊥›)›)›)`
- **Proof Term:** `PKernelDef_prf ("thm_second_incompleteness")  (1 kernel proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: thm_second_incompleteness (this entry)`
- **Kernel Prf Nodes:** `1`
- **Kernel Note:** Not derived: the kernel accepts this statement as an unchecked postulate of the same name, and it depends on thm_loeb. It is about the r.e. base theory 𝒯 and is stated in ℱ, as thm_loeb (#8194, 2026-12-05); it does not apply to ℱ, which is not r.e. An informal outline, not connected to the kernel, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/thm_second_incompleteness.html](../MKTD1/theorems/thm_second_incompleteness.html)

