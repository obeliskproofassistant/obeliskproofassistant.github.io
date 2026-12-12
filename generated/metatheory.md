<!-- AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND.
     Source files: set_theory_prover/program/newchecker.ML,
                   set_theory_prover/program/types/typetheory.ML,
                   set_theory_prover/program/types/foundations.ML,
                   set_theory_prover/program/types/entries.ML
     Generator:    set_theory_prover/program/site/MKTD1_html_generator.ML
     Regenerate:   cd /botworkspace/set_theory_prover/program && poly -q --use export_MKTD1.ML
-->

# Obelisk Proof Assistant — Metatheory, Explicit Substitution & Incompleteness

Directly generated from `newchecker.ML` via `types/order_metatheory.txt`.

- **Machine-Readable JSON Database:** [theory_db.json](theory_db.json)
- **MKTD3-system Formulas-as-Types Markdown:** [MKTD3_library.md](MKTD3_library.md)
- **MKTD3-system JSON Database:** [MKTD3_library.json](MKTD3_library.json)
- **Plain-Text Specification:** [MKTD1_entries.txt](MKTD1_entries.txt)

## 2. Predicate Logic (2.01-2.08) (2.01-2.08)

Quantifier instantiation, uniqueness quantifiers, variable-binding abstraction rules, and non-empty discourse domain over Classes in MKTD1-theory.

### 2.07 `def_at_most_one_binder` — Quantifier “unique” (Definition Schema)

- **Identifier:** `def_at_most_one_binder` (entry `2.07`, kind: `Definition Schema`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)∀(v:Variable)∀(w:Variable)(((¬Fm.IFV(v,‹⦃w⦄=⦃w⦄›))∧((¬Fm.IFV(v,𝛗))∧¬Fm.IFV(w,𝛗)))⟶((!(z:Class)⟦𝛗⟧)⟷(∀(⦃v⦄:Class)∀(⦃w⦄:Class)((⟦𝛗⟧⦇⦃v⦄/z⦈∧⟦𝛗⟧⦇⦃w⦄/z⦈)⟶(⦃v⦄=⦃w⦄))))))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])∀([v@Variable]:[Variable@Type])∀([w@Variable]:[Variable@Type])(((¬Fm.IFV([v@Variable.Expression],‹[⦃[w@Variable.Expression]⦄@Class.Expression]=[⦃[w@Variable.Expression]⦄@Class.Expression]›))∧((¬Fm.IFV([v@Variable.Expression],[𝛗@Fm.Expression]))∧¬Fm.IFV([w@Variable.Expression],[𝛗@Fm.Expression])))⟶((!([z@Variable]:[Class@Type])⟦[𝛗@Fm.Expression]⟧)⟷(∀([⦃[v@Variable.Expression]⦄@Variable]:[Class@Type])∀([⦃[w@Variable.Expression]⦄@Variable]:[Class@Type])((⟦[𝛗@Fm.Expression]⟧⦇[⦃[v@Variable.Expression]⦄@Class.Expression]/z⦈∧⟦[𝛗@Fm.Expression]⟧⦇[⦃[w@Variable.Expression]⦄@Class.Expression]/z⦈)⟶([⦃[v@Variable.Expression]⦄@Class.Expression]=[⦃[w@Variable.Expression]⦄@Class.Expression]))))))`
- **Proof Term:** `PKernelDef_prf ("def_at_most_one_binder")  (1 kernel proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: def_at_most_one_binder (this entry)`
- **Kernel Prf Nodes:** `1`
- **Kernel Note:** Reflective schema (an unchecked postulate) for the at-most-one binder (!(z:Class)φ). The names v, w are metavariables with the side conditions that they are different names (¬Fm.IFV(v, ‹w = w›)) and that neither occurs free in φ (¬Fm.IFV(v, φ), ¬Fm.IFV(w, φ)); the explicit substitution φ⦇v/z⦈ avoids capture, so no FFI condition is needed.
- **Standalone Certificate:** [proofs/def_at_most_one_binder.html](../MKTD1/definitions/def_at_most_one_binder.html)

### 2.08 `def_exists_unique_binder` — Quantifier “exists and unique” (Definition Schema)

- **Identifier:** `def_exists_unique_binder` (entry `2.08`, kind: `Definition Schema`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)(𝒯,[]⊢‹(∃!(x:Class)⟦𝛗⟧)⟷((∃(x:Class)⟦𝛗⟧)∧!(x:Class)⟦𝛗⟧)›))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])(𝒯,[]⊢‹(∃!([x@Variable]:[Class@Type])⟦[𝛗@Fm.Expression]⟧)⟷((∃([x@Variable]:[Class@Type])⟦[𝛗@Fm.Expression]⟧)∧!([x@Variable]:[Class@Type])⟦[𝛗@Fm.Expression]⟧)›))`
- **Proof Term:** `PKernelDef_prf ("def_exists_unique_binder")  (1 kernel proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: def_exists_unique_binder (this entry)`
- **Kernel Prf Nodes:** `1`
- **Kernel Note:** Kernel-verified exists-unique binder definition (thm_4_05_exists_unique_binder : Thm, checked by Thm.checkPipeline and Thm.slow_check).
- **Standalone Certificate:** [proofs/def_exists_unique_binder.html](../MKTD1/definitions/def_exists_unique_binder.html)

## 3. Set/Class-Theoretic Foundations (3.01-3.202) (3.01-3.202)

Impredicative Morse-Kelley (MKTD1-theory) class comprehension, sethood, ordinals, Dunaev pairs, cardinals, universes, and reflection.

### 3.98 `rul_soundness_of_full_theory` — Soundness of the theory ℱ (Inference Rule)

- **Identifier:** `rul_soundness_of_full_theory` (entry `3.98`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((ℱ,[]⊢𝛂) ─── ⟦𝛂⟧)`
- **Schema of Types (Unicode):** `((ℱ,[]⊢[𝛂@Fm.Expression]) ─── ⟦[𝛂@Fm.Expression]⟧)`
- **Proof Term:** `inference rule; kernel proof node: PCredo_prf (...)`
- **Kernel Note:** ⟦φ⟧ means that φ is true in the fixed intended model M. rul_soundness_of_full_theory-stm_negation_completeness_of_full_theory and axm_meta_conecessitation are reflective formulas (they mention derivability), so they never occur inside a class comprehension or a definition, which take only object-level formulas (Fm₀). For this reason the diagonal lemma cannot produce a liar sentence or a Löb fixed point ψ ⟷ ((ℱ, [] ⊢ ψ) ⟶ φ).
- **Standalone Certificate:** [proofs/rul_soundness_of_full_theory.html](../MKTD1/rules/rul_soundness_of_full_theory.html)

### 3.99 `stm_semantic_completeness_of_full_theory` — Semantic Completeness of the theory ℱ (Statement)

- **Identifier:** `stm_semantic_completeness_of_full_theory` (entry `3.99`, kind: `Statement`, status: `Metatheorem (Holds by the Definition of F, Not a Kernel Rule)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)(eval(𝛗)⟶(ℱ,[]⊢𝛗)))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])(eval([𝛗@Fm.Expression])⟶(ℱ,[]⊢[𝛗@Fm.Expression])))`
- **Proof Term:** `(no proof term: a metatheorem that holds by the definition of F, not a kernel rule)`
- **Kernel Note:** It holds because ℱ is defined as the theory of the intended model (FACTBOOK section 2); it is a statement about ℱ, not a rule of the kernel. Negation-completeness (stm_negation_completeness_of_full_theory) mentions only ⊢ and ¬; together with soundness (rul_soundness_of_full_theory) and bivalence (⟦φ⟧ ∨ ⟦¬φ⟧) the two are equivalent.
- **Standalone Certificate:** [proofs/stm_semantic_completeness_of_full_theory.html](../MKTD1/statements/stm_semantic_completeness_of_full_theory.html)

### 3.100 `stm_negation_completeness_of_full_theory` — Negation-Completeness of the theory ℱ (Statement)

- **Identifier:** `stm_negation_completeness_of_full_theory` (entry `3.100`, kind: `Statement`, status: `Metatheorem (Holds by the Definition of F, Not a Kernel Rule)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)((¬(ℱ,[]⊢‹¬⟦𝛗⟧›))⟶(ℱ,[]⊢𝛗)))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])((¬(ℱ,[]⊢‹¬⟦[𝛗@Fm.Expression]⟧›))⟶(ℱ,[]⊢[𝛗@Fm.Expression])))`
- **Proof Term:** `(no proof term: a metatheorem that holds by the definition of F, not a kernel rule)`
- **Kernel Note:** ℱ decides every sentence: classically this is (ℱ, [] ⊢ φ) ∨ (ℱ, [] ⊢ ¬φ). It mentions only ⊢ and ¬; stm_semantic_completeness_of_full_theory explains how it relates to semantic completeness.
- **Standalone Certificate:** [proofs/stm_negation_completeness_of_full_theory.html](../MKTD1/statements/stm_negation_completeness_of_full_theory.html)

### 3.101 `stm_base_subtheory_of_full` — If a formula is derivable in 𝒯, then it is derivable in ℱ (Statement)

- **Identifier:** `stm_base_subtheory_of_full` (entry `3.101`, kind: `Statement`, status: `Metatheorem (Holds by the Definition of F, Not a Kernel Rule)`)
- **Formula (Unicode):** `(∀(C:Ctx)∀(𝛗:Fm)((𝒯,C⊢𝛗)⟶(ℱ,C⊢𝛗)))`
- **Schema of Types (Unicode):** `(∀([C@Variable]:[Ctx@Type])∀([𝛗@Variable]:[Fm@Type])((𝒯,[C@Ctx.Expression]⊢[𝛗@Fm.Expression])⟶(ℱ,[C@Ctx.Expression]⊢[𝛗@Fm.Expression])))`
- **Proof Term:** `(no proof term: a metatheorem that holds by the definition of F, not a kernel rule)`
- **Kernel Note:** Theory extension monotonicity (𝒯 ⊆ ℱ): every theorem of the r.e. base theory 𝒯 is also a theorem of its non-r.e. theory of the intended model ℱ.
- **Standalone Certificate:** [proofs/stm_base_subtheory_of_full.html](../MKTD1/statements/stm_base_subtheory_of_full.html)

## 4. Metalogical Laws (4.01-4.06) (4.01-4.06)

Explicit substitution, context encoding, co-necessitation, and reflected comprehension.

### 4.01 `axm_meta_instantiation` — Instantiation (Axiom)

- **Identifier:** `axm_meta_instantiation` (entry `4.01`, kind: `Axiom`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(A:Type)∀(G:Ctx.Expression)∀(𝛗:Fm)∀(t:eval(A).Expression)∀(v:Variable)(𝒲,⟦G⟧⊢‹(∀(⦃v⦄:⟦A⟧)⟦𝛗⟧)⟶⟦𝛗⟧⦇⟦t⟧/⦃v⦄⦈›))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Type@Type])∀([G@Variable]:[Ctx.Expression@Type])∀([𝛗@Variable]:[Fm@Type])∀([t@Variable]:[eval([A@Type.Expression.Expression]).Expression@Type])∀([v@Variable]:[Variable@Type])(𝒲,⟦[G@Ctx.Expression.Expression]⟧⊢‹(∀([⦃[v@Variable.Expression]⦄@Variable]:[⟦[A@Type.Expression.Expression]⟧@Type])⟦[𝛗@Fm.Expression]⟧)⟶⟦[𝛗@Fm.Expression]⟧⦇⟦[t@Class.Expression.Expression]⟧/⦃[v@Variable.Expression]⦄⦈›))`
- **Proof Term:** `PKernelDef_prf ("axm_meta_instantiation")  (1 kernel proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: axm_meta_instantiation (this entry)`
- **Kernel Prf Nodes:** `1`
- **Side Condition:** `Fm.FFI((t:A.Expression),v,𝛗)`
- **Kernel Note:** Unchecked postulate (side condition: t is free for v in φ). One object-level instance is checked by the kernel (sequent_4_01_instantiation).
- **Standalone Certificate:** [proofs/axm_meta_instantiation.html](../MKTD1/axioms/axm_meta_instantiation.html)

### 4.02 `axm_meta_generalisation` — Generalisation (Axiom)

- **Identifier:** `axm_meta_generalisation` (entry `4.02`, kind: `Axiom`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(A:Type)∀(C:Ctx)∀(𝛗:Fm)∀(v:Variable)((¬Ctx.IFV(v,C))⟶((𝒲,C⊢𝛗)⟶(𝒲,C⊢‹∀(⦃v⦄:⟦A⟧)⟦𝛗⟧›))))`
- **Schema of Types (Unicode):** `(∀([A@Variable]:[Type@Type])∀([C@Variable]:[Ctx@Type])∀([𝛗@Variable]:[Fm@Type])∀([v@Variable]:[Variable@Type])((¬Ctx.IFV([v@Variable.Expression],[C@Ctx.Expression]))⟶((𝒲,[C@Ctx.Expression]⊢[𝛗@Fm.Expression])⟶(𝒲,[C@Ctx.Expression]⊢‹∀([⦃[v@Variable.Expression]⦄@Variable]:[⟦[A@Type.Expression.Expression]⟧@Type])⟦[𝛗@Fm.Expression]⟧›))))`
- **Proof Term:** `PKernelDef_prf ("axm_meta_generalisation")  (1 kernel proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: axm_meta_generalisation (this entry)`
- **Kernel Prf Nodes:** `1`
- **Kernel Note:** Unchecked postulate. v must not be free in C (¬Ctx.IFV(v, C)); the theory 𝒲 is assumed to have only closed axioms, so v is not free in 𝒲 either. One object-level instance is checked by the kernel (sequent_4_02_generalisation).
- **Standalone Certificate:** [proofs/axm_meta_generalisation.html](../MKTD1/axioms/axm_meta_generalisation.html)

### 4.03 `axm_meta_conecessitation` — CoNecessitation (Axiom)

- **Identifier:** `axm_meta_conecessitation` (entry `4.03`, kind: `Axiom`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(C:Ctx)∀(𝛗:Fm)((ℱ,[]⊢‹ℱ,C⊢𝛗›)⟶(ℱ,C⊢𝛗)))`
- **Schema of Types (Unicode):** `(∀([C@Variable]:[Ctx@Type])∀([𝛗@Variable]:[Fm@Type])((ℱ,[]⊢‹ℱ,[C@Ctx.Expression]⊢[𝛗@Fm.Expression]›)⟶(ℱ,[C@Ctx.Expression]⊢[𝛗@Fm.Expression])))`
- **Proof Term:** `PKernelDef_prf ("axm_meta_conecessitation")  (1 kernel proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: axm_meta_conecessitation (this entry)`
- **Kernel Prf Nodes:** `1`
- **Kernel Note:** As a rule (from ⊢ Pr(‹𝛗›) infer ⊢ 𝛗) it is admissible for every 1-consistent (Σ₁-sound) theory 𝒲. Only the internal axiom schema Pr_𝒯(‹𝛗›) ⟶ 𝛗 would make the r.e. base theory 𝒯 trivial, by Löb's theorem (thm_loeb). For ℱ it is soundness (rul_soundness_of_full_theory) instantiated at 𝛙 := ⟨ℱ, C ⊢ 𝛗⟩.
- **Standalone Certificate:** [proofs/axm_meta_conecessitation.html](../MKTD1/axioms/axm_meta_conecessitation.html)

### 4.04 `axm_meta_class_comprehension` — Class comprehension axiom schema (Axiom)

- **Identifier:** `axm_meta_class_comprehension` (entry `4.04`, kind: `Axiom`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)∀(x:Variable)∀(k:Class.Expression)(Fm.FFI((k:Class.Expression),x,𝛗)⟶(𝒯,[]⊢‹(⟦k⟧∈{⦃x⦄|⟦𝛗⟧})⟷((⟦k⟧ set)∧⟦𝛗⟧⦇⟦k⟧/⦃x⦄⦈)›)))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])∀([x@Variable]:[Variable@Type])∀([k@Variable]:[Class.Expression@Type])(Fm.FFI(([k@Class.Expression.Expression]:Class.Expression),[x@Variable.Expression],[𝛗@Fm.Expression])⟶(𝒯,[]⊢‹(⟦[k@Class.Expression.Expression]⟧∈{[⦃[x@Variable.Expression]⦄@Class.Expression]|⟦[𝛗@Fm.Expression]⟧})⟷((⟦[k@Class.Expression.Expression]⟧ set)∧⟦[𝛗@Fm.Expression]⟧⦇⟦[k@Class.Expression.Expression]⟧/⦃[x@Variable.Expression]⦄⦈)›)))`
- **Proof Term:** `PKernelDef_prf ("axm_meta_class_comprehension")  (1 kernel proof node)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none); unchecked postulates: axm_meta_class_comprehension (this entry)`
- **Kernel Prf Nodes:** `1`
- **Kernel Note:** Unchecked postulate. It requires that k is free for x in φ (Fm.FFI(k, x, φ)). One object-level instance is checked by the kernel (sequent_4_06_comprehension).
- **Standalone Certificate:** [proofs/axm_meta_class_comprehension.html](../MKTD1/axioms/axm_meta_class_comprehension.html)

## 5. Incompleteness-Related Statements (5.01-5.02) (5.01-5.02)

Formalized Löb's theorem and Gödel's second incompleteness theorem.

### 5.01 `thm_loeb` — Löb's theorem (Theorem)

- **Identifier:** `thm_loeb` (entry `5.01`, kind: `Theorem`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)(ℱ,[]⊢‹(𝒯,[]⊢‹(𝒯,[]⊢𝛗)⟶⟦𝛗⟧›)⟶(𝒯,[]⊢𝛗)›))`
- **Schema of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])(ℱ,[]⊢‹(𝒯,[]⊢‹(𝒯,[]⊢[𝛗@Fm.Expression])⟶⟦[𝛗@Fm.Expression]⟧›)⟶(𝒯,[]⊢[𝛗@Fm.Expression])›))`
- **Proof Term:** `PAlias_prf ("and_elim1") (...)  (17 kernel proof nodes)`
- **Axioms Used:** `axm_prop_frege, axm_prop_weakening, axm_prop_verum`
- **Definitions Used:** `(none); unchecked postulates: thm_loeb (this entry)`
- **Kernel Prf Nodes:** `17`
- **Kernel Note:** Not derived: the kernel accepts this statement as an unchecked postulate of the same name, and every entry that uses it shows Depends on Unchecked. Stated in ℱ (since 2026-12-05, #8194; before, in an unspecified elementary metatheory ℰ): it says that Löb's theorem holds for the r.e. base theory 𝒯. It is not a derivation in 𝒯 itself: 𝒯 has no derivability conditions D1-D3 for Holds(𝒯, .), and without them the statement read in 𝒯 is false in some structure. In the model it is true because replacing every Holds(𝒯, .) by ⊤ maps 𝒯-derivations to 𝒯-derivations (docs/models/mktd1_model.tex). An informal outline, not connected to the kernel, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/thm_loeb.html](../MKTD1/theorems/thm_loeb.html)

### 5.02 `thm_second_incompleteness` — Gödel's second incompleteness theorem (Theorem)

- **Identifier:** `thm_second_incompleteness` (entry `5.02`, kind: `Theorem`, status: `Postulated (Unchecked Kernel Schema, Not Derived) (Depends on Unchecked: thm_loeb)`)
- **Formula (Unicode):** `(ℱ,[]⊢‹(¬(𝒯,[]⊢‹⊥›))⟶¬(𝒯,[]⊢‹¬(𝒯,[]⊢‹⊥›)›)›)`
- **Schema of Types (Unicode):** `(ℱ,[]⊢‹(¬(𝒯,[]⊢‹⊥›))⟶¬(𝒯,[]⊢‹¬(𝒯,[]⊢‹⊥›)›)›)`
- **Proof Term:** `PAlias_prf ("and_elim1") (...)  (17 kernel proof nodes)`
- **Axioms Used:** `axm_prop_neg_elim, axm_prop_neg_intro, axm_prop_weakening, axm_prop_frege`
- **Definitions Used:** `(none); unchecked postulates: thm_second_incompleteness (this entry), thm_loeb`
- **Kernel Prf Nodes:** `17`
- **Kernel Note:** Not derived: the kernel accepts this statement as an unchecked postulate of the same name, and it depends on thm_loeb. It is about the r.e. base theory 𝒯 and is stated in ℱ, as thm_loeb (#8194, 2026-12-05); it does not apply to ℱ, which is not r.e. An informal outline, not connected to the kernel, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/thm_second_incompleteness.html](../MKTD1/theorems/thm_second_incompleteness.html)

