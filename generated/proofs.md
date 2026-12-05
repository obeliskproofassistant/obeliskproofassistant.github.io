<!-- AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND.
     Source files: set_theory_prover/program/newchecker.ML,
                   set_theory_prover/program/types/typetheory.ML,
                   set_theory_prover/program/types/foundations.ML,
                   set_theory_prover/program/types/entries.ML
     Generator:    set_theory_prover/program/html_generator.ML
     Regenerate:   cd /botworkspace/set_theory_prover/program && poly -q --use export_theory_db.ML
-->

# Obelisk Proof Assistant — Theorems & Inference Rules Gallery (MKTD1-system)

Agent-friendly Markdown edition of all 58 kernel theorems and inference rules in `MKTD1-system`.

- **Machine-Readable JSON Database:** [theory_db.json](theory_db.json)
- **MKTD2-system Formulas-as-Types Markdown:** [nbg_library.md](nbg_library.md)
- **MKTD2-system JSON Database:** [nbg_library.json](nbg_library.json)
- **Plain-Text Specification:** [mktd1_entries.txt](mktd1_entries.txt)

## 1. Propositional Logic (1.01-1.15) (1.01-1.15)

Classical propositional calculus axiom schemas (A01-A13) and Modus Ponens.

### 1.14 `RulModusPonens` — Modus Ponens (Inference Rule)

- **Identifier:** `RulModusPonens` (entry `1.14`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛂⟧, (⟦𝛂⟧—→⟦𝛃⟧) ─── ⟦𝛃⟧)`
- **Scheme of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧, (⟦[𝛂@Fm.Expression]⟧—→⟦[𝛃@Fm.Expression]⟧) ─── ⟦[𝛃@Fm.Expression]⟧)`
- **Proof Term:** `inference rule; kernel proof node: PMP_prf (..., ...)`
- **Judgements:** `[(𝛂:Fm), (𝛃:Fm)]`
- **Standalone Certificate:** [proofs/RulModusPonens.html](proofs/RulModusPonens.html)

## 2. Predicate Logic (2.01-2.06) (2.01-2.06)

Quantifier instantiation, variable-binding abstraction rules, and non-empty discourse domain over Classes in MKTD1-theory.

### 2.02 `RulForallInstantiation` — Forall Instantiation (Inference Rule)

- **Identifier:** `RulForallInstantiation` (entry `2.02`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((∀(⦃x⦄:⟦X⟧)⟦𝛗⟧)—→⟦𝛗[t/x]⟧)`
- **Scheme of Types (Unicode):** `((∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛗@Fm.Expression]⟧)—→⟦[𝛗@Fm.Expression][[t@Term.Expression]/[x@Variable.Expression]]⟧)`
- **Proof Term:** `inference rule; kernel proof node: PForaL_prf (...)`
- **Judgements:** `[(t:X.Expression), (X:Type), (x:Variable), (𝛗:Fm)]`
- **Side Condition:** `Fm.FFI((t:X.Expression),x,𝛗)`
- **Kernel Note:** Inference rule schema (0-premise Hilbert-style axiom schema) of Universal Instantiation ((∀(x:X)𝛗) —→ 𝛗[t/x], i.e., ((forall (x:X) phi) -> phi[t/x])) with substitution side condition Fm.FFI((t:X.Expression), x, 𝛗).
- **Standalone Certificate:** [proofs/RulForallInstantiation.html](proofs/RulForallInstantiation.html)

### 2.03 `RulExistsInstantiation` — Exists Introduction (Inference Rule)

- **Identifier:** `RulExistsInstantiation` (entry `2.03`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛗[t/x]⟧—→∃(⦃x⦄:⟦X⟧)⟦𝛗⟧)`
- **Scheme of Types (Unicode):** `(⟦[𝛗@Fm.Expression][[t@Term.Expression]/[x@Variable.Expression]]⟧—→∃([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛗@Fm.Expression]⟧)`
- **Proof Term:** `inference rule; kernel proof node: PExisR_prf (...)`
- **Judgements:** `[(t:X.Expression), (X:Type), (x:Variable), (𝛗:Fm)]`
- **Side Condition:** `Fm.FFI((t:X.Expression),x,𝛗)`
- **Kernel Note:** Inference rule schema (0-premise Hilbert-style axiom schema) of Existential Introduction (𝛗[t/x] —→ (∃(x:X)𝛗), i.e., (phi[t/x] -> (exists (x:X) phi))) with substitution side condition Fm.FFI((t:X.Expression), x, 𝛗). Dual to Universal Instantiation.
- **Standalone Certificate:** [proofs/RulExistsInstantiation.html](proofs/RulExistsInstantiation.html)

### 2.04 `RulForallAbstraction` — Forall Abstraction (Inference Rule)

- **Identifier:** `RulForallAbstraction` (entry `2.04`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((⟦𝛃⟧—→⟦𝛂⟧) ─── (⟦𝛃⟧—→∀(⦃x⦄:⟦X⟧)⟦𝛂⟧))`
- **Scheme of Types (Unicode):** `((⟦[𝛃@Fm.Expression]⟧—→⟦[𝛂@Fm.Expression]⟧) ─── (⟦[𝛃@Fm.Expression]⟧—→∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PForaR_prf (...)`
- **Judgements:** `[(X:Type), (x:Variable), (𝛂:Fm), (𝛃:Fm)]`
- **Side Condition:** `NFV(X,x,(𝛃:Fm)) ∧ (¬Ctx.IFV(x,Γ))`
- **Kernel Note:** Bernays' first quantifier rule, stated for theorems (empty context Γ = []); the second side condition is for the kernel rule with a context Γ.
- **Standalone Certificate:** [proofs/RulForallAbstraction.html](proofs/RulForallAbstraction.html)

### 2.05 `RulExistsAbstraction` — Exists Abstraction (Inference Rule)

- **Identifier:** `RulExistsAbstraction` (entry `2.05`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((⟦𝛂⟧—→⟦𝛃⟧) ─── ((∃(⦃x⦄:⟦X⟧)⟦𝛂⟧)—→⟦𝛃⟧))`
- **Scheme of Types (Unicode):** `((⟦[𝛂@Fm.Expression]⟧—→⟦[𝛃@Fm.Expression]⟧) ─── ((∃([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧)—→⟦[𝛃@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PExisL_prf (...)`
- **Judgements:** `[(X:Type), (x:Variable), (𝛂:Fm), (𝛃:Fm)]`
- **Side Condition:** `NFV(X,x,(𝛃:Fm)) ∧ (¬Ctx.IFV(x,Γ))`
- **Kernel Note:** Bernays' second quantifier rule, stated for theorems (empty context Γ = []); the second side condition is for the kernel rule with a context Γ.
- **Standalone Certificate:** [proofs/RulExistsAbstraction.html](proofs/RulExistsAbstraction.html)

### 2.06 `RulGeneralisation` — Generalisation (admissible rule) (Inference Rule)

- **Identifier:** `RulGeneralisation` (entry `2.06`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛂⟧ ─── (∀(⦃x⦄:⟦X⟧)⟦𝛂⟧))`
- **Scheme of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧ ─── (∀([⦃[x@Variable.Expression]⦄@Variable]:[⟦[X@Type.Expression.Expression]⟧@Type])⟦[𝛂@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PForaR_prf (...)`
- **Judgements:** `[(x:Variable), (X:Type), (𝛂:Fm)]`
- **Kernel Note:** Stated for theorems (empty context, where ¬Ctx.IFV(x, []) holds trivially). It is derivable from 1.13 and 2.04 with 𝛃 := ⊤. For a non-empty context Γ see 4.02, which requires ¬Ctx.IFV(v, Γ).
- **Standalone Certificate:** [proofs/RulGeneralisation.html](proofs/RulGeneralisation.html)

## 3. Set/Class-Theoretic Foundations (3.01-3.121) (3.01-3.121)

Impredicative Morse-Kelley (MKTD1-theory) class comprehension, sethood, ordinals, Dunaev pairs, cardinals, universes, and reflection.

### 3.01 `RulClassComprehension` — Class comprehension (Inference Rule)

- **Identifier:** `RulClassComprehension` (entry `3.01`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((⦃x⦄∈{⦃x⦄|⟦𝛗⟧})←→((⦃x⦄ set)∧⟦𝛗⟧))`
- **Scheme of Types (Unicode):** `(([⦃[x@Variable.Expression]⦄@Class.Expression]∈{[⦃[x@Variable.Expression]⦄@Class.Expression]|⟦[𝛗@Fm.Expression]⟧})←→(([⦃[x@Variable.Expression]⦄@Class.Expression] set)∧⟦[𝛗@Fm.Expression]⟧))`
- **Proof Term:** `inference rule; kernel proof node: PComprAx_prf`
- **Judgements:** `[(x:Variable), (𝛗:Fm)]`
- **Kernel Note:** Impredicative (Morse-Kelley): 𝛗 may quantify over classes. Inside {x | 𝛗} the binder x binds the x of 𝛗; the x on the left of ∈ and in (x set) is free. For a class term k that is free for x in 𝛗, 4.06 gives the instance (k ∈ {x | 𝛗}) ⟷ ((k set) ∧ (let x = k in 𝛗)).
- **Standalone Certificate:** [proofs/RulClassComprehension.html](proofs/RulClassComprehension.html)

### 3.07 `ThmEmptySetIsSubclass` — Example: “The empty class is a subclass of any class” statement (Theorem)

- **Identifier:** `ThmEmptySetIsSubclass` (entry `3.07`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)(∅⊆X))`
- **Scheme of Types (Unicode):** `(∀([X@Variable]:[Class@Type])(∅⊆[X@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (95 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropExFalso`
- **Definitions Used:** `DefEmptySet, DefIff, DefSubclass`
- **Kernel Prf Nodes:** `95`
- **Kernel Note:** Derived theorem in MKTD1 from DefSubclass, DefEmptySet, and AxmPropExFalso; checked in MKTD2 as thm_26_emptyset_is_subclass and thm_95_emptyset_subset_all.
- **Standalone Certificate:** [proofs/ThmEmptySetIsSubclass.html](proofs/ThmEmptySetIsSubclass.html)

### 3.10 `ThmExtensionality` — “Extensionality” (Theorem)

- **Identifier:** `ThmExtensionality` (entry `3.10`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)((∀(z:Class)((z∈X)←→(z∈Y)))—→(X=Y)))`
- **Scheme of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((∀([z@Variable]:[Class@Type])(([z@Class.Expression]∈[X@Class.Expression])←→([z@Class.Expression]∈[Y@Class.Expression])))—→([X@Class.Expression]=[Y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (132 kernel proof nodes)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `DefIff, DefSubclass, DefClassEq`
- **Kernel Prf Nodes:** `132`
- **Kernel Note:** Derived from the definition of class equality, (A = B) ⟷ ((A ⊆ B) ∧ (B ⊆ A)), and 3.06. Its converse is 3.08.
- **Standalone Certificate:** [proofs/ThmExtensionality.html](proofs/ThmExtensionality.html)

### 3.11 `ThmIntensionality` — “Intensionality”(admissible) (Theorem)

- **Identifier:** `ThmIntensionality` (entry `3.11`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(X:Class)∀(Y:Class)(((X set)∧(Y set))—→((∀(W:Class)((X∈W)←→(Y∈W)))—→(X=Y))))`
- **Scheme of Types (Unicode):** `(∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((([X@Class.Expression] set)∧([Y@Class.Expression] set))—→((∀([W@Variable]:[Class@Type])(([X@Class.Expression]∈[W@Class.Expression])←→([Y@Class.Expression]∈[W@Class.Expression])))—→([X@Class.Expression]=[Y@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (277 kernel proof nodes)`
- **Axioms Used:** `RulClassComprehension`
- **Definitions Used:** `DefSubclass, DefIff, DefClassEq`
- **Kernel Prf Nodes:** `277`
- **Kernel Note:** Take W := {u | u = X}. X is a set, so X ∈ W; hence Y ∈ W, that is Y = X.
- **Standalone Certificate:** [proofs/ThmIntensionality.html](proofs/ThmIntensionality.html)

### 3.18 `ThmOrdinalsIsOrdinal` — The class of all ordinals is an ordinal class (Theorem)

- **Identifier:** `ThmOrdinalsIsOrdinal` (entry `3.18`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ord(On)`
- **Scheme of Types (Unicode):** `Ord(On)`
- **Proof Term:** `PMP_prf (..., ...)  (555 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension`
- **Definitions Used:** `DefIsSet, DefIff, DefClassOfOrdinals, DefOrdinalClass, DefTransitiveClass, DefSubclass`
- **Kernel Prf Nodes:** `555`
- **Kernel Note:** Kernel proof term (thm_on_is_ordinal and thm_on_is_transitive : Thm); combined with thm_not_in_self, this directly yields the Burali-Forti properness theorem (thm_burali_forti_on_proper : Proper(On)).
- **Standalone Certificate:** [proofs/ThmOrdinalsIsOrdinal.html](proofs/ThmOrdinalsIsOrdinal.html)

### 3.23 `ThmSimpleConditional` — simple_if (polymorphic non-dependent conditional over Type) (Theorem)

- **Identifier:** `ThmSimpleConditional` (entry `3.23`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((⟦IF ⊤ THEN A ELSE B FI⟧=A)∧(⟦IF ⊥ THEN A ELSE B FI⟧=B)))`
- **Scheme of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((⟦IF ⊤ THEN [A@Class.Expression] ELSE [B@Class.Expression] FI⟧=[A@Class.Expression])∧(⟦IF ⊥ THEN [A@Class.Expression] ELSE [B@Class.Expression] FI⟧=[B@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (658 kernel proof nodes)`
- **Axioms Used:** `AxmPropVerum, RulClassComprehension, AxmPropNegElim, AxmPropExFalso, AxmPropDisjElim`
- **Definitions Used:** `DefClassEq, DefIff, DefSubclass, DefIsSet`
- **Kernel Prf Nodes:** `658`
- **Kernel Note:** The polymorphic conditional simple_if(T, b, t1, t2) on the elements of a type T: in MKTD1 a type is a class and Bool is {⊤, ⊥}, so its two computation rules are those of the class conditional 3.22 with b = ⊤ and b = ⊥, derived from rule IfDef (#8183).
- **Standalone Certificate:** [proofs/ThmSimpleConditional.html](proofs/ThmSimpleConditional.html)

### 3.24 `ThmDependentConditional` — if_dep (dependent conditional over (Bool → Type)) (Theorem)

- **Identifier:** `ThmDependentConditional` (entry `3.24`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)∀(y:Class)∀(X:Class)∀(Y:Class)(((x∈X)—→(⟦IF ⊤ THEN x ELSE y FI⟧∈⟦IF ⊤ THEN X ELSE Y FI⟧))∧((y∈Y)—→(⟦IF ⊥ THEN x ELSE y FI⟧∈⟦IF ⊥ THEN X ELSE Y FI⟧))))`
- **Scheme of Types (Unicode):** `(∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])∀([Y@Variable]:[Class@Type])((([x@Class.Expression]∈[X@Class.Expression])—→(⟦IF ⊤ THEN [x@Class.Expression] ELSE [y@Class.Expression] FI⟧∈⟦IF ⊤ THEN [X@Class.Expression] ELSE [Y@Class.Expression] FI⟧))∧(([y@Class.Expression]∈[Y@Class.Expression])—→(⟦IF ⊥ THEN [x@Class.Expression] ELSE [y@Class.Expression] FI⟧∈⟦IF ⊥ THEN [X@Class.Expression] ELSE [Y@Class.Expression] FI⟧))))`
- **Proof Term:** `PForaR_prf (...)  (2959 kernel proof nodes)`
- **Axioms Used:** `AxmPropVerum, RulClassComprehension, AxmPropNegElim, AxmPropExFalso, AxmPropDisjElim, AxmRightInSound, AxmLeftInSound`
- **Definitions Used:** `DefClassEq, DefIff, DefSubclass, DefIsSet`
- **Kernel Prf Nodes:** `2959`
- **Kernel Note:** The dependent version of 3.23: the type T(b) of the result depends on the Boolean b. For the family T(⊤) = X, T(⊥) = Y the selected element lies in the selected type IF b THEN X ELSE Y FI; derived from rule IfDef (#8183), as MKTD2 proves thm_85 and thm_86.
- **Standalone Certificate:** [proofs/ThmDependentConditional.html](proofs/ThmDependentConditional.html)

### 3.37 `ThmFamilyEvaluation` — Evaluation of “Family Value” via semi-singleton subsets (Theorem)

- **Identifier:** `ThmFamilyEvaluation` (entry `3.37`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(F:Class)∀(x:Class)(((F family)∧(x∈Dom(F)))—→(F(x)=⋃{s|(x,s)∈F})))`
- **Scheme of Types (Unicode):** `(∀([F@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])((([F@Class.Expression] family)∧([x@Class.Expression]∈Dom([F@Class.Expression])))—→([F@Class.Expression]([x@Class.Expression])=⋃{[s@Class.Expression]|([x@Class.Expression],[s@Class.Expression])∈[F@Class.Expression]})))`
- **Proof Term:** `PForaR_prf (...)  (678 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropNegElim, AxmPropExFalso, AxmPropDisjElim`
- **Definitions Used:** `DefValueAtArg, DefBigDomain, DefIff, DefClassEq, DefSubclass, DefIsSet`
- **Kernel Prf Nodes:** `678`
- **Kernel Note:** Kernel proof thm_3_37_family_eval_when_defined: x ∈ Dom(F) gives ∃s((x, s) ∈ F) by 3.21 DefBigDomain, so the conditional of 3.25 DefValueAtArg takes its THEN branch (conditional law, derived from IfDef): F(x) = ⋃{ s : Class | (x, s) ∈ F }. The family hypothesis is not used.
- **Standalone Certificate:** [proofs/ThmFamilyEvaluation.html](proofs/ThmFamilyEvaluation.html)

### 3.38 `ThmSigmaModel` — “Dependent Sum (Sigma-Type)” model over a family (Theorem)

- **Identifier:** `ThmSigmaModel` (entry `3.38`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(x:Class)∀(y:Class)((B family)—→(((x∈Dom(B))∧(y∈B(x)))←→((x,y)∈{s|∃(a:Class)∃(b:Class)((s=(a,b))∧((a∈Dom(B))∧(b∈B(a))))}))))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(([B@Class.Expression] family)—→((([x@Class.Expression]∈Dom([B@Class.Expression]))∧([y@Class.Expression]∈[B@Class.Expression]([x@Class.Expression])))←→(([x@Class.Expression],[y@Class.Expression])∈{[s@Class.Expression]|∃([a@Variable]:[Class@Type])∃([b@Variable]:[Class@Type])(([s@Class.Expression]=([a@Class.Expression],[b@Class.Expression]))∧(([a@Class.Expression]∈Dom([B@Class.Expression]))∧([b@Class.Expression]∈[B@Class.Expression]([a@Class.Expression]))))}))))`
- **Proof Term:** `PForaR_prf (...)  (1252165 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, PairSetAx, AxmRightInSound, AxmPropExFalso, AxmPropDisjElim, AxmTarskiUniverses, AxmHeredity, AxmExponent, AxmOmegaIsSet, AxmPropVerum, AxmPropNegElim, AxmRegularity, AxmPropExcludedMiddle`
- **Definitions Used:** `DefIsSet, DefIff, DefBinaryUnion, DefSubclass, DefClassEq, DefUnorderedPair, DefUnaryUnion, DefSingletonSet, DefPowerClass, DefInductiveClass, DefOmega, DefEmptySet, DefGrothendieckUniverse, DefTransitiveClass, DefDunaevOrderedPair, DefUniversalClass, DefPairfulClass, DefValueAtArg`
- **Kernel Prf Nodes:** `1252165`
- **Kernel Note:** (→) x and y are sets, so (x, y) is a set and lies in the comprehension class with a := x, b := y. (←) Comprehension gives (x, y) = (a, b), and injectivity of the Dunaev pair (3.77, 3.78) gives x = a and y = b.
- **Standalone Certificate:** [proofs/ThmSigmaModel.html](proofs/ThmSigmaModel.html)

### 3.39 `ThmPiPredicateModel` — “Dependent Product (Pi-Type)” predicate and section model (Theorem)

- **Identifier:** `ThmPiPredicateModel` (entry `3.39`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(f:Class)(((B family)∧((f family)∧((Dom(f)=Dom(B))∧∀(u:Class)((u∈Dom(B))—→(f(u)∈B(u))))))—→∀(x:Class)((x∈Dom(B))—→(f(x)∈B(x)))))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])((([B@Class.Expression] family)∧(([f@Class.Expression] family)∧((Dom([f@Class.Expression])=Dom([B@Class.Expression]))∧∀([u@Variable]:[Class@Type])(([u@Class.Expression]∈Dom([B@Class.Expression]))—→([f@Class.Expression]([u@Class.Expression])∈[B@Class.Expression]([u@Class.Expression]))))))—→∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))—→([f@Class.Expression]([x@Class.Expression])∈[B@Class.Expression]([x@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (25 kernel proof nodes)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `(none)`
- **Kernel Prf Nodes:** `25`
- **Kernel Note:** In MKTD1 the predicate (f : Π(B)) is an abbreviation: f is a family with the same domain as B, and f(u) ∈ B(u) for every u ∈ Dom(B). Unfolding the abbreviation gives the displayed law. In MKTD2, Π is a primitive type former; the bridge theorem thm_232_pi_family_model_dependent_product_bridge relates the two. The rules of the Pi-type on a named class are DefDependentProduct, ThmDependentProductApplication, ThmDependentProductLambda and ThmDependentProductExtensionality.
- **Standalone Certificate:** [proofs/ThmPiPredicateModel.html](proofs/ThmPiPredicateModel.html)

### 3.58 `ThmUniversalClassInductive` — Class of all sets is successor-inductive (Peano-inductive) (Theorem)

- **Identifier:** `ThmUniversalClassInductive` (entry `3.58`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ind(V)`
- **Scheme of Types (Unicode):** `Ind(V)`
- **Proof Term:** `PMP_prf (..., ...)  (3985 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropExFalso, AxmOmegaIsSet, AxmHeredity, AxmPropVerum, PairSetAx, AxmTarskiUniverses, AxmRightInSound`
- **Definitions Used:** `DefEmptySet, DefIff, DefSubclass, DefUniversalClass, DefUnorderedPair, DefPairfulClass, DefUnaryUnion, DefGrothendieckUniverse, DefTransitiveClass, DefSingletonSet, DefClassEq, DefIsSet, DefBinaryUnion, DefInductiveClass`
- **Kernel Prf Nodes:** `3985`
- **Kernel Note:** Kernel proof thm_3_58_v_inductive: ∅ ∈ V (3.57 AxmOmegaIsSet, 3.12 AxmHeredity); for a ∈ V, V is pairful (PairSetAx) and closed under ⋃ (3.100 ThmUnion), so a ∪ {a} = ⋃{a, {a}} ∈ V; folded with 3.55 DefInductiveClass.
- **Standalone Certificate:** [proofs/ThmUniversalClassInductive.html](proofs/ThmUniversalClassInductive.html)

### 3.59 `ThmOmegaInductive` — Intersection of all successor-inductive (Peano-inductive) classes is a successor-inductive class itself (ω is the ⊆-least successor-inductive class) (Theorem)

- **Identifier:** `ThmOmegaInductive` (entry `3.59`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ind(ω)`
- **Scheme of Types (Unicode):** `Ind(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (160 kernel proof nodes)`
- **Axioms Used:** `(none)`
- **Definitions Used:** `DefInductiveClass, DefIff, DefOmega`
- **Kernel Prf Nodes:** `160`
- **Kernel Note:** Ind(ω) follows from 3.56 and 3.55 alone: 3.56 has no (x set) guard, so ∅ ∈ ω and closure under successor hold directly. Together with 3.56, ω is the ⊆-least inductive class.
- **Standalone Certificate:** [proofs/ThmOmegaInductive.html](proofs/ThmOmegaInductive.html)

### 3.60 `ThmOrdinalsInductive` — Class of all ordinal numbers is successor-inductive (Peano-inductive) (Theorem)

- **Identifier:** `ThmOrdinalsInductive` (entry `3.60`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ind(On)`
- **Scheme of Types (Unicode):** `Ind(On)`
- **Proof Term:** `PMP_prf (..., ...)  (2705 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropExFalso, AxmOmegaIsSet, AxmHeredity, AxmExponent`
- **Definitions Used:** `DefEmptySet, DefIff, DefSubclass, DefTransitiveClass, DefOrdinalClass, DefClassOfOrdinals, DefBinaryUnion, DefIsSet, DefPowerClass, DefSingletonSet, DefClassEq, DefInductiveClass`
- **Kernel Prf Nodes:** `2705`
- **Kernel Note:** No union axiom is needed: for a transitive set a, a ∪ {a} ⊆ 𝒫(a), so a ∪ {a} is a set by 3.13 and 3.12, and it is an ordinal.
- **Standalone Certificate:** [proofs/ThmOrdinalsInductive.html](proofs/ThmOrdinalsInductive.html)

### 3.61 `ThmOmegaTransitive` — ω is transitive (Theorem)

- **Identifier:** `ThmOmegaTransitive` (entry `3.61`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Tr(ω)`
- **Scheme of Types (Unicode):** `Tr(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (2696 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropExFalso, AxmOmegaIsSet, AxmHeredity, AxmRightInSound`
- **Definitions Used:** `DefEmptySet, DefIff, DefSubclass, DefInductiveClass, DefOmega, DefTransitiveClass, DefOrdinalClass, DefIsSet, DefBinaryUnion, DefSingletonSet, DefClassEq`
- **Kernel Prf Nodes:** `2696`
- **Kernel Note:** Kernel proof term (thm_3_61_omega_transitive : Thm): proved by Peano induction on the inductive class { a : Class | (a in ω) /\ ((a c= ω) /\ (a ordinal)) } via DefOmega.
- **Standalone Certificate:** [proofs/ThmOmegaTransitive.html](proofs/ThmOmegaTransitive.html)

### 3.62 `ThmOmegaOrdinal` — ω is ordinal (Theorem)

- **Identifier:** `ThmOmegaOrdinal` (entry `3.62`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Ord(ω)`
- **Scheme of Types (Unicode):** `Ord(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (5419 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropExFalso, AxmOmegaIsSet, AxmHeredity, AxmRightInSound`
- **Definitions Used:** `DefEmptySet, DefIff, DefSubclass, DefInductiveClass, DefOmega, DefTransitiveClass, DefOrdinalClass, DefIsSet, DefBinaryUnion, DefSingletonSet, DefClassEq`
- **Kernel Prf Nodes:** `5419`
- **Kernel Note:** Kernel proof term (thm_3_62_omega_ordinal : Thm): proved by Peano induction on { a : Class | (a in ω) /\ ((a c= ω) /\ (a ordinal)) } showing both Tr(ω) and that every element of ω is a transitive ordinal.
- **Standalone Certificate:** [proofs/ThmOmegaOrdinal.html](proofs/ThmOmegaOrdinal.html)

### 3.63 `ThmOmegaInOrdinals` — ω is in the class of all ordinal numbers (sets) (Theorem)

- **Identifier:** `ThmOmegaInOrdinals` (entry `3.63`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(ω∈On)`
- **Scheme of Types (Unicode):** `(ω∈On)`
- **Proof Term:** `PMP_prf (..., ...)  (5479 kernel proof nodes)`
- **Axioms Used:** `AxmOmegaIsSet, AxmLeftInSound, RulClassComprehension, AxmPropExFalso, AxmHeredity, AxmRightInSound`
- **Definitions Used:** `DefEmptySet, DefIff, DefSubclass, DefInductiveClass, DefOmega, DefTransitiveClass, DefOrdinalClass, DefIsSet, DefBinaryUnion, DefSingletonSet, DefClassEq, DefClassOfOrdinals`
- **Kernel Prf Nodes:** `5479`
- **Kernel Note:** Kernel proof term (thm_3_63_omega_in_on : Thm): combines AxmOmegaIsSet (POmegaSetAx_prf) with Ord(ω) (thm_3_62_omega_ordinal) via DefClassOfOrdinals.
- **Standalone Certificate:** [proofs/ThmOmegaInOrdinals.html](proofs/ThmOmegaInOrdinals.html)

### 3.65 `ThmOmegaCardinal` — ω is cardinal (Theorem)

- **Identifier:** `ThmOmegaCardinal` (entry `3.65`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Card(ω)`
- **Scheme of Types (Unicode):** `Card(ω)`
- **Proof Term:** `PMP_prf (..., ...)  (60356744 kernel proof nodes)`
- **Axioms Used:** `AxmOmegaIsSet, AxmLeftInSound, RulClassComprehension, AxmPropExFalso, AxmHeredity, AxmRightInSound, PairSetAx, AxmPropVerum, AxmPropNegElim, AxmRegularity, AxmPropDisjElim, AxmExponent, AxmPropExcludedMiddle`
- **Definitions Used:** `DefEmptySet, DefIff, DefSubclass, DefInductiveClass, DefOmega, DefTransitiveClass, DefOrdinalClass, DefIsSet, DefBinaryUnion, DefSingletonSet, DefClassEq, DefClassOfOrdinals, DefBigDomain, DefDunaevOrderedPair, DefUnorderedPair, DefUniversalClass, DefPairfulClass, DefPowerClass, DefAtMostOne, DefExistsUnique, DefHasConcentratedValues, DefValueAtArg, DefUnaryUnion, DefIsProperClass, DefFlatValues, DefPureGraph, DefFamily, DefIsSetValued, DefClassFunction, DefRelationalImage, DefInjectiveClassFunction, DefCardLessEq, DefCardinality, DefBinaryIntersection, DefUnaryIntersection, DefIsCardinal`
- **Kernel Prf Nodes:** `60356744`
- **Kernel Note:** By 3.64 with K := ω it suffices that |ω| = ω (3.41). |ω| ⊆ ω because the identity on ω witnesses ω ≼ ω. ω ⊆ |ω| uses two inductions: every ordinal a satisfies n ∈ a or a ⊆ n for each n ∈ ω (EpsIndAx), and the finite pigeonhole principle ¬(ω ≼ n) for n ∈ ω.
- **Standalone Certificate:** [proofs/ThmOmegaCardinal.html](proofs/ThmOmegaCardinal.html)

### 3.66 `ThmOrdinalsCardinal` — On is a cardinal class (Theorem)

- **Identifier:** `ThmOrdinalsCardinal` (entry `3.66`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `Card(On)`
- **Scheme of Types (Unicode):** `Card(On)`
- **Proof Term:** `PMP_prf (..., ...)  (1141 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropVerum, AxmSizeLimitation, CardLessOrderAx, AxmPropNegElim, AxmPropExFalso`
- **Definitions Used:** `DefCardinality, DefBinaryIntersection, DefIff, DefIsSet, DefSubclass, DefUniversalClass, DefCardLess, DefUnaryIntersection, DefClassEq, DefIsCardinal`
- **Kernel Prf Nodes:** `1141`
- **Kernel Note:** Witness K := V in 3.64. No ordinal a satisfies V ≼ a: such an a is a set, hence a ∈ V, and size limitation (3.43) with CardLessOrderAx gives a ≺ V, a contradiction. So the intersection in 3.41 is taken over the empty class, and |V| = On.
- **Standalone Certificate:** [proofs/ThmOrdinalsCardinal.html](proofs/ThmOrdinalsCardinal.html)

### 3.67 `ThmUniversalClassNotCardinal` — Class of all sets is not a cardinal class (Theorem)

- **Identifier:** `ThmUniversalClassNotCardinal` (entry `3.67`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(¬Card(V))`
- **Scheme of Types (Unicode):** `(¬Card(V))`
- **Proof Term:** `PNegR_prf (...)  (6099 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, PairSetAx, AxmPropVerum, AxmPropExFalso, AxmOmegaIsSet, AxmHeredity, AxmRightInSound, AxmPropNegElim`
- **Definitions Used:** `DefIsCardinal, DefIff, DefUniversalClass, DefUnorderedPair, DefPairfulClass, DefEmptySet, DefSubclass, DefSingletonSet, DefClassEq, DefCardinality, DefBinaryIntersection, DefIsSet, DefClassOfOrdinals, DefOrdinalClass, DefTransitiveClass`
- **Kernel Prf Nodes:** `6099`
- **Kernel Note:** Kernel proof term (thm_3_67_v_not_cardinal : Thm): proved from first principles by constructing {{emptyset}} in V, showing {{emptyset}} is not transitive and hence not in On, whereas |K| c= On for every class K.
- **Standalone Certificate:** [proofs/ThmUniversalClassNotCardinal.html](proofs/ThmUniversalClassNotCardinal.html)

### 3.69 `ThmUniversalClassIsUniverse` — The class of all sets is a universe (Theorem)

- **Identifier:** `ThmUniversalClassIsUniverse` (entry `3.69`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(V universe)`
- **Scheme of Types (Unicode):** `(V universe)`
- **Proof Term:** `PMP_prf (..., ...)  (910 kernel proof nodes)`
- **Axioms Used:** `AxmOmegaIsSet, AxmPropVerum, RulClassComprehension, AxmLeftInSound, AxmHeredity, AxmExponent, CardLessOrderAx, AxmSizeLimitation, PairSetAx`
- **Definitions Used:** `DefIff, DefUniversalClass, DefIsSet, DefSubclass, DefTransitiveClass, DefHereditaryClass, DefPowerfulClass, DefCardLess, DefTightClass, DefUnorderedPair, DefPairfulClass, DefGrothendieckUniverse`
- **Kernel Prf Nodes:** `910`
- **Kernel Note:** The proof unfolds 3.68 into six parts and proves each: ω ∈ V (3.57); V is transitive; hereditary (3.12); powerful (3.13); tight (3.43 with CardLessOrderAx, which reflects global choice V ≈ On); pairful (pair sets, 3.49).
- **Standalone Certificate:** [proofs/ThmUniversalClassIsUniverse.html](proofs/ThmUniversalClassIsUniverse.html)

### 3.71 `ThmTransitiveClassInduction` — General form of the transfinite ∈-induction principle on a transitive class (Theorem)

- **Identifier:** `ThmTransitiveClassInduction` (entry `3.71`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(K:Class)∀(A:Class)((Tr(K)∧((K∩𝒫(A))⊆A))—→(K⊆A)))`
- **Scheme of Types (Unicode):** `(∀([K@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((Tr([K@Class.Expression])∧(([K@Class.Expression]∩𝒫([A@Class.Expression]))⊆[A@Class.Expression]))—→([K@Class.Expression]⊆[A@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1224 kernel proof nodes)`
- **Axioms Used:** `AxmPropVerum, RulClassComprehension, AxmLeftInSound, AxmRegularity`
- **Definitions Used:** `DefIsSet, DefIff, DefUniversalClass, DefPowerClass, DefTransitiveClass, DefSubclass, DefBinaryIntersection`
- **Kernel Prf Nodes:** `1224`
- **Kernel Note:** Proved from 3.14 applied to W = {x | (x ∈ K) —→ (x ∈ A)}. This is ∈-induction, not the successor induction of 3.55.
- **Standalone Certificate:** [proofs/ThmTransitiveClassInduction.html](proofs/ThmTransitiveClassInduction.html)

### 3.72 `RulSoundnessOfFullTheory` — Soundness of the theory 𝘍 (Inference Rule)

- **Identifier:** `RulSoundnessOfFullTheory` (entry `3.72`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)((𝘍,[]⊢𝛗)—→eval(𝛗)))`
- **Scheme of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])((𝘍,[]⊢[𝛗@Fm.Expression])—→eval([𝛗@Fm.Expression])))`
- **Proof Term:** `inference rule; kernel proof node: PCredo_prf (...)`
- **Kernel Note:** ⟦φ⟧ means that φ is true in the fixed intended model M. 3.72-3.74 and 4.03 are reflective formulas (they mention derivability), so they never occur inside a class comprehension or a definition, which take only object-level formulas (Fm₀). For this reason the diagonal lemma cannot produce a liar sentence or a Löb fixed point ψ ⟷ ((𝘍, [] ⊢ ψ) —→ φ).
- **Standalone Certificate:** [proofs/RulSoundnessOfFullTheory.html](proofs/RulSoundnessOfFullTheory.html)

### 3.77 `ThmDunaevFirstProjection` — First projection of Dunaev's tagged ordered pair (Theorem)

- **Identifier:** `ThmDunaevFirstProjection` (entry `3.77`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)({a|{{{{a}}},{∅}}∈(A,B)}=A))`
- **Scheme of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])({[a@Class.Expression]|{{{{[a@Class.Expression]}}},{∅}}∈([A@Class.Expression],[B@Class.Expression])}=[A@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (41145 kernel proof nodes)`
- **Axioms Used:** `RulClassComprehension, AxmLeftInSound, AxmPropExFalso, AxmOmegaIsSet, AxmHeredity, PairSetAx, AxmPropVerum, AxmRightInSound, AxmPropNegElim, AxmRegularity`
- **Definitions Used:** `DefIff, DefDunaevOrderedPair, DefBinaryUnion, DefEmptySet, DefSubclass, DefClassEq, DefUnorderedPair, DefSingletonSet, DefUniversalClass, DefPairfulClass, DefIsSet, DefPowerClass`
- **Kernel Prf Nodes:** `41145`
- **Kernel Note:** The first component is recovered by the tag 1 = {∅}, also when A and B are proper classes. With 3.78 this gives injectivity of the pair: (A, B) = (C, D) —→ ((A = C) ∧ (B = D)).
- **Standalone Certificate:** [proofs/ThmDunaevFirstProjection.html](proofs/ThmDunaevFirstProjection.html)

### 3.78 `ThmDunaevSecondProjection` — Second projection of Dunaev's tagged ordered pair (Theorem)

- **Identifier:** `ThmDunaevSecondProjection` (entry `3.78`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)({b|{{{{b}}},{∅,{∅}}}∈(A,B)}=B))`
- **Scheme of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])({[b@Class.Expression]|{{{{[b@Class.Expression]}}},{∅,{∅}}}∈([A@Class.Expression],[B@Class.Expression])}=[B@Class.Expression]))`
- **Proof Term:** `PForaR_prf (...)  (38665 kernel proof nodes)`
- **Axioms Used:** `RulClassComprehension, AxmLeftInSound, AxmPropExFalso, AxmOmegaIsSet, AxmHeredity, PairSetAx, AxmPropVerum, AxmRightInSound, AxmPropNegElim, AxmRegularity`
- **Definitions Used:** `DefIff, DefDunaevOrderedPair, DefBinaryUnion, DefEmptySet, DefSubclass, DefClassEq, DefUnorderedPair, DefSingletonSet, DefUniversalClass, DefPairfulClass, DefIsSet, DefPowerClass`
- **Kernel Prf Nodes:** `38665`
- **Kernel Note:** The second component is recovered by the tag 2 = {∅, {∅}}, also when A and B are proper classes. With 3.77 this gives injectivity of the pair.
- **Standalone Certificate:** [proofs/ThmDunaevSecondProjection.html](proofs/ThmDunaevSecondProjection.html)

### 3.85 `ThmUniverseInterOnIsOrdinal` — Step 0 of U = V_(U n On): the ordinal trace U n On of a universe is an ordinal (Theorem)

- **Identifier:** `ThmUniverseInterOnIsOrdinal` (entry `3.85`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((U universe)—→Ord((U∩On))))`
- **Scheme of Types (Unicode):** `(∀([U@Variable]:[Class@Type])(([U@Class.Expression] universe)—→Ord(([U@Class.Expression]∩On))))`
- **Proof Term:** `PForaR_prf (...)  (1693 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension`
- **Definitions Used:** `DefGrothendieckUniverse, DefIff, DefIsSet, DefClassOfOrdinals, DefOrdinalClass, DefTransitiveClass, DefSubclass, DefBinaryIntersection`
- **Kernel Prf Nodes:** `1693`
- **Kernel Note:** A universe U is transitive and On is an ordinal, so U ∩ On is a transitive class of ordinals, hence an ordinal. A companion lemma gives ∅ ∈ U ∩ On, so U ∩ On is not empty.
- **Standalone Certificate:** [proofs/ThmUniverseInterOnIsOrdinal.html](proofs/ThmUniverseInterOnIsOrdinal.html)

### 3.86 `ThmUniverseUnionClosedFromIndexedUnion` — Step 1a of U = V_(U n On): a transitive class closed under indexed unions is closed under unary union (Theorem)

- **Identifier:** `ThmUniverseUnionClosedFromIndexedUnion` (entry `3.86`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)∀(f:Class)(((Tr(U)∧IndexedUnionClosed(U))∧((f class-function)∧((V⊆Dom(f))∧∀(a:Class)(f(a)=a))))—→∀(x:Class)((x∈U)—→(⋃x∈U))))`
- **Scheme of Types (Unicode):** `(∀([U@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])(((Tr([U@Class.Expression])∧IndexedUnionClosed([U@Class.Expression]))∧(([f@Class.Expression] class-function)∧((V⊆Dom([f@Class.Expression]))∧∀([a@Variable]:[Class@Type])([f@Class.Expression]([a@Class.Expression])=[a@Class.Expression]))))—→∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])—→(⋃[x@Class.Expression]∈[U@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (3757 kernel proof nodes)`
- **Axioms Used:** `AxmPropVerum, RulClassComprehension, AxmLeftInSound, AxmRightInSound`
- **Definitions Used:** `DefIsSet, DefIff, DefUniversalClass, DefSubclass, DefRelationalImage, DefClassEq, DefTransitiveClass, DefIndexedUnionClosed, DefUnaryUnion`
- **Kernel Prf Nodes:** `3757`
- **Kernel Note:** Kernel proof term (thm_step1a_union_closed_from_indexed_union : Thm): instantiating IndexedUnionClosed(U) with I = x in U and an identity class-function witness f on V yields f[x] = x c U and hence U(x) in U.
- **Standalone Certificate:** [proofs/ThmUniverseUnionClosedFromIndexedUnion.html](proofs/ThmUniverseUnionClosedFromIndexedUnion.html)

### 3.87 `ThmUniverseInterOnIsLimitOrdinal` — Step 1c of U = V_(U n On): the ordinal trace U n On of an union-closed universe is a nonzero limit ordinal (Theorem)

- **Identifier:** `ThmUniverseInterOnIsLimitOrdinal` (entry `3.87`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)(((U universe)∧∀(x:Class)((x∈U)—→(⋃x∈U)))—→LimitOrd((U∩On))))`
- **Scheme of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((([U@Class.Expression] universe)∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])—→(⋃[x@Class.Expression]∈[U@Class.Expression])))—→LimitOrd(([U@Class.Expression]∩On))))`
- **Proof Term:** `PForaR_prf (...)  (12286 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropExFalso, AxmRightInSound, PairSetAx`
- **Definitions Used:** `DefGrothendieckUniverse, DefIff, DefIsSet, DefClassOfOrdinals, DefOrdinalClass, DefTransitiveClass, DefSubclass, DefBinaryIntersection, DefEmptySet, DefHereditaryClass, DefPairfulClass, DefUnorderedPair, DefSingletonSet, DefClassEq, DefBinaryUnion, DefUnaryUnion, DefLimitOrdinal`
- **Kernel Prf Nodes:** `12286`
- **Kernel Note:** U ∩ On is an ordinal (3.85) that contains 0, and it is closed under the successor B ↦ B ∪ {B} = ⋃{B, {B}} by pairing and union closure; hence it is a limit ordinal.
- **Standalone Certificate:** [proofs/ThmUniverseInterOnIsLimitOrdinal.html](proofs/ThmUniverseInterOnIsLimitOrdinal.html)

### 3.88 `ThmVonNeumannStageSubUniverse` — Step 2 of U = V_(U n On): limit-stage inclusion V_(U n On) c= U from stage closure below U n On (Theorem)

- **Identifier:** `ThmVonNeumannStageSubUniverse` (entry `3.88`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)∀(U:Class)((VStageLaws(V)∧(Tr(U)∧(LimitOrd((U∩On))∧∀(B:Class)((B∈(U∩On))—→(V(B)∈U)))))—→(V((U∩On))⊆U)))`
- **Scheme of Types (Unicode):** `(∀([V@Variable]:[Class@Type])∀([U@Variable]:[Class@Type])((VStageLaws([V@Class.Expression])∧(Tr([U@Class.Expression])∧(LimitOrd(([U@Class.Expression]∩On))∧∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈([U@Class.Expression]∩On))—→([V@Class.Expression]([B@Class.Expression])∈[U@Class.Expression])))))—→([V@Class.Expression](([U@Class.Expression]∩On))⊆[U@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (655 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmRightInSound`
- **Definitions Used:** `DefVonNeumannStageLaws, DefIff, DefUnaryUnion, DefClassEq, DefSubclass, DefTransitiveClass`
- **Kernel Prf Nodes:** `655`
- **Kernel Note:** The limit clause gives V(U ∩ On) = ⋃{V(B) | B ∈ U ∩ On}. Each V(B) is in U, and U is transitive, so V(U ∩ On) ⊆ U.
- **Standalone Certificate:** [proofs/ThmVonNeumannStageSubUniverse.html](proofs/ThmVonNeumannStageSubUniverse.html)

### 3.89 `ThmUniverseSubVonNeumannStage` — Step 3 of U = V_(U n On): rank-bounded inclusion U c= V_(U n On) from stage and rank closure (Theorem)

- **Identifier:** `ThmUniverseSubVonNeumannStage` (entry `3.89`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(V:Class)∀(R:Class)∀(U:Class)((VStageLaws(V)∧(SetRankLaws(R,V)∧(LimitOrd((U∩On))∧((∀(B:Class)((B∈(U∩On))—→(V(B)∈U)))∧∀(x:Class)((x∈U)—→(R(x)∈U))))))—→(U⊆V((U∩On)))))`
- **Scheme of Types (Unicode):** `(∀([V@Variable]:[Class@Type])∀([R@Variable]:[Class@Type])∀([U@Variable]:[Class@Type])((VStageLaws([V@Class.Expression])∧(SetRankLaws([R@Class.Expression],[V@Class.Expression])∧(LimitOrd(([U@Class.Expression]∩On))∧((∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈([U@Class.Expression]∩On))—→([V@Class.Expression]([B@Class.Expression])∈[U@Class.Expression])))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])—→([R@Class.Expression]([x@Class.Expression])∈[U@Class.Expression]))))))—→([U@Class.Expression]⊆[V@Class.Expression](([U@Class.Expression]∩On)))))`
- **Proof Term:** `PForaR_prf (...)  (1626 kernel proof nodes)`
- **Axioms Used:** `RulClassComprehension, AxmLeftInSound`
- **Definitions Used:** `DefIsSet, DefIff, DefSetRankLaws, DefClassOfOrdinals, DefBinaryIntersection, DefLimitOrdinal, DefSubclass, DefClassEq, DefUnaryUnion, DefVonNeumannStageLaws`
- **Kernel Prf Nodes:** `1626`
- **Kernel Note:** Every a ∈ U has its rank R(a) in U ∩ On, so R(a) ∪ {R(a)} ∈ U ∩ On (a limit ordinal), and a ∈ V(R(a) ∪ {R(a)}) ⊆ V(U ∩ On). Hence U ⊆ V(U ∩ On).
- **Standalone Certificate:** [proofs/ThmUniverseSubVonNeumannStage.html](proofs/ThmUniverseSubVonNeumannStage.html)

### 3.90 `ThmUniverseEqVonNeumannStageInterOn` — Conclusion of U = V_(U n On): combining Step 1c, Step 2, and Step 3 under stage, rank, and union closure (Theorem)

- **Identifier:** `ThmUniverseEqVonNeumannStageInterOn` (entry `3.90`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(U:Class)((VStageLaws(VStageGraph)∧(SetRankLaws(SetRankGraph,VStageGraph)∧(((U universe)∧∀(x:Class)((x∈U)—→(⋃x∈U)))∧((∀(B:Class)((B∈(U∩On))—→(VStageGraph(B)∈U)))∧∀(x:Class)((x∈U)—→(SetRankGraph(x)∈U))))))—→(LimitOrd((U∩On))∧(U=VStageGraph((U∩On))))))`
- **Scheme of Types (Unicode):** `(∀([U@Variable]:[Class@Type])((VStageLaws(VStageGraph)∧(SetRankLaws(SetRankGraph,VStageGraph)∧((([U@Class.Expression] universe)∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])—→(⋃[x@Class.Expression]∈[U@Class.Expression])))∧((∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈([U@Class.Expression]∩On))—→(VStageGraph([B@Class.Expression])∈[U@Class.Expression])))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈[U@Class.Expression])—→(SetRankGraph([x@Class.Expression])∈[U@Class.Expression]))))))—→(LimitOrd(([U@Class.Expression]∩On))∧([U@Class.Expression]=VStageGraph(([U@Class.Expression]∩On))))))`
- **Proof Term:** `PMP_prf (..., ...)  (39444 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropExFalso, AxmRightInSound, PairSetAx`
- **Definitions Used:** `DefGrothendieckUniverse, DefIff, DefIsSet, DefClassOfOrdinals, DefOrdinalClass, DefTransitiveClass, DefSubclass, DefBinaryIntersection, DefEmptySet, DefHereditaryClass, DefPairfulClass, DefUnorderedPair, DefSingletonSet, DefClassEq, DefBinaryUnion, DefUnaryUnion, DefLimitOrdinal, DefSetRankLaws, DefVonNeumannStageLaws`
- **Kernel Prf Nodes:** `39444`
- **Kernel Note:** Combines Step 1c (U ∩ On is a limit ordinal), Step 2 (V(U ∩ On) ⊆ U) and Step 3 (U ⊆ V(U ∩ On)) by antisymmetry of ⊆. Hypotheses: the stage and rank laws, U a universe closed under unary union, V(B) ∈ U for B ∈ U ∩ On, and R(x) ∈ U for x ∈ U.
- **Standalone Certificate:** [proofs/ThmUniverseEqVonNeumannStageInterOn.html](proofs/ThmUniverseEqVonNeumannStageInterOn.html)

### 3.95 `ThmTransfiniteApproxCoherence` — Step 1 of Transfinite Recursion on On: coherence of approximations on common ordinal domains (Theorem)

- **Identifier:** `ThmTransfiniteApproxCoherence` (entry `3.95`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(h:Class)∀(A:Class)((TransfiniteApprox(G,g)∧(TransfiniteApprox(G,h)∧((∀(z:Class)((g(pr1(z))=h(pr1(z)))—→((z∈g)←→(z∈h))))∧(A∈(Dom(g)∩Dom(h))))))—→((Restrict(g,A)=Restrict(h,A))∧((g(A)=G(Restrict(g,A)))∧(g(A)=h(A))))))`
- **Scheme of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([h@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])∧(TransfiniteApprox([G@Class.Expression],[h@Class.Expression])∧((∀([z@Variable]:[Class@Type])(([g@Class.Expression](pr1([z@Class.Expression]))=[h@Class.Expression](pr1([z@Class.Expression])))—→(([z@Class.Expression]∈[g@Class.Expression])←→([z@Class.Expression]∈[h@Class.Expression]))))∧([A@Class.Expression]∈(Dom([g@Class.Expression])∩Dom([h@Class.Expression]))))))—→((Restrict([g@Class.Expression],[A@Class.Expression])=Restrict([h@Class.Expression],[A@Class.Expression]))∧(([g@Class.Expression]([A@Class.Expression])=[G@Class.Expression](Restrict([g@Class.Expression],[A@Class.Expression])))∧([g@Class.Expression]([A@Class.Expression])=[h@Class.Expression]([A@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (18311 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropVerum, AxmRegularity`
- **Definitions Used:** `DefTransfiniteApproximation, DefIff, DefClassOfOrdinals, DefOrdinalClass, DefBinaryIntersection, DefIsSet, DefTransitiveClass, DefSubclass, DefUniversalClass, DefPowerClass, DefDomainRestriction, DefClassEq`
- **Kernel Prf Nodes:** `18311`
- **Kernel Note:** Proved by ∈-induction (EpsIndAx) on the ordinals B ∈ Dom(g) ∩ Dom(h) at which g and h agree. Dom(g) ∩ Dom(h) is transitive, so agreement below A gives Restrict(g, A) = Restrict(h, A), and hence g(A) = G(Restrict(g, A)) = h(A).
- **Standalone Certificate:** [proofs/ThmTransfiniteApproxCoherence.html](proofs/ThmTransfiniteApproxCoherence.html)

### 3.96 `ThmTransfiniteRecursionEquation` — Steps 2 and 3 of Transfinite Recursion on On: approximation sethood, union inclusion, and global recursion equation F(A) = G(Restrict(F, A)) from witnessing approximations (Theorem)

- **Identifier:** `ThmTransfiniteRecursionEquation` (entry `3.96`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(g:Class)∀(F:Class)∀(A:Class)((TransfiniteApprox(G,g)—→((g set)∧(g⊆TransfiniteRec(G))))∧(((∀(B:Class)((B∈On)—→∃(h:Class)(TransfiniteApprox(G,h)∧((B∈Dom(h))∧((F(B)=h(B))∧(Restrict(F,B)=Restrict(h,B)))))))∧(A∈On))—→(F(A)=G(Restrict(F,A))))))`
- **Scheme of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((TransfiniteApprox([G@Class.Expression],[g@Class.Expression])—→(([g@Class.Expression] set)∧([g@Class.Expression]⊆TransfiniteRec([G@Class.Expression]))))∧(((∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈On)—→∃([h@Variable]:[Class@Type])(TransfiniteApprox([G@Class.Expression],[h@Class.Expression])∧(([B@Class.Expression]∈Dom([h@Class.Expression]))∧(([F@Class.Expression]([B@Class.Expression])=[h@Class.Expression]([B@Class.Expression]))∧(Restrict([F@Class.Expression],[B@Class.Expression])=Restrict([h@Class.Expression],[B@Class.Expression])))))))∧([A@Class.Expression]∈On))—→([F@Class.Expression]([A@Class.Expression])=[G@Class.Expression](Restrict([F@Class.Expression],[A@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (789 kernel proof nodes)`
- **Axioms Used:** `RulClassComprehension, AxmLeftInSound`
- **Definitions Used:** `DefTransfiniteApproximation, DefIff, DefSetFunction, DefIsSet, DefUnaryUnion, DefTransfiniteRecursionGraph, DefSubclass, DefClassEq`
- **Kernel Prf Nodes:** `789`
- **Kernel Note:** (1) Every G-approximation g is a set and a subclass of TransfiniteRec(G) = ⋃{g | TransfiniteApprox(G, g)}. (2) If every ordinal B has an approximation h with B ∈ Dom(h) that agrees with F at B and below B, then F(A) = G(Restrict(F, A)) for every A ∈ On.
- **Standalone Certificate:** [proofs/ThmTransfiniteRecursionEquation.html](proofs/ThmTransfiniteRecursionEquation.html)

### 3.97 `ThmTransfiniteRecursionUniqueness` — Step 4 of Transfinite Recursion on On: uniqueness of the transfinite recursion class-function (Theorem)

- **Identifier:** `ThmTransfiniteRecursionUniqueness` (entry `3.97`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(G:Class)∀(F:Class)∀(H:Class)∀(A:Class)((((∀(B:Class)∀(X:Class)(((B∈On)∧(X=Restrict(F,B)))—→(F(B)=G(X))))∧∀(B:Class)∀(X:Class)(((B∈On)∧(X=Restrict(H,B)))—→(H(B)=G(X))))∧((∀(z:Class)((F(pr1(z))=H(pr1(z)))—→((z∈F)←→(z∈H))))∧(A∈On)))—→((Restrict(F,A)=Restrict(H,A))∧(F(A)=H(A)))))`
- **Scheme of Types (Unicode):** `(∀([G@Variable]:[Class@Type])∀([F@Variable]:[Class@Type])∀([H@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])((((∀([B@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])((([B@Class.Expression]∈On)∧([X@Class.Expression]=Restrict([F@Class.Expression],[B@Class.Expression])))—→([F@Class.Expression]([B@Class.Expression])=[G@Class.Expression]([X@Class.Expression]))))∧∀([B@Variable]:[Class@Type])∀([X@Variable]:[Class@Type])((([B@Class.Expression]∈On)∧([X@Class.Expression]=Restrict([H@Class.Expression],[B@Class.Expression])))—→([H@Class.Expression]([B@Class.Expression])=[G@Class.Expression]([X@Class.Expression]))))∧((∀([z@Variable]:[Class@Type])(([F@Class.Expression](pr1([z@Class.Expression]))=[H@Class.Expression](pr1([z@Class.Expression])))—→(([z@Class.Expression]∈[F@Class.Expression])←→([z@Class.Expression]∈[H@Class.Expression]))))∧([A@Class.Expression]∈On)))—→((Restrict([F@Class.Expression],[A@Class.Expression])=Restrict([H@Class.Expression],[A@Class.Expression]))∧([F@Class.Expression]([A@Class.Expression])=[H@Class.Expression]([A@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (12773 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropVerum, AxmRegularity`
- **Definitions Used:** `DefIsSet, DefIff, DefClassOfOrdinals, DefOrdinalClass, DefTransitiveClass, DefSubclass, DefUniversalClass, DefPowerClass, DefDomainRestriction, DefClassEq`
- **Kernel Prf Nodes:** `12773`
- **Kernel Note:** Proved by ∈-induction (EpsIndAx) on the ordinals at which F and H agree: On is transitive, so agreement below A gives Restrict(F, A) = Restrict(H, A), and then F(A) = H(A).
- **Standalone Certificate:** [proofs/ThmTransfiniteRecursionUniqueness.html](proofs/ThmTransfiniteRecursionUniqueness.html)

### 3.98 `ThmVonNeumannHierarchyByTransfiniteRecursion` — Application of Transfinite Recursion on On: base-stage law and unfolding of VonNeumannStepG(f) = U_(B in A) P(V_B) (Theorem)

- **Identifier:** `ThmVonNeumannHierarchyByTransfiniteRecursion` (entry `3.98`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(f:Class)∀(V:Class)∀(A:Class)(((∀(B:Class)¬(B∈Dom(f)))—→(VonNeumannStepG(f)=∅))∧(((V(A)=VonNeumannStepG(f))∧((Dom(f)=A)∧∀(B:Class)((B∈A)—→(f(B)=V(B)))))—→((VonNeumannStepG(f)=⋃{Y|∃(B:Class)((B∈A)∧(Y=𝒫(V(B))))})∧(V(A)=⋃{Y|∃(B:Class)((B∈A)∧(Y=𝒫(V(B))))})))))`
- **Scheme of Types (Unicode):** `(∀([f@Variable]:[Class@Type])∀([V@Variable]:[Class@Type])∀([A@Variable]:[Class@Type])(((∀([B@Variable]:[Class@Type])¬([B@Class.Expression]∈Dom([f@Class.Expression])))—→(VonNeumannStepG([f@Class.Expression])=∅))∧((([V@Class.Expression]([A@Class.Expression])=VonNeumannStepG([f@Class.Expression]))∧((Dom([f@Class.Expression])=[A@Class.Expression])∧∀([B@Variable]:[Class@Type])(([B@Class.Expression]∈[A@Class.Expression])—→([f@Class.Expression]([B@Class.Expression])=[V@Class.Expression]([B@Class.Expression])))))—→((VonNeumannStepG([f@Class.Expression])=⋃{[Y@Class.Expression]|∃([B@Variable]:[Class@Type])(([B@Class.Expression]∈[A@Class.Expression])∧([Y@Class.Expression]=𝒫([V@Class.Expression]([B@Class.Expression]))))})∧([V@Class.Expression]([A@Class.Expression])=⋃{[Y@Class.Expression]|∃([B@Variable]:[Class@Type])(([B@Class.Expression]∈[A@Class.Expression])∧([Y@Class.Expression]=𝒫([V@Class.Expression]([B@Class.Expression]))))})))))`
- **Proof Term:** `PForaR_prf (...)  (10507 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropNegElim, AxmPropExFalso`
- **Definitions Used:** `DefVonNeumannStepGenerator, DefIff, DefUnaryUnion, DefSubclass, DefEmptySet, DefClassEq, DefPowerClass`
- **Kernel Prf Nodes:** `10507`
- **Kernel Note:** (1) VonNeumannStepG(f) = ∅ when Dom(f) is empty. (2) If Dom(f) = A, f agrees with V on A, and V(A) = VonNeumannStepG(f), then V(A) = ⋃{𝒫(V(B)) | B ∈ A}. The proof unfolds DefVonNeumannStepGenerator and uses P = Q —→ 𝒫(P) = 𝒫(Q).
- **Standalone Certificate:** [proofs/ThmVonNeumannHierarchyByTransfiniteRecursion.html](proofs/ThmVonNeumannHierarchyByTransfiniteRecursion.html)

### 3.100 `ThmUnion` — The union of a set is a set (Theorem)

- **Identifier:** `ThmUnion` (entry `3.100`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(x:Class)((x set)—→(⋃x set)))`
- **Scheme of Types (Unicode):** `(∀([x@Variable]:[Class@Type])(([x@Class.Expression] set)—→(⋃[x@Class.Expression] set)))`
- **Proof Term:** `PForaR_prf (...)  (475 kernel proof nodes)`
- **Axioms Used:** `AxmTarskiUniverses, AxmLeftInSound, RulClassComprehension, AxmHeredity`
- **Definitions Used:** `DefUnaryUnion, DefIff, DefGrothendieckUniverse, DefTransitiveClass, DefSubclass`
- **Kernel Prf Nodes:** `475`
- **Kernel Note:** Proved from Tarski's axiom (3.70): a set x lies in a universe u that is a set; u is transitive, so the union of x is a subclass of u, and a subclass of a set is a set (3.12 AxmHeredity). The kernel rule UnionSetAx remains only as an unused primitive. Azriel Levy derives the same statement without Tarski's axiom, from limitation of size, powerset, heredity and pairing (foundations/080_azriel_levi_union_thm.tex).
- **Standalone Certificate:** [proofs/ThmUnion.html](proofs/ThmUnion.html)

### 3.101 `RulOmnis` — Omnis: 𝘍 records every derivation (Inference Rule)

- **Identifier:** `RulOmnis` (entry `3.101`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(⟦𝛂⟧ ─── (𝘍,[]⊢𝛂))`
- **Scheme of Types (Unicode):** `(⟦[𝛂@Fm.Expression]⟧ ─── (𝘍,[]⊢[𝛂@Fm.Expression]))`
- **Proof Term:** `inference rule; kernel proof node: POmnis_prf (...)`
- **Kernel Note:** Kernel rule Omnis (POmnis_prf): from a derivation of (T, Γ ⊢ φ) in any theory T, derive (𝘍, [] ⊢ Holds(T, Γ ⊢ φ)). Shown for T = 𝘍 and Γ = []. It is the converse of Credo (3.72); both are rules, not implications inside 𝘍.
- **Standalone Certificate:** [proofs/RulOmnis.html](proofs/RulOmnis.html)

### 3.104 `ThmProjectionsOfPair` — Projections of a Dunaev pair: pr1((A, B)) = A and pr2((A, B)) = B (Theorem)

- **Identifier:** `ThmProjectionsOfPair` (entry `3.104`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(A:Class)∀(B:Class)((pr1((A,B))=A)∧(pr2((A,B))=B)))`
- **Scheme of Types (Unicode):** `(∀([A@Variable]:[Class@Type])∀([B@Variable]:[Class@Type])((pr1(([A@Class.Expression],[B@Class.Expression]))=[A@Class.Expression])∧(pr2(([A@Class.Expression],[B@Class.Expression]))=[B@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (80409 kernel proof nodes)`
- **Axioms Used:** `RulClassComprehension, AxmLeftInSound, AxmPropExFalso, AxmOmegaIsSet, AxmHeredity, PairSetAx, AxmPropVerum, AxmRightInSound, AxmPropNegElim, AxmRegularity`
- **Definitions Used:** `DefFirstProjection, DefIff, DefDunaevOrderedPair, DefBinaryUnion, DefEmptySet, DefSubclass, DefClassEq, DefUnorderedPair, DefSingletonSet, DefUniversalClass, DefPairfulClass, DefIsSet, DefPowerClass, DefSecondProjection`
- **Kernel Prf Nodes:** `80409`
- **Kernel Note:** Kernel proof thm_projections_of_pair (types/type_former_models.ML): unfold DefFirstProjection and DefSecondProjection, then apply 3.77 and 3.78. Holds for arbitrary classes A and B.
- **Standalone Certificate:** [proofs/ThmProjectionsOfPair.html](proofs/ThmProjectionsOfPair.html)

### 3.106 `ThmDependentSumPairs` — Pairs in Sigma(B): introduction of the Sigma-type and its converse (Theorem)

- **Identifier:** `ThmDependentSumPairs` (entry `3.106`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(x:Class)∀(y:Class)(((x∈Dom(B))∧(y∈B(x)))←→((x,y)∈Sigma(B))))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])((([x@Class.Expression]∈Dom([B@Class.Expression]))∧([y@Class.Expression]∈[B@Class.Expression]([x@Class.Expression])))←→(([x@Class.Expression],[y@Class.Expression])∈Sigma([B@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (1252590 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, PairSetAx, AxmRightInSound, AxmPropExFalso, AxmPropDisjElim, AxmTarskiUniverses, AxmHeredity, AxmExponent, AxmOmegaIsSet, AxmPropVerum, AxmPropNegElim, AxmRegularity, AxmPropExcludedMiddle`
- **Definitions Used:** `DefIsSet, DefIff, DefBinaryUnion, DefSubclass, DefClassEq, DefUnorderedPair, DefUnaryUnion, DefSingletonSet, DefPowerClass, DefInductiveClass, DefOmega, DefEmptySet, DefGrothendieckUniverse, DefTransitiveClass, DefDunaevOrderedPair, DefDependentSum, DefUniversalClass, DefPairfulClass, DefValueAtArg`
- **Kernel Prf Nodes:** `1252590`
- **Kernel Note:** Kernel proof thm_sigma_pair. (->) x and y are sets, so (x, y) is a set and lies in Sigma(B) with a := x, b := y. (
- **Standalone Certificate:** [proofs/ThmDependentSumPairs.html](proofs/ThmDependentSumPairs.html)

### 3.107 `ThmDependentSumProjections` — Projections out of Sigma(B): elimination and eta of the Sigma-type (Theorem)

- **Identifier:** `ThmDependentSumProjections` (entry `3.107`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(p:Class)((p∈Sigma(B))—→(((pr1(p)∈Dom(B))∧(pr2(p)∈B(pr1(p))))∧(p=(pr1(p),pr2(p))))))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([p@Variable]:[Class@Type])(([p@Class.Expression]∈Sigma([B@Class.Expression]))—→(((pr1([p@Class.Expression])∈Dom([B@Class.Expression]))∧(pr2([p@Class.Expression])∈[B@Class.Expression](pr1([p@Class.Expression]))))∧([p@Class.Expression]=(pr1([p@Class.Expression]),pr2([p@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (926123 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropExFalso, AxmOmegaIsSet, AxmHeredity, PairSetAx, AxmPropVerum, AxmRightInSound, AxmPropNegElim, AxmRegularity, AxmPropExcludedMiddle, AxmPropDisjElim`
- **Definitions Used:** `DefDependentSum, DefIff, DefSubclass, DefClassEq, DefFirstProjection, DefDunaevOrderedPair, DefBinaryUnion, DefEmptySet, DefUnorderedPair, DefSingletonSet, DefUniversalClass, DefPairfulClass, DefIsSet, DefPowerClass, DefSecondProjection, DefValueAtArg, DefUnaryUnion`
- **Kernel Prf Nodes:** `926123`
- **Kernel Note:** Kernel proof thm_sigma_proj. An element p of Sigma(B) is a pair (a, b); by ThmProjectionsOfPair pr1(p) = a and pr2(p) = b, so pr1(p) is in Dom(B), pr2(p) is in B(pr1(p)), and p = (pr1(p), pr2(p)). Beta of the Sigma-type is ThmProjectionsOfPair.
- **Standalone Certificate:** [proofs/ThmDependentSumProjections.html](proofs/ThmDependentSumProjections.html)

### 3.108 `ThmEvaluationAtUniquePair` — Value f(x) when (x, y) is the only pair in f with first coordinate x (Theorem)

- **Identifier:** `ThmEvaluationAtUniquePair` (entry `3.108`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(f:Class)∀(x:Class)∀(y:Class)((((x,y)∈f)∧((y set)∧∀(z:Class)(((x,z)∈f)—→(z=y))))—→(f(x)=y)))`
- **Scheme of Types (Unicode):** `(∀([f@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])(((([x@Class.Expression],[y@Class.Expression])∈[f@Class.Expression])∧(([y@Class.Expression] set)∧∀([z@Variable]:[Class@Type])((([x@Class.Expression],[z@Class.Expression])∈[f@Class.Expression])—→([z@Class.Expression]=[y@Class.Expression]))))—→([f@Class.Expression]([x@Class.Expression])=[y@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (1778 kernel proof nodes)`
- **Axioms Used:** `RulClassComprehension, AxmPropNegElim, AxmPropExFalso, AxmPropDisjElim, AxmLeftInSound`
- **Definitions Used:** `DefValueAtArg, DefClassEq, DefIff, DefSubclass, DefIsSet, DefUnaryUnion`
- **Kernel Prf Nodes:** `1778`
- **Kernel Note:** Kernel proof thm_eval_unique_pair. The condition of 3.25 DefValueAtArg holds with witness y (conditional law, derived from IfDef), so f(x) is the union of { s | (x, s) in f } = {y}, which is y. y must be a set: a proper class is not a member of { s | ... }.
- **Standalone Certificate:** [proofs/ThmEvaluationAtUniquePair.html](proofs/ThmEvaluationAtUniquePair.html)

### 3.110 `ThmDependentProductApplication` — Application of an element of Pi(B): elimination of the Pi-type (Theorem)

- **Identifier:** `ThmDependentProductApplication` (entry `3.110`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(f:Class)∀(x:Class)(((f∈Pi(B))∧(x∈Dom(B)))—→(((x,f(x))∈f)∧(f(x)∈B(x)))))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])((([f@Class.Expression]∈Pi([B@Class.Expression]))∧([x@Class.Expression]∈Dom([B@Class.Expression])))—→((([x@Class.Expression],[f@Class.Expression]([x@Class.Expression]))∈[f@Class.Expression])∧([f@Class.Expression]([x@Class.Expression])∈[B@Class.Expression]([x@Class.Expression])))))`
- **Proof Term:** `PForaR_prf (...)  (6284303 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, PairSetAx, AxmRightInSound, AxmPropExFalso, AxmPropDisjElim, AxmTarskiUniverses, AxmHeredity, AxmExponent, AxmOmegaIsSet, AxmPropVerum, AxmPropNegElim, AxmRegularity, AxmPropExcludedMiddle`
- **Definitions Used:** `DefDependentProduct, DefIff, DefSubclass, DefIsSet, DefBinaryUnion, DefClassEq, DefUnorderedPair, DefUnaryUnion, DefSingletonSet, DefPowerClass, DefInductiveClass, DefOmega, DefEmptySet, DefGrothendieckUniverse, DefTransitiveClass, DefDunaevOrderedPair, DefDependentSum, DefUniversalClass, DefPairfulClass, DefValueAtArg`
- **Kernel Prf Nodes:** `6284303`
- **Kernel Note:** Kernel proof thm_pi_app. For x in Dom(B), totality gives a pair (x, y) in f; f ⊆ Sigma(B) gives y in B(x); single-valuedness and ThmEvaluationAtUniquePair give f(x) = y.
- **Standalone Certificate:** [proofs/ThmDependentProductApplication.html](proofs/ThmDependentProductApplication.html)

### 3.111 `ThmDependentProductLambda` — Lambda abstraction into Pi(B) and beta: introduction and computation of the Pi-type (Theorem)

- **Identifier:** `ThmDependentProductLambda` (entry `3.111`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(t:Class)(((t set)∧((∀(x:Class)((x∈Dom(B))—→∃(y:Class)(((x,y)∈t)∧(y∈B(x)))))∧∀(x:Class)∀(y:Class)∀(z:Class)((((x,y)∈t)∧((x,z)∈t))—→(y=z))))—→(((t∩Sigma(B))∈Pi(B))∧∀(x:Class)((x∈Dom(B))—→((t∩Sigma(B))(x)=t(x))))))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([t@Variable]:[Class@Type])((([t@Class.Expression] set)∧((∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))—→∃([y@Variable]:[Class@Type])((([x@Class.Expression],[y@Class.Expression])∈[t@Class.Expression])∧([y@Class.Expression]∈[B@Class.Expression]([x@Class.Expression])))))∧∀([x@Variable]:[Class@Type])∀([y@Variable]:[Class@Type])∀([z@Variable]:[Class@Type])(((([x@Class.Expression],[y@Class.Expression])∈[t@Class.Expression])∧(([x@Class.Expression],[z@Class.Expression])∈[t@Class.Expression]))—→([y@Class.Expression]=[z@Class.Expression]))))—→((([t@Class.Expression]∩Sigma([B@Class.Expression]))∈Pi([B@Class.Expression]))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))—→(([t@Class.Expression]∩Sigma([B@Class.Expression]))([x@Class.Expression])=[t@Class.Expression]([x@Class.Expression]))))))`
- **Proof Term:** `PForaR_prf (...)  (3764493 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmHeredity, PairSetAx, AxmRightInSound, AxmPropExFalso, AxmPropDisjElim, AxmTarskiUniverses, AxmExponent, AxmOmegaIsSet, AxmPropVerum, AxmPropNegElim, AxmRegularity, AxmPropExcludedMiddle`
- **Definitions Used:** `DefBinaryIntersection, DefIff, DefSubclass, DefIsSet, DefBinaryUnion, DefClassEq, DefUnorderedPair, DefUnaryUnion, DefSingletonSet, DefPowerClass, DefInductiveClass, DefOmega, DefEmptySet, DefGrothendieckUniverse, DefTransitiveClass, DefDunaevOrderedPair, DefDependentSum, DefUniversalClass, DefPairfulClass, DefValueAtArg, DefDependentProduct`
- **Kernel Prf Nodes:** `3764493`
- **Kernel Note:** Kernel proof thm_pi_lambda. The abstraction of a set graph t is t ∩ Sigma(B): it is a set (3.12 AxmHeredity, as a subclass of t), it lies in Sigma(B), and it keeps exactly one value for each x in Dom(B). Beta: both (t ∩ Sigma(B))(x) and t(x) equal the unique y (ThmEvaluationAtUniquePair). The graph t is given as a set; building it from an operation on Dom(B) needs Replacement, which is not yet a library theorem.
- **Standalone Certificate:** [proofs/ThmDependentProductLambda.html](proofs/ThmDependentProductLambda.html)

### 3.112 `ThmDependentProductExtensionality` — Extensionality of Pi(B): eta of the Pi-type (Theorem)

- **Identifier:** `ThmDependentProductExtensionality` (entry `3.112`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(f:Class)∀(g:Class)((((f∈Pi(B))∧(g∈Pi(B)))∧∀(x:Class)((x∈Dom(B))—→(f(x)=g(x))))—→(f=g)))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])∀([g@Variable]:[Class@Type])(((([f@Class.Expression]∈Pi([B@Class.Expression]))∧([g@Class.Expression]∈Pi([B@Class.Expression])))∧∀([x@Variable]:[Class@Type])(([x@Class.Expression]∈Dom([B@Class.Expression]))—→([f@Class.Expression]([x@Class.Expression])=[g@Class.Expression]([x@Class.Expression]))))—→([f@Class.Expression]=[g@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (12603389 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, PairSetAx, AxmRightInSound, AxmPropExFalso, AxmPropDisjElim, AxmTarskiUniverses, AxmHeredity, AxmExponent, AxmOmegaIsSet, AxmPropVerum, AxmPropNegElim, AxmRegularity, AxmPropExcludedMiddle`
- **Definitions Used:** `DefDependentProduct, DefIff, DefSubclass, DefDependentSum, DefIsSet, DefBinaryUnion, DefClassEq, DefUnorderedPair, DefUnaryUnion, DefSingletonSet, DefPowerClass, DefInductiveClass, DefOmega, DefEmptySet, DefGrothendieckUniverse, DefTransitiveClass, DefDunaevOrderedPair, DefUniversalClass, DefPairfulClass, DefValueAtArg`
- **Kernel Prf Nodes:** `12603389`
- **Kernel Note:** Kernel proof thm_pi_ext. Every element of f in Pi(B) is a pair (a, b) with b = f(a) = g(a), and (a, g(a)) is in g (ThmDependentProductApplication), so f ⊆ g; symmetrically g ⊆ f. With ThmDependentProductLambda this gives eta: f equals the abstraction of its own values.
- **Standalone Certificate:** [proofs/ThmDependentProductExtensionality.html](proofs/ThmDependentProductExtensionality.html)

### 3.116 `ThmWTypeIntroduction` — Trees (a, f) are in WType(B): introduction of the W-type (sup) (Theorem)

- **Identifier:** `ThmWTypeIntroduction` (entry `3.116`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(a:Class)∀(f:Class)(((a∈Dom(B))∧(f∈Arrow(B(a),WType(B))))—→((a,f)∈WType(B))))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([a@Variable]:[Class@Type])∀([f@Variable]:[Class@Type])((([a@Class.Expression]∈Dom([B@Class.Expression]))∧([f@Class.Expression]∈Arrow([B@Class.Expression]([a@Class.Expression]),WType([B@Class.Expression]))))—→(([a@Class.Expression],[f@Class.Expression])∈WType([B@Class.Expression]))))`
- **Proof Term:** `PForaR_prf (...)  (229739 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, PairSetAx, AxmRightInSound, AxmPropExFalso, AxmPropDisjElim, AxmTarskiUniverses, AxmHeredity, AxmExponent`
- **Definitions Used:** `DefIsSet, DefIff, DefBinaryUnion, DefSubclass, DefClassEq, DefUnorderedPair, DefUnaryUnion, DefSingletonSet, DefPowerClass, DefInductiveClass, DefOmega, DefEmptySet, DefGrothendieckUniverse, DefTransitiveClass, DefDunaevOrderedPair, DefFunctionSpace, DefWType, DefWClosed`
- **Kernel Prf Nodes:** `229739`
- **Kernel Note:** Kernel proof thm_w_intro. (a, f) is a set (Dunaev pair of sets). For any WClosed class X, WType(B) ⊆ X, so f is also a set function from B(a) into X, and closure of X gives (a, f) in X. Hence WType(B) itself is WClosed.
- **Standalone Certificate:** [proofs/ThmWTypeIntroduction.html](proofs/ThmWTypeIntroduction.html)

### 3.117 `ThmWTypeInduction` — Induction over WType(B): elimination of the W-type into propositions (Theorem)

- **Identifier:** `ThmWTypeInduction` (entry `3.117`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(P:Class)(WClosed(B,P)—→(WType(B)⊆P)))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([P@Variable]:[Class@Type])(WClosed([B@Class.Expression],[P@Class.Expression])—→(WType([B@Class.Expression])⊆[P@Class.Expression])))`
- **Proof Term:** `PForaR_prf (...)  (196 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension`
- **Definitions Used:** `DefWType, DefIff, DefSubclass`
- **Kernel Prf Nodes:** `196`
- **Kernel Note:** Kernel proof thm_w_induction: unfold DefWType. A property P that holds of (a, f) whenever f maps the branches of a into P holds of every element of WType(B). The recursion rule with its computation equation is not yet formalised (it needs founded class recursion beyond On).
- **Standalone Certificate:** [proofs/ThmWTypeInduction.html](proofs/ThmWTypeInduction.html)

### 3.118 `ThmWTypeInversion` — Every element of WType(B) is a tree (a, f): inversion of the W-type (Theorem)

- **Identifier:** `ThmWTypeInversion` (entry `3.118`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `(∀(B:Class)∀(w:Class)((w∈WType(B))—→∃(a:Class)∃(f:Class)((w=(a,f))∧((a∈Dom(B))∧(f∈Arrow(B(a),WType(B)))))))`
- **Scheme of Types (Unicode):** `(∀([B@Variable]:[Class@Type])∀([w@Variable]:[Class@Type])(([w@Class.Expression]∈WType([B@Class.Expression]))—→∃([a@Variable]:[Class@Type])∃([f@Variable]:[Class@Type])(([w@Class.Expression]=([a@Class.Expression],[f@Class.Expression]))∧(([a@Class.Expression]∈Dom([B@Class.Expression]))∧([f@Class.Expression]∈Arrow([B@Class.Expression]([a@Class.Expression]),WType([B@Class.Expression])))))))`
- **Proof Term:** `PForaR_prf (...)  (462521 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, PairSetAx, AxmRightInSound, AxmPropExFalso, AxmPropDisjElim, AxmTarskiUniverses, AxmHeredity, AxmExponent`
- **Definitions Used:** `DefFunctionSpace, DefIff, DefSubclass, DefIsSet, DefBinaryUnion, DefClassEq, DefUnorderedPair, DefUnaryUnion, DefSingletonSet, DefPowerClass, DefInductiveClass, DefOmega, DefEmptySet, DefGrothendieckUniverse, DefTransitiveClass, DefDunaevOrderedPair, DefWType, DefWClosed`
- **Kernel Prf Nodes:** `462521`
- **Kernel Note:** Kernel proof thm_w_inversion. The class Q of elements of WType(B) that have the stated form is WClosed (by ThmWTypeIntroduction), so WType(B) ⊆ Q by ThmWTypeInduction. Injectivity of the tree constructor (a, f) is injectivity of the Dunaev pair (3.77, 3.78).
- **Standalone Certificate:** [proofs/ThmWTypeInversion.html](proofs/ThmWTypeInversion.html)

### 3.119 `RulGlobalChoice` — Global choice: ε chooses a set (Inference Rule)

- **Identifier:** `RulGlobalChoice` (entry `3.119`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `((∃(x:Class)((x set)∧⟦𝛗⟧))—→(εx.⟦𝛗⟧∈{x|⟦𝛗⟧}))`
- **Scheme of Types (Unicode):** `((∃([x@Variable]:[Class@Type])(([x@Class.Expression] set)∧⟦[𝛗@Fm.Expression]⟧))—→(ε[x@Class.Expression].⟦[𝛗@Fm.Expression]⟧∈{[x@Class.Expression]|⟦[𝛗@Fm.Expression]⟧}))`
- **Proof Term:** `inference rule; kernel proof node: PEpsChoiceAx_prf`
- **Kernel Note:** Kernel rule EpsChoiceAx (PEpsChoiceAx_prf), a schema over object-level formulas φ: if some set satisfies φ, then εx.φ is such a set (a member of {x | φ} is a set satisfying φ, by 3.01). Nothing is said when no set satisfies φ. This is global choice for sets, as in Kelley's and Morse's systems; it gives a well-ordering of all sets. It is part of the core.
- **Standalone Certificate:** [proofs/RulGlobalChoice.html](proofs/RulGlobalChoice.html)

### 3.120 `RulInT` — InT: a derivation without reflection is a derivation in 𝘛 (WIP, quarantined: #8195) (Inference Rule)

- **Identifier:** `RulInT` (entry `3.120`, kind: `Inference Rule`, status: `Quarantined (WIP, #8195: the kernel refuses this rule)`)
- **Formula (Unicode):** `((𝘍,[]⊢𝛂) ─── (𝘛,[]⊢𝛂))`
- **Scheme of Types (Unicode):** `((𝘍,[]⊢[𝛂@Fm.Expression]) ─── (𝘛,[]⊢[𝛂@Fm.Expression]))`
- **Proof Term:** `(no kernel proof term linked yet)`
- **Side Condition:** `premise derived without Omnis (3.101), Credo (3.72), an unchecked general definition`
- **Kernel Note:** WIP, quarantined (#8195): the kernel refuses InT until its side condition is settled; it may also have to exclude rules other than Omnis and Credo. Kernel rule InT (PInT_prf): from (𝘍, Γ ⊢ φ), derived as the side condition says, derive (𝘛, Γ ⊢ φ). 𝘛 is the recursively axiomatised, incomplete theory; 𝘍 is its complete extension, the theory of the intended model. The axioms, definitions and logical rules belong to 𝘛; only Omnis and Credo are specific to 𝘍. The kernel checks the whole proof of the premise.
- **Standalone Certificate:** [proofs/RulInT.html](proofs/RulInT.html)

### 3.121 `RulDescriptionBinder` — Definite description: ιx.φ is the unique class satisfying φ (Inference Rule)

- **Identifier:** `RulDescriptionBinder` (entry `3.121`, kind: `Inference Rule`, status: `Primitive / Derived Rule (Kernel)`)
- **Formula (Unicode):** `(ιx.P={z|(∃!(x:Class)P)∧∃(x:Class)(P∧(z∈x))})`
- **Scheme of Types (Unicode):** `(ι[x@Class.Expression].[P@Fm]={[z@Class.Expression]|(∃!([x@Variable]:[Class@Type])[P@Fm])∧∃([x@Variable]:[Class@Type])([P@Fm]∧([z@Class.Expression]∈[x@Class.Expression]))})`
- **Proof Term:** `inference rule; kernel proof node: PBinderDef_prf`
- **Kernel Note:** The binder definition DefDescription of the binder symbol Description, used through the kernel rule BinderDef (PBinderDef_prf) for any object-level body φ (Quine's definition). P stands for the body. If exactly one class satisfies φ, then ιx.φ is that class, also when it is a proper class; otherwise it is the empty class. It does not use choice.
- **Standalone Certificate:** [proofs/RulDescriptionBinder.html](proofs/RulDescriptionBinder.html)

## 4. Metalogical Laws (4.01-4.08) (4.01-4.08)

Explicit substitution, context encoding, co-necessitation, uniqueness quantifiers, and reflected comprehension.

### 4.08 `ThmReducedVarSubstLaws` — Hit, miss, self and diagonal laws of SubstVar(t, x, v) (Theorem)

- **Identifier:** `ThmReducedVarSubstLaws` (entry `4.08`, kind: `Theorem`, status: `Verified`)
- **Formula (Unicode):** `((∀(t:Class)∀(x:Class)∀(v:Class)(((v=x)—→(SubstVar(t,x,v)=t))∧((¬(v=x))—→(SubstVar(t,x,v)=v))))∧((∀(x:Class)∀(v:Class)(SubstVar(x,x,v)=v))∧∀(a:Class)∀(x:Class)(SubstVar(a,x,x)=a)))`
- **Scheme of Types (Unicode):** `((∀([t@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])∀([v@Variable]:[Class@Type])((([v@Class.Expression]=[x@Class.Expression])—→(SubstVar([t@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[t@Class.Expression]))∧((¬([v@Class.Expression]=[x@Class.Expression]))—→(SubstVar([t@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[v@Class.Expression]))))∧((∀([x@Variable]:[Class@Type])∀([v@Variable]:[Class@Type])(SubstVar([x@Class.Expression],[x@Class.Expression],[v@Class.Expression])=[v@Class.Expression]))∧∀([a@Variable]:[Class@Type])∀([x@Variable]:[Class@Type])(SubstVar([a@Class.Expression],[x@Class.Expression],[x@Class.Expression])=[a@Class.Expression])))`
- **Proof Term:** `PAndR_prf (..., ...)  (2069 kernel proof nodes)`
- **Axioms Used:** `AxmLeftInSound, RulClassComprehension, AxmPropNegElim, AxmPropExFalso, AxmPropExcludedMiddle`
- **Definitions Used:** `DefReducedVarSubst, DefIff, DefSubclass, DefIsSet, DefClassEq`
- **Kernel Prf Nodes:** `2069`
- **Kernel Note:** Kernel theorem thm_reduced_var_subst_laws, for arbitrary classes: the hit law (v = x) -> (SubstVar(t, x, v) = t), the miss law (~(v = x)) -> (SubstVar(t, x, v) = v), SubstVar(x, x, v) = v and SubstVar(a, x, x) = a.
- **Standalone Certificate:** [proofs/ThmReducedVarSubstLaws.html](proofs/ThmReducedVarSubstLaws.html)

## 5. Incompleteness-Related Statements (5.01-5.02) (5.01-5.02)

Formalized Löb's theorem and Gödel's second incompleteness theorem.

### 5.01 `ThmLoeb` — Löb's theorem (Theorem)

- **Identifier:** `ThmLoeb` (entry `5.01`, kind: `Theorem`, status: `Postulated (Unchecked Kernel Schema, Not Derived)`)
- **Formula (Unicode):** `(∀(𝛗:Fm)(𝘌,[]⊢‹(𝘛,[]⊢‹(𝘛,[]⊢‹⟦𝛗⟧›)—→⟦𝛗⟧›)—→(𝘛,[]⊢‹⟦𝛗⟧›)›))`
- **Scheme of Types (Unicode):** `(∀([𝛗@Variable]:[Fm@Type])(𝘌,[]⊢‹(𝘛,[]⊢‹(𝘛,[]⊢‹⟦[𝛗@Fm.Expression]⟧›)—→⟦[𝛗@Fm.Expression]⟧›)—→(𝘛,[]⊢‹⟦[𝛗@Fm.Expression]⟧›)›))`
- **Proof Term:** `PMP_prf (..., ...)  (16 kernel proof nodes)`
- **Axioms Used:** `AxmPropFrege, AxmPropWeakening, AxmPropVerum`
- **Definitions Used:** `ThmLoeb (this entry)`
- **Kernel Prf Nodes:** `16`
- **Kernel Note:** Not derived: the kernel accepts this statement as an unchecked postulate of the same name, and every entry that uses it shows Depends on Unchecked. 𝘌 ∈ {IΣ₁, PA, 𝘛, NBG, MK} is an unspecified elementary metatheory that proves the derivability conditions D1-D3 for the r.e. base theory 𝘛. D3 (formalised Σ₁-completeness, ψ —→ Pr_𝘛(⌜ψ⌝)) needs Σ₁-induction and is not provable in Robinson's Q (Hájek & Pudlák 1993; Bezboruah & Shepherdson 1976; Boolos 1993). An informal outline, not connected to the kernel, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/ThmLoeb.html](proofs/ThmLoeb.html)

### 5.02 `ThmSecondIncompleteness` — Gödel's second incompleteness theorem (Theorem)

- **Identifier:** `ThmSecondIncompleteness` (entry `5.02`, kind: `Theorem`, status: `Postulated (Unchecked Kernel Schema, Not Derived) (Depends on Unchecked: ThmLoeb)`)
- **Formula (Unicode):** `(𝘌,[]⊢‹(¬(𝘛,[]⊢‹⊥›))—→¬(𝘛,[]⊢‹¬(𝘛,[]⊢‹⊥›)›)›)`
- **Scheme of Types (Unicode):** `(𝘌,[]⊢‹(¬(𝘛,[]⊢‹⊥›))—→¬(𝘛,[]⊢‹¬(𝘛,[]⊢‹⊥›)›)›)`
- **Proof Term:** `PMP_prf (..., ...)  (16 kernel proof nodes)`
- **Axioms Used:** `AxmPropNegElim, AxmPropNegIntro, AxmPropWeakening, AxmPropFrege`
- **Definitions Used:** `ThmSecondIncompleteness (this entry), ThmLoeb`
- **Kernel Prf Nodes:** `16`
- **Kernel Note:** Not derived: the kernel accepts this statement as an unchecked postulate of the same name, and it depends on 5.01. It is about the r.e. base theory 𝘛 and is stated in the elementary metatheory 𝘌 of 5.01; it does not apply to 𝘍, which is not r.e. An informal outline, not connected to the kernel, is in archive/incompleteness_toy_illustration_2026-12-04.ML.
- **Standalone Certificate:** [proofs/ThmSecondIncompleteness.html](proofs/ThmSecondIncompleteness.html)

