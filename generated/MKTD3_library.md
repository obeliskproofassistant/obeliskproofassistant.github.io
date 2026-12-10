<!-- AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND.
     Source files: set_theory_prover/program/dependent_syntax.ML,
                   set_theory_prover/program/dependent_eval.ML,
                   set_theory_prover/program/dependent_typechecker.ML,
                   set_theory_prover/program/verified_theorems.ML
     Generator:    set_theory_prover/program/MKTD3_html_generator.ML
     Regenerate:   cd /botworkspace/set_theory_prover/program && poly -q --use MKTD3_html_generator.ML
-->

# MKTD3 library

Agent-friendly Markdown edition generated directly from `set_theory_prover/program/verified_theorems.ML` via `MKTD3_html_generator.ML` for **MKTD3**.

- **At generation time:** 227/227 Mechanically Type-Checked Records (202 Derived Theorems, 18 Conservative Definitions, 7 Irreducible MK/NBG Axioms).
- **Machine-Readable JSON Database:** [MKTD3_library.json](MKTD3_library.json)
- **MKTD1: all entries (Markdown):** [MKTD1_entries.md](MKTD1_entries.md)

### NBG-001 `thm_a01` (Derived)

- **Identifier:** `thm_a01` (`NBG-001`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), (A → (B → A))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), (A -> (B -> A))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(a:A). (λ(b:B). a))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-002 `thm_a02` (Derived)

- **Identifier:** `thm_a02` (`NBG-002`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), Π(C:Prop), ((A → (B → C)) → ((A → B) → (A → C)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), Pi(C:Prop), ((A -> (B -> C)) -> ((A -> B) -> (A -> C)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(C:Prop). (λ(f:(A → (B → C))). (λ(g:(A → B)). (λ(x:A). ((f x) (g x))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-003 `thm_a03` (Derived)

- **Identifier:** `thm_a03` (`NBG-003`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A × B) → A)`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A * B) -> A)`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(p:(A × B)). fst(p)))) ≡ (λ(A:Prop). (λ(B:Prop). fst))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-004 `thm_a04` (Derived)

- **Identifier:** `thm_a04` (`NBG-004`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A × B) → B)`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A * B) -> B)`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(p:(A × B)). snd(p))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-005 `thm_a05` (Derived)

- **Identifier:** `thm_a05` (`NBG-005`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), (A → (B → (A × B)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), (A -> (B -> (A * B)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(a:A). (λ(b:B). ⟨a, b⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-006 `thm_a06` (Derived)

- **Identifier:** `thm_a06` (`NBG-006`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), (A → Π(C:Prop), ((A → C) → ((B → C) → C)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), (A -> Pi(C:Prop), ((A -> C) -> ((B -> C) -> C)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(a:A). (λ(C:Prop). (λ(fa:(A → C)). (λ(fb:(B → C)). (fa a)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-007 `thm_a07` (Derived)

- **Identifier:** `thm_a07` (`NBG-007`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), (B → Π(C:Prop), ((A → C) → ((B → C) → C)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), (B -> Pi(C:Prop), ((A -> C) -> ((B -> C) -> C)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(b:B). (λ(C:Prop). (λ(fa:(A → C)). (λ(fb:(B → C)). (fb b)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-008 `thm_a08` (Derived)

- **Identifier:** `thm_a08` (`NBG-008`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), Π(C:Prop), ((A → C) → ((B → C) → ((Π(D:Prop), ((A → D) → ((B → D) → D))) → C)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), Pi(C:Prop), ((A -> C) -> ((B -> C) -> ((Pi(D:Prop), ((A -> D) -> ((B -> D) -> D))) -> C)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(C:Prop). (λ(fa:(A → C)). (λ(fb:(B → C)). (λ(disj:Π(D:Prop), ((A → D) → ((B → D) → D))). (((disj C) fa) fb)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-009 `thm_a09` (Derived)

- **Identifier:** `thm_a09` (`NBG-009`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A → B) → ((A → (B → 𝟘)) → (A → 𝟘)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A -> B) -> ((A -> (B -> Void)) -> (A -> Void)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(f:(A → B)). (λ(g:(A → (B → 𝟘))). (λ(a:A). ((g a) (f a)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-010 `thm_a10` (Derived)

- **Identifier:** `thm_a10` (`NBG-010`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), (((A → 𝟘) → 𝟘) → A)`
- **Statement (ASCII):** `Pi(A:Prop), (((A -> Void) -> Void) -> A)`
- **Proof Term:** `(λ(A:Prop). (λ(dneg:((A → 𝟘) → 𝟘)). pst_dneg_elim(A, dneg)))`
- **Axioms Used:** `pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-011 `thm_a11` (Derived)

- **Identifier:** `thm_a11` (`NBG-011`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), (𝟘 → A)`
- **Statement (ASCII):** `Pi(A:Prop), (Void -> A)`
- **Proof Term:** `(λ(A:Prop). (λ(falsum:𝟘). pst_false_elim(A, falsum)))`
- **Axioms Used:** `pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-012 `thm_a12` (Derived)

- **Identifier:** `thm_a12` (`NBG-012`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), (((A → B) → A) → A)`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), (((A -> B) -> A) -> A)`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(h:((A → B) → A)). (pst_peirce(A, B) h))))`
- **Axioms Used:** `pst_peirce`
- **Definitions Used:** `(none)`

### NBG-013 `thm_identity` (Derived)

- **Identifier:** `thm_identity` (`NBG-013`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), (A → A)`
- **Statement (ASCII):** `Pi(A:Prop), (A -> A)`
- **Proof Term:** `(λ(A:Prop). (λ(x:A). x))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-014 `thm_modus_ponens` (Derived)

- **Identifier:** `thm_modus_ponens` (`NBG-014`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A → B) → (A → B))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A -> B) -> (A -> B))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(f:(A → B)). (λ(a:A). (f a)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-015 `thm_transitivity` (Derived)

- **Identifier:** `thm_transitivity` (`NBG-015`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), Π(C:Prop), ((A → B) → ((B → C) → (A → C)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), Pi(C:Prop), ((A -> B) -> ((B -> C) -> (A -> C)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(C:Prop). (λ(f:(A → B)). (λ(g:(B → C)). (λ(a:A). (g (f a))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-016 `thm_and_comm` (Derived)

- **Identifier:** `thm_and_comm` (`NBG-016`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A × B) → (B × A))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A * B) -> (B * A))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(p:(A × B)). ⟨snd(p), fst(p)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-017 `thm_contraposition` (Derived)

- **Identifier:** `thm_contraposition` (`NBG-017`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A → B) → ((B → 𝟘) → (A → 𝟘)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A -> B) -> ((B -> Void) -> (A -> Void)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(f:(A → B)). (λ(nb:(B → 𝟘)). (λ(a:A). (nb (f a)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-018 `thm_d01` (Derived)

- **Identifier:** `thm_d01` (`NBG-018`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:(Class → Prop)), ((Π(x:Class), (A → (B x))) → (A → Π(x:Class), (B x)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:(Class -> Prop)), ((Pi(x:Class), (A -> (B x))) -> (A -> Pi(x:Class), (B x)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:(Class → Prop)). (λ(h:Π(x:Class), (A → (B x))). (λ(a:A). (λ(x:Class). ((h x) a))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-019 `thm_forall_inst` (Derived)

- **Identifier:** `thm_forall_inst` (`NBG-019`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:(Class → Prop)), Π(c:Class), ((Π(x:Class), (B x)) → (B c))`
- **Statement (ASCII):** `Pi(B:(Class -> Prop)), Pi(c:Class), ((Pi(x:Class), (B x)) -> (B c))`
- **Proof Term:** `(λ(B:(Class → Prop)). (λ(c:Class). (λ(h:Π(x:Class), (B x)). (h c))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-020 `thm_exists_intro` (Derived)

- **Identifier:** `thm_exists_intro` (`NBG-020`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:(Class → Prop)), Π(c:Class), ((B c) → Π(C:Prop), ((Π(x:Class), ((B x) → C)) → C))`
- **Statement (ASCII):** `Pi(B:(Class -> Prop)), Pi(c:Class), ((B c) -> Pi(C:Prop), ((Pi(x:Class), ((B x) -> C)) -> C))`
- **Proof Term:** `(λ(B:(Class → Prop)). (λ(c:Class). (λ(witness:(B c)). (λ(C:Prop). (λ(k:Π(x:Class), ((B x) → C)). ((k c) witness))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-021 `def_is_set` (Definitional)

- **Identifier:** `def_is_set` (`NBG-021`, kind: `Definitional`)
- **Statement (Unicode):** `Π(X:Class), (set(X) ↔ (Π(C:Prop), ((Π(Y:Class), ((X ∈ Y) → C)) → C)))`
- **Statement (ASCII):** `Pi(X:Class), (set(X) <-> (Pi(C:Prop), ((Pi(Y:Class), ((X in Y) -> C)) -> C)))`
- **Proof Term:** `(λ(X:Class). ⟨(λ(h:set(X)). let res:Π(C:Prop), ((Π(Y:Class), ((X ∈ Y) → C)) → C) = h in res), (λ(h:Π(C:Prop), ((Π(Y:Class), ((X ∈ Y) → C)) → C)). let res:set(X) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-022 `def_is_proper` (Definitional)

- **Identifier:** `def_is_proper` (`NBG-022`, kind: `Definitional`)
- **Statement (Unicode):** `Π(K:Class), (proper(K) ↔ (set(K) → 𝟘))`
- **Statement (ASCII):** `Pi(K:Class), (proper(K) <-> (set(K) -> Void))`
- **Proof Term:** `(λ(K:Class). ⟨(λ(h:proper(K)). let res:(set(K) → 𝟘) = h in res), (λ(h:(set(K) → 𝟘)). let res:proper(K) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-023 `def_empty_set` (Definitional)

- **Identifier:** `def_empty_set` (`NBG-023`, kind: `Definitional`)
- **Statement (Unicode):** `Π(X:Class), ((X = ∅) ↔ (Π(z:Class), ((z ∈ X) → 𝟘)))`
- **Statement (ASCII):** `Pi(X:Class), ((X = EmptySet) <-> (Pi(z:Class), ((z in X) -> Void)))`
- **Proof Term:** `(λ(X:Class). ⟨(λ(hEq:(X = ∅)). (λ(z:Class). (λ(hzX:(z ∈ X)). pst_empty_no_elements(z, ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) ∅) hEq) hzX))))), (λ(hNoElts:Π(z:Class), ((z ∈ X) → 𝟘)). (axm_extensionality(X, ∅) (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). pst_false_elim((z ∈ ∅), ((hNoElts z) hzX))), (λ(hzE:(z ∈ ∅)). pst_false_elim((z ∈ X), pst_empty_no_elements(z, hzE)))⟩)))⟩)`
- **Axioms Used:** `pst_empty_no_elements, axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-024 `def_universal_class` (Definitional)

- **Identifier:** `def_universal_class` (`NBG-024`, kind: `Definitional`)
- **Statement (Unicode):** `Π(X:Class), ((X = V) ↔ (Π(z:Class), ((z ∈ X) ↔ set(z))))`
- **Statement (ASCII):** `Pi(X:Class), ((X = V) <-> (Pi(z:Class), ((z in X) <-> set(z))))`
- **Proof Term:** `(λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩)`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-025 `def_subclass` (Definitional)

- **Identifier:** `def_subclass` (`NBG-025`, kind: `Definitional`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), ((X ⊆ Y) ↔ (Π(z:Class), ((z ∈ X) → (z ∈ Y))))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), ((X c= Y) <-> (Pi(z:Class), ((z in X) -> (z in Y))))`
- **Proof Term:** `(λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-026 `thm_emptyset_is_subclass` (Derived)

- **Identifier:** `thm_emptyset_is_subclass` (`NBG-026`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), Π(z:Class), ((z ∈ ∅) → (z ∈ X))`
- **Statement (ASCII):** `Pi(X:Class), Pi(z:Class), ((z in EmptySet) -> (z in X))`
- **Proof Term:** `(λ(X:Class). (λ(z:Class). (λ(h:(z ∈ ∅)). pst_false_elim((z ∈ X), pst_empty_no_elements(z, h)))))`
- **Axioms Used:** `pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-027 `axm_extensionality` (Axiomatic)

- **Identifier:** `axm_extensionality` (`NBG-027`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), ((Π(z:Class), ((z ∈ X) ↔ (z ∈ Y))) → (X = Y))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), ((Pi(z:Class), ((z in X) <-> (z in Y))) -> (X = Y))`
- **Proof Term:** `axm_extensionality`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-028 `axm_heredity` (Axiomatic)

- **Identifier:** `axm_heredity` (`NBG-028`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (((A ⊆ B) × set(B)) → set(A))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (((A c= B) * set(B)) -> set(A))`
- **Proof Term:** `axm_heredity`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-029 `axm_exponent` (Axiomatic)

- **Identifier:** `axm_exponent` (`NBG-029`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(x:Class), (set(x) → set(𝒫(x)))`
- **Statement (ASCII):** `Pi(x:Class), (set(x) -> set(Power(x)))`
- **Proof Term:** `axm_exponent`
- **Axioms Used:** `axm_exponent`
- **Definitions Used:** `(none)`

### NBG-030 `axm_regularity` (Axiomatic)

- **Identifier:** `axm_regularity` (`NBG-030`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(X:Class), ((𝒫(X) ⊆ X) → (V ⊆ X))`
- **Statement (ASCII):** `Pi(X:Class), ((Power(X) c= X) -> (V c= X))`
- **Proof Term:** `axm_regularity`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-031 `def_ord` (Definitional)

- **Identifier:** `def_ord` (`NBG-031`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), (Ord(A) ↔ (Tr(A) × (Π(B:Class), ((B ∈ A) → Tr(B)))))`
- **Statement (ASCII):** `Pi(A:Class), (Ord(A) <-> (Tr(A) * (Pi(B:Class), ((B in A) -> Tr(B)))))`
- **Proof Term:** `(λ(A:Class). ⟨(λ(h:Ord(A)). let res:(Tr(A) × (Π(B:Class), ((B ∈ A) → Tr(B)))) = h in res), (λ(h:(Tr(A) × (Π(B:Class), ((B ∈ A) → Tr(B))))). let res:Ord(A) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-032 `axm_global_choice` (Axiomatic)

- **Identifier:** `axm_global_choice` (`NBG-032`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(A:Class), ((Π(C:Prop), ((Π(x:Class), ((x ∈ A) → C)) → C)) → (choice(A) ∈ A))`
- **Statement (ASCII):** `Pi(A:Class), ((Pi(C:Prop), ((Pi(x:Class), ((x in A) -> C)) -> C)) -> (choice(A) in A))`
- **Proof Term:** `axm_global_choice`
- **Axioms Used:** `axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-033 `thm_subset_refl` (Derived)

- **Identifier:** `thm_subset_refl` (`NBG-033`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), Π(z:Class), ((z ∈ X) → (z ∈ X))`
- **Statement (ASCII):** `Pi(X:Class), Pi(z:Class), ((z in X) -> (z in X))`
- **Proof Term:** `(λ(X:Class). (λ(z:Class). (λ(hz:(z ∈ X)). hz)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-034 `thm_subset_trans` (Derived)

- **Identifier:** `thm_subset_trans` (`NBG-034`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), Π(Z:Class), ((Π(z:Class), ((z ∈ X) → (z ∈ Y))) → ((Π(z:Class), ((z ∈ Y) → (z ∈ Z))) → Π(z:Class), ((z ∈ X) → (z ∈ Z))))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), Pi(Z:Class), ((Pi(z:Class), ((z in X) -> (z in Y))) -> ((Pi(z:Class), ((z in Y) -> (z in Z))) -> Pi(z:Class), ((z in X) -> (z in Z))))`
- **Proof Term:** `(λ(X:Class). (λ(Y:Class). (λ(Z:Class). (λ(h1:Π(z:Class), ((z ∈ X) → (z ∈ Y))). (λ(h2:Π(z:Class), ((z ∈ Y) → (z ∈ Z))). (λ(z:Class). (λ(hz:(z ∈ X)). ((h2 z) ((h1 z) hz)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-035 `def_dunaev_opair` (Definitional)

- **Identifier:** `def_dunaev_opair` (`NBG-035`, kind: `Definitional`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Pair(a, b) = DOPair(a, b))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Pair(a, b) = DOPair(a, b))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). refl(DOPair(a, b))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-036 `def_relational_func` (Definitional)

- **Identifier:** `def_relational_func` (`NBG-036`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), (function(F) ↔ (Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ F) × (DOPair(x, z) ∈ F)) → (y = z))))`
- **Statement (ASCII):** `Pi(F:Class), (function(F) <-> (Pi(x:Class), Pi(y:Class), Pi(z:Class), (((DOPair(x, y) in F) * (DOPair(x, z) in F)) -> (y = z))))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(h:function(F)). let res:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ F) × (DOPair(x, z) ∈ F)) → (y = z)) = h in res), (λ(h:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ F) × (DOPair(x, z) ∈ F)) → (y = z))). let res:function(F) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-037 `thm_zero_is_nat` (Derived)

- **Identifier:** `thm_zero_is_nat` (`NBG-037`, kind: `Derived`)
- **Statement (Unicode):** `(0 = 0)`
- **Statement (ASCII):** `(0 = 0)`
- **Proof Term:** `refl(0)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-038 `thm_succ_preserves_nat` (Derived)

- **Identifier:** `thm_succ_preserves_nat` (`NBG-038`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), (succ(n) = succ(n))`
- **Statement (ASCII):** `Pi(n:Nat), (succ(n) = succ(n))`
- **Proof Term:** `(λ(n:Nat). refl(succ(n)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-039 `thm_zero_not_succ` (Derived)

- **Identifier:** `thm_zero_not_succ` (`NBG-039`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), Π(h:(succ(n) = 0)), 𝟘`
- **Statement (ASCII):** `Pi(n:Nat), Pi(h:(succ(n) = 0)), Void`
- **Proof Term:** `(λ(n:Nat). (λ(h:(succ(n) = 0)). pst_peano_zero_not_succ(n, h)))`
- **Axioms Used:** `pst_peano_zero_not_succ`
- **Definitions Used:** `(none)`

### NBG-040 `thm_succ_injective` (Derived)

- **Identifier:** `thm_succ_injective` (`NBG-040`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), Π(m:Nat), Π(h:(succ(n) = succ(m))), (n = m)`
- **Statement (ASCII):** `Pi(n:Nat), Pi(m:Nat), Pi(h:(succ(n) = succ(m))), (n = m)`
- **Proof Term:** `(λ(n:Nat). (λ(m:Nat). (λ(h:(succ(n) = succ(m))). (pst_peano_succ_inj(n, m) h))))`
- **Axioms Used:** `pst_peano_succ_inj`
- **Definitions Used:** `(none)`

### NBG-041 `thm_add_zero_left` (Derived)

- **Identifier:** `thm_add_zero_left` (`NBG-041`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), (nat_rec((λ(_:Nat). Nat), n, (λ(_:Nat). (λ(ih:Nat). succ(ih))), 0) = n)`
- **Statement (ASCII):** `Pi(n:Nat), (nat_rec((fun (_:Nat). Nat), n, (fun (_:Nat). (fun (ih:Nat). succ(ih))), 0) = n)`
- **Proof Term:** `(λ(n:Nat). refl(n))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-042 `thm_mathematical_induction` (Derived)

- **Identifier:** `thm_mathematical_induction` (`NBG-042`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(Nat → Prop)), Π(base:(P 0)), Π(step:Π(n:Nat), Π(ih:(P n)), (P succ(n))), Π(n:Nat), (P n)`
- **Statement (ASCII):** `Pi(P:(Nat -> Prop)), Pi(base:(P 0)), Pi(step:Pi(n:Nat), Pi(ih:(P n)), (P succ(n))), Pi(n:Nat), (P n)`
- **Proof Term:** `(λ(P:(Nat → Prop)). (λ(base:(P 0)). (λ(step:Π(n:Nat), Π(ih:(P n)), (P succ(n))). (λ(n:Nat). nat_rec(P, base, step, n)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-043 `thm_v_ind` (Derived)

- **Identifier:** `thm_v_ind` (`NBG-043`, kind: `Derived`)
- **Statement (Unicode):** `Ind(V)`
- **Statement (ASCII):** `Ind(V)`
- **Proof Term:** `pst_ind_intro(V, ⟨(snd(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) ∅)) pst_empty_set), (λ(y:Class). (λ(hyInV:(y ∈ V)). (snd(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) SuccOrd(y))) pst_ord_succ_set(y, (fst(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) y)) hyInV)))))⟩)`
- **Axioms Used:** `pst_ind_intro, axm_extensionality, pst_empty_set, pst_ord_succ_set`
- **Definitions Used:** `(none)`

### NBG-044 `def_omega` (Definitional)

- **Identifier:** `def_omega` (`NBG-044`, kind: `Definitional`)
- **Statement (Unicode):** `Π(x:Class), ((x ∈ ω) ↔ (Π(Q:Class), (Ind(Q) → (x ∈ Q))))`
- **Statement (ASCII):** `Pi(x:Class), ((x in omega) <-> (Pi(Q:Class), (Ind(Q) -> (x in Q))))`
- **Proof Term:** `(λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-045 `axm_omega_set` (Axiomatic)

- **Identifier:** `axm_omega_set` (`NBG-045`, kind: `Axiomatic`)
- **Statement (Unicode):** `set(ω)`
- **Statement (ASCII):** `set(omega)`
- **Proof Term:** `axm_omega_set`
- **Axioms Used:** `axm_omega_set`
- **Definitions Used:** `(none)`

### NBG-046 `thm_omega_ind` (Derived)

- **Identifier:** `thm_omega_ind` (`NBG-046`, kind: `Derived`)
- **Statement (Unicode):** `Ind(ω)`
- **Statement (ASCII):** `Ind(omega)`
- **Proof Term:** `pst_ind_intro(ω, ⟨(snd(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) ∅)) (λ(Q:Class). (λ(hIndQ:Ind(Q)). fst(pst_ind_elim(Q, hIndQ))))), (λ(y:Class). (λ(hyInOmega:(y ∈ ω)). (snd(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) SuccOrd(y))) (λ(Q:Class). (λ(hIndQ:Ind(Q)). ((snd(pst_ind_elim(Q, hIndQ)) y) (((fst(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) y)) hyInOmega) Q) hIndQ)))))))⟩)`
- **Axioms Used:** `pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-047 `thm_tr_omega` (Derived)

- **Identifier:** `thm_tr_omega` (`NBG-047`, kind: `Derived`)
- **Statement (Unicode):** `Tr(ω)`
- **Statement (ASCII):** `Tr(omega)`
- **Proof Term:** `pst_omega_trans_from_ind(pst_ind_intro(ω, ⟨(snd(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) ∅)) (λ(Q:Class). (λ(hIndQ:Ind(Q)). fst(pst_ind_elim(Q, hIndQ))))), (λ(y:Class). (λ(hyInOmega:(y ∈ ω)). (snd(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) SuccOrd(y))) (λ(Q:Class). (λ(hIndQ:Ind(Q)). ((snd(pst_ind_elim(Q, hIndQ)) y) (((fst(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) y)) hyInOmega) Q) hIndQ)))))))⟩), pst_omega_elements_trans)`
- **Axioms Used:** `pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim, pst_omega_elements_trans`
- **Definitions Used:** `(none)`

### NBG-048 `thm_ord_omega` (Derived)

- **Identifier:** `thm_ord_omega` (`NBG-048`, kind: `Derived`)
- **Statement (Unicode):** `Ord(ω)`
- **Statement (ASCII):** `Ord(omega)`
- **Proof Term:** `(snd(((λ(A:Class). ⟨(λ(h:Ord(A)). let res:(Tr(A) × (Π(B:Class), ((B ∈ A) → Tr(B)))) = h in res), (λ(h:(Tr(A) × (Π(B:Class), ((B ∈ A) → Tr(B))))). let res:Ord(A) = h in res)⟩) ω)) ⟨pst_omega_trans_from_ind(pst_ind_intro(ω, ⟨(snd(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) ∅)) (λ(Q:Class). (λ(hIndQ:Ind(Q)). fst(pst_ind_elim(Q, hIndQ))))), (λ(y:Class). (λ(hyInOmega:(y ∈ ω)). (snd(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) SuccOrd(y))) (λ(Q:Class). (λ(hIndQ:Ind(Q)). ((snd(pst_ind_elim(Q, hIndQ)) y) (((fst(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) y)) hyInOmega) Q) hIndQ)))))))⟩), pst_omega_elements_trans), pst_omega_elements_trans⟩)`
- **Axioms Used:** `pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim, pst_omega_elements_trans`
- **Definitions Used:** `(none)`

### NBG-049 `thm_omega_in_on` (Derived)

- **Identifier:** `thm_omega_in_on` (`NBG-049`, kind: `Derived`)
- **Statement (Unicode):** `(ω ∈ On)`
- **Statement (ASCII):** `(omega in On)`
- **Proof Term:** `pst_on_intro(ω, ⟨axm_omega_set, (snd(((λ(A:Class). ⟨(λ(h:Ord(A)). let res:(Tr(A) × (Π(B:Class), ((B ∈ A) → Tr(B)))) = h in res), (λ(h:(Tr(A) × (Π(B:Class), ((B ∈ A) → Tr(B))))). let res:Ord(A) = h in res)⟩) ω)) ⟨pst_omega_trans_from_ind(pst_ind_intro(ω, ⟨(snd(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) ∅)) (λ(Q:Class). (λ(hIndQ:Ind(Q)). fst(pst_ind_elim(Q, hIndQ))))), (λ(y:Class). (λ(hyInOmega:(y ∈ ω)). (snd(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) SuccOrd(y))) (λ(Q:Class). (λ(hIndQ:Ind(Q)). ((snd(pst_ind_elim(Q, hIndQ)) y) (((fst(((λ(x:Class). ⟨(λ(h:(x ∈ ω)). let res:Π(Q:Class), (Ind(Q) → (x ∈ Q)) = h in res), (λ(h:Π(Q:Class), (Ind(Q) → (x ∈ Q))). let res:(x ∈ ω) = h in res)⟩) y)) hyInOmega) Q) hIndQ)))))))⟩), pst_omega_elements_trans), pst_omega_elements_trans⟩)⟩)`
- **Axioms Used:** `pst_on_intro, axm_omega_set, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim, pst_omega_elements_trans`
- **Definitions Used:** `(none)`

### NBG-050 `thm_on_ind` (Derived)

- **Identifier:** `thm_on_ind` (`NBG-050`, kind: `Derived`)
- **Statement (Unicode):** `((∅ ∈ On) × (Π(a:Class), ((a ∈ On) → (SuccOrd(a) ∈ On))))`
- **Statement (ASCII):** `((EmptySet in On) * (Pi(a:Class), ((a in On) -> (SuccOrd(a) in On))))`
- **Proof Term:** `⟨pst_on_intro(∅, ⟨pst_empty_set, pst_empty_ord⟩), (λ(a:Class). (λ(hIn:(a ∈ On)). pst_on_intro(SuccOrd(a), ⟨pst_ord_succ_set(a, fst(pst_on_elim(a, hIn))), pst_ord_succ_ord(a, pst_on_elim(a, hIn))⟩)))⟩`
- **Axioms Used:** `pst_on_intro, pst_empty_set, pst_empty_ord, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-051 `def_is_card` (Definitional)

- **Identifier:** `def_is_card` (`NBG-051`, kind: `Definitional`)
- **Statement (Unicode):** `Π(C:Class), (Card(C) ↔ (Π(C1:Prop), ((Π(K:Class), ((CardOf(K) = C) → C1)) → C1)))`
- **Statement (ASCII):** `Pi(C:Class), (Card(C) <-> (Pi(C1:Prop), ((Pi(K:Class), ((CardOf(K) = C) -> C1)) -> C1)))`
- **Proof Term:** `(λ(C:Class). ⟨(λ(h:Card(C)). let res:Π(C1:Prop), ((Π(K:Class), ((CardOf(K) = C) → C1)) → C1) = h in res), (λ(h:Π(C1:Prop), ((Π(K:Class), ((CardOf(K) = C) → C1)) → C1)). let res:Card(C) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-052 `thm_omega_card` (Derived)

- **Identifier:** `thm_omega_card` (`NBG-052`, kind: `Derived`)
- **Statement (Unicode):** `Card(ω)`
- **Statement (ASCII):** `Card(omega)`
- **Proof Term:** `(snd(((λ(C:Class). ⟨(λ(h:Card(C)). let res:Π(C1:Prop), ((Π(K:Class), ((CardOf(K) = C) → C1)) → C1) = h in res), (λ(h:Π(C1:Prop), ((Π(K:Class), ((CardOf(K) = C) → C1)) → C1)). let res:Card(C) = h in res)⟩) ω)) (λ(C:Prop). (λ(k:Π(K:Class), ((CardOf(K) = ω) → C)). ((k ω) pst_cardof_omega))))`
- **Axioms Used:** `pst_cardof_omega`
- **Definitions Used:** `(none)`

### NBG-053 `thm_on_card` (Derived)

- **Identifier:** `thm_on_card` (`NBG-053`, kind: `Derived`)
- **Statement (Unicode):** `Card(On)`
- **Statement (ASCII):** `Card(On)`
- **Proof Term:** `(snd(((λ(C:Class). ⟨(λ(h:Card(C)). let res:Π(C1:Prop), ((Π(K:Class), ((CardOf(K) = C) → C1)) → C1) = h in res), (λ(h:Π(C1:Prop), ((Π(K:Class), ((CardOf(K) = C) → C1)) → C1)). let res:Card(C) = h in res)⟩) On)) (λ(C:Prop). (λ(k:Π(K:Class), ((CardOf(K) = On) → C)). ((k V) let emptyFamily%:Π(a%:Class), ((a% ∈ Kappa((λ(a%:Class). ((a% ∈ On) × CardLessEq(V, a%))))) → 𝟘) = (λ(a%:Class). (λ(ha%:(a% ∈ Kappa((λ(a%:Class). ((a% ∈ On) × CardLessEq(V, a%)))))). let elig%:(set(a%) × ((a% ∈ On) × CardLessEq(V, a%))) = ha% in let setA%:set(a%) = fst(elig%) in ((let typed%:Π(C:Prop), ((Π(f%:Class), ((function(f%) × ((Π(u%:Class), ((u% ∈ V) → Π(C:Prop), ((Π(v%:Class), (((v% ∈ a%) × (DOPair(u%, v%) ∈ f%)) → C)) → C))) × (Π(u%:Class), Π(v%:Class), Π(w%:Class), ((DOPair(u%, w%) ∈ f%) → ((DOPair(v%, w%) ∈ f%) → (u% = v%)))))) → C)) → C) = snd(snd(elig%)) in typed% 𝟘) (λ(f%:Class). (λ(graph%:(function(f%) × ((Π(u%:Class), ((u% ∈ V) → Π(C:Prop), ((Π(v%:Class), (((v% ∈ a%) × (DOPair(u%, v%) ∈ f%)) → C)) → C))) × (Π(u%:Class), Π(v%:Class), Π(w%:Class), ((DOPair(u%, w%) ∈ f%) → ((DOPair(v%, w%) ∈ f%) → (u% = v%))))))). ((((fst(snd(graph%)) Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C)))))) let typed%:(set(Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C)))))) × 𝟙) = ⟨(axm_heredity(Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C))))), a%) ⟨(λ(z%:Class). (λ(hz%:(z% ∈ Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C))))))). fst(snd(let typed%:(set(z%) × ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C)))) = hz% in typed%)))), setA%⟩), (λ(P:Prop). (λ(h:P). h))⟩ in typed%) 𝟘) (λ(z%:Class). (λ(output%:((z% ∈ a%) × (DOPair(Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C))))), z%) ∈ f%))). let outside%:((z% ∈ Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C)))))) → 𝟘) = (λ(inside%:(z% ∈ Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C))))))). ((snd(snd(let typed%:(set(z%) × ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C)))) = inside% in typed%)) 𝟘) (λ(s%:Class). (λ(omits%:((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘))). (snd(omits%) transport(Class, (λ(w%:Class). (z% ∈ w%)), Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C))))), s%, (((((snd(snd(graph%)) Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C)))))) s%) z%) snd(output%)) fst(omits%)), inside%)))))) in (outside% let typed%:(z% ∈ Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C)))))) = let typed%:(set(z%) × ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C)))) = ⟨(λ(C:Prop). (λ(k:Π(container%:Class), ((z% ∈ container%) → C)). ((k a%) fst(output%)))), ⟨fst(output%), (λ(C:Prop). (λ(k:Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)). ((k Kappa((λ(z%:Class). ((z% ∈ a%) × (Π(C:Prop), ((Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)) → C)))))) ⟨snd(output%), outside%⟩)))⟩⟩ in typed% in typed%))))))))) in (axm_extensionality(CardOf(V), On) (λ(z%:Class). ⟨(λ(h%:(z% ∈ CardOf(V))). fst(let typed%:((z% ∈ On) × (z% ∈ ⋂(Kappa((λ(a%:Class). ((a% ∈ On) × CardLessEq(V, a%))))))) = h% in typed%)), (λ(h%:(z% ∈ On)). let typed%:((z% ∈ On) × (z% ∈ ⋂(Kappa((λ(a%:Class). ((a% ∈ On) × CardLessEq(V, a%))))))) = ⟨h%, let typed%:(set(z%) × (Π(a%:Class), ((a% ∈ Kappa((λ(a%:Class). ((a% ∈ On) × CardLessEq(V, a%))))) → (z% ∈ a%)))) = ⟨(λ(C:Prop). (λ(k:Π(container%:Class), ((z% ∈ container%) → C)). ((k On) h%))), (λ(a%:Class). (λ(ha%:(a% ∈ Kappa((λ(a%:Class). ((a% ∈ On) × CardLessEq(V, a%)))))). pst_false_elim((z% ∈ a%), ((emptyFamily% a%) ha%))))⟩ in typed%⟩ in typed%)⟩))))))`
- **Axioms Used:** `axm_heredity, axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-054 `thm_v_not_card` (Derived)

- **Identifier:** `thm_v_not_card` (`NBG-054`, kind: `Derived`)
- **Statement (Unicode):** `(Card(V) → 𝟘)`
- **Statement (ASCII):** `(Card(V) -> Void)`
- **Proof Term:** `(λ(hCardV:Card(V)). (((fst(((λ(C:Class). ⟨(λ(h:Card(C)). let res:Π(C1:Prop), ((Π(K:Class), ((CardOf(K) = C) → C1)) → C1) = h in res), (λ(h:Π(C1:Prop), ((Π(K:Class), ((CardOf(K) = C) → C1)) → C1)). let res:Card(C) = h in res)⟩) V)) hCardV) 𝟘) (λ(K:Class). (λ(hEqV:(CardOf(K) = V)). pst_cardof_never_v(K, hEqV)))))`
- **Axioms Used:** `pst_cardof_never_v`
- **Definitions Used:** `(none)`

### NBG-055 `axm_tarski_universes` (Axiomatic)

- **Identifier:** `axm_tarski_universes` (`NBG-055`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(X:Class), (set(X) → Π(C:Prop), ((Π(U:Class), ((universe(U) × (X ∈ U)) → C)) → C))`
- **Statement (ASCII):** `Pi(X:Class), (set(X) -> Pi(C:Prop), ((Pi(U:Class), ((universe(U) * (X in U)) -> C)) -> C))`
- **Proof Term:** `axm_tarski_universes`
- **Axioms Used:** `axm_tarski_universes`
- **Definitions Used:** `(none)`

### NBG-056 `def_binary_union` (Definitional)

- **Identifier:** `def_binary_union` (`NBG-056`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(z:Class), ((z ∈ (A ∪ B)) ↔ (Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(z:Class), ((z in (A u+ B)) <-> (Pi(C:Prop), (((z in A) -> C) -> (((z in B) -> C) -> C))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∪ B))). let res:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C)) = h in res), (λ(h:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C))). let res:(z ∈ (A ∪ B)) = h in res)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-057 `def_binary_inter` (Definitional)

- **Identifier:** `def_binary_inter` (`NBG-057`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(z:Class), ((z ∈ (A ∩ B)) ↔ ((z ∈ A) × (z ∈ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(z:Class), ((z in (A n* B)) <-> ((z in A) * (z in B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-058 `def_unary_union` (Definitional)

- **Identifier:** `def_unary_union` (`NBG-058`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(z:Class), ((z ∈ ⋃(A)) ↔ (Π(C:Prop), ((Π(y:Class), (((y ∈ A) × (z ∈ y)) → C)) → C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(z:Class), ((z in Union(A)) <-> (Pi(C:Prop), ((Pi(y:Class), (((y in A) * (z in y)) -> C)) -> C)))`
- **Proof Term:** `(λ(A:Class). (λ(z:Class). ⟨(λ(h:(z ∈ ⋃(A))). let res:Π(C:Prop), ((Π(y:Class), (((y ∈ A) × (z ∈ y)) → C)) → C) = h in res), (λ(h:Π(C:Prop), ((Π(y:Class), (((y ∈ A) × (z ∈ y)) → C)) → C)). let res:(z ∈ ⋃(A)) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-059 `def_unary_inter` (Definitional)

- **Identifier:** `def_unary_inter` (`NBG-059`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(z:Class), ((z ∈ ⋂(A)) ↔ (set(z) × (Π(y:Class), ((y ∈ A) → (z ∈ y)))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(z:Class), ((z in Inter(A)) <-> (set(z) * (Pi(y:Class), ((y in A) -> (z in y)))))`
- **Proof Term:** `(λ(A:Class). (λ(z:Class). ⟨(λ(h:(z ∈ ⋂(A))). let res:(set(z) × (Π(y:Class), ((y ∈ A) → (z ∈ y)))) = h in res), (λ(h:(set(z) × (Π(y:Class), ((y ∈ A) → (z ∈ y))))). let res:(z ∈ ⋂(A)) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-060 `def_singleton` (Definitional)

- **Identifier:** `def_singleton` (`NBG-060`, kind: `Definitional`)
- **Statement (Unicode):** `Π(a:Class), Π(z:Class), ((z ∈ {a}) ↔ (set(a) × (z = a)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(z:Class), ((z in {a}) <-> (set(a) * (z = a)))`
- **Proof Term:** `(λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-061 `def_upair` (Definitional)

- **Identifier:** `def_upair` (`NBG-061`, kind: `Definitional`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(z:Class), ((z ∈ {a, b}) ↔ (set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(z:Class), ((z in {a, b}) <-> (set(z) * (Pi(C:Prop), (((z = a) -> C) -> (((z = b) -> C) -> C)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-062 `thm_russell_class_not_set` (Derived)

- **Identifier:** `thm_russell_class_not_set` (`NBG-062`, kind: `Derived`)
- **Statement (Unicode):** `((Π(C:Prop), ((Π(R:Class), ((set(R) × (Π(x:Class), ((x ∈ R) ↔ (set(x) × ((x ∈ x) → 𝟘))))) → C)) → C)) → 𝟘)`
- **Statement (ASCII):** `((Pi(C:Prop), ((Pi(R:Class), ((set(R) * (Pi(x:Class), ((x in R) <-> (set(x) * ((x in x) -> Void))))) -> C)) -> C)) -> Void)`
- **Proof Term:** `(λ(hExists:Π(C:Prop), ((Π(R:Class), ((set(R) × (Π(x:Class), ((x ∈ R) ↔ (set(x) × ((x ∈ x) → 𝟘))))) → C)) → C)). ((hExists 𝟘) (λ(R:Class). (λ(hPairR:(set(R) × (Π(x:Class), ((x ∈ R) ↔ (set(x) × ((x ∈ x) → 𝟘)))))). ((λ(hIn:(R ∈ R)). (snd((fst((snd(hPairR) R)) hIn)) hIn)) (snd((snd(hPairR) R)) ⟨fst(hPairR), (λ(hIn:(R ∈ R)). (snd((fst((snd(hPairR) R)) hIn)) hIn))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-063 `thm_dunaev_tagged_pair_proj` (Derived)

- **Identifier:** `thm_dunaev_tagged_pair_proj` (`NBG-063`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((pr1(DOPair(A, B)) = A) × (pr2(DOPair(A, B)) = B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((pr1(DOPair(A, B)) = A) * (pr2(DOPair(A, B)) = B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-064 `thm_dunaev_pair_injectivity` (Derived)

- **Identifier:** `thm_dunaev_pair_injectivity` (`NBG-064`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), Π(D:Class), ((DOPair(A, B) = DOPair(C, D)) → ((A = C) × (B = D)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), Pi(D:Class), ((DOPair(A, B) = DOPair(C, D)) -> ((A = C) * (B = D)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D)))⟩)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-065 `thm_empty_set_elim` (Derived)

- **Identifier:** `thm_empty_set_elim` (`NBG-065`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), ((Π(z:Class), ((z ∈ X) → 𝟘)) → (X = ∅))`
- **Statement (ASCII):** `Pi(X:Class), ((Pi(z:Class), ((z in X) -> Void)) -> (X = EmptySet))`
- **Proof Term:** `(λ(X:Class). (λ(h:Π(z:Class), ((z ∈ X) → 𝟘)). (axm_extensionality(X, ∅) (λ(z:Class). ⟨(λ(hz:(z ∈ X)). pst_false_elim((z ∈ ∅), ((h z) hz))), (λ(hz:(z ∈ ∅)). pst_false_elim((z ∈ X), pst_empty_no_elements(z, hz)))⟩))))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-066 `thm_every_set_in_v` (Derived)

- **Identifier:** `thm_every_set_in_v` (`NBG-066`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), (set(x) → (x ∈ V))`
- **Statement (ASCII):** `Pi(x:Class), (set(x) -> (x in V))`
- **Proof Term:** `(λ(x:Class). snd(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) x)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-067 `thm_in_v_is_set` (Derived)

- **Identifier:** `thm_in_v_is_set` (`NBG-067`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), ((x ∈ V) → set(x))`
- **Statement (ASCII):** `Pi(x:Class), ((x in V) -> set(x))`
- **Proof Term:** `(λ(x:Class). fst(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) x)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-068 `thm_emptyset_in_v` (Derived)

- **Identifier:** `thm_emptyset_in_v` (`NBG-068`, kind: `Derived`)
- **Statement (Unicode):** `(∅ ∈ V)`
- **Statement (ASCII):** `(EmptySet in V)`
- **Proof Term:** `(((λ(x:Class). snd(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) x))) ∅) pst_empty_set)`
- **Axioms Used:** `axm_extensionality, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-069 `thm_omega_in_v` (Derived)

- **Identifier:** `thm_omega_in_v` (`NBG-069`, kind: `Derived`)
- **Statement (Unicode):** `(ω ∈ V)`
- **Statement (ASCII):** `(omega in V)`
- **Proof Term:** `(((λ(x:Class). snd(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) x))) ω) axm_omega_set)`
- **Axioms Used:** `axm_extensionality, axm_omega_set`
- **Definitions Used:** `(none)`

### NBG-070 `thm_power_omega_is_set` (Derived)

- **Identifier:** `thm_power_omega_is_set` (`NBG-070`, kind: `Derived`)
- **Statement (Unicode):** `set(𝒫(ω))`
- **Statement (ASCII):** `set(Power(omega))`
- **Proof Term:** `axm_exponent(ω, axm_omega_set)`
- **Axioms Used:** `axm_exponent, axm_omega_set`
- **Definitions Used:** `(none)`

### NBG-071 `thm_singleton_self_in` (Derived)

- **Identifier:** `thm_singleton_self_in` (`NBG-071`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set(a) → (a ∈ {a}))`
- **Statement (ASCII):** `Pi(a:Class), (set(a) -> (a in {a}))`
- **Proof Term:** `(λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-072 `thm_upair_left_in` (Derived)

- **Identifier:** `thm_upair_left_in` (`NBG-072`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (set(a) → (a ∈ {a, b}))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (set(a) -> (a in {a, b}))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(hSetA:set(a)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) a)) ⟨hSetA, (λ(C:Prop). (λ(fa:((a = a) → C)). (λ(fb:((a = b) → C)). (fa refl(a)))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-073 `thm_upair_right_in` (Derived)

- **Identifier:** `thm_upair_right_in` (`NBG-073`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (set(b) → (b ∈ {a, b}))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (set(b) -> (b in {a, b}))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-074 `thm_inter_subset_left` (Derived)

- **Identifier:** `thm_inter_subset_left` (`NBG-074`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) ⊆ A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) c= A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) A)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). fst((fst(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩))) A) B) z)) hz)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-075 `thm_inter_subset_right` (Derived)

- **Identifier:** `thm_inter_subset_right` (`NBG-075`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) ⊆ B)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) c= B)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) B)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). snd((fst(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩))) A) B) z)) hz)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-076 `thm_union_subset_left` (Derived)

- **Identifier:** `thm_union_subset_left` (`NBG-076`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (A ⊆ (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (A c= (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) A) (A ∪ B))) (λ(z:Class). (λ(hz:(z ∈ A)). (snd(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∪ B))). let res:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C)) = h in res), (λ(h:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C))). let res:(z ∈ (A ∪ B)) = h in res)⟩))) A) B) z)) (λ(C:Prop). (λ(fa:((z ∈ A) → C)). (λ(fb:((z ∈ B) → C)). (fa hz))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-077 `thm_union_subset_right` (Derived)

- **Identifier:** `thm_union_subset_right` (`NBG-077`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (B ⊆ (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (B c= (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) B) (A ∪ B))) (λ(z:Class). (λ(hz:(z ∈ B)). (snd(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∪ B))). let res:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C)) = h in res), (λ(h:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C))). let res:(z ∈ (A ∪ B)) = h in res)⟩))) A) B) z)) (λ(C:Prop). (λ(fa:((z ∈ A) → C)). (λ(fb:((z ∈ B) → C)). (fb hz))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-078 `thm_inter_idem_subset` (Derived)

- **Identifier:** `thm_inter_idem_subset` (`NBG-078`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ A) ⊆ A)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* A) c= A)`
- **Proof Term:** `(λ(A:Class). (((λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) A)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). fst((fst(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩))) A) B) z)) hz))))))) A) A))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-079 `thm_union_idem_subset` (Derived)

- **Identifier:** `thm_union_idem_subset` (`NBG-079`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (A ⊆ (A ∪ A))`
- **Statement (ASCII):** `Pi(A:Class), (A c= (A u+ A))`
- **Proof Term:** `(λ(A:Class). (((λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) A) (A ∪ B))) (λ(z:Class). (λ(hz:(z ∈ A)). (snd(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∪ B))). let res:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C)) = h in res), (λ(h:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C))). let res:(z ∈ (A ∪ B)) = h in res)⟩))) A) B) z)) (λ(C:Prop). (λ(fa:((z ∈ A) → C)). (λ(fb:((z ∈ B) → C)). (fa hz)))))))))) A) A))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-080 `thm_inter_set_left` (Derived)

- **Identifier:** `thm_inter_set_left` (`NBG-080`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (set(A) → set((A ∩ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (set(A) -> set((A n* B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(hSetA:set(A)). (axm_heredity((A ∩ B), A) ⟨(((λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) A)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). fst((fst(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩))) A) B) z)) hz))))))) A) B), hSetA⟩))))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-081 `thm_semi_singleton_sub_char` (Derived)

- **Identifier:** `thm_semi_singleton_sub_char` (`NBG-081`, kind: `Derived`)
- **Statement (Unicode):** `Π(s:Class), Π(A:Class), Π(x:Class), Π(y:Class), (((s ⊆ A) × (Π(u:Class), Π(v:Class), (((u ∈ s) × (v ∈ s)) → (u = v)))) → (((x ∈ s) × (y ∈ s)) → ((x ∈ A) × (x = y))))`
- **Statement (ASCII):** `Pi(s:Class), Pi(A:Class), Pi(x:Class), Pi(y:Class), (((s c= A) * (Pi(u:Class), Pi(v:Class), (((u in s) * (v in s)) -> (u = v)))) -> (((x in s) * (y in s)) -> ((x in A) * (x = y))))`
- **Proof Term:** `(λ(s:Class). (λ(A:Class). (λ(x:Class). (λ(y:Class). (λ(hSSS:((s ⊆ A) × (Π(u:Class), Π(v:Class), (((u ∈ s) × (v ∈ s)) → (u = v))))). (λ(hXY:((x ∈ s) × (y ∈ s))). ⟨(((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) s) A)) fst(hSSS)) x) fst(hXY)), (((snd(hSSS) x) y) hXY)⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-082 `thm_family_value_eval` (Derived)

- **Identifier:** `thm_family_value_eval` (`NBG-082`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(x:Class), Π(z:Class), ((x ∈ Dom(F)) → ((Π(s:Class), ((DOPair(x, s) ∈ F) → (s ⊆ z))) → (ValOf(F, x) ⊆ z)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(x:Class), Pi(z:Class), ((x in Dom(F)) -> ((Pi(s:Class), ((DOPair(x, s) in F) -> (s c= z))) -> (ValOf(F, x) c= z)))`
- **Proof Term:** `(λ(F:Class). (λ(x:Class). (λ(z:Class). (λ(hx:(x ∈ Dom(F))). (λ(bound:Π(s:Class), ((DOPair(x, s) ∈ F) → (s ⊆ z))). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) ValOf(F, x)) z)) (λ(u:Class). (λ(hu:(u ∈ ValOf(F, x))). (((snd(let m:(set(u) × (Π(C:Prop), (((Π(C:Prop), ((Π(s:Class), (((DOPair(x, s) ∈ F) × (u ∈ s)) → C)) → C)) → C) → ((((Π(C:Prop), ((Π(s:Class), ((DOPair(x, s) ∈ F) → C)) → C)) → 𝟘) → C) → C)))) = hu in m) (u ∈ z)) (λ(e:Π(C:Prop), ((Π(s:Class), (((DOPair(x, s) ∈ F) × (u ∈ s)) → C)) → C)). ((e (u ∈ z)) (λ(s:Class). (λ(hs:((DOPair(x, s) ∈ F) × (u ∈ s))). (((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) s) z)) ((bound s) fst(hs))) u) snd(hs))))))) (λ(absent:((Π(C:Prop), ((Π(s:Class), ((DOPair(x, s) ∈ F) → C)) → C)) → 𝟘)). let bottom:Π(P:Prop), P = (absent snd(let d:(set(x) × (Π(C:Prop), ((Π(s:Class), ((DOPair(x, s) ∈ F) → C)) → C))) = hx in d)) in (bottom (u ∈ z))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-083 `thm_sigma_model_proj` (Derived)

- **Identifier:** `thm_sigma_model_proj` (`NBG-083`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), Π(x:Class), Π(y:Class), ((DOPair(x, y) ∈ SigmaModel(B)) → ((x ∈ Dom(B)) × (y ∈ ValOf(B, x))))`
- **Statement (ASCII):** `Pi(B:Class), Pi(x:Class), Pi(y:Class), ((DOPair(x, y) in SigmaModel(B)) -> ((x in Dom(B)) * (y in ValOf(B, x))))`
- **Proof Term:** `(λ(B:Class). (λ(x:Class). (λ(y:Class). (λ(p:(DOPair(x, y) ∈ SigmaModel(B))). p))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-084 `thm_pi_model_elim` (Derived)

- **Identifier:** `thm_pi_model_elim` (`NBG-084`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), Π(f:Class), Π(x:Class), ((f ∈ PiModel(B)) → ((x ∈ Dom(B)) → (ValOf(f, x) ∈ ValOf(B, x))))`
- **Statement (ASCII):** `Pi(B:Class), Pi(f:Class), Pi(x:Class), ((f in PiModel(B)) -> ((x in Dom(B)) -> (ValOf(f, x) in ValOf(B, x))))`
- **Proof Term:** `(λ(B:Class). (λ(f:Class). (λ(x:Class). (λ(hf:(f ∈ PiModel(B))). (snd(let p:(set(f) × (Π(u:Class), ((u ∈ Dom(B)) → (ValOf(f, u) ∈ ValOf(B, u))))) = hf in p) x)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-085 `thm_if_dep_true_branch` (Derived)

- **Identifier:** `thm_if_dep_true_branch` (`NBG-085`, kind: `Derived`)
- **Statement (Unicode):** `Π(Phi:Prop), Π(T1:(Phi → Prop)), Π(T2:((Phi → 𝟘) → Prop)), (((Π(h:Phi), (T1 h)) × (Π(nh:(Phi → 𝟘)), (T2 nh))) → Π(h:Phi), (T1 h))`
- **Statement (ASCII):** `Pi(Phi:Prop), Pi(T1:(Phi -> Prop)), Pi(T2:((Phi -> Void) -> Prop)), (((Pi(h:Phi), (T1 h)) * (Pi(nh:(Phi -> Void)), (T2 nh))) -> Pi(h:Phi), (T1 h))`
- **Proof Term:** `(λ(Phi:Prop). (λ(T1:(Phi → Prop)). (λ(T2:((Phi → 𝟘) → Prop)). (λ(branches:((Π(h:Phi), (T1 h)) × (Π(nh:(Phi → 𝟘)), (T2 nh)))). (λ(h:Phi). (fst(branches) h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-086 `thm_if_dep_false_branch` (Derived)

- **Identifier:** `thm_if_dep_false_branch` (`NBG-086`, kind: `Derived`)
- **Statement (Unicode):** `Π(Phi:Prop), Π(T1:(Phi → Prop)), Π(T2:((Phi → 𝟘) → Prop)), (((Π(h:Phi), (T1 h)) × (Π(nh:(Phi → 𝟘)), (T2 nh))) → Π(nh:(Phi → 𝟘)), (T2 nh))`
- **Statement (ASCII):** `Pi(Phi:Prop), Pi(T1:(Phi -> Prop)), Pi(T2:((Phi -> Void) -> Prop)), (((Pi(h:Phi), (T1 h)) * (Pi(nh:(Phi -> Void)), (T2 nh))) -> Pi(nh:(Phi -> Void)), (T2 nh))`
- **Proof Term:** `(λ(Phi:Prop). (λ(T1:(Phi → Prop)). (λ(T2:((Phi → 𝟘) → Prop)). (λ(branches:((Π(h:Phi), (T1 h)) × (Π(nh:(Phi → 𝟘)), (T2 nh)))). (λ(nh:(Phi → 𝟘)). (snd(branches) nh))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-087 `thm_model_stratification_trans` (Derived)

- **Identifier:** `thm_model_stratification_trans` (`NBG-087`, kind: `Derived`)
- **Statement (Unicode):** `Π(W:Class), Π(E:Class), Π(T:Class), Π(F:Class), (((mu_A(W) ⊆ mu_A(E)) × ((mu_A(E) ⊆ mu_A(T)) × (mu_A(T) ⊆ mu_A(F)))) → (mu_A(W) ⊆ mu_A(F)))`
- **Statement (ASCII):** `Pi(W:Class), Pi(E:Class), Pi(T:Class), Pi(F:Class), (((mu_A(W) c= mu_A(E)) * ((mu_A(E) c= mu_A(T)) * (mu_A(T) c= mu_A(F)))) -> (mu_A(W) c= mu_A(F)))`
- **Proof Term:** `(λ(W:Class). (λ(E:Class). (λ(T:Class). (λ(F:Class). (λ(hStrat:((mu_A(W) ⊆ mu_A(E)) × ((mu_A(E) ⊆ mu_A(T)) × (mu_A(T) ⊆ mu_A(F))))). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) mu_A(W)) mu_A(F))) (λ(z:Class). (λ(hz:(z ∈ mu_A(W))). (((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) mu_A(T)) mu_A(F))) snd(snd(hStrat))) z) (((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) mu_A(E)) mu_A(T))) fst(snd(hStrat))) z) (((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) mu_A(W)) mu_A(E))) fst(hStrat)) z) hz)))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-088 `thm_dunaev_pair_fst_beta` (Derived)

- **Identifier:** `thm_dunaev_pair_fst_beta` (`NBG-088`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), (pr1(DOPair(x, y)) = x)`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), (pr1(DOPair(x, y)) = x)`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). pst_dunaev_pr1(x, y)))`
- **Axioms Used:** `pst_dunaev_pr1`
- **Definitions Used:** `(none)`

### NBG-089 `thm_dunaev_pair_snd_beta` (Derived)

- **Identifier:** `thm_dunaev_pair_snd_beta` (`NBG-089`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), (pr2(DOPair(x, y)) = y)`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), (pr2(DOPair(x, y)) = y)`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). pst_dunaev_pr2(x, y)))`
- **Axioms Used:** `pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-090 `thm_singleton_elem_eq` (Derived)

- **Identifier:** `thm_singleton_elem_eq` (`NBG-090`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(z:Class), ((z ∈ {a}) → (z = a))`
- **Statement (ASCII):** `Pi(a:Class), Pi(z:Class), ((z in {a}) -> (z = a))`
- **Proof Term:** `(λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-091 `thm_singleton_subset_upair_left` (Derived)

- **Identifier:** `thm_singleton_subset_upair_left` (`NBG-091`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ({a} ⊆ {a, b})`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ({a} c= {a, b})`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-092 `thm_singleton_subset_upair_right` (Derived)

- **Identifier:** `thm_singleton_subset_upair_right` (`NBG-092`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ({b} ⊆ {a, b})`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ({b} c= {a, b})`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {b}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {b})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {b}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fb ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) b) z) hz)))))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-093 `thm_inter_subset_union` (Derived)

- **Identifier:** `thm_inter_subset_union` (`NBG-093`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) ⊆ (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) c= (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) (A ∪ B))) ((((((λ(X:Class). (λ(Y:Class). (λ(Z:Class). (λ(h1:Π(z:Class), ((z ∈ X) → (z ∈ Y))). (λ(h2:Π(z:Class), ((z ∈ Y) → (z ∈ Z))). (λ(z:Class). (λ(hz:(z ∈ X)). ((h2 z) ((h1 z) hz))))))))) (A ∩ B)) A) (A ∪ B)) (fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) A)) (((λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) A)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). fst((fst(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩))) A) B) z)) hz))))))) A) B))) (fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) A) (A ∪ B))) (((λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) A) (A ∪ B))) (λ(z:Class). (λ(hz:(z ∈ A)). (snd(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∪ B))). let res:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C)) = h in res), (λ(h:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C))). let res:(z ∈ (A ∪ B)) = h in res)⟩))) A) B) z)) (λ(C:Prop). (λ(fa:((z ∈ A) → C)). (λ(fb:((z ∈ B) → C)). (fa hz)))))))))) A) B))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-094 `thm_inter_set_right` (Derived)

- **Identifier:** `thm_inter_set_right` (`NBG-094`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (set(B) → set((A ∩ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (set(B) -> set((A n* B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(hSetB:set(B)). (axm_heredity((A ∩ B), B) ⟨(((λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) B)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). snd((fst(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩))) A) B) z)) hz))))))) A) B), hSetB⟩))))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-095 `thm_emptyset_subset_all` (Derived)

- **Identifier:** `thm_emptyset_subset_all` (`NBG-095`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), (∅ ⊆ X)`
- **Statement (ASCII):** `Pi(X:Class), (EmptySet c= X)`
- **Proof Term:** `(λ(X:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) ∅) X)) ((λ(X:Class). (λ(z:Class). (λ(h:(z ∈ ∅)). pst_false_elim((z ∈ X), pst_empty_no_elements(z, h))))) X)))`
- **Axioms Used:** `pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-096 `thm_subset_antisym` (Derived)

- **Identifier:** `thm_subset_antisym` (`NBG-096`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), (((X ⊆ Y) × (Y ⊆ X)) → (X = Y))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), (((X c= Y) * (Y c= X)) -> (X = Y))`
- **Proof Term:** `(λ(X:Class). (λ(Y:Class). (λ(hSubPair:((X ⊆ Y) × (Y ⊆ X))). (axm_extensionality(X, Y) (λ(z:Class). ⟨((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) X) Y)) fst(hSubPair)) z), ((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) Y) X)) snd(hSubPair)) z)⟩)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-097 `thm_every_set_subset_v` (Derived)

- **Identifier:** `thm_every_set_subset_v` (`NBG-097`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((Π(z:Class), ((z ∈ A) → set(z))) → (A ⊆ V))`
- **Statement (ASCII):** `Pi(A:Class), ((Pi(z:Class), ((z in A) -> set(z))) -> (A c= V))`
- **Proof Term:** `(λ(A:Class). (λ(hElemSet:Π(z:Class), ((z ∈ A) → set(z))). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) A) V)) (λ(z:Class). (λ(hz:(z ∈ A)). (((λ(x:Class). snd(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) x))) z) ((hElemSet z) hz)))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-098 `thm_singleton_in_v_if_set` (Derived)

- **Identifier:** `thm_singleton_in_v_if_set` (`NBG-098`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set({a}) → ({a} ∈ V))`
- **Statement (ASCII):** `Pi(a:Class), (set({a}) -> ({a} in V))`
- **Proof Term:** `(λ(a:Class). (λ(hSetSing:set({a})). (((λ(x:Class). snd(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) x))) {a}) hSetSing)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-099 `thm_power_omega_in_v` (Derived)

- **Identifier:** `thm_power_omega_in_v` (`NBG-099`, kind: `Derived`)
- **Statement (Unicode):** `(𝒫(ω) ∈ V)`
- **Statement (ASCII):** `(Power(omega) in V)`
- **Proof Term:** `(((λ(x:Class). snd(((fst(((λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let _u:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in _u)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, (λ(P:Prop). (λ(h:P). h))⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), (λ(P:Prop). (λ(h:P). h))⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let _u:(set(z) × 𝟙) = _b in _u)))⟩)))⟩) V)) refl(V)) x))) 𝒫(ω)) axm_exponent(ω, axm_omega_set))`
- **Axioms Used:** `axm_extensionality, axm_exponent, axm_omega_set`
- **Definitions Used:** `(none)`

### NBG-100 `thm_inter_subset_both` (Derived)

- **Identifier:** `thm_inter_subset_both` (`NBG-100`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (((A ∩ B) ⊆ A) × ((A ∩ B) ⊆ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (((A n* B) c= A) * ((A n* B) c= B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). ⟨(((λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) A)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). fst((fst(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩))) A) B) z)) hz))))))) A) B), (((λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) (A ∩ B)) B)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). snd((fst(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩))) A) B) z)) hz))))))) A) B)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-101 `thm_semi_singleton_eq` (Derived)

- **Identifier:** `thm_semi_singleton_eq` (`NBG-101`, kind: `Derived`)
- **Statement (Unicode):** `Π(s:Class), Π(x:Class), Π(y:Class), ((Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v)))) → ((x ∈ s) → ((y ∈ s) → (x = y))))`
- **Statement (ASCII):** `Pi(s:Class), Pi(x:Class), Pi(y:Class), ((Pi(u:Class), Pi(v:Class), ((u in s) -> ((v in s) -> (u = v)))) -> ((x in s) -> ((y in s) -> (x = y))))`
- **Proof Term:** `(λ(s:Class). (λ(x:Class). (λ(y:Class). (λ(hSemi:Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v)))). (λ(hx:(x ∈ s)). (λ(hy:(y ∈ s)). ((((hSemi x) y) hx) hy)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-102 `thm_semi_singleton_subclass_proj` (Derived)

- **Identifier:** `thm_semi_singleton_subclass_proj` (`NBG-102`, kind: `Derived`)
- **Statement (Unicode):** `Π(s:Class), Π(A:Class), (((s ⊆ A) × (Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v))))) → ((s ⊆ A) × (Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v))))))`
- **Statement (ASCII):** `Pi(s:Class), Pi(A:Class), (((s c= A) * (Pi(u:Class), Pi(v:Class), ((u in s) -> ((v in s) -> (u = v))))) -> ((s c= A) * (Pi(u:Class), Pi(v:Class), ((u in s) -> ((v in s) -> (u = v))))))`
- **Proof Term:** `(λ(s:Class). (λ(A:Class). (λ(hSss:((s ⊆ A) × (Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v)))))). ⟨fst(hSss), snd(hSss)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-103 `thm_class_lists_dunaev_step` (Derived)

- **Identifier:** `thm_class_lists_dunaev_step` (`NBG-103`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(L:Class), Π(x:Class), Π(xs:Class), ((Π(a:Class), Π(l:Class), ((a ∈ A) → ((l ∈ L) → (DOPair(a, l) ∈ L)))) → (((x ∈ A) × (xs ∈ L)) → (DOPair(x, xs) ∈ L)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(L:Class), Pi(x:Class), Pi(xs:Class), ((Pi(a:Class), Pi(l:Class), ((a in A) -> ((l in L) -> (DOPair(a, l) in L)))) -> (((x in A) * (xs in L)) -> (DOPair(x, xs) in L)))`
- **Proof Term:** `(λ(A:Class). (λ(L:Class). (λ(x:Class). (λ(xs:Class). (λ(hStep:Π(a:Class), Π(l:Class), ((a ∈ A) → ((l ∈ L) → (DOPair(a, l) ∈ L)))). (λ(hPair:((x ∈ A) × (xs ∈ L))). ((((hStep x) xs) fst(hPair)) snd(hPair))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-104 `thm_family_value_vs_image` (Derived)

- **Identifier:** `thm_family_value_vs_image` (`NBG-104`, kind: `Derived`)
- **Statement (Unicode):** `Π(I:Class), Π(G:Class), Π(x:Class), ((ValOf(G, x) = ⋃(Image(G, {x}))) → ((pr2(DOPair(I, G)) = G) × (ValOf(G, x) = ⋃(Image(G, {x})))))`
- **Statement (ASCII):** `Pi(I:Class), Pi(G:Class), Pi(x:Class), ((ValOf(G, x) = Union(Image(G, {x}))) -> ((pr2(DOPair(I, G)) = G) * (ValOf(G, x) = Union(Image(G, {x})))))`
- **Proof Term:** `(λ(I:Class). (λ(G:Class). (λ(x:Class). (λ(hValImg:(ValOf(G, x) = ⋃(Image(G, {x})))). ⟨pst_dunaev_pr2(I, G), hValImg⟩))))`
- **Axioms Used:** `pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-105 `thm_tight_universe_indexed_union` (Derived)

- **Identifier:** `thm_tight_universe_indexed_union` (`NBG-105`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(I:Class), Π(G:Class), ((Π(A:Class), Π(B:Class), ((A ∈ U) → ((B ⊆ U) → ((Image(B, A) ⊆ U) → (⋃(Image(B, A)) ∈ U))))) → ((I ∈ U) → ((G ⊆ U) → ((Image(G, I) ⊆ U) → (⋃(Image(G, I)) ∈ U)))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(I:Class), Pi(G:Class), ((Pi(A:Class), Pi(B:Class), ((A in U) -> ((B c= U) -> ((Image(B, A) c= U) -> (Union(Image(B, A)) in U))))) -> ((I in U) -> ((G c= U) -> ((Image(G, I) c= U) -> (Union(Image(G, I)) in U)))))`
- **Proof Term:** `(λ(U:Class). (λ(I:Class). (λ(G:Class). (λ(hTight:Π(A:Class), Π(B:Class), ((A ∈ U) → ((B ⊆ U) → ((Image(B, A) ⊆ U) → (⋃(Image(B, A)) ∈ U))))). (λ(hI:(I ∈ U)). (λ(hGSub:(G ⊆ U)). (λ(hImgSub:(Image(G, I) ⊆ U)). (((((hTight I) G) hI) hGSub) hImgSub))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-106 `thm_dunaev_rel_inverse_involutive` (Derived)

- **Identifier:** `thm_dunaev_rel_inverse_involutive` (`NBG-106`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(x:Class), Π(y:Class), ((Π(u:Class), Π(v:Class), ((DOPair(u, v) ∈ RelConverse(R)) ↔ (DOPair(v, u) ∈ R))) → ((Π(u:Class), Π(v:Class), ((DOPair(u, v) ∈ RelConverse(RelConverse(R))) ↔ (DOPair(v, u) ∈ RelConverse(R)))) → ((DOPair(x, y) ∈ R) ↔ (DOPair(x, y) ∈ RelConverse(RelConverse(R))))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(x:Class), Pi(y:Class), ((Pi(u:Class), Pi(v:Class), ((DOPair(u, v) in RelConverse(R)) <-> (DOPair(v, u) in R))) -> ((Pi(u:Class), Pi(v:Class), ((DOPair(u, v) in RelConverse(RelConverse(R))) <-> (DOPair(v, u) in RelConverse(R)))) -> ((DOPair(x, y) in R) <-> (DOPair(x, y) in RelConverse(RelConverse(R))))))`
- **Proof Term:** `(λ(R:Class). (λ(x:Class). (λ(y:Class). (λ(hInv1:Π(u:Class), Π(v:Class), ((DOPair(u, v) ∈ RelConverse(R)) ↔ (DOPair(v, u) ∈ R))). (λ(hInv2:Π(u:Class), Π(v:Class), ((DOPair(u, v) ∈ RelConverse(RelConverse(R))) ↔ (DOPair(v, u) ∈ RelConverse(R)))). ⟨(λ(hInR:(DOPair(x, y) ∈ R)). (snd(((hInv2 x) y)) (snd(((hInv1 y) x)) hInR))), (λ(hInInv2:(DOPair(x, y) ∈ RelConverse(RelConverse(R)))). (fst(((hInv1 y) x)) (fst(((hInv2 x) y)) hInInv2)))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-107 `thm_inter_assoc` (Derived)

- **Identifier:** `thm_inter_assoc` (`NBG-107`, kind: `Derived`)
- **Statement (Unicode):** `Π(z:Class), Π(A:Class), Π(B:Class), Π(C:Class), ((((z ∈ A) × (z ∈ B)) × (z ∈ C)) → ((z ∈ A) × ((z ∈ B) × (z ∈ C))))`
- **Statement (ASCII):** `Pi(z:Class), Pi(A:Class), Pi(B:Class), Pi(C:Class), ((((z in A) * (z in B)) * (z in C)) -> ((z in A) * ((z in B) * (z in C))))`
- **Proof Term:** `(λ(z:Class). (λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(h:(((z ∈ A) × (z ∈ B)) × (z ∈ C))). ⟨fst(fst(h)), ⟨snd(fst(h)), snd(h)⟩⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-108 `thm_union_distrib_inter` (Derived)

- **Identifier:** `thm_union_distrib_inter` (`NBG-108`, kind: `Derived`)
- **Statement (Unicode):** `Π(z:Class), Π(X:Class), Π(Y:Class), Π(Z:Class), ((Π(C:Prop), (((z ∈ X) → C) → ((((z ∈ Y) × (z ∈ Z)) → C) → C))) → ((Π(C:Prop), (((z ∈ X) → C) → (((z ∈ Y) → C) → C))) × (Π(C:Prop), (((z ∈ X) → C) → (((z ∈ Z) → C) → C)))))`
- **Statement (ASCII):** `Pi(z:Class), Pi(X:Class), Pi(Y:Class), Pi(Z:Class), ((Pi(C:Prop), (((z in X) -> C) -> ((((z in Y) * (z in Z)) -> C) -> C))) -> ((Pi(C:Prop), (((z in X) -> C) -> (((z in Y) -> C) -> C))) * (Pi(C:Prop), (((z in X) -> C) -> (((z in Z) -> C) -> C)))))`
- **Proof Term:** `(λ(z:Class). (λ(X:Class). (λ(Y:Class). (λ(Z:Class). (λ(hOr:Π(C:Prop), (((z ∈ X) → C) → ((((z ∈ Y) × (z ∈ Z)) → C) → C))). ⟨(λ(C:Prop). (λ(fX:((z ∈ X) → C)). (λ(fY:((z ∈ Y) → C)). (((hOr C) fX) (λ(hYZ:((z ∈ Y) × (z ∈ Z))). (fY fst(hYZ))))))), (λ(C:Prop). (λ(fX:((z ∈ X) → C)). (λ(fZ:((z ∈ Z) → C)). (((hOr C) fX) (λ(hYZ:((z ∈ Y) × (z ∈ Z))). (fZ snd(hYZ)))))))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-109 `thm_dunaev_pair_fst_snd_eq` (Derived)

- **Identifier:** `thm_dunaev_pair_fst_snd_eq` (`NBG-109`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), ((DOPair(a, b) = DOPair(c, d)) → ((a = c) × (b = d)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), ((DOPair(a, b) = DOPair(c, d)) -> ((a = c) * (b = d)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). (((((λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D)))⟩))))) a) b) c) d)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-110 `thm_cantor_no_surjection_power` (Derived)

- **Identifier:** `thm_cantor_no_surjection_power` (`NBG-110`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(F:Class), Π(D:Class), ((Π(x:Class), ((x ∈ D) ↔ ((x ∈ A) × ((x ∈ ValOf(F, x)) → 𝟘)))) → ((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × (Π(z:Class), ((z ∈ D) ↔ (z ∈ ValOf(F, a))))) → C)) → C)) → 𝟘))`
- **Statement (ASCII):** `Pi(A:Class), Pi(F:Class), Pi(D:Class), ((Pi(x:Class), ((x in D) <-> ((x in A) * ((x in ValOf(F, x)) -> Void)))) -> ((Pi(C:Prop), ((Pi(a:Class), (((a in A) * (Pi(z:Class), ((z in D) <-> (z in ValOf(F, a))))) -> C)) -> C)) -> Void))`
- **Proof Term:** `(λ(A:Class). (λ(F:Class). (λ(D:Class). (λ(hDiag:Π(x:Class), ((x ∈ D) ↔ ((x ∈ A) × ((x ∈ ValOf(F, x)) → 𝟘)))). (λ(hSurj:Π(C:Prop), ((Π(a:Class), (((a ∈ A) × (Π(z:Class), ((z ∈ D) ↔ (z ∈ ValOf(F, a))))) → C)) → C)). ((hSurj 𝟘) (λ(a:Class). (λ(hA:((a ∈ A) × (Π(z:Class), ((z ∈ D) ↔ (z ∈ ValOf(F, a)))))). ((λ(hInD:(a ∈ D)). (snd((fst((hDiag a)) hInD)) (fst((snd(hA) a)) hInD))) (snd((hDiag a)) ⟨fst(hA), (λ(hInFa:(a ∈ ValOf(F, a))). ((λ(hInD:(a ∈ D)). (snd((fst((hDiag a)) hInD)) (fst((snd(hA) a)) hInD))) (snd((snd(hA) a)) hInFa)))⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-111 `thm_ord_succ_trans` (Derived)

- **Identifier:** `thm_ord_succ_trans` (`NBG-111`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(x:Class), (((Π(u:Class), ((u ∈ a) → (u ⊆ a))) × ((x ⊆ a) → (x ⊆ SuccOrd(a)))) → ((x ∈ a) → (x ⊆ SuccOrd(a))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(x:Class), (((Pi(u:Class), ((u in a) -> (u c= a))) * ((x c= a) -> (x c= SuccOrd(a)))) -> ((x in a) -> (x c= SuccOrd(a))))`
- **Proof Term:** `(λ(a:Class). (λ(x:Class). (λ(hTransSucc:((Π(u:Class), ((u ∈ a) → (u ⊆ a))) × ((x ⊆ a) → (x ⊆ SuccOrd(a))))). (λ(hxInA:(x ∈ a)). (snd(hTransSucc) ((fst(hTransSucc) x) hxInA))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-112 `thm_knaster_tarski_post_fixed` (Derived)

- **Identifier:** `thm_knaster_tarski_post_fixed` (`NBG-112`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(X:Class), ((Π(B:Class), Π(C:Class), ((B ⊆ C) → (ValOf(F, B) ⊆ ValOf(F, C)))) → (((A ⊆ X) × (ValOf(F, X) ⊆ X)) → (ValOf(F, A) ⊆ X)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(X:Class), ((Pi(B:Class), Pi(C:Class), ((B c= C) -> (ValOf(F, B) c= ValOf(F, C)))) -> (((A c= X) * (ValOf(F, X) c= X)) -> (ValOf(F, A) c= X)))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(X:Class). (λ(hMono:Π(B:Class), Π(C:Class), ((B ⊆ C) → (ValOf(F, B) ⊆ ValOf(F, C)))). (λ(hPost:((A ⊆ X) × (ValOf(F, X) ⊆ X))). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) ValOf(F, A)) X)) (λ(z:Class). (λ(hz:(z ∈ ValOf(F, A))). (((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) ValOf(F, X)) X)) snd(hPost)) z) (((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) ValOf(F, A)) ValOf(F, X))) (((hMono A) X) fst(hPost))) z) hz))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-113 `thm_dunaev_rel_comp_assoc_proj` (Derived)

- **Identifier:** `thm_dunaev_rel_comp_assoc_proj` (`NBG-113`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(S:Class), Π(T:Class), Π(x:Class), Π(w:Class), ((Π(C:Prop), ((Π(v:Class), (((Π(C:Prop), ((Π(u:Class), (((DOPair(x, u) ∈ R) × (DOPair(u, v) ∈ S)) → C)) → C)) × (DOPair(v, w) ∈ T)) → C)) → C)) → Π(C:Prop), ((Π(u:Class), (((DOPair(x, u) ∈ R) × (Π(C:Prop), ((Π(v:Class), (((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T)) → C)) → C))) → C)) → C))`
- **Statement (ASCII):** `Pi(R:Class), Pi(S:Class), Pi(T:Class), Pi(x:Class), Pi(w:Class), ((Pi(C:Prop), ((Pi(v:Class), (((Pi(C:Prop), ((Pi(u:Class), (((DOPair(x, u) in R) * (DOPair(u, v) in S)) -> C)) -> C)) * (DOPair(v, w) in T)) -> C)) -> C)) -> Pi(C:Prop), ((Pi(u:Class), (((DOPair(x, u) in R) * (Pi(C:Prop), ((Pi(v:Class), (((DOPair(u, v) in S) * (DOPair(v, w) in T)) -> C)) -> C))) -> C)) -> C))`
- **Proof Term:** `(λ(R:Class). (λ(S:Class). (λ(T:Class). (λ(x:Class). (λ(w:Class). (λ(hComp:Π(C:Prop), ((Π(v:Class), (((Π(C:Prop), ((Π(u:Class), (((DOPair(x, u) ∈ R) × (DOPair(u, v) ∈ S)) → C)) → C)) × (DOPair(v, w) ∈ T)) → C)) → C)). ((hComp Π(C:Prop), ((Π(u:Class), (((DOPair(x, u) ∈ R) × (Π(C:Prop), ((Π(v:Class), (((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T)) → C)) → C))) → C)) → C)) (λ(v:Class). (λ(hv:((Π(C:Prop), ((Π(u:Class), (((DOPair(x, u) ∈ R) × (DOPair(u, v) ∈ S)) → C)) → C)) × (DOPair(v, w) ∈ T))). ((fst(hv) Π(C:Prop), ((Π(u:Class), (((DOPair(x, u) ∈ R) × (Π(C:Prop), ((Π(v:Class), (((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T)) → C)) → C))) → C)) → C)) (λ(u:Class). (λ(hu:((DOPair(x, u) ∈ R) × (DOPair(u, v) ∈ S))). (λ(C:Prop). (λ(k:Π(u:Class), (((DOPair(x, u) ∈ R) × (Π(C:Prop), ((Π(v:Class), (((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T)) → C)) → C))) → C)). ((k u) ⟨fst(hu), (λ(C:Prop). (λ(k:Π(v:Class), (((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T)) → C)). ((k v) ⟨snd(hu), snd(hv)⟩)))⟩)))))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-114 `thm_universe_power_pair_closure` (Derived)

- **Identifier:** `thm_universe_power_pair_closure` (`NBG-114`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(A:Class), Π(B:Class), (((Π(X:Class), ((X ∈ U) → (𝒫(X) ∈ U))) × (Π(X:Class), Π(Y:Class), (((X ∈ U) × (Y ∈ U)) → (DOPair(X, Y) ∈ U)))) → (((A ∈ U) × (B ∈ U)) → (DOPair(𝒫(A), 𝒫(B)) ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(A:Class), Pi(B:Class), (((Pi(X:Class), ((X in U) -> (Power(X) in U))) * (Pi(X:Class), Pi(Y:Class), (((X in U) * (Y in U)) -> (DOPair(X, Y) in U)))) -> (((A in U) * (B in U)) -> (DOPair(Power(A), Power(B)) in U)))`
- **Proof Term:** `(λ(U:Class). (λ(A:Class). (λ(B:Class). (λ(hUniv:((Π(X:Class), ((X ∈ U) → (𝒫(X) ∈ U))) × (Π(X:Class), Π(Y:Class), (((X ∈ U) × (Y ∈ U)) → (DOPair(X, Y) ∈ U))))). (λ(hAB:((A ∈ U) × (B ∈ U))). (((snd(hUniv) 𝒫(A)) 𝒫(B)) ⟨((fst(hUniv) A) fst(hAB)), ((fst(hUniv) B) snd(hAB))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-115 `thm_dunaev_pair_refl_conj` (Derived)

- **Identifier:** `thm_dunaev_pair_refl_conj` (`NBG-115`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:Class), Π(x:Class), Π(p:Class), ((DOPair(x, p) = DOPair(x, p)) × (((p ∈ P) × (x ∈ V)) → ((DOPair(x, p) = DOPair(x, p)) × (x ∈ V))))`
- **Statement (ASCII):** `Pi(P:Class), Pi(x:Class), Pi(p:Class), ((DOPair(x, p) = DOPair(x, p)) * (((p in P) * (x in V)) -> ((DOPair(x, p) = DOPair(x, p)) * (x in V))))`
- **Proof Term:** `(λ(P:Class). (λ(x:Class). (λ(p:Class). ⟨refl(DOPair(x, p)), (λ(hCond:((p ∈ P) × (x ∈ V))). ⟨refl(DOPair(x, p)), snd(hCond)⟩)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-116 `thm_eq_sym_with_ord` (Derived)

- **Identifier:** `thm_eq_sym_with_ord` (`NBG-116`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(a:Class), ((Ord(a) × (ValOf(F, a) = a)) → (Ord(a) × (a = ValOf(F, a))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(a:Class), ((Ord(a) * (ValOf(F, a) = a)) -> (Ord(a) * (a = ValOf(F, a))))`
- **Proof Term:** `(λ(F:Class). (λ(a:Class). (λ(hFix:(Ord(a) × (ValOf(F, a) = a))). ⟨fst(hFix), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(F, a)) a) snd(hFix))⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-117 `thm_union_in_inter_of_union_closed` (Derived)

- **Identifier:** `thm_union_in_inter_of_union_closed` (`NBG-117`, kind: `Derived`)
- **Statement (Unicode):** `Π(C1:Class), Π(C2:Class), Π(B:Class), ((((B ⊆ C1) × (B ⊆ C2)) × ((Π(D:Class), ((D ⊆ C1) → (⋃(D) ∈ C1))) × (Π(D:Class), ((D ⊆ C2) → (⋃(D) ∈ C2))))) → (⋃(B) ∈ (C1 ∩ C2)))`
- **Statement (ASCII):** `Pi(C1:Class), Pi(C2:Class), Pi(B:Class), ((((B c= C1) * (B c= C2)) * ((Pi(D:Class), ((D c= C1) -> (Union(D) in C1))) * (Pi(D:Class), ((D c= C2) -> (Union(D) in C2))))) -> (Union(B) in (C1 n* C2)))`
- **Proof Term:** `(λ(C1:Class). (λ(C2:Class). (λ(B:Class). (λ(hClub:(((B ⊆ C1) × (B ⊆ C2)) × ((Π(D:Class), ((D ⊆ C1) → (⋃(D) ∈ C1))) × (Π(D:Class), ((D ⊆ C2) → (⋃(D) ∈ C2)))))). (snd(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). let res:((z ∈ A) × (z ∈ B)) = h in res), (λ(h:((z ∈ A) × (z ∈ B))). let res:(z ∈ (A ∩ B)) = h in res)⟩))) C1) C2) ⋃(B))) ⟨((fst(snd(hClub)) B) fst(fst(hClub))), ((snd(snd(hClub)) B) snd(fst(hClub)))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-119 `thm_eq_sym_with_pair_member` (Derived)

- **Identifier:** `thm_eq_sym_with_pair_member` (`NBG-119`, kind: `Derived`)
- **Statement (Unicode):** `Π(u:Class), Π(v:Class), Π(p:Class), Π(b:Class), (((DOPair(u, p) ∈ b) × (u = v)) → ((DOPair(u, p) ∈ b) × (v = u)))`
- **Statement (ASCII):** `Pi(u:Class), Pi(v:Class), Pi(p:Class), Pi(b:Class), (((DOPair(u, p) in b) * (u = v)) -> ((DOPair(u, p) in b) * (v = u)))`
- **Proof Term:** `(λ(u:Class). (λ(v:Class). (λ(p:Class). (λ(b:Class). (λ(hBval:((DOPair(u, p) ∈ b) × (u = v))). ⟨fst(hBval), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) u) v) snd(hBval))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-124 `thm_subclass_union_empty` (Derived)

- **Identifier:** `thm_subclass_union_empty` (`NBG-124`, kind: `Derived`)
- **Statement (Unicode):** `Π(L:Class), ((L ⊆ (L ∪ ∅)) × (∅ ⊆ L))`
- **Statement (ASCII):** `Pi(L:Class), ((L c= (L u+ EmptySet)) * (EmptySet c= L))`
- **Proof Term:** `(λ(L:Class). ⟨(((λ(A:Class). (λ(B:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) A) (A ∪ B))) (λ(z:Class). (λ(hz:(z ∈ A)). (snd(((((λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∪ B))). let res:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C)) = h in res), (λ(h:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C))). let res:(z ∈ (A ∪ B)) = h in res)⟩))) A) B) z)) (λ(C:Prop). (λ(fa:((z ∈ A) → C)). (λ(fb:((z ∈ B) → C)). (fa hz)))))))))) L) ∅), ((λ(X:Class). (λ(z:Class). (λ(h:(z ∈ ∅)). pst_false_elim((z ∈ X), pst_empty_no_elements(z, h))))) L)⟩)`
- **Axioms Used:** `pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-125 `thm_subclass_transfer_pair_member` (Derived)

- **Identifier:** `thm_subclass_transfer_pair_member` (`NBG-125`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(B:Class), Π(x:Class), Π(y:Class), (((F ⊆ B) × ((x ∈ B) × (DOPair(x, y) ∈ F))) → ((x ∈ B) × (DOPair(x, y) ∈ B)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(B:Class), Pi(x:Class), Pi(y:Class), (((F c= B) * ((x in B) * (DOPair(x, y) in F))) -> ((x in B) * (DOPair(x, y) in B)))`
- **Proof Term:** `(λ(F:Class). (λ(B:Class). (λ(x:Class). (λ(y:Class). (λ(hFam:((F ⊆ B) × ((x ∈ B) × (DOPair(x, y) ∈ F)))). ⟨fst(snd(hFam)), (((fst((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) F) B)) fst(hFam)) DOPair(x, y)) snd(snd(hFam)))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-127 `thm_eq_sym_mutual_inverse_values` (Derived)

- **Identifier:** `thm_eq_sym_mutual_inverse_values` (`NBG-127`, kind: `Derived`)
- **Statement (Unicode):** `Π(Phi:Class), Π(Psi:Class), Π(u:Class), (((ValOf(Phi, ValOf(Psi, u)) = u) × (ValOf(Psi, ValOf(Phi, u)) = u)) → ((u = ValOf(Phi, ValOf(Psi, u))) × (u = ValOf(Psi, ValOf(Phi, u)))))`
- **Statement (ASCII):** `Pi(Phi:Class), Pi(Psi:Class), Pi(u:Class), (((ValOf(Phi, ValOf(Psi, u)) = u) * (ValOf(Psi, ValOf(Phi, u)) = u)) -> ((u = ValOf(Phi, ValOf(Psi, u))) * (u = ValOf(Psi, ValOf(Phi, u)))))`
- **Proof Term:** `(λ(Phi:Class). (λ(Psi:Class). (λ(u:Class). (λ(hRT:((ValOf(Phi, ValOf(Psi, u)) = u) × (ValOf(Psi, ValOf(Phi, u)) = u))). ⟨((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(Phi, ValOf(Psi, u))) u) fst(hRT)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(Psi, ValOf(Phi, u))) u) snd(hRT))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-129 `thm_closed_under_composite_value` (Derived)

- **Identifier:** `thm_closed_under_composite_value` (`NBG-129`, kind: `Derived`)
- **Statement (Unicode):** `Π(Pos:Class), Π(Pt:Class), Π(Vpot:Class), Π(u:Class), (((Π(f:Class), ((f ∈ Pos) → (ValOf(Pt, f) ∈ Pos))) × ((Π(f:Class), ((f ∈ Pos) → (ValOf(Vpot, f) ∈ Pos))) × (u ∈ Pos))) → (ValOf(Pt, ValOf(Vpot, u)) ∈ Pos))`
- **Statement (ASCII):** `Pi(Pos:Class), Pi(Pt:Class), Pi(Vpot:Class), Pi(u:Class), (((Pi(f:Class), ((f in Pos) -> (ValOf(Pt, f) in Pos))) * ((Pi(f:Class), ((f in Pos) -> (ValOf(Vpot, f) in Pos))) * (u in Pos))) -> (ValOf(Pt, ValOf(Vpot, u)) in Pos))`
- **Proof Term:** `(λ(Pos:Class). (λ(Pt:Class). (λ(Vpot:Class). (λ(u:Class). (λ(hFK:((Π(f:Class), ((f ∈ Pos) → (ValOf(Pt, f) ∈ Pos))) × ((Π(f:Class), ((f ∈ Pos) → (ValOf(Vpot, f) ∈ Pos))) × (u ∈ Pos)))). ((fst(hFK) ValOf(Vpot, u)) ((fst(snd(hFK)) u) snd(snd(hFK)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-150 `thm_reflexive_pair_on_members` (Derived)

- **Identifier:** `thm_reflexive_pair_on_members` (`NBG-150`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(A:Class), (((Π(x:Class), Π(y:Class), (((x ∈ A) × (DOPair(x, y) ∈ R)) → (y ∈ A))) × (Π(x:Class), (DOPair(x, x) ∈ R))) → Π(x:Class), ((x ∈ A) → ((x ∈ A) × (DOPair(x, x) ∈ R))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(A:Class), (((Pi(x:Class), Pi(y:Class), (((x in A) * (DOPair(x, y) in R)) -> (y in A))) * (Pi(x:Class), (DOPair(x, x) in R))) -> Pi(x:Class), ((x in A) -> ((x in A) * (DOPair(x, x) in R))))`
- **Proof Term:** `(λ(R:Class). (λ(A:Class). (λ(hSatRefl:((Π(x:Class), Π(y:Class), (((x ∈ A) × (DOPair(x, y) ∈ R)) → (y ∈ A))) × (Π(x:Class), (DOPair(x, x) ∈ R)))). (λ(x:Class). (λ(hxA:(x ∈ A)). ⟨(((fst(hSatRefl) x) x) ⟨hxA, (snd(hSatRefl) x)⟩), (snd(hSatRefl) x)⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-221 `thm_limit_ordinal_successor_closure_proj` (Derived)

- **Identifier:** `thm_limit_ordinal_successor_closure_proj` (`NBG-221`, kind: `Derived`)
- **Statement (Unicode):** `Π(kap:Class), Π(b:Class), (((Ord(kap) × ((∅ ∈ kap) × (Π(a:Class), ((a ∈ kap) → (SuccOrd(a) ∈ kap))))) × (b ∈ kap)) → (Ord(kap) × ((∅ ∈ kap) × (SuccOrd(b) ∈ kap))))`
- **Statement (ASCII):** `Pi(kap:Class), Pi(b:Class), (((Ord(kap) * ((EmptySet in kap) * (Pi(a:Class), ((a in kap) -> (SuccOrd(a) in kap))))) * (b in kap)) -> (Ord(kap) * ((EmptySet in kap) * (SuccOrd(b) in kap))))`
- **Proof Term:** `(λ(kap:Class). (λ(b:Class). (λ(h:((Ord(kap) × ((∅ ∈ kap) × (Π(a:Class), ((a ∈ kap) → (SuccOrd(a) ∈ kap))))) × (b ∈ kap))). ⟨fst(fst(h)), ⟨fst(snd(fst(h))), ((snd(snd(fst(h))) b) snd(h))⟩⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-222 `thm_universe_indexed_union_identity_union_step` (Derived)

- **Identifier:** `thm_universe_indexed_union_identity_union_step` (`NBG-222`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(x:Class), ((((x ∈ U) → (DOPair(x, IdMor(x)) ∈ U)) × ((DOPair(x, IdMor(x)) ∈ U) → (⋃(x) ∈ U))) → ((x ∈ U) → (⋃(x) ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(x:Class), ((((x in U) -> (DOPair(x, IdMor(x)) in U)) * ((DOPair(x, IdMor(x)) in U) -> (Union(x) in U))) -> ((x in U) -> (Union(x) in U)))`
- **Proof Term:** `(λ(U:Class). (λ(x:Class). (λ(h:(((x ∈ U) → (DOPair(x, IdMor(x)) ∈ U)) × ((DOPair(x, IdMor(x)) ∈ U) → (⋃(x) ∈ U)))). (λ(hxU:(x ∈ U)). (snd(h) (fst(h) hxU))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-223 `thm_universe_inter_on_limit_irreflexivity_step` (Derived)

- **Identifier:** `thm_universe_inter_on_limit_irreflexivity_step` (`NBG-223`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(kap:Class), Π(a:Class), (((((a ∈ kap) → (SuccOrd(a) ∈ U)) × ((SuccOrd(a) ∈ U) → (kap ∈ kap))) × (((kap ∈ kap) → 𝟘) × (a ∈ kap))) → 𝟘)`
- **Statement (ASCII):** `Pi(U:Class), Pi(kap:Class), Pi(a:Class), (((((a in kap) -> (SuccOrd(a) in U)) * ((SuccOrd(a) in U) -> (kap in kap))) * (((kap in kap) -> Void) * (a in kap))) -> Void)`
- **Proof Term:** `(λ(U:Class). (λ(kap:Class). (λ(a:Class). (λ(h:((((a ∈ kap) → (SuccOrd(a) ∈ U)) × ((SuccOrd(a) ∈ U) → (kap ∈ kap))) × (((kap ∈ kap) → 𝟘) × (a ∈ kap)))). (fst(snd(h)) (snd(fst(h)) (fst(fst(h)) snd(snd(h)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-224 `thm_von_neumann_stage_sub_universe_step` (Derived)

- **Identifier:** `thm_von_neumann_stage_sub_universe_step` (`NBG-224`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(Vstage:Class), Π(kap:Class), Π(a:Class), Π(x:Class), (((((a ∈ kap) → (ValOf(Vstage, a) ∈ U)) × ((ValOf(Vstage, a) ∈ U) → ((x ∈ ValOf(Vstage, a)) → (x ∈ U)))) × ((a ∈ kap) × (x ∈ ValOf(Vstage, a)))) → (x ∈ U))`
- **Statement (ASCII):** `Pi(U:Class), Pi(Vstage:Class), Pi(kap:Class), Pi(a:Class), Pi(x:Class), (((((a in kap) -> (ValOf(Vstage, a) in U)) * ((ValOf(Vstage, a) in U) -> ((x in ValOf(Vstage, a)) -> (x in U)))) * ((a in kap) * (x in ValOf(Vstage, a)))) -> (x in U))`
- **Proof Term:** `(λ(U:Class). (λ(Vstage:Class). (λ(kap:Class). (λ(a:Class). (λ(x:Class). (λ(h:((((a ∈ kap) → (ValOf(Vstage, a) ∈ U)) × ((ValOf(Vstage, a) ∈ U) → ((x ∈ ValOf(Vstage, a)) → (x ∈ U)))) × ((a ∈ kap) × (x ∈ ValOf(Vstage, a))))). ((snd(fst(h)) (fst(fst(h)) fst(snd(h)))) snd(snd(h)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-225 `thm_universe_sub_von_neumann_stage_rank_step` (Derived)

- **Identifier:** `thm_universe_sub_von_neumann_stage_rank_step` (`NBG-225`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(Vstage:Class), Π(RankOp:Class), Π(kap:Class), Π(x:Class), (((((x ∈ U) → (SuccOrd(ValOf(RankOp, x)) ∈ kap)) × ((x ∈ U) → (x ∈ ValOf(Vstage, SuccOrd(ValOf(RankOp, x)))))) × (((SuccOrd(ValOf(RankOp, x)) ∈ kap) × (x ∈ ValOf(Vstage, SuccOrd(ValOf(RankOp, x))))) → (x ∈ ValOf(Vstage, kap)))) → ((x ∈ U) → (x ∈ ValOf(Vstage, kap))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(Vstage:Class), Pi(RankOp:Class), Pi(kap:Class), Pi(x:Class), (((((x in U) -> (SuccOrd(ValOf(RankOp, x)) in kap)) * ((x in U) -> (x in ValOf(Vstage, SuccOrd(ValOf(RankOp, x)))))) * (((SuccOrd(ValOf(RankOp, x)) in kap) * (x in ValOf(Vstage, SuccOrd(ValOf(RankOp, x))))) -> (x in ValOf(Vstage, kap)))) -> ((x in U) -> (x in ValOf(Vstage, kap))))`
- **Proof Term:** `(λ(U:Class). (λ(Vstage:Class). (λ(RankOp:Class). (λ(kap:Class). (λ(x:Class). (λ(h:((((x ∈ U) → (SuccOrd(ValOf(RankOp, x)) ∈ kap)) × ((x ∈ U) → (x ∈ ValOf(Vstage, SuccOrd(ValOf(RankOp, x)))))) × (((SuccOrd(ValOf(RankOp, x)) ∈ kap) × (x ∈ ValOf(Vstage, SuccOrd(ValOf(RankOp, x))))) → (x ∈ ValOf(Vstage, kap))))). (λ(hxU:(x ∈ U)). (snd(h) ⟨(fst(fst(h)) hxU), (snd(fst(h)) hxU)⟩))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-226 `thm_domain_restriction_elem_iff` (Derived)

- **Identifier:** `thm_domain_restriction_elem_iff` (`NBG-226`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(z:Class), ((z ∈ Restrict(F, A)) ↔ ((z ∈ F) × (pr1(z) ∈ A)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(z:Class), ((z in Restrict(F, A)) <-> ((z in F) * (pr1(z) in A)))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(z:Class). ⟨(λ(h:(z ∈ Restrict(F, A))). let res:((z ∈ F) × (pr1(z) ∈ A)) = h in res), (λ(h:((z ∈ F) × (pr1(z) ∈ A))). let res:(z ∈ Restrict(F, A)) = h in res)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-227 `thm_transfinite_approx_coherence_step` (Derived)

- **Identifier:** `thm_transfinite_approx_coherence_step` (`NBG-227`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:Class), Π(g:Class), Π(h:Class), Π(B:Class), (((((B ∈ Dom(g)) → (ValOf(g, B) = ValOf(G, Restrict(g, B)))) × (((B ∈ Dom(h)) × (Restrict(g, B) = Restrict(h, B))) → (ValOf(h, B) = ValOf(G, Restrict(g, B))))) × (((B ∈ Dom(g)) × (B ∈ Dom(h))) × (Restrict(g, B) = Restrict(h, B)))) → ((ValOf(g, B) = ValOf(G, Restrict(g, B))) × (ValOf(g, B) = ValOf(h, B))))`
- **Statement (ASCII):** `Pi(G:Class), Pi(g:Class), Pi(h:Class), Pi(B:Class), (((((B in Dom(g)) -> (ValOf(g, B) = ValOf(G, Restrict(g, B)))) * (((B in Dom(h)) * (Restrict(g, B) = Restrict(h, B))) -> (ValOf(h, B) = ValOf(G, Restrict(g, B))))) * (((B in Dom(g)) * (B in Dom(h))) * (Restrict(g, B) = Restrict(h, B)))) -> ((ValOf(g, B) = ValOf(G, Restrict(g, B))) * (ValOf(g, B) = ValOf(h, B))))`
- **Proof Term:** `(λ(G:Class). (λ(g:Class). (λ(h:Class). (λ(B:Class). (λ(hyp:((((B ∈ Dom(g)) → (ValOf(g, B) = ValOf(G, Restrict(g, B)))) × (((B ∈ Dom(h)) × (Restrict(g, B) = Restrict(h, B))) → (ValOf(h, B) = ValOf(G, Restrict(g, B))))) × (((B ∈ Dom(g)) × (B ∈ Dom(h))) × (Restrict(g, B) = Restrict(h, B))))). ⟨(fst(fst(hyp)) fst(fst(snd(hyp)))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(g, B)) ValOf(G, Restrict(g, B))) ValOf(h, B)) (fst(fst(hyp)) fst(fst(snd(hyp))))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(h, B)) ValOf(G, Restrict(g, B))) (snd(fst(hyp)) ⟨snd(fst(snd(hyp))), snd(snd(hyp))⟩)))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-228 `thm_transfinite_recursion_equation_step` (Derived)

- **Identifier:** `thm_transfinite_recursion_equation_step` (`NBG-228`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:Class), Π(F:Class), Π(g:Class), Π(A:Class), ((((A ∈ Dom(g)) × (Restrict(F, A) = Restrict(g, A))) → (ValOf(g, A) = ValOf(G, Restrict(F, A)))) → (((ValOf(F, A) = ValOf(g, A)) × ((A ∈ Dom(g)) × (Restrict(F, A) = Restrict(g, A)))) → (ValOf(F, A) = ValOf(G, Restrict(F, A)))))`
- **Statement (ASCII):** `Pi(G:Class), Pi(F:Class), Pi(g:Class), Pi(A:Class), ((((A in Dom(g)) * (Restrict(F, A) = Restrict(g, A))) -> (ValOf(g, A) = ValOf(G, Restrict(F, A)))) -> (((ValOf(F, A) = ValOf(g, A)) * ((A in Dom(g)) * (Restrict(F, A) = Restrict(g, A)))) -> (ValOf(F, A) = ValOf(G, Restrict(F, A)))))`
- **Proof Term:** `(λ(G:Class). (λ(F:Class). (λ(g:Class). (λ(A:Class). (λ(hLaw:(((A ∈ Dom(g)) × (Restrict(F, A) = Restrict(g, A))) → (ValOf(g, A) = ValOf(G, Restrict(F, A))))). (λ(w:((ValOf(F, A) = ValOf(g, A)) × ((A ∈ Dom(g)) × (Restrict(F, A) = Restrict(g, A))))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(F, A)) ValOf(g, A)) ValOf(G, Restrict(F, A))) fst(w)) (hLaw snd(w)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-229 `thm_transfinite_recursion_uniqueness_step` (Derived)

- **Identifier:** `thm_transfinite_recursion_uniqueness_step` (`NBG-229`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:Class), Π(F:Class), Π(H:Class), Π(A:Class), (((((A ∈ On) → (ValOf(F, A) = ValOf(G, Restrict(F, A)))) × (((A ∈ On) × (Restrict(F, A) = Restrict(H, A))) → (ValOf(H, A) = ValOf(G, Restrict(F, A))))) × ((A ∈ On) × (Restrict(F, A) = Restrict(H, A)))) → ((ValOf(F, A) = ValOf(G, Restrict(F, A))) × (ValOf(F, A) = ValOf(H, A))))`
- **Statement (ASCII):** `Pi(G:Class), Pi(F:Class), Pi(H:Class), Pi(A:Class), (((((A in On) -> (ValOf(F, A) = ValOf(G, Restrict(F, A)))) * (((A in On) * (Restrict(F, A) = Restrict(H, A))) -> (ValOf(H, A) = ValOf(G, Restrict(F, A))))) * ((A in On) * (Restrict(F, A) = Restrict(H, A)))) -> ((ValOf(F, A) = ValOf(G, Restrict(F, A))) * (ValOf(F, A) = ValOf(H, A))))`
- **Proof Term:** `(λ(G:Class). (λ(F:Class). (λ(H:Class). (λ(A:Class). (λ(hyp:((((A ∈ On) → (ValOf(F, A) = ValOf(G, Restrict(F, A)))) × (((A ∈ On) × (Restrict(F, A) = Restrict(H, A))) → (ValOf(H, A) = ValOf(G, Restrict(F, A))))) × ((A ∈ On) × (Restrict(F, A) = Restrict(H, A))))). ⟨(fst(fst(hyp)) fst(snd(hyp))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(F, A)) ValOf(G, Restrict(F, A))) ValOf(H, A)) (fst(fst(hyp)) fst(snd(hyp)))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(H, A)) ValOf(G, Restrict(F, A))) (snd(fst(hyp)) snd(hyp))))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-230 `thm_von_neumann_hierarchy_by_transfinite_recursion_step` (Derived)

- **Identifier:** `thm_von_neumann_hierarchy_by_transfinite_recursion_step` (`NBG-230`, kind: `Derived`)
- **Statement (Unicode):** `Π(V:Class), Π(A:Class), Π(Ufam:Class), (((ValOf(V, A) = VonNeumannStepG(Restrict(V, A))) × (VonNeumannStepG(Restrict(V, A)) = Ufam)) → (ValOf(V, A) = Ufam))`
- **Statement (ASCII):** `Pi(V:Class), Pi(A:Class), Pi(Ufam:Class), (((ValOf(V, A) = VonNeumannStepG(Restrict(V, A))) * (VonNeumannStepG(Restrict(V, A)) = Ufam)) -> (ValOf(V, A) = Ufam))`
- **Proof Term:** `(λ(V:Class). (λ(A:Class). (λ(Ufam:Class). (λ(h:((ValOf(V, A) = VonNeumannStepG(Restrict(V, A))) × (VonNeumannStepG(Restrict(V, A)) = Ufam))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(V, A)) VonNeumannStepG(Restrict(V, A))) Ufam) fst(h)) snd(h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-231 `thm_sigma_family_model_dependent_pair_bridge` (Derived)

- **Identifier:** `thm_sigma_family_model_dependent_pair_bridge` (`NBG-231`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), (((Σ(x:Class), Σ(y:Class), (DOPair(x, y) ∈ SigmaModel(B))) → Σ(x:Class), Σ(y:Class), ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) × ((Σ(x:Class), Σ(y:Class), ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → Σ(x:Class), Σ(y:Class), (DOPair(x, y) ∈ SigmaModel(B))))`
- **Statement (ASCII):** `Pi(B:Class), (((Sigma(x:Class), Sigma(y:Class), (DOPair(x, y) in SigmaModel(B))) -> Sigma(x:Class), Sigma(y:Class), ((x in Dom(B)) * (y in ValOf(B, x)))) * ((Sigma(x:Class), Sigma(y:Class), ((x in Dom(B)) * (y in ValOf(B, x)))) -> Sigma(x:Class), Sigma(y:Class), (DOPair(x, y) in SigmaModel(B))))`
- **Proof Term:** `(λ(B:Class). ⟨(λ(w:Σ(x:Class), Σ(y:Class), (DOPair(x, y) ∈ SigmaModel(B))). ⟨fst(w), ⟨fst(snd(w)), snd(snd(w))⟩⟩), (λ(w:Σ(x:Class), Σ(y:Class), ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))). ⟨fst(w), ⟨fst(snd(w)), snd(snd(w))⟩⟩)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-232 `thm_pi_family_model_dependent_product_bridge` (Derived)

- **Identifier:** `thm_pi_family_model_dependent_product_bridge` (`NBG-232`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), Π(f:Class), Π(x:Class), (((f ∈ PiModel(B)) × (x ∈ Dom(B))) → Π(C:Prop), ((Π(y:Class), (((y = ValOf(f, x)) × (y ∈ ValOf(B, x))) → C)) → C))`
- **Statement (ASCII):** `Pi(B:Class), Pi(f:Class), Pi(x:Class), (((f in PiModel(B)) * (x in Dom(B))) -> Pi(C:Prop), ((Pi(y:Class), (((y = ValOf(f, x)) * (y in ValOf(B, x))) -> C)) -> C))`
- **Proof Term:** `(λ(B:Class). (λ(f:Class). (λ(x:Class). (λ(h:((f ∈ PiModel(B)) × (x ∈ Dom(B)))). let sec:Π(u:Class), ((u ∈ Dom(B)) → (ValOf(f, u) ∈ ValOf(B, u))) = let member:(set(f) × (Π(u:Class), ((u ∈ Dom(B)) → (ValOf(f, u) ∈ ValOf(B, u))))) = fst(h) in snd(member) in (λ(C:Prop). (λ(k:Π(y:Class), (((y = ValOf(f, x)) × (y ∈ ValOf(B, x))) → C)). ((k ValOf(f, x)) ⟨refl(ValOf(f, x)), ((sec x) snd(h))⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-233 `thm_reduced_var_subst_hit_and_miss` (Derived)

- **Identifier:** `thm_reduced_var_subst_hit_and_miss` (`NBG-233`, kind: `Derived`)
- **Statement (Unicode):** `Π(t:Class), Π(x:Class), Π(v:Class), Π(u:Class), ((((v = x) × (u ∈ t)) → (u ∈ (SubstVar(t, x) v))) × ((((v = x) → 𝟘) × (u ∈ v)) → (u ∈ (SubstVar(t, x) v))))`
- **Statement (ASCII):** `Pi(t:Class), Pi(x:Class), Pi(v:Class), Pi(u:Class), ((((v = x) * (u in t)) -> (u in (SubstVar(t, x) v))) * ((((v = x) -> Void) * (u in v)) -> (u in (SubstVar(t, x) v))))`
- **Proof Term:** `(λ(t:Class). (λ(x:Class). (λ(v:Class). (λ(u:Class). ⟨(λ(hHit:((v = x) × (u ∈ t))). (λ(C:Prop). (λ(inL:(((v = x) × (u ∈ t)) → C)). (λ(_:((((v = x) → 𝟘) × (u ∈ v)) → C)). (inL hHit))))), (λ(hMiss:(((v = x) → 𝟘) × (u ∈ v))). (λ(C:Prop). (λ(_:(((v = x) × (u ∈ t)) → C)). (λ(inR:((((v = x) → 𝟘) × (u ∈ v)) → C)). (inR hMiss)))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-234 `thm_unary_inter_subset_bin_inter` (Derived)

- **Identifier:** `thm_unary_inter_subset_bin_inter` (`NBG-234`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), Π(A:Class), Π(B:Class), (((A ∈ K) × (B ∈ K)) → (⋂(K) ⊆ (A ∩ B)))`
- **Statement (ASCII):** `Pi(K:Class), Pi(A:Class), Pi(B:Class), (((A in K) * (B in K)) -> (Inter(K) c= (A n* B)))`
- **Proof Term:** `(λ(K:Class). (λ(A:Class). (λ(B:Class). (λ(hAB:((A ∈ K) × (B ∈ K))). (λ(z:Class). (λ(hzInterK:(z ∈ ⋂(K))). let hAll:Π(y:Class), ((y ∈ K) → (z ∈ y)) = let guarded:(set(z) × (Π(y:Class), ((y ∈ K) → (z ∈ y)))) = hzInterK in snd(guarded) in ⟨((hAll A) fst(hAB)), ((hAll B) snd(hAB))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-235 `thm_reduced_var_subst_diagonal_eval` (Derived)

- **Identifier:** `thm_reduced_var_subst_diagonal_eval` (`NBG-235`, kind: `Derived`)
- **Statement (Unicode):** `Π(t:Class), Π(x:Class), Π(u:Class), ((u ∈ t) → (u ∈ (SubstVar(t, x) x)))`
- **Statement (ASCII):** `Pi(t:Class), Pi(x:Class), Pi(u:Class), ((u in t) -> (u in (SubstVar(t, x) x)))`
- **Proof Term:** `(λ(t:Class). (λ(x:Class). (λ(u:Class). (λ(huT:(u ∈ t)). (λ(C:Prop). (λ(inL:(((x = x) × (u ∈ t)) → C)). (λ(_:((((x = x) → 𝟘) × (u ∈ x)) → C)). (inL ⟨refl(x), huT⟩))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-236 `thm_reduced_var_subst_idempotent_self` (Derived)

- **Identifier:** `thm_reduced_var_subst_idempotent_self` (`NBG-236`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(v:Class), Π(u:Class), (((Π(C:Prop), (((v = x) → C) → ((((v = x) → 𝟘) → C) → C))) × (u ∈ v)) → (u ∈ (SubstVar(x, x) v)))`
- **Statement (ASCII):** `Pi(x:Class), Pi(v:Class), Pi(u:Class), (((Pi(C:Prop), (((v = x) -> C) -> ((((v = x) -> Void) -> C) -> C))) * (u in v)) -> (u in (SubstVar(x, x) v)))`
- **Proof Term:** `(λ(x:Class). (λ(v:Class). (λ(u:Class). (λ(h:((Π(C:Prop), (((v = x) → C) → ((((v = x) → 𝟘) → C) → C))) × (u ∈ v))). (((fst(h) (u ∈ (SubstVar(x, x) v))) (λ(hEq:(v = x)). (λ(C:Prop). (λ(inL:(((v = x) × (u ∈ x)) → C)). (λ(_:((((v = x) → 𝟘) × (u ∈ v)) → C)). (inL ⟨hEq, ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(w:Class). (u ∈ w))) v) x) hEq) snd(h))⟩)))))) (λ(hNeq:((v = x) → 𝟘)). (λ(C:Prop). (λ(_:(((v = x) × (u ∈ x)) → C)). (λ(inR:((((v = x) → 𝟘) × (u ∈ v)) → C)). (inR ⟨hNeq, snd(h)⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-237 `thm_intensionality_via_singleton_witness` (Derived)

- **Identifier:** `thm_intensionality_via_singleton_witness` (`NBG-237`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), (((x ∈ {x}) × ((Π(z:Class), ((z ∈ {x}) → (z ∈ {y}))) × (Π(z:Class), ((z ∈ {y}) → (z = y))))) → (x = y))`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), (((x in {x}) * ((Pi(z:Class), ((z in {x}) -> (z in {y}))) * (Pi(z:Class), ((z in {y}) -> (z = y))))) -> (x = y))`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). (λ(h:((x ∈ {x}) × ((Π(z:Class), ((z ∈ {x}) → (z ∈ {y}))) × (Π(z:Class), ((z ∈ {y}) → (z = y)))))). ((snd(snd(h)) x) ((fst(snd(h)) x) fst(h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-238 `thm_irreflexivity_from_well_founded_step` (Derived)

- **Identifier:** `thm_irreflexivity_from_well_founded_step` (`NBG-238`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), (((Π(y:Class), ((y ∈ x) → ((y ∈ y) → 𝟘))) × (x ∈ x)) → 𝟘)`
- **Statement (ASCII):** `Pi(x:Class), (((Pi(y:Class), ((y in x) -> ((y in y) -> Void))) * (x in x)) -> Void)`
- **Proof Term:** `(λ(x:Class). (λ(h:((Π(y:Class), ((y ∈ x) → ((y ∈ y) → 𝟘))) × (x ∈ x))). (((fst(h) x) snd(h)) snd(h))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-239 `thm_burali_forti_ordinal_proper_class_step` (Derived)

- **Identifier:** `thm_burali_forti_ordinal_proper_class_step` (`NBG-239`, kind: `Derived`)
- **Statement (Unicode):** `(((set(On) → (On ∈ On)) × ((On ∈ On) → 𝟘)) → (set(On) → 𝟘))`
- **Statement (ASCII):** `(((set(On) -> (On in On)) * ((On in On) -> Void)) -> (set(On) -> Void))`
- **Proof Term:** `(λ(h:((set(On) → (On ∈ On)) × ((On ∈ On) → 𝟘))). (λ(hSetOn:set(On)). (snd(h) (fst(h) hSetOn))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-240 `thm_exists_exists_swap` (Derived)

- **Identifier:** `thm_exists_exists_swap` (`NBG-240`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → (Class → Prop))), Π(p3:(Class → (Class → Prop))), ((Π(C:Prop), ((Π(a:Class), ((Π(C:Prop), ((Π(b:Class), (((p1 a) × (((p2 b) a) × ((p3 a) b))) → C)) → C)) → C)) → C)) → Π(C:Prop), ((Π(b:Class), ((Π(C:Prop), ((Π(a:Class), (((p1 a) × (((p2 b) a) × ((p3 a) b))) → C)) → C)) → C)) → C))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> (Class -> Prop))), Pi(p3:(Class -> (Class -> Prop))), ((Pi(C:Prop), ((Pi(a:Class), ((Pi(C:Prop), ((Pi(b:Class), (((p1 a) * (((p2 b) a) * ((p3 a) b))) -> C)) -> C)) -> C)) -> C)) -> Pi(C:Prop), ((Pi(b:Class), ((Pi(C:Prop), ((Pi(a:Class), (((p1 a) * (((p2 b) a) * ((p3 a) b))) -> C)) -> C)) -> C)) -> C))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → (Class → Prop))). (λ(p3:(Class → (Class → Prop))). (λ(h:Π(C:Prop), ((Π(a:Class), ((Π(C:Prop), ((Π(b:Class), (((p1 a) × (((p2 b) a) × ((p3 a) b))) → C)) → C)) → C)) → C)). ((h Π(C:Prop), ((Π(b:Class), ((Π(C:Prop), ((Π(a:Class), (((p1 a) × (((p2 b) a) × ((p3 a) b))) → C)) → C)) → C)) → C)) (λ(a:Class). (λ(ha:Π(C:Prop), ((Π(b:Class), (((p1 a) × (((p2 b) a) × ((p3 a) b))) → C)) → C)). ((ha Π(C:Prop), ((Π(b:Class), ((Π(C:Prop), ((Π(a:Class), (((p1 a) × (((p2 b) a) × ((p3 a) b))) → C)) → C)) → C)) → C)) (λ(b:Class). (λ(hb:((p1 a) × (((p2 b) a) × ((p3 a) b)))). (λ(C:Prop). (λ(k:Π(b:Class), ((Π(C:Prop), ((Π(a:Class), (((p1 a) × (((p2 b) a) × ((p3 a) b))) → C)) → C)) → C)). ((k b) (λ(C:Prop). (λ(k:Π(a:Class), (((p1 a) × (((p2 b) a) × ((p3 a) b))) → C)). ((k a) hb))))))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-241 `thm_not_and_to_impl_not` (Derived)

- **Identifier:** `thm_not_and_to_impl_not` (`NBG-241`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), (((p1 × p2) → 𝟘) → (p1 → (p2 → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), (((p1 * p2) -> Void) -> (p1 -> (p2 -> Void)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(hExcl:((p1 × p2) → 𝟘)). (λ(h1:p1). (λ(h2:p2). (hExcl ⟨h1, h2⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-242 `thm_and_modus_ponens_exists` (Derived)

- **Identifier:** `thm_and_modus_ponens_exists` (`NBG-242`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:(Class → Prop)), ((p1 × (p1 → Π(C:Prop), ((Π(s:Class), ((p2 s) → C)) → C))) → Π(C:Prop), ((Π(s:Class), ((p2 s) → C)) → C))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:(Class -> Prop)), ((p1 * (p1 -> Pi(C:Prop), ((Pi(s:Class), ((p2 s) -> C)) -> C))) -> Pi(C:Prop), ((Pi(s:Class), ((p2 s) -> C)) -> C))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:(Class → Prop)). (λ(h:(p1 × (p1 → Π(C:Prop), ((Π(s:Class), ((p2 s) → C)) → C)))). (snd(h) fst(h)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-243 `thm_forall_impl_apply` (Derived)

- **Identifier:** `thm_forall_impl_apply` (`NBG-243`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(g:Class), (((Π(x:Class), ((p1 x) → (p2 x))) × (p1 g)) → (p2 g))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(g:Class), (((Pi(x:Class), ((p1 x) -> (p2 x))) * (p1 g)) -> (p2 g))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(g:Class). (λ(hBorel:((Π(x:Class), ((p1 x) → (p2 x))) × (p1 g))). ((fst(hBorel) g) snd(hBorel))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-244 `thm_binary_rule_apply` (Derived)

- **Identifier:** `thm_binary_rule_apply` (`NBG-244`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → (Class → Prop))), Π(T0:Class), Π(P:Class), ((((p1 T0) × (p1 P)) × (Π(A:Class), Π(B:Class), (((p1 A) × (p1 B)) → ((p2 A) B)))) → ((p2 T0) P))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> (Class -> Prop))), Pi(T0:Class), Pi(P:Class), ((((p1 T0) * (p1 P)) * (Pi(A:Class), Pi(B:Class), (((p1 A) * (p1 B)) -> ((p2 A) B)))) -> ((p2 T0) P))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → (Class → Prop))). (λ(T0:Class). (λ(P:Class). (λ(hDP:(((p1 T0) × (p1 P)) × (Π(A:Class), Π(B:Class), (((p1 A) × (p1 B)) → ((p2 A) B))))). (((snd(hDP) T0) P) fst(hDP)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-245 `thm_and_modus_ponens` (Derived)

- **Identifier:** `thm_and_modus_ponens` (`NBG-245`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), ((p1 × (p1 → p2)) → p2)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), ((p1 * (p1 -> p2)) -> p2)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(hYon:(p1 × (p1 → p2))). (snd(hYon) fst(hYon)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-246 `thm_and_impl_carry` (Derived)

- **Identifier:** `thm_and_impl_carry` (`NBG-246`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((p1 × (p2 → p3)) → (p2 → (p1 × p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((p1 * (p2 -> p3)) -> (p2 -> (p1 * p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(hKan:(p1 × (p2 → p3))). (λ(hSubG:p2). ⟨fst(hKan), (snd(hKan) hSubG)⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-247 `thm_or_and_distrib_right` (Derived)

- **Identifier:** `thm_or_and_distrib_right` (`NBG-247`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((Π(C:Prop), ((p1 → C) → ((p2 → C) → C))) × p3) → Π(C:Prop), (((p1 × p3) → C) → (((p2 × p3) → C) → C)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((Pi(C:Prop), ((p1 -> C) -> ((p2 -> C) -> C))) * p3) -> Pi(C:Prop), (((p1 * p3) -> C) -> (((p2 * p3) -> C) -> C)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((Π(C:Prop), ((p1 → C) → ((p2 → C) → C))) × p3)). (λ(C:Prop). (λ(fL:((p1 × p3) → C)). (λ(fR:((p2 × p3) → C)). (((fst(h) C) (λ(hxX:p1). (fL ⟨hxX, snd(h)⟩))) (λ(hxY:p2). (fR ⟨hxY, snd(h)⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-248 `thm_and_or_distrib_left` (Derived)

- **Identifier:** `thm_and_or_distrib_left` (`NBG-248`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((p1 × (Π(C:Prop), ((p2 → C) → ((p3 → C) → C)))) → Π(C:Prop), (((p1 × p2) → C) → (((p1 × p3) → C) → C)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((p1 * (Pi(C:Prop), ((p2 -> C) -> ((p3 -> C) -> C)))) -> Pi(C:Prop), (((p1 * p2) -> C) -> (((p1 * p3) -> C) -> C)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(p1 × (Π(C:Prop), ((p2 → C) → ((p3 → C) → C))))). (λ(C:Prop). (λ(fL:((p1 × p2) → C)). (λ(fR:((p1 × p3) → C)). (((snd(h) C) (λ(hyY:p2). (fL ⟨fst(h), hyY⟩))) (λ(hyZ:p3). (fR ⟨fst(h), hyZ⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-249 `thm_and_interchange` (Derived)

- **Identifier:** `thm_and_interchange` (`NBG-249`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), (((p1 × p2) × (p3 × p4)) → ((p1 × p3) × (p2 × p4)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), (((p1 * p2) * (p3 * p4)) -> ((p1 * p3) * (p2 * p4)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:((p1 × p2) × (p3 × p4))). ⟨⟨fst(fst(h)), fst(snd(h))⟩, ⟨snd(fst(h)), snd(snd(h))⟩⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-250 `thm_or_both_cases_left` (Derived)

- **Identifier:** `thm_or_both_cases_left` (`NBG-250`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(p2:(Class → Prop)), Π(x:Class), Π(A:Class), ((Π(C:Prop), (((((p1 x) A) × ((p2 x) → 𝟘)) → C) → (((((p1 x) A) × (p2 x)) → C) → C))) → ((p1 x) A))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(p2:(Class -> Prop)), Pi(x:Class), Pi(A:Class), ((Pi(C:Prop), (((((p1 x) A) * ((p2 x) -> Void)) -> C) -> (((((p1 x) A) * (p2 x)) -> C) -> C))) -> ((p1 x) A))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(p2:(Class → Prop)). (λ(x:Class). (λ(A:Class). (λ(hOr:Π(C:Prop), (((((p1 x) A) × ((p2 x) → 𝟘)) → C) → (((((p1 x) A) × (p2 x)) → C) → C))). (((hOr ((p1 x) A)) (λ(hDiff:(((p1 x) A) × ((p2 x) → 𝟘))). fst(hDiff))) (λ(hInter:(((p1 x) A) × (p2 x))). fst(hInter))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-251 `thm_forall_iff_split` (Derived)

- **Identifier:** `thm_forall_iff_split` (`NBG-251`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), ((Π(X:Class), ((p1 X) ↔ (p2 X))) → ((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p2 X) → (p1 X)))))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), ((Pi(X:Class), ((p1 X) <-> (p2 X))) -> ((Pi(X:Class), ((p1 X) -> (p2 X))) * (Pi(X:Class), ((p2 X) -> (p1 X)))))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(hIff:Π(X:Class), ((p1 X) ↔ (p2 X))). ⟨(λ(X:Class). fst((hIff X))), (λ(X:Class). snd((hIff X)))⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-252 `thm_forall_iff_join` (Derived)

- **Identifier:** `thm_forall_iff_join` (`NBG-252`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), (((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p2 X) → (p1 X)))) → Π(X:Class), ((p1 X) ↔ (p2 X)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), (((Pi(X:Class), ((p1 X) -> (p2 X))) * (Pi(X:Class), ((p2 X) -> (p1 X)))) -> Pi(X:Class), ((p1 X) <-> (p2 X)))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(hConj:((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p2 X) → (p1 X))))). (λ(X:Class). ⟨(fst(hConj) X), (snd(hConj) X)⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-253 `thm_and_map_left` (Derived)

- **Identifier:** `thm_and_map_left` (`NBG-253`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × (p1 → p3)) → (p3 × p2))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * (p1 -> p3)) -> (p3 * p2))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × (p1 → p3))). ⟨(snd(h) fst(fst(h))), snd(fst(h))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-254 `thm_and_map_right` (Derived)

- **Identifier:** `thm_and_map_right` (`NBG-254`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × (p2 → p3)) → (p1 × p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * (p2 -> p3)) -> (p1 * p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × (p2 → p3))). ⟨fst(fst(h)), (snd(h) snd(fst(h)))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-255 `thm_xor_elim_left` (Derived)

- **Identifier:** `thm_xor_elim_left` (`NBG-255`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → (Class → Prop))), Π(x:Class), Π(B:Class), (((Π(C:Prop), ((((p1 x) × (((p2 x) B) → 𝟘)) → C) → (((((p2 x) B) × ((p1 x) → 𝟘)) → C) → C))) × ((p1 x) → 𝟘)) → (((p2 x) B) × ((p1 x) → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> (Class -> Prop))), Pi(x:Class), Pi(B:Class), (((Pi(C:Prop), ((((p1 x) * (((p2 x) B) -> Void)) -> C) -> (((((p2 x) B) * ((p1 x) -> Void)) -> C) -> C))) * ((p1 x) -> Void)) -> (((p2 x) B) * ((p1 x) -> Void)))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → (Class → Prop))). (λ(x:Class). (λ(B:Class). (λ(h:((Π(C:Prop), ((((p1 x) × (((p2 x) B) → 𝟘)) → C) → (((((p2 x) B) × ((p1 x) → 𝟘)) → C) → C))) × ((p1 x) → 𝟘))). ⟨(((fst(h) ((p2 x) B)) (λ(hL:((p1 x) × (((p2 x) B) → 𝟘))). pst_false_elim(((p2 x) B), (snd(h) fst(hL))))) (λ(hR:(((p2 x) B) × ((p1 x) → 𝟘))). fst(hR))), snd(h)⟩)))))`
- **Axioms Used:** `pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-256 `thm_xor_elim_right` (Derived)

- **Identifier:** `thm_xor_elim_right` (`NBG-256`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(p2:(Class → Prop)), Π(x:Class), Π(A:Class), (((Π(C:Prop), (((((p1 x) A) × ((p2 x) → 𝟘)) → C) → ((((p2 x) × (((p1 x) A) → 𝟘)) → C) → C))) × ((p2 x) → 𝟘)) → (((p1 x) A) × ((p2 x) → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(p2:(Class -> Prop)), Pi(x:Class), Pi(A:Class), (((Pi(C:Prop), (((((p1 x) A) * ((p2 x) -> Void)) -> C) -> ((((p2 x) * (((p1 x) A) -> Void)) -> C) -> C))) * ((p2 x) -> Void)) -> (((p1 x) A) * ((p2 x) -> Void)))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(p2:(Class → Prop)). (λ(x:Class). (λ(A:Class). (λ(h:((Π(C:Prop), (((((p1 x) A) × ((p2 x) → 𝟘)) → C) → ((((p2 x) × (((p1 x) A) → 𝟘)) → C) → C))) × ((p2 x) → 𝟘))). ⟨(((fst(h) ((p1 x) A)) (λ(hL:(((p1 x) A) × ((p2 x) → 𝟘))). fst(hL))) (λ(hR:((p2 x) × (((p1 x) A) → 𝟘))). pst_false_elim(((p1 x) A), (snd(h) fst(hR))))), snd(h)⟩)))))`
- **Axioms Used:** `pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-257 `thm_modus_ponens_absurd` (Derived)

- **Identifier:** `thm_modus_ponens_absurd` (`NBG-257`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × (p1 → p2)) × (p3 × (p2 → 𝟘))) → 𝟘)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * (p1 -> p2)) * (p3 * (p2 -> Void))) -> Void)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × (p1 → p2)) × (p3 × (p2 → 𝟘)))). (snd(snd(h)) (snd(fst(h)) fst(fst(h))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-258 `thm_and_map_both` (Derived)

- **Identifier:** `thm_and_map_both` (`NBG-258`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), (((p1 × p2) × ((p1 → p3) × (p2 → p4))) → (p3 × p4))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), (((p1 * p2) * ((p1 -> p3) * (p2 -> p4))) -> (p3 * p4))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:((p1 × p2) × ((p1 → p3) × (p2 → p4)))). ⟨(fst(snd(h)) fst(fst(h))), (snd(snd(h)) snd(fst(h)))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-259 `thm_impl_then_and_rule` (Derived)

- **Identifier:** `thm_impl_then_and_rule` (`NBG-259`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), (((p1 → p2) × ((p2 × p3) → p4)) → ((p1 × p3) → p4))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), (((p1 -> p2) * ((p2 * p3) -> p4)) -> ((p1 * p3) -> p4))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(hSymTrans:((p1 → p2) × ((p2 × p3) → p4))). (λ(hPair:(p1 × p3)). (snd(hSymTrans) ⟨(fst(hSymTrans) fst(hPair)), snd(hPair)⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-260 `thm_forall_impl_and_intro` (Derived)

- **Identifier:** `thm_forall_impl_and_intro` (`NBG-260`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(p3:(Class → Prop)), (((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p1 X) → (p3 X)))) → Π(X:Class), ((p1 X) → ((p2 X) × (p3 X))))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(p3:(Class -> Prop)), (((Pi(X:Class), ((p1 X) -> (p2 X))) * (Pi(X:Class), ((p1 X) -> (p3 X)))) -> Pi(X:Class), ((p1 X) -> ((p2 X) * (p3 X))))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(p3:(Class → Prop)). (λ(hBoth:((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p1 X) → (p3 X))))). (λ(X:Class). (λ(hxA:(p1 X)). ⟨((fst(hBoth) X) hxA), ((snd(hBoth) X) hxA)⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-261 `thm_forall_impl_trans_through_and` (Derived)

- **Identifier:** `thm_forall_impl_trans_through_and` (`NBG-261`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(p3:(Class → Prop)), Π(p4:(Class → Prop)), (((Π(X:Class), (((p1 X) × (p2 X)) → (p3 X))) × (Π(X:Class), ((p4 X) → ((p1 X) × (p2 X))))) → Π(X:Class), ((p4 X) → (p3 X)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(p3:(Class -> Prop)), Pi(p4:(Class -> Prop)), (((Pi(X:Class), (((p1 X) * (p2 X)) -> (p3 X))) * (Pi(X:Class), ((p4 X) -> ((p1 X) * (p2 X))))) -> Pi(X:Class), ((p4 X) -> (p3 X)))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(p3:(Class → Prop)). (λ(p4:(Class → Prop)). (λ(h:((Π(X:Class), (((p1 X) × (p2 X)) → (p3 X))) × (Π(X:Class), ((p4 X) → ((p1 X) × (p2 X)))))). (λ(X:Class). (λ(hxD:(p4 X)). ((fst(h) X) ((snd(h) X) hxD)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-262 `thm_impl_trans_and` (Derived)

- **Identifier:** `thm_impl_trans_and` (`NBG-262`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 → p2) × (p2 → p3)) → (p1 → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 -> p2) * (p2 -> p3)) -> (p1 -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 → p2) × (p2 → p3))). (λ(hxy:p1). (snd(h) (fst(h) hxy)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-263 `thm_modus_tollens_absurd` (Derived)

- **Identifier:** `thm_modus_tollens_absurd` (`NBG-263`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), (((p1 → p2) × ((p2 → 𝟘) × p1)) → 𝟘)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), (((p1 -> p2) * ((p2 -> Void) * p1)) -> Void)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(h:((p1 → p2) × ((p2 → 𝟘) × p1))). (fst(snd(h)) (fst(h) snd(snd(h)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-264 `thm_impl_and_to_two_ors` (Derived)

- **Identifier:** `thm_impl_and_to_two_ors` (`NBG-264`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), Π(p5:Prop), (((p1 → (p2 × p3)) × p1) → ((Π(C:Prop), ((p2 → C) → ((p4 → C) → C))) × (Π(C:Prop), ((p5 → C) → ((p3 → C) → C)))))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), Pi(p5:Prop), (((p1 -> (p2 * p3)) * p1) -> ((Pi(C:Prop), ((p2 -> C) -> ((p4 -> C) -> C))) * (Pi(C:Prop), ((p5 -> C) -> ((p3 -> C) -> C)))))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(p5:Prop). (λ(h:((p1 → (p2 × p3)) × p1)). ⟨(λ(C:Prop). (λ(fL:(p2 → C)). (λ(fR:(p4 → C)). (fL fst((fst(h) snd(h))))))), (λ(C:Prop). (λ(gL:(p5 → C)). (λ(gR:(p3 → C)). (gR snd((fst(h) snd(h)))))))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-265 `thm_impl_back_and_forth` (Derived)

- **Identifier:** `thm_impl_back_and_forth` (`NBG-265`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), (((p1 → p2) × (p2 → (p1 × p1))) → (p1 → (p1 × p2)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), (((p1 -> p2) * (p2 -> (p1 * p1))) -> (p1 -> (p1 * p2)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(hDiag:((p1 → p2) × (p2 → (p1 × p1)))). (λ(hxA:p1). ⟨fst((snd(hDiag) (fst(hDiag) hxA))), (fst(hDiag) hxA)⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-266 `thm_transitive_common_upper_bound` (Derived)

- **Identifier:** `thm_transitive_common_upper_bound` (`NBG-266`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), ((Π(x:Class), Π(y:Class), Π(z:Class), ((((p1 x) y) × ((p1 y) z)) → ((p1 x) z))) → (((((p1 a) b) × ((p1 c) b)) × ((p1 b) d)) → (((p1 a) d) × ((p1 c) d))))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), ((Pi(x:Class), Pi(y:Class), Pi(z:Class), ((((p1 x) y) * ((p1 y) z)) -> ((p1 x) z))) -> (((((p1 a) b) * ((p1 c) b)) * ((p1 b) d)) -> (((p1 a) d) * ((p1 c) d))))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). (λ(hTrans:Π(x:Class), Π(y:Class), Π(z:Class), ((((p1 x) y) × ((p1 y) z)) → ((p1 x) z))). (λ(hUB:((((p1 a) b) × ((p1 c) b)) × ((p1 b) d))). ⟨((((hTrans a) b) d) ⟨fst(fst(hUB)), snd(hUB)⟩), ((((hTrans c) b) d) ⟨snd(fst(hUB)), snd(hUB)⟩)⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-267 `thm_transitive_common_lower_bound` (Derived)

- **Identifier:** `thm_transitive_common_lower_bound` (`NBG-267`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), ((Π(x:Class), Π(y:Class), Π(z:Class), ((((p1 x) y) × ((p1 y) z)) → ((p1 x) z))) → ((((p1 d) b) × (((p1 b) a) × ((p1 b) c))) → (((p1 d) a) × ((p1 d) c))))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), ((Pi(x:Class), Pi(y:Class), Pi(z:Class), ((((p1 x) y) * ((p1 y) z)) -> ((p1 x) z))) -> ((((p1 d) b) * (((p1 b) a) * ((p1 b) c))) -> (((p1 d) a) * ((p1 d) c))))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). (λ(hTrans:Π(x:Class), Π(y:Class), Π(z:Class), ((((p1 x) y) × ((p1 y) z)) → ((p1 x) z))). (λ(hLB:(((p1 d) b) × (((p1 b) a) × ((p1 b) c)))). ⟨((((hTrans d) b) a) ⟨fst(hLB), fst(snd(hLB))⟩), ((((hTrans d) b) c) ⟨fst(hLB), snd(snd(hLB))⟩)⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-268 `thm_not_conclusion_to_not_and` (Derived)

- **Identifier:** `thm_not_conclusion_to_not_and` (`NBG-268`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((((p1 × p2) → p3) × (p3 → 𝟘)) → (p1 → (p2 → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((((p1 * p2) -> p3) * (p3 -> Void)) -> (p1 -> (p2 -> Void)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(((p1 × p2) → p3) × (p3 → 𝟘))). (λ(h1:p1). (λ(h2:p2). (snd(h) (fst(h) ⟨h1, h2⟩))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-269 `thm_impl_chain_apply` (Derived)

- **Identifier:** `thm_impl_chain_apply` (`NBG-269`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((((p1 → p2) × (p2 → p3)) × p1) → p3)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((((p1 -> p2) * (p2 -> p3)) * p1) -> p3)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(((p1 → p2) × (p2 → p3)) × p1)). (snd(fst(h)) (fst(fst(h)) snd(h)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-270 `thm_or_elim_common_goal` (Derived)

- **Identifier:** `thm_or_elim_common_goal` (`NBG-270`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(p2:(Class → (Class → Prop))), Π(p3:(Class → (Class → Prop))), Π(x:Class), Π(A:Class), (((((p1 x) A) → ((p2 x) A)) × (((p3 x) A) → ((p2 x) A))) → ((Π(C:Prop), ((((p1 x) A) → C) → ((((p3 x) A) → C) → C))) → ((p2 x) A)))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(p2:(Class -> (Class -> Prop))), Pi(p3:(Class -> (Class -> Prop))), Pi(x:Class), Pi(A:Class), (((((p1 x) A) -> ((p2 x) A)) * (((p3 x) A) -> ((p2 x) A))) -> ((Pi(C:Prop), ((((p1 x) A) -> C) -> ((((p3 x) A) -> C) -> C))) -> ((p2 x) A)))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(p2:(Class → (Class → Prop))). (λ(p3:(Class → (Class → Prop))). (λ(x:Class). (λ(A:Class). (λ(h:((((p1 x) A) → ((p2 x) A)) × (((p3 x) A) → ((p2 x) A)))). (λ(hOr:Π(C:Prop), ((((p1 x) A) → C) → ((((p3 x) A) → C) → C))). (((hOr ((p2 x) A)) fst(h)) snd(h)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-271 `thm_impl_and_intro` (Derived)

- **Identifier:** `thm_impl_and_intro` (`NBG-271`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 → p2) × (p1 → p3)) → (p1 → (p2 × p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 -> p2) * (p1 -> p3)) -> (p1 -> (p2 * p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 → p2) × (p1 → p3))). (λ(hx:p1). ⟨(fst(h) hx), (snd(h) hx)⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-272 `thm_and_rule_then_rule` (Derived)

- **Identifier:** `thm_and_rule_then_rule` (`NBG-272`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), Π(p5:Prop), ((((p1 × p2) → p3) × ((p4 × p3) → p5)) → (((p1 × p2) × p4) → p5))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), Pi(p5:Prop), ((((p1 * p2) -> p3) * ((p4 * p3) -> p5)) -> (((p1 * p2) * p4) -> p5))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(p5:Prop). (λ(h:(((p1 × p2) → p3) × ((p4 × p3) → p5))). (λ(hIn:((p1 × p2) × p4)). (snd(h) ⟨snd(hIn), (fst(h) fst(hIn))⟩))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-273 `thm_member_forall_apply` (Derived)

- **Identifier:** `thm_member_forall_apply` (`NBG-273`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(x:Class), (((p1 x) × (Π(Z:Class), ((p1 Z) → (p2 Z)))) → (p2 x))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(x:Class), (((p1 x) * (Pi(Z:Class), ((p1 Z) -> (p2 Z)))) -> (p2 x))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(x:Class). (λ(h:((p1 x) × (Π(Z:Class), ((p1 Z) → (p2 Z))))). ((snd(h) x) fst(h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-274 `thm_impl_trans_keep_premise` (Derived)

- **Identifier:** `thm_impl_trans_keep_premise` (`NBG-274`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 → p2) × ((p1 × p2) → p3)) → (p1 → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 -> p2) * ((p1 * p2) -> p3)) -> (p1 -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 → p2) × ((p1 × p2) → p3))). (λ(hxfx:p1). (snd(h) ⟨hxfx, (fst(h) hxfx)⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-275 `thm_apply_hypothesis` (Derived)

- **Identifier:** `thm_apply_hypothesis` (`NBG-275`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(p3:Prop), (((Π(Y:Class), ((p1 Y) → (p2 Y))) × ((Π(Y:Class), ((p1 Y) → (p2 Y))) → p3)) → p3)`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(p3:Prop), (((Pi(Y:Class), ((p1 Y) -> (p2 Y))) * ((Pi(Y:Class), ((p1 Y) -> (p2 Y))) -> p3)) -> p3)`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(p3:Prop). (λ(h:((Π(Y:Class), ((p1 Y) → (p2 Y))) × ((Π(Y:Class), ((p1 Y) → (p2 Y))) → p3))). (snd(h) fst(h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-276 `thm_impl_and_apply_swap` (Derived)

- **Identifier:** `thm_impl_and_apply_swap` (`NBG-276`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 → (p2 × p3)) × p1) → (p3 × p2))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 -> (p2 * p3)) * p1) -> (p3 * p2))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 → (p2 × p3)) × p1)). ⟨snd((fst(h) snd(h))), fst((fst(h) snd(h)))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-277 `thm_modus_ponens_then_impl` (Derived)

- **Identifier:** `thm_modus_ponens_then_impl` (`NBG-277`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × (p1 → p2)) × (p2 → p3)) → (p1 × p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * (p1 -> p2)) * (p2 -> p3)) -> (p1 * p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × (p1 → p2)) × (p2 → p3))). ⟨fst(fst(h)), (snd(h) (snd(fst(h)) fst(fst(h))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-278 `thm_curry` (Derived)

- **Identifier:** `thm_curry` (`NBG-278`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) → p3) → (p1 → (p2 → p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) -> p3) -> (p1 -> (p2 -> p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) → p3)). (λ(hxA:p1). (λ(hxB:p2). (h ⟨hxA, hxB⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-279 `thm_uncurry` (Derived)

- **Identifier:** `thm_uncurry` (`NBG-279`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((p1 → (p2 → p3)) → ((p1 × p2) → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((p1 -> (p2 -> p3)) -> ((p1 * p2) -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(p1 → (p2 → p3))). (λ(hAB:(p1 × p2)). ((h fst(hAB)) snd(hAB)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-280 `thm_or_both_refuted` (Derived)

- **Identifier:** `thm_or_both_refuted` (`NBG-280`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((((Π(C:Prop), ((p1 → C) → (((p2 × p3) → C) → C))) × (p1 → 𝟘)) × (p3 → 𝟘)) → 𝟘)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((((Pi(C:Prop), ((p1 -> C) -> (((p2 * p3) -> C) -> C))) * (p1 -> Void)) * (p3 -> Void)) -> Void)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(((Π(C:Prop), ((p1 → C) → (((p2 × p3) → C) → C))) × (p1 → 𝟘)) × (p3 → 𝟘))). (((fst(fst(h)) 𝟘) snd(fst(h))) (λ(hR:(p2 × p3)). (snd(h) snd(hR))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-281 `thm_disjunctive_syllogism_under_impl` (Derived)

- **Identifier:** `thm_disjunctive_syllogism_under_impl` (`NBG-281`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(p3:(Class → (Class → Prop))), Π(x:Class), Π(B2:Class), ((((p1 x) → Π(C:Prop), (((p2 x) → C) → ((((p3 x) B2) → C) → C))) × (((p1 x) × (p2 x)) → 𝟘)) → ((p1 x) → ((p3 x) B2)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(p3:(Class -> (Class -> Prop))), Pi(x:Class), Pi(B2:Class), ((((p1 x) -> Pi(C:Prop), (((p2 x) -> C) -> ((((p3 x) B2) -> C) -> C))) * (((p1 x) * (p2 x)) -> Void)) -> ((p1 x) -> ((p3 x) B2)))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(p3:(Class → (Class → Prop))). (λ(x:Class). (λ(B2:Class). (λ(h:(((p1 x) → Π(C:Prop), (((p2 x) → C) → ((((p3 x) B2) → C) → C))) × (((p1 x) × (p2 x)) → 𝟘))). (λ(hxB1:(p1 x)). ((((fst(h) hxB1) ((p3 x) B2)) (λ(hxA:(p2 x)). pst_false_elim(((p3 x) B2), (snd(h) ⟨hxB1, hxA⟩)))) (λ(hxB2:((p3 x) B2)). hxB2)))))))))`
- **Axioms Used:** `pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-282 `thm_and3_drop_middle` (Derived)

- **Identifier:** `thm_and3_drop_middle` (`NBG-282`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × p3) → (p1 × p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * p3) -> (p1 * p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × p3)). ⟨fst(fst(h)), snd(h)⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-283 `thm_and3_drop_first` (Derived)

- **Identifier:** `thm_and3_drop_first` (`NBG-283`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × p3) → (p2 × p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * p3) -> (p2 * p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × p3)). ⟨snd(fst(h)), snd(h)⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-284 `thm_impl_and3_intro` (Derived)

- **Identifier:** `thm_impl_and3_intro` (`NBG-284`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), ((((p1 → p2) × (p1 → p3)) × (p1 → p4)) → (p1 → ((p2 × p3) × p4)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), ((((p1 -> p2) * (p1 -> p3)) * (p1 -> p4)) -> (p1 -> ((p2 * p3) * p4)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:(((p1 → p2) × (p1 → p3)) × (p1 → p4))). (λ(huP:p1). ⟨⟨(fst(fst(h)) huP), (snd(fst(h)) huP)⟩, (snd(h) huP)⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-285 `thm_impl_and_proj_right` (Derived)

- **Identifier:** `thm_impl_and_proj_right` (`NBG-285`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((p1 → (p2 × p3)) → (p1 → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((p1 -> (p2 * p3)) -> (p1 -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(p1 → (p2 × p3))). (λ(hxEq:p1). snd((h hxEq)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-286 `thm_impl_trans_three` (Derived)

- **Identifier:** `thm_impl_trans_three` (`NBG-286`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), ((((p1 → p2) × (p3 → p4)) × (p1 → p3)) → (p1 → p4))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), ((((p1 -> p2) * (p3 -> p4)) * (p1 -> p3)) -> (p1 -> p4))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:(((p1 → p2) × (p3 → p4)) × (p1 → p3))). (λ(huX:p1). (snd(fst(h)) (snd(h) huX))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-287 `thm_and_right_impl` (Derived)

- **Identifier:** `thm_and_right_impl` (`NBG-287`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × (p2 → p3)) → (p1 → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * (p2 -> p3)) -> (p1 -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × (p2 → p3))). (λ(hfHom:p1). (snd(h) snd(fst(h))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-288 `thm_impl_and_intro_then_rule` (Derived)

- **Identifier:** `thm_impl_and_intro_then_rule` (`NBG-288`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), ((((p1 → p2) × (p1 → p3)) × ((p2 × p3) → p4)) → (p1 → p4))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), ((((p1 -> p2) * (p1 -> p3)) * ((p2 * p3) -> p4)) -> (p1 -> p4))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:(((p1 → p2) × (p1 → p3)) × ((p2 × p3) → p4))). (λ(hpOm:p1). (snd(h) ⟨(fst(fst(h)) hpOm), (snd(fst(h)) hpOm)⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-289 `thm_modus_ponens_and` (Derived)

- **Identifier:** `thm_modus_ponens_and` (`NBG-289`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), (((p1 → p2) × p1) → p2)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), (((p1 -> p2) * p1) -> p2)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(h:((p1 → p2) × p1)). (fst(h) snd(h)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-315 `thm_pigraph_empty_domain` (Derived)

- **Identifier:** `thm_pigraph_empty_domain` (`NBG-315`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), ((∅ ∈ PiGraph(B)) ↔ (Dom(B) = ∅))`
- **Statement (ASCII):** `Pi(B:Class), ((EmptySet in PiGraph(B)) <-> (Dom(B) = EmptySet))`
- **Proof Term:** `(λ(B:Class). ⟨(λ(section:(∅ ∈ PiGraph(B))). let total:Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ ∅) → C)) → C)) = fst(snd(snd(let _pg:(set(∅) × ((Π(p:Class), ((p ∈ ∅) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ ∅) → C)) → C))) × function(∅)))) = section in _pg))) in (axm_extensionality(Dom(B), ∅) (λ(x:Class). ⟨(λ(hx:(x ∈ Dom(B))). ((((total x) hx) (x ∈ ∅)) (λ(y:Class). (λ(entry:(DOPair(x, y) ∈ ∅)). pst_false_elim((x ∈ ∅), pst_empty_no_elements(DOPair(x, y), entry)))))), (λ(hx:(x ∈ ∅)). pst_false_elim((x ∈ Dom(B)), pst_empty_no_elements(x, hx)))⟩))), (λ(empty:(Dom(B) = ∅)). ⟨pst_empty_set, ⟨(λ(p:Class). (λ(hp:(p ∈ ∅)). pst_false_elim(Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C), pst_empty_no_elements(p, hp)))), ⟨(λ(x:Class). (λ(hx:(x ∈ Dom(B))). pst_false_elim(Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ ∅) → C)) → C), pst_empty_no_elements(x, transport(Class, (λ(D:Class). (x ∈ D)), Dom(B), ∅, empty, hx))))), (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h:((DOPair(x, y) ∈ ∅) × (DOPair(x, z) ∈ ∅))). pst_false_elim((y = z), pst_empty_no_elements(DOPair(x, y), fst(h)))))))⟩⟩⟩)⟩)`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-316 `thm_pigraph_set_func` (Derived)

- **Identifier:** `thm_pigraph_set_func` (`NBG-316`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), Π(f:Class), ((f ∈ PiGraph(B)) → (set(f) × function(f)))`
- **Statement (ASCII):** `Pi(B:Class), Pi(f:Class), ((f in PiGraph(B)) -> (set(f) * function(f)))`
- **Proof Term:** `(λ(B:Class). (λ(f:Class). (λ(h:(f ∈ PiGraph(B))). ⟨fst(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = h in _pg), snd(snd(snd(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = h in _pg)))⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-317 `thm_pigraph_total` (Derived)

- **Identifier:** `thm_pigraph_total` (`NBG-317`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), Π(f:Class), Π(x:Class), ((f ∈ PiGraph(B)) → ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C)))`
- **Statement (ASCII):** `Pi(B:Class), Pi(f:Class), Pi(x:Class), ((f in PiGraph(B)) -> ((x in Dom(B)) -> Pi(C:Prop), ((Pi(y:Class), ((DOPair(x, y) in f) -> C)) -> C)))`
- **Proof Term:** `(λ(B:Class). (λ(f:Class). (λ(x:Class). (λ(h:(f ∈ PiGraph(B))). (λ(hx:(x ∈ Dom(B))). ((fst(snd(snd(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = h in _pg))) x) hx))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-318 `thm_pigraph_intro` (Derived)

- **Identifier:** `thm_pigraph_intro` (`NBG-318`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), Π(f:Class), (set(f) → ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) → ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) → (function(f) → (f ∈ PiGraph(B))))))`
- **Statement (ASCII):** `Pi(B:Class), Pi(f:Class), (set(f) -> ((Pi(p:Class), ((p in f) -> Pi(C:Prop), ((Pi(x:Class), ((Pi(C:Prop), ((Pi(y:Class), (((p = DOPair(x, y)) * ((x in Dom(B)) * (y in ValOf(B, x)))) -> C)) -> C)) -> C)) -> C))) -> ((Pi(x:Class), ((x in Dom(B)) -> Pi(C:Prop), ((Pi(y:Class), ((DOPair(x, y) in f) -> C)) -> C))) -> (function(f) -> (f in PiGraph(B))))))`
- **Proof Term:** `(λ(B:Class). (λ(f:Class). (λ(hs:set(f)). (λ(hp:Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))). (λ(ht:Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))). (λ(hf:function(f)). ⟨hs, ⟨hp, ⟨ht, hf⟩⟩⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-319 `thm_pigraph_value` (Derived)

- **Identifier:** `thm_pigraph_value` (`NBG-319`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), Π(f:Class), Π(a:Class), Π(b:Class), ((f ∈ PiGraph(B)) → ((DOPair(a, b) ∈ f) → ((a ∈ Dom(B)) × (b ∈ ValOf(B, a)))))`
- **Statement (ASCII):** `Pi(B:Class), Pi(f:Class), Pi(a:Class), Pi(b:Class), ((f in PiGraph(B)) -> ((DOPair(a, b) in f) -> ((a in Dom(B)) * (b in ValOf(B, a)))))`
- **Proof Term:** `(λ(B:Class). (λ(f:Class). (λ(a:Class). (λ(b:Class). (λ(h:(f ∈ PiGraph(B))). (λ(hab:(DOPair(a, b) ∈ f)). ((((fst(snd(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = h in _pg)) DOPair(a, b)) hab) ((a ∈ Dom(B)) × (b ∈ ValOf(B, a)))) (λ(x1:Class). (λ(e1:Π(C:Prop), ((Π(y:Class), (((DOPair(a, b) = DOPair(x1, y)) × ((x1 ∈ Dom(B)) × (y ∈ ValOf(B, x1)))) → C)) → C)). ((e1 ((a ∈ Dom(B)) × (b ∈ ValOf(B, a)))) (λ(y1:Class). (λ(e2:((DOPair(a, b) = DOPair(x1, y1)) × ((x1 ∈ Dom(B)) × (y1 ∈ ValOf(B, x1))))). ⟨transport(Class, (λ(w:Class). (w ∈ Dom(B))), x1, a, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) a) x1) fst(((((((λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D)))⟩))))) a) b) x1) y1) fst(e2)))), fst(snd(e2))), transport(Class, (λ(w:Class). (b ∈ ValOf(B, w))), x1, a, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) a) x1) fst(((((((λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D)))⟩))))) a) b) x1) y1) fst(e2)))), transport(Class, (λ(w:Class). (w ∈ ValOf(B, x1))), y1, b, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) y1) snd(((((((λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D)))⟩))))) a) b) x1) y1) fst(e2)))), snd(snd(e2))))⟩))))))))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-320 `thm_pigraph_sub_pimodel` (Derived)

- **Identifier:** `thm_pigraph_sub_pimodel` (`NBG-320`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), Π(f:Class), ((f ∈ PiGraph(B)) → (f ∈ PiModel(B)))`
- **Statement (ASCII):** `Pi(B:Class), Pi(f:Class), ((f in PiGraph(B)) -> (f in PiModel(B)))`
- **Proof Term:** `(λ(B:Class). (λ(f:Class). (λ(h:(f ∈ PiGraph(B))). ⟨fst(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = h in _pg), (λ(u:Class). (λ(hu:(u ∈ Dom(B))). ((((fst(snd(snd(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = h in _pg))) u) hu) (ValOf(f, u) ∈ ValOf(B, u))) (λ(y:Class). (λ(hy:(DOPair(u, y) ∈ f)). transport(Class, (λ(w:Class). (w ∈ ValOf(B, u))), y, ValOf(f, u), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(f, u)) y) (axm_extensionality(ValOf(f, u), y) (λ(z:Class). ⟨(λ(hz:(z ∈ ValOf(f, u))). (((snd(let _hz:(set(z) × (Π(C:Prop), (((Π(C:Prop), ((Π(s:Class), (((DOPair(u, s) ∈ f) × (z ∈ s)) → C)) → C)) → C) → ((((Π(C:Prop), ((Π(s:Class), ((DOPair(u, s) ∈ f) → C)) → C)) → 𝟘) → C) → C)))) = hz in _hz) (z ∈ y)) (λ(ex1:Π(C:Prop), ((Π(s:Class), (((DOPair(u, s) ∈ f) × (z ∈ s)) → C)) → C)). ((ex1 (z ∈ y)) (λ(s:Class). (λ(hs:((DOPair(u, s) ∈ f) × (z ∈ s))). transport(Class, (λ(w:Class). (z ∈ w)), s, y, ((((let _fn:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ f) × (DOPair(x, z) ∈ f)) → (y = z)) = snd(snd(snd(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = h in _pg))) in _fn u) s) y) ⟨fst(hs), hy⟩), snd(hs))))))) (λ(nex:((Π(C:Prop), ((Π(s:Class), ((DOPair(u, s) ∈ f) → C)) → C)) → 𝟘)). pst_false_elim((z ∈ y), (nex let _e:Π(C:Prop), ((Π(s:Class), ((DOPair(u, s) ∈ f) → C)) → C) = (λ(C:Prop). (λ(k:Π(s:Class), ((DOPair(u, s) ∈ f) → C)). ((k y) hy))) in _e))))), (λ(hzy:(z ∈ y)). ⟨let _s:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k y) hzy))) in _s, (λ(C:Prop). (λ(l:((Π(C:Prop), ((Π(s:Class), (((DOPair(u, s) ∈ f) × (z ∈ s)) → C)) → C)) → C)). (λ(r:(((Π(C:Prop), ((Π(s:Class), ((DOPair(u, s) ∈ f) → C)) → C)) → 𝟘) → C)). (l (λ(C2:Prop). (λ(k:Π(s:Class), (((DOPair(u, s) ∈ f) × (z ∈ s)) → C2)). ((k y) ⟨hy, hzy⟩)))))))⟩)⟩))), snd((((((((λ(B:Class). (λ(f:Class). (λ(a:Class). (λ(b:Class). (λ(h:(f ∈ PiGraph(B))). (λ(hab:(DOPair(a, b) ∈ f)). ((((fst(snd(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = h in _pg)) DOPair(a, b)) hab) ((a ∈ Dom(B)) × (b ∈ ValOf(B, a)))) (λ(x1:Class). (λ(e1:Π(C:Prop), ((Π(y:Class), (((DOPair(a, b) = DOPair(x1, y)) × ((x1 ∈ Dom(B)) × (y ∈ ValOf(B, x1)))) → C)) → C)). ((e1 ((a ∈ Dom(B)) × (b ∈ ValOf(B, a)))) (λ(y1:Class). (λ(e2:((DOPair(a, b) = DOPair(x1, y1)) × ((x1 ∈ Dom(B)) × (y1 ∈ ValOf(B, x1))))). ⟨transport(Class, (λ(w:Class). (w ∈ Dom(B))), x1, a, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) a) x1) fst(((((((λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D)))⟩))))) a) b) x1) y1) fst(e2)))), fst(snd(e2))), transport(Class, (λ(w:Class). (b ∈ ValOf(B, w))), x1, a, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) a) x1) fst(((((((λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D)))⟩))))) a) b) x1) y1) fst(e2)))), transport(Class, (λ(w:Class). (w ∈ ValOf(B, x1))), y1, b, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) y1) snd(((((((λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) A) B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd((((λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩)) C) D)))⟩))))) a) b) x1) y1) fst(e2)))), snd(snd(e2))))⟩)))))))))))) B) f) u) y) h) hy))))))))⟩)))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-321 `thm_pigraph_ext` (Derived)

- **Identifier:** `thm_pigraph_ext` (`NBG-321`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:Class), Π(f:Class), Π(g:Class), ((f ∈ PiGraph(B)) → ((g ∈ PiGraph(B)) → ((Π(x:Class), ((x ∈ Dom(B)) → Π(y:Class), Π(y2:Class), ((DOPair(x, y) ∈ f) → ((DOPair(x, y2) ∈ g) → (y = y2))))) → (f = g))))`
- **Statement (ASCII):** `Pi(B:Class), Pi(f:Class), Pi(g:Class), ((f in PiGraph(B)) -> ((g in PiGraph(B)) -> ((Pi(x:Class), ((x in Dom(B)) -> Pi(y:Class), Pi(y2:Class), ((DOPair(x, y) in f) -> ((DOPair(x, y2) in g) -> (y = y2))))) -> (f = g))))`
- **Proof Term:** `(λ(B:Class). (λ(f:Class). (λ(g:Class). (λ(hf:(f ∈ PiGraph(B))). (λ(hg:(g ∈ PiGraph(B))). (λ(hH:Π(x:Class), ((x ∈ Dom(B)) → Π(y:Class), Π(y2:Class), ((DOPair(x, y) ∈ f) → ((DOPair(x, y2) ∈ g) → (y = y2))))). (axm_extensionality(f, g) (λ(p:Class). ⟨(λ(hp:(p ∈ f)). ((((fst(snd(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = hf in _pg)) p) hp) (p ∈ g)) (λ(x:Class). (λ(e1:Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)). ((e1 (p ∈ g)) (λ(y:Class). (λ(e2:((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x))))). ((((fst(snd(snd(let _pg:(set(g) × ((Π(p:Class), ((p ∈ g) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ g) → C)) → C))) × function(g)))) = hg in _pg))) x) fst(snd(e2))) (p ∈ g)) (λ(y2:Class). (λ(hy2:(DOPair(x, y2) ∈ g)). transport(Class, (λ(w:Class). (w ∈ g)), DOPair(x, y2), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y2)) transport(Class, (λ(w:Class). (p = DOPair(x, w))), y, y2, ((((((hH x) fst(snd(e2))) y) y2) transport(Class, (λ(w:Class). (w ∈ f)), p, DOPair(x, y), fst(e2), hp)) hy2), fst(e2))), hy2))))))))))), (λ(hp:(p ∈ g)). ((((fst(snd(let _pg:(set(g) × ((Π(p:Class), ((p ∈ g) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ g) → C)) → C))) × function(g)))) = hg in _pg)) p) hp) (p ∈ f)) (λ(x:Class). (λ(e1:Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)). ((e1 (p ∈ f)) (λ(y:Class). (λ(e2:((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x))))). ((((fst(snd(snd(let _pg:(set(f) × ((Π(p:Class), ((p ∈ f) → Π(C:Prop), ((Π(x:Class), ((Π(C:Prop), ((Π(y:Class), (((p = DOPair(x, y)) × ((x ∈ Dom(B)) × (y ∈ ValOf(B, x)))) → C)) → C)) → C)) → C))) × ((Π(x:Class), ((x ∈ Dom(B)) → Π(C:Prop), ((Π(y:Class), ((DOPair(x, y) ∈ f) → C)) → C))) × function(f)))) = hf in _pg))) x) fst(snd(e2))) (p ∈ f)) (λ(y2:Class). (λ(hy2:(DOPair(x, y2) ∈ f)). transport(Class, (λ(w:Class). (w ∈ f)), DOPair(x, y2), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y2)) transport(Class, (λ(w:Class). (p = DOPair(x, w))), y, y2, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y2) y) ((((((hH x) fst(snd(e2))) y2) y) hy2) transport(Class, (λ(w:Class). (w ∈ g)), p, DOPair(x, y), fst(e2), hp))), fst(e2))), hy2)))))))))))⟩))))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-322 `thm_dunaev_pr1_derived` (Derived)

- **Identifier:** `thm_dunaev_pr1_derived` (`NBG-322`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (pr1(DOPair(A, B)) = A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (pr1(DOPair(A, B)) = A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(pr1(DOPair(A, B)), A) (λ(z:Class). ⟨(λ(hP:(z ∈ pr1(DOPair(A, B)))). (((snd(let _as:(set({{{{z}}}, {∅}}) × (Π(C:Prop), (((Π(C:Prop), ((({{{{z}}}, {∅}} = {∅, {∅}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅}})) → C)) → C)) → C) → C))) → C) → (((Π(C:Prop), ((({{{{z}}}, {∅}} = {∅, {∅, {∅}}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)) → C) → C))) → C) → C)))) = snd(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as) in _as) (z ∈ A)) (λ(h12:Π(C:Prop), ((({{{{z}}}, {∅}} = {∅, {∅}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅}})) → C)) → C)) → C) → C))). (((h12 (z ∈ A)) (λ(e1:({{{{z}}}, {∅}} = {∅, {∅}})). (((snd((fst(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) ∅) {∅}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), {{{{z}}}, {∅}}, {∅, {∅}}, e1, ((((λ(a:Class). (λ(b:Class). (λ(hSetA:set(a)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) a)) ⟨hSetA, (λ(C:Prop). (λ(fa:((a = a) → C)). (λ(fb:((a = b) → C)). (fa refl(a)))))⟩)))) {{{z}}}) {∅}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {{z}}) {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)⟩)⟩))))) (z ∈ A)) (λ(c1:({{{z}}} = ∅)). pst_false_elim((z ∈ A), pst_empty_no_elements({{z}}, transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, ∅, c1, (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {{z}}) (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩))))))) (λ(c2:({{{z}}} = {∅})). pst_false_elim((z ∈ A), pst_empty_no_elements({z}, transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, ∅, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) ∅) {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {∅}, c2, (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {{z}}) (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {z}) (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩))))))))) (λ(x2:Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅}})) → C)) → C)). ((x2 (z ∈ A)) (λ(a:Class). (λ(ha:((a ∈ A) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅}}))). (((snd((fst(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) {{{a}}}) {∅}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), {{{{z}}}, {∅}}, {{{{a}}}, {∅}}, snd(ha), ((((λ(a:Class). (λ(b:Class). (λ(hSetA:set(a)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) a)) ⟨hSetA, (λ(C:Prop). (λ(fa:((a = a) → C)). (λ(fb:((a = b) → C)). (fa refl(a)))))⟩)))) {{{z}}}) {∅}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {{z}}) {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)⟩)⟩))))) (z ∈ A)) (λ(c1:({{{z}}} = {{{a}}})). transport(Class, (λ(w:Class). (w ∈ A)), a, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) a) ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) transport(Class, (λ(w:Class). (z ∈ w)), {z}, {a}, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {a}) {z}) transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, {{a}}, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {{a}}) {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {{{a}}}, c1, (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {{z}}) (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {z}) (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) z) fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as))))), fst(ha)))) (λ(c2:({{{z}}} = {∅})). pst_false_elim((z ∈ A), pst_empty_no_elements({z}, transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, ∅, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) ∅) {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {∅}, c2, (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {{z}}) (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {z}) (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)))))))))))))) (λ(h34:Π(C:Prop), ((({{{{z}}}, {∅}} = {∅, {∅, {∅}}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)) → C) → C))). (((h34 (z ∈ A)) (λ(e3:({{{{z}}}, {∅}} = {∅, {∅, {∅}}})). (((snd((fst(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) ∅) {∅, {∅}}) {∅})) transport(Class, (λ(w:Class). ({∅} ∈ w)), {{{{z}}}, {∅}}, {∅, {∅, {∅}}}, e3, ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) {{{z}}}) {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩))))) (z ∈ A)) (λ(c1:({∅} = ∅)). pst_false_elim((z ∈ A), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, c1, (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) ∅) pst_empty_set)))))) (λ(c2:({∅} = {∅, {∅}})). pst_false_elim((z ∈ A), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) ∅) {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) c2), ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) ∅) {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) ∅) pst_empty_set)))))))) (λ(x4:Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)). ((x4 (z ∈ A)) (λ(a:Class). (λ(ha:((a ∈ B) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅, {∅}}}))). (((snd((fst(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) {{{a}}}) {∅, {∅}}) {∅})) transport(Class, (λ(w:Class). ({∅} ∈ w)), {{{{z}}}, {∅}}, {{{{a}}}, {∅, {∅}}}, snd(ha), ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) {{{z}}}) {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩))))) (z ∈ A)) (λ(c1:({∅} = {{{a}}})). pst_false_elim((z ∈ A), pst_empty_no_elements({a}, transport(Class, (λ(w:Class). ({a} ∈ w)), {{a}}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {{a}}) ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {{a}}) ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, {{{a}}}, c1, (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) ∅) pst_empty_set)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {a}) (axm_heredity({a}, {a, a}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) a) a), (axm_pair_set(a, a) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((a ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k B) fst(ha)))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((a ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k B) fst(ha)))) in _sm⟩)⟩))))))) (λ(c2:({∅} = {∅, {∅}})). pst_false_elim((z ∈ A), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) ∅) {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) c2), ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) ∅) {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) ∅) pst_empty_set)))))))))))))), (λ(hzA:(z ∈ A)). ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _as:(set({{{{z}}}, {∅}}) × (Π(C:Prop), (((Π(C:Prop), ((({{{{z}}}, {∅}} = {∅, {∅}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅}})) → C)) → C)) → C) → C))) → C) → (((Π(C:Prop), ((({{{{z}}}, {∅}} = {∅, {∅, {∅}}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)) → C) → C))) → C) → C)))) = ⟨(axm_pair_set({{{z}}}, {∅}) ⟨(axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {{z}}) {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm⟩)⟩)⟩)⟩)⟩)⟩), (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩), (λ(C:Prop). (λ(l:((Π(C:Prop), ((({{{{z}}}, {∅}} = {∅, {∅}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅}})) → C)) → C)) → C) → C))) → C)). (λ(r:((Π(C:Prop), ((({{{{z}}}, {∅}} = {∅, {∅, {∅}}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)) → C) → C))) → C)). (l (λ(C:Prop). (λ(l:(({{{{z}}}, {∅}} = {∅, {∅}}) → C)). (λ(r:((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅}})) → C)) → C)) → C)). (r (λ(C:Prop). (λ(k:Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅}} = {{{{a}}}, {∅}})) → C)). ((k z) ⟨hzA, refl({{{{z}}}, {∅}})⟩)))))))))))⟩ in _as⟩)⟩))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, axm_pair_set, pst_false_elim, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-323 `thm_dunaev_pr2_derived` (Derived)

- **Identifier:** `thm_dunaev_pr2_derived` (`NBG-323`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (pr2(DOPair(A, B)) = B)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (pr2(DOPair(A, B)) = B)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(pr2(DOPair(A, B)), B) (λ(z:Class). ⟨(λ(hP:(z ∈ pr2(DOPair(A, B)))). (((snd(let _as:(set({{{{z}}}, {∅, {∅}}}) × (Π(C:Prop), (((Π(C:Prop), ((({{{{z}}}, {∅, {∅}}} = {∅, {∅}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅}})) → C)) → C)) → C) → C))) → C) → (((Π(C:Prop), ((({{{{z}}}, {∅, {∅}}} = {∅, {∅, {∅}}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)) → C) → C))) → C) → C)))) = snd(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as) in _as) (z ∈ B)) (λ(h12:Π(C:Prop), ((({{{{z}}}, {∅, {∅}}} = {∅, {∅}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅}})) → C)) → C)) → C) → C))). (((h12 (z ∈ B)) (λ(e1:({{{{z}}}, {∅, {∅}}} = {∅, {∅}})). (((snd((fst(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) ∅) {∅}) {∅, {∅}})) transport(Class, (λ(w:Class). ({∅, {∅}} ∈ w)), {{{{z}}}, {∅, {∅}}}, {∅, {∅}}, e1, ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) {{{z}}}) {∅, {∅}}) (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩))))) (z ∈ B)) (λ(c1:({∅, {∅}} = ∅)). pst_false_elim((z ∈ B), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅, {∅}}, ∅, c1, ((((λ(a:Class). (λ(b:Class). (λ(hSetA:set(a)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) a)) ⟨hSetA, (λ(C:Prop). (λ(fa:((a = a) → C)). (λ(fb:((a = b) → C)). (fa refl(a)))))⟩)))) ∅) {∅}) pst_empty_set)))))) (λ(c2:({∅, {∅}} = {∅})). pst_false_elim((z ∈ B), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) ∅) {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅, {∅}}) {∅}) c2)), ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) ∅) {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) ∅) pst_empty_set)))))))) (λ(x2:Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅}})) → C)) → C)). ((x2 (z ∈ B)) (λ(a:Class). (λ(ha:((a ∈ A) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅}}))). (((snd((fst(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) {{{a}}}) {∅}) {∅, {∅}})) transport(Class, (λ(w:Class). ({∅, {∅}} ∈ w)), {{{{z}}}, {∅, {∅}}}, {{{{a}}}, {∅}}, snd(ha), ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) {{{z}}}) {∅, {∅}}) (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩))))) (z ∈ B)) (λ(c1:({∅, {∅}} = {{{a}}})). pst_false_elim((z ∈ B), pst_empty_no_elements({a}, transport(Class, (λ(w:Class). ({a} ∈ w)), {{a}}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {{a}}) ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {{a}}) ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅, {∅}}, {{{a}}}, c1, ((((λ(a:Class). (λ(b:Class). (λ(hSetA:set(a)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) a)) ⟨hSetA, (λ(C:Prop). (λ(fa:((a = a) → C)). (λ(fb:((a = b) → C)). (fa refl(a)))))⟩)))) ∅) {∅}) pst_empty_set)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {a}) (axm_heredity({a}, {a, a}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) a) a), (axm_pair_set(a, a) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((a ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((a ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩))))))) (λ(c2:({∅, {∅}} = {∅})). pst_false_elim((z ∈ B), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) ∅) {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅, {∅}}) {∅}) c2)), ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) ∅) {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) ∅) pst_empty_set))))))))))))) (λ(h34:Π(C:Prop), ((({{{{z}}}, {∅, {∅}}} = {∅, {∅, {∅}}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)) → C) → C))). (((h34 (z ∈ B)) (λ(e3:({{{{z}}}, {∅, {∅}}} = {∅, {∅, {∅}}})). (((snd((fst(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) ∅) {∅, {∅}}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), {{{{z}}}, {∅, {∅}}}, {∅, {∅, {∅}}}, e3, ((((λ(a:Class). (λ(b:Class). (λ(hSetA:set(a)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) a)) ⟨hSetA, (λ(C:Prop). (λ(fa:((a = a) → C)). (λ(fb:((a = b) → C)). (fa refl(a)))))⟩)))) {{{z}}}) {∅, {∅}}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {{z}}) {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)⟩)⟩))))) (z ∈ B)) (λ(c1:({{{z}}} = ∅)). pst_false_elim((z ∈ B), pst_empty_no_elements({{z}}, transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, ∅, c1, (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {{z}}) (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩))))))) (λ(c2:({{{z}}} = {∅, {∅}})). pst_false_elim((z ∈ B), pst_empty_no_elements(z, transport(Class, (λ(w:Class). (z ∈ w)), {z}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {z}) ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {z}) ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, {{z}}, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {{z}}) {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {{{z}}}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {{{z}}}) {∅, {∅}}) c2), ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) ∅) {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) ∅) pst_empty_set)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) z) fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as))))))))) (λ(x4:Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)). ((x4 (z ∈ B)) (λ(a:Class). (λ(ha:((a ∈ B) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅, {∅}}}))). (((snd((fst(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) {{{a}}}) {∅, {∅}}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), {{{{z}}}, {∅, {∅}}}, {{{{a}}}, {∅, {∅}}}, snd(ha), ((((λ(a:Class). (λ(b:Class). (λ(hSetA:set(a)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) a)) ⟨hSetA, (λ(C:Prop). (λ(fa:((a = a) → C)). (λ(fb:((a = b) → C)). (fa refl(a)))))⟩)))) {{{z}}}) {∅, {∅}}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {{z}}) {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)⟩)⟩))))) (z ∈ B)) (λ(c1:({{{z}}} = {{{a}}})). transport(Class, (λ(w:Class). (w ∈ B)), a, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) a) ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) transport(Class, (λ(w:Class). (z ∈ w)), {z}, {a}, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {a}) {z}) transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, {{a}}, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {{a}}) {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {{{a}}}, c1, (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {{z}}) (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) {z}) (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as)⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) z) fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as))))), fst(ha)))) (λ(c2:({{{z}}} = {∅, {∅}})). pst_false_elim((z ∈ B), pst_empty_no_elements(z, transport(Class, (λ(w:Class). (z ∈ w)), {z}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {z}) ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {z}) ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, {{z}}, ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) {{z}}) {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {{{z}}}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {{{z}}}) {∅, {∅}}) c2), ((((λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩)))) ∅) {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) ∅) pst_empty_set)))), (((λ(a:Class). (λ(hSetA:set(a)). (snd((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) a)) ⟨hSetA, refl(a)⟩))) z) fst(let _as:(set(z) × ({{{{z}}}, {∅, {∅}}} ∈ DOPair(A, B))) = hP in _as))))))))))))))), (λ(hzA:(z ∈ B)). ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _as:(set({{{{z}}}, {∅, {∅}}}) × (Π(C:Prop), (((Π(C:Prop), ((({{{{z}}}, {∅, {∅}}} = {∅, {∅}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅}})) → C)) → C)) → C) → C))) → C) → (((Π(C:Prop), ((({{{{z}}}, {∅, {∅}}} = {∅, {∅, {∅}}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)) → C) → C))) → C) → C)))) = ⟨(axm_pair_set({{{z}}}, {∅, {∅}}) ⟨(axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {{z}}) {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) {z}) {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm⟩)⟩), (axm_heredity({z}, {z, z}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) z) z), (axm_pair_set(z, z) ⟨let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _sm:Π(C:Prop), ((Π(Y:Class), ((z ∈ Y) → C)) → C) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm⟩)⟩)⟩)⟩)⟩)⟩), (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨(((λ(a:Class). (λ(b:Class). (snd((((λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:Π(z:Class), ((z ∈ X) → (z ∈ Y)) = h in res), (λ(h:Π(z:Class), ((z ∈ X) → (z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩)) {a}) {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd(((((λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C)))) = h in res), (λ(h:(set(z) × (Π(C:Prop), (((z = a) → C) → (((z = b) → C) → C))))). let res:(z ∈ {a, b}) = h in res)⟩))) a) b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa ((((λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst((((λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). let res:(set(a) × (z = a)) = h in res), (λ(h:(set(a) × (z = a))). let res:(z ∈ {a}) = h in res)⟩)) a) z)) hz))))) a) z) hz)))))⟩)))))) ∅) ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩)⟩), (λ(C:Prop). (λ(l:((Π(C:Prop), ((({{{{z}}}, {∅, {∅}}} = {∅, {∅}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ A) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅}})) → C)) → C)) → C) → C))) → C)). (λ(r:((Π(C:Prop), ((({{{{z}}}, {∅, {∅}}} = {∅, {∅, {∅}}}) → C) → (((Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)) → C) → C))) → C)). (r (λ(C:Prop). (λ(l:(({{{{z}}}, {∅, {∅}}} = {∅, {∅, {∅}}}) → C)). (λ(r:((Π(C:Prop), ((Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅, {∅}}})) → C)) → C)) → C)). (r (λ(C:Prop). (λ(k:Π(a:Class), (((a ∈ B) × ({{{{z}}}, {∅, {∅}}} = {{{{a}}}, {∅, {∅}}})) → C)). ((k z) ⟨hzA, refl({{{{z}}}, {∅, {∅}}})⟩)))))))))))⟩ in _as⟩)⟩))))`
- **Axioms Used:** `axm_extensionality, axm_pair_set, pst_empty_set, axm_heredity, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-300 `thm_unit_eta` (Derived)

- **Identifier:** `thm_unit_eta` (`NBG-300`, kind: `Derived`)
- **Statement (Unicode):** `Π(u:Unit), (Tt = u)`
- **Statement (ASCII):** `Pi(u:Unit), (Tt = u)`
- **Proof Term:** `(λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u))`
- **Axioms Used:** `pst_proof_irrelevance`
- **Definitions Used:** `(none)`

### NBG-301 `thm_natw_zero_not_succ` (Derived)

- **Identifier:** `thm_natw_zero_not_succ` (`NBG-301`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:NatW), Π(h:(SuccW(n) = ZeroW)), 𝟘`
- **Statement (ASCII):** `Pi(n:NatW), Pi(h:(SuccW(n) = ZeroW)), Void`
- **Proof Term:** `(λ(n:NatW). (λ(h:(SuccW(n) = ZeroW)). (transport(NatW, (λ(w_q:NatW). (IsZeroW(w_q) → IsZeroW(SuccW(n)))), SuccW(n), ZeroW, h, (λ(w_z:IsZeroW(SuccW(n))). w_z)) (λ(w_P:Prop). (λ(w_h:w_P). w_h)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-302 `thm_natw_succ_inj` (Derived)

- **Identifier:** `thm_natw_succ_inj` (`NBG-302`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:NatW), Π(m:NatW), Π(h:(SuccW(n) = SuccW(m))), (n = m)`
- **Statement (ASCII):** `Pi(n:NatW), Pi(m:NatW), Pi(h:(SuccW(n) = SuccW(m))), (n = m)`
- **Proof Term:** `(λ(n:NatW). (λ(m:NatW). (λ(h:(SuccW(n) = SuccW(m))). transport(NatW, (λ(w_q:NatW). (n = PredW(w_q))), SuccW(n), SuccW(m), h, refl(n)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-303 `thm_natw_induction` (Derived)

- **Identifier:** `thm_natw_induction` (`NBG-303`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(NatW → Prop)), Π(pz:(P ZeroW)), Π(ps:Π(n:NatW), ((P n) → (P SuccW(n)))), Π(n:NatW), (P n)`
- **Statement (ASCII):** `Pi(P:(NatW -> Prop)), Pi(pz:(P ZeroW)), Pi(ps:Pi(n:NatW), ((P n) -> (P SuccW(n)))), Pi(n:NatW), (P n)`
- **Proof Term:** `(λ(P:(NatW → Prop)). (λ(pz:(P ZeroW)). (λ(ps:Π(n:NatW), ((P n) → (P SuccW(n)))). (λ(n:NatW). wrec(Bool, NatArity, P, (λ(x:Bool). (λ(s:Π(w_y:NatArity(x)), NatW). (λ(k:Π(w_y:NatArity(x)), (P (s w_y))). ((sum_rec(Unit, Unit, (λ(w_x2:Bool). Π(s:Π(w_y:NatArity(w_x2)), NatW), Π(k:Π(w_y:NatArity(w_x2)), (P (s w_y))), (P sup(Bool, NatArity, w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:NatArity(inl(Unit, Unit, u))), NatW). (λ(k:Π(w_y:NatArity(inl(Unit, Unit, u))), (P (s w_y))). transport(NatW, P, ZeroW, sup(Bool, NatArity, inl(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (ZeroW = sup(Bool, NatArity, inl(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Empty → NatW), (λ(w_f:(Empty → NatW)). (ZeroW = sup(Bool, NatArity, inl(Unit, Unit, Tt), w_f))), (λ(w_e:Empty). EmptyElim(NatW, w_e)), s, (((pst_funext(Empty, (λ(w_fx:Empty). NatW)) (λ(w_e:Empty). EmptyElim(NatW, w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(NatW, w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(NatW, w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(ZeroW))), pz)))), (λ(u:Unit). (λ(s:Π(w_y:NatArity(inr(Unit, Unit, u))), NatW). (λ(k:Π(w_y:NatArity(inr(Unit, Unit, u))), (P (s w_y))). transport(NatW, P, SuccW((s Tt)), sup(Bool, NatArity, inr(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (SuccW((s Tt)) = sup(Bool, NatArity, inr(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Unit → NatW), (λ(w_f:(Unit → NatW)). (SuccW((s Tt)) = sup(Bool, NatArity, inr(Unit, Unit, Tt), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext(Unit, (λ(w_fx:Unit). NatW)) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_y), refl((s Tt))))), refl(SuccW((s Tt))))), ((ps (s Tt)) (k Tt)))))), x) s) k)))), n)))))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext`
- **Definitions Used:** `(none)`

### NBG-304 `thm_listw_cons_not_nil` (Derived)

- **Identifier:** `thm_listw_cons_not_nil` (`NBG-304`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(l:ListW(A)), Π(h:((ConsW(A, a) l) = NilW(A))), 𝟘`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(l:ListW(A)), Pi(h:((ConsW(A, a) l) = NilW(A))), Void`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(l:ListW(A)). (λ(h:((ConsW(A, a) l) = NilW(A))). (transport(ListW(A), (λ(w_q:ListW(A)). (IsNilW(A, w_q) → IsNilW(A, (ConsW(A, a) l)))), (ConsW(A, a) l), NilW(A), h, (λ(w_z:IsNilW(A, (ConsW(A, a) l))). w_z)) (λ(w_P:Prop). (λ(w_h:w_P). w_h)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-305 `thm_listw_cons_inj_head` (Derived)

- **Identifier:** `thm_listw_cons_inj_head` (`NBG-305`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(l:ListW(A)), Π(b:A), Π(k:ListW(A)), Π(h:((ConsW(A, a) l) = (ConsW(A, b) k))), (a = b)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(l:ListW(A)), Pi(b:A), Pi(k:ListW(A)), Pi(h:((ConsW(A, a) l) = (ConsW(A, b) k))), (a = b)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(l:ListW(A)). (λ(b:A). (λ(k:ListW(A)). (λ(h:((ConsW(A, a) l) = (ConsW(A, b) k))). transport(ListW(A), (λ(w_q:ListW(A)). (a = (HeadOrW(A, a) w_q))), (ConsW(A, a) l), (ConsW(A, b) k), h, refl(a))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-306 `thm_listw_cons_inj_tail` (Derived)

- **Identifier:** `thm_listw_cons_inj_tail` (`NBG-306`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(l:ListW(A)), Π(b:A), Π(k:ListW(A)), Π(h:((ConsW(A, a) l) = (ConsW(A, b) k))), (l = k)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(l:ListW(A)), Pi(b:A), Pi(k:ListW(A)), Pi(h:((ConsW(A, a) l) = (ConsW(A, b) k))), (l = k)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(l:ListW(A)). (λ(b:A). (λ(k:ListW(A)). (λ(h:((ConsW(A, a) l) = (ConsW(A, b) k))). transport(ListW(A), (λ(w_q:ListW(A)). (l = TailW(A, w_q))), (ConsW(A, a) l), (ConsW(A, b) k), h, refl(l))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-307 `thm_listw_induction` (Derived)

- **Identifier:** `thm_listw_induction` (`NBG-307`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(P:(ListW(A) → Prop)), Π(pn:(P NilW(A))), Π(pc:Π(h:A), Π(t:ListW(A)), ((P t) → (P (ConsW(A, h) t)))), Π(l:ListW(A)), (P l)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(P:(ListW(A) -> Prop)), Pi(pn:(P NilW(A))), Pi(pc:Pi(h:A), Pi(t:ListW(A)), ((P t) -> (P (ConsW(A, h) t)))), Pi(l:ListW(A)), (P l)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(P:(ListW(A) → Prop)). (λ(pn:(P NilW(A))). (λ(pc:Π(h:A), Π(t:ListW(A)), ((P t) → (P (ConsW(A, h) t)))). (λ(l:ListW(A)). wrec(Sum(Unit, A), ListArity(A), P, (λ(x:Sum(Unit, A)). (λ(s:Π(w_y:ListArity(A, x)), ListW(A)). (λ(k:Π(w_y:ListArity(A, x)), (P (s w_y))). ((sum_rec(Unit, A, (λ(w_x2:Sum(Unit, A)). Π(s:Π(w_y:ListArity(A, w_x2)), ListW(A)), Π(k:Π(w_y:ListArity(A, w_x2)), (P (s w_y))), (P sup(Sum(Unit, A), ListArity(A), w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:ListArity(A, inl(Unit, A, u))), ListW(A)). (λ(k:Π(w_y:ListArity(A, inl(Unit, A, u))), (P (s w_y))). transport(ListW(A), P, NilW(A), sup(Sum(Unit, A), ListArity(A), inl(Unit, A, u), s), transport(Unit, (λ(w_u3:Unit). (NilW(A) = sup(Sum(Unit, A), ListArity(A), inl(Unit, A, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Empty → ListW(A)), (λ(w_f:(Empty → ListW(A))). (NilW(A) = sup(Sum(Unit, A), ListArity(A), inl(Unit, A, Tt), w_f))), (λ(w_e:Empty). EmptyElim(ListW(A), w_e)), s, (((pst_funext(Empty, (λ(w_fx:Empty). ListW(A))) (λ(w_e:Empty). EmptyElim(ListW(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(ListW(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(ListW(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(NilW(A)))), pn)))), (λ(h:A). (λ(s:Π(w_y:ListArity(A, inr(Unit, A, h))), ListW(A)). (λ(k:Π(w_y:ListArity(A, inr(Unit, A, h))), (P (s w_y))). transport(ListW(A), P, (ConsW(A, h) (s Tt)), sup(Sum(Unit, A), ListArity(A), inr(Unit, A, h), s), transport((Unit → ListW(A)), (λ(w_f:(Unit → ListW(A))). ((ConsW(A, h) (s Tt)) = sup(Sum(Unit, A), ListArity(A), inr(Unit, A, h), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext(Unit, (λ(w_fx:Unit). ListW(A))) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_y), refl((s Tt))))), refl((ConsW(A, h) (s Tt)))), (((pc h) (s Tt)) (k Tt)))))), x) s) k)))), l))))))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext`
- **Definitions Used:** `(none)`

### NBG-308 `thm_treew_leaf_not_branch` (Derived)

- **Identifier:** `thm_treew_leaf_not_branch` (`NBG-308`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(l:TreeW(A)), Π(r:TreeW(A)), Π(h:((BranchW(A, l) r) = LeafW(A, a))), 𝟘`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(l:TreeW(A)), Pi(r:TreeW(A)), Pi(h:((BranchW(A, l) r) = LeafW(A, a))), Void`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(l:TreeW(A)). (λ(r:TreeW(A)). (λ(h:((BranchW(A, l) r) = LeafW(A, a))). (transport(TreeW(A), (λ(w_q:TreeW(A)). (IsLeafW(A, w_q) → IsLeafW(A, (BranchW(A, l) r)))), (BranchW(A, l) r), LeafW(A, a), h, (λ(w_z:IsLeafW(A, (BranchW(A, l) r))). w_z)) (λ(w_P:Prop). (λ(w_h:w_P). w_h))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-309 `thm_treew_leaf_inj` (Derived)

- **Identifier:** `thm_treew_leaf_inj` (`NBG-309`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(b:A), Π(h:(LeafW(A, a) = LeafW(A, b))), (a = b)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(b:A), Pi(h:(LeafW(A, a) = LeafW(A, b))), (a = b)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(b:A). (λ(h:(LeafW(A, a) = LeafW(A, b))). transport(TreeW(A), (λ(w_q:TreeW(A)). (a = (LabelOrW(A, a) w_q))), LeafW(A, a), LeafW(A, b), h, refl(a))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-310 `thm_treew_branch_inj_left` (Derived)

- **Identifier:** `thm_treew_branch_inj_left` (`NBG-310`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(l:TreeW(A)), Π(r:TreeW(A)), Π(l2:TreeW(A)), Π(r2:TreeW(A)), Π(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))), (l = l2)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(l:TreeW(A)), Pi(r:TreeW(A)), Pi(l2:TreeW(A)), Pi(r2:TreeW(A)), Pi(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))), (l = l2)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(l:TreeW(A)). (λ(r:TreeW(A)). (λ(l2:TreeW(A)). (λ(r2:TreeW(A)). (λ(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))). transport(TreeW(A), (λ(w_q:TreeW(A)). (l = LeftW(A, w_q))), (BranchW(A, l) r), (BranchW(A, l2) r2), h, refl(l))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-311 `thm_treew_branch_inj_right` (Derived)

- **Identifier:** `thm_treew_branch_inj_right` (`NBG-311`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(l:TreeW(A)), Π(r:TreeW(A)), Π(l2:TreeW(A)), Π(r2:TreeW(A)), Π(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))), (r = r2)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(l:TreeW(A)), Pi(r:TreeW(A)), Pi(l2:TreeW(A)), Pi(r2:TreeW(A)), Pi(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))), (r = r2)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(l:TreeW(A)). (λ(r:TreeW(A)). (λ(l2:TreeW(A)). (λ(r2:TreeW(A)). (λ(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))). transport(TreeW(A), (λ(w_q:TreeW(A)). (r = RightW(A, w_q))), (BranchW(A, l) r), (BranchW(A, l2) r2), h, refl(r))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-312 `thm_treew_induction` (Derived)

- **Identifier:** `thm_treew_induction` (`NBG-312`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(P:(TreeW(A) → Prop)), Π(pl:Π(a:A), (P LeafW(A, a))), Π(pb:Π(l:TreeW(A)), Π(r:TreeW(A)), ((P l) → ((P r) → (P (BranchW(A, l) r))))), Π(t:TreeW(A)), (P t)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(P:(TreeW(A) -> Prop)), Pi(pl:Pi(a:A), (P LeafW(A, a))), Pi(pb:Pi(l:TreeW(A)), Pi(r:TreeW(A)), ((P l) -> ((P r) -> (P (BranchW(A, l) r))))), Pi(t:TreeW(A)), (P t)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(P:(TreeW(A) → Prop)). (λ(pl:Π(a:A), (P LeafW(A, a))). (λ(pb:Π(l:TreeW(A)), Π(r:TreeW(A)), ((P l) → ((P r) → (P (BranchW(A, l) r))))). (λ(t:TreeW(A)). wrec(Sum(A, Unit), TreeArity(A), P, (λ(x:Sum(A, Unit)). (λ(s:Π(w_y:TreeArity(A, x)), TreeW(A)). (λ(k:Π(w_y:TreeArity(A, x)), (P (s w_y))). ((sum_rec(A, Unit, (λ(w_x2:Sum(A, Unit)). Π(s:Π(w_y:TreeArity(A, w_x2)), TreeW(A)), Π(k:Π(w_y:TreeArity(A, w_x2)), (P (s w_y))), (P sup(Sum(A, Unit), TreeArity(A), w_x2, s))), (λ(a:A). (λ(s:Π(w_y:TreeArity(A, inl(A, Unit, a))), TreeW(A)). (λ(k:Π(w_y:TreeArity(A, inl(A, Unit, a))), (P (s w_y))). transport(TreeW(A), P, LeafW(A, a), sup(Sum(A, Unit), TreeArity(A), inl(A, Unit, a), s), transport((Empty → TreeW(A)), (λ(w_f:(Empty → TreeW(A))). (LeafW(A, a) = sup(Sum(A, Unit), TreeArity(A), inl(A, Unit, a), w_f))), (λ(w_e:Empty). EmptyElim(TreeW(A), w_e)), s, (((pst_funext(Empty, (λ(w_fx:Empty). TreeW(A))) (λ(w_e:Empty). EmptyElim(TreeW(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(TreeW(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(TreeW(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(LeafW(A, a))), (pl a))))), (λ(u:Unit). (λ(s:Π(w_y:TreeArity(A, inr(A, Unit, u))), TreeW(A)). (λ(k:Π(w_y:TreeArity(A, inr(A, Unit, u))), (P (s w_y))). transport(TreeW(A), P, (BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))), sup(Sum(A, Unit), TreeArity(A), inr(A, Unit, u), s), transport(Unit, (λ(w_u3:Unit). ((BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArity(A), inr(A, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Bool → TreeW(A)), (λ(w_f:(Bool → TreeW(A))). ((BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArity(A), inr(A, Unit, Tt), w_f))), (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeW(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)), s, (((pst_funext(Bool, (λ(w_fx:Bool). TreeW(A))) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeW(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b))) s) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b3:Bool). (((λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeW(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)) w_b3) = (s w_b3))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inl(Unit, Unit, Tt)) = (s inl(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_v), refl((s inl(Unit, Unit, Tt))))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inr(Unit, Unit, Tt)) = (s inr(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_v), refl((s inr(Unit, Unit, Tt))))), w_b))), refl((BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt)))))), ((((pb (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) (k inl(Unit, Unit, Tt))) (k inr(Unit, Unit, Tt))))))), x) s) k)))), t))))))`
- **Axioms Used:** `pst_funext, pst_proof_irrelevance`
- **Definitions Used:** `(none)`

### NBG-313 `thm_nat_to_natw_round_trip` (Derived)

- **Identifier:** `thm_nat_to_natw_round_trip` (`NBG-313`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), (NatFromW(NatToW(n)) = n)`
- **Statement (ASCII):** `Pi(n:Nat), (NatFromW(NatToW(n)) = n)`
- **Proof Term:** `(λ(n:Nat). nat_rec((λ(w_m:Nat). (NatFromW(NatToW(w_m)) = w_m)), refl(0), (λ(w_k:Nat). (λ(w_ih:(NatFromW(NatToW(w_k)) = w_k)). transport(Nat, (λ(w_q:Nat). (succ(NatFromW(NatToW(w_k))) = succ(w_q))), NatFromW(NatToW(w_k)), w_k, w_ih, refl(succ(NatFromW(NatToW(w_k))))))), n))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-314 `thm_natw_to_nat_round_trip` (Derived)

- **Identifier:** `thm_natw_to_nat_round_trip` (`NBG-314`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:NatW), (NatToW(NatFromW(n)) = n)`
- **Statement (ASCII):** `Pi(n:NatW), (NatToW(NatFromW(n)) = n)`
- **Proof Term:** `(λ(n:NatW). (((((λ(P:(NatW → Prop)). (λ(pz:(P ZeroW)). (λ(ps:Π(n:NatW), ((P n) → (P SuccW(n)))). (λ(n:NatW). wrec(Bool, NatArity, P, (λ(x:Bool). (λ(s:Π(w_y:NatArity(x)), NatW). (λ(k:Π(w_y:NatArity(x)), (P (s w_y))). ((sum_rec(Unit, Unit, (λ(w_x2:Bool). Π(s:Π(w_y:NatArity(w_x2)), NatW), Π(k:Π(w_y:NatArity(w_x2)), (P (s w_y))), (P sup(Bool, NatArity, w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:NatArity(inl(Unit, Unit, u))), NatW). (λ(k:Π(w_y:NatArity(inl(Unit, Unit, u))), (P (s w_y))). transport(NatW, P, ZeroW, sup(Bool, NatArity, inl(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (ZeroW = sup(Bool, NatArity, inl(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Empty → NatW), (λ(w_f:(Empty → NatW)). (ZeroW = sup(Bool, NatArity, inl(Unit, Unit, Tt), w_f))), (λ(w_e:Empty). EmptyElim(NatW, w_e)), s, (((pst_funext(Empty, (λ(w_fx:Empty). NatW)) (λ(w_e:Empty). EmptyElim(NatW, w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(NatW, w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(NatW, w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(ZeroW))), pz)))), (λ(u:Unit). (λ(s:Π(w_y:NatArity(inr(Unit, Unit, u))), NatW). (λ(k:Π(w_y:NatArity(inr(Unit, Unit, u))), (P (s w_y))). transport(NatW, P, SuccW((s Tt)), sup(Bool, NatArity, inr(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (SuccW((s Tt)) = sup(Bool, NatArity, inr(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Unit → NatW), (λ(w_f:(Unit → NatW)). (SuccW((s Tt)) = sup(Bool, NatArity, inr(Unit, Unit, Tt), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext(Unit, (λ(w_fx:Unit). NatW)) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_y), refl((s Tt))))), refl(SuccW((s Tt))))), ((ps (s Tt)) (k Tt)))))), x) s) k)))), n))))) (λ(w_m:NatW). (NatToW(NatFromW(w_m)) = w_m))) refl(ZeroW)) (λ(w_k:NatW). (λ(w_ih:(NatToW(NatFromW(w_k)) = w_k)). transport(NatW, (λ(w_q:NatW). (SuccW(NatToW(NatFromW(w_k))) = SuccW(w_q))), NatToW(NatFromW(w_k)), w_k, w_ih, refl(SuccW(NatToW(NatFromW(w_k)))))))) n))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext`
- **Definitions Used:** `(none)`

### NBG-324 `thm_list_to_listw_round_trip` (Derived)

- **Identifier:** `thm_list_to_listw_round_trip` (`NBG-324`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(l:List(A)), (ListFromW(A, ListToW(A, l)) = l)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(l:List(A)), (ListFromW(A, ListToW(A, l)) = l)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(l:List(A)). list_rec(A, (λ(w_m:List(A)). (ListFromW(A, ListToW(A, w_m)) = w_m)), refl(nil(A)), (λ(w_h:A). (λ(w_t:List(A)). (λ(w_ih:(ListFromW(A, ListToW(A, w_t)) = w_t)). transport(List(A), (λ(w_q:List(A)). (cons(A, w_h, ListFromW(A, ListToW(A, w_t))) = cons(A, w_h, w_q))), ListFromW(A, ListToW(A, w_t)), w_t, w_ih, refl(cons(A, w_h, ListFromW(A, ListToW(A, w_t)))))))), l)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-325 `thm_listw_to_list_round_trip` (Derived)

- **Identifier:** `thm_listw_to_list_round_trip` (`NBG-325`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(l:ListW(A)), (ListToW(A, ListFromW(A, l)) = l)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(l:ListW(A)), (ListToW(A, ListFromW(A, l)) = l)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(l:ListW(A)). ((((((λ(A:LargeType_0). (λ(P:(ListW(A) → Prop)). (λ(pn:(P NilW(A))). (λ(pc:Π(h:A), Π(t:ListW(A)), ((P t) → (P (ConsW(A, h) t)))). (λ(l:ListW(A)). wrec(Sum(Unit, A), ListArity(A), P, (λ(x:Sum(Unit, A)). (λ(s:Π(w_y:ListArity(A, x)), ListW(A)). (λ(k:Π(w_y:ListArity(A, x)), (P (s w_y))). ((sum_rec(Unit, A, (λ(w_x2:Sum(Unit, A)). Π(s:Π(w_y:ListArity(A, w_x2)), ListW(A)), Π(k:Π(w_y:ListArity(A, w_x2)), (P (s w_y))), (P sup(Sum(Unit, A), ListArity(A), w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:ListArity(A, inl(Unit, A, u))), ListW(A)). (λ(k:Π(w_y:ListArity(A, inl(Unit, A, u))), (P (s w_y))). transport(ListW(A), P, NilW(A), sup(Sum(Unit, A), ListArity(A), inl(Unit, A, u), s), transport(Unit, (λ(w_u3:Unit). (NilW(A) = sup(Sum(Unit, A), ListArity(A), inl(Unit, A, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Empty → ListW(A)), (λ(w_f:(Empty → ListW(A))). (NilW(A) = sup(Sum(Unit, A), ListArity(A), inl(Unit, A, Tt), w_f))), (λ(w_e:Empty). EmptyElim(ListW(A), w_e)), s, (((pst_funext(Empty, (λ(w_fx:Empty). ListW(A))) (λ(w_e:Empty). EmptyElim(ListW(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(ListW(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(ListW(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(NilW(A)))), pn)))), (λ(h:A). (λ(s:Π(w_y:ListArity(A, inr(Unit, A, h))), ListW(A)). (λ(k:Π(w_y:ListArity(A, inr(Unit, A, h))), (P (s w_y))). transport(ListW(A), P, (ConsW(A, h) (s Tt)), sup(Sum(Unit, A), ListArity(A), inr(Unit, A, h), s), transport((Unit → ListW(A)), (λ(w_f:(Unit → ListW(A))). ((ConsW(A, h) (s Tt)) = sup(Sum(Unit, A), ListArity(A), inr(Unit, A, h), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext(Unit, (λ(w_fx:Unit). ListW(A))) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_y), refl((s Tt))))), refl((ConsW(A, h) (s Tt)))), (((pc h) (s Tt)) (k Tt)))))), x) s) k)))), l)))))) A) (λ(w_m:ListW(A)). (ListToW(A, ListFromW(A, w_m)) = w_m))) refl(NilW(A))) (λ(w_h:A). (λ(w_t:ListW(A)). (λ(w_ih:(ListToW(A, ListFromW(A, w_t)) = w_t)). transport(ListW(A), (λ(w_q:ListW(A)). ((ConsW(A, w_h) ListToW(A, ListFromW(A, w_t))) = (ConsW(A, w_h) w_q))), ListToW(A, ListFromW(A, w_t)), w_t, w_ih, refl((ConsW(A, w_h) ListToW(A, ListFromW(A, w_t))))))))) l)))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext`
- **Definitions Used:** `(none)`

### NBG-326 `thm_tree_to_treew_round_trip` (Derived)

- **Identifier:** `thm_tree_to_treew_round_trip` (`NBG-326`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(t:Tree(A)), (TreeFromW(A, TreeToW(A, t)) = t)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(t:Tree(A)), (TreeFromW(A, TreeToW(A, t)) = t)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(t:Tree(A)). tree_rec(A, (λ(w_m:Tree(A)). (TreeFromW(A, TreeToW(A, w_m)) = w_m)), (λ(w_a:A). refl(leaf(A, w_a))), (λ(w_l:Tree(A)). (λ(w_r:Tree(A)). (λ(w_il:(TreeFromW(A, TreeToW(A, w_l)) = w_l)). (λ(w_ir:(TreeFromW(A, TreeToW(A, w_r)) = w_r)). transport(Tree(A), (λ(w_q:Tree(A)). (branch(A, TreeFromW(A, TreeToW(A, w_l)), TreeFromW(A, TreeToW(A, w_r))) = branch(A, w_l, w_q))), TreeFromW(A, TreeToW(A, w_r)), w_r, w_ir, transport(Tree(A), (λ(w_q:Tree(A)). (branch(A, TreeFromW(A, TreeToW(A, w_l)), TreeFromW(A, TreeToW(A, w_r))) = branch(A, w_q, TreeFromW(A, TreeToW(A, w_r))))), TreeFromW(A, TreeToW(A, w_l)), w_l, w_il, refl(branch(A, TreeFromW(A, TreeToW(A, w_l)), TreeFromW(A, TreeToW(A, w_r)))))))))), t)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-327 `thm_treew_to_tree_round_trip` (Derived)

- **Identifier:** `thm_treew_to_tree_round_trip` (`NBG-327`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(t:TreeW(A)), (TreeToW(A, TreeFromW(A, t)) = t)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(t:TreeW(A)), (TreeToW(A, TreeFromW(A, t)) = t)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(t:TreeW(A)). ((((((λ(A:LargeType_0). (λ(P:(TreeW(A) → Prop)). (λ(pl:Π(a:A), (P LeafW(A, a))). (λ(pb:Π(l:TreeW(A)), Π(r:TreeW(A)), ((P l) → ((P r) → (P (BranchW(A, l) r))))). (λ(t:TreeW(A)). wrec(Sum(A, Unit), TreeArity(A), P, (λ(x:Sum(A, Unit)). (λ(s:Π(w_y:TreeArity(A, x)), TreeW(A)). (λ(k:Π(w_y:TreeArity(A, x)), (P (s w_y))). ((sum_rec(A, Unit, (λ(w_x2:Sum(A, Unit)). Π(s:Π(w_y:TreeArity(A, w_x2)), TreeW(A)), Π(k:Π(w_y:TreeArity(A, w_x2)), (P (s w_y))), (P sup(Sum(A, Unit), TreeArity(A), w_x2, s))), (λ(a:A). (λ(s:Π(w_y:TreeArity(A, inl(A, Unit, a))), TreeW(A)). (λ(k:Π(w_y:TreeArity(A, inl(A, Unit, a))), (P (s w_y))). transport(TreeW(A), P, LeafW(A, a), sup(Sum(A, Unit), TreeArity(A), inl(A, Unit, a), s), transport((Empty → TreeW(A)), (λ(w_f:(Empty → TreeW(A))). (LeafW(A, a) = sup(Sum(A, Unit), TreeArity(A), inl(A, Unit, a), w_f))), (λ(w_e:Empty). EmptyElim(TreeW(A), w_e)), s, (((pst_funext(Empty, (λ(w_fx:Empty). TreeW(A))) (λ(w_e:Empty). EmptyElim(TreeW(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(TreeW(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(TreeW(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(LeafW(A, a))), (pl a))))), (λ(u:Unit). (λ(s:Π(w_y:TreeArity(A, inr(A, Unit, u))), TreeW(A)). (λ(k:Π(w_y:TreeArity(A, inr(A, Unit, u))), (P (s w_y))). transport(TreeW(A), P, (BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))), sup(Sum(A, Unit), TreeArity(A), inr(A, Unit, u), s), transport(Unit, (λ(w_u3:Unit). ((BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArity(A), inr(A, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Bool → TreeW(A)), (λ(w_f:(Bool → TreeW(A))). ((BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArity(A), inr(A, Unit, Tt), w_f))), (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeW(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)), s, (((pst_funext(Bool, (λ(w_fx:Bool). TreeW(A))) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeW(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b))) s) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b3:Bool). (((λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeW(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)) w_b3) = (s w_b3))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inl(Unit, Unit, Tt)) = (s inl(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_v), refl((s inl(Unit, Unit, Tt))))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inr(Unit, Unit, Tt)) = (s inr(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_v), refl((s inr(Unit, Unit, Tt))))), w_b))), refl((BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt)))))), ((((pb (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) (k inl(Unit, Unit, Tt))) (k inr(Unit, Unit, Tt))))))), x) s) k)))), t)))))) A) (λ(w_m:TreeW(A)). (TreeToW(A, TreeFromW(A, w_m)) = w_m))) (λ(w_a:A). refl(LeafW(A, w_a)))) (λ(w_l:TreeW(A)). (λ(w_r:TreeW(A)). (λ(w_il:(TreeToW(A, TreeFromW(A, w_l)) = w_l)). (λ(w_ir:(TreeToW(A, TreeFromW(A, w_r)) = w_r)). transport(TreeW(A), (λ(w_q:TreeW(A)). ((BranchW(A, TreeToW(A, TreeFromW(A, w_l))) TreeToW(A, TreeFromW(A, w_r))) = (BranchW(A, w_l) w_q))), TreeToW(A, TreeFromW(A, w_r)), w_r, w_ir, transport(TreeW(A), (λ(w_q:TreeW(A)). ((BranchW(A, TreeToW(A, TreeFromW(A, w_l))) TreeToW(A, TreeFromW(A, w_r))) = (BranchW(A, w_q) TreeToW(A, TreeFromW(A, w_r))))), TreeToW(A, TreeFromW(A, w_l)), w_l, w_il, refl((BranchW(A, TreeToW(A, TreeFromW(A, w_l))) TreeToW(A, TreeFromW(A, w_r))))))))))) t)))`
- **Axioms Used:** `pst_funext, pst_proof_irrelevance`
- **Definitions Used:** `(none)`

### NBG-328 `thm_small_identity` (Derived)

- **Identifier:** `thm_small_identity` (`NBG-328`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:SmallType_0), (X → X)`
- **Statement (ASCII):** `Pi(X:SmallType_0), (X -> X)`
- **Proof Term:** `(λ(X:SmallType_0). (λ(x:X). x))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-329 `thm_small_identity_by_large` (Derived)

- **Identifier:** `thm_small_identity_by_large` (`NBG-329`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:SmallType_0), (X → X)`
- **Statement (ASCII):** `Pi(X:SmallType_0), (X -> X)`
- **Proof Term:** `(λ(X:SmallType_0). ((λ(Y:LargeType_0). (λ(y:Y). y)) X))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-330 `thm_natws_induction` (Derived)

- **Identifier:** `thm_natws_induction` (`NBG-330`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(NatWS → Prop)), Π(pz:(P ZeroWS)), Π(ps:Π(n:NatWS), ((P n) → (P SuccWS(n)))), Π(n:NatWS), (P n)`
- **Statement (ASCII):** `Pi(P:(NatWS -> Prop)), Pi(pz:(P ZeroWS)), Pi(ps:Pi(n:NatWS), ((P n) -> (P SuccWS(n)))), Pi(n:NatWS), (P n)`
- **Proof Term:** `(λ(P:(NatWS → Prop)). (λ(pz:(P ZeroWS)). (λ(ps:Π(n:NatWS), ((P n) → (P SuccWS(n)))). (λ(n:NatWS). wrec(Bool, NatArityS, P, (λ(x:Bool). (λ(s:Π(w_y:NatArityS(x)), NatWS). (λ(k:Π(w_y:NatArityS(x)), (P (s w_y))). ((sum_rec(Unit, Unit, (λ(w_x2:Bool). Π(s:Π(w_y:NatArityS(w_x2)), NatWS), Π(k:Π(w_y:NatArityS(w_x2)), (P (s w_y))), (P sup(Bool, NatArityS, w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:NatArityS(inl(Unit, Unit, u))), NatWS). (λ(k:Π(w_y:NatArityS(inl(Unit, Unit, u))), (P (s w_y))). transport(NatWS, P, ZeroWS, sup(Bool, NatArityS, inl(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (ZeroWS = sup(Bool, NatArityS, inl(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Empty → NatWS), (λ(w_f:(Empty → NatWS)). (ZeroWS = sup(Bool, NatArityS, inl(Unit, Unit, Tt), w_f))), (λ(w_e:Empty). EmptyElim(NatWS, w_e)), s, (((pst_funext_small(Empty, (λ(w_fx:Empty). NatWS)) (λ(w_e:Empty). EmptyElim(NatWS, w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(NatWS, w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(NatWS, w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(ZeroWS))), pz)))), (λ(u:Unit). (λ(s:Π(w_y:NatArityS(inr(Unit, Unit, u))), NatWS). (λ(k:Π(w_y:NatArityS(inr(Unit, Unit, u))), (P (s w_y))). transport(NatWS, P, SuccWS((s Tt)), sup(Bool, NatArityS, inr(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (SuccWS((s Tt)) = sup(Bool, NatArityS, inr(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Unit → NatWS), (λ(w_f:(Unit → NatWS)). (SuccWS((s Tt)) = sup(Bool, NatArityS, inr(Unit, Unit, Tt), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext_small(Unit, (λ(w_fx:Unit). NatWS)) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_y), refl((s Tt))))), refl(SuccWS((s Tt))))), ((ps (s Tt)) (k Tt)))))), x) s) k)))), n)))))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext_small`
- **Definitions Used:** `(none)`

### NBG-331 `thm_listws_induction` (Derived)

- **Identifier:** `thm_listws_induction` (`NBG-331`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(P:(ListWS(A) → Prop)), Π(pn:(P NilWS(A))), Π(pc:Π(h:A), Π(t:ListWS(A)), ((P t) → (P (ConsWS(A, h) t)))), Π(l:ListWS(A)), (P l)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(P:(ListWS(A) -> Prop)), Pi(pn:(P NilWS(A))), Pi(pc:Pi(h:A), Pi(t:ListWS(A)), ((P t) -> (P (ConsWS(A, h) t)))), Pi(l:ListWS(A)), (P l)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(P:(ListWS(A) → Prop)). (λ(pn:(P NilWS(A))). (λ(pc:Π(h:A), Π(t:ListWS(A)), ((P t) → (P (ConsWS(A, h) t)))). (λ(l:ListWS(A)). wrec(Sum(Unit, A), ListArityS(A), P, (λ(x:Sum(Unit, A)). (λ(s:Π(w_y:ListArityS(A, x)), ListWS(A)). (λ(k:Π(w_y:ListArityS(A, x)), (P (s w_y))). ((sum_rec(Unit, A, (λ(w_x2:Sum(Unit, A)). Π(s:Π(w_y:ListArityS(A, w_x2)), ListWS(A)), Π(k:Π(w_y:ListArityS(A, w_x2)), (P (s w_y))), (P sup(Sum(Unit, A), ListArityS(A), w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:ListArityS(A, inl(Unit, A, u))), ListWS(A)). (λ(k:Π(w_y:ListArityS(A, inl(Unit, A, u))), (P (s w_y))). transport(ListWS(A), P, NilWS(A), sup(Sum(Unit, A), ListArityS(A), inl(Unit, A, u), s), transport(Unit, (λ(w_u3:Unit). (NilWS(A) = sup(Sum(Unit, A), ListArityS(A), inl(Unit, A, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Empty → ListWS(A)), (λ(w_f:(Empty → ListWS(A))). (NilWS(A) = sup(Sum(Unit, A), ListArityS(A), inl(Unit, A, Tt), w_f))), (λ(w_e:Empty). EmptyElim(ListWS(A), w_e)), s, (((pst_funext_small(Empty, (λ(w_fx:Empty). ListWS(A))) (λ(w_e:Empty). EmptyElim(ListWS(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(ListWS(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(ListWS(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(NilWS(A)))), pn)))), (λ(h:A). (λ(s:Π(w_y:ListArityS(A, inr(Unit, A, h))), ListWS(A)). (λ(k:Π(w_y:ListArityS(A, inr(Unit, A, h))), (P (s w_y))). transport(ListWS(A), P, (ConsWS(A, h) (s Tt)), sup(Sum(Unit, A), ListArityS(A), inr(Unit, A, h), s), transport((Unit → ListWS(A)), (λ(w_f:(Unit → ListWS(A))). ((ConsWS(A, h) (s Tt)) = sup(Sum(Unit, A), ListArityS(A), inr(Unit, A, h), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext_small(Unit, (λ(w_fx:Unit). ListWS(A))) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_y), refl((s Tt))))), refl((ConsWS(A, h) (s Tt)))), (((pc h) (s Tt)) (k Tt)))))), x) s) k)))), l))))))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext_small`
- **Definitions Used:** `(none)`

### NBG-332 `thm_treews_induction` (Derived)

- **Identifier:** `thm_treews_induction` (`NBG-332`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(P:(TreeWS(A) → Prop)), Π(pl:Π(a:A), (P LeafWS(A, a))), Π(pb:Π(l:TreeWS(A)), Π(r:TreeWS(A)), ((P l) → ((P r) → (P (BranchWS(A, l) r))))), Π(t:TreeWS(A)), (P t)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(P:(TreeWS(A) -> Prop)), Pi(pl:Pi(a:A), (P LeafWS(A, a))), Pi(pb:Pi(l:TreeWS(A)), Pi(r:TreeWS(A)), ((P l) -> ((P r) -> (P (BranchWS(A, l) r))))), Pi(t:TreeWS(A)), (P t)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(P:(TreeWS(A) → Prop)). (λ(pl:Π(a:A), (P LeafWS(A, a))). (λ(pb:Π(l:TreeWS(A)), Π(r:TreeWS(A)), ((P l) → ((P r) → (P (BranchWS(A, l) r))))). (λ(t:TreeWS(A)). wrec(Sum(A, Unit), TreeArityS(A), P, (λ(x:Sum(A, Unit)). (λ(s:Π(w_y:TreeArityS(A, x)), TreeWS(A)). (λ(k:Π(w_y:TreeArityS(A, x)), (P (s w_y))). ((sum_rec(A, Unit, (λ(w_x2:Sum(A, Unit)). Π(s:Π(w_y:TreeArityS(A, w_x2)), TreeWS(A)), Π(k:Π(w_y:TreeArityS(A, w_x2)), (P (s w_y))), (P sup(Sum(A, Unit), TreeArityS(A), w_x2, s))), (λ(a:A). (λ(s:Π(w_y:TreeArityS(A, inl(A, Unit, a))), TreeWS(A)). (λ(k:Π(w_y:TreeArityS(A, inl(A, Unit, a))), (P (s w_y))). transport(TreeWS(A), P, LeafWS(A, a), sup(Sum(A, Unit), TreeArityS(A), inl(A, Unit, a), s), transport((Empty → TreeWS(A)), (λ(w_f:(Empty → TreeWS(A))). (LeafWS(A, a) = sup(Sum(A, Unit), TreeArityS(A), inl(A, Unit, a), w_f))), (λ(w_e:Empty). EmptyElim(TreeWS(A), w_e)), s, (((pst_funext_small(Empty, (λ(w_fx:Empty). TreeWS(A))) (λ(w_e:Empty). EmptyElim(TreeWS(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(TreeWS(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(TreeWS(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(LeafWS(A, a))), (pl a))))), (λ(u:Unit). (λ(s:Π(w_y:TreeArityS(A, inr(A, Unit, u))), TreeWS(A)). (λ(k:Π(w_y:TreeArityS(A, inr(A, Unit, u))), (P (s w_y))). transport(TreeWS(A), P, (BranchWS(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))), sup(Sum(A, Unit), TreeArityS(A), inr(A, Unit, u), s), transport(Unit, (λ(w_u3:Unit). ((BranchWS(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArityS(A), inr(A, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) u), transport((Bool → TreeWS(A)), (λ(w_f:(Bool → TreeWS(A))). ((BranchWS(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArityS(A), inr(A, Unit, Tt), w_f))), (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeWS(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)), s, (((pst_funext_small(Bool, (λ(w_fx:Bool). TreeWS(A))) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeWS(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b))) s) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b3:Bool). (((λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeWS(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)) w_b3) = (s w_b3))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inl(Unit, Unit, Tt)) = (s inl(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_v), refl((s inl(Unit, Unit, Tt))))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inr(Unit, Unit, Tt)) = (s inr(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:Π(w_P:Prop), w_P). (w_q (Tt = inr(𝟙, 𝟘, w_q)))), u)) w_v), refl((s inr(Unit, Unit, Tt))))), w_b))), refl((BranchWS(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt)))))), ((((pb (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) (k inl(Unit, Unit, Tt))) (k inr(Unit, Unit, Tt))))))), x) s) k)))), t))))))`
- **Axioms Used:** `pst_funext_small, pst_proof_irrelevance`
- **Definitions Used:** `(none)`

### NBG-290 `def_class_universe` (Definitional)

- **Identifier:** `def_class_universe` (`NBG-290`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (class-universe(U) ↔ (Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × (Tight(U) × (ω ∈ U)))))))`
- **Statement (ASCII):** `Pi(U:Class), (class-universe(U) <-> (Tr(U) * (Hereditary(U) * (Powerful(U) * (Pairful(U) * (Tight(U) * (omega in U)))))))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:class-universe(U)). let res:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × (Tight(U) × (ω ∈ U)))))) = h in res), (λ(h:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × (Tight(U) × (ω ∈ U))))))). let res:class-universe(U) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-291 `def_universe` (Definitional)

- **Identifier:** `def_universe` (`NBG-291`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (universe(U) ↔ (class-universe(U) × set(U)))`
- **Statement (ASCII):** `Pi(U:Class), (universe(U) <-> (class-universe(U) * set(U)))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:universe(U)). let res:(class-universe(U) × set(U)) = h in res), (λ(h:(class-universe(U) × set(U))). let res:universe(U) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

