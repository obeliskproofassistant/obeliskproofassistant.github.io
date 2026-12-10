<!-- AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND.
     Source files: set_theory_prover/program/newchecker.ML,
                   set_theory_prover/program/types/typetheory.ML,
                   set_theory_prover/program/types/foundations.ML,
                   set_theory_prover/program/types/entries.ML
     Generator:    set_theory_prover/program/MKTD1_html_generator.ML
     Regenerate:   cd /botworkspace/set_theory_prover/program && poly -q --use export_MKTD1.ML
-->

# Obelisk Proof Assistant — Theorems & Inference Rules Gallery (MKTD1-system)

Agent-friendly Markdown edition of all 75 kernel theorems and inference rules in `MKTD1-system`.

- **Machine-Readable JSON Database:** [theory_db.json](theory_db.json)
- **MKTD3-system Formulas-as-Types Markdown:** [MKTD3_library.md](MKTD3_library.md)
- **MKTD3-system JSON Database:** [MKTD3_library.json](MKTD3_library.json)
- **Plain-Text Specification:** [MKTD1_entries.txt](MKTD1_entries.txt)

## 1. Propositional Logic (1.01-1.15) (1.01-1.15)

Classical propositional calculus axiom schemas (A01-A13) and Modus Ponens.

### 1.14 `rul_modus_ponens` — Modus Ponens (Inference Rule)

- **Identifier:** `rul_modus_ponens` (entry `1.14`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛂⟧, (⟦𝛂⟧⟶⟦𝛃⟧) ─── ⟦𝛃⟧)`
- **Schema of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧, (⟦[𝛂@Fm.Expression]⟧⟶⟦[𝛃@Fm.Expression]⟧) ─── ⟦[𝛃@Fm.Expression]⟧)`
- **Proof Term:** `inference rule; kernel proof node: PMP_prf (..., ...)`
- **Judgements:** `[(𝛂:Fm), (𝛃:Fm)]`
- **Standalone Certificate:** [proofs/rul_modus_ponens.html](../MKTD1/rules/rul_modus_ponens.html)

## 2. Predicate Logic (2.01-2.06) (2.01-2.06)

Quantifier instantiation, variable-binding abstraction rules, and non-empty discourse domain over Classes in MKTD1-theory.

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
- **Side Condition:** `NFV(X,x,(𝛃:Fm)) ∧ (¬Ctx.IFV(x,Γ))`
- **Kernel Note:** Bernays' first quantifier rule, stated for theorems (empty context Γ = []); the second side condition is for the kernel rule with a context Γ.
- **Standalone Certificate:** [proofs/rul_forall_abstraction.html](../MKTD1/rules/rul_forall_abstraction.html)

### 2.05 `rul_exists_abstraction` — Exists Abstraction (Inference Rule)

- **Identifier:** `rul_exists_abstraction` (entry `2.05`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((⟦𝛂⟧⟶⟦𝛃⟧) ─── ((∃(⦃x⦄:⟦X⟧)⟦𝛂⟧)⟶⟦𝛃⟧))`
- **Schema of Types (Unicode):** `((⟦[𝛂@Fm.Expression]⟧⟶⟦[𝛃@Fm.Expression]⟧) ─── ((∃([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧)⟶⟦[𝛃@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PExisL_prf (...)`
- **Judgements:** `[(X:Type), (x:Variable), (𝛂:Fm), (𝛃:Fm)]`
- **Side Condition:** `NFV(X,x,(𝛃:Fm)) ∧ (¬Ctx.IFV(x,Γ))`
- **Kernel Note:** Bernays' second quantifier rule, stated for theorems (empty context Γ = []); the second side condition is for the kernel rule with a context Γ.
- **Standalone Certificate:** [proofs/rul_exists_abstraction.html](../MKTD1/rules/rul_exists_abstraction.html)

### 2.06 `rul_generalisation` — Generalisation (admissible rule) (Inference Rule)

- **Identifier:** `rul_generalisation` (entry `2.06`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛂⟧ ─── (∀(⦃x⦄:⟦X⟧)⟦𝛂⟧))`
- **Schema of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧ ─── (∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PForaR_prf (...)`
- **Judgements:** `[(x:Variable), (X:Type), (𝛂:Fm)]`
- **Kernel Note:** Stated for theorems (empty context, where ¬Ctx.IFV(x, []) holds trivially). It is derivable from 1.13 axm_prop_verum and 2.04 rul_forall_abstraction with 𝛃 := ⊤. For a non-empty context Γ see 4.02 axm_meta_generalisation, which requires ¬Ctx.IFV(v, Γ).
- **Standalone Certificate:** [proofs/rul_generalisation.html](../MKTD1/rules/rul_generalisation.html)

## 3. Set/Class-Theoretic Foundations (3.01-3.150) (3.01-3.150)

Impredicative Morse-Kelley (MKTD1-theory) class comprehension, sethood, ordinals, Dunaev pairs, cardinals, universes, and reflection.

### 3.07 `thm_empty_set_is_subclass` — Example: “The empty class is a subclass of any class” statement (Theorem)

- **Identifier:** `thm_empty_set_is_subclass` (entry `3.07`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(∅⊆X))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(∅⊆[X@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (95 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso`
- **Definitions Used:** `def_empty_set, def_iff, def_subclass`
- **Kernel Prf Nodes:** `95`
- **Kernel Note:** Derived theorem in MKTD1 from def_subclass, def_empty_set, and axm_prop_ex_falso; checked in MKTD3 as thm_26_emptyset_is_subclass and thm_95_emptyset_subset_all.
- **Standalone Certificate:** [proofs/thm_empty_set_is_subclass.html](../MKTD1/theorems/thm_empty_set_is_subclass.html)

### 3.10 `thm_extensionality` — “Extensionality” (Theorem)

- **Identifier:** `thm_extensionality` (entry `3.10`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((∀(z:Class)((z∈X)⟷(z∈Y)))⟶(X=Y)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈[X@Class.Expression])⟷([z@Class.Expression]∈[Y@Class.Expression])))⟶([X@Class.Expression]=[Y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (132 kernel proof nodes)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_iff, def_subclass, def_class_eq`
- **Kernel Prf Nodes:** `132`
- **Kernel Note:** Derived from the definition of class equality, (A = B) ⟷ ((A ⊆ B) ∧ (B ⊆ A)), and 3.06 def_subclass. Its converse is 3.08 axm_left_in_sound.
- **Standalone Certificate:** [proofs/thm_extensionality.html](../MKTD1/theorems/thm_extensionality.html)

### 3.11 `thm_intensionality` — “Intensionality”(admissible) (Theorem)

- **Identifier:** `thm_intensionality` (entry `3.11`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)(((X set)∧(Y set))⟶((∀(W:Class)((X∈W)⟷(Y∈W)))⟶(X=Y))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((([X@Class.Expression] set)∧([Y@Class.Expression] set))⟶((∀([W@Variable]:[Class@Type])(([X@Class.Expression]∈[W@Class.Expression])⟷([Y@Class.Expression]∈[W@Class.Expression])))⟶([X@Class.Expression]=[Y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (277 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension`
- **Definitions Used:** `def_subclass, def_iff, def_class_eq`
- **Kernel Prf Nodes:** `277`
- **Kernel Note:** Take W := {u | u = X}. X is a set, so X ∈ W; hence Y ∈ W, that is Y = X.
- **Standalone Certificate:** [proofs/thm_intensionality.html](../MKTD1/theorems/thm_intensionality.html)

### 3.18 `thm_ordinals_is_ordinal` — The class of all ordinals is an ordinal class (Theorem)

- **Identifier:** `thm_ordinals_is_ordinal` (entry `3.18`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ord(On)`
- **Schema of Types (Unicode):** `Ord(On)`
- **Proof Term:** `PMP_prf (..., ...)  (555 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension`
- **Definitions Used:** `def_is_set, def_iff, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass`
- **Kernel Prf Nodes:** `555`
- **Kernel Note:** Kernel proof term (thm_on_is_ordinal and thm_on_is_transitive : Thm); combined with thm_not_in_self, this directly yields the Burali-Forti properness theorem (thm_burali_forti_on_proper : Proper(On)).
- **Standalone Certificate:** [proofs/thm_ordinals_is_ordinal.html](../MKTD1/theorems/thm_ordinals_is_ordinal.html)

### 3.23 `thm_simple_conditional_true` — simple_if at true (polymorphic non-dependent conditional over Type) (Theorem)

- **Identifier:** `thm_simple_conditional_true` (entry `3.23`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(⟦IF ⊤ THEN A ELSE B FI⟧=A))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(⟦IF ⊤ THEN [A@Class.Expression] ELSE [B@Class.Expression] FI⟧=[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (329 kernel proof nodes)`
- **Axioms Used:** `axm_prop_verum, axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_class_eq, def_iff, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `329`
- **Kernel Note:** The polymorphic conditional simple_if(T, b, t1, t2) on the elements of a type T: in MKTD1 a type is a class and Bool is {⊤, ⊥}, so its computation rules are those of the class conditional 3.22 def_class_conditional. This is the rule for b = ⊤ (the rule for b = ⊥ is thm_simple_conditional_false), derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_simple_conditional_true.html](../MKTD1/theorems/thm_simple_conditional_true.html)

### 3.24 `thm_simple_conditional_false` — simple_if at false (polymorphic non-dependent conditional over Type) (Theorem)

- **Identifier:** `thm_simple_conditional_false` (entry `3.24`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)(⟦IF ⊥ THEN A ELSE B FI⟧=B))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(⟦IF ⊥ THEN [A@Class.Expression] ELSE [B@Class.Expression] FI⟧=[B@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (330 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_class_eq, def_iff, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `330`
- **Kernel Note:** The second computation rule of the polymorphic conditional (the first is thm_simple_conditional_true): with b = ⊥ the conditional selects its second branch; derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_simple_conditional_false.html](../MKTD1/theorems/thm_simple_conditional_false.html)

### 3.25 `thm_dependent_conditional_true` — if_dep at true (dependent conditional over (Bool → Type)) (Theorem)

- **Identifier:** `thm_dependent_conditional_true` (entry `3.25`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(y:Class)∀(X:Class)∀(Y:Class)((x∈X)⟶(⟦IF ⊤ THEN x ELSE y FI⟧∈⟦IF ⊤ THEN X ELSE Y FI⟧)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([x@Class.Expression]∈[X@Class.Expression])⟶(⟦IF ⊤ THEN [x@Class.Expression] ELSE [y@Class.Expression] FI⟧∈⟦IF ⊤ THEN [X@Class.Expression] ELSE [Y@Class.Expression] FI⟧)))`
- **Proof Term:** `PForaR_prf (...)  (1479 kernel proof nodes)`
- **Axioms Used:** `axm_prop_verum, axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_left_in_sound`
- **Definitions Used:** `def_class_eq, def_iff, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `1479`
- **Kernel Note:** The dependent version of thm_simple_conditional_true: the type T(b) of the result depends on the Boolean b. For the family T(⊤) = X, T(⊥) = Y the selected element lies in the selected type IF b THEN X ELSE Y FI; derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_dependent_conditional_true.html](../MKTD1/theorems/thm_dependent_conditional_true.html)

### 3.26 `thm_dependent_conditional_false` — if_dep at false (dependent conditional over (Bool → Type)) (Theorem)

- **Identifier:** `thm_dependent_conditional_false` (entry `3.26`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(y:Class)∀(X:Class)∀(Y:Class)((y∈Y)⟶(⟦IF ⊥ THEN x ELSE y FI⟧∈⟦IF ⊥ THEN X ELSE Y FI⟧)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])(([y@Class.Expression]∈[Y@Class.Expression])⟶(⟦IF ⊥ THEN [x@Class.Expression] ELSE [y@Class.Expression] FI⟧∈⟦IF ⊥ THEN [X@Class.Expression] ELSE [Y@Class.Expression] FI⟧)))`
- **Proof Term:** `PForaR_prf (...)  (1483 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_right_in_sound, axm_left_in_sound`
- **Definitions Used:** `def_class_eq, def_iff, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `1483`
- **Kernel Note:** The second branch of the dependent conditional (the first is thm_dependent_conditional_true): for b = ⊥ the selected element y lies in the selected type IF ⊥ THEN X ELSE Y FI = Y; derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/thm_dependent_conditional_false.html](../MKTD1/theorems/thm_dependent_conditional_false.html)

### 3.39 `thm_family_evaluation` — Evaluation of “Family Value” via semi-singleton subsets (Theorem)

- **Identifier:** `thm_family_evaluation` (entry `3.39`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(x:Class)(((F family)∧(x∈Dom(F)))⟶(F(x)=⋃{s|(x,s)∈F})))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])((([F@Class.Expression] family)∧([x@Class.Expression]∈Dom([F@Class.Expression])))⟶([F@Class.Expression]([x@Class.Expression])=⋃{[s@Class.Expression]|([x@Class.Expression],[s@Class.Expression])∈[F@Class.Expression]})))`
- **Proof Term:** `PForaR_prf (...)  (678 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim`
- **Definitions Used:** `def_value_at_arg, def_big_domain, def_iff, def_class_eq, def_subclass, def_is_set`
- **Kernel Prf Nodes:** `678`
- **Kernel Note:** Kernel proof thm_3_37_family_eval_when_defined: x ∈ Dom(F) gives ∃s((x, s) ∈ F) by 3.21 def_big_domain, so the conditional of 3.27 def_value_at_arg takes its THEN branch (conditional law, derived from IfDef): F(x) = ⋃{ s : Class | (x, s) ∈ F }. The family hypothesis is not used.
- **Standalone Certificate:** [proofs/thm_family_evaluation.html](../MKTD1/theorems/thm_family_evaluation.html)

### 3.40 `thm_sigma_model` — “Dependent Sum (Sigma-Type)” model over a family (Theorem)

- **Identifier:** `thm_sigma_model` (entry `3.40`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(x:Class)∀(y:Class)((B family)⟶(((x∈Dom(B))∧(y∈B(x)))⟷((x,y)∈{s|∃(a:Class)∃(b:Class)((s=(a,b))∧((a∈Dom(B))∧(b∈B(a))))}))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(([B@Class.Expression] family)⟶((([x@Class.Expression]∈Dom([B@Class.Expression]))∧([y@Class.Expression]∈[B@Class.Expression]([x@Class.Expression])))⟷(([x@Class.Expression],[y@Class.Expression])∈{[s@Class.Expression]|∃([a@Variable]:[Class@Type])∃([b@Variable]:[Class@Type])(([s@Class.Expression]=([a@Class.Expression],[b@Class.Expression]))∧(([a@Class.Expression]∈Dom([B@Class.Expression]))∧([b@Class.Expression]∈[B@Class.Expression]([a@Class.Expression]))))}))))`
- **Proof Term:** `PForaR_prf (...)  (1005689 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_pair_set, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_tarski_universes, axm_heredity, axm_exponent, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_is_set, def_iff, def_binary_union, def_subclass, def_class_eq, def_unordered_pair, def_unary_union, def_singleton_set, def_power_class, def_inductive_class, def_omega, def_empty_set, def_universe, def_class_universe, def_transitive_class, def_dunaev_ordered_pair, def_universal_class, def_pairful_class, def_value_at_arg`
- **Kernel Prf Nodes:** `1005689 (expanded: 1252228)`
- **Kernel Note:** (→) x and y are sets, so (x, y) is a set and lies in the comprehension class with a := x, b := y. (←) Comprehension gives (x, y) = (a, b), and injectivity of the Dunaev pair (3.79 thm_dunaev_first_projection, 3.80 thm_dunaev_second_projection) gives x = a and y = b.
- **Standalone Certificate:** [proofs/thm_sigma_model.html](../MKTD1/theorems/thm_sigma_model.html)

### 3.41 `thm_pi_predicate_model` — “Dependent Product (Pi-Type)” predicate and section model (Theorem)

- **Identifier:** `thm_pi_predicate_model` (entry `3.41`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(f:Class)(((B family)∧((f family)∧((Dom(f)=Dom(B))∧∀(u:Class)((u∈Dom(B))⟶(f(u)∈B(u))))))⟶∀(x:Class)((x∈Dom(B))⟶(f(x)∈B(x)))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])((([B@Class.Expression] family)∧(([f@Class.Expression] family)∧((Dom([f@Class.Expression])=Dom([B@Class.Expression]))∧∀([u@Variable]:[Class@Type])(([u@Class.Expression]∈Dom([B@Class.Expression]))⟶([f@Class.Expression]([u@Class.Expression])∈[B@Class.Expression]([u@Class.Expression]))))))⟶∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))⟶([f@Class.Expression]([x@Class.Expression])∈[B@Class.Expression]([x@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (25 kernel proof nodes)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none)`
- **Kernel Prf Nodes:** `25`
- **Kernel Note:** In MKTD1 the predicate (f : Π(B)) is an abbreviation: f is a family with the same domain as B, and f(u) ∈ B(u) for every u ∈ Dom(B). Unfolding the abbreviation gives the displayed law. The rules of the Pi-type on a named class are def_dependent_product, thm_dependent_product_application, thm_dependent_product_lambda and thm_dependent_product_extensionality.
- **Standalone Certificate:** [proofs/thm_pi_predicate_model.html](../MKTD1/theorems/thm_pi_predicate_model.html)

### 3.60 `thm_universal_class_inductive` — Class of all sets is successor-inductive (Peano-inductive) (Theorem)

- **Identifier:** `thm_universal_class_inductive` (entry `3.60`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ind(V)`
- **Schema of Types (Unicode):** `Ind(V)`
- **Proof Term:** `PMP_prf (..., ...)  (3417 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_verum, axm_pair_set, axm_tarski_universes, axm_right_in_sound`
- **Definitions Used:** `def_empty_set, def_iff, def_subclass, def_universal_class, def_unordered_pair, def_pairful_class, def_unary_union, def_universe, def_class_universe, def_transitive_class, def_singleton_set, def_class_eq, def_is_set, def_binary_union, def_inductive_class`
- **Kernel Prf Nodes:** `3417 (expanded: 4048)`
- **Kernel Note:** Kernel proof thm_3_58_v_inductive: ∅ ∈ V (3.59 axm_omega_is_set, 3.12 axm_heredity); for a ∈ V, V is pairful (PairSetAx) and closed under ⋃ (3.104 thm_union), so a ∪ {a} = ⋃{a, {a}} ∈ V; folded with 3.57 def_inductive_class.
- **Standalone Certificate:** [proofs/thm_universal_class_inductive.html](../MKTD1/theorems/thm_universal_class_inductive.html)

### 3.61 `thm_omega_inductive` — Intersection of all successor-inductive (Peano-inductive) classes is a successor-inductive class itself (ω is the ⊆-least successor-inductive class) (Theorem)

- **Identifier:** `thm_omega_inductive` (entry `3.61`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ind(ω)`
- **Schema of Types (Unicode):** `Ind(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (160 kernel proof nodes)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_inductive_class, def_iff, def_omega`
- **Kernel Prf Nodes:** `160`
- **Kernel Note:** Ind(ω) follows from 3.58 def_omega and 3.57 def_inductive_class alone: 3.58 def_omega has no (x set) guard, so ∅ ∈ ω and closure under successor hold directly. Together with 3.58 def_omega, ω is the ⊆-least inductive class.
- **Standalone Certificate:** [proofs/thm_omega_inductive.html](../MKTD1/theorems/thm_omega_inductive.html)

### 3.62 `thm_ordinals_inductive` — Class of all ordinal numbers is successor-inductive (Peano-inductive) (Theorem)

- **Identifier:** `thm_ordinals_inductive` (entry `3.62`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ind(On)`
- **Schema of Types (Unicode):** `Ind(On)`
- **Proof Term:** `PMP_prf (..., ...)  (2611 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_exponent`
- **Definitions Used:** `def_empty_set, def_iff, def_subclass, def_transitive_class, def_ordinal_class, def_class_of_ordinals, def_binary_union, def_is_set, def_power_class, def_singleton_set, def_class_eq, def_inductive_class`
- **Kernel Prf Nodes:** `2611 (expanded: 2705)`
- **Kernel Note:** No union axiom is needed: for a transitive set a, a ∪ {a} ⊆ 𝒫(a), so a ∪ {a} is a set by 3.13 axm_exponent and 3.12 axm_heredity, and it is an ordinal.
- **Standalone Certificate:** [proofs/thm_ordinals_inductive.html](../MKTD1/theorems/thm_ordinals_inductive.html)

### 3.63 `thm_omega_transitive` — ω is transitive (Theorem)

- **Identifier:** `thm_omega_transitive` (entry `3.63`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Tr(ω)`
- **Schema of Types (Unicode):** `Tr(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (2508 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_right_in_sound`
- **Definitions Used:** `def_empty_set, def_iff, def_subclass, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_is_set, def_binary_union, def_singleton_set, def_class_eq`
- **Kernel Prf Nodes:** `2508 (expanded: 2696)`
- **Kernel Note:** Kernel proof term (thm_3_61_omega_transitive : Thm): proved by Peano induction on the inductive class { a : Class | (a in ω) /\ ((a c= ω) /\ (a ordinal)) } via def_omega.
- **Standalone Certificate:** [proofs/thm_omega_transitive.html](../MKTD1/theorems/thm_omega_transitive.html)

### 3.64 `thm_omega_ordinal` — ω is ordinal (Theorem)

- **Identifier:** `thm_omega_ordinal` (entry `3.64`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ord(ω)`
- **Schema of Types (Unicode):** `Ord(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (5043 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_right_in_sound`
- **Definitions Used:** `def_empty_set, def_iff, def_subclass, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_is_set, def_binary_union, def_singleton_set, def_class_eq`
- **Kernel Prf Nodes:** `5043 (expanded: 5419)`
- **Kernel Note:** Kernel proof term (thm_3_62_omega_ordinal : Thm): proved by Peano induction on { a : Class | (a in ω) /\ ((a c= ω) /\ (a ordinal)) } showing both Tr(ω) and that every element of ω is a transitive ordinal.
- **Standalone Certificate:** [proofs/thm_omega_ordinal.html](../MKTD1/theorems/thm_omega_ordinal.html)

### 3.65 `thm_omega_in_ordinals` — ω is in the class of all ordinal numbers (sets) (Theorem)

- **Identifier:** `thm_omega_in_ordinals` (entry `3.65`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(ω∈On)`
- **Schema of Types (Unicode):** `(ω∈On)`
- **Proof Term:** `PMP_prf (..., ...)  (5103 kernel proof nodes)`
- **Axioms Used:** `axm_omega_is_set, axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_heredity, axm_right_in_sound`
- **Definitions Used:** `def_empty_set, def_iff, def_subclass, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_is_set, def_binary_union, def_singleton_set, def_class_eq, def_class_of_ordinals`
- **Kernel Prf Nodes:** `5103 (expanded: 5479)`
- **Kernel Note:** Kernel proof term (thm_3_63_omega_in_on : Thm): combines axm_omega_is_set (POmegaSetAx_prf) with Ord(ω) (thm_3_62_omega_ordinal) via def_class_of_ordinals.
- **Standalone Certificate:** [proofs/thm_omega_in_ordinals.html](../MKTD1/theorems/thm_omega_in_ordinals.html)

### 3.67 `thm_omega_cardinal` — ω is cardinal (Theorem)

- **Identifier:** `thm_omega_cardinal` (entry `3.67`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Card(ω)`
- **Schema of Types (Unicode):** `Card(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (22 kernel proof nodes)`
- **Axioms Used:** `axm_omega_is_set, axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_heredity, axm_right_in_sound, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_disj_elim, axm_exponent, axm_prop_excluded_middle`
- **Definitions Used:** `def_empty_set, def_iff, def_subclass, def_inductive_class, def_omega, def_transitive_class, def_ordinal_class, def_is_set, def_binary_union, def_singleton_set, def_class_eq, def_class_of_ordinals, def_big_domain, def_dunaev_ordered_pair, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_value_at_arg, def_unary_union, def_is_proper_class, def_flat_values, def_pure_graph, def_family, def_is_set_valued, def_class_function, def_relational_image, def_injective_class_function, def_card_less_eq, def_cardinality, def_binary_intersection, def_unary_intersection, def_is_cardinal`
- **Kernel Prf Nodes:** `22 (expanded: 60356744)`
- **Kernel Note:** By 3.66 def_is_cardinal with K := ω it suffices that |ω| = ω (3.43 def_cardinality). |ω| ⊆ ω because the identity on ω witnesses ω ≼ ω. ω ⊆ |ω| uses two inductions: every ordinal a satisfies n ∈ a or a ⊆ n for each n ∈ ω (EpsIndAx), and the finite pigeonhole principle ¬(ω ≼ n) for n ∈ ω.
- **Standalone Certificate:** [proofs/thm_omega_cardinal.html](../MKTD1/theorems/thm_omega_cardinal.html)

### 3.68 `thm_ordinals_cardinal` — On is a cardinal class (Theorem)

- **Identifier:** `thm_ordinals_cardinal` (entry `3.68`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Card(On)`
- **Schema of Types (Unicode):** `Card(On)`
- **Proof Term:** `PMP_prf (..., ...)  (1141 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_verum, axm_size_limitation, axm_card_less_order, axm_prop_neg_elim, axm_prop_ex_falso`
- **Definitions Used:** `def_cardinality, def_binary_intersection, def_iff, def_is_set, def_subclass, def_universal_class, def_card_less, def_unary_intersection, def_class_eq, def_is_cardinal`
- **Kernel Prf Nodes:** `1141`
- **Kernel Note:** Witness K := V in 3.66 def_is_cardinal. No ordinal a satisfies V ≼ a: such an a is a set, hence a ∈ V, and size limitation (3.45 axm_size_limitation) with CardLessOrderAx gives a ≺ V, a contradiction. So the intersection in 3.43 def_cardinality is taken over the empty class, and |V| = On.
- **Standalone Certificate:** [proofs/thm_ordinals_cardinal.html](../MKTD1/theorems/thm_ordinals_cardinal.html)

### 3.69 `thm_universal_class_not_cardinal` — Class of all sets is not a cardinal class (Theorem)

- **Identifier:** `thm_universal_class_not_cardinal` (entry `3.69`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(¬Card(V))`
- **Schema of Types (Unicode):** `(¬Card(V))`
- **Proof Term:** `PNegR_prf (...)  (5723 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_pair_set, axm_prop_verum, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_right_in_sound, axm_prop_neg_elim`
- **Definitions Used:** `def_is_cardinal, def_iff, def_universal_class, def_unordered_pair, def_pairful_class, def_empty_set, def_subclass, def_singleton_set, def_class_eq, def_cardinality, def_binary_intersection, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class`
- **Kernel Prf Nodes:** `5723 (expanded: 6099)`
- **Kernel Note:** Kernel proof term (thm_3_67_v_not_cardinal : Thm): proved from first principles by constructing {{emptyset}} in V, showing {{emptyset}} is not transitive and hence not in On, whereas |K| c= On for every class K.
- **Standalone Certificate:** [proofs/thm_universal_class_not_cardinal.html](../MKTD1/theorems/thm_universal_class_not_cardinal.html)

### 3.71 `thm_universal_class_is_class_universe` — The class of all sets is a class-universe (Theorem)

- **Identifier:** `thm_universal_class_is_class_universe` (entry `3.71`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(V class-universe)`
- **Schema of Types (Unicode):** `(V class-universe)`
- **Proof Term:** `PMP_prf (..., ...)  (910 kernel proof nodes)`
- **Axioms Used:** `axm_omega_is_set, axm_prop_verum, axm_class_comprehension, axm_left_in_sound, axm_heredity, axm_exponent, axm_card_less_order, axm_size_limitation, axm_pair_set`
- **Definitions Used:** `def_iff, def_universal_class, def_is_set, def_subclass, def_transitive_class, def_hereditary_class, def_powerful_class, def_card_less, def_tight_class, def_unordered_pair, def_pairful_class, def_class_universe`
- **Kernel Prf Nodes:** `910`
- **Kernel Note:** The proof unfolds 3.70 def_class_universe into six parts and proves each: ω ∈ V (3.59 axm_omega_is_set); V is transitive; hereditary (3.12 axm_heredity); powerful (3.13 axm_exponent); tight (3.45 axm_size_limitation with CardLessOrderAx, which reflects global choice V ≈ On); pairful (pair sets, 3.51 def_unordered_pair).
- **Standalone Certificate:** [proofs/thm_universal_class_is_class_universe.html](../MKTD1/theorems/thm_universal_class_is_class_universe.html)

### 3.73 `thm_transitive_class_induction` — General form of the transfinite ∈-induction principle on a transitive class (Theorem)

- **Identifier:** `thm_transitive_class_induction` (entry `3.73`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)((Tr(K)∧((K∩𝒫(A))⊆A))⟶(K⊆A)))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((Tr([K@Class.Expression])∧(([K@Class.Expression]∩𝒫([A@Class.Expression]))⊆[A@Class.Expression]))⟶([K@Class.Expression]⊆[A@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1224 kernel proof nodes)`
- **Axioms Used:** `axm_prop_verum, axm_class_comprehension, axm_left_in_sound, axm_regularity`
- **Definitions Used:** `def_is_set, def_iff, def_universal_class, def_power_class, def_transitive_class, def_subclass, def_binary_intersection`
- **Kernel Prf Nodes:** `1224`
- **Kernel Note:** Proved from 3.14 axm_regularity applied to W = {x | (x ∈ K) ⟶ (x ∈ A)}. This is ∈-induction, not the successor induction of 3.57 def_inductive_class.
- **Standalone Certificate:** [proofs/thm_transitive_class_induction.html](../MKTD1/theorems/thm_transitive_class_induction.html)

### 3.74 `rul_soundness_of_full_theory` — Soundness of the theory 𝘍 (Inference Rule)

- **Identifier:** `rul_soundness_of_full_theory` (entry `3.74`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((𝘍,[]⊢𝛂) ─── ⟦𝛂⟧)`
- **Schema of Types (Unicode):** `((𝘍,[]⊢[𝛂@Fm.Expression]) ─── ⟦[𝛂@Fm.Expression]⟧)`
- **Proof Term:** `inference rule; kernel proof node: PCredo_prf (...)`
- **Kernel Note:** ⟦φ⟧ means that φ is true in the fixed intended model M. 3.74 rul_soundness_of_full_theory-3.76 stm_negation_completeness_of_full_theory and 4.03 axm_meta_conecessitation are reflective formulas (they mention derivability), so they never occur inside a class comprehension or a definition, which take only object-level formulas (Fm₀). For this reason the diagonal lemma cannot produce a liar sentence or a Löb fixed point ψ ⟷ ((𝘍, [] ⊢ ψ) ⟶ φ).
- **Standalone Certificate:** [proofs/rul_soundness_of_full_theory.html](../MKTD1/rules/rul_soundness_of_full_theory.html)

### 3.79 `thm_dunaev_first_projection` — First projection of Dunaev's tagged ordered pair (Theorem)

- **Identifier:** `thm_dunaev_first_projection` (entry `3.79`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)({a|{{{{a}}},{∅}}∈(A,B)}=A))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])({[a@Class.Expression]|{{{{[a@Class.Expression]}}},{∅}}∈([A@Class.Expression],[B@Class.Expression])}=[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (40487 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_left_in_sound, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_iff, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_subclass, def_class_eq, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_is_set, def_power_class`
- **Kernel Prf Nodes:** `40487 (expanded: 41145)`
- **Kernel Note:** The first component is recovered by the tag 1 = {∅}, also when A and B are proper classes. With 3.80 thm_dunaev_second_projection this gives injectivity of the pair: (A, B) = (C, D) ⟶ ((A = C) ∧ (B = D)).
- **Standalone Certificate:** [proofs/thm_dunaev_first_projection.html](../MKTD1/theorems/thm_dunaev_first_projection.html)

### 3.80 `thm_dunaev_second_projection` — Second projection of Dunaev's tagged ordered pair (Theorem)

- **Identifier:** `thm_dunaev_second_projection` (entry `3.80`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)({b|{{{{b}}},{∅,{∅}}}∈(A,B)}=B))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])({[b@Class.Expression]|{{{{[b@Class.Expression]}}},{∅,{∅}}}∈([A@Class.Expression],[B@Class.Expression])}=[B@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (37819 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_left_in_sound, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_iff, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_subclass, def_class_eq, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_is_set, def_power_class`
- **Kernel Prf Nodes:** `37819 (expanded: 38665)`
- **Kernel Note:** The second component is recovered by the tag 2 = {∅, {∅}}, also when A and B are proper classes. With 3.79 thm_dunaev_first_projection this gives injectivity of the pair.
- **Standalone Certificate:** [proofs/thm_dunaev_second_projection.html](../MKTD1/theorems/thm_dunaev_second_projection.html)

### 3.87 `thm_universe_inter_on_is_ordinal` — Step 0 of U = V_(U n On): the ordinal trace U n On of a class-universe is an ordinal (Theorem)

- **Identifier:** `thm_universe_inter_on_is_ordinal` (entry `3.87`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟶Ord((U∩On))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟶Ord(([U@Class.Expression]∩On))))`
- **Proof Term:** `PForaR_prf (...)  (1693 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension`
- **Definitions Used:** `def_class_universe, def_iff, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_binary_intersection`
- **Kernel Prf Nodes:** `1693`
- **Kernel Note:** A class-universe U is transitive and On is an ordinal, so U ∩ On is a transitive class of ordinals, hence an ordinal. A companion lemma gives ∅ ∈ U ∩ On, so U ∩ On is not empty.
- **Standalone Certificate:** [proofs/thm_universe_inter_on_is_ordinal.html](../MKTD1/theorems/thm_universe_inter_on_is_ordinal.html)

### 3.88 `thm_universe_union_closed_from_indexed_union` — Step 1a of U = V_(U n On): a transitive class closed under indexed unions is closed under unary union (Theorem)

- **Identifier:** `thm_universe_union_closed_from_indexed_union` (entry `3.88`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)∀(f:Class)(((Tr(U)∧IndexedUnionClosed(U))∧((f class-function)∧((V⊆Dom(f))∧∀(a:Class)(f(a)=a))))⟶∀(x:Class)((x∈U)⟶(⋃x∈U))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])(((Tr([U@Class.Expression])∧IndexedUnionClosed([U@Class.Expression]))∧(([f@Class.Expression] class-function)∧((V⊆Dom([f@Class.Expression]))∧∀([a@Variable]:[Class@Type])([f@Class.Expression]([a@Class.Expression])=[a@Class.Expression]))))⟶∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])⟶(⋃[x@Class.Expression]∈[U@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (3757 kernel proof nodes)`
- **Axioms Used:** `axm_prop_verum, axm_class_comprehension, axm_left_in_sound, axm_right_in_sound`
- **Definitions Used:** `def_is_set, def_iff, def_universal_class, def_subclass, def_relational_image, def_class_eq, def_transitive_class, def_indexed_union_closed, def_unary_union`
- **Kernel Prf Nodes:** `3757`
- **Kernel Note:** Kernel proof term (thm_step1a_union_closed_from_indexed_union : Thm): instantiating IndexedUnionClosed(U) with I = x in U and an identity class-function witness f on V yields f[x] = x c U and hence U(x) in U.
- **Standalone Certificate:** [proofs/thm_universe_union_closed_from_indexed_union.html](../MKTD1/theorems/thm_universe_union_closed_from_indexed_union.html)

### 3.89 `thm_universe_inter_on_is_limit_ordinal` — Step 1c of U = V_(U n On): the ordinal trace U n On of a union-closed class-universe is a nonzero limit ordinal (Theorem)

- **Identifier:** `thm_universe_inter_on_is_limit_ordinal` (entry `3.89`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)(((U class-universe)∧∀(x:Class)((x∈U)⟶(⋃x∈U)))⟶LimitOrd((U∩On))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((([U@Class.Expression] class-universe)∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])⟶(⋃[x@Class.Expression]∈[U@Class.Expression])))⟶LimitOrd(([U@Class.Expression]∩On))))`
- **Proof Term:** `PForaR_prf (...)  (12286 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_right_in_sound, axm_pair_set`
- **Definitions Used:** `def_class_universe, def_iff, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_binary_intersection, def_empty_set, def_hereditary_class, def_pairful_class, def_unordered_pair, def_singleton_set, def_class_eq, def_binary_union, def_unary_union, def_limit_ordinal`
- **Kernel Prf Nodes:** `12286`
- **Kernel Note:** U ∩ On is an ordinal (3.87 thm_universe_inter_on_is_ordinal) that contains 0, and it is closed under the successor B ↦ B ∪ {B} = ⋃{B, {B}} by pairing and union closure; hence it is a limit ordinal.
- **Standalone Certificate:** [proofs/thm_universe_inter_on_is_limit_ordinal.html](../MKTD1/theorems/thm_universe_inter_on_is_limit_ordinal.html)

### 3.90 `thm_von_neumann_stage_sub_universe` — Step 2 of U = V_(U n On): limit-stage inclusion V_(U n On) c= U from stage closure below U n On (Theorem)

- **Identifier:** `thm_von_neumann_stage_sub_universe` (entry `3.90`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)∀(U:Class)((VStageLaws(V)∧(Tr(U)∧(LimitOrd((U∩On))∧∀(B:Class)((B∈(U∩On))⟶(V(B)∈U)))))⟶(V((U∩On))⊆U)))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])∀([U@Variable]:[Class@Type])((VStageLaws([V@Class.Expression])∧(Tr([U@Class.Expression])∧(LimitOrd(([U@Class.Expression]∩On))∧∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈([U@Class.Expression]∩On))⟶([V@Class.Expression]([B@Class.Expression])∈[U@Class.Expression])))))⟶([V@Class.Expression](([U@Class.Expression]∩On))⊆[U@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (655 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_right_in_sound`
- **Definitions Used:** `def_von_neumann_stage_laws, def_iff, def_unary_union, def_class_eq, def_subclass, def_transitive_class`
- **Kernel Prf Nodes:** `655`
- **Kernel Note:** The limit clause gives V(U ∩ On) = ⋃{V(B) | B ∈ U ∩ On}. Each V(B) is in U, and U is transitive, so V(U ∩ On) ⊆ U.
- **Standalone Certificate:** [proofs/thm_von_neumann_stage_sub_universe.html](../MKTD1/theorems/thm_von_neumann_stage_sub_universe.html)

### 3.91 `thm_universe_sub_von_neumann_stage` — Step 3 of U = V_(U n On): rank-bounded inclusion U c= V_(U n On) from stage and rank closure (Theorem)

- **Identifier:** `thm_universe_sub_von_neumann_stage` (entry `3.91`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)∀(R:Class)∀(U:Class)((VStageLaws(V)∧(SetRankLaws(R,V)∧(LimitOrd((U∩On))∧((∀(B:Class)((B∈(U∩On))⟶(V(B)∈U)))∧∀(x:Class)((x∈U)⟶(R(x)∈U))))))⟶(U⊆V((U∩On)))))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])∀([U@Variable]:[Class@Type])((VStageLaws([V@Class.Expression])∧(SetRankLaws([R@Class.Expression],[V@Class.Expression])∧(LimitOrd(([U@Class.Expression]∩On))∧((∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈([U@Class.Expression]∩On))⟶([V@Class.Expression]([B@Class.Expression])∈[U@Class.Expression])))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])⟶([R@Class.Expression]([x@Class.Expression])∈[U@Class.Expression]))))))⟶([U@Class.Expression]⊆[V@Class.Expression](([U@Class.Expression]∩On)))))`
- **Proof Term:** `PForaR_prf (...)  (1626 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_left_in_sound`
- **Definitions Used:** `def_is_set, def_iff, def_set_rank_laws, def_class_of_ordinals, def_binary_intersection, def_limit_ordinal, def_subclass, def_class_eq, def_unary_union, def_von_neumann_stage_laws`
- **Kernel Prf Nodes:** `1626`
- **Kernel Note:** Every a ∈ U has its rank R(a) in U ∩ On, so R(a) ∪ {R(a)} ∈ U ∩ On (a limit ordinal), and a ∈ V(R(a) ∪ {R(a)}) ⊆ V(U ∩ On). Hence U ⊆ V(U ∩ On).
- **Standalone Certificate:** [proofs/thm_universe_sub_von_neumann_stage.html](../MKTD1/theorems/thm_universe_sub_von_neumann_stage.html)

### 3.92 `thm_universe_eq_von_neumann_stage_inter_on` — Conclusion of U = V_(U n On): combining Step 1c, Step 2, and Step 3 under stage, rank, and union closure (Theorem)

- **Identifier:** `thm_universe_eq_von_neumann_stage_inter_on` (entry `3.92`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((VStageLaws(VStageGraph)∧(SetRankLaws(SetRankGraph,VStageGraph)∧(((U class-universe)∧∀(x:Class)((x∈U)⟶(⋃x∈U)))∧((∀(B:Class)((B∈(U∩On))⟶(VStageGraph(B)∈U)))∧∀(x:Class)((x∈U)⟶(SetRankGraph(x)∈U))))))⟶(LimitOrd((U∩On))∧(U=VStageGraph((U∩On))))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((VStageLaws(VStageGraph)∧(SetRankLaws(SetRankGraph,VStageGraph)∧((([U@Class.Expression] class-universe)∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])⟶(⋃[x@Class.Expression]∈[U@Class.Expression])))∧((∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈([U@Class.Expression]∩On))⟶(VStageGraph([B@Class.Expression])∈[U@Class.Expression])))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])⟶(SetRankGraph([x@Class.Expression])∈[U@Class.Expression]))))))⟶(LimitOrd(([U@Class.Expression]∩On))∧([U@Class.Expression]=VStageGraph(([U@Class.Expression]∩On))))))`
- **Proof Term:** `PMP_prf (..., ...)  (2589 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_right_in_sound, axm_pair_set`
- **Definitions Used:** `def_class_universe, def_iff, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_binary_intersection, def_empty_set, def_hereditary_class, def_pairful_class, def_unordered_pair, def_singleton_set, def_class_eq, def_binary_union, def_unary_union, def_limit_ordinal, def_set_rank_laws, def_von_neumann_stage_laws`
- **Kernel Prf Nodes:** `2589 (expanded: 39444)`
- **Kernel Note:** Combines Step 1c (U ∩ On is a limit ordinal), Step 2 (V(U ∩ On) ⊆ U) and Step 3 (U ⊆ V(U ∩ On)) by antisymmetry of ⊆. Hypotheses: the stage and rank laws, U a class-universe closed under unary union, V(B) ∈ U for B ∈ U ∩ On, and R(x) ∈ U for x ∈ U.
- **Standalone Certificate:** [proofs/thm_universe_eq_von_neumann_stage_inter_on.html](../MKTD1/theorems/thm_universe_eq_von_neumann_stage_inter_on.html)

### 3.99 `thm_transfinite_approx_coherence` — Step 1 of Transfinite Recursion on On: coherence of approximations on common ordinal domains (Theorem)

- **Identifier:** `thm_transfinite_approx_coherence` (entry `3.99`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(h:Class)∀(A:Class)((TransfiniteApprox(G,g)∧(TransfiniteApprox(G,h)∧((∀(z:Class)((g(pr1(z))=h(pr1(z)))⟶((z∈g)⟷(z∈h))))∧(A∈(Dom(g)∩Dom(h))))))⟶((Restrict(g,A)=Restrict(h,A))∧((g(A)=G(Restrict(g,A)))∧(g(A)=h(A))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])∧(TransfiniteApprox([G@Class.Expression],[h@Class.Expression])∧((∀([z@Variable]:[Class@Type])(([g@Class.Expression](pr1([z@Class.Expression]))=[h@Class.Expression](pr1([z@Class.Expression])))⟶(([z@Class.Expression]∈[g@Class.Expression])⟷([z@Class.Expression]∈[h@Class.Expression]))))∧([A@Class.Expression]∈(Dom([g@Class.Expression])∩Dom([h@Class.Expression]))))))⟶((Restrict([g@Class.Expression],[A@Class.Expression])=Restrict([h@Class.Expression],[A@Class.Expression]))∧(([g@Class.Expression]([A@Class.Expression])=[G@Class.Expression](Restrict([g@Class.Expression],[A@Class.Expression])))∧([g@Class.Expression]([A@Class.Expression])=[h@Class.Expression]([A@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (18311 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_transfinite_approximation, def_iff, def_class_of_ordinals, def_ordinal_class, def_binary_intersection, def_is_set, def_transitive_class, def_subclass, def_universal_class, def_power_class, def_domain_restriction, def_class_eq`
- **Kernel Prf Nodes:** `18311`
- **Kernel Note:** Proved by ∈-induction (EpsIndAx) on the ordinals B ∈ Dom(g) ∩ Dom(h) at which g and h agree. Dom(g) ∩ Dom(h) is transitive, so agreement below A gives Restrict(g, A) = Restrict(h, A), and hence g(A) = G(Restrict(g, A)) = h(A).
- **Standalone Certificate:** [proofs/thm_transfinite_approx_coherence.html](../MKTD1/theorems/thm_transfinite_approx_coherence.html)

### 3.100 `thm_transfinite_recursion_equation` — Steps 2 and 3 of Transfinite Recursion on On: approximation sethood, union inclusion, and global recursion equation F(A) = G(Restrict(F, A)) from witnessing approximations (Theorem)

- **Identifier:** `thm_transfinite_recursion_equation` (entry `3.100`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(F:Class)∀(A:Class)((TransfiniteApprox(G,g)⟶((g set)∧(g⊆TransfiniteRec(G))))∧(((∀(B:Class)((B∈On)⟶∃(h:Class)(TransfiniteApprox(G,h)∧((B∈Dom(h))∧((F(B)=h(B))∧(Restrict(F,B)=Restrict(h,B)))))))∧(A∈On))⟶(F(A)=G(Restrict(F,A))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])⟶(([g@Class.Expression] set)∧([g@Class.Expression]⊆TransfiniteRec([G@Class.Expression]))))∧(((∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈On)⟶∃([h@Variable]:[Class@Type])(TransfiniteApprox([G@Class.Expression],[h@Class.Expression])∧(([B@Class.Expression]∈Dom([h@Class.Expression]))∧(([F@Class.Expression]([B@Class.Expression])=[h@Class.Expression]([B@Class.Expression]))∧(Restrict([F@Class.Expression],[B@Class.Expression])=Restrict([h@Class.Expression],[B@Class.Expression])))))))∧([A@Class.Expression]∈On))⟶([F@Class.Expression]([A@Class.Expression])=[G@Class.Expression](Restrict([F@Class.Expression],[A@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (789 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_left_in_sound`
- **Definitions Used:** `def_transfinite_approximation, def_iff, def_set_function, def_is_set, def_unary_union, def_transfinite_recursion_graph, def_subclass, def_class_eq`
- **Kernel Prf Nodes:** `789`
- **Kernel Note:** (1) Every G-approximation g is a set and a subclass of TransfiniteRec(G) = ⋃{g | TransfiniteApprox(G, g)}. (2) If every ordinal B has an approximation h with B ∈ Dom(h) that agrees with F at B and below B, then F(A) = G(Restrict(F, A)) for every A ∈ On.
- **Standalone Certificate:** [proofs/thm_transfinite_recursion_equation.html](../MKTD1/theorems/thm_transfinite_recursion_equation.html)

### 3.101 `thm_transfinite_recursion_uniqueness` — Step 4 of Transfinite Recursion on On: uniqueness of the transfinite recursion class-function (Theorem)

- **Identifier:** `thm_transfinite_recursion_uniqueness` (entry `3.101`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(F:Class)∀(H:Class)∀(A:Class)(((RecursionLaw(F,G,On)∧RecursionLaw(H,G,On))∧((∀(z:Class)((F(pr1(z))=H(pr1(z)))⟶((z∈F)⟷(z∈H))))∧(A∈On)))⟶((Restrict(F,A)=Restrict(H,A))∧(F(A)=H(A)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(((RecursionLaw([F@Class.Expression],[G@Class.Expression],On)∧RecursionLaw([H@Class.Expression],[G@Class.Expression],On))∧((∀([z@Variable]:[Class@Type])(([F@Class.Expression](pr1([z@Class.Expression]))=[H@Class.Expression](pr1([z@Class.Expression])))⟶(([z@Class.Expression]∈[F@Class.Expression])⟷([z@Class.Expression]∈[H@Class.Expression]))))∧([A@Class.Expression]∈On)))⟶((Restrict([F@Class.Expression],[A@Class.Expression])=Restrict([H@Class.Expression],[A@Class.Expression]))∧([F@Class.Expression]([A@Class.Expression])=[H@Class.Expression]([A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (12892 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_recursion_law, def_iff, def_is_set, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_universal_class, def_power_class, def_domain_restriction, def_class_eq`
- **Kernel Prf Nodes:** `12892`
- **Kernel Note:** Proved by ∈-induction (EpsIndAx) on the ordinals at which F and H agree: On is transitive, so agreement below A gives Restrict(F, A) = Restrict(H, A), and then F(A) = H(A).
- **Standalone Certificate:** [proofs/thm_transfinite_recursion_uniqueness.html](../MKTD1/theorems/thm_transfinite_recursion_uniqueness.html)

### 3.102 `thm_von_neumann_hierarchy_by_transfinite_recursion` — Application of Transfinite Recursion on On: base-stage law and unfolding of VonNeumannStepG(f) = U_(B in A) P(V_B) (Theorem)

- **Identifier:** `thm_von_neumann_hierarchy_by_transfinite_recursion` (entry `3.102`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(f:Class)∀(V:Class)∀(A:Class)(((∀(B:Class)¬(B∈Dom(f)))⟶(VonNeumannStepG(f)=∅))∧(((V(A)=VonNeumannStepG(f))∧((Dom(f)=A)∧∀(B:Class)((B∈A)⟶(f(B)=V(B)))))⟶((VonNeumannStepG(f)=⋃{Y|∃(B:Class)((B∈A)∧(Y=𝒫(V(B))))})∧(V(A)=⋃{Y|∃(B:Class)((B∈A)∧(Y=𝒫(V(B))))})))))`
- **Schema of Types (Unicode):** `(∀([f@Variable]:[Class@Type])∀([V@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(((∀([B@Variable]:[Class@Type])¬([B@Class.Expression]∈Dom([f@Class.Expression])))⟶(VonNeumannStepG([f@Class.Expression])=∅))∧((([V@Class.Expression]([A@Class.Expression])=VonNeumannStepG([f@Class.Expression]))∧((Dom([f@Class.Expression])=[A@Class.Expression])∧∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈[A@Class.Expression])⟶([f@Class.Expression]([B@Class.Expression])=[V@Class.Expression]([B@Class.Expression])))))⟶((VonNeumannStepG([f@Class.Expression])=⋃{[Y@Class.Expression]|∃([B@Variable]:[Class@Type])(([B@Class.Expression]∈[A@Class.Expression])∧([Y@Class.Expression]=𝒫([V@Class.Expression]([B@Class.Expression]))))})∧([V@Class.Expression]([A@Class.Expression])=⋃{[Y@Class.Expression]|∃([B@Variable]:[Class@Type])(([B@Class.Expression]∈[A@Class.Expression])∧([Y@Class.Expression]=𝒫([V@Class.Expression]([B@Class.Expression]))))})))))`
- **Proof Term:** `PForaR_prf (...)  (10507 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso`
- **Definitions Used:** `def_von_neumann_step_generator, def_iff, def_unary_union, def_subclass, def_empty_set, def_class_eq, def_power_class`
- **Kernel Prf Nodes:** `10507`
- **Kernel Note:** (1) VonNeumannStepG(f) = ∅ when Dom(f) is empty. (2) If Dom(f) = A, f agrees with V on A, and V(A) = VonNeumannStepG(f), then V(A) = ⋃{𝒫(V(B)) | B ∈ A}. The proof unfolds def_von_neumann_step_generator and uses P = Q ⟶ 𝒫(P) = 𝒫(Q).
- **Standalone Certificate:** [proofs/thm_von_neumann_hierarchy_by_transfinite_recursion.html](../MKTD1/theorems/thm_von_neumann_hierarchy_by_transfinite_recursion.html)

### 3.104 `thm_union` — The union of a set is a set (Theorem)

- **Identifier:** `thm_union` (entry `3.104`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)((x set)⟶(⋃x set)))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶(⋃[x@Class.Expression] set)))`
- **Proof Term:** `PForaR_prf (...)  (538 kernel proof nodes)`
- **Axioms Used:** `axm_tarski_universes, axm_left_in_sound, axm_class_comprehension, axm_heredity`
- **Definitions Used:** `def_unary_union, def_iff, def_universe, def_class_universe, def_transitive_class, def_subclass`
- **Kernel Prf Nodes:** `538`
- **Kernel Note:** Proved from Tarski's axiom (3.72 axm_tarski_universes): a set x lies in a universe u; u is transitive, so the union of x is a subclass of u, and a subclass of a set is a set (3.12 axm_heredity). The kernel rule UnionSetAx remains only as an unused primitive. Azriel Levy derives the same statement without Tarski's axiom, from limitation of size, powerset, heredity and pairing (foundations/080_azriel_levi_union_thm.tex).
- **Standalone Certificate:** [proofs/thm_union.html](../MKTD1/theorems/thm_union.html)

### 3.105 `rul_omnis` — Omnis: 𝘍 records every derivation (Inference Rule)

- **Identifier:** `rul_omnis` (entry `3.105`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛂⟧ ─── (𝘍,[]⊢𝛂))`
- **Schema of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧ ─── (𝘍,[]⊢[𝛂@Fm.Expression]))`
- **Proof Term:** `inference rule; kernel proof node: POmnis_prf (...)`
- **Kernel Note:** Kernel rule Omnis (POmnis_prf): from a derivation of (T, Γ ⊢ φ) in any theory T, derive (𝘍, [] ⊢ Holds(T, Γ ⊢ φ)). Shown for T = 𝘍 and Γ = []. It is the converse of Credo (3.74 rul_soundness_of_full_theory); both are rules, not implications inside 𝘍.
- **Standalone Certificate:** [proofs/rul_omnis.html](../MKTD1/rules/rul_omnis.html)

### 3.108 `thm_projections_of_pair` — Projections of a Dunaev pair: pr1((A, B)) = A and pr2((A, B)) = B (Theorem)

- **Identifier:** `thm_projections_of_pair` (entry `3.108`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((pr1((A,B))=A)∧(pr2((A,B))=B)))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((pr1(([A@Class.Expression],[B@Class.Expression]))=[A@Class.Expression])∧(pr2(([A@Class.Expression],[B@Class.Expression]))=[B@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (601 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_left_in_sound, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity`
- **Definitions Used:** `def_first_projection, def_iff, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_subclass, def_class_eq, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_second_projection`
- **Kernel Prf Nodes:** `601 (expanded: 80409)`
- **Kernel Note:** Kernel proof thm_projections_of_pair (types/type_former_models.ML): unfold def_first_projection and def_second_projection, then apply 3.79 thm_dunaev_first_projection and 3.80 thm_dunaev_second_projection. Holds for arbitrary classes A and B.
- **Standalone Certificate:** [proofs/thm_projections_of_pair.html](../MKTD1/theorems/thm_projections_of_pair.html)

### 3.110 `thm_dependent_sum_pairs` — Pairs in Sigma(B): introduction of the Sigma-type and its converse (Theorem)

- **Identifier:** `thm_dependent_sum_pairs` (entry `3.110`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(x:Class)∀(y:Class)(((x∈Dom(B))∧(y∈B(x)))⟷((x,y)∈Sigma(B))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])((([x@Class.Expression]∈Dom([B@Class.Expression]))∧([y@Class.Expression]∈[B@Class.Expression]([x@Class.Expression])))⟷(([x@Class.Expression],[y@Class.Expression])∈Sigma([B@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1006114 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_pair_set, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_tarski_universes, axm_heredity, axm_exponent, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_is_set, def_iff, def_binary_union, def_subclass, def_class_eq, def_unordered_pair, def_unary_union, def_singleton_set, def_power_class, def_inductive_class, def_omega, def_empty_set, def_universe, def_class_universe, def_transitive_class, def_dunaev_ordered_pair, def_dependent_sum, def_universal_class, def_pairful_class, def_value_at_arg`
- **Kernel Prf Nodes:** `1006114 (expanded: 1252653)`
- **Kernel Note:** Kernel proof thm_sigma_pair. (->) x and y are sets, so (x, y) is a set and lies in Sigma(B) with a := x, b := y. (
- **Standalone Certificate:** [proofs/thm_dependent_sum_pairs.html](../MKTD1/theorems/thm_dependent_sum_pairs.html)

### 3.111 `thm_dependent_sum_projections` — Projections out of Sigma(B): elimination and eta of the Sigma-type (Theorem)

- **Identifier:** `thm_dependent_sum_projections` (entry `3.111`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(p:Class)((p∈Sigma(B))⟶(((pr1(p)∈Dom(B))∧(pr2(p)∈B(pr1(p))))∧(p=(pr1(p),pr2(p))))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])(([p@Class.Expression]∈Sigma([B@Class.Expression]))⟶(((pr1([p@Class.Expression])∈Dom([B@Class.Expression]))∧(pr2([p@Class.Expression])∈[B@Class.Expression](pr1([p@Class.Expression]))))∧([p@Class.Expression]=(pr1([p@Class.Expression]),pr2([p@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (122043 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_prop_disj_elim`
- **Definitions Used:** `def_dependent_sum, def_iff, def_subclass, def_class_eq, def_first_projection, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_second_projection, def_value_at_arg, def_unary_union`
- **Kernel Prf Nodes:** `122043 (expanded: 926123)`
- **Kernel Note:** Kernel proof thm_sigma_proj. An element p of Sigma(B) is a pair (a, b); by thm_projections_of_pair pr1(p) = a and pr2(p) = b, so pr1(p) is in Dom(B), pr2(p) is in B(pr1(p)), and p = (pr1(p), pr2(p)). Beta of the Sigma-type is thm_projections_of_pair.
- **Standalone Certificate:** [proofs/thm_dependent_sum_projections.html](../MKTD1/theorems/thm_dependent_sum_projections.html)

### 3.112 `thm_evaluation_at_unique_pair` — Value f(x) when (x, y) is the only pair in f with first coordinate x (Theorem)

- **Identifier:** `thm_evaluation_at_unique_pair` (entry `3.112`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(f:Class)∀(x:Class)∀(y:Class)((((x,y)∈f)∧((y set)∧∀(z:Class)(((x,z)∈f)⟶(z=y))))⟶(f(x)=y)))`
- **Schema of Types (Unicode):** `(∀([f@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(((([x@Class.Expression],[y@Class.Expression])∈[f@Class.Expression])∧(([y@Class.Expression] set)∧∀([z@Variable]:[Class@Type])((([x@Class.Expression],[z@Class.Expression])∈[f@Class.Expression])⟶([z@Class.Expression]=[y@Class.Expression]))))⟶([f@Class.Expression]([x@Class.Expression])=[y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1778 kernel proof nodes)`
- **Axioms Used:** `axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_left_in_sound`
- **Definitions Used:** `def_value_at_arg, def_class_eq, def_iff, def_subclass, def_is_set, def_unary_union`
- **Kernel Prf Nodes:** `1778`
- **Kernel Note:** Kernel proof thm_eval_unique_pair. The condition of 3.27 def_value_at_arg holds with witness y (conditional law, derived from IfDef), so f(x) is the union of { s | (x, s) in f } = {y}, which is y. y must be a set: a proper class is not a member of { s | ... }.
- **Standalone Certificate:** [proofs/thm_evaluation_at_unique_pair.html](../MKTD1/theorems/thm_evaluation_at_unique_pair.html)

### 3.114 `thm_dependent_product_application` — Application of an element of Pi(B): elimination of the Pi-type (Theorem)

- **Identifier:** `thm_dependent_product_application` (entry `3.114`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(f:Class)∀(x:Class)(((f∈Pi(B))∧(x∈Dom(B)))⟶(((x,f(x))∈f)∧(f(x)∈B(x)))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])((([f@Class.Expression]∈Pi([B@Class.Expression]))∧([x@Class.Expression]∈Dom([B@Class.Expression])))⟶((([x@Class.Expression],[f@Class.Expression]([x@Class.Expression]))∈[f@Class.Expression])∧([f@Class.Expression]([x@Class.Expression])∈[B@Class.Expression]([x@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (14250 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_pair_set, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_tarski_universes, axm_heredity, axm_exponent, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_dependent_product, def_iff, def_subclass, def_is_set, def_binary_union, def_class_eq, def_unordered_pair, def_unary_union, def_singleton_set, def_power_class, def_inductive_class, def_omega, def_empty_set, def_universe, def_class_universe, def_transitive_class, def_dunaev_ordered_pair, def_dependent_sum, def_universal_class, def_pairful_class, def_value_at_arg`
- **Kernel Prf Nodes:** `14250 (expanded: 6284618)`
- **Kernel Note:** Kernel proof thm_pi_app. For x in Dom(B), totality gives a pair (x, y) in f; f ⊆ Sigma(B) gives y in B(x); single-valuedness and thm_evaluation_at_unique_pair give f(x) = y.
- **Standalone Certificate:** [proofs/thm_dependent_product_application.html](../MKTD1/theorems/thm_dependent_product_application.html)

### 3.115 `thm_dependent_product_lambda` — Lambda abstraction into Pi(B) and beta: introduction and computation of the Pi-type (Theorem)

- **Identifier:** `thm_dependent_product_lambda` (entry `3.115`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(t:Class)(((t set)∧((∀(x:Class)((x∈Dom(B))⟶∃(y:Class)(((x,y)∈t)∧(y∈B(x)))))∧∀(x:Class)∀(y:Class)∀(z:Class)((((x,y)∈t)∧((x,z)∈t))⟶(y=z))))⟶(((t∩Sigma(B))∈Pi(B))∧∀(x:Class)((x∈Dom(B))⟶((t∩Sigma(B))(x)=t(x))))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([t@Class.Expression] set)∧((∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))⟶∃([y@Variable]:[Class@Type])((([x@Class.Expression],[y@Class.Expression])∈[t@Class.Expression])∧([y@Class.Expression]∈[B@Class.Expression]([x@Class.Expression])))))∧∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])∀([z@Variable]:[Class@Type])(((([x@Class.Expression],[y@Class.Expression])∈[t@Class.Expression])∧(([x@Class.Expression],[z@Class.Expression])∈[t@Class.Expression]))⟶([y@Class.Expression]=[z@Class.Expression]))))⟶((([t@Class.Expression]∩Sigma([B@Class.Expression]))∈Pi([B@Class.Expression]))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))⟶(([t@Class.Expression]∩Sigma([B@Class.Expression]))([x@Class.Expression])=[t@Class.Expression]([x@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (3172 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_heredity, axm_pair_set, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_tarski_universes, axm_exponent, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_binary_intersection, def_iff, def_subclass, def_is_set, def_binary_union, def_class_eq, def_unordered_pair, def_unary_union, def_singleton_set, def_power_class, def_inductive_class, def_omega, def_empty_set, def_universe, def_class_universe, def_transitive_class, def_dunaev_ordered_pair, def_dependent_sum, def_universal_class, def_pairful_class, def_value_at_arg, def_dependent_product`
- **Kernel Prf Nodes:** `3172 (expanded: 3764682)`
- **Kernel Note:** Kernel proof thm_pi_lambda. The abstraction of a set graph t is t ∩ Sigma(B): it is a set (3.12 axm_heredity, as a subclass of t), it lies in Sigma(B), and it keeps exactly one value for each x in Dom(B). Beta: both (t ∩ Sigma(B))(x) and t(x) equal the unique y (thm_evaluation_at_unique_pair). Here the graph t is given as a set. Entry 3.135 thm_operation_lambda constructs an abstraction directly from a typed operation on a set of indices.
- **Standalone Certificate:** [proofs/thm_dependent_product_lambda.html](../MKTD1/theorems/thm_dependent_product_lambda.html)

### 3.116 `thm_dependent_product_extensionality` — Extensionality of Pi(B): eta of the Pi-type (Theorem)

- **Identifier:** `thm_dependent_product_extensionality` (entry `3.116`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(f:Class)∀(g:Class)((((f∈Pi(B))∧(g∈Pi(B)))∧∀(x:Class)((x∈Dom(B))⟶(f(x)=g(x))))⟶(f=g)))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])(((([f@Class.Expression]∈Pi([B@Class.Expression]))∧([g@Class.Expression]∈Pi([B@Class.Expression])))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))⟶([f@Class.Expression]([x@Class.Expression])=[g@Class.Expression]([x@Class.Expression]))))⟶([f@Class.Expression]=[g@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (27677 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_pair_set, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_tarski_universes, axm_heredity, axm_exponent, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_dependent_product, def_iff, def_subclass, def_dependent_sum, def_is_set, def_binary_union, def_class_eq, def_unordered_pair, def_unary_union, def_singleton_set, def_power_class, def_inductive_class, def_omega, def_empty_set, def_universe, def_class_universe, def_transitive_class, def_dunaev_ordered_pair, def_universal_class, def_pairful_class, def_value_at_arg`
- **Kernel Prf Nodes:** `27677 (expanded: 12604019)`
- **Kernel Note:** Kernel proof thm_pi_ext. Every element of f in Pi(B) is a pair (a, b) with b = f(a) = g(a), and (a, g(a)) is in g (thm_dependent_product_application), so f ⊆ g; symmetrically g ⊆ f. With thm_dependent_product_lambda this gives eta: f equals the abstraction of its own values.
- **Standalone Certificate:** [proofs/thm_dependent_product_extensionality.html](../MKTD1/theorems/thm_dependent_product_extensionality.html)

### 3.120 `thm_w_type_introduction` — Trees (a, f) are in WType(B): introduction of the W-type (sup) (Theorem)

- **Identifier:** `thm_w_type_introduction` (entry `3.120`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(a:Class)∀(f:Class)(((a∈Dom(B))∧(f∈Arrow(B(a),WType(B))))⟶((a,f)∈WType(B))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])((([a@Class.Expression]∈Dom([B@Class.Expression]))∧([f@Class.Expression]∈Arrow([B@Class.Expression]([a@Class.Expression]),WType([B@Class.Expression]))))⟶(([a@Class.Expression],[f@Class.Expression])∈WType([B@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1311 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_pair_set, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_tarski_universes, axm_heredity, axm_exponent`
- **Definitions Used:** `def_is_set, def_iff, def_binary_union, def_subclass, def_class_eq, def_unordered_pair, def_unary_union, def_singleton_set, def_power_class, def_inductive_class, def_omega, def_empty_set, def_universe, def_class_universe, def_transitive_class, def_dunaev_ordered_pair, def_function_space, def_w_type, def_w_closed`
- **Kernel Prf Nodes:** `1311 (expanded: 229802)`
- **Kernel Note:** Kernel proof thm_w_intro. (a, f) is a set (Dunaev pair of sets). For any WClosed class X, WType(B) ⊆ X, so f is also a set function from B(a) into X, and closure of X gives (a, f) in X. Hence WType(B) itself is WClosed.
- **Standalone Certificate:** [proofs/thm_w_type_introduction.html](../MKTD1/theorems/thm_w_type_introduction.html)

### 3.121 `thm_w_type_induction` — Induction over WType(B): elimination of the W-type into propositions (Theorem)

- **Identifier:** `thm_w_type_induction` (entry `3.121`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(P:Class)(WClosed(B,P)⟶(WType(B)⊆P)))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([P@Variable]:[Class@Type])(WClosed([B@Class.Expression],[P@Class.Expression])⟶(WType([B@Class.Expression])⊆[P@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (196 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension`
- **Definitions Used:** `def_w_type, def_iff, def_subclass`
- **Kernel Prf Nodes:** `196`
- **Kernel Note:** Kernel proof thm_w_induction: unfold def_w_type. A property P that holds of (a, f) whenever f maps the branches of a into P holds of every element of WType(B). The recursion rule with its computation equation is not yet formalised (it needs founded class recursion beyond On).
- **Standalone Certificate:** [proofs/thm_w_type_induction.html](../MKTD1/theorems/thm_w_type_induction.html)

### 3.122 `thm_w_type_inversion` — Every element of WType(B) is a tree (a, f): inversion of the W-type (Theorem)

- **Identifier:** `thm_w_type_inversion` (entry `3.122`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(w:Class)((w∈WType(B))⟶∃(a:Class)∃(f:Class)((w=(a,f))∧((a∈Dom(B))∧(f∈Arrow(B(a),WType(B)))))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])(([w@Class.Expression]∈WType([B@Class.Expression]))⟶∃([a@Variable]:[Class@Type])∃([f@Variable]:[Class@Type])(([w@Class.Expression]=([a@Class.Expression],[f@Class.Expression]))∧(([a@Class.Expression]∈Dom([B@Class.Expression]))∧([f@Class.Expression]∈Arrow([B@Class.Expression]([a@Class.Expression]),WType([B@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (3045 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_pair_set, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_tarski_universes, axm_heredity, axm_exponent`
- **Definitions Used:** `def_function_space, def_iff, def_subclass, def_is_set, def_binary_union, def_class_eq, def_unordered_pair, def_unary_union, def_singleton_set, def_power_class, def_inductive_class, def_omega, def_empty_set, def_universe, def_class_universe, def_transitive_class, def_dunaev_ordered_pair, def_w_type, def_w_closed`
- **Kernel Prf Nodes:** `3045 (expanded: 462647)`
- **Kernel Note:** Kernel proof thm_w_inversion. The class Q of elements of WType(B) that have the stated form is WClosed (by thm_w_type_introduction), so WType(B) ⊆ Q by thm_w_type_induction. Injectivity of the tree constructor (a, f) is injectivity of the Dunaev pair (3.79 thm_dunaev_first_projection, 3.80 thm_dunaev_second_projection).
- **Standalone Certificate:** [proofs/thm_w_type_inversion.html](../MKTD1/theorems/thm_w_type_inversion.html)

### 3.124 `rul_in_t` — InT: transfer of a derivation from 𝘍 to 𝘛 (Inference Rule)

- **Identifier:** `rul_in_t` (entry `3.124`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((𝘍,Γ⊢𝛗) ─── (𝘛,Γ⊢𝛗))`
- **Schema of Types (Unicode):** `((𝘍,[Γ@Ctx.Expression]⊢[𝛗@Fm.Expression]) ─── (𝘛,[Γ@Ctx.Expression]⊢[𝛗@Fm.Expression]))`
- **Proof Term:** `inference rule; kernel proof node: PInT_prf (...)`
- **Side Condition:** `The supplied proof uses neither Omnis (3.105) nor Credo (3.74) and cites no unchecked postulate at any step.`
- **Kernel Note:** The kernel checks every branch of the supplied proof, including earlier results it uses. The transfer preserves the context and conclusion.
- **Standalone Certificate:** [proofs/rul_in_t.html](../MKTD1/rules/rul_in_t.html)

### 3.126 `thm_unordered_set_pair` — Sethood and members of an unordered pair (Theorem)

- **Identifier:** `thm_unordered_set_pair` (entry `3.126`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(a:Class)∀(b:Class)(((a set)∧(b set))⟶(({a,b} set)∧∀(z:Class)((z∈{a,b})⟷((z=a)∨(z=b))))))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])((([a@Class.Expression] set)∧([b@Class.Expression] set))⟶(({[a@Class.Expression],[b@Class.Expression]} set)∧∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈{[a@Class.Expression],[b@Class.Expression]})⟷(([z@Class.Expression]=[a@Class.Expression])∨([z@Class.Expression]=[b@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (1288 kernel proof nodes)`
- **Axioms Used:** `axm_pair_set, axm_left_in_sound, axm_class_comprehension, axm_right_in_sound, axm_prop_disj_elim`
- **Definitions Used:** `def_unordered_pair, def_iff, def_is_set, def_class_eq`
- **Kernel Prf Nodes:** `1288`
- **Kernel Note:** PairSetAx gives sethood. The definition of the unordered pair gives its members.
- **Standalone Certificate:** [proofs/thm_unordered_set_pair.html](../MKTD1/theorems/thm_unordered_set_pair.html)

### 3.127 `thm_class_function_agreement` — Membership agreement of class functions (Theorem)

- **Identifier:** `thm_class_function_agreement` (entry `3.127`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(g:Class)∀(h:Class)((g class-function)⟶((h class-function)⟶∀(z:Class)((g(pr1(z))=h(pr1(z)))⟶((z∈g)⟷(z∈h))))))`
- **Schema of Types (Unicode):** `(∀([g@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])(([g@Class.Expression] class-function)⟶(([h@Class.Expression] class-function)⟶∀([z@Variable]:[Class@Type])(([g@Class.Expression](pr1([z@Class.Expression]))=[h@Class.Expression](pr1([z@Class.Expression])))⟶(([z@Class.Expression]∈[g@Class.Expression])⟷([z@Class.Expression]∈[h@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (4804152 kernel proof nodes)`
- **Axioms Used:** `axm_right_in_sound, axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_prop_disj_elim`
- **Definitions Used:** `def_class_function, def_iff, def_family, def_pure_graph, def_big_domain, def_is_set_valued, def_is_set, def_subclass, def_class_eq, def_first_projection, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_power_class, def_second_projection, def_value_at_arg, def_unary_union, def_is_proper_class, def_has_concentrated_values, def_exists_unique, def_at_most_one`
- **Kernel Prf Nodes:** `4804152 (expanded: 13848128)`
- **Standalone Certificate:** [proofs/thm_class_function_agreement.html](../MKTD1/theorems/thm_class_function_agreement.html)

### 3.128 `thm_approx_coherence_on_overlap` — Coherence of ordinal approximations on their common domain (Theorem)

- **Identifier:** `thm_approx_coherence_on_overlap` (entry `3.128`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(h:Class)∀(A:Class)(TransfiniteApprox(G,g)⟶(TransfiniteApprox(G,h)⟶((A∈(Dom(g)∩Dom(h)))⟶((Restrict(g,A)=Restrict(h,A))∧((g(A)=G(Restrict(g,A)))∧(g(A)=h(A))))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(TransfiniteApprox([G@Class.Expression],[g@Class.Expression])⟶(TransfiniteApprox([G@Class.Expression],[h@Class.Expression])⟶(([A@Class.Expression]∈(Dom([g@Class.Expression])∩Dom([h@Class.Expression])))⟶((Restrict([g@Class.Expression],[A@Class.Expression])=Restrict([h@Class.Expression],[A@Class.Expression]))∧(([g@Class.Expression]([A@Class.Expression])=[G@Class.Expression](Restrict([g@Class.Expression],[A@Class.Expression])))∧([g@Class.Expression]([A@Class.Expression])=[h@Class.Expression]([A@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (179 kernel proof nodes)`
- **Axioms Used:** `axm_right_in_sound, axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_prop_disj_elim`
- **Definitions Used:** `def_transfinite_approximation, def_iff, def_set_function, def_class_function, def_family, def_pure_graph, def_big_domain, def_is_set_valued, def_is_set, def_subclass, def_class_eq, def_first_projection, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_power_class, def_second_projection, def_value_at_arg, def_unary_union, def_is_proper_class, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_class_of_ordinals, def_ordinal_class, def_binary_intersection, def_transitive_class, def_domain_restriction`
- **Kernel Prf Nodes:** `179 (expanded: 13866616)`
- **Standalone Certificate:** [proofs/thm_approx_coherence_on_overlap.html](../MKTD1/theorems/thm_approx_coherence_on_overlap.html)

### 3.129 `thm_recursion_graph_unique` — Uniqueness of a class recursion graph on the ordinals (Theorem)

- **Identifier:** `thm_recursion_graph_unique` (entry `3.129`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(F:Class)∀(H:Class)((F class-function)⟶((H class-function)⟶((Dom(F)=On)⟶((Dom(H)=On)⟶((RecursionLaw(F,G,On)∧RecursionLaw(H,G,On))⟶(F=H)))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])(([F@Class.Expression] class-function)⟶(([H@Class.Expression] class-function)⟶((Dom([F@Class.Expression])=On)⟶((Dom([H@Class.Expression])=On)⟶((RecursionLaw([F@Class.Expression],[G@Class.Expression],On)∧RecursionLaw([H@Class.Expression],[G@Class.Expression],On))⟶([F@Class.Expression]=[H@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (622 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_right_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle, axm_prop_disj_elim`
- **Definitions Used:** `def_iff, def_class_function, def_family, def_pure_graph, def_big_domain, def_is_set_valued, def_is_set, def_subclass, def_class_eq, def_first_projection, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_power_class, def_second_projection, def_value_at_arg, def_unary_union, def_is_proper_class, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_recursion_law, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_domain_restriction, def_flat_values, def_is_singleton`
- **Kernel Prf Nodes:** `622 (expanded: 38575376)`
- **Standalone Certificate:** [proofs/thm_recursion_graph_unique.html](../MKTD1/theorems/thm_recursion_graph_unique.html)

### 3.130 `thm_set_by_ordinal_injection_bounds` — Sethood from ordinal injection bounds (Theorem)

- **Identifier:** `thm_set_by_ordinal_injection_bounds` (entry `3.130`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(I:Class)((I set)⟶((∀(a:Class)((a∈On)⟶((I≼a)⟶(X≼a))))⟶(X set))))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([I@Variable]:[Class@Type])(([I@Class.Expression] set)⟶((∀([a@Variable]:[Class@Type])(([a@Class.Expression]∈On)⟶(([I@Class.Expression]≼[a@Class.Expression])⟶([X@Class.Expression]≼[a@Class.Expression]))))⟶([X@Class.Expression] set))))`
- **Proof Term:** `PForaR_prf (...)  (2294 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_verum, axm_size_limitation, axm_prop_neg_elim`
- **Definitions Used:** `def_card_less_eq, def_iff, def_subclass, def_cardinality, def_binary_intersection, def_is_set, def_unary_intersection, def_class_eq, def_universal_class, def_card_less`
- **Kernel Prf Nodes:** `2294`
- **Standalone Certificate:** [proofs/thm_set_by_ordinal_injection_bounds.html](../MKTD1/theorems/thm_set_by_ordinal_injection_bounds.html)

### 3.131 `thm_set_image` — Set images under class evaluation (Theorem)

- **Identifier:** `thm_set_image` (entry `3.131`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(I:Class)((I set)⟶(F[I] set)))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([I@Variable]:[Class@Type])(([I@Class.Expression] set)⟶([F@Class.Expression][[I@Class.Expression]] set)))`
- **Proof Term:** `PForaR_prf (...)  (42132280 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity, axm_global_choice, axm_prop_disj_elim, axm_tarski_universes, axm_exponent, axm_size_limitation`
- **Definitions Used:** `def_card_less_eq, def_iff, def_big_domain, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_subclass, def_class_eq, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_relational_image, def_class_function, def_is_set_valued, def_unary_union, def_inductive_class, def_omega, def_universe, def_class_universe, def_transitive_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_value_at_arg, def_is_proper_class, def_flat_values, def_pure_graph, def_family, def_injective_class_function, def_cardinality, def_binary_intersection, def_unary_intersection, def_card_less`
- **Kernel Prf Nodes:** `42132280 (expanded: 46840918)`
- **Standalone Certificate:** [proofs/thm_set_image.html](../MKTD1/theorems/thm_set_image.html)

### 3.132 `thm_set_restriction` — Restricting a class function to a set (Theorem)

- **Identifier:** `thm_set_restriction` (entry `3.132`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(I:Class)((F class-function)⟶((I set)⟶(Restrict(F,I) set))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([I@Variable]:[Class@Type])(([F@Class.Expression] class-function)⟶(([I@Class.Expression] set)⟶(Restrict([F@Class.Expression],[I@Class.Expression]) set))))`
- **Proof Term:** `PForaR_prf (...)  (65339904 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity, axm_prop_disj_elim, axm_prop_excluded_middle, axm_global_choice, axm_tarski_universes, axm_exponent, axm_size_limitation`
- **Definitions Used:** `def_card_less_eq, def_iff, def_big_domain, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_subclass, def_class_eq, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_domain_restriction, def_class_function, def_family, def_pure_graph, def_is_set_valued, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_value_at_arg, def_unary_union, def_first_projection, def_second_projection, def_relational_image, def_inductive_class, def_omega, def_universe, def_class_universe, def_transitive_class, def_is_proper_class, def_flat_values, def_injective_class_function, def_cardinality, def_binary_intersection, def_unary_intersection, def_card_less`
- **Kernel Prf Nodes:** `65339904 (expanded: 97324740)`
- **Standalone Certificate:** [proofs/thm_set_restriction.html](../MKTD1/theorems/thm_set_restriction.html)

### 3.133 `thm_set_domain` — Domain of a set of graph entries (Theorem)

- **Identifier:** `thm_set_domain` (entry `3.133`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(I:Class)((I set)⟶(Dom(I) set)))`
- **Schema of Types (Unicode):** `(∀([I@Variable]:[Class@Type])(([I@Class.Expression] set)⟶(Dom([I@Class.Expression]) set)))`
- **Proof Term:** `PForaR_prf (...)  (42134437 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity, axm_global_choice, axm_prop_disj_elim, axm_tarski_universes, axm_exponent, axm_size_limitation`
- **Definitions Used:** `def_card_less_eq, def_iff, def_big_domain, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_subclass, def_class_eq, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_first_projection, def_second_projection, def_class_function, def_is_set_valued, def_relational_image, def_unary_union, def_inductive_class, def_omega, def_universe, def_class_universe, def_transitive_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_value_at_arg, def_is_proper_class, def_flat_values, def_pure_graph, def_family, def_injective_class_function, def_cardinality, def_binary_intersection, def_unary_intersection, def_card_less`
- **Kernel Prf Nodes:** `42134437 (expanded: 53516939)`
- **Standalone Certificate:** [proofs/thm_set_domain.html](../MKTD1/theorems/thm_set_domain.html)

### 3.134 `thm_dependent_type_sizes` — Sethood of dependent sums and products (Theorem)

- **Identifier:** `thm_dependent_type_sizes` (entry `3.134`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)((Dom(B) set)⟶((∀(x:Class)((x∈Dom(B))⟶(B(x) set)))⟶((Sigma(B) set)∧(Pi(B) set)))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])((Dom([B@Class.Expression]) set)⟶((∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))⟶([B@Class.Expression]([x@Class.Expression]) set)))⟶((Sigma([B@Class.Expression]) set)∧(Pi([B@Class.Expression]) set)))))`
- **Proof Term:** `PForaR_prf (...)  (168485385 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity, axm_global_choice, axm_prop_disj_elim, axm_tarski_universes, axm_exponent, axm_size_limitation`
- **Definitions Used:** `def_dependent_sum, def_iff, def_is_set, def_card_less_eq, def_big_domain, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_subclass, def_class_eq, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_power_class, def_class_function, def_is_set_valued, def_relational_image, def_unary_union, def_inductive_class, def_omega, def_universe, def_class_universe, def_transitive_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_value_at_arg, def_is_proper_class, def_flat_values, def_pure_graph, def_family, def_injective_class_function, def_cardinality, def_binary_intersection, def_unary_intersection, def_card_less, def_dependent_product`
- **Kernel Prf Nodes:** `168485385 (expanded: 187321011)`
- **Standalone Certificate:** [proofs/thm_dependent_type_sizes.html](../MKTD1/theorems/thm_dependent_type_sizes.html)

### 3.135 `thm_operation_lambda` — Abstraction of a typed operation on a set domain (Theorem)

- **Identifier:** `thm_operation_lambda` (entry `3.135`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(T:Class)((Dom(B) set)⟶((∀(x:Class)((x∈Dom(B))⟶(T(x)∈B(x))))⟶∃(f:Class)((f∈Pi(B))∧∀(x:Class)((x∈Dom(B))⟶(f(x)=T(x)))))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([T@Variable]:[Class@Type])((Dom([B@Class.Expression]) set)⟶((∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))⟶([T@Class.Expression]([x@Class.Expression])∈[B@Class.Expression]([x@Class.Expression]))))⟶∃([f@Variable]:[Class@Type])(([f@Class.Expression]∈Pi([B@Class.Expression]))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))⟶([f@Class.Expression]([x@Class.Expression])=[T@Class.Expression]([x@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (45310199 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity, axm_global_choice, axm_prop_disj_elim, axm_tarski_universes, axm_exponent, axm_size_limitation, axm_prop_excluded_middle`
- **Definitions Used:** `def_card_less_eq, def_iff, def_big_domain, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_subclass, def_class_eq, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_is_set, def_power_class, def_class_function, def_is_set_valued, def_relational_image, def_unary_union, def_inductive_class, def_omega, def_universe, def_class_universe, def_transitive_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_value_at_arg, def_is_proper_class, def_flat_values, def_pure_graph, def_family, def_injective_class_function, def_cardinality, def_binary_intersection, def_unary_intersection, def_card_less, def_dependent_sum, def_dependent_product`
- **Kernel Prf Nodes:** `45310199 (expanded: 52018899)`
- **Standalone Certificate:** [proofs/thm_operation_lambda.html](../MKTD1/theorems/thm_operation_lambda.html)

### 3.136 `thm_empty_recursion_approximation` — The empty recursion approximation (Theorem)

- **Identifier:** `thm_empty_recursion_approximation` (entry `3.136`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)((Dom(∅)=∅)∧TransfiniteApprox(G,∅)))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])((Dom(∅)=∅)∧TransfiniteApprox([G@Class.Expression],∅)))`
- **Proof Term:** `PForaR_prf (...)  (2745 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_right_in_sound`
- **Definitions Used:** `def_big_domain, def_iff, def_empty_set, def_subclass, def_class_eq, def_has_concentrated_values, def_flat_values, def_pure_graph, def_family, def_is_set_valued, def_class_function, def_inductive_class, def_omega, def_is_set, def_set_function, def_transitive_class, def_ordinal_class, def_class_of_ordinals, def_transfinite_approximation`
- **Kernel Prf Nodes:** `2745 (expanded: 3345)`
- **Standalone Certificate:** [proofs/thm_empty_recursion_approximation.html](../MKTD1/theorems/thm_empty_recursion_approximation.html)

### 3.141 `thm_m_root` — The root of an M-tree has an admissible label (Theorem)

- **Identifier:** `thm_m_root` (entry `3.141`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(t:Class)((t∈MType(B))⟶(t(∅)∈Dom(B))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])(([t@Class.Expression]∈MType([B@Class.Expression]))⟶([t@Class.Expression](∅)∈Dom([B@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (213 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension`
- **Definitions Used:** `def_m_type, def_iff, def_m_invariant`
- **Kernel Prf Nodes:** `213`
- **Standalone Certificate:** [proofs/thm_m_root.html](../MKTD1/theorems/thm_m_root.html)

### 3.142 `thm_m_branch` — Every enabled branch of an M-tree is an M-tree (Theorem)

- **Identifier:** `thm_m_branch` (entry `3.142`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(t:Class)∀(b:Class)((t∈MType(B))⟶((b∈B(t(∅)))⟶(MTail(t,(t(∅),b))∈MType(B)))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])∀([b@Variable]:[Class@Type])(([t@Class.Expression]∈MType([B@Class.Expression]))⟶(([b@Class.Expression]∈[B@Class.Expression]([t@Class.Expression](∅)))⟶(MTail([t@Class.Expression],([t@Class.Expression](∅),[b@Class.Expression]))∈MType([B@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (505 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension`
- **Definitions Used:** `def_m_type, def_iff, def_m_invariant, def_is_set`
- **Kernel Prf Nodes:** `505`
- **Standalone Certificate:** [proofs/thm_m_branch.html](../MKTD1/theorems/thm_m_branch.html)

### 3.144 `thm_successor_recursion_approximation` — Successor extension of a recursion approximation (Theorem)

- **Identifier:** `thm_successor_recursion_approximation` (entry `3.144`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(A:Class)((G class-function)⟶((Dom(G)=V)⟶(ApproxOn(G,g,A)⟶∃(h:Class)(ApproxOn(G,h,(A∪{A}))∧((Restrict(h,A)=g)∧(h(A)=G(g))))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(([G@Class.Expression] class-function)⟶((Dom([G@Class.Expression])=V)⟶(ApproxOn([G@Class.Expression],[g@Class.Expression],[A@Class.Expression])⟶∃([h@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[h@Class.Expression],([A@Class.Expression]∪{[A@Class.Expression]}))∧((Restrict([h@Class.Expression],[A@Class.Expression])=[g@Class.Expression])∧([h@Class.Expression]([A@Class.Expression])=[G@Class.Expression]([g@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (57898083 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_heredity, axm_prop_verum, axm_right_in_sound, axm_prop_ex_falso, axm_omega_is_set, axm_exponent, axm_pair_set, axm_prop_neg_elim, axm_regularity, axm_prop_disj_elim, axm_tarski_universes, axm_global_choice, axm_size_limitation, axm_prop_excluded_middle`
- **Definitions Used:** `def_approximation_on, def_iff, def_domain_restriction, def_is_set, def_subclass, def_transfinite_approximation, def_set_function, def_universal_class, def_class_eq, def_class_function, def_is_set_valued, def_empty_set, def_transitive_class, def_ordinal_class, def_class_of_ordinals, def_binary_union, def_power_class, def_singleton_set, def_inductive_class, def_big_domain, def_dunaev_ordered_pair, def_unordered_pair, def_pairful_class, def_unary_union, def_omega, def_universe, def_class_universe, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_value_at_arg, def_is_proper_class, def_flat_values, def_pure_graph, def_family, def_card_less_eq, def_relational_image, def_injective_class_function, def_cardinality, def_binary_intersection, def_unary_intersection, def_card_less, def_first_projection, def_second_projection`
- **Kernel Prf Nodes:** `57898083 (expanded: 151485173)`
- **Standalone Certificate:** [proofs/thm_successor_recursion_approximation.html](../MKTD1/theorems/thm_successor_recursion_approximation.html)

### 3.145 `thm_limit_recursion_approximation` — Existence of a recursion approximation on a set limit ordinal (Theorem)

- **Identifier:** `thm_limit_recursion_approximation` (entry `3.145`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(A:Class)((A∈On)⟶(LimitOrd(A)⟶((∀(x:Class)((x∈A)⟶∃(f:Class)ApproxOn(G,f,x)))⟶∃(h:Class)(ApproxOn(G,h,A)∧∀(x:Class)((x∈A)⟶∀(f:Class)(ApproxOn(G,f,x)⟶(Restrict(h,x)=f))))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(([A@Class.Expression]∈On)⟶(LimitOrd([A@Class.Expression])⟶((∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[A@Class.Expression])⟶∃([f@Variable]:[Class@Type])ApproxOn([G@Class.Expression],[f@Class.Expression],[x@Class.Expression])))⟶∃([h@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[h@Class.Expression],[A@Class.Expression])∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[A@Class.Expression])⟶∀([f@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[f@Class.Expression],[x@Class.Expression])⟶(Restrict([h@Class.Expression],[x@Class.Expression])=[f@Class.Expression]))))))))`
- **Proof Term:** `PForaR_prf (...)  (75 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_global_choice, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_right_in_sound, axm_prop_neg_elim, axm_regularity, axm_prop_disj_elim, axm_tarski_universes, axm_exponent, axm_size_limitation, axm_prop_excluded_middle`
- **Definitions Used:** `def_limit_ordinal, def_iff, def_is_set, def_subclass, def_class_eq, def_singleton_set, def_binary_union, def_approximation_on, def_transfinite_approximation, def_set_function, def_class_function, def_is_set_valued, def_big_domain, def_dunaev_ordered_pair, def_empty_set, def_unordered_pair, def_universal_class, def_pairful_class, def_power_class, def_unary_union, def_inductive_class, def_omega, def_universe, def_class_universe, def_transitive_class, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_value_at_arg, def_is_proper_class, def_flat_values, def_pure_graph, def_family, def_card_less_eq, def_relational_image, def_injective_class_function, def_cardinality, def_binary_intersection, def_unary_intersection, def_card_less, def_domain_restriction, def_class_of_ordinals, def_ordinal_class, def_first_projection, def_second_projection`
- **Kernel Prf Nodes:** `75 (expanded: 230615023)`
- **Standalone Certificate:** [proofs/thm_limit_recursion_approximation.html](../MKTD1/theorems/thm_limit_recursion_approximation.html)

### 3.146 `thm_ordinal_recursion_approximation` — Recursion approximation existence on every set ordinal (Theorem)

- **Identifier:** `thm_ordinal_recursion_approximation` (entry `3.146`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)((G class-function)⟶((Dom(G)=V)⟶∀(A:Class)((A∈On)⟶∃(f:Class)ApproxOn(G,f,A)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])(([G@Class.Expression] class-function)⟶((Dom([G@Class.Expression])=V)⟶∀([A@Variable]:[Class@Type])(([A@Class.Expression]∈On)⟶∃([f@Variable]:[Class@Type])ApproxOn([G@Class.Expression],[f@Class.Expression],[A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (1455 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_heredity, axm_prop_verum, axm_right_in_sound, axm_prop_ex_falso, axm_omega_is_set, axm_exponent, axm_pair_set, axm_prop_neg_elim, axm_regularity, axm_prop_disj_elim, axm_tarski_universes, axm_global_choice, axm_size_limitation, axm_prop_excluded_middle`
- **Definitions Used:** `def_is_set, def_iff, def_class_of_ordinals, def_ordinal_class, def_transitive_class, def_subclass, def_binary_intersection, def_power_class, def_approximation_on, def_domain_restriction, def_transfinite_approximation, def_set_function, def_universal_class, def_class_eq, def_class_function, def_is_set_valued, def_empty_set, def_binary_union, def_singleton_set, def_inductive_class, def_big_domain, def_dunaev_ordered_pair, def_unordered_pair, def_pairful_class, def_unary_union, def_omega, def_universe, def_class_universe, def_at_most_one, def_exists_unique, def_has_concentrated_values, def_value_at_arg, def_is_proper_class, def_flat_values, def_pure_graph, def_family, def_card_less_eq, def_relational_image, def_injective_class_function, def_cardinality, def_unary_intersection, def_card_less, def_first_projection, def_second_projection`
- **Kernel Prf Nodes:** `1455 (expanded: 382102798)`
- **Standalone Certificate:** [proofs/thm_ordinal_recursion_approximation.html](../MKTD1/theorems/thm_ordinal_recursion_approximation.html)

### 3.147 `thm_m_bisimulation` — Coinduction: a bisimulation on an M-type relates only equal trees (Theorem)

- **Identifier:** `thm_m_bisimulation` (entry `3.147`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(R:Class)((∀(t:Class)∀(u:Class)(((t,u)∈R)⟶((t∈MType(B))∧((u∈MType(B))∧((t(∅)=u(∅))∧∀(b:Class)((b∈B(t(∅)))⟶((MTail(t,(t(∅),b)),MTail(u,(u(∅),b)))∈R)))))))⟶∀(t:Class)∀(u:Class)(((t,u)∈R)⟶(t=u))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])((∀([t@Variable]:[Class@Type])∀([u@Variable]:[Class@Type])((([t@Class.Expression],[u@Class.Expression])∈[R@Class.Expression])⟶(([t@Class.Expression]∈MType([B@Class.Expression]))∧(([u@Class.Expression]∈MType([B@Class.Expression]))∧(([t@Class.Expression](∅)=[u@Class.Expression](∅))∧∀([b@Variable]:[Class@Type])(([b@Class.Expression]∈[B@Class.Expression]([t@Class.Expression](∅)))⟶((MTail([t@Class.Expression],([t@Class.Expression](∅),[b@Class.Expression])),MTail([u@Class.Expression],([u@Class.Expression](∅),[b@Class.Expression])))∈[R@Class.Expression])))))))⟶∀([t@Variable]:[Class@Type])∀([u@Variable]:[Class@Type])((([t@Class.Expression],[u@Class.Expression])∈[R@Class.Expression])⟶([t@Class.Expression]=[u@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (19630877 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_right_in_sound, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_pair_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_disj_elim, axm_tarski_universes, axm_exponent, axm_prop_excluded_middle`
- **Definitions Used:** `def_m_type, def_iff, def_m_invariant, def_pure_graph, def_is_set, def_big_domain, def_dunaev_ordered_pair, def_binary_union, def_empty_set, def_subclass, def_class_eq, def_unordered_pair, def_singleton_set, def_universal_class, def_pairful_class, def_power_class, def_set_function, def_class_function, def_is_set_valued, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_value_at_arg, def_unary_union, def_inductive_class, def_omega, def_universe, def_class_universe, def_transitive_class, def_m_tail, def_m_paths`
- **Kernel Prf Nodes:** `19630877 (expanded: 20934233)`
- **Standalone Certificate:** [proofs/thm_m_bisimulation.html](../MKTD1/theorems/thm_m_bisimulation.html)

### 3.148 `thm_m_corecursion_unique` — Uniqueness of corecursion into an M-type (Theorem)

- **Identifier:** `thm_m_corecursion_unique` (entry `3.148`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(X:Class)∀(a:Class)∀(s:Class)∀(h:Class)∀(k:Class)((∀(x:Class)((x∈X)⟶((h(x)∈MType(B))∧((k(x)∈MType(B))∧((h(x)(∅)=a(x))∧((k(x)(∅)=a(x))∧∀(b:Class)((b∈B(a(x)))⟶((s(x)(b)∈X)∧((MTail(h(x),(a(x),b))=h(s(x)(b)))∧(MTail(k(x),(a(x),b))=k(s(x)(b))))))))))))⟶∀(x:Class)((x∈X)⟶(h(x)=k(x)))))`
- **Schema of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([s@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])∀([k@Variable]:[Class@Type])((∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[X@Class.Expression])⟶(([h@Class.Expression]([x@Class.Expression])∈MType([B@Class.Expression]))∧(([k@Class.Expression]([x@Class.Expression])∈MType([B@Class.Expression]))∧(([h@Class.Expression]([x@Class.Expression])(∅)=[a@Class.Expression]([x@Class.Expression]))∧(([k@Class.Expression]([x@Class.Expression])(∅)=[a@Class.Expression]([x@Class.Expression]))∧∀([b@Variable]:[Class@Type])(([b@Class.Expression]∈[B@Class.Expression]([a@Class.Expression]([x@Class.Expression])))⟶(([s@Class.Expression]([x@Class.Expression])([b@Class.Expression])∈[X@Class.Expression])∧((MTail([h@Class.Expression]([x@Class.Expression]),([a@Class.Expression]([x@Class.Expression]),[b@Class.Expression]))=[h@Class.Expression]([s@Class.Expression]([x@Class.Expression])([b@Class.Expression])))∧(MTail([k@Class.Expression]([x@Class.Expression]),([a@Class.Expression]([x@Class.Expression]),[b@Class.Expression]))=[k@Class.Expression]([s@Class.Expression]([x@Class.Expression])([b@Class.Expression]))))))))))))⟶∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[X@Class.Expression])⟶([h@Class.Expression]([x@Class.Expression])=[k@Class.Expression]([x@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (9345691 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_pair_set, axm_right_in_sound, axm_prop_ex_falso, axm_prop_disj_elim, axm_tarski_universes, axm_heredity, axm_exponent, axm_omega_is_set, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_excluded_middle`
- **Definitions Used:** `def_is_set, def_iff, def_binary_union, def_subclass, def_class_eq, def_unordered_pair, def_unary_union, def_singleton_set, def_power_class, def_inductive_class, def_omega, def_empty_set, def_universe, def_class_universe, def_transitive_class, def_dunaev_ordered_pair, def_universal_class, def_pairful_class, def_value_at_arg, def_m_tail, def_m_type, def_m_invariant, def_pure_graph, def_big_domain, def_set_function, def_class_function, def_is_set_valued, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_m_paths`
- **Kernel Prf Nodes:** `9345691 (expanded: 30881289)`
- **Standalone Certificate:** [proofs/thm_m_corecursion_unique.html](../MKTD1/theorems/thm_m_corecursion_unique.html)

## 4. Metalogical Laws (4.01-4.08) (4.01-4.08)

Explicit substitution, context encoding, co-necessitation, uniqueness quantifiers, and reflected comprehension.

### 4.08 `thm_reduced_var_subst_laws` — Hit, miss, self and diagonal laws of SubstVar(t, x, v) (Theorem)

- **Identifier:** `thm_reduced_var_subst_laws` (entry `4.08`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((∀(t:Class)∀(x:Class)∀(v:Class)(((v=x)⟶(SubstVar(t,x,v)=t))∧((¬(v=x))⟶(SubstVar(t,x,v)=v))))∧((∀(x:Class)∀(v:Class)(SubstVar(x,x,v)=v))∧∀(a:Class)∀(x:Class)(SubstVar(a,x,x)=a)))`
- **Schema of Types (Unicode):** `((∀([t@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([v@Variable]:[Class@Type])((([v@Class.Expression]=[x@Class.Expression])⟶(SubstVar([t@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[t@Class.Expression]))∧((¬([v@Class.Expression]=[x@Class.Expression]))⟶(SubstVar([t@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[v@Class.Expression]))))∧((∀([x@Variable]:[Class@Type])∀([v@Variable]:[Class@Type])(SubstVar([x@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[v@Class.Expression]))∧∀([a@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])(SubstVar([a@Class.Expression],[x@Class.Expression],[x@Class.Expression])=[a@Class.Expression])))`
- **Proof Term:** `PAndR_prf (..., ...)  (2069 kernel proof nodes)`
- **Axioms Used:** `axm_left_in_sound, axm_class_comprehension, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_excluded_middle`
- **Definitions Used:** `def_reduced_var_subst, def_iff, def_subclass, def_is_set, def_class_eq`
- **Kernel Prf Nodes:** `2069`
- **Kernel Note:** Kernel theorem thm_reduced_var_subst_laws, for arbitrary classes: the hit law (v = x) -> (SubstVar(t, x, v) = t), the miss law (~(v = x)) -> (SubstVar(t, x, v) = v), SubstVar(x, x, v) = v and SubstVar(a, x, x) = a.
- **Standalone Certificate:** [proofs/thm_reduced_var_subst_laws.html](../MKTD1/theorems/thm_reduced_var_subst_laws.html)

## 5. Incompleteness-Related Statements (5.01-5.02) (5.01-5.02)

Formalized Löb's theorem and Gödel's second incompleteness theorem.

### 5.01 `thm_loeb` — Löb's theorem (Theorem)

- **Identifier:** `thm_loeb` (entry `5.01`, kind: `Theorem`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)(𝘍,[]⊢‹(𝘛,[]⊢‹(𝘛,[]⊢‹⟦𝛗⟧›)⟶⟦𝛗⟧›)⟶(𝘛,[]⊢‹⟦𝛗⟧›)›))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])(𝘍,[]⊢‹(𝘛,[]⊢‹(𝘛,[]⊢‹⟦[𝛗@Fm.Expression]⟧›)⟶⟦[𝛗@Fm.Expression]⟧›)⟶(𝘛,[]⊢‹⟦[𝛗@Fm.Expression]⟧›)›))`
- **Proof Term:** `PMP_prf (..., ...)  (16 kernel proof nodes)`
- **Axioms Used:** `axm_prop_frege, axm_prop_weakening, axm_prop_verum`
- **Definitions Used:** `(none); unchecked postulates: thm_loeb (this entry)`
- **Kernel Prf Nodes:** `16`
- **Kernel Note:** Not derived: the kernel accepts this statement as an unchecked postulate of the same name, and every entry that uses it shows Depends on Unchecked. Stated in 𝘍 (since 2026-12-05, #8194; before, in an unspecified elementary metatheory 𝘌): it says that Löb's theorem holds for the r.e. base theory 𝘛. It is not a derivation in 𝘛 itself: 𝘛 has no derivability conditions D1-D3 for Holds(𝘛, .), and without them the statement read in 𝘛 is false in some structure. In the model it is true because replacing every Holds(𝘛, .) by ⊤ maps 𝘛-derivations to 𝘛-derivations (docs/models/mktd1_model.tex). An informal outline, not connected to the kernel, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/thm_loeb.html](../MKTD1/theorems/thm_loeb.html)

### 5.02 `thm_second_incompleteness` — Gödel's second incompleteness theorem (Theorem)

- **Identifier:** `thm_second_incompleteness` (entry `5.02`, kind: `Theorem`, status: `Postulated (Unchecked Kernel Schema, Not Derived) (Depends on Unchecked: thm_loeb)`)
- **Formula (Unicode):** `(𝘍,[]⊢‹(¬(𝘛,[]⊢‹⊥›))⟶¬(𝘛,[]⊢‹¬(𝘛,[]⊢‹⊥›)›)›)`
- **Schema of Types (Unicode):** `(𝘍,[]⊢‹(¬(𝘛,[]⊢‹⊥›))⟶¬(𝘛,[]⊢‹¬(𝘛,[]⊢‹⊥›)›)›)`
- **Proof Term:** `PMP_prf (..., ...)  (16 kernel proof nodes)`
- **Axioms Used:** `axm_prop_neg_elim, axm_prop_neg_intro, axm_prop_weakening, axm_prop_frege`
- **Definitions Used:** `(none); unchecked postulates: thm_second_incompleteness (this entry), thm_loeb`
- **Kernel Prf Nodes:** `16`
- **Kernel Note:** Not derived: the kernel accepts this statement as an unchecked postulate of the same name, and it depends on 5.01 thm_loeb. It is about the r.e. base theory 𝘛 and is stated in 𝘍, as 5.01 thm_loeb (#8194, 2026-12-05); it does not apply to 𝘍, which is not r.e. An informal outline, not connected to the kernel, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/thm_second_incompleteness.html](../MKTD1/theorems/thm_second_incompleteness.html)

