<!-- AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND.
     Source files: set_theory_prover/program/mktd1/main/all.ML,
                   set_theory_prover/program/mktd1/pedestal/typetheory.ML,
                   set_theory_prover/program/mktd1/library/foundations.ML,
                   set_theory_prover/program/mktd1/library/entries.ML
     Generator:    set_theory_prover/program/mktd1/site/MKTD1A_html_generator.ML
     Regenerate:   cd /botworkspace/set_theory_prover && bash tools/export_site.sh --only MKTD1A
-->

# Obelisk Proof Assistant — Dependent Types, Families, Σ/Π & Universes

Directly generated from `mktd1/main/all.ML` via `mktd1/library/order_dependent_types.txt`.

- **Machine-Readable JSON Database:** [theory_db.json](theory_db.json)
- **MKTD3-system Formulas-as-Types Markdown:** [MKTD3_library.md](MKTD3_library.md)
- **MKTD3-system JSON Database:** [MKTD3_library.json](MKTD3_library.json)
- **Plain-Text Specification:** [MKTD1A_entries.txt](MKTD1A_entries.txt)

## 3. Set/Class-Theoretic Foundations (3.01-3.817) (3.01-3.817)

Impredicative Morse-Kelley (MKTD1A-theory) class comprehension, sethood, ordinals, Dunaev pairs, cardinals, universes, and reflection.

### 3.34 `def_successor` — Successor Succ(a) = a ∪ {a} (Definition)

- **Identifier:** `def_successor` (entry `3.34`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(a:Class)(Succ(a)=(a∪{a})))`
- **Schema of Types (Unicode):** `(∀([a@Variable]:[Class@Type])(Succ([a@Class.Expression])=([a@Class.Expression]∪{[a@Class.Expression]})))`
- **Proof Term:** `PPedestalDef_prf ("def_successor")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_successor (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Conservative definition (def_successor, PPedestalDef_prf) of the von Neumann successor. Used in def_natural_number_models, def_inductive_class, def_limit_ordinal, def_von_neumann_stage_laws and def_set_rank_laws instead of writing a twice; proofs unfold it by equality substitution.
- **Standalone Certificate:** [proofs/def_successor.html](../MKTD1A/definitions/def_successor.html)

### 3.69 `def_big_domain` — Domain (includes arguments with proper class values) (Definition)

- **Identifier:** `def_big_domain` (entry `3.69`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)(Dom(F)={x|∃(b:Class)((x,b)∈F)}))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(Dom([F@Class.Expression])={[x@Class.Expression]|∃([b@Variable]:[Class@Type])(([x@Class.Expression],[b@Class.Expression])∈[F@Class.Expression])}))`
- **Proof Term:** `PPedestalDef_prf ("def_big_domain")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_big_domain (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_big_domain.html](../MKTD1A/definitions/def_big_domain.html)

### 3.70 `def_class_conditional` — CIF-THEN-ELSE-FI (Class conditional with NFV side condition and context turnstile) (Definition Schema)

- **Identifier:** `def_class_conditional` (entry `3.70`, kind: `Definition Schema`, status: `Postulated (Unchecked Pedestal Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(𝒲:Theory)∀(C:Ctx)∀(v:Variable)∀(𝛙:Fm)∀(A:Class)∀(B:Class)((¬Fm.IFV(v,𝛙))⟶(𝒲,C⊢‹⟦CIF ⟦𝛙⟧ THEN A ELSE B FI⟧={⦃v⦄|(⟦𝛙⟧∧(⦃v⦄∈A))∨((¬⟦𝛙⟧)∧(⦃v⦄∈B))}›)))`
- **Schema of Types (Unicode):** `(∀([𝒲@Variable]:[Theory@Type])∀([C@Variable]:[Ctx@Type])∀([v@Variable]:[Variable@Type])∀([𝛙@Variable]:[Fm@Type])∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((¬Fm.IFV([v@Variable.Expression],[𝛙@Fm.Expression]))⟶([𝒲@Theory.Expression],[C@Ctx.Expression]⊢‹⟦CIF ⟦[𝛙@Fm.Expression]⟧ THEN [A@Class.Expression] ELSE [B@Class.Expression] FI⟧={[⦃[v@Variable.Expression]⦄@Class.Expression]|(⟦[𝛙@Fm.Expression]⟧∧([⦃[v@Variable.Expression]⦄@Class.Expression]∈[A@Class.Expression]))∨((¬⟦[𝛙@Fm.Expression]⟧)∧([⦃[v@Variable.Expression]⦄@Class.Expression]∈[B@Class.Expression]))}›)))`
- **Proof Term:** `PPedestalDef_prf ("def_class_conditional")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: def_class_conditional (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_class_conditional.html](../MKTD1A/definitions/def_class_conditional.html)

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

### 3.75 `def_value_at_arg` — Evaluation of a [function|class-function|family] (Definition)

- **Identifier:** `def_value_at_arg` (entry `3.75`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)∀(a:Class)(F(a)=⟦CIF (∃(s:Class)((a,s)∈F)) THEN ⋃{s|(a,s)∈F} ELSE V FI⟧))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])([F@Class.Expression]([a@Class.Expression])=⟦CIF (∃([s@Variable]:[Class@Type])(([a@Class.Expression],[s@Class.Expression])∈[F@Class.Expression])) THEN ⋃{[s@Class.Expression]|([a@Class.Expression],[s@Class.Expression])∈[F@Class.Expression]} ELSE V FI⟧))`
- **Proof Term:** `PPedestalDef_prf ("def_value_at_arg")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_value_at_arg (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_value_at_arg.html](../MKTD1A/definitions/def_value_at_arg.html)

### 3.83 `def_relational_image` — Image class (Definition)

- **Identifier:** `def_relational_image` (entry `3.83`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)∀(A:Class)(F[A]={b|∃(a∈A)(F(a)=b)}))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])([F@Class.Expression][[A@Class.Expression]]={[b@Class.Expression]|∃(a∈[A@Class.Expression])([F@Class.Expression]([a@Class.Expression])=[b@Class.Expression])}))`
- **Proof Term:** `PPedestalDef_prf ("def_relational_image")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_relational_image (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_relational_image.html](../MKTD1A/definitions/def_relational_image.html)

### 3.84 `def_set_valued_domain` — Set-valued domain (Definition)

- **Identifier:** `def_set_valued_domain` (entry `3.84`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)(dom(F)={x|F(x) set}))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(dom([F@Class.Expression])={[x@Class.Expression]|[F@Class.Expression]([x@Class.Expression]) set}))`
- **Proof Term:** `PPedestalDef_prf ("def_set_valued_domain")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_set_valued_domain (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_set_valued_domain.html](../MKTD1A/definitions/def_set_valued_domain.html)

### 3.85 `def_set_valued_range` — Set-valued range (Definition)

- **Identifier:** `def_set_valued_range` (entry `3.85`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)(ran(F)=F[dom(F)]))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(ran([F@Class.Expression])=[F@Class.Expression][dom([F@Class.Expression])]))`
- **Proof Term:** `PPedestalDef_prf ("def_set_valued_range")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_set_valued_range (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_set_valued_range.html](../MKTD1A/definitions/def_set_valued_range.html)

### 3.86 `def_is_singleton` — “Has exactly one element” predicate (Definition)

- **Identifier:** `def_is_singleton` (entry `3.86`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(s:Class)((s singleton)⟷(∃!(x:Class)(x∈s))))`
- **Schema of Types (Unicode):** `(∀([s@Variable]:[Class@Type])(([s@Class.Expression] singleton)⟷(∃!([x@Variable]:[Class@Type])([x@Class.Expression]∈[s@Class.Expression]))))`
- **Proof Term:** `PPedestalDef_prf ("def_is_singleton")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_is_singleton (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_is_singleton.html](../MKTD1A/definitions/def_is_singleton.html)

### 3.87 `def_is_set_valued` — “Is set-valued” predicate (Definition)

- **Identifier:** `def_is_set_valued` (entry `3.87`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)((F set-valued)⟷(∀(x∈Dom(F))(F(x) set))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(([F@Class.Expression] set-valued)⟷(∀(x∈Dom([F@Class.Expression]))([F@Class.Expression]([x@Class.Expression]) set))))`
- **Proof Term:** `PPedestalDef_prf ("def_is_set_valued")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_is_set_valued (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_is_set_valued.html](../MKTD1A/definitions/def_is_set_valued.html)

### 3.88 `def_has_concentrated_values` — “Has concentrated set values” predicate (Definition)

- **Identifier:** `def_has_concentrated_values` (entry `3.88`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)((F concentrated set values)⟷(∀(x∈Dom(F))((F(x) set)⟶∃!(y:Class)((x,y)∈F)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(([F@Class.Expression] concentrated set values)⟷(∀(x∈Dom([F@Class.Expression]))(([F@Class.Expression]([x@Class.Expression]) set)⟶∃!([y@Variable]:[Class@Type])(([x@Class.Expression],[y@Class.Expression])∈[F@Class.Expression])))))`
- **Proof Term:** `PPedestalDef_prf ("def_has_concentrated_values")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_has_concentrated_values (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_has_concentrated_values.html](../MKTD1A/definitions/def_has_concentrated_values.html)

### 3.89 `def_flat_values` — “Has flat proper values” predicate (Definition)

- **Identifier:** `def_flat_values` (entry `3.89`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)((F flat proper values)⟷(∀(x∈Dom(F))((F(x) proper)⟶∀(b:Class)(((x,b)∈F)⟶(b singleton))))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(([F@Class.Expression] flat proper values)⟷(∀(x∈Dom([F@Class.Expression]))(([F@Class.Expression]([x@Class.Expression]) proper)⟶∀([b@Variable]:[Class@Type])((([x@Class.Expression],[b@Class.Expression])∈[F@Class.Expression])⟶([b@Class.Expression] singleton))))))`
- **Proof Term:** `PPedestalDef_prf ("def_flat_values")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_flat_values (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_flat_values.html](../MKTD1A/definitions/def_flat_values.html)

### 3.90 `def_family` — “Is a family” predicate (Definition)

- **Identifier:** `def_family` (entry `3.90`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)((F family)⟷((F concentrated set values)∧((F flat proper values)∧isPureGraph(F)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(([F@Class.Expression] family)⟷(([F@Class.Expression] concentrated set values)∧(([F@Class.Expression] flat proper values)∧isPureGraph([F@Class.Expression])))))`
- **Proof Term:** `PPedestalDef_prf ("def_family")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_family (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_family.html](../MKTD1A/definitions/def_family.html)

### 3.91 `def_class_function` — “Is a class-function” predicate (Definition)

- **Identifier:** `def_class_function` (entry `3.91`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)((F class-function)⟷((F family)∧(F set-valued))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(([F@Class.Expression] class-function)⟷(([F@Class.Expression] family)∧([F@Class.Expression] set-valued))))`
- **Proof Term:** `PPedestalDef_prf ("def_class_function")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_class_function (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_class_function.html](../MKTD1A/definitions/def_class_function.html)

### 3.92 `def_injective` — “Is injective” predicate (Definition)

- **Identifier:** `def_injective` (entry `3.92`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)((F injective)⟷(∀(y:Class)!(x:Class)((x∈Dom(F))∧(F(x)=y)))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(([F@Class.Expression] injective)⟷(∀([y@Variable]:[Class@Type])!([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([F@Class.Expression]))∧([F@Class.Expression]([x@Class.Expression])=[y@Class.Expression])))))`
- **Proof Term:** `PPedestalDef_prf ("def_injective")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_injective (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_injective.html](../MKTD1A/definitions/def_injective.html)

### 3.93 `def_set_function` — “Is a function” predicate (Definition)

- **Identifier:** `def_set_function` (entry `3.93`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(f:Class)((f function)⟷((f class-function)∧(f set))))`
- **Schema of Types (Unicode):** `(∀([f@Variable]:[Class@Type])(([f@Class.Expression] function)⟷(([f@Class.Expression] class-function)∧([f@Class.Expression] set))))`
- **Proof Term:** `PPedestalDef_prf ("def_set_function")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_set_function (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_set_function.html](../MKTD1A/definitions/def_set_function.html)

### 3.94 `def_semi_singleton` — “Semi-singleton” predicate (Definition)

- **Identifier:** `def_semi_singleton` (entry `3.94`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(s:Class)((s semi-singleton)⟷(∀(x:Class)∀(y:Class)(((x∈s)∧(y∈s))⟶(x=y)))))`
- **Schema of Types (Unicode):** `(∀([s@Variable]:[Class@Type])(([s@Class.Expression] semi-singleton)⟷(∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])((([x@Class.Expression]∈[s@Class.Expression])∧([y@Class.Expression]∈[s@Class.Expression]))⟶([x@Class.Expression]=[y@Class.Expression])))))`
- **Proof Term:** `PPedestalDef_prf ("def_semi_singleton")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_semi_singleton (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_semi_singleton.html](../MKTD1A/definitions/def_semi_singleton.html)

### 3.95 `def_semi_singleton_subclass` — “Semi-singleton subset” relation (Definition)

- **Identifier:** `def_semi_singleton_subclass` (entry `3.95`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(s:Class)∀(A:Class)((s sss A)⟷((s semi-singleton)∧(s⊆A))))`
- **Schema of Types (Unicode):** `(∀([s@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(([s@Class.Expression] sss [A@Class.Expression])⟷(([s@Class.Expression] semi-singleton)∧([s@Class.Expression]⊆[A@Class.Expression]))))`
- **Proof Term:** `PPedestalDef_prf ("def_semi_singleton_subclass")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_semi_singleton_subclass (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_semi_singleton_subclass.html](../MKTD1A/definitions/def_semi_singleton_subclass.html)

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

### 3.98 `def_class_injection` — Class injection: an injective class-function (Definition)

- **Identifier:** `def_class_injection` (entry `3.98`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)((F class-injection)⟷((F class-function)∧(F injective))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(([F@Class.Expression] class-injection)⟷(([F@Class.Expression] class-function)∧([F@Class.Expression] injective))))`
- **Proof Term:** `PPedestalDef_prf ("def_class_injection")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_class_injection (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_class_injection.html](../MKTD1A/definitions/def_class_injection.html)

### 3.99 `def_class_map` — Class function from A to B (Definition)

- **Identifier:** `def_class_map` (entry `3.99`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(G:Class)∀(A:Class)∀(B:Class)((G:A→B)⟷((G class-function)∧((dom(G)=A)∧(ran(G)⊆B)))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([G@Class.Expression]:[A@Class.Expression]→[B@Class.Expression])⟷(([G@Class.Expression] class-function)∧((dom([G@Class.Expression])=[A@Class.Expression])∧(ran([G@Class.Expression])⊆[B@Class.Expression])))))`
- **Proof Term:** `PPedestalDef_prf ("def_class_map")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_class_map (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_class_map.html](../MKTD1A/definitions/def_class_map.html)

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

### 3.102 `def_card_less_eq` — “Is not strictly larger than” binary relation (Definition)

- **Identifier:** `def_card_less_eq` (entry `3.102`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A≼B)⟷(∃(G:Class)((G:A→B)∧(G injective)))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression]≼[B@Class.Expression])⟷(∃([G@Variable]:[Class@Type])(([G@Class.Expression]:[A@Class.Expression]→[B@Class.Expression])∧([G@Class.Expression] injective)))))`
- **Proof Term:** `PPedestalDef_prf ("def_card_less_eq")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_card_less_eq (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_card_less_eq.html](../MKTD1A/definitions/def_card_less_eq.html)

### 3.103 `thm_card_less_eq_iff_injection_on_superdomain` — Equivalence of exact-domain and extended injection witnesses (Theorem)

- **Identifier:** `thm_card_less_eq_iff_injection_on_superdomain` (entry `3.103`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A≼B)⟷(∃(F:Class)((((F class-function)∧(A⊆Dom(F)))∧(F[A]⊆B))∧(F injective)))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression]≼[B@Class.Expression])⟷(∃([F@Variable]:[Class@Type])(((([F@Class.Expression] class-function)∧([A@Class.Expression]⊆Dom([F@Class.Expression])))∧([F@Class.Expression][[A@Class.Expression]]⊆[B@Class.Expression]))∧([F@Class.Expression] injective)))))`
- **Proof Term:** `PForaR_prf (...)  (18111 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_excluded_middle, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_prop_verum, axm_prop_neg_elim, axm_regularity, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set`
- **Definitions Used:** `def_card_less_eq, def_class_map, def_class_eq, def_subclass, def_is_set, def_big_domain, def_is_proper_class, def_universal_class, def_power_class, def_value_at_arg, def_set_valued_domain, def_is_set_valued, def_class_function, def_relational_image, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_set_valued_range, def_family, def_has_concentrated_values, def_exists_unique, def_at_most_one, def_single_valued, def_flat_values, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection, def_pure_graph, def_injective`
- **Pedestal Prf Nodes:** `18111 (expanded: 154298211)`
- **Standalone Certificate:** [proofs/thm_card_less_eq_iff_injection_on_superdomain.html](../MKTD1A/theorems/thm_card_less_eq_iff_injection_on_superdomain.html)

### 3.104 `def_cardinality` — Class cardinality (Definition)

- **Identifier:** `def_cardinality` (entry `3.104`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(K:Class)(|K|=(ON∩⋂{a|(a∈ON)∧(K≼a)})))`
- **Schema of Types (Unicode):** `(∀([K@Variable]:[Class@Type])(|[K@Class.Expression]|=(ON∩⋂{[a@Class.Expression]|([a@Class.Expression]∈ON)∧([K@Class.Expression]≼[a@Class.Expression])})))`
- **Proof Term:** `PPedestalDef_prf ("def_cardinality")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_cardinality (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** |K| is the least ordinal a with K ≼ a when such an ordinal exists (K a well-orderable set). When there is none (K a proper class), the intersection is taken over the empty class and |K| = ON ∩ V = ON. With global choice the two orders agree (thm_card_less_order): (|A| ≺ |B|) ⟷ (A ≺ B).
- **Standalone Certificate:** [proofs/def_cardinality.html](../MKTD1A/definitions/def_cardinality.html)

### 3.105 `def_card_less` — “Is strictly smaller than” binary relation (Definition)

- **Identifier:** `def_card_less` (entry `3.105`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((A≺B)⟷(¬(B≼A))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])(([A@Class.Expression]≺[B@Class.Expression])⟷(¬([B@Class.Expression]≼[A@Class.Expression]))))`
- **Proof Term:** `PPedestalDef_prf ("def_card_less")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_card_less (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** With global choice, thm_card_less_order connects this order with cardinalities (def_cardinality): (|A| ≺ |B|) ⟷ (A ≺ B).
- **Standalone Certificate:** [proofs/def_card_less.html](../MKTD1A/definitions/def_card_less.html)

### 3.106 `axm_size_limitation_elim` — Limitation of size: a set is smaller than V (Axiom)

- **Identifier:** `axm_size_limitation_elim` (entry `3.106`, kind: `Axiom`, status: `Postulated (Pedestal Axiom)`)
- **Formula (Unicode):** `(∀(X∈V)(|X|≺|V|))`
- **Schema of Types (Unicode):** `(∀(X∈V)(|[X@Class.Expression]|≺|V|))`
- **Proof Term:** `PSizeLimElimAx_prf  (1 pedestal proof node)`
- **Axioms Used:** `axm_size_limitation_elim (this entry)`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Here |V| = ON (thm_ordinals_cardinal).
- **Standalone Certificate:** [proofs/axm_size_limitation_elim.html](../MKTD1A/axioms/axm_size_limitation_elim.html)

### 3.107 `axm_size_limitation_intro` — Limitation of size: a class smaller than V is a set (Axiom)

- **Identifier:** `axm_size_limitation_intro` (entry `3.107`, kind: `Axiom`, status: `Postulated (Pedestal Axiom)`)
- **Formula (Unicode):** `(∀(X:Class)((|X|≺|V|)⟶(X∈V)))`
- **Schema of Types (Unicode):** `(∀([X@Variable]:[Class@Type])((|[X@Class.Expression]|≺|V|)⟶([X@Class.Expression]∈V)))`
- **Proof Term:** `PSizeLimIntroAx_prf  (1 pedestal proof node)`
- **Axioms Used:** `axm_size_limitation_intro (this entry)`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Here |V| = ON (thm_ordinals_cardinal).
- **Standalone Certificate:** [proofs/axm_size_limitation_intro.html](../MKTD1A/axioms/axm_size_limitation_intro.html)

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

### 3.109 `def_hereditary_class` — “Is hereditary” predicate (Definition)

- **Identifier:** `def_hereditary_class` (entry `3.109`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(A:Class)(isHereditary(A)⟷(∀(B∈A)(∀(X:Class)((X⊆B)⟶(X∈A))))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])(isHereditary([A@Class.Expression])⟷(∀(B∈[A@Class.Expression])(∀([X@Variable]:[Class@Type])(([X@Class.Expression]⊆[B@Class.Expression])⟶([X@Class.Expression]∈[A@Class.Expression]))))))`
- **Proof Term:** `PPedestalDef_prf ("def_hereditary_class")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_hereditary_class (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_hereditary_class.html](../MKTD1A/definitions/def_hereditary_class.html)

### 3.110 `def_powerful_class` — “Is powerful” predicate (Definition)

- **Identifier:** `def_powerful_class` (entry `3.110`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(U:Class)(isPowerful(U)⟷(∀(B∈U)(𝒫(B)∈U))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(isPowerful([U@Class.Expression])⟷(∀(B∈[U@Class.Expression])(𝒫([B@Class.Expression])∈[U@Class.Expression]))))`
- **Proof Term:** `PPedestalDef_prf ("def_powerful_class")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_powerful_class (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_powerful_class.html](../MKTD1A/definitions/def_powerful_class.html)

### 3.111 `def_pairful_class` — “Is pairful” predicate (Definition)

- **Identifier:** `def_pairful_class` (entry `3.111`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(U:Class)(isPairful(U)⟷(∀(A:Class)∀(B:Class)(((A∈U)∧(B∈U))⟶({A,B}∈U)))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(isPairful([U@Class.Expression])⟷(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((([A@Class.Expression]∈[U@Class.Expression])∧([B@Class.Expression]∈[U@Class.Expression]))⟶({[A@Class.Expression],[B@Class.Expression]}∈[U@Class.Expression])))))`
- **Proof Term:** `PPedestalDef_prf ("def_pairful_class")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_pairful_class (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_pairful_class.html](../MKTD1A/definitions/def_pairful_class.html)

### 3.112 `def_tight_class` — “Is tight” predicate (Definition)

- **Identifier:** `def_tight_class` (entry `3.112`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(U:Class)(isTight(U)⟷(∀(B:Class)((B⊆U)⟶((B≺U)⟷(B∈U))))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(isTight([U@Class.Expression])⟷(∀([B@Variable]:[Class@Type])(([B@Class.Expression]⊆[U@Class.Expression])⟶(([B@Class.Expression]≺[U@Class.Expression])⟷([B@Class.Expression]∈[U@Class.Expression]))))))`
- **Proof Term:** `PPedestalDef_prf ("def_tight_class")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_tight_class (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_tight_class.html](../MKTD1A/definitions/def_tight_class.html)

### 3.131 `def_class_preuniverse` — Class-preuniverse closure conditions (Definition)

- **Identifier:** `def_class_preuniverse` (entry `3.131`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(U:Class)((U class-preuniverse)⟷(((isTransClass(U)∧isHereditary(U))∧(isPowerful(U)∧isTight(U)))∧isPairful(U))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-preuniverse)⟷(((isTransClass([U@Class.Expression])∧isHereditary([U@Class.Expression]))∧(isPowerful([U@Class.Expression])∧isTight([U@Class.Expression])))∧isPairful([U@Class.Expression]))))`
- **Proof Term:** `PPedestalDef_prf ("def_class_preuniverse")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_class_preuniverse (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_class_preuniverse.html](../MKTD1A/definitions/def_class_preuniverse.html)

### 3.132 `def_class_universe` — “Is a class-universe” predicate (Definition)

- **Identifier:** `def_class_universe` (entry `3.132`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(U:Class)((U class-universe)⟷((ω∈U)∧(U class-preuniverse))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] class-universe)⟷((ω∈[U@Class.Expression])∧([U@Class.Expression] class-preuniverse))))`
- **Proof Term:** `PPedestalDef_prf ("def_class_universe")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_class_universe (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_class_universe.html](../MKTD1A/definitions/def_class_universe.html)

### 3.133 `thm_omega_not_class_preuniverse` — Omega fails pair closure (Theorem)

- **Identifier:** `thm_omega_not_class_preuniverse` (entry `3.133`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(¬(ω class-preuniverse))`
- **Schema of Types (Unicode):** `(¬(ω class-preuniverse))`
- **Proof Term:** `PNegR_prf (...)  (3801 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_prop_iff_backward, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_iff_forward, axm_equal_elements, axm_prop_ex_falso, axm_omega_is_set, axm_heredity, axm_prop_neg_elim`
- **Definitions Used:** `def_is_set, def_unordered_pair, def_class_eq, def_subclass, def_binary_union, def_successor, def_inductive_class, def_omega, def_singleton, def_transitive_class, def_ordinal_class, def_empty_set, def_singleton_set, def_pairful_class, def_class_preuniverse`
- **Pedestal Prf Nodes:** `3801 (expanded: 144368)`
- **Standalone Certificate:** [proofs/thm_omega_not_class_preuniverse.html](../MKTD1A/theorems/thm_omega_not_class_preuniverse.html)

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

### 3.141 `def_universe` — Universe predicate (Definition)

- **Identifier:** `def_universe` (entry `3.141`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(U:Class)((U universe)⟷((U class-universe)∧(U set))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] universe)⟷(([U@Class.Expression] class-universe)∧([U@Class.Expression] set))))`
- **Proof Term:** `PPedestalDef_prf ("def_universe")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_universe (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** A universe is a class-universe that is a set.
- **Standalone Certificate:** [proofs/def_universe.html](../MKTD1A/definitions/def_universe.html)

### 3.142 `axm_tarski_universes` — “Tarski's axiom” (Axiom)

- **Identifier:** `axm_tarski_universes` (entry `3.142`, kind: `Axiom`, status: `Postulated (Pedestal Axiom)`)
- **Formula (Unicode):** `(∀(x:Class)((x set)⟶∃(u:Class)((u universe)∧(x∈u))))`
- **Schema of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶∃([u@Variable]:[Class@Type])(([u@Class.Expression] universe)∧([x@Class.Expression]∈[u@Class.Expression]))))`
- **Proof Term:** `PTarskiAx_prf  (1 pedestal proof node)`
- **Axioms Used:** `axm_tarski_universes (this entry)`
- **Definitions Used:** `(none)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/axm_tarski_universes.html](../MKTD1A/axioms/axm_tarski_universes.html)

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

### 3.151 `def_limit_ordinal` — Successor-closed ordinal class (Definition)

- **Identifier:** `def_limit_ordinal` (entry `3.151`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(A:Class)(isLimitOrd(A)⟷(isOrdClass(A)∧∀(B∈A)(Succ(B)∈A))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])(isLimitOrd([A@Class.Expression])⟷(isOrdClass([A@Class.Expression])∧∀(B∈[A@Class.Expression])(Succ([B@Class.Expression])∈[A@Class.Expression]))))`
- **Proof Term:** `PPedestalDef_prf ("def_limit_ordinal")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_limit_ordinal (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_limit_ordinal.html](../MKTD1A/definitions/def_limit_ordinal.html)

### 3.152 `def_nonempty_limit_ordinal_class` — Nonempty successor-closed ordinal class (Definition)

- **Identifier:** `def_nonempty_limit_ordinal_class` (entry `3.152`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(A:Class)(isNonemptyLimitOrd(A)⟷(isLimitOrd(A)∧¬(A=∅))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Class@Type])(isNonemptyLimitOrd([A@Class.Expression])⟷(isLimitOrd([A@Class.Expression])∧¬([A@Class.Expression]=∅))))`
- **Proof Term:** `PPedestalDef_prf ("def_nonempty_limit_ordinal_class")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_nonempty_limit_ordinal_class (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_nonempty_limit_ordinal_class.html](../MKTD1A/definitions/def_nonempty_limit_ordinal_class.html)

### 3.153 `thm_empty_limit_ordinal` — The empty ordinal is a limit ordinal (Theorem)

- **Identifier:** `thm_empty_limit_ordinal` (entry `3.153`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `isLimitOrd(∅)`
- **Schema of Types (Unicode):** `isLimitOrd(∅)`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (488 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_backward, axm_prop_iff_forward, axm_prop_conj_right, axm_prop_conj_left, axm_prop_iff_intro, axm_equal_elements, axm_comprehension_intro, axm_comprehension_elim, axm_prop_ex_falso, axm_prop_neg_elim`
- **Definitions Used:** `def_successor, def_subclass, def_class_eq, def_limit_ordinal, def_empty_set, def_is_set, def_transitive_class, def_ordinal_class`
- **Pedestal Prf Nodes:** `488 (expanded: 3045)`
- **Standalone Certificate:** [proofs/thm_empty_limit_ordinal.html](../MKTD1A/theorems/thm_empty_limit_ordinal.html)

### 3.154 `def_indexed_union_closed` — Indexed-union closure predicate (Definition)

- **Identifier:** `def_indexed_union_closed` (entry `3.154`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(U:Class)(isIndexedUnionClosed(U)⟷(∀(D:Class)∀(F:Class)(((D∈U)∧((F class-function)∧((D⊆Dom(F))∧(F[D]⊆U))))⟶(⋃F[D]∈U)))))`
- **Schema of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(isIndexedUnionClosed([U@Class.Expression])⟷(∀([D@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])((([D@Class.Expression]∈[U@Class.Expression])∧(([F@Class.Expression] class-function)∧(([D@Class.Expression]⊆Dom([F@Class.Expression]))∧([F@Class.Expression][[D@Class.Expression]]⊆[U@Class.Expression]))))⟶(⋃[F@Class.Expression][[D@Class.Expression]]∈[U@Class.Expression])))))`
- **Proof Term:** `PPedestalDef_prf ("def_indexed_union_closed")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_indexed_union_closed (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** The index class D is an element of U, hence a set.
- **Standalone Certificate:** [proofs/def_indexed_union_closed.html](../MKTD1A/definitions/def_indexed_union_closed.html)

### 3.155 `def_identity_class_function` — The identity graph on all sets (Definition)

- **Identifier:** `def_identity_class_function` (entry `3.155`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(IdentityClassFunction={p|∃(x∈V)(p=(x,x))})`
- **Schema of Types (Unicode):** `(IdentityClassFunction={[p@Class.Expression]|∃(x∈V)([p@Class.Expression]=([x@Class.Expression],[x@Class.Expression]))})`
- **Proof Term:** `PPedestalDef_prf ("def_identity_class_function")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_identity_class_function (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Standalone Certificate:** [proofs/def_identity_class_function.html](../MKTD1A/definitions/def_identity_class_function.html)

### 3.156 `thm_identity_class_function` — The identity is a class function with domain V fixing every set (Theorem)

- **Identifier:** `thm_identity_class_function` (entry `3.156`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((IdentityClassFunction class-function)∧(Dom(IdentityClassFunction)=V)∧∀(a∈V)(IdentityClassFunction(a)=a))`
- **Schema of Types (Unicode):** `((IdentityClassFunction class-function)∧(Dom(IdentityClassFunction)=V)∧∀(a∈V)(IdentityClassFunction([a@Class.Expression])=[a@Class.Expression]))`
- **Proof Term:** `PAlias_prf ("bwd") (...)  (19200 pedestal proof nodes)`
- **Axioms Used:** `axm_prop_iff_forward, axm_prop_iff_backward, axm_prop_conj_right, axm_prop_conj_left, axm_comprehension_intro, axm_comprehension_elim, axm_prop_iff_intro, axm_prop_excluded_middle, axm_prop_neg_elim, axm_prop_ex_falso, axm_prop_disj_elim, axm_equal_elements, axm_heredity, axm_pair_set, axm_exponent, axm_tarski_universes, axm_omega_is_set, axm_prop_verum, axm_regularity`
- **Definitions Used:** `def_class_function, def_family, def_has_concentrated_values, def_identity_class_function, def_class_eq, def_big_domain, def_is_set, def_subclass, def_value_at_arg, def_dunaev_ordered_pair, def_mark, def_tagged_element, def_singleton_set, def_unordered_pair, def_binary_union, def_unary_union, def_exists_unique, def_at_most_one, def_flat_values, def_is_proper_class, def_pure_graph, def_is_set_valued, def_single_valued, def_set2, def_successor, def_set1, def_set0, def_empty_set, def_power_class, def_inductive_class, def_omega, def_transitive_class, def_class_preuniverse, def_class_universe, def_universe, def_universal_class, def_pairful_class, def_first_projection, def_tagged_projection, def_singleton, def_second_projection`
- **Pedestal Prf Nodes:** `19200 (expanded: 57784461)`
- **Standalone Certificate:** [proofs/thm_identity_class_function.html](../MKTD1A/theorems/thm_identity_class_function.html)

### 3.158 `def_von_neumann_stage_laws` — Von Neumann cumulative hierarchy recursion laws (Definition)

- **Identifier:** `def_von_neumann_stage_laws` (entry `3.158`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(V:Class)(isVStageSequence(V)⟷(∀(A:Class)(isOrdClass(A)⟶(V(A)=⋃{y|∃(b∈A)(y=𝒫(V(b)))})))))`
- **Schema of Types (Unicode):** `(∀([V@Variable]:[Class@Type])(isVStageSequence([V@Class.Expression])⟷(∀([A@Variable]:[Class@Type])(isOrdClass([A@Class.Expression])⟶([V@Class.Expression]([A@Class.Expression])=⋃{[y@Class.Expression]|∃(b∈[A@Class.Expression])([y@Class.Expression]=𝒫([V@Class.Expression]([b@Class.Expression])))})))))`
- **Proof Term:** `PPedestalDef_prf ("def_von_neumann_stage_laws")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_von_neumann_stage_laws (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** isVStageSequence(V) states the single recursion law V(A) = ⋃{P(V(B)) | B ∈ A} for every ordinal A. The equations at zero, at a successor and at a limit are the theorems thm_von_neumann_stage_zero, thm_von_neumann_stage_successor and thm_von_neumann_stage_limit. Here and in def_von_neumann_stage_graph, def_set_rank_laws, thm_von_neumann_stage_sub_universe, thm_universe_sub_von_neumann_stage, thm_von_neumann_hierarchy_by_transfinite_recursion the bound class variable V is a candidate stage operator, applied as V(A); it is not the universal class V of def_universal_class.
- **Standalone Certificate:** [proofs/def_von_neumann_stage_laws.html](../MKTD1A/definitions/def_von_neumann_stage_laws.html)

### 3.159 `def_von_neumann_stage_graph` — Canonical von Neumann cumulative hierarchy graph (Definition)

- **Identifier:** `def_von_neumann_stage_graph` (entry `3.159`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(VStageGraph={z|∀(V:Class)(((V class-function)∧isVStageSequence(V))⟶(z∈V))})`
- **Schema of Types (Unicode):** `(VStageGraph={[z@Class.Expression]|∀([V@Variable]:[Class@Type])((([V@Class.Expression] class-function)∧isVStageSequence([V@Class.Expression]))⟶([z@Class.Expression]∈[V@Class.Expression]))})`
- **Proof Term:** `PPedestalDef_prf ("def_von_neumann_stage_graph")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_von_neumann_stage_graph (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** VStageGraph is the intersection of all class functions V with isVStageSequence(V). For A in the domain, the class-function hypothesis (def_class_function) makes V(A) a set and ensures a unique y with (A, y) ∈ V (def_is_set_valued-def_has_concentrated_values). Evaluate V(A) by def_value_at_arg. thm_von_neumann_stage_sub_universe-thm_universe_eq_von_neumann_stage_inter_on assume isVStageSequence(VStageGraph) as a hypothesis, and thm_von_neumann_stage_graph_laws states it without one; def_domain_restriction-thm_von_neumann_hierarchy_by_transfinite_recursion construct the hierarchy by transfinite recursion.
- **Standalone Certificate:** [proofs/def_von_neumann_stage_graph.html](../MKTD1A/definitions/def_von_neumann_stage_graph.html)

### 3.160 `def_set_rank_laws` — Mirimanoff-von Neumann set rank recursion laws (Definition)

- **Identifier:** `def_set_rank_laws` (entry `3.160`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(R:Class)∀(V:Class)(SetRankLaws(R,V)⟷((∀(x:Class)((x set)⟶isOrdClass(R(x))))∧((∀(x:Class)((x set)⟶(R(x)=⋃{z|∃(y∈x)(z=Succ(R(y)))})))∧∀(x:Class)((x set)⟶(x∈V(Succ(R(x)))))))))`
- **Schema of Types (Unicode):** `(∀([R@Variable]:[Class@Type])∀([V@Variable]:[Class@Type])(SetRankLaws([R@Class.Expression],[V@Class.Expression])⟷((∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶isOrdClass([R@Class.Expression]([x@Class.Expression]))))∧((∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶([R@Class.Expression]([x@Class.Expression])=⋃{[z@Class.Expression]|∃(y∈[x@Class.Expression])([z@Class.Expression]=Succ([R@Class.Expression]([y@Class.Expression])))})))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)⟶([x@Class.Expression]∈[V@Class.Expression](Succ([R@Class.Expression]([x@Class.Expression])))))))))`
- **Proof Term:** `PPedestalDef_prf ("def_set_rank_laws")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_set_rank_laws (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Conservative definition (def_set_rank_laws, PPedestalDef_prf): SetRankLaws(R, V) characterizes the set rank operator valOf(R, x) and its cumulative-stage bounding law x in valOf(V, valOf(R, x) u {valOf(R, x)}) for every set x.
- **Standalone Certificate:** [proofs/def_set_rank_laws.html](../MKTD1A/definitions/def_set_rank_laws.html)

### 3.161 `def_set_rank_graph` — Canonical Mirimanoff-von Neumann set rank graph (Definition)

- **Identifier:** `def_set_rank_graph` (entry `3.161`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(SetRankGraph={z|∀(R:Class)(((R class-function)∧SetRankLaws(R,VStageGraph))⟶(z∈R))})`
- **Schema of Types (Unicode):** `(SetRankGraph={[z@Class.Expression]|∀([R@Variable]:[Class@Type])((([R@Class.Expression] class-function)∧SetRankLaws([R@Class.Expression],VStageGraph))⟶([z@Class.Expression]∈[R@Class.Expression]))})`
- **Proof Term:** `PPedestalDef_prf ("def_set_rank_graph")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_set_rank_graph (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** SetRankGraph is the intersection of all class functions R with SetRankLaws(R, VStageGraph). For x in its domain, the class-function hypothesis makes R(x) a set and ensures a unique y with (x, y) ∈ R. thm_universe_sub_von_neumann_stage and thm_universe_eq_von_neumann_stage_inter_on assume SetRankLaws(R, V) as a hypothesis.
- **Standalone Certificate:** [proofs/def_set_rank_graph.html](../MKTD1A/definitions/def_set_rank_graph.html)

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

### 3.172 `def_domain_restriction` — Restriction of a class relation or function to a domain class (Definition)

- **Identifier:** `def_domain_restriction` (entry `3.172`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)∀(A:Class)(Restrict(F,A)={z|(z∈F)∧(pr1(z)∈A)}))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(Restrict([F@Class.Expression],[A@Class.Expression])={[z@Class.Expression]|([z@Class.Expression]∈[F@Class.Expression])∧(pr1([z@Class.Expression])∈[A@Class.Expression])}))`
- **Proof Term:** `PPedestalDef_prf ("def_domain_restriction")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_domain_restriction (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Conservative definition (def_domain_restriction, PPedestalDef_prf): Restrict(F, A) = { z : Class | (z in F) /\ (pr1(z) in A) } restricts a class relation or function F to arguments whose first Dunaev projection belongs to A.
- **Standalone Certificate:** [proofs/def_domain_restriction.html](../MKTD1A/definitions/def_domain_restriction.html)

### 3.173 `def_recursion_law` — Recursion law of a class function on a class of ordinals (Definition)

- **Identifier:** `def_recursion_law` (entry `3.173`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)∀(G:Class)∀(A:Class)(RecursionLaw(F,G,A)⟷(∀(B:Class)∀(X:Class)(((B∈A)∧(X=Restrict(F,B)))⟶(F(B)=G(X))))))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([G@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(RecursionLaw([F@Class.Expression],[G@Class.Expression],[A@Class.Expression])⟷(∀([B@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])((([B@Class.Expression]∈[A@Class.Expression])∧([X@Class.Expression]=Restrict([F@Class.Expression],[B@Class.Expression])))⟶([F@Class.Expression]([B@Class.Expression])=[G@Class.Expression]([X@Class.Expression]))))))`
- **Proof Term:** `PPedestalDef_prf ("def_recursion_law")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_recursion_law (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Conservative definition (def_recursion_law, PPedestalDef_prf): RecursionLaw(F, G, A) holds iff F(B) = G(X) for every B in A and X = Restrict(F, B), that is, F is computed by G from its values below B. Used in thm_transfinite_recursion_uniqueness and thm_recursion_graph_unique instead of writing the law out.
- **Standalone Certificate:** [proofs/def_recursion_law.html](../MKTD1A/definitions/def_recursion_law.html)

### 3.174 `def_transfinite_approximation` — Transfinite recursion approximation predicate on ordinal domains (Definition)

- **Identifier:** `def_transfinite_approximation` (entry `3.174`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)(TransfiniteApprox(G,g)⟷((g function)∧((Dom(g)∈ON)∧RecursionLaw(g,G,Dom(g))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])(TransfiniteApprox([G@Class.Expression],[g@Class.Expression])⟷(([g@Class.Expression] function)∧((Dom([g@Class.Expression])∈ON)∧RecursionLaw([g@Class.Expression],[G@Class.Expression],Dom([g@Class.Expression]))))))`
- **Proof Term:** `PPedestalDef_prf ("def_transfinite_approximation")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_transfinite_approximation (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Conservative definition (def_transfinite_approximation, PPedestalDef_prf): TransfiniteApprox(G, g) holds iff g is a set-sized function whose domain Dom(g) belongs to ON and for all B in Dom(g) and X = Restrict(g, B), valOf(g, B) = valOf(G, X).
- **Standalone Certificate:** [proofs/def_transfinite_approximation.html](../MKTD1A/definitions/def_transfinite_approximation.html)

### 3.175 `def_approximation_on` — Recursion approximation with a given domain (Definition)

- **Identifier:** `def_approximation_on` (entry `3.175`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(G:Class)∀(f:Class)∀(A:Class)(ApproxOn(G,f,A)⟷(TransfiniteApprox(G,f)∧(Dom(f)=A))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(ApproxOn([G@Class.Expression],[f@Class.Expression],[A@Class.Expression])⟷(TransfiniteApprox([G@Class.Expression],[f@Class.Expression])∧(Dom([f@Class.Expression])=[A@Class.Expression]))))`
- **Proof Term:** `PPedestalDef_prf ("def_approximation_on")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_approximation_on (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Conservative definition (def_approximation_on, PPedestalDef_prf): ApproxOn(G, f, A) holds iff TransfiniteApprox(G, f) and Dom(f) = A, that is, f is a G-approximation with domain A. Used in thm_limit_recursion_approximation, thm_ordinal_recursion_approximation and the gluing lemma instead of writing the conjunction out.
- **Standalone Certificate:** [proofs/def_approximation_on.html](../MKTD1A/definitions/def_approximation_on.html)

### 3.176 `def_recursion_solution` — Global ordinal recursion solution on ON (Definition)

- **Identifier:** `def_recursion_solution` (entry `3.176`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(G:Class)∀(F:Class)(RecSolution(G,F)⟷(((F class-function)∧(Dom(F)=ON))∧RecursionLaw(F,G,ON))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])(RecSolution([G@Class.Expression],[F@Class.Expression])⟷((([F@Class.Expression] class-function)∧(Dom([F@Class.Expression])=ON))∧RecursionLaw([F@Class.Expression],[G@Class.Expression],ON))))`
- **Proof Term:** `PPedestalDef_prf ("def_recursion_solution")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_recursion_solution (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Conservative definition (def_recursion_solution, PPedestalDef_prf): RecSolution(G, F) holds iff F is a class-function with Dom(F) = ON satisfying RecursionLaw(F, G, ON). Used with at-most-one in thm_recursion_graph_unique and with exists-unique in thm_transfinite_recursion.
- **Standalone Certificate:** [proofs/def_recursion_solution.html](../MKTD1A/definitions/def_recursion_solution.html)

### 3.177 `def_graph_agreement` — Graph membership equivalence under value agreement (Definition)

- **Identifier:** `def_graph_agreement` (entry `3.177`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(G:Class)∀(H:Class)(GraphAgree(G,H)⟷(∀(z:Class)((G(pr1(z))=H(pr1(z)))⟶((z∈G)⟷(z∈H))))))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])(GraphAgree([G@Class.Expression],[H@Class.Expression])⟷(∀([z@Variable]:[Class@Type])(([G@Class.Expression](pr1([z@Class.Expression]))=[H@Class.Expression](pr1([z@Class.Expression])))⟶(([z@Class.Expression]∈[G@Class.Expression])⟷([z@Class.Expression]∈[H@Class.Expression]))))))`
- **Proof Term:** `PPedestalDef_prf ("def_graph_agreement")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_graph_agreement (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Conservative definition (def_graph_agreement, PPedestalDef_prf): GraphAgree(G, H) holds iff G(pr1(z)) = H(pr1(z)) implies (z in G <-> z in H) for every z. Used in thm_class_function_agreement, thm_transfinite_approx_coherence and thm_transfinite_recursion_uniqueness.
- **Standalone Certificate:** [proofs/def_graph_agreement.html](../MKTD1A/definitions/def_graph_agreement.html)

### 3.178 `def_transfinite_recursion_graph` — Canonical transfinite recursion class-function graph on ON (Definition)

- **Identifier:** `def_transfinite_recursion_graph` (entry `3.178`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(G:Class)(TransfiniteRec(G)=⋃{g|TransfiniteApprox(G,g)}))`
- **Schema of Types (Unicode):** `(∀([G@Variable]:[Class@Type])(TransfiniteRec([G@Class.Expression])=⋃{[g@Class.Expression]|TransfiniteApprox([G@Class.Expression],[g@Class.Expression])}))`
- **Proof Term:** `PPedestalDef_prf ("def_transfinite_recursion_graph")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_transfinite_recursion_graph (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** Conservative definition (def_transfinite_recursion_graph, PPedestalDef_prf): TransfiniteRec(G) = U { g : Class | TransfiniteApprox(G, g) } is the union of the class A(G) of all set-sized transfinite approximations for generator G.
- **Standalone Certificate:** [proofs/def_transfinite_recursion_graph.html](../MKTD1A/definitions/def_transfinite_recursion_graph.html)

### 3.179 `def_von_neumann_step_generator` — Von Neumann cumulative hierarchy transfinite step generator (Definition)

- **Identifier:** `def_von_neumann_step_generator` (entry `3.179`, kind: `Definition`, status: `Definitional (Pedestal AST)`)
- **Formula (Unicode):** `(∀(F:Class)(VonNeumannStepG(F)=⋃{y|∃(b∈Dom(F))(y=𝒫(F(b)))}))`
- **Schema of Types (Unicode):** `(∀([F@Variable]:[Class@Type])(VonNeumannStepG([F@Class.Expression])=⋃{[y@Class.Expression]|∃(b∈Dom([F@Class.Expression]))([y@Class.Expression]=𝒫([F@Class.Expression]([b@Class.Expression])))}))`
- **Proof Term:** `PPedestalDef_prf ("def_von_neumann_step_generator")  (1 pedestal proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `def_von_neumann_step_generator (this entry)`
- **Pedestal Prf Nodes:** `1`
- **Pedestal Note:** The union of the power classes of the values of F. Applied to an approximation of the hierarchy it gives the next stage (thm_von_neumann_hierarchy_by_transfinite_recursion).
- **Standalone Certificate:** [proofs/def_von_neumann_step_generator.html](../MKTD1A/definitions/def_von_neumann_step_generator.html)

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

