<!-- AUTO-GENERATED FILE -- DO NOT EDIT DIRECTLY BY AI OR HAND.
     Source files: set_theory_prover/program/mktd3/kernel/dependent_syntax.ML,
                   set_theory_prover/program/mktd3/kernel/dependent_eval.ML,
                   set_theory_prover/program/mktd3/kernel/dependent_typechecker.ML,
                   set_theory_prover/program/mktd3/library/verified_theorems.ML
     Generator:    set_theory_prover/program/mktd3/site/MKTD3_html_generator.ML
     Regenerate:   cd /botworkspace/set_theory_prover && bash tools/export_site.sh --only MKTD3
-->

# MKTD3 library

Agent-friendly Markdown edition generated directly from `set_theory_prover/program/mktd3/library/verified_theorems.ML` via `MKTD3_html_generator.ML` for **MKTD3**.

- **At generation time:** 373/373 Mechanically Type-Checked Records (320 Derived Theorems, 46 Conservative Definitions, 7 Irreducible MK/NBG Axioms).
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
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), (A → (A ∨ B))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), (A -> (A \/ B))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(a:A). (λ(C:Prop). (λ(fa:(A → C)). (λ(fb:(B → C)). (fa a)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-007 `thm_a07` (Derived)

- **Identifier:** `thm_a07` (`NBG-007`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), (B → (A ∨ B))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), (B -> (A \/ B))`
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
- **Statement (Unicode):** `Π(B:(Class → Prop)), Π(c:Class), ((B c) → ∃(x:Class)((B x)))`
- **Statement (ASCII):** `Pi(B:(Class -> Prop)), Pi(c:Class), ((B c) -> exists(x:Class)((B x)))`
- **Proof Term:** `(λ(B:(Class → Prop)). (λ(c:Class). (λ(witness:(B c)). (λ(C:Prop). (λ(k:Π(x:Class), ((B x) → C)). ((k c) witness))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-021 `def_is_set` (Definitional)

- **Identifier:** `def_is_set` (`NBG-021`, kind: `Definitional`)
- **Statement (Unicode):** `Π(X:Class), (set(X) ↔ (∃(Y:Class)((X ∈ Y))))`
- **Statement (ASCII):** `Pi(X:Class), (set(X) <-> (exists(Y:Class)((X in Y))))`
- **Proof Term:** `(λ(X:Class). ⟨(λ(h:set(X)). let res:∃(Y:Class)((X ∈ Y)) = h in res), (λ(h:∃(Y:Class)((X ∈ Y))). let res:set(X) = h in res)⟩)`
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
- **Statement (Unicode):** `Π(X:Class), ((X = ∅) ↔ (∀(z∈X)(𝟘)))`
- **Statement (ASCII):** `Pi(X:Class), ((X = EmptySet) <-> (forall(z in X)(Void)))`
- **Proof Term:** `(λ(X:Class). ⟨(λ(hEq:(X = ∅)). (λ(z:Class). (λ(hzX:(z ∈ X)). pst_empty_no_elements(z, ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) ∅) hEq) hzX))))), (λ(hNoElts:∀(z∈X)(𝟘)). (axm_extensionality(X, ∅) (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). pst_false_elim((z ∈ ∅), ((hNoElts z) hzX))), (λ(hzE:(z ∈ ∅)). pst_false_elim((z ∈ X), pst_empty_no_elements(z, hzE)))⟩)))⟩)`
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
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), ((X ⊆ Y) ↔ (∀(z∈X)((z ∈ Y))))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), ((X c= Y) <-> (forall(z in X)((z in Y))))`
- **Proof Term:** `(λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). let res:∀(z∈X)((z ∈ Y)) = h in res), (λ(h:∀(z∈X)((z ∈ Y))). let res:(X ⊆ Y) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-026 `thm_emptyset_is_subclass` (Derived)

- **Identifier:** `thm_emptyset_is_subclass` (`NBG-026`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), ∀(z∈∅)((z ∈ X))`
- **Statement (ASCII):** `Pi(X:Class), forall(z in EmptySet)((z in X))`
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
- **Statement (Unicode):** `Π(A:Class), (Ord(A) ↔ (Tr(A) × (∀(B∈A)(Tr(B)))))`
- **Statement (ASCII):** `Pi(A:Class), (Ord(A) <-> (Tr(A) * (forall(B in A)(Tr(B)))))`
- **Proof Term:** `(λ(A:Class). ⟨(λ(h:Ord(A)). let res:(Tr(A) × (∀(B∈A)(Tr(B)))) = h in res), (λ(h:(Tr(A) × (∀(B∈A)(Tr(B))))). let res:Ord(A) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-032 `axm_global_choice` (Axiomatic)

- **Identifier:** `axm_global_choice` (`NBG-032`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(A:Class), ((∃(x:Class)((x ∈ A))) → (choice(A) ∈ A))`
- **Statement (ASCII):** `Pi(A:Class), ((exists(x:Class)((x in A))) -> (choice(A) in A))`
- **Proof Term:** `axm_global_choice`
- **Axioms Used:** `axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-033 `thm_subset_refl` (Derived)

- **Identifier:** `thm_subset_refl` (`NBG-033`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), ∀(z∈X)((z ∈ X))`
- **Statement (ASCII):** `Pi(X:Class), forall(z in X)((z in X))`
- **Proof Term:** `(λ(X:Class). (λ(z:Class). (λ(hz:(z ∈ X)). hz)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-034 `thm_subset_trans` (Derived)

- **Identifier:** `thm_subset_trans` (`NBG-034`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), Π(Z:Class), ((∀(z∈X)((z ∈ Y))) → ((∀(z∈Y)((z ∈ Z))) → ∀(z∈X)((z ∈ Z))))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), Pi(Z:Class), ((forall(z in X)((z in Y))) -> ((forall(z in Y)((z in Z))) -> forall(z in X)((z in Z))))`
- **Proof Term:** `(λ(X:Class). (λ(Y:Class). (λ(Z:Class). (λ(h1:∀(z∈X)((z ∈ Y))). (λ(h2:∀(z∈Y)((z ∈ Z))). (λ(z:Class). (λ(hz:(z ∈ X)). ((h2 z) ((h1 z) hz)))))))))`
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
- **Proof Term:** `pst_ind_intro(V, ⟨(snd(((fst(def_universal_class(V)) refl(V)) ∅)) pst_empty_set), (λ(y:Class). (λ(hyInV:(y ∈ V)). (snd(((fst(def_universal_class(V)) refl(V)) SuccOrd(y))) pst_ord_succ_set(y, (fst(((fst(def_universal_class(V)) refl(V)) y)) hyInV)))))⟩)`
- **Axioms Used:** `pst_ind_intro, pst_empty_set, pst_ord_succ_set, axm_extensionality`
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
- **Proof Term:** `pst_ind_intro(ω, ⟨(snd(def_omega(∅)) (λ(Q:Class). (λ(hIndQ:Ind(Q)). fst(pst_ind_elim(Q, hIndQ))))), (λ(y:Class). (λ(hyInOmega:(y ∈ ω)). (snd(def_omega(SuccOrd(y))) (λ(Q:Class). (λ(hIndQ:Ind(Q)). ((snd(pst_ind_elim(Q, hIndQ)) y) (((fst(def_omega(y)) hyInOmega) Q) hIndQ)))))))⟩)`
- **Axioms Used:** `pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-047 `thm_tr_omega` (Derived)

- **Identifier:** `thm_tr_omega` (`NBG-047`, kind: `Derived`)
- **Statement (Unicode):** `Tr(ω)`
- **Statement (ASCII):** `Tr(omega)`
- **Proof Term:** `pst_omega_trans_from_ind(thm_omega_ind, pst_omega_elements_trans)`
- **Axioms Used:** `pst_omega_trans_from_ind, pst_omega_elements_trans, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-048 `thm_ord_omega` (Derived)

- **Identifier:** `thm_ord_omega` (`NBG-048`, kind: `Derived`)
- **Statement (Unicode):** `Ord(ω)`
- **Statement (ASCII):** `Ord(omega)`
- **Proof Term:** `(snd(def_ord(ω)) ⟨thm_tr_omega, pst_omega_elements_trans⟩)`
- **Axioms Used:** `pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-049 `thm_omega_in_on` (Derived)

- **Identifier:** `thm_omega_in_on` (`NBG-049`, kind: `Derived`)
- **Statement (Unicode):** `(ω ∈ On)`
- **Statement (ASCII):** `(omega in On)`
- **Proof Term:** `pst_on_intro(ω, ⟨axm_omega_set, thm_ord_omega⟩)`
- **Axioms Used:** `pst_on_intro, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-050 `thm_on_ind` (Derived)

- **Identifier:** `thm_on_ind` (`NBG-050`, kind: `Derived`)
- **Statement (Unicode):** `((∅ ∈ On) × (∀(a∈On)((SuccOrd(a) ∈ On))))`
- **Statement (ASCII):** `((EmptySet in On) * (forall(a in On)((SuccOrd(a) in On))))`
- **Proof Term:** `⟨pst_on_intro(∅, ⟨pst_empty_set, pst_empty_ord⟩), (λ(a:Class). (λ(hIn:(a ∈ On)). pst_on_intro(SuccOrd(a), ⟨pst_ord_succ_set(a, fst(pst_on_elim(a, hIn))), pst_ord_succ_ord(a, pst_on_elim(a, hIn))⟩)))⟩`
- **Axioms Used:** `pst_on_intro, pst_empty_set, pst_empty_ord, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-051 `def_is_card` (Definitional)

- **Identifier:** `def_is_card` (`NBG-051`, kind: `Definitional`)
- **Statement (Unicode):** `Π(C:Class), (Card(C) ↔ (∃(K:Class)((CardOf(K) = C))))`
- **Statement (ASCII):** `Pi(C:Class), (Card(C) <-> (exists(K:Class)((CardOf(K) = C))))`
- **Proof Term:** `(λ(C:Class). ⟨(λ(h:Card(C)). let res:∃(K:Class)((CardOf(K) = C)) = h in res), (λ(h:∃(K:Class)((CardOf(K) = C))). let res:Card(C) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-053 `thm_on_card` (Derived)

- **Identifier:** `thm_on_card` (`NBG-053`, kind: `Derived`)
- **Statement (Unicode):** `Card(On)`
- **Statement (ASCII):** `Card(On)`
- **Proof Term:** `(snd(def_is_card(On)) (λ(C:Prop). (λ(k:Π(K:Class), ((CardOf(K) = On) → C)). ((k V) let emptyFamily%:∀(a%∈Kappa((λ(a%:Class). ((a% ∈ On) × (V ≼ a%)))))(𝟘) = (λ(a%:Class). (λ(ha%:(a% ∈ Kappa((λ(a%:Class). ((a% ∈ On) × (V ≼ a%)))))). let elig%:(set(a%) × ((a% ∈ On) × (V ≼ a%))) = ha% in let setA%:set(a%) = fst(elig%) in ((let typed%:∃(f%:Class)(((f% : V → a%) × Injective(f%))) = snd(snd(elig%)) in typed% 𝟘) (λ(f%:Class). (λ(graph%:((f% : V → a%) × Injective(f%))). ((((snd(snd(let typed%:(function(f%) × ((∀(p∈f%)(∃(x∈V)(∃(y∈a%)((p = DOPair(x, y)))))) × (∀(x∈V)(∃(y∈a%)((DOPair(x, y) ∈ f%)))))) = fst(graph%) in typed%)) Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)))))))) let typed%:(set(Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)))))))) × 𝟙) = ⟨(axm_heredity(Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘))))))), a%) ⟨(λ(z%:Class). (λ(hz%:(z% ∈ Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘))))))))). fst(snd(let typed%:(set(z%) × ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)))))) = hz% in typed%)))), setA%⟩), (λ(P:Prop). (λ(h:P). h))⟩ in typed%) 𝟘) (λ(z%:Class). (λ(output%:((z% ∈ a%) × (DOPair(Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘))))))), z%) ∈ f%))). let outside%:((z% ∈ Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)))))))) → 𝟘) = (λ(inside%:(z% ∈ Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘))))))))). ((snd(snd(let typed%:(set(z%) × ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)))))) = inside% in typed%)) 𝟘) (λ(s%:Class). (λ(omits%:((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘))). (snd(omits%) transport(Class, (λ(w%:Class). (z% ∈ w%)), Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘))))))), s%, ((((let typed%:Π(x%:Class), Π(u%:Class), ((DOPair(x%, z%) ∈ f%) → ((DOPair(u%, z%) ∈ f%) → (x% = u%))) = (let typed%:Π(y:Class), AtMostOne((λ(x:Class). (DOPair(x, y) ∈ f%))) = snd(graph%) in typed% z%) in typed% Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)))))))) s%) snd(output%)) fst(omits%)), inside%)))))) in (outside% let typed%:(z% ∈ Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)))))))) = let typed%:(set(z%) × ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)))))) = ⟨(λ(C:Prop). (λ(k:Π(container%:Class), ((z% ∈ container%) → C)). ((k a%) fst(output%)))), ⟨fst(output%), (λ(C:Prop). (λ(k:Π(s%:Class), (((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)) → C)). ((k Kappa((λ(z%:Class). ((z% ∈ a%) × (∃(s%:Class)(((DOPair(s%, z%) ∈ f%) × ((z% ∈ s%) → 𝟘)))))))) ⟨snd(output%), outside%⟩)))⟩⟩ in typed% in typed%))))))))) in (axm_extensionality(CardOf(V), On) (λ(z%:Class). ⟨(λ(h%:(z% ∈ CardOf(V))). fst(let typed%:((z% ∈ On) × (z% ∈ ⋂(Kappa((λ(a%:Class). ((a% ∈ On) × (V ≼ a%))))))) = h% in typed%)), (λ(h%:(z% ∈ On)). let typed%:((z% ∈ On) × (z% ∈ ⋂(Kappa((λ(a%:Class). ((a% ∈ On) × (V ≼ a%))))))) = ⟨h%, let typed%:(set(z%) × (∀(a%∈Kappa((λ(a%:Class). ((a% ∈ On) × (V ≼ a%)))))((z% ∈ a%)))) = ⟨(λ(C:Prop). (λ(k:Π(container%:Class), ((z% ∈ container%) → C)). ((k On) h%))), (λ(a%:Class). (λ(ha%:(a% ∈ Kappa((λ(a%:Class). ((a% ∈ On) × (V ≼ a%)))))). pst_false_elim((z% ∈ a%), ((emptyFamily% a%) ha%))))⟩ in typed%⟩ in typed%)⟩))))))`
- **Axioms Used:** `axm_heredity, axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-054 `thm_v_not_card` (Derived)

- **Identifier:** `thm_v_not_card` (`NBG-054`, kind: `Derived`)
- **Statement (Unicode):** `(Card(V) → 𝟘)`
- **Statement (ASCII):** `(Card(V) -> Void)`
- **Proof Term:** `(λ(hCardV:Card(V)). (((fst(def_is_card(V)) hCardV) 𝟘) (λ(K:Class). (λ(hEqV:(CardOf(K) = V)). pst_cardof_never_v(K, hEqV)))))`
- **Axioms Used:** `pst_cardof_never_v`
- **Definitions Used:** `(none)`

### NBG-055 `axm_tarski_universes` (Axiomatic)

- **Identifier:** `axm_tarski_universes` (`NBG-055`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(X:Class), (set(X) → ∃(U:Class)((universe(U) × (X ∈ U))))`
- **Statement (ASCII):** `Pi(X:Class), (set(X) -> exists(U:Class)((universe(U) * (X in U))))`
- **Proof Term:** `axm_tarski_universes`
- **Axioms Used:** `axm_tarski_universes`
- **Definitions Used:** `(none)`

### NBG-056 `def_binary_union` (Definitional)

- **Identifier:** `def_binary_union` (`NBG-056`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(z:Class), ((z ∈ (A ∪ B)) ↔ ((z ∈ A) ∨ (z ∈ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(z:Class), ((z in (A u+ B)) <-> ((z in A) \/ (z in B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∪ B))). let res:((z ∈ A) ∨ (z ∈ B)) = h in res), (λ(h:((z ∈ A) ∨ (z ∈ B))). let res:(z ∈ (A ∪ B)) = h in res)⟩)))`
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
- **Statement (Unicode):** `Π(A:Class), Π(z:Class), ((z ∈ ⋃(A)) ↔ (∃(y∈A)((z ∈ y))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(z:Class), ((z in Union(A)) <-> (exists(y in A)((z in y))))`
- **Proof Term:** `(λ(A:Class). (λ(z:Class). ⟨(λ(h:(z ∈ ⋃(A))). let res:∃(y∈A)((z ∈ y)) = h in res), (λ(h:∃(y∈A)((z ∈ y))). let res:(z ∈ ⋃(A)) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-059 `def_unary_inter` (Definitional)

- **Identifier:** `def_unary_inter` (`NBG-059`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(z:Class), ((z ∈ ⋂(A)) ↔ (set(z) × (∀(y∈A)((z ∈ y)))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(z:Class), ((z in Inter(A)) <-> (set(z) * (forall(y in A)((z in y)))))`
- **Proof Term:** `(λ(A:Class). (λ(z:Class). ⟨(λ(h:(z ∈ ⋂(A))). let res:(set(z) × (∀(y∈A)((z ∈ y)))) = h in res), (λ(h:(set(z) × (∀(y∈A)((z ∈ y))))). let res:(z ∈ ⋂(A)) = h in res)⟩))`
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
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(z:Class), ((z ∈ {a, b}) ↔ (set(z) × ((z = a) ∨ (z = b))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(z:Class), ((z in {a, b}) <-> (set(z) * ((z = a) \/ (z = b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). let res:(set(z) × ((z = a) ∨ (z = b))) = h in res), (λ(h:(set(z) × ((z = a) ∨ (z = b)))). let res:(z ∈ {a, b}) = h in res)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-062 `thm_russell_class_not_set` (Derived)

- **Identifier:** `thm_russell_class_not_set` (`NBG-062`, kind: `Derived`)
- **Statement (Unicode):** `((∃(R:Class)((set(R) × (Π(x:Class), ((x ∈ R) ↔ (set(x) × ((x ∈ x) → 𝟘))))))) → 𝟘)`
- **Statement (ASCII):** `((exists(R:Class)((set(R) * (Pi(x:Class), ((x in R) <-> (set(x) * ((x in x) -> Void))))))) -> Void)`
- **Proof Term:** `(λ(hExists:∃(R:Class)((set(R) × (Π(x:Class), ((x ∈ R) ↔ (set(x) × ((x ∈ x) → 𝟘))))))). ((hExists 𝟘) (λ(R:Class). (λ(hPairR:(set(R) × (Π(x:Class), ((x ∈ R) ↔ (set(x) × ((x ∈ x) → 𝟘)))))). ((λ(hIn:(R ∈ R)). (snd((fst((snd(hPairR) R)) hIn)) hIn)) (snd((snd(hPairR) R)) ⟨fst(hPairR), (λ(hIn:(R ∈ R)). (snd((fst((snd(hPairR) R)) hIn)) hIn))⟩))))))`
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
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst(thm_dunaev_tagged_pair_proj(A, B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst(thm_dunaev_tagged_pair_proj(C, D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd(thm_dunaev_tagged_pair_proj(A, B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd(thm_dunaev_tagged_pair_proj(C, D)))⟩)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-065 `thm_empty_set_elim` (Derived)

- **Identifier:** `thm_empty_set_elim` (`NBG-065`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), ((∀(z∈X)(𝟘)) → (X = ∅))`
- **Statement (ASCII):** `Pi(X:Class), ((forall(z in X)(Void)) -> (X = EmptySet))`
- **Proof Term:** `(λ(X:Class). (λ(h:∀(z∈X)(𝟘)). (axm_extensionality(X, ∅) (λ(z:Class). ⟨(λ(hz:(z ∈ X)). pst_false_elim((z ∈ ∅), ((h z) hz))), (λ(hz:(z ∈ ∅)). pst_false_elim((z ∈ X), pst_empty_no_elements(z, hz)))⟩))))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-066 `thm_every_set_in_v` (Derived)

- **Identifier:** `thm_every_set_in_v` (`NBG-066`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), (set(x) → (x ∈ V))`
- **Statement (ASCII):** `Pi(x:Class), (set(x) -> (x in V))`
- **Proof Term:** `(λ(x:Class). snd(((fst(def_universal_class(V)) refl(V)) x)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-067 `thm_in_v_is_set` (Derived)

- **Identifier:** `thm_in_v_is_set` (`NBG-067`, kind: `Derived`)
- **Statement (Unicode):** `∀(x∈V)(set(x))`
- **Statement (ASCII):** `forall(x in V)(set(x))`
- **Proof Term:** `(λ(x:Class). fst(((fst(def_universal_class(V)) refl(V)) x)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-068 `thm_emptyset_in_v` (Derived)

- **Identifier:** `thm_emptyset_in_v` (`NBG-068`, kind: `Derived`)
- **Statement (Unicode):** `(∅ ∈ V)`
- **Statement (ASCII):** `(EmptySet in V)`
- **Proof Term:** `thm_every_set_in_v(∅, pst_empty_set)`
- **Axioms Used:** `pst_empty_set, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-069 `thm_omega_in_v` (Derived)

- **Identifier:** `thm_omega_in_v` (`NBG-069`, kind: `Derived`)
- **Statement (Unicode):** `(ω ∈ V)`
- **Statement (ASCII):** `(omega in V)`
- **Proof Term:** `thm_every_set_in_v(ω, axm_omega_set)`
- **Axioms Used:** `axm_omega_set, axm_extensionality`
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
- **Proof Term:** `(λ(a:Class). (λ(hSetA:set(a)). (snd(def_singleton(a, a)) ⟨hSetA, refl(a)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-072 `thm_upair_left_in` (Derived)

- **Identifier:** `thm_upair_left_in` (`NBG-072`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (set(a) → (a ∈ {a, b}))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (set(a) -> (a in {a, b}))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(hSetA:set(a)). (snd((def_upair(a, b) a)) ⟨hSetA, (λ(C:Prop). (λ(fa:((a = a) → C)). (λ(fb:((a = b) → C)). (fa refl(a)))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-073 `thm_upair_right_in` (Derived)

- **Identifier:** `thm_upair_right_in` (`NBG-073`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (set(b) → (b ∈ {a, b}))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (set(b) -> (b in {a, b}))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd((def_upair(a, b) b)) ⟨hSetB, (λ(C:Prop). (λ(fa:((b = a) → C)). (λ(fb:((b = b) → C)). (fb refl(b)))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-074 `thm_inter_subset_left` (Derived)

- **Identifier:** `thm_inter_subset_left` (`NBG-074`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) ⊆ A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) c= A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass((A ∩ B), A)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). fst((fst((def_binary_inter(A, B) z)) hz)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-075 `thm_inter_subset_right` (Derived)

- **Identifier:** `thm_inter_subset_right` (`NBG-075`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) ⊆ B)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) c= B)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass((A ∩ B), B)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). snd((fst((def_binary_inter(A, B) z)) hz)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-076 `thm_union_subset_left` (Derived)

- **Identifier:** `thm_union_subset_left` (`NBG-076`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (A ⊆ (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (A c= (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass(A, (A ∪ B))) (λ(z:Class). (λ(hz:(z ∈ A)). (snd((def_binary_union(A, B) z)) (λ(C:Prop). (λ(fa:((z ∈ A) → C)). (λ(fb:((z ∈ B) → C)). (fa hz))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-077 `thm_union_subset_right` (Derived)

- **Identifier:** `thm_union_subset_right` (`NBG-077`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (B ⊆ (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (B c= (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass(B, (A ∪ B))) (λ(z:Class). (λ(hz:(z ∈ B)). (snd((def_binary_union(A, B) z)) (λ(C:Prop). (λ(fa:((z ∈ A) → C)). (λ(fb:((z ∈ B) → C)). (fb hz))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-078 `thm_inter_idem_subset` (Derived)

- **Identifier:** `thm_inter_idem_subset` (`NBG-078`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ A) ⊆ A)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* A) c= A)`
- **Proof Term:** `(λ(A:Class). thm_inter_subset_left(A, A))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-079 `thm_union_idem_subset` (Derived)

- **Identifier:** `thm_union_idem_subset` (`NBG-079`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (A ⊆ (A ∪ A))`
- **Statement (ASCII):** `Pi(A:Class), (A c= (A u+ A))`
- **Proof Term:** `(λ(A:Class). thm_union_subset_left(A, A))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-080 `thm_inter_set_left` (Derived)

- **Identifier:** `thm_inter_set_left` (`NBG-080`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (set(A) → set((A ∩ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (set(A) -> set((A n* B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(hSetA:set(A)). (axm_heredity((A ∩ B), A) ⟨thm_inter_subset_left(A, B), hSetA⟩))))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-081 `thm_semi_singleton_sub_char` (Derived)

- **Identifier:** `thm_semi_singleton_sub_char` (`NBG-081`, kind: `Derived`)
- **Statement (Unicode):** `Π(s:Class), Π(A:Class), Π(x:Class), Π(y:Class), (((s ⊆ A) × (Π(u:Class), Π(v:Class), (((u ∈ s) × (v ∈ s)) → (u = v)))) → (((x ∈ s) × (y ∈ s)) → ((x ∈ A) × (x = y))))`
- **Statement (ASCII):** `Pi(s:Class), Pi(A:Class), Pi(x:Class), Pi(y:Class), (((s c= A) * (Pi(u:Class), Pi(v:Class), (((u in s) * (v in s)) -> (u = v)))) -> (((x in s) * (y in s)) -> ((x in A) * (x = y))))`
- **Proof Term:** `(λ(s:Class). (λ(A:Class). (λ(x:Class). (λ(y:Class). (λ(hSSS:((s ⊆ A) × (Π(u:Class), Π(v:Class), (((u ∈ s) × (v ∈ s)) → (u = v))))). (λ(hXY:((x ∈ s) × (y ∈ s))). ⟨(((fst(def_subclass(s, A)) fst(hSSS)) x) fst(hXY)), (((snd(hSSS) x) y) hXY)⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-082 `thm_family_value_eval` (Derived)

- **Identifier:** `thm_family_value_eval` (`NBG-082`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(x:Class), Π(z:Class), ((x ∈ Dom(F)) → ((Π(s:Class), ((DOPair(x, s) ∈ F) → (s ⊆ z))) → (ValOf(F, x) ⊆ z)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(x:Class), Pi(z:Class), ((x in Dom(F)) -> ((Pi(s:Class), ((DOPair(x, s) in F) -> (s c= z))) -> (ValOf(F, x) c= z)))`
- **Proof Term:** `(λ(F:Class). (λ(x:Class). (λ(z:Class). (λ(hx:(x ∈ Dom(F))). (λ(bound:Π(s:Class), ((DOPair(x, s) ∈ F) → (s ⊆ z))). (snd(def_subclass(ValOf(F, x), z)) (λ(u:Class). (λ(hu:(u ∈ ValOf(F, x))). (((let asT:Π(C:Prop), (((∃(s:Class)(((DOPair(x, s) ∈ F) × (u ∈ s)))) → C) → ((((∃(s:Class)((DOPair(x, s) ∈ F))) → 𝟘) → C) → C)) = snd(let m:(set(u) × ((∃(s:Class)(((DOPair(x, s) ∈ F) × (u ∈ s)))) ∨ ((∃(s:Class)((DOPair(x, s) ∈ F))) → 𝟘))) = hu in m) in asT (u ∈ z)) (λ(e:∃(s:Class)(((DOPair(x, s) ∈ F) × (u ∈ s)))). ((e (u ∈ z)) (λ(s:Class). (λ(hs:((DOPair(x, s) ∈ F) × (u ∈ s))). (((fst(def_subclass(s, z)) ((bound s) fst(hs))) u) snd(hs))))))) (λ(absent:((∃(s:Class)((DOPair(x, s) ∈ F))) → 𝟘)). let bottom:Π(P:Prop), P = (absent snd(let d:(set(x) × (∃(s:Class)((DOPair(x, s) ∈ F)))) = hx in d)) in (bottom (u ∈ z))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-083 `thm_sigma_model_proj` (Derived)

- **Identifier:** `thm_sigma_model_proj` (`NBG-083`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(x:Class), Π(y:Class), ((DOPair(x, y) ∈ SigmaModel(F)) → ((x ∈ Dom(F)) × (y ∈ ValOf(F, x))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(x:Class), Pi(y:Class), ((DOPair(x, y) in SigmaModel(F)) -> ((x in Dom(F)) * (y in ValOf(F, x))))`
- **Proof Term:** `(λ(F:Class). (λ(x:Class). (λ(y:Class). (λ(p:(DOPair(x, y) ∈ SigmaModel(F))). p))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-084 `thm_pi_model_elim` (Derived)

- **Identifier:** `thm_pi_model_elim` (`NBG-084`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(x:Class), ((f ∈ PiModel(F)) → ((x ∈ Dom(F)) → (ValOf(f, x) ∈ ValOf(F, x))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(x:Class), ((f in PiModel(F)) -> ((x in Dom(F)) -> (ValOf(f, x) in ValOf(F, x))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(x:Class). (λ(hf:(f ∈ PiModel(F))). (snd(let p:(set(f) × (∀(u∈Dom(F))((ValOf(f, u) ∈ ValOf(F, u))))) = hf in p) x)))))`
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
- **Proof Term:** `(λ(W:Class). (λ(E:Class). (λ(T:Class). (λ(F:Class). (λ(hStrat:((mu_A(W) ⊆ mu_A(E)) × ((mu_A(E) ⊆ mu_A(T)) × (mu_A(T) ⊆ mu_A(F))))). (snd(def_subclass(mu_A(W), mu_A(F))) (λ(z:Class). (λ(hz:(z ∈ mu_A(W))). (((fst(def_subclass(mu_A(T), mu_A(F))) snd(snd(hStrat))) z) (((fst(def_subclass(mu_A(E), mu_A(T))) fst(snd(hStrat))) z) (((fst(def_subclass(mu_A(W), mu_A(E))) fst(hStrat)) z) hz)))))))))))`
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
- **Statement (Unicode):** `Π(a:Class), ∀(z∈{a})((z = a))`
- **Statement (ASCII):** `Pi(a:Class), forall(z in {a})((z = a))`
- **Proof Term:** `(λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst(def_singleton(a, z)) hz)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-091 `thm_singleton_subset_upair_left` (Derived)

- **Identifier:** `thm_singleton_subset_upair_left` (`NBG-091`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ({a} ⊆ {a, b})`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ({a} c= {a, b})`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (snd(def_subclass({a}, {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd((def_upair(a, b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {a}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fa (thm_singleton_elem_eq(a, z) hz)))))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-092 `thm_singleton_subset_upair_right` (Derived)

- **Identifier:** `thm_singleton_subset_upair_right` (`NBG-092`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ({b} ⊆ {a, b})`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ({b} c= {a, b})`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (snd(def_subclass({b}, {a, b})) (λ(z:Class). (λ(hz:(z ∈ {b})). (snd((def_upair(a, b) z)) ⟨(λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k {b}) hz))), (λ(C:Prop). (λ(fa:((z = a) → C)). (λ(fb:((z = b) → C)). (fb (thm_singleton_elem_eq(b, z) hz)))))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-093 `thm_inter_subset_union` (Derived)

- **Identifier:** `thm_inter_subset_union` (`NBG-093`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) ⊆ (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) c= (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass((A ∩ B), (A ∪ B))) (((thm_subset_trans((A ∩ B), A) (A ∪ B)) (fst(def_subclass((A ∩ B), A)) thm_inter_subset_left(A, B))) (fst(def_subclass(A, (A ∪ B))) thm_union_subset_left(A, B))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-094 `thm_inter_set_right` (Derived)

- **Identifier:** `thm_inter_set_right` (`NBG-094`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (set(B) → set((A ∩ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (set(B) -> set((A n* B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(hSetB:set(B)). (axm_heredity((A ∩ B), B) ⟨thm_inter_subset_right(A, B), hSetB⟩))))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-095 `thm_emptyset_subset_all` (Derived)

- **Identifier:** `thm_emptyset_subset_all` (`NBG-095`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), (∅ ⊆ X)`
- **Statement (ASCII):** `Pi(X:Class), (EmptySet c= X)`
- **Proof Term:** `(λ(X:Class). (snd(def_subclass(∅, X)) thm_emptyset_is_subclass(X)))`
- **Axioms Used:** `pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-096 `thm_subset_antisym` (Derived)

- **Identifier:** `thm_subset_antisym` (`NBG-096`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), (((X ⊆ Y) × (Y ⊆ X)) → (X = Y))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), (((X c= Y) * (Y c= X)) -> (X = Y))`
- **Proof Term:** `(λ(X:Class). (λ(Y:Class). (λ(hSubPair:((X ⊆ Y) × (Y ⊆ X))). (axm_extensionality(X, Y) (λ(z:Class). ⟨((fst(def_subclass(X, Y)) fst(hSubPair)) z), ((fst(def_subclass(Y, X)) snd(hSubPair)) z)⟩)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-097 `thm_every_set_subset_v` (Derived)

- **Identifier:** `thm_every_set_subset_v` (`NBG-097`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((∀(z∈A)(set(z))) → (A ⊆ V))`
- **Statement (ASCII):** `Pi(A:Class), ((forall(z in A)(set(z))) -> (A c= V))`
- **Proof Term:** `(λ(A:Class). (λ(hElemSet:∀(z∈A)(set(z))). (snd(def_subclass(A, V)) (λ(z:Class). (λ(hz:(z ∈ A)). thm_every_set_in_v(z, ((hElemSet z) hz)))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-098 `thm_singleton_in_v_if_set` (Derived)

- **Identifier:** `thm_singleton_in_v_if_set` (`NBG-098`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set({a}) → ({a} ∈ V))`
- **Statement (ASCII):** `Pi(a:Class), (set({a}) -> ({a} in V))`
- **Proof Term:** `(λ(a:Class). (λ(hSetSing:set({a})). thm_every_set_in_v({a}, hSetSing)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-099 `thm_power_omega_in_v` (Derived)

- **Identifier:** `thm_power_omega_in_v` (`NBG-099`, kind: `Derived`)
- **Statement (Unicode):** `(𝒫(ω) ∈ V)`
- **Statement (ASCII):** `(Power(omega) in V)`
- **Proof Term:** `thm_every_set_in_v(𝒫(ω), thm_power_omega_is_set)`
- **Axioms Used:** `axm_extensionality, axm_exponent, axm_omega_set`
- **Definitions Used:** `(none)`

### NBG-100 `thm_inter_subset_both` (Derived)

- **Identifier:** `thm_inter_subset_both` (`NBG-100`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (((A ∩ B) ⊆ A) × ((A ∩ B) ⊆ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (((A n* B) c= A) * ((A n* B) c= B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). ⟨thm_inter_subset_left(A, B), thm_inter_subset_right(A, B)⟩))`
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

### NBG-347 `thm_image_of_singleton` (Derived)

- **Identifier:** `thm_image_of_singleton` (`NBG-347`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(x:Class), (set(x) → (Image(F, {x}) = {ValOf(F, x)}))`
- **Statement (ASCII):** `Pi(F:Class), Pi(x:Class), (set(x) -> (Image(F, {x}) = {ValOf(F, x)}))`
- **Proof Term:** `(λ(F:Class). (λ(x:Class). (λ(hx:set(x)). (axm_extensionality(Image(F, {x}), {ValOf(F, x)}) (λ(y:Class). ⟨(λ(hy:(y ∈ Image(F, {x}))). let equal:(y = ValOf(F, x)) = ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(F, x)) y) ((snd(let p%:(set(y) × (∃(i∈{x})((ValOf(F, i) = y)))) = hy in p%) (ValOf(F, x) = y)) (λ(i:Class). (λ(hi:((i ∈ {x}) × (ValOf(F, i) = y))). transport(Class, (λ(k:Class). (ValOf(F, k) = y)), i, x, (thm_singleton_elem_eq(x, i) fst(hi)), snd(hi)))))) in ⟨transport(Class, (λ(z:Class). set(z)), y, ValOf(F, x), equal, fst(let p%:(set(y) × (∃(i∈{x})((ValOf(F, i) = y)))) = hy in p%)), equal⟩), (λ(hy:(y ∈ {ValOf(F, x)})). ⟨(λ(C:Prop). (λ(k:Π(A:Class), ((y ∈ A) → C)). ((k {ValOf(F, x)}) hy))), (λ(C:Prop). (λ(k:Π(i:Class), (((i ∈ {x}) × (ValOf(F, i) = y)) → C)). ((k x) ⟨thm_singleton_self_in(x, hx), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) ValOf(F, x)) (thm_singleton_elem_eq(ValOf(F, x), y) hy))⟩)))⟩)⟩)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-348 `thm_union_singleton` (Derived)

- **Identifier:** `thm_union_singleton` (`NBG-348`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (set(A) → (⋃({A}) = A))`
- **Statement (ASCII):** `Pi(A:Class), (set(A) -> (Union({A}) = A))`
- **Proof Term:** `(λ(A:Class). (λ(ha:set(A)). (axm_extensionality(⋃({A}), A) (λ(y:Class). ⟨(λ(hy:(y ∈ ⋃({A}))). ((let p%:∃(i∈{A})((y ∈ i)) = hy in p% (y ∈ A)) (λ(i:Class). (λ(hi:((i ∈ {A}) × (y ∈ i))). transport(Class, (λ(k:Class). (y ∈ k)), i, A, (thm_singleton_elem_eq(A, i) fst(hi)), snd(hi)))))), (λ(hy:(y ∈ A)). (λ(C:Prop). (λ(k:Π(i:Class), (((i ∈ {A}) × (y ∈ i)) → C)). ((k A) ⟨thm_singleton_self_in(A, ha), hy⟩))))⟩))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-104 `thm_family_value_vs_image` (Derived)

- **Identifier:** `thm_family_value_vs_image` (`NBG-104`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(x:Class), (set(x) → (set(ValOf(F, x)) → (ValOf(F, x) = ⋃(Image(F, {x})))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(x:Class), (set(x) -> (set(ValOf(F, x)) -> (ValOf(F, x) = Union(Image(F, {x})))))`
- **Proof Term:** `(λ(F:Class). (λ(x:Class). (λ(hx:set(x)). (λ(hv:set(ValOf(F, x))). transport(Class, (λ(k:Class). (ValOf(F, x) = ⋃(k))), {ValOf(F, x)}, Image(F, {x}), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) Image(F, {x})) {ValOf(F, x)}) (thm_image_of_singleton(F, x) hx)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ⋃({ValOf(F, x)})) ValOf(F, x)) thm_union_singleton(ValOf(F, x), hv)))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-105 `thm_indexed_union_closed_elim` (Derived)

- **Identifier:** `thm_indexed_union_closed_elim` (`NBG-105`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (IndexedUnionClosed(U) → Π(D:Class), Π(F:Class), (((D ∈ U) × (ClassFunction(F) × ((D ⊆ Dom(F)) × (Image(F, D) ⊆ U)))) → (⋃(Image(F, D)) ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), (IndexedUnionClosed(U) -> Pi(D:Class), Pi(F:Class), (((D in U) * (ClassFunction(F) * ((D c= Dom(F)) * (Image(F, D) c= U)))) -> (Union(Image(F, D)) in U)))`
- **Proof Term:** `(λ(U:Class). (λ(closed:IndexedUnionClosed(U)). let p:Π(D:Class), Π(F:Class), (((D ∈ U) × (ClassFunction(F) × ((D ⊆ Dom(F)) × (Image(F, D) ⊆ U)))) → (⋃(Image(F, D)) ∈ U)) = closed in p))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-107 `thm_inter_assoc` (Derived)

- **Identifier:** `thm_inter_assoc` (`NBG-107`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (((A ∩ B) ∩ C) = (A ∩ (B ∩ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (((A n* B) n* C) = (A n* (B n* C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality(((A ∩ B) ∩ C), (A ∩ (B ∩ C))) (λ(z:Class). ⟨(λ(h:(z ∈ ((A ∩ B) ∩ C))). (snd((def_binary_inter(A, (B ∩ C)) z)) ⟨fst((fst((def_binary_inter(A, B) z)) fst((fst((def_binary_inter((A ∩ B), C) z)) h)))), (snd((def_binary_inter(B, C) z)) ⟨snd((fst((def_binary_inter(A, B) z)) fst((fst((def_binary_inter((A ∩ B), C) z)) h)))), snd((fst((def_binary_inter((A ∩ B), C) z)) h))⟩)⟩)), (λ(h:(z ∈ (A ∩ (B ∩ C)))). (snd((def_binary_inter((A ∩ B), C) z)) ⟨(snd((def_binary_inter(A, B) z)) ⟨fst((fst((def_binary_inter(A, (B ∩ C)) z)) h)), fst((fst((def_binary_inter(B, C) z)) snd((fst((def_binary_inter(A, (B ∩ C)) z)) h))))⟩), snd((fst((def_binary_inter(B, C) z)) snd((fst((def_binary_inter(A, (B ∩ C)) z)) h))))⟩))⟩)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-108 `thm_union_distrib_inter` (Derived)

- **Identifier:** `thm_union_distrib_inter` (`NBG-108`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ∪ (B ∩ C)) = ((A ∪ B) ∩ (A ∪ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A u+ (B n* C)) = ((A u+ B) n* (A u+ C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality((A ∪ (B ∩ C)), ((A ∪ B) ∩ (A ∪ C))) (λ(z:Class). ⟨(λ(h:(z ∈ (A ∪ (B ∩ C)))). (((let asT:Π(C1:Prop), (((z ∈ A) → C1) → (((z ∈ (B ∩ C)) → C1) → C1)) = (fst((def_binary_union(A, (B ∩ C)) z)) h) in asT (z ∈ ((A ∪ B) ∩ (A ∪ C)))) (λ(hx:(z ∈ A)). (snd((def_binary_inter((A ∪ B), (A ∪ C)) z)) ⟨(snd((def_binary_union(A, B) z)) (λ(R:Prop). (λ(left:((z ∈ A) → R)). (λ(right:((z ∈ B) → R)). (left hx))))), (snd((def_binary_union(A, C) z)) (λ(R:Prop). (λ(left:((z ∈ A) → R)). (λ(right:((z ∈ C) → R)). (left hx)))))⟩))) (λ(hy:(z ∈ (B ∩ C))). (snd((def_binary_inter((A ∪ B), (A ∪ C)) z)) ⟨(snd((def_binary_union(A, B) z)) (λ(R:Prop). (λ(left:((z ∈ A) → R)). (λ(right:((z ∈ B) → R)). (right fst((fst((def_binary_inter(B, C) z)) hy))))))), (snd((def_binary_union(A, C) z)) (λ(R:Prop). (λ(left:((z ∈ A) → R)). (λ(right:((z ∈ C) → R)). (right snd((fst((def_binary_inter(B, C) z)) hy)))))))⟩)))), (λ(h:(z ∈ ((A ∪ B) ∩ (A ∪ C)))). (((let asT:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C)) = (fst((def_binary_union(A, B) z)) fst((fst((def_binary_inter((A ∪ B), (A ∪ C)) z)) h))) in asT (z ∈ (A ∪ (B ∩ C)))) (λ(hx:(z ∈ A)). (snd((def_binary_union(A, (B ∩ C)) z)) (λ(R:Prop). (λ(left:((z ∈ A) → R)). (λ(right:((z ∈ (B ∩ C)) → R)). (left hx))))))) (λ(hy:(z ∈ B)). let hb:(z ∈ B) = hy in (((let asT:Π(C1:Prop), (((z ∈ A) → C1) → (((z ∈ C) → C1) → C1)) = (fst((def_binary_union(A, C) z)) snd((fst((def_binary_inter((A ∪ B), (A ∪ C)) z)) h))) in asT (z ∈ (A ∪ (B ∩ C)))) (λ(hx:(z ∈ A)). (snd((def_binary_union(A, (B ∩ C)) z)) (λ(R:Prop). (λ(left:((z ∈ A) → R)). (λ(right:((z ∈ (B ∩ C)) → R)). (left hx))))))) (λ(hy:(z ∈ C)). (snd((def_binary_union(A, (B ∩ C)) z)) (λ(R:Prop). (λ(left:((z ∈ A) → R)). (λ(right:((z ∈ (B ∩ C)) → R)). (right (snd((def_binary_inter(B, C) z)) ⟨hb, hy⟩)))))))))))⟩)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-109 `thm_dunaev_pair_fst_snd_eq` (Derived)

- **Identifier:** `thm_dunaev_pair_fst_snd_eq` (`NBG-109`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), ((DOPair(a, b) = DOPair(c, d)) → ((a = c) × (b = d)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), ((DOPair(a, b) = DOPair(c, d)) -> ((a = c) * (b = d)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). ((thm_dunaev_pair_injectivity(a, b) c) d)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-110 `thm_cantor_no_surjection_power` (Derived)

- **Identifier:** `thm_cantor_no_surjection_power` (`NBG-110`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(F:Class), Π(D:Class), ((Π(x:Class), ((x ∈ D) ↔ ((x ∈ A) × ((x ∈ ValOf(F, x)) → 𝟘)))) → ((∃(a∈A)(Π(z:Class), ((z ∈ D) ↔ (z ∈ ValOf(F, a))))) → 𝟘))`
- **Statement (ASCII):** `Pi(A:Class), Pi(F:Class), Pi(D:Class), ((Pi(x:Class), ((x in D) <-> ((x in A) * ((x in ValOf(F, x)) -> Void)))) -> ((exists(a in A)(Pi(z:Class), ((z in D) <-> (z in ValOf(F, a))))) -> Void))`
- **Proof Term:** `(λ(A:Class). (λ(F:Class). (λ(D:Class). (λ(hDiag:Π(x:Class), ((x ∈ D) ↔ ((x ∈ A) × ((x ∈ ValOf(F, x)) → 𝟘)))). (λ(hSurj:∃(a∈A)(Π(z:Class), ((z ∈ D) ↔ (z ∈ ValOf(F, a))))). ((hSurj 𝟘) (λ(a:Class). (λ(hA:((a ∈ A) × (Π(z:Class), ((z ∈ D) ↔ (z ∈ ValOf(F, a)))))). ((λ(hInD:(a ∈ D)). (snd((fst((hDiag a)) hInD)) (fst((snd(hA) a)) hInD))) (snd((hDiag a)) ⟨fst(hA), (λ(hInFa:(a ∈ ValOf(F, a))). ((λ(hInD:(a ∈ D)). (snd((fst((hDiag a)) hInD)) (fst((snd(hA) a)) hInD))) (snd((snd(hA) a)) hInFa)))⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-111 `thm_ord_succ_trans` (Derived)

- **Identifier:** `thm_ord_succ_trans` (`NBG-111`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(x:Class), (((∀(u∈a)((u ⊆ a))) × ((x ⊆ a) → (x ⊆ SuccOrd(a)))) → ((x ∈ a) → (x ⊆ SuccOrd(a))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(x:Class), (((forall(u in a)((u c= a))) * ((x c= a) -> (x c= SuccOrd(a)))) -> ((x in a) -> (x c= SuccOrd(a))))`
- **Proof Term:** `(λ(a:Class). (λ(x:Class). (λ(hTransSucc:((∀(u∈a)((u ⊆ a))) × ((x ⊆ a) → (x ⊆ SuccOrd(a))))). (λ(hxInA:(x ∈ a)). (snd(hTransSucc) ((fst(hTransSucc) x) hxInA))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-112 `thm_knaster_tarski_post_fixed` (Derived)

- **Identifier:** `thm_knaster_tarski_post_fixed` (`NBG-112`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(X:Class), ((Π(B:Class), Π(C:Class), ((B ⊆ C) → (ValOf(F, B) ⊆ ValOf(F, C)))) → (((A ⊆ X) × (ValOf(F, X) ⊆ X)) → (ValOf(F, A) ⊆ X)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(X:Class), ((Pi(B:Class), Pi(C:Class), ((B c= C) -> (ValOf(F, B) c= ValOf(F, C)))) -> (((A c= X) * (ValOf(F, X) c= X)) -> (ValOf(F, A) c= X)))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(X:Class). (λ(hMono:Π(B:Class), Π(C:Class), ((B ⊆ C) → (ValOf(F, B) ⊆ ValOf(F, C)))). (λ(hPost:((A ⊆ X) × (ValOf(F, X) ⊆ X))). (snd(def_subclass(ValOf(F, A), X)) (λ(z:Class). (λ(hz:(z ∈ ValOf(F, A))). (((fst(def_subclass(ValOf(F, X), X)) snd(hPost)) z) (((fst(def_subclass(ValOf(F, A), ValOf(F, X))) (((hMono A) X) fst(hPost))) z) hz))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-113 `thm_dunaev_rel_comp_assoc_proj` (Derived)

- **Identifier:** `thm_dunaev_rel_comp_assoc_proj` (`NBG-113`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(S:Class), Π(T:Class), Π(x:Class), Π(w:Class), ((∃(v:Class)(((∃(u:Class)(((DOPair(x, u) ∈ R) × (DOPair(u, v) ∈ S)))) × (DOPair(v, w) ∈ T)))) → ∃(u:Class)(((DOPair(x, u) ∈ R) × (∃(v:Class)(((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T)))))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(S:Class), Pi(T:Class), Pi(x:Class), Pi(w:Class), ((exists(v:Class)(((exists(u:Class)(((DOPair(x, u) in R) * (DOPair(u, v) in S)))) * (DOPair(v, w) in T)))) -> exists(u:Class)(((DOPair(x, u) in R) * (exists(v:Class)(((DOPair(u, v) in S) * (DOPair(v, w) in T)))))))`
- **Proof Term:** `(λ(R:Class). (λ(S:Class). (λ(T:Class). (λ(x:Class). (λ(w:Class). (λ(hComp:∃(v:Class)(((∃(u:Class)(((DOPair(x, u) ∈ R) × (DOPair(u, v) ∈ S)))) × (DOPair(v, w) ∈ T)))). ((hComp ∃(u:Class)(((DOPair(x, u) ∈ R) × (∃(v:Class)(((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T))))))) (λ(v:Class). (λ(hv:((∃(u:Class)(((DOPair(x, u) ∈ R) × (DOPair(u, v) ∈ S)))) × (DOPair(v, w) ∈ T))). ((fst(hv) ∃(u:Class)(((DOPair(x, u) ∈ R) × (∃(v:Class)(((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T))))))) (λ(u:Class). (λ(hu:((DOPair(x, u) ∈ R) × (DOPair(u, v) ∈ S))). (λ(C:Prop). (λ(k:Π(u:Class), (((DOPair(x, u) ∈ R) × (∃(v:Class)(((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T))))) → C)). ((k u) ⟨fst(hu), (λ(C:Prop). (λ(k:Π(v:Class), (((DOPair(u, v) ∈ S) × (DOPair(v, w) ∈ T)) → C)). ((k v) ⟨snd(hu), snd(hv)⟩)))⟩)))))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-114 `thm_universe_power_pair_closure` (Derived)

- **Identifier:** `thm_universe_power_pair_closure` (`NBG-114`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(A:Class), Π(B:Class), (((∀(X∈U)((𝒫(X) ∈ U))) × (Π(X:Class), Π(Y:Class), (((X ∈ U) × (Y ∈ U)) → (DOPair(X, Y) ∈ U)))) → (((A ∈ U) × (B ∈ U)) → (DOPair(𝒫(A), 𝒫(B)) ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(A:Class), Pi(B:Class), (((forall(X in U)((Power(X) in U))) * (Pi(X:Class), Pi(Y:Class), (((X in U) * (Y in U)) -> (DOPair(X, Y) in U)))) -> (((A in U) * (B in U)) -> (DOPair(Power(A), Power(B)) in U)))`
- **Proof Term:** `(λ(U:Class). (λ(A:Class). (λ(B:Class). (λ(hUniv:((∀(X∈U)((𝒫(X) ∈ U))) × (Π(X:Class), Π(Y:Class), (((X ∈ U) × (Y ∈ U)) → (DOPair(X, Y) ∈ U))))). (λ(hAB:((A ∈ U) × (B ∈ U))). (((snd(hUniv) 𝒫(A)) 𝒫(B)) ⟨((fst(hUniv) A) fst(hAB)), ((fst(hUniv) B) snd(hAB))⟩))))))`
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
- **Proof Term:** `(λ(C1:Class). (λ(C2:Class). (λ(B:Class). (λ(hClub:(((B ⊆ C1) × (B ⊆ C2)) × ((Π(D:Class), ((D ⊆ C1) → (⋃(D) ∈ C1))) × (Π(D:Class), ((D ⊆ C2) → (⋃(D) ∈ C2)))))). (snd((def_binary_inter(C1, C2) ⋃(B))) ⟨((fst(snd(hClub)) B) fst(fst(hClub))), ((snd(snd(hClub)) B) snd(fst(hClub)))⟩)))))`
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
- **Proof Term:** `(λ(L:Class). ⟨thm_union_subset_left(L, ∅), thm_emptyset_is_subclass(L)⟩)`
- **Axioms Used:** `pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-125 `thm_subclass_transfer_pair_member` (Derived)

- **Identifier:** `thm_subclass_transfer_pair_member` (`NBG-125`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(B:Class), Π(x:Class), Π(y:Class), (((F ⊆ B) × ((x ∈ B) × (DOPair(x, y) ∈ F))) → ((x ∈ B) × (DOPair(x, y) ∈ B)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(B:Class), Pi(x:Class), Pi(y:Class), (((F c= B) * ((x in B) * (DOPair(x, y) in F))) -> ((x in B) * (DOPair(x, y) in B)))`
- **Proof Term:** `(λ(F:Class). (λ(B:Class). (λ(x:Class). (λ(y:Class). (λ(hFam:((F ⊆ B) × ((x ∈ B) × (DOPair(x, y) ∈ F)))). ⟨fst(snd(hFam)), (((fst(def_subclass(F, B)) fst(hFam)) DOPair(x, y)) snd(snd(hFam)))⟩)))))`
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
- **Statement (Unicode):** `Π(Pos:Class), Π(Pt:Class), Π(Vpot:Class), Π(u:Class), (((∀(f∈Pos)((ValOf(Pt, f) ∈ Pos))) × ((∀(f∈Pos)((ValOf(Vpot, f) ∈ Pos))) × (u ∈ Pos))) → (ValOf(Pt, ValOf(Vpot, u)) ∈ Pos))`
- **Statement (ASCII):** `Pi(Pos:Class), Pi(Pt:Class), Pi(Vpot:Class), Pi(u:Class), (((forall(f in Pos)((ValOf(Pt, f) in Pos))) * ((forall(f in Pos)((ValOf(Vpot, f) in Pos))) * (u in Pos))) -> (ValOf(Pt, ValOf(Vpot, u)) in Pos))`
- **Proof Term:** `(λ(Pos:Class). (λ(Pt:Class). (λ(Vpot:Class). (λ(u:Class). (λ(hFK:((∀(f∈Pos)((ValOf(Pt, f) ∈ Pos))) × ((∀(f∈Pos)((ValOf(Vpot, f) ∈ Pos))) × (u ∈ Pos)))). ((fst(hFK) ValOf(Vpot, u)) ((fst(snd(hFK)) u) snd(snd(hFK)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-150 `thm_reflexive_pair_on_members` (Derived)

- **Identifier:** `thm_reflexive_pair_on_members` (`NBG-150`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(A:Class), (((Π(x:Class), Π(y:Class), (((x ∈ A) × (DOPair(x, y) ∈ R)) → (y ∈ A))) × (Π(x:Class), (DOPair(x, x) ∈ R))) → ∀(x∈A)(((x ∈ A) × (DOPair(x, x) ∈ R))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(A:Class), (((Pi(x:Class), Pi(y:Class), (((x in A) * (DOPair(x, y) in R)) -> (y in A))) * (Pi(x:Class), (DOPair(x, x) in R))) -> forall(x in A)(((x in A) * (DOPair(x, x) in R))))`
- **Proof Term:** `(λ(R:Class). (λ(A:Class). (λ(hSatRefl:((Π(x:Class), Π(y:Class), (((x ∈ A) × (DOPair(x, y) ∈ R)) → (y ∈ A))) × (Π(x:Class), (DOPair(x, x) ∈ R)))). (λ(x:Class). (λ(hxA:(x ∈ A)). ⟨(((fst(hSatRefl) x) x) ⟨hxA, (snd(hSatRefl) x)⟩), (snd(hSatRefl) x)⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-221 `thm_limit_ordinal_successor_closure_proj` (Derived)

- **Identifier:** `thm_limit_ordinal_successor_closure_proj` (`NBG-221`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (LimitOrd(A) → ∀(b∈A)((SuccOrd(b) ∈ A)))`
- **Statement (ASCII):** `Pi(A:Class), (LimitOrd(A) -> forall(b in A)((SuccOrd(b) in A)))`
- **Proof Term:** `(λ(A:Class). (λ(limit:LimitOrd(A)). snd(let h:(Ord(A) × (∀(b∈A)((SuccOrd(b) ∈ A)))) = limit in h)))`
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
- **Statement (Unicode):** `Π(F:Class), (((Σ(x:Class), Σ(y:Class), (DOPair(x, y) ∈ SigmaModel(F))) → Σ(x:Class), Σ(y:Class), ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))) × ((Σ(x:Class), Σ(y:Class), ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))) → Σ(x:Class), Σ(y:Class), (DOPair(x, y) ∈ SigmaModel(F))))`
- **Statement (ASCII):** `Pi(F:Class), (((Sigma(x:Class), Sigma(y:Class), (DOPair(x, y) in SigmaModel(F))) -> Sigma(x:Class), Sigma(y:Class), ((x in Dom(F)) * (y in ValOf(F, x)))) * ((Sigma(x:Class), Sigma(y:Class), ((x in Dom(F)) * (y in ValOf(F, x)))) -> Sigma(x:Class), Sigma(y:Class), (DOPair(x, y) in SigmaModel(F))))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(w:Σ(x:Class), Σ(y:Class), (DOPair(x, y) ∈ SigmaModel(F))). ⟨fst(w), ⟨fst(snd(w)), snd(snd(w))⟩⟩), (λ(w:Σ(x:Class), Σ(y:Class), ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))). ⟨fst(w), ⟨fst(snd(w)), snd(snd(w))⟩⟩)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-232 `thm_pi_family_model_dependent_product_bridge` (Derived)

- **Identifier:** `thm_pi_family_model_dependent_product_bridge` (`NBG-232`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(x:Class), (((f ∈ PiModel(F)) × (x ∈ Dom(F))) → ∃(y:Class)(((y = ValOf(f, x)) × (y ∈ ValOf(F, x)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(x:Class), (((f in PiModel(F)) * (x in Dom(F))) -> exists(y:Class)(((y = ValOf(f, x)) * (y in ValOf(F, x)))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(x:Class). (λ(h:((f ∈ PiModel(F)) × (x ∈ Dom(F)))). let sec:∀(u∈Dom(F))((ValOf(f, u) ∈ ValOf(F, u))) = let member:(set(f) × (∀(u∈Dom(F))((ValOf(f, u) ∈ ValOf(F, u))))) = fst(h) in snd(member) in (λ(C:Prop). (λ(k:Π(y:Class), (((y = ValOf(f, x)) × (y ∈ ValOf(F, x))) → C)). ((k ValOf(f, x)) ⟨refl(ValOf(f, x)), ((sec x) snd(h))⟩)))))))`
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
- **Proof Term:** `(λ(K:Class). (λ(A:Class). (λ(B:Class). (λ(hAB:((A ∈ K) × (B ∈ K))). (λ(z:Class). (λ(hzInterK:(z ∈ ⋂(K))). let hAll:∀(y∈K)((z ∈ y)) = let guarded:(set(z) × (∀(y∈K)((z ∈ y)))) = hzInterK in snd(guarded) in ⟨((hAll A) fst(hAB)), ((hAll B) snd(hAB))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-235 `thm_reduced_var_subst_diagonal_eval` (Derived)

- **Identifier:** `thm_reduced_var_subst_diagonal_eval` (`NBG-235`, kind: `Derived`)
- **Statement (Unicode):** `Π(t:Class), Π(x:Class), ∀(u∈t)((u ∈ (SubstVar(t, x) x)))`
- **Statement (ASCII):** `Pi(t:Class), Pi(x:Class), forall(u in t)((u in (SubstVar(t, x) x)))`
- **Proof Term:** `(λ(t:Class). (λ(x:Class). (λ(u:Class). (λ(huT:(u ∈ t)). (λ(C:Prop). (λ(inL:(((x = x) × (u ∈ t)) → C)). (λ(_:((((x = x) → 𝟘) × (u ∈ x)) → C)). (inL ⟨refl(x), huT⟩))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-236 `thm_reduced_var_subst_idempotent_self` (Derived)

- **Identifier:** `thm_reduced_var_subst_idempotent_self` (`NBG-236`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(v:Class), Π(u:Class), ((((v = x) ∨ ((v = x) → 𝟘)) × (u ∈ v)) → (u ∈ (SubstVar(x, x) v)))`
- **Statement (ASCII):** `Pi(x:Class), Pi(v:Class), Pi(u:Class), ((((v = x) \/ ((v = x) -> Void)) * (u in v)) -> (u in (SubstVar(x, x) v)))`
- **Proof Term:** `(λ(x:Class). (λ(v:Class). (λ(u:Class). (λ(h:(((v = x) ∨ ((v = x) → 𝟘)) × (u ∈ v))). (((let asT:Π(C:Prop), (((v = x) → C) → ((((v = x) → 𝟘) → C) → C)) = fst(h) in asT (u ∈ (SubstVar(x, x) v))) (λ(hEq:(v = x)). (λ(C:Prop). (λ(inL:(((v = x) × (u ∈ x)) → C)). (λ(_:((((v = x) → 𝟘) × (u ∈ v)) → C)). (inL ⟨hEq, ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(w:Class). (u ∈ w))) v) x) hEq) snd(h))⟩)))))) (λ(hNeq:((v = x) → 𝟘)). (λ(C:Prop). (λ(_:(((v = x) × (u ∈ x)) → C)). (λ(inR:((((v = x) → 𝟘) × (u ∈ v)) → C)). (inR ⟨hNeq, snd(h)⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-237 `thm_intensionality_via_singleton_witness` (Derived)

- **Identifier:** `thm_intensionality_via_singleton_witness` (`NBG-237`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), (((x ∈ {x}) × ((∀(z∈{x})((z ∈ {y}))) × (∀(z∈{y})((z = y))))) → (x = y))`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), (((x in {x}) * ((forall(z in {x})((z in {y}))) * (forall(z in {y})((z = y))))) -> (x = y))`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). (λ(h:((x ∈ {x}) × ((∀(z∈{x})((z ∈ {y}))) × (∀(z∈{y})((z = y)))))). ((snd(snd(h)) x) ((fst(snd(h)) x) fst(h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-238 `thm_irreflexivity_from_well_founded_step` (Derived)

- **Identifier:** `thm_irreflexivity_from_well_founded_step` (`NBG-238`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), (((∀(y∈x)(((y ∈ y) → 𝟘))) × (x ∈ x)) → 𝟘)`
- **Statement (ASCII):** `Pi(x:Class), (((forall(y in x)(((y in y) -> Void))) * (x in x)) -> Void)`
- **Proof Term:** `(λ(x:Class). (λ(h:((∀(y∈x)(((y ∈ y) → 𝟘))) × (x ∈ x))). (((fst(h) x) snd(h)) snd(h))))`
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
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → (Class → Prop))), Π(p3:(Class → (Class → Prop))), ((∃(a:Class)(∃(b:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b)))))) → ∃(b:Class)(∃(a:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b))))))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> (Class -> Prop))), Pi(p3:(Class -> (Class -> Prop))), ((exists(a:Class)(exists(b:Class)(((p1 a) * (((p2 b) a) * ((p3 a) b)))))) -> exists(b:Class)(exists(a:Class)(((p1 a) * (((p2 b) a) * ((p3 a) b))))))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → (Class → Prop))). (λ(p3:(Class → (Class → Prop))). (λ(h:∃(a:Class)(∃(b:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b)))))). ((h ∃(b:Class)(∃(a:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b)))))) (λ(a:Class). (λ(ha:∃(b:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b))))). ((ha ∃(b:Class)(∃(a:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b)))))) (λ(b:Class). (λ(hb:((p1 a) × (((p2 b) a) × ((p3 a) b)))). (λ(C:Prop). (λ(k:Π(b:Class), ((∃(a:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b))))) → C)). ((k b) (λ(C:Prop). (λ(k:Π(a:Class), (((p1 a) × (((p2 b) a) × ((p3 a) b))) → C)). ((k a) hb))))))))))))))))`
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
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:(Class → Prop)), ((p1 × (p1 → ∃(s:Class)((p2 s)))) → ∃(s:Class)((p2 s)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:(Class -> Prop)), ((p1 * (p1 -> exists(s:Class)((p2 s)))) -> exists(s:Class)((p2 s)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:(Class → Prop)). (λ(h:(p1 × (p1 → ∃(s:Class)((p2 s))))). (snd(h) fst(h)))))`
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
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 ∨ p2) × p3) → ((p1 × p3) ∨ (p2 × p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 \/ p2) * p3) -> ((p1 * p3) \/ (p2 * p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((Π(C:Prop), ((p1 → C) → ((p2 → C) → C))) × p3)). (λ(C:Prop). (λ(fL:((p1 × p3) → C)). (λ(fR:((p2 × p3) → C)). (((fst(h) C) (λ(hxX:p1). (fL ⟨hxX, snd(h)⟩))) (λ(hxY:p2). (fR ⟨hxY, snd(h)⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-248 `thm_and_or_distrib_left` (Derived)

- **Identifier:** `thm_and_or_distrib_left` (`NBG-248`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((p1 × (p2 ∨ p3)) → ((p1 × p2) ∨ (p1 × p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((p1 * (p2 \/ p3)) -> ((p1 * p2) \/ (p1 * p3)))`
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
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(p2:(Class → Prop)), Π(x:Class), Π(A:Class), (((((p1 x) A) × ((p2 x) → 𝟘)) ∨ (((p1 x) A) × (p2 x))) → ((p1 x) A))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(p2:(Class -> Prop)), Pi(x:Class), Pi(A:Class), (((((p1 x) A) * ((p2 x) -> Void)) \/ (((p1 x) A) * (p2 x))) -> ((p1 x) A))`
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
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → (Class → Prop))), Π(x:Class), Π(B:Class), (((((p1 x) × (((p2 x) B) → 𝟘)) ∨ (((p2 x) B) × ((p1 x) → 𝟘))) × ((p1 x) → 𝟘)) → (((p2 x) B) × ((p1 x) → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> (Class -> Prop))), Pi(x:Class), Pi(B:Class), (((((p1 x) * (((p2 x) B) -> Void)) \/ (((p2 x) B) * ((p1 x) -> Void))) * ((p1 x) -> Void)) -> (((p2 x) B) * ((p1 x) -> Void)))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → (Class → Prop))). (λ(x:Class). (λ(B:Class). (λ(h:((Π(C:Prop), ((((p1 x) × (((p2 x) B) → 𝟘)) → C) → (((((p2 x) B) × ((p1 x) → 𝟘)) → C) → C))) × ((p1 x) → 𝟘))). ⟨(((fst(h) ((p2 x) B)) (λ(hL:((p1 x) × (((p2 x) B) → 𝟘))). pst_false_elim(((p2 x) B), (snd(h) fst(hL))))) (λ(hR:(((p2 x) B) × ((p1 x) → 𝟘))). fst(hR))), snd(h)⟩)))))`
- **Axioms Used:** `pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-256 `thm_xor_elim_right` (Derived)

- **Identifier:** `thm_xor_elim_right` (`NBG-256`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(p2:(Class → Prop)), Π(x:Class), Π(A:Class), ((((((p1 x) A) × ((p2 x) → 𝟘)) ∨ ((p2 x) × (((p1 x) A) → 𝟘))) × ((p2 x) → 𝟘)) → (((p1 x) A) × ((p2 x) → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(p2:(Class -> Prop)), Pi(x:Class), Pi(A:Class), ((((((p1 x) A) * ((p2 x) -> Void)) \/ ((p2 x) * (((p1 x) A) -> Void))) * ((p2 x) -> Void)) -> (((p1 x) A) * ((p2 x) -> Void)))`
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
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), Π(p5:Prop), (((p1 → (p2 × p3)) × p1) → ((p2 ∨ p4) × (p5 ∨ p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), Pi(p5:Prop), (((p1 -> (p2 * p3)) * p1) -> ((p2 \/ p4) * (p5 \/ p3)))`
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
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(p2:(Class → (Class → Prop))), Π(p3:(Class → (Class → Prop))), Π(x:Class), Π(A:Class), (((((p1 x) A) → ((p2 x) A)) × (((p3 x) A) → ((p2 x) A))) → ((((p1 x) A) ∨ ((p3 x) A)) → ((p2 x) A)))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(p2:(Class -> (Class -> Prop))), Pi(p3:(Class -> (Class -> Prop))), Pi(x:Class), Pi(A:Class), (((((p1 x) A) -> ((p2 x) A)) * (((p3 x) A) -> ((p2 x) A))) -> ((((p1 x) A) \/ ((p3 x) A)) -> ((p2 x) A)))`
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
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((((p1 ∨ (p2 × p3)) × (p1 → 𝟘)) × (p3 → 𝟘)) → 𝟘)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((((p1 \/ (p2 * p3)) * (p1 -> Void)) * (p3 -> Void)) -> Void)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(((Π(C:Prop), ((p1 → C) → (((p2 × p3) → C) → C))) × (p1 → 𝟘)) × (p3 → 𝟘))). (((fst(fst(h)) 𝟘) snd(fst(h))) (λ(hR:(p2 × p3)). (snd(h) snd(hR))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-281 `thm_disjunctive_syllogism_under_impl` (Derived)

- **Identifier:** `thm_disjunctive_syllogism_under_impl` (`NBG-281`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(p3:(Class → (Class → Prop))), Π(x:Class), Π(B2:Class), ((((p1 x) → ((p2 x) ∨ ((p3 x) B2))) × (((p1 x) × (p2 x)) → 𝟘)) → ((p1 x) → ((p3 x) B2)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(p3:(Class -> (Class -> Prop))), Pi(x:Class), Pi(B2:Class), ((((p1 x) -> ((p2 x) \/ ((p3 x) B2))) * (((p1 x) * (p2 x)) -> Void)) -> ((p1 x) -> ((p3 x) B2)))`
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
- **Statement (Unicode):** `Π(F:Class), ((∅ ∈ PiGraph(F)) ↔ (Dom(F) = ∅))`
- **Statement (ASCII):** `Pi(F:Class), ((EmptySet in PiGraph(F)) <-> (Dom(F) = EmptySet))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(section:(∅ ∈ PiGraph(F))). let total:∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ ∅))) = fst(snd(snd(let _pg:(set(∅) × ((∀(p∈∅)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ ∅)))) × function(∅)))) = section in _pg))) in (axm_extensionality(Dom(F), ∅) (λ(x:Class). ⟨(λ(hx:(x ∈ Dom(F))). ((((total x) hx) (x ∈ ∅)) (λ(y:Class). (λ(entry:(DOPair(x, y) ∈ ∅)). pst_false_elim((x ∈ ∅), pst_empty_no_elements(DOPair(x, y), entry)))))), (λ(hx:(x ∈ ∅)). pst_false_elim((x ∈ Dom(F)), pst_empty_no_elements(x, hx)))⟩))), (λ(empty:(Dom(F) = ∅)). ⟨pst_empty_set, ⟨(λ(p:Class). (λ(hp:(p ∈ ∅)). pst_false_elim(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))), pst_empty_no_elements(p, hp)))), ⟨(λ(x:Class). (λ(hx:(x ∈ Dom(F))). pst_false_elim(∃(y:Class)((DOPair(x, y) ∈ ∅)), pst_empty_no_elements(x, transport(Class, (λ(D:Class). (x ∈ D)), Dom(F), ∅, empty, hx))))), (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h:((DOPair(x, y) ∈ ∅) × (DOPair(x, z) ∈ ∅))). pst_false_elim((y = z), pst_empty_no_elements(DOPair(x, y), fst(h)))))))⟩⟩⟩)⟩)`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-316 `thm_pigraph_set_func` (Derived)

- **Identifier:** `thm_pigraph_set_func` (`NBG-316`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), ∀(f∈PiGraph(F))((set(f) × function(f)))`
- **Statement (ASCII):** `Pi(F:Class), forall(f in PiGraph(F))((set(f) * function(f)))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(h:(f ∈ PiGraph(F))). ⟨fst(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = h in _pg), snd(snd(snd(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = h in _pg)))⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-317 `thm_pigraph_total` (Derived)

- **Identifier:** `thm_pigraph_total` (`NBG-317`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(x:Class), ((f ∈ PiGraph(F)) → ((x ∈ Dom(F)) → ∃(y:Class)((DOPair(x, y) ∈ f))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(x:Class), ((f in PiGraph(F)) -> ((x in Dom(F)) -> exists(y:Class)((DOPair(x, y) in f))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(x:Class). (λ(h:(f ∈ PiGraph(F))). (λ(hx:(x ∈ Dom(F))). ((fst(snd(snd(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = h in _pg))) x) hx))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-318 `thm_pigraph_intro` (Derived)

- **Identifier:** `thm_pigraph_intro` (`NBG-318`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), (set(f) → ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) → ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) → (function(f) → (f ∈ PiGraph(F))))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), (set(f) -> ((forall(p in f)(exists(x:Class)(exists(y:Class)(((p = DOPair(x, y)) * ((x in Dom(F)) * (y in ValOf(F, x)))))))) -> ((forall(x in Dom(F))(exists(y:Class)((DOPair(x, y) in f)))) -> (function(f) -> (f in PiGraph(F))))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(hs:set(f)). (λ(hp:∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))). (λ(ht:∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))). (λ(hf:function(f)). ⟨hs, ⟨hp, ⟨ht, hf⟩⟩⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-358 `thm_value_of_graph_pair` (Derived)

- **Identifier:** `thm_value_of_graph_pair` (`NBG-358`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(u:Class), Π(y:Class), (function(F) → ((DOPair(u, y) ∈ F) → (ValOf(F, u) = y)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(u:Class), Pi(y:Class), (function(F) -> ((DOPair(u, y) in F) -> (ValOf(F, u) = y)))`
- **Proof Term:** `(λ(F:Class). (λ(u:Class). (λ(y:Class). (λ(single:function(F)). (λ(hy:(DOPair(u, y) ∈ F)). (axm_extensionality(ValOf(F, u), y) (λ(z:Class). ⟨(λ(hz:(z ∈ ValOf(F, u))). (((let asT:Π(C:Prop), (((∃(s:Class)(((DOPair(u, s) ∈ F) × (z ∈ s)))) → C) → ((((∃(s:Class)((DOPair(u, s) ∈ F))) → 𝟘) → C) → C)) = snd(let _hz:(set(z) × ((∃(s:Class)(((DOPair(u, s) ∈ F) × (z ∈ s)))) ∨ ((∃(s:Class)((DOPair(u, s) ∈ F))) → 𝟘))) = hz in _hz) in asT (z ∈ y)) (λ(ex1:∃(s:Class)(((DOPair(u, s) ∈ F) × (z ∈ s)))). ((ex1 (z ∈ y)) (λ(s:Class). (λ(hs:((DOPair(u, s) ∈ F) × (z ∈ s))). transport(Class, (λ(w:Class). (z ∈ w)), s, y, ((((let _fn:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ F) × (DOPair(x, z) ∈ F)) → (y = z)) = single in _fn u) s) y) ⟨fst(hs), hy⟩), snd(hs))))))) (λ(nex:((∃(s:Class)((DOPair(u, s) ∈ F))) → 𝟘)). pst_false_elim((z ∈ y), (nex let _e:∃(s:Class)((DOPair(u, s) ∈ F)) = (λ(C:Prop). (λ(k:Π(s:Class), ((DOPair(u, s) ∈ F) → C)). ((k y) hy))) in _e))))), (λ(hzy:(z ∈ y)). ⟨let _s:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k y) hzy))) in _s, (λ(C:Prop). (λ(l:((∃(s:Class)(((DOPair(u, s) ∈ F) × (z ∈ s)))) → C)). (λ(r:(((∃(s:Class)((DOPair(u, s) ∈ F))) → 𝟘) → C)). (l (λ(C2:Prop). (λ(k:Π(s:Class), (((DOPair(u, s) ∈ F) × (z ∈ s)) → C2)). ((k y) ⟨hy, hzy⟩)))))))⟩)⟩)))))))`
- **Axioms Used:** `axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-319 `thm_pigraph_value` (Derived)

- **Identifier:** `thm_pigraph_value` (`NBG-319`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(a:Class), Π(b:Class), ((f ∈ PiGraph(F)) → ((DOPair(a, b) ∈ f) → ((a ∈ Dom(F)) × (b ∈ ValOf(F, a)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(a:Class), Pi(b:Class), ((f in PiGraph(F)) -> ((DOPair(a, b) in f) -> ((a in Dom(F)) * (b in ValOf(F, a)))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(a:Class). (λ(b:Class). (λ(h:(f ∈ PiGraph(F))). (λ(hab:(DOPair(a, b) ∈ f)). ((((fst(snd(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = h in _pg)) DOPair(a, b)) hab) ((a ∈ Dom(F)) × (b ∈ ValOf(F, a)))) (λ(x1:Class). (λ(e1:∃(y:Class)(((DOPair(a, b) = DOPair(x1, y)) × ((x1 ∈ Dom(F)) × (y ∈ ValOf(F, x1)))))). ((e1 ((a ∈ Dom(F)) × (b ∈ ValOf(F, a)))) (λ(y1:Class). (λ(e2:((DOPair(a, b) = DOPair(x1, y1)) × ((x1 ∈ Dom(F)) × (y1 ∈ ValOf(F, x1))))). ⟨transport(Class, (λ(w:Class). (w ∈ Dom(F))), x1, a, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) a) x1) fst((((thm_dunaev_pair_injectivity(a, b) x1) y1) fst(e2)))), fst(snd(e2))), transport(Class, (λ(w:Class). (b ∈ ValOf(F, w))), x1, a, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) a) x1) fst((((thm_dunaev_pair_injectivity(a, b) x1) y1) fst(e2)))), transport(Class, (λ(w:Class). (w ∈ ValOf(F, x1))), y1, b, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) y1) snd((((thm_dunaev_pair_injectivity(a, b) x1) y1) fst(e2)))), snd(snd(e2))))⟩))))))))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-320 `thm_pigraph_sub_pimodel` (Derived)

- **Identifier:** `thm_pigraph_sub_pimodel` (`NBG-320`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), ∀(f∈PiGraph(F))((f ∈ PiModel(F)))`
- **Statement (ASCII):** `Pi(F:Class), forall(f in PiGraph(F))((f in PiModel(F)))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(h:(f ∈ PiGraph(F))). ⟨fst(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = h in _pg), (λ(u:Class). (λ(hu:(u ∈ Dom(F))). ((((fst(snd(snd(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = h in _pg))) u) hu) (ValOf(f, u) ∈ ValOf(F, u))) (λ(y:Class). (λ(hy:(DOPair(u, y) ∈ f)). transport(Class, (λ(w:Class). (w ∈ ValOf(F, u))), y, ValOf(f, u), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(f, u)) y) (((thm_value_of_graph_pair(f, u) y) snd(snd(snd(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = h in _pg)))) hy)), snd(((((thm_pigraph_value(F, f) u) y) h) hy))))))))⟩)))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-321 `thm_pigraph_ext` (Derived)

- **Identifier:** `thm_pigraph_ext` (`NBG-321`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(g:Class), ((f ∈ PiGraph(F)) → ((g ∈ PiGraph(F)) → (FamEq(f, g) → (f = g))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(g:Class), ((f in PiGraph(F)) -> ((g in PiGraph(F)) -> (FamEq(f, g) -> (f = g))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(g:Class). (λ(hf:(f ∈ PiGraph(F))). (λ(hg:(g ∈ PiGraph(F))). (λ(hH:FamEq(f, g)). (axm_extensionality(f, g) (λ(p:Class). ⟨(λ(hp:(p ∈ f)). ((((fst(snd(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = hf in _pg)) p) hp) (p ∈ g)) (λ(x:Class). (λ(e1:∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))). ((e1 (p ∈ g)) (λ(y:Class). (λ(e2:((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x))))). ((((fst(snd(snd(let _pg:(set(g) × ((∀(p∈g)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ g)))) × function(g)))) = hg in _pg))) x) fst(snd(e2))) (p ∈ g)) (λ(y2:Class). (λ(hy2:(DOPair(x, y2) ∈ g)). transport(Class, (λ(w:Class). (w ∈ g)), DOPair(x, y2), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y2)) transport(Class, (λ(w:Class). (p = DOPair(x, w))), y, y2, ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) y) ValOf(f, x)) y2) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(f, x)) y) (((thm_value_of_graph_pair(f, x) y) snd(snd(snd(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = hf in _pg)))) transport(Class, (λ(w:Class). (w ∈ f)), p, DOPair(x, y), fst(e2), hp)))) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(f, x)) ValOf(g, x)) y2) ((let h:∀(x∈Dom(g))((ValOf(f, x) = ValOf(g, x))) = hH in h x) let domain:(x ∈ Dom(g)) = ⟨(λ(C:Prop). (λ(k:Π(A:Class), ((x ∈ A) → C)). ((k Dom(F)) fst(snd(e2))))), (λ(C:Prop). (λ(k:Π(v:Class), ((DOPair(x, v) ∈ g) → C)). ((k y2) hy2)))⟩ in domain)) (((thm_value_of_graph_pair(g, x) y2) snd(snd(snd(let _pg:(set(g) × ((∀(p∈g)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ g)))) × function(g)))) = hg in _pg)))) hy2))), fst(e2))), hy2))))))))))), (λ(hp:(p ∈ g)). ((((fst(snd(let _pg:(set(g) × ((∀(p∈g)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ g)))) × function(g)))) = hg in _pg)) p) hp) (p ∈ f)) (λ(x:Class). (λ(e1:∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))). ((e1 (p ∈ f)) (λ(y:Class). (λ(e2:((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x))))). ((((fst(snd(snd(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = hf in _pg))) x) fst(snd(e2))) (p ∈ f)) (λ(y2:Class). (λ(hy2:(DOPair(x, y2) ∈ f)). transport(Class, (λ(w:Class). (w ∈ f)), DOPair(x, y2), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y2)) transport(Class, (λ(w:Class). (p = DOPair(x, w))), y, y2, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y2) y) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) y2) ValOf(f, x)) y) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(f, x)) y2) (((thm_value_of_graph_pair(f, x) y2) snd(snd(snd(let _pg:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ f)))) × function(f)))) = hf in _pg)))) hy2))) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(f, x)) ValOf(g, x)) y) ((let h:∀(x∈Dom(g))((ValOf(f, x) = ValOf(g, x))) = hH in h x) let domain:(x ∈ Dom(g)) = ⟨(λ(C:Prop). (λ(k:Π(A:Class), ((x ∈ A) → C)). ((k Dom(F)) fst(snd(e2))))), (λ(C:Prop). (λ(k:Π(v:Class), ((DOPair(x, v) ∈ g) → C)). ((k y) transport(Class, (λ(w:Class). (w ∈ g)), p, DOPair(x, y), fst(e2), hp))))⟩ in domain)) (((thm_value_of_graph_pair(g, x) y) snd(snd(snd(let _pg:(set(g) × ((∀(p∈g)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(y:Class)((DOPair(x, y) ∈ g)))) × function(g)))) = hg in _pg)))) transport(Class, (λ(w:Class). (w ∈ g)), p, DOPair(x, y), fst(e2), hp))))), fst(e2))), hy2)))))))))))⟩))))))))`
- **Axioms Used:** `axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-359 `thm_binary_union_set` (Derived)

- **Identifier:** `thm_binary_union_set` (`NBG-359`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (set(A) → (set(B) → set((A ∪ B))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (set(A) -> (set(B) -> set((A u+ B))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(ha:set(A)). (λ(hb:set(B)). (axm_heredity((A ∪ B), ⋃({A, B})) ⟨(snd(def_subclass((A ∪ B), ⋃({A, B}))) (λ(z:Class). (λ(hz:(z ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C)) = let _as:((z ∈ A) ∨ (z ∈ B)) = hz in _as in asT ∃(w∈{A, B})((z ∈ w))) (λ(hs:(z ∈ A)). (λ(C:Prop). (λ(k:Π(w:Class), (((w ∈ {A, B}) × (z ∈ w)) → C)). ((k A) ⟨(thm_upair_left_in(A, B) ha), hs⟩))))) (λ(hs:(z ∈ B)). (λ(C:Prop). (λ(k:Π(w:Class), (((w ∈ {A, B}) × (z ∈ w)) → C)). ((k B) ⟨(thm_upair_right_in(A, B) hb), hs⟩)))))))), axm_union_set({A, B}, (axm_pair_set(A, B) ⟨ha, hb⟩))⟩)))))`
- **Axioms Used:** `axm_heredity, axm_union_set, axm_pair_set`
- **Definitions Used:** `(none)`

### NBG-360 `thm_mark_set` (Derived)

- **Identifier:** `thm_mark_set` (`NBG-360`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(n:Class), (set(A) → (set(n) → set(mark(A, n))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(n:Class), (set(A) -> (set(n) -> set(mark(A, n))))`
- **Proof Term:** `(λ(A:Class). (λ(n:Class). (λ(hA:set(A)). (λ(hn:set(n)). (axm_heredity(mark(A, n), 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n}))) ⟨(snd(def_subclass(mark(A, n), 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n})))) (λ(z:Class). (λ(hz:(z ∈ mark(A, n))). (((let asT:Π(C:Prop), (((set({∅, n}) × (z = {∅, n})) → C) → (((set(z) × (∃(a∈A)((z = TaggedElement(a, n))))) → C) → C)) = let _as:((set({∅, n}) × (z = {∅, n})) ∨ (set(z) × (∃(a∈A)((z = TaggedElement(a, n)))))) = hz in _as in asT (z ∈ 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n})))) (λ(hdr:(set({∅, n}) × (z = {∅, n}))). let _as:(z ∈ 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n}))) = ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k mark(A, n)) hz))) in _sm, transport(Class, (λ(q:Class). (q ⊆ (𝒫(𝒫(𝒫(A))) ∪ {n}))), {∅, n}, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) {∅, n}) snd(hdr)), (snd(def_subclass({∅, n}, (𝒫(𝒫(𝒫(A))) ∪ {n}))) (λ(y:Class). (λ(hy:(y ∈ {∅, n})). (((let asT:Π(C:Prop), (((y = ∅) → C) → (((y = n) → C) → C)) = snd((fst((def_upair(∅, n) y)) hy)) in asT (y ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))) (λ(e:(y = ∅)). transport(Class, (λ(k:Class). (k ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))), ∅, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) ∅) e), (((fst(def_subclass(𝒫(𝒫(𝒫(A))), (𝒫(𝒫(𝒫(A))) ∪ {n}))) thm_union_subset_left(𝒫(𝒫(𝒫(A))), {n})) ∅) let _as:(∅ ∈ 𝒫(𝒫(𝒫(A)))) = ⟨pst_empty_set, thm_emptyset_subset_all(𝒫(𝒫(A)))⟩ in _as)))) (λ(e:(y = n)). transport(Class, (λ(k:Class). (k ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))), n, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) n) e), (((fst(def_subclass({n}, (𝒫(𝒫(𝒫(A))) ∪ {n}))) thm_union_subset_right(𝒫(𝒫(𝒫(A))), {n})) n) thm_singleton_self_in(n, hn)))))))))⟩ in _as)) (λ(pay:(set(z) × (∃(a∈A)((z = TaggedElement(a, n)))))). ((snd(pay) (z ∈ 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n})))) (λ(a:Class). (λ(ha:((a ∈ A) × (z = TaggedElement(a, n)))). let _as:(z ∈ 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n}))) = ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k mark(A, n)) hz))) in _sm, transport(Class, (λ(q:Class). (q ⊆ (𝒫(𝒫(𝒫(A))) ∪ {n}))), {{{{a}}}, n}, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) {{{{a}}}, n}) snd(ha)), (snd(def_subclass({{{{a}}}, n}, (𝒫(𝒫(𝒫(A))) ∪ {n}))) (λ(y:Class). (λ(hy:(y ∈ {{{{a}}}, n})). (((let asT:Π(C:Prop), (((y = {{{a}}}) → C) → (((y = n) → C) → C)) = snd((fst((def_upair({{{a}}}, n) y)) hy)) in asT (y ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))) (λ(e:(y = {{{a}}})). transport(Class, (λ(k:Class). (k ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))), {{{a}}}, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) {{{a}}}) e), (((fst(def_subclass(𝒫(𝒫(𝒫(A))), (𝒫(𝒫(𝒫(A))) ∪ {n}))) thm_union_subset_left(𝒫(𝒫(𝒫(A))), {n})) {{{a}}}) let _as:({{{a}}} ∈ 𝒫(𝒫(𝒫(A)))) = ⟨(axm_heredity({{{a}}}, {{{a}}, {{a}}}) ⟨thm_singleton_subset_upair_left({{a}}, {{a}}), (axm_pair_set({{a}}, {{a}}) ⟨let _sm:∃(Y:Class)(({{a}} ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), (({{a}} ∈ Y) → C)). ((k 𝒫(𝒫(A))) let _as:({{a}} ∈ 𝒫(𝒫(A))) = ⟨(axm_heredity({{a}}, {{a}, {a}}) ⟨thm_singleton_subset_upair_left({a}, {a}), (axm_pair_set({a}, {a}) ⟨let _sm:∃(Y:Class)(({a} ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), (({a} ∈ Y) → C)). ((k 𝒫(A)) let _as:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in _as))) in _sm, let _sm:∃(Y:Class)(({a} ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), (({a} ∈ Y) → C)). ((k 𝒫(A)) let _as:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in _as))) in _sm⟩)⟩), (snd(def_subclass({{a}}, 𝒫(A))) (λ(y:Class). (λ(hy:(y ∈ {{a}})). transport(Class, (λ(k:Class). (k ∈ 𝒫(A))), {a}, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) {a}) (thm_singleton_elem_eq({a}, y) hy)), let _as:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in _as))))⟩ in _as))) in _sm, let _sm:∃(Y:Class)(({{a}} ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), (({{a}} ∈ Y) → C)). ((k 𝒫(𝒫(A))) let _as:({{a}} ∈ 𝒫(𝒫(A))) = ⟨(axm_heredity({{a}}, {{a}, {a}}) ⟨thm_singleton_subset_upair_left({a}, {a}), (axm_pair_set({a}, {a}) ⟨let _sm:∃(Y:Class)(({a} ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), (({a} ∈ Y) → C)). ((k 𝒫(A)) let _as:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in _as))) in _sm, let _sm:∃(Y:Class)(({a} ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), (({a} ∈ Y) → C)). ((k 𝒫(A)) let _as:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in _as))) in _sm⟩)⟩), (snd(def_subclass({{a}}, 𝒫(A))) (λ(y:Class). (λ(hy:(y ∈ {{a}})). transport(Class, (λ(k:Class). (k ∈ 𝒫(A))), {a}, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) {a}) (thm_singleton_elem_eq({a}, y) hy)), let _as:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in _as))))⟩ in _as))) in _sm⟩)⟩), (snd(def_subclass({{{a}}}, 𝒫(𝒫(A)))) (λ(y:Class). (λ(hy:(y ∈ {{{a}}})). transport(Class, (λ(k:Class). (k ∈ 𝒫(𝒫(A)))), {{a}}, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) {{a}}) (thm_singleton_elem_eq({{a}}, y) hy)), let _as:({{a}} ∈ 𝒫(𝒫(A))) = ⟨(axm_heredity({{a}}, {{a}, {a}}) ⟨thm_singleton_subset_upair_left({a}, {a}), (axm_pair_set({a}, {a}) ⟨let _sm:∃(Y:Class)(({a} ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), (({a} ∈ Y) → C)). ((k 𝒫(A)) let _as:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in _as))) in _sm, let _sm:∃(Y:Class)(({a} ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), (({a} ∈ Y) → C)). ((k 𝒫(A)) let _as:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in _as))) in _sm⟩)⟩), (snd(def_subclass({{a}}, 𝒫(A))) (λ(y:Class). (λ(hy:(y ∈ {{a}})). transport(Class, (λ(k:Class). (k ∈ 𝒫(A))), {a}, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) {a}) (thm_singleton_elem_eq({a}, y) hy)), let _as:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in _as))))⟩ in _as))))⟩ in _as)))) (λ(e:(y = n)). transport(Class, (λ(k:Class). (k ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))), n, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) n) e), (((fst(def_subclass({n}, (𝒫(𝒫(𝒫(A))) ∪ {n}))) thm_union_subset_right(𝒫(𝒫(𝒫(A))), {n})) n) thm_singleton_self_in(n, hn)))))))))⟩ in _as)))))))), axm_exponent((𝒫(𝒫(𝒫(A))) ∪ {n}), ((thm_binary_union_set(𝒫(𝒫(𝒫(A))), {n}) axm_exponent(𝒫(𝒫(A)), axm_exponent(𝒫(A), axm_exponent(A, hA)))) (axm_heredity({n}, {n, n}) ⟨thm_singleton_subset_upair_left(n, n), (axm_pair_set(n, n) ⟨hn, hn⟩)⟩)))⟩)))))`
- **Axioms Used:** `axm_heredity, pst_empty_set, axm_pair_set, axm_exponent, pst_false_elim, pst_empty_no_elements, axm_union_set`
- **Definitions Used:** `(none)`

### NBG-361 `thm_dunaev_pair_set` (Derived)

- **Identifier:** `thm_dunaev_pair_set` (`NBG-361`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((set(A) × set(B)) → set(DOPair(A, B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((set(A) * set(B)) -> set(DOPair(A, B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(h:(set(A) × set(B))). ((thm_binary_union_set(mark(A, {∅}), mark(B, {∅, {∅}})) ((thm_mark_set(A, {∅}) fst(h)) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩))) ((thm_mark_set(B, {∅, {∅}}) snd(h)) (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩))))))`
- **Axioms Used:** `axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-322 `thm_dunaev_pr1_derived` (Derived)

- **Identifier:** `thm_dunaev_pr1_derived` (`NBG-322`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (pr1(DOPair(A, B)) = A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (pr1(DOPair(A, B)) = A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(pr1(DOPair(A, B)), A) (λ(z:Class). ⟨(λ(hP:(z ∈ pr1(DOPair(A, B)))). (((let asT:Π(C:Prop), ((((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅})))))) → C) → ((((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}})))))) → C) → C)) = let _as:(((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅})))))) ∨ ((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}}))))))) = snd(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as) in _as in asT (z ∈ A)) (λ(component:((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅}))))))). (((let asT:Π(C:Prop), (((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) → C) → (((set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅}))))) → C) → C)) = component in asT (z ∈ A)) (λ(h:(set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}}))). (((let asT:Π(C:Prop), ((({{{z}}} = ∅) → C) → ((({{{z}}} = {∅}) → C) → C)) = snd((fst((def_upair(∅, {∅}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), TaggedElement(z, {∅}), {∅, {∅}}, snd(h), (thm_upair_left_in({{{z}}}, {∅}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)⟩)⟩))))) in asT (z ∈ A)) (λ(c1:({{{z}}} = ∅)). pst_false_elim((z ∈ A), pst_empty_no_elements({{z}}, transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, ∅, c1, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩))))))) (λ(c2:({{{z}}} = {∅})). pst_false_elim((z ∈ A), pst_empty_no_elements({z}, transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, ∅, (thm_singleton_elem_eq(∅, {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {∅}, c2, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)))), thm_singleton_self_in({z}, (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩))))))))) (λ(t:(set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅})))))). ((snd(t) (z ∈ A)) (λ(a:Class). (λ(ha:((a ∈ A) × (TaggedElement(z, {∅}) = TaggedElement(a, {∅})))). (((let asT:Π(C:Prop), ((({{{z}}} = {{{a}}}) → C) → ((({{{z}}} = {∅}) → C) → C)) = snd((fst((def_upair({{{a}}}, {∅}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), TaggedElement(z, {∅}), TaggedElement(a, {∅}), snd(ha), (thm_upair_left_in({{{z}}}, {∅}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)⟩)⟩))))) in asT (z ∈ A)) (λ(c1:({{{z}}} = {{{a}}})). transport(Class, (λ(w:Class). (w ∈ A)), a, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) a) (thm_singleton_elem_eq(a, z) transport(Class, (λ(w:Class). (z ∈ w)), {z}, {a}, (thm_singleton_elem_eq({a}, {z}) transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, {{a}}, (thm_singleton_elem_eq({{a}}, {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {{{a}}}, c1, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)))), thm_singleton_self_in({z}, (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)))), thm_singleton_self_in(z, fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as))))), fst(ha)))) (λ(c2:({{{z}}} = {∅})). pst_false_elim((z ∈ A), pst_empty_no_elements({z}, transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, ∅, (thm_singleton_elem_eq(∅, {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {∅}, c2, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)))), thm_singleton_self_in({z}, (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)))))))))))))) (λ(component:((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}}))))))). (((let asT:Π(C:Prop), (((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) → C) → (((set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}}))))) → C) → C)) = component in asT (z ∈ A)) (λ(h:(set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}}))). (((let asT:Π(C:Prop), ((({∅} = ∅) → C) → ((({∅} = {∅, {∅}}) → C) → C)) = snd((fst((def_upair(∅, {∅, {∅}}) {∅})) transport(Class, (λ(w:Class). ({∅} ∈ w)), TaggedElement(z, {∅}), {∅, {∅, {∅}}}, snd(h), (thm_upair_right_in({{{z}}}, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩))))) in asT (z ∈ A)) (λ(c1:({∅} = ∅)). pst_false_elim((z ∈ A), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, c1, thm_singleton_self_in(∅, pst_empty_set)))))) (λ(c2:({∅} = {∅, {∅}})). pst_false_elim((z ∈ A), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, (thm_singleton_elem_eq(∅, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) c2), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))))))) (λ(t:(set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}})))))). ((snd(t) (z ∈ A)) (λ(a:Class). (λ(ha:((a ∈ B) × (TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}})))). (((let asT:Π(C:Prop), ((({∅} = {{{a}}}) → C) → ((({∅} = {∅, {∅}}) → C) → C)) = snd((fst((def_upair({{{a}}}, {∅, {∅}}) {∅})) transport(Class, (λ(w:Class). ({∅} ∈ w)), TaggedElement(z, {∅}), TaggedElement(a, {∅, {∅}}), snd(ha), (thm_upair_right_in({{{z}}}, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩))))) in asT (z ∈ A)) (λ(c1:({∅} = {{{a}}})). pst_false_elim((z ∈ A), pst_empty_no_elements({a}, transport(Class, (λ(w:Class). ({a} ∈ w)), {{a}}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {{a}}) (thm_singleton_elem_eq({{a}}, ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, {{{a}}}, c1, thm_singleton_self_in(∅, pst_empty_set)))), thm_singleton_self_in({a}, (axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k B) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k B) fst(ha)))) in _sm⟩)⟩))))))) (λ(c2:({∅} = {∅, {∅}})). pst_false_elim((z ∈ A), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, (thm_singleton_elem_eq(∅, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) c2), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))))))))))))), (λ(hzA:(z ∈ A)). ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _as:(((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅})))))) ∨ ((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}}))))))) = (λ(C:Prop). (λ(l:(((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅})))))) → C)). (λ(r:(((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}})))))) → C)). (l (λ(C:Prop). (λ(l:((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) → C)). (λ(r:((set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅}))))) → C)). (r ⟨(axm_pair_set({{{z}}}, {∅}) ⟨(axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm, let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hzA))) in _sm⟩)⟩)⟩)⟩)⟩)⟩), (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩), (λ(C:Prop). (λ(k:Π(a:Class), (((a ∈ A) × (TaggedElement(z, {∅}) = TaggedElement(a, {∅}))) → C)). ((k z) ⟨hzA, refl(TaggedElement(z, {∅}))⟩)))⟩)))))))) in _as⟩)⟩))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, axm_pair_set, pst_false_elim, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-323 `thm_dunaev_pr2_derived` (Derived)

- **Identifier:** `thm_dunaev_pr2_derived` (`NBG-323`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (pr2(DOPair(A, B)) = B)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (pr2(DOPair(A, B)) = B)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(pr2(DOPair(A, B)), B) (λ(z:Class). ⟨(λ(hP:(z ∈ pr2(DOPair(A, B)))). (((let asT:Π(C:Prop), ((((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))) → C) → ((((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))) → C) → C)) = let _as:(((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))) ∨ ((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))))) = snd(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as) in _as in asT (z ∈ B)) (λ(component:((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅}))))))). (((let asT:Π(C:Prop), (((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) → C) → (((set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅}))))) → C) → C)) = component in asT (z ∈ B)) (λ(h:(set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}}))). (((let asT:Π(C:Prop), ((({∅, {∅}} = ∅) → C) → ((({∅, {∅}} = {∅}) → C) → C)) = snd((fst((def_upair(∅, {∅}) {∅, {∅}})) transport(Class, (λ(w:Class). ({∅, {∅}} ∈ w)), TaggedElement(z, {∅, {∅}}), {∅, {∅}}, snd(h), (thm_upair_right_in({{{z}}}, {∅, {∅}}) (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩))))) in asT (z ∈ B)) (λ(c1:({∅, {∅}} = ∅)). pst_false_elim((z ∈ B), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅, {∅}}, ∅, c1, (thm_upair_left_in(∅, {∅}) pst_empty_set)))))) (λ(c2:({∅, {∅}} = {∅})). pst_false_elim((z ∈ B), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, (thm_singleton_elem_eq(∅, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅, {∅}}) {∅}) c2)), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))))))) (λ(t:(set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))). ((snd(t) (z ∈ B)) (λ(a:Class). (λ(ha:((a ∈ A) × (TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))). (((let asT:Π(C:Prop), ((({∅, {∅}} = {{{a}}}) → C) → ((({∅, {∅}} = {∅}) → C) → C)) = snd((fst((def_upair({{{a}}}, {∅}) {∅, {∅}})) transport(Class, (λ(w:Class). ({∅, {∅}} ∈ w)), TaggedElement(z, {∅, {∅}}), TaggedElement(a, {∅}), snd(ha), (thm_upair_right_in({{{z}}}, {∅, {∅}}) (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩))))) in asT (z ∈ B)) (λ(c1:({∅, {∅}} = {{{a}}})). pst_false_elim((z ∈ B), pst_empty_no_elements({a}, transport(Class, (λ(w:Class). ({a} ∈ w)), {{a}}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {{a}}) (thm_singleton_elem_eq({{a}}, ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅, {∅}}, {{{a}}}, c1, (thm_upair_left_in(∅, {∅}) pst_empty_set)))), thm_singleton_self_in({a}, (axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm, let _sm:∃(Y:Class)((a ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k A) fst(ha)))) in _sm⟩)⟩))))))) (λ(c2:({∅, {∅}} = {∅})). pst_false_elim((z ∈ B), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, (thm_singleton_elem_eq(∅, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅, {∅}}) {∅}) c2)), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set))))))))))))) (λ(component:((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))))). (((let asT:Π(C:Prop), (((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) → C) → (((set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))) → C) → C)) = component in asT (z ∈ B)) (λ(h:(set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}}))). (((let asT:Π(C:Prop), ((({{{z}}} = ∅) → C) → ((({{{z}}} = {∅, {∅}}) → C) → C)) = snd((fst((def_upair(∅, {∅, {∅}}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), TaggedElement(z, {∅, {∅}}), {∅, {∅, {∅}}}, snd(h), (thm_upair_left_in({{{z}}}, {∅, {∅}}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)⟩)⟩))))) in asT (z ∈ B)) (λ(c1:({{{z}}} = ∅)). pst_false_elim((z ∈ B), pst_empty_no_elements({{z}}, transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, ∅, c1, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩))))))) (λ(c2:({{{z}}} = {∅, {∅}})). pst_false_elim((z ∈ B), pst_empty_no_elements(z, transport(Class, (λ(w:Class). (z ∈ w)), {z}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {z}) (thm_singleton_elem_eq({z}, ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, {{z}}, (thm_singleton_elem_eq({{z}}, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {{{z}}}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {{{z}}}) {∅, {∅}}) c2), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))), thm_singleton_self_in(z, fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as))))))))) (λ(t:(set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))). ((snd(t) (z ∈ B)) (λ(a:Class). (λ(ha:((a ∈ B) × (TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))). (((let asT:Π(C:Prop), ((({{{z}}} = {{{a}}}) → C) → ((({{{z}}} = {∅, {∅}}) → C) → C)) = snd((fst((def_upair({{{a}}}, {∅, {∅}}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), TaggedElement(z, {∅, {∅}}), TaggedElement(a, {∅, {∅}}), snd(ha), (thm_upair_left_in({{{z}}}, {∅, {∅}}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)⟩)⟩))))) in asT (z ∈ B)) (λ(c1:({{{z}}} = {{{a}}})). transport(Class, (λ(w:Class). (w ∈ B)), a, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) a) (thm_singleton_elem_eq(a, z) transport(Class, (λ(w:Class). (z ∈ w)), {z}, {a}, (thm_singleton_elem_eq({a}, {z}) transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, {{a}}, (thm_singleton_elem_eq({{a}}, {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {{{a}}}, c1, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)⟩)⟩)))), thm_singleton_self_in({z}, (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as), fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as)⟩)⟩)))), thm_singleton_self_in(z, fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as))))), fst(ha)))) (λ(c2:({{{z}}} = {∅, {∅}})). pst_false_elim((z ∈ B), pst_empty_no_elements(z, transport(Class, (λ(w:Class). (z ∈ w)), {z}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {z}) (thm_singleton_elem_eq({z}, ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, {{z}}, (thm_singleton_elem_eq({{z}}, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {{{z}}}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {{{z}}}) {∅, {∅}}) c2), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))), thm_singleton_self_in(z, fst(let _as:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in _as))))))))))))))), (λ(hzA:(z ∈ B)). ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _as:(((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))) ∨ ((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))))) = (λ(C:Prop). (λ(l:(((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))) → C)). (λ(r:(((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))) → C)). (r (λ(C:Prop). (λ(l:((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) → C)). (λ(r:((set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))) → C)). (r ⟨(axm_pair_set({{{z}}}, {∅, {∅}}) ⟨(axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm, let _sm:∃(Y:Class)((z ∈ Y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hzA))) in _sm⟩)⟩)⟩)⟩)⟩)⟩), (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩)⟩), (λ(C:Prop). (λ(k:Π(a:Class), (((a ∈ B) × (TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))) → C)). ((k z) ⟨hzA, refl(TaggedElement(z, {∅, {∅}}))⟩)))⟩)))))))) in _as⟩)⟩))))`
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
- **Proof Term:** `(λ(n:NatW). ((thm_natw_induction((λ(w_m:NatW). (NatToW(NatFromW(w_m)) = w_m)), refl(ZeroW)) (λ(w_k:NatW). (λ(w_ih:(NatToW(NatFromW(w_k)) = w_k)). transport(NatW, (λ(w_q:NatW). (SuccW(NatToW(NatFromW(w_k))) = SuccW(w_q))), NatToW(NatFromW(w_k)), w_k, w_ih, refl(SuccW(NatToW(NatFromW(w_k)))))))) n))`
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
- **Proof Term:** `(λ(A:LargeType_0). (λ(l:ListW(A)). (((thm_listw_induction(A, (λ(w_m:ListW(A)). (ListToW(A, ListFromW(A, w_m)) = w_m))) refl(NilW(A))) (λ(w_h:A). (λ(w_t:ListW(A)). (λ(w_ih:(ListToW(A, ListFromW(A, w_t)) = w_t)). transport(ListW(A), (λ(w_q:ListW(A)). ((ConsW(A, w_h) ListToW(A, ListFromW(A, w_t))) = (ConsW(A, w_h) w_q))), ListToW(A, ListFromW(A, w_t)), w_t, w_ih, refl((ConsW(A, w_h) ListToW(A, ListFromW(A, w_t))))))))) l)))`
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
- **Proof Term:** `(λ(A:LargeType_0). (λ(t:TreeW(A)). (((thm_treew_induction(A, (λ(w_m:TreeW(A)). (TreeToW(A, TreeFromW(A, w_m)) = w_m))) (λ(w_a:A). refl(LeafW(A, w_a)))) (λ(w_l:TreeW(A)). (λ(w_r:TreeW(A)). (λ(w_il:(TreeToW(A, TreeFromW(A, w_l)) = w_l)). (λ(w_ir:(TreeToW(A, TreeFromW(A, w_r)) = w_r)). transport(TreeW(A), (λ(w_q:TreeW(A)). ((BranchW(A, TreeToW(A, TreeFromW(A, w_l))) TreeToW(A, TreeFromW(A, w_r))) = (BranchW(A, w_l) w_q))), TreeToW(A, TreeFromW(A, w_r)), w_r, w_ir, transport(TreeW(A), (λ(w_q:TreeW(A)). ((BranchW(A, TreeToW(A, TreeFromW(A, w_l))) TreeToW(A, TreeFromW(A, w_r))) = (BranchW(A, w_q) TreeToW(A, TreeFromW(A, w_r))))), TreeToW(A, TreeFromW(A, w_l)), w_l, w_il, refl((BranchW(A, TreeToW(A, TreeFromW(A, w_l))) TreeToW(A, TreeFromW(A, w_r))))))))))) t)))`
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

### NBG-362 `def_class_function` (Definitional)

- **Identifier:** `def_class_function` (`NBG-362`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), (ClassFunction(F) ↔ (F : Dom(F) → V))`
- **Statement (ASCII):** `Pi(F:Class), (ClassFunction(F) <-> (F : Dom(F) -> V))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(h:ClassFunction(F)). let res:(F : Dom(F) → V) = h in res), (λ(h:(F : Dom(F) → V)). let res:ClassFunction(F) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-363 `def_identity_class_function` (Definitional)

- **Identifier:** `def_identity_class_function` (`NBG-363`, kind: `Definitional`)
- **Statement (Unicode):** `(IdentityClassFunction = Kappa((λ(p:Class). ∃(x∈V)((p = DOPair(x, x))))))`
- **Statement (ASCII):** `(IdentityClassFunction = Kappa((fun (p:Class). exists(x in V)((p = DOPair(x, x))))))`
- **Proof Term:** `refl(IdentityClassFunction)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-364 `def_indexed_union_closed` (Definitional)

- **Identifier:** `def_indexed_union_closed` (`NBG-364`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (IndexedUnionClosed(U) ↔ (Π(D:Class), Π(F:Class), (((D ∈ U) × (ClassFunction(F) × ((D ⊆ Dom(F)) × (Image(F, D) ⊆ U)))) → (⋃(Image(F, D)) ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), (IndexedUnionClosed(U) <-> (Pi(D:Class), Pi(F:Class), (((D in U) * (ClassFunction(F) * ((D c= Dom(F)) * (Image(F, D) c= U)))) -> (Union(Image(F, D)) in U))))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:IndexedUnionClosed(U)). let res:Π(D:Class), Π(F:Class), (((D ∈ U) × (ClassFunction(F) × ((D ⊆ Dom(F)) × (Image(F, D) ⊆ U)))) → (⋃(Image(F, D)) ∈ U)) = h in res), (λ(h:Π(D:Class), Π(F:Class), (((D ∈ U) × (ClassFunction(F) × ((D ⊆ Dom(F)) × (Image(F, D) ⊆ U)))) → (⋃(Image(F, D)) ∈ U))). let res:IndexedUnionClosed(U) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-353 `def_family_equality_over` (Definitional)

- **Identifier:** `def_family_equality_over` (`NBG-353`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(G:Class), Π(A:Class), ((FamEqOver(F, G) A) ↔ (∀(x∈A)((ValOf(F, x) = ValOf(G, x)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(G:Class), Pi(A:Class), ((FamEqOver(F, G) A) <-> (forall(x in A)((ValOf(F, x) = ValOf(G, x)))))`
- **Proof Term:** `(λ(F:Class). (λ(G:Class). (λ(A:Class). ⟨(λ(h:(FamEqOver(F, G) A)). let res:∀(x∈A)((ValOf(F, x) = ValOf(G, x))) = h in res), (λ(h:∀(x∈A)((ValOf(F, x) = ValOf(G, x)))). let res:(FamEqOver(F, G) A) = h in res)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-354 `def_family_membership_over` (Definitional)

- **Identifier:** `def_family_membership_over` (`NBG-354`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(G:Class), Π(A:Class), ((FamInOver(F, G) A) ↔ (∀(x∈A)((ValOf(F, x) ∈ ValOf(G, x)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(G:Class), Pi(A:Class), ((FamInOver(F, G) A) <-> (forall(x in A)((ValOf(F, x) in ValOf(G, x)))))`
- **Proof Term:** `(λ(F:Class). (λ(G:Class). (λ(A:Class). ⟨(λ(h:(FamInOver(F, G) A)). let res:∀(x∈A)((ValOf(F, x) ∈ ValOf(G, x))) = h in res), (λ(h:∀(x∈A)((ValOf(F, x) ∈ ValOf(G, x)))). let res:(FamInOver(F, G) A) = h in res)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-355 `def_family_equality` (Definitional)

- **Identifier:** `def_family_equality` (`NBG-355`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(G:Class), (FamEq(F, G) ↔ (FamEqOver(F, G) Dom(G)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(G:Class), (FamEq(F, G) <-> (FamEqOver(F, G) Dom(G)))`
- **Proof Term:** `(λ(F:Class). (λ(G:Class). ⟨(λ(h:FamEq(F, G)). let res:(FamEqOver(F, G) Dom(G)) = h in res), (λ(h:(FamEqOver(F, G) Dom(G))). let res:FamEq(F, G) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-356 `def_family_membership` (Definitional)

- **Identifier:** `def_family_membership` (`NBG-356`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(G:Class), (FamIn(F, G) ↔ (FamInOver(F, G) Dom(G)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(G:Class), (FamIn(F, G) <-> (FamInOver(F, G) Dom(G)))`
- **Proof Term:** `(λ(F:Class). (λ(G:Class). ⟨(λ(h:FamIn(F, G)). let res:(FamInOver(F, G) Dom(G)) = h in res), (λ(h:(FamInOver(F, G) Dom(G))). let res:FamIn(F, G) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-357 `def_pointwise_product` (Definitional)

- **Identifier:** `def_pointwise_product` (`NBG-357`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), ((f ∈ PiModel(F)) ↔ (set(f) × FamIn(f, F)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), ((f in PiModel(F)) <-> (set(f) * FamIn(f, F)))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). ⟨(λ(h:(f ∈ PiModel(F))). let res:(set(f) × FamIn(f, F)) = h in res), (λ(h:(set(f) × FamIn(f, F))). let res:(f ∈ PiModel(F)) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-346 `def_relational_image` (Definitional)

- **Identifier:** `def_relational_image` (`NBG-346`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), (Image(F, A) = Kappa((λ(y:Class). ∃(x∈A)((ValOf(F, x) = y)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), (Image(F, A) = Kappa((fun (y:Class). exists(x in A)((ValOf(F, x) = y)))))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). refl(Image(F, A))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-349 `thm_class_preuniverse_pair_closed` (Derived)

- **Identifier:** `thm_class_preuniverse_pair_closed` (`NBG-349`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) → Π(x:Class), Π(y:Class), (((x ∈ U) × (y ∈ U)) → ({x, y} ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) -> Pi(x:Class), Pi(y:Class), (((x in U) * (y in U)) -> ({x, y} in U)))`
- **Proof Term:** `(λ(U:Class). (λ(pre:class-preuniverse(U)). fst(snd(snd(snd(let p%:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = pre in p%))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-350 `thm_empty_limit_ordinal` (Derived)

- **Identifier:** `thm_empty_limit_ordinal` (`NBG-350`, kind: `Derived`)
- **Statement (Unicode):** `LimitOrd(∅)`
- **Statement (ASCII):** `LimitOrd(EmptySet)`
- **Proof Term:** `⟨pst_empty_ord, (λ(b:Class). (λ(hb:(b ∈ ∅)). pst_false_elim((SuccOrd(b) ∈ ∅), pst_empty_no_elements(b, hb))))⟩`
- **Axioms Used:** `pst_empty_ord, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-351 `thm_omega_nonempty_limit_ordinal` (Derived)

- **Identifier:** `thm_omega_nonempty_limit_ordinal` (`NBG-351`, kind: `Derived`)
- **Statement (Unicode):** `NonemptyLimitOrd(ω)`
- **Statement (ASCII):** `NonemptyLimitOrd(omega)`
- **Proof Term:** `⟨⟨thm_ord_omega, snd(pst_ind_elim(ω, thm_omega_ind))⟩, (λ(equal:(ω = ∅)). pst_empty_no_elements(∅, transport(Class, (λ(c:Class). (∅ ∈ c)), ω, ∅, equal, fst(pst_ind_elim(ω, thm_omega_ind)))))⟩`
- **Axioms Used:** `pst_ind_elim, pst_empty_no_elements, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro`
- **Definitions Used:** `(none)`

### NBG-352 `thm_omega_not_class_preuniverse` (Derived)

- **Identifier:** `thm_omega_not_class_preuniverse` (`NBG-352`, kind: `Derived`)
- **Statement (Unicode):** `(class-preuniverse(ω) → 𝟘)`
- **Statement (ASCII):** `(class-preuniverse(omega) -> Void)`
- **Proof Term:** `(λ(pre:class-preuniverse(ω)). pst_empty_no_elements(∅, transport(Class, (λ(c:Class). (∅ ∈ c)), SuccOrd(∅), ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) SuccOrd(∅)) (((let asT:Π(C:Prop), (((∅ = SuccOrd(∅)) → C) → (((∅ = SuccOrd(∅)) → C) → C)) = snd((fst((def_upair(SuccOrd(∅), SuccOrd(∅)) ∅)) (((fst(def_subclass(SuccOrd(∅), {SuccOrd(∅), SuccOrd(∅)})) ((let p%:∀(b∈{SuccOrd(∅), SuccOrd(∅)})((b ⊆ {SuccOrd(∅), SuccOrd(∅)})) = ((snd((fst(def_ord(ω)) thm_ord_omega)) {SuccOrd(∅), SuccOrd(∅)}) (((let p%:Π(x:Class), Π(y:Class), (((x ∈ ω) × (y ∈ ω)) → ({x, y} ∈ ω)) = thm_class_preuniverse_pair_closed(ω, pre) in p% SuccOrd(∅)) SuccOrd(∅)) ⟨((snd(pst_ind_elim(ω, thm_omega_ind)) ∅) fst(pst_ind_elim(ω, thm_omega_ind))), ((snd(pst_ind_elim(ω, thm_omega_ind)) ∅) fst(pst_ind_elim(ω, thm_omega_ind)))⟩)) in p% SuccOrd(∅)) (thm_upair_left_in(SuccOrd(∅), SuccOrd(∅)) (λ(C:Prop). (λ(k:Π(A:Class), ((SuccOrd(∅) ∈ A) → C)). ((k ω) ((snd(pst_ind_elim(ω, thm_omega_ind)) ∅) fst(pst_ind_elim(ω, thm_omega_ind))))))))) ∅) (((fst(def_subclass({∅}, SuccOrd(∅))) thm_union_subset_right(∅, {∅})) ∅) thm_singleton_self_in(∅, pst_empty_set))))) in asT (∅ = SuccOrd(∅))) (λ(h:(∅ = SuccOrd(∅))). h)) (λ(h:(∅ = SuccOrd(∅))). h))), (((fst(def_subclass({∅}, SuccOrd(∅))) thm_union_subset_right(∅, {∅})) ∅) thm_singleton_self_in(∅, pst_empty_set)))))`
- **Axioms Used:** `pst_empty_no_elements, pst_ind_elim, pst_empty_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro`
- **Definitions Used:** `(none)`

### NBG-343 `def_class_preuniverse` (Definitional)

- **Identifier:** `def_class_preuniverse` (`NBG-343`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) ↔ (Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) <-> (Tr(U) * (Hereditary(U) * (Powerful(U) * (Pairful(U) * Tight(U))))))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:class-preuniverse(U)). let res:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = h in res), (λ(h:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U)))))). let res:class-preuniverse(U) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-344 `def_limit_ordinal` (Definitional)

- **Identifier:** `def_limit_ordinal` (`NBG-344`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (LimitOrd(U) ↔ (Ord(U) × (∀(b∈U)((SuccOrd(b) ∈ U)))))`
- **Statement (ASCII):** `Pi(U:Class), (LimitOrd(U) <-> (Ord(U) * (forall(b in U)((SuccOrd(b) in U)))))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:LimitOrd(U)). let res:(Ord(U) × (∀(b∈U)((SuccOrd(b) ∈ U)))) = h in res), (λ(h:(Ord(U) × (∀(b∈U)((SuccOrd(b) ∈ U))))). let res:LimitOrd(U) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-345 `def_nonempty_limit_ordinal_class` (Definitional)

- **Identifier:** `def_nonempty_limit_ordinal_class` (`NBG-345`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (NonemptyLimitOrd(U) ↔ (LimitOrd(U) × ((U = ∅) → 𝟘)))`
- **Statement (ASCII):** `Pi(U:Class), (NonemptyLimitOrd(U) <-> (LimitOrd(U) * ((U = EmptySet) -> Void)))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:NonemptyLimitOrd(U)). let res:(LimitOrd(U) × ((U = ∅) → 𝟘)) = h in res), (λ(h:(LimitOrd(U) × ((U = ∅) → 𝟘))). let res:NonemptyLimitOrd(U) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-290 `def_class_universe` (Definitional)

- **Identifier:** `def_class_universe` (`NBG-290`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (class-universe(U) ↔ ((ω ∈ U) × class-preuniverse(U)))`
- **Statement (ASCII):** `Pi(U:Class), (class-universe(U) <-> ((omega in U) * class-preuniverse(U)))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:class-universe(U)). let res:((ω ∈ U) × class-preuniverse(U)) = h in res), (λ(h:((ω ∈ U) × class-preuniverse(U))). let res:class-universe(U) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-291 `def_universe` (Definitional)

- **Identifier:** `def_universe` (`NBG-291`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (universe(U) ↔ (class-universe(U) × set(U)))`
- **Statement (ASCII):** `Pi(U:Class), (universe(U) <-> (class-universe(U) * set(U)))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:universe(U)). let res:(class-universe(U) × set(U)) = h in res), (λ(h:(class-universe(U) × set(U))). let res:universe(U) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-341 `def_set1` (Definitional)

- **Identifier:** `def_set1` (`NBG-341`, kind: `Definitional`)
- **Statement (Unicode):** `(set1 = {∅})`
- **Statement (ASCII):** `(set1 = {EmptySet})`
- **Proof Term:** `refl(set1)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-342 `def_set2` (Definitional)

- **Identifier:** `def_set2` (`NBG-342`, kind: `Definitional`)
- **Statement (Unicode):** `(set2 = {∅, set1})`
- **Statement (ASCII):** `(set2 = {EmptySet, set1})`
- **Proof Term:** `refl(set2)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-337 `def_tagged_element` (Definitional)

- **Identifier:** `def_tagged_element` (`NBG-337`, kind: `Definitional`)
- **Statement (Unicode):** `Π(a:Class), Π(n:Class), (TaggedElement(a, n) = {{{{a}}}, n})`
- **Statement (ASCII):** `Pi(a:Class), Pi(n:Class), (TaggedElement(a, n) = {{{{a}}}, n})`
- **Proof Term:** `(λ(a:Class). (λ(n:Class). refl(TaggedElement(a, n))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-333 `def_mark` (Definitional)

- **Identifier:** `def_mark` (`NBG-333`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(n:Class), (mark(A, n) = ({{∅, n}} ∪ Kappa((λ(z:Class). ∃(a∈A)((z = TaggedElement(a, n)))))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(n:Class), (mark(A, n) = ({{EmptySet, n}} u+ Kappa((fun (z:Class). exists(a in A)((z = TaggedElement(a, n)))))))`
- **Proof Term:** `(λ(A:Class). (λ(n:Class). refl(mark(A, n))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-340 `def_tagged_projection` (Definitional)

- **Identifier:** `def_tagged_projection` (`NBG-340`, kind: `Definitional`)
- **Statement (Unicode):** `Π(s:Class), Π(L:Class), (pr(s)(L) = Kappa((λ(a:Class). (TaggedElement(a, s) ∈ L))))`
- **Statement (ASCII):** `Pi(s:Class), Pi(L:Class), (pr(s)(L) = Kappa((fun (a:Class). (TaggedElement(a, s) in L))))`
- **Proof Term:** `(λ(s:Class). (λ(L:Class). refl(pr(s)(L))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-338 `def_first_projection` (Definitional)

- **Identifier:** `def_first_projection` (`NBG-338`, kind: `Definitional`)
- **Statement (Unicode):** `Π(L:Class), (pr1(L) = pr(set1)(L))`
- **Statement (ASCII):** `Pi(L:Class), (pr1(L) = pr(set1)(L))`
- **Proof Term:** `(λ(L:Class). refl(pr1(L)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-339 `def_second_projection` (Definitional)

- **Identifier:** `def_second_projection` (`NBG-339`, kind: `Definitional`)
- **Statement (Unicode):** `Π(L:Class), (pr2(L) = pr(set2)(L))`
- **Statement (ASCII):** `Pi(L:Class), (pr2(L) = pr(set2)(L))`
- **Proof Term:** `(λ(L:Class). refl(pr2(L)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-334 `def_class_map` (Definitional)

- **Identifier:** `def_class_map` (`NBG-334`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(B:Class), ((F : A → B) ↔ (function(F) × ((∀(p∈F)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ F)))))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(B:Class), ((F : A -> B) <-> (function(F) * ((forall(p in F)(exists(x in A)(exists(y in B)((p = DOPair(x, y)))))) * (forall(x in A)(exists(y in B)((DOPair(x, y) in F)))))))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(B:Class). ⟨(λ(h:(F : A → B)). let res:(function(F) × ((∀(p∈F)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ F)))))) = h in res), (λ(h:(function(F) × ((∀(p∈F)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ F))))))). let res:(F : A → B) = h in res)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-365 `def_at_most_one` (Definitional)

- **Identifier:** `def_at_most_one` (`NBG-365`, kind: `Definitional`)
- **Statement (Unicode):** `Π(P:(Class → Prop)), (AtMostOne(P) ↔ (Π(x:Class), Π(u:Class), ((P x) → ((P u) → (x = u)))))`
- **Statement (ASCII):** `Pi(P:(Class -> Prop)), (AtMostOne(P) <-> (Pi(x:Class), Pi(u:Class), ((P x) -> ((P u) -> (x = u)))))`
- **Proof Term:** `(λ(P:(Class → Prop)). ⟨(λ(h:AtMostOne(P)). let res:Π(x:Class), Π(u:Class), ((P x) → ((P u) → (x = u))) = h in res), (λ(h:Π(x:Class), Π(u:Class), ((P x) → ((P u) → (x = u)))). let res:AtMostOne(P) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-335 `def_injective` (Definitional)

- **Identifier:** `def_injective` (`NBG-335`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), (Injective(F) ↔ (Π(y:Class), AtMostOne((λ(x:Class). (DOPair(x, y) ∈ F)))))`
- **Statement (ASCII):** `Pi(F:Class), (Injective(F) <-> (Pi(y:Class), AtMostOne((fun (x:Class). (DOPair(x, y) in F)))))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(h:Injective(F)). let res:Π(y:Class), AtMostOne((λ(x:Class). (DOPair(x, y) ∈ F))) = h in res), (λ(h:Π(y:Class), AtMostOne((λ(x:Class). (DOPair(x, y) ∈ F)))). let res:Injective(F) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-366 `def_class_injection` (Definitional)

- **Identifier:** `def_class_injection` (`NBG-366`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), (ClassInjection(F) ↔ (ClassFunction(F) × Injective(F)))`
- **Statement (ASCII):** `Pi(F:Class), (ClassInjection(F) <-> (ClassFunction(F) * Injective(F)))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(h:ClassInjection(F)). let res:(ClassFunction(F) × Injective(F)) = h in res), (λ(h:(ClassFunction(F) × Injective(F))). let res:ClassInjection(F) = h in res)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-336 `def_card_less_eq` (Definitional)

- **Identifier:** `def_card_less_eq` (`NBG-336`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ≼ B) ↔ (∃(G:Class)(((G : A → B) × Injective(G)))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A <= B) <-> (exists(G:Class)(((G : A -> B) * Injective(G)))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). ⟨(λ(h:(A ≼ B)). let res:∃(G:Class)(((G : A → B) × Injective(G))) = h in res), (λ(h:∃(G:Class)(((G : A → B) × Injective(G)))). let res:(A ≼ B) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-585 `def_or` (Definitional)

- **Identifier:** `def_or` (`NBG-585`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A ∨ B) ↔ (Π(C:Prop), ((A → C) → ((B → C) → C))))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A \/ B) <-> (Pi(C:Prop), ((A -> C) -> ((B -> C) -> C))))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). ⟨(λ(h:(A ∨ B)). let res:Π(C:Prop), ((A → C) → ((B → C) → C)) = h in res), (λ(h:Π(C:Prop), ((A → C) → ((B → C) → C))). let res:(A ∨ B) = h in res)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-586 `def_complement` (Definitional)

- **Identifier:** `def_complement` (`NBG-586`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), (Complement(A) = Kappa((λ(c:Class). ((c ∈ A) → 𝟘))))`
- **Statement (ASCII):** `Pi(A:Class), (Complement(A) = Kappa((fun (c:Class). ((c in A) -> Void))))`
- **Proof Term:** `(λ(A:Class). refl(Complement(A)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-587 `def_difference` (Definitional)

- **Identifier:** `def_difference` (`NBG-587`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (Difference(A, B) = Kappa((λ(d:Class). ((d ∈ A) × ((d ∈ B) → 𝟘)))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (Difference(A, B) = Kappa((fun (d:Class). ((d in A) * ((d in B) -> Void)))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). refl(Difference(A, B))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-588 `def_rel_converse` (Definitional)

- **Identifier:** `def_rel_converse` (`NBG-588`, kind: `Definitional`)
- **Statement (Unicode):** `Π(R:Class), (RelConverse(R) = Kappa((λ(p:Class). ∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × (DOPair(y, x) ∈ R)))))))`
- **Statement (ASCII):** `Pi(R:Class), (RelConverse(R) = Kappa((fun (p:Class). exists(x:Class)(exists(y:Class)(((p = DOPair(x, y)) * (DOPair(y, x) in R)))))))`
- **Proof Term:** `(λ(R:Class). refl(RelConverse(R)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-400 `thm_inter_comm` (Derived)

- **Identifier:** `thm_inter_comm` (`NBG-400`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) = (B ∩ A))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) = (B n* A))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((A ∩ B), (B ∩ A)) let asT:Π(z:Class), ((z ∈ (A ∩ B)) ↔ (z ∈ (B ∩ A))) = let asT:Π(z:Class), ((z ∈ (A ∩ B)) ↔ (z ∈ (B ∩ A))) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ B)) ↔ (z_1 ∈ (B ∩ A))) = let asT:(((z_1 ∈ (A ∩ B)) → (z_1 ∈ (B ∩ A))) × ((z_1 ∈ (B ∩ A)) → (z_1 ∈ (A ∩ B)))) = ⟨let asT:((z_1 ∈ (A ∩ B)) → (z_1 ∈ (B ∩ A))) = (λ(h_2:(z_1 ∈ (A ∩ B))). let asT:(z_1 ∈ (B ∩ A)) = let asT:((z_1 ∈ B) × (z_1 ∈ A)) = ⟨snd(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_2 in asT), fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_2 in asT)⟩ in asT in asT) in asT, let asT:((z_1 ∈ (B ∩ A)) → (z_1 ∈ (A ∩ B))) = (λ(h_3:(z_1 ∈ (B ∩ A))). let asT:(z_1 ∈ (A ∩ B)) = let asT:((z_1 ∈ A) × (z_1 ∈ B)) = ⟨snd(let asT:((z_1 ∈ B) × (z_1 ∈ A)) = h_3 in asT), fst(let asT:((z_1 ∈ B) × (z_1 ∈ A)) = h_3 in asT)⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-401 `thm_union_comm` (Derived)

- **Identifier:** `thm_union_comm` (`NBG-401`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∪ B) = (B ∪ A))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A u+ B) = (B u+ A))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((A ∪ B), (B ∪ A)) let asT:Π(z:Class), ((z ∈ (A ∪ B)) ↔ (z ∈ (B ∪ A))) = let asT:Π(z:Class), ((z ∈ (A ∪ B)) ↔ (z ∈ (B ∪ A))) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ B)) ↔ (z_1 ∈ (B ∪ A))) = let asT:(((z_1 ∈ (A ∪ B)) → (z_1 ∈ (B ∪ A))) × ((z_1 ∈ (B ∪ A)) → (z_1 ∈ (A ∪ B)))) = ⟨let asT:((z_1 ∈ (A ∪ B)) → (z_1 ∈ (B ∪ A))) = (λ(h_2:(z_1 ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = h_2 in asT (z_1 ∈ (B ∪ A))) (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ (B ∪ A)) = (λ(C:Prop). (λ(l%:((z_1 ∈ B) → C)). (λ(r%:((z_1 ∈ A) → C)). (r% h_3)))) in asT)) (λ(h_4:(z_1 ∈ B)). let asT:(z_1 ∈ (B ∪ A)) = (λ(C:Prop). (λ(l%:((z_1 ∈ B) → C)). (λ(r%:((z_1 ∈ A) → C)). (l% h_4)))) in asT))) in asT, let asT:((z_1 ∈ (B ∪ A)) → (z_1 ∈ (A ∪ B))) = (λ(h_7:(z_1 ∈ (B ∪ A))). (((let asT:Π(C:Prop), (((z_1 ∈ B) → C) → (((z_1 ∈ A) → C) → C)) = h_7 in asT (z_1 ∈ (A ∪ B))) (λ(h_8:(z_1 ∈ B)). let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (r% h_8)))) in asT)) (λ(h_9:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (l% h_9)))) in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-402 `thm_inter_assoc_eq` (Derived)

- **Identifier:** `thm_inter_assoc_eq` (`NBG-402`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (((A ∩ B) ∩ C) = (A ∩ (B ∩ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (((A n* B) n* C) = (A n* (B n* C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality(((A ∩ B) ∩ C), (A ∩ (B ∩ C))) let asT:Π(z:Class), ((z ∈ ((A ∩ B) ∩ C)) ↔ (z ∈ (A ∩ (B ∩ C)))) = let asT:Π(z:Class), ((z ∈ ((A ∩ B) ∩ C)) ↔ (z ∈ (A ∩ (B ∩ C)))) = (λ(z_1:Class). let asT:((z_1 ∈ ((A ∩ B) ∩ C)) ↔ (z_1 ∈ (A ∩ (B ∩ C)))) = let asT:(((z_1 ∈ ((A ∩ B) ∩ C)) → (z_1 ∈ (A ∩ (B ∩ C)))) × ((z_1 ∈ (A ∩ (B ∩ C))) → (z_1 ∈ ((A ∩ B) ∩ C)))) = ⟨let asT:((z_1 ∈ ((A ∩ B) ∩ C)) → (z_1 ∈ (A ∩ (B ∩ C)))) = (λ(h_2:(z_1 ∈ ((A ∩ B) ∩ C))). let asT:(z_1 ∈ (A ∩ (B ∩ C))) = let asT:((z_1 ∈ A) × (z_1 ∈ (B ∩ C))) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = fst(let asT:((z_1 ∈ (A ∩ B)) × (z_1 ∈ C)) = h_2 in asT) in asT), let asT:(z_1 ∈ (B ∩ C)) = let asT:((z_1 ∈ B) × (z_1 ∈ C)) = ⟨snd(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = fst(let asT:((z_1 ∈ (A ∩ B)) × (z_1 ∈ C)) = h_2 in asT) in asT), snd(let asT:((z_1 ∈ (A ∩ B)) × (z_1 ∈ C)) = h_2 in asT)⟩ in asT in asT⟩ in asT in asT) in asT, let asT:((z_1 ∈ (A ∩ (B ∩ C))) → (z_1 ∈ ((A ∩ B) ∩ C))) = (λ(h_3:(z_1 ∈ (A ∩ (B ∩ C)))). let asT:(z_1 ∈ ((A ∩ B) ∩ C)) = let asT:((z_1 ∈ (A ∩ B)) × (z_1 ∈ C)) = ⟨let asT:(z_1 ∈ (A ∩ B)) = let asT:((z_1 ∈ A) × (z_1 ∈ B)) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∩ C))) = h_3 in asT), fst(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∩ C))) = h_3 in asT) in asT)⟩ in asT in asT, snd(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∩ C))) = h_3 in asT) in asT)⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-403 `thm_union_assoc` (Derived)

- **Identifier:** `thm_union_assoc` (`NBG-403`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (((A ∪ B) ∪ C) = (A ∪ (B ∪ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (((A u+ B) u+ C) = (A u+ (B u+ C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality(((A ∪ B) ∪ C), (A ∪ (B ∪ C))) let asT:Π(z:Class), ((z ∈ ((A ∪ B) ∪ C)) ↔ (z ∈ (A ∪ (B ∪ C)))) = let asT:Π(z:Class), ((z ∈ ((A ∪ B) ∪ C)) ↔ (z ∈ (A ∪ (B ∪ C)))) = (λ(z_1:Class). let asT:((z_1 ∈ ((A ∪ B) ∪ C)) ↔ (z_1 ∈ (A ∪ (B ∪ C)))) = let asT:(((z_1 ∈ ((A ∪ B) ∪ C)) → (z_1 ∈ (A ∪ (B ∪ C)))) × ((z_1 ∈ (A ∪ (B ∪ C))) → (z_1 ∈ ((A ∪ B) ∪ C)))) = ⟨let asT:((z_1 ∈ ((A ∪ B) ∪ C)) → (z_1 ∈ (A ∪ (B ∪ C)))) = (λ(h_2:(z_1 ∈ ((A ∪ B) ∪ C))). (((let asT:Π(C1:Prop), (((z_1 ∈ (A ∪ B)) → C1) → (((z_1 ∈ C) → C1) → C1)) = h_2 in asT (z_1 ∈ (A ∪ (B ∪ C)))) (λ(h_3:(z_1 ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = h_3 in asT (z_1 ∈ (A ∪ (B ∪ C)))) (λ(h_5:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ (B ∪ C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ (B ∪ C)) → C1)). (l% h_5)))) in asT)) (λ(h_6:(z_1 ∈ B)). let asT:(z_1 ∈ (A ∪ (B ∪ C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ (B ∪ C)) → C1)). (r% let asT:(z_1 ∈ (B ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ B) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (l% h_6)))) in asT)))) in asT)))) (λ(h_4:(z_1 ∈ C)). let asT:(z_1 ∈ (A ∪ (B ∪ C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ (B ∪ C)) → C1)). (r% let asT:(z_1 ∈ (B ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ B) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (r% h_4)))) in asT)))) in asT))) in asT, let asT:((z_1 ∈ (A ∪ (B ∪ C))) → (z_1 ∈ ((A ∪ B) ∪ C))) = (λ(h_12:(z_1 ∈ (A ∪ (B ∪ C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ A) → C1) → (((z_1 ∈ (B ∪ C)) → C1) → C1)) = h_12 in asT (z_1 ∈ ((A ∪ B) ∪ C))) (λ(h_13:(z_1 ∈ A)). let asT:(z_1 ∈ ((A ∪ B) ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ (A ∪ B)) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (l% let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (l% h_13)))) in asT)))) in asT)) (λ(h_14:(z_1 ∈ (B ∪ C))). (((let asT:Π(C1:Prop), (((z_1 ∈ B) → C1) → (((z_1 ∈ C) → C1) → C1)) = h_14 in asT (z_1 ∈ ((A ∪ B) ∪ C))) (λ(h_15:(z_1 ∈ B)). let asT:(z_1 ∈ ((A ∪ B) ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ (A ∪ B)) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (l% let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (r% h_15)))) in asT)))) in asT)) (λ(h_16:(z_1 ∈ C)). let asT:(z_1 ∈ ((A ∪ B) ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ (A ∪ B)) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (r% h_16)))) in asT))))) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-404 `thm_inter_idem` (Derived)

- **Identifier:** `thm_inter_idem` (`NBG-404`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ A) = A)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* A) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∩ A), A) let asT:Π(z:Class), ((z ∈ (A ∩ A)) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∩ A)) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ A)) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∩ A)) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∩ A)))) = ⟨let asT:((z_1 ∈ (A ∩ A)) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∩ A))). fst(let asT:((z_1 ∈ A) × (z_1 ∈ A)) = h_2 in asT)) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∩ A))) = (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∩ A)) = let asT:((z_1 ∈ A) × (z_1 ∈ A)) = ⟨h_3, h_3⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-405 `thm_union_idem` (Derived)

- **Identifier:** `thm_union_idem` (`NBG-405`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∪ A) = A)`
- **Statement (ASCII):** `Pi(A:Class), ((A u+ A) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∪ A), A) let asT:Π(z:Class), ((z ∈ (A ∪ A)) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∪ A)) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ A)) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∪ A)) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∪ A)))) = ⟨let asT:((z_1 ∈ (A ∪ A)) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∪ A))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ A) → C) → C)) = h_2 in asT (z_1 ∈ A)) (λ(h_3:(z_1 ∈ A)). h_3)) (λ(h_4:(z_1 ∈ A)). h_4))) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∪ A))) = (λ(h_5:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ A)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ A) → C)). (l% h_5)))) in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-406 `thm_inter_absorbs_union` (Derived)

- **Identifier:** `thm_inter_absorbs_union` (`NBG-406`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ (A ∪ B)) = A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* (A u+ B)) = A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((A ∩ (A ∪ B)), A) let asT:Π(z:Class), ((z ∈ (A ∩ (A ∪ B))) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∩ (A ∪ B))) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ (A ∪ B))) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∩ (A ∪ B))) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∩ (A ∪ B))))) = ⟨let asT:((z_1 ∈ (A ∩ (A ∪ B))) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∩ (A ∪ B)))). fst(let asT:((z_1 ∈ A) × (z_1 ∈ (A ∪ B))) = h_2 in asT)) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∩ (A ∪ B)))) = (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∩ (A ∪ B))) = let asT:((z_1 ∈ A) × (z_1 ∈ (A ∪ B))) = ⟨h_3, let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (l% h_3)))) in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-407 `thm_union_absorbs_inter` (Derived)

- **Identifier:** `thm_union_absorbs_inter` (`NBG-407`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∪ (A ∩ B)) = A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A u+ (A n* B)) = A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((A ∪ (A ∩ B)), A) let asT:Π(z:Class), ((z ∈ (A ∪ (A ∩ B))) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∪ (A ∩ B))) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ (A ∩ B))) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∪ (A ∩ B))) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∪ (A ∩ B))))) = ⟨let asT:((z_1 ∈ (A ∪ (A ∩ B))) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∪ (A ∩ B)))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ (A ∩ B)) → C) → C)) = h_2 in asT (z_1 ∈ A)) (λ(h_3:(z_1 ∈ A)). h_3)) (λ(h_4:(z_1 ∈ (A ∩ B))). fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_4 in asT)))) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∪ (A ∩ B)))) = (λ(h_5:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ (A ∩ B))) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ (A ∩ B)) → C)). (l% h_5)))) in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-408 `thm_inter_distrib_union` (Derived)

- **Identifier:** `thm_inter_distrib_union` (`NBG-408`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ∩ (B ∪ C)) = ((A ∩ B) ∪ (A ∩ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A n* (B u+ C)) = ((A n* B) u+ (A n* C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality((A ∩ (B ∪ C)), ((A ∩ B) ∪ (A ∩ C))) let asT:Π(z:Class), ((z ∈ (A ∩ (B ∪ C))) ↔ (z ∈ ((A ∩ B) ∪ (A ∩ C)))) = let asT:Π(z:Class), ((z ∈ (A ∩ (B ∪ C))) ↔ (z ∈ ((A ∩ B) ∪ (A ∩ C)))) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ (B ∪ C))) ↔ (z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))) = let asT:(((z_1 ∈ (A ∩ (B ∪ C))) → (z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))) × ((z_1 ∈ ((A ∩ B) ∪ (A ∩ C))) → (z_1 ∈ (A ∩ (B ∪ C))))) = ⟨let asT:((z_1 ∈ (A ∩ (B ∪ C))) → (z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))) = (λ(h_2:(z_1 ∈ (A ∩ (B ∪ C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ B) → C1) → (((z_1 ∈ C) → C1) → C1)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = h_2 in asT) in asT (z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))) (λ(h_3:(z_1 ∈ B)). let asT:(z_1 ∈ ((A ∩ B) ∪ (A ∩ C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ (A ∩ B)) → C1)). (λ(r%:((z_1 ∈ (A ∩ C)) → C1)). (l% let asT:(z_1 ∈ (A ∩ B)) = let asT:((z_1 ∈ A) × (z_1 ∈ B)) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = h_2 in asT), h_3⟩ in asT in asT)))) in asT)) (λ(h_4:(z_1 ∈ C)). let asT:(z_1 ∈ ((A ∩ B) ∪ (A ∩ C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ (A ∩ B)) → C1)). (λ(r%:((z_1 ∈ (A ∩ C)) → C1)). (r% let asT:(z_1 ∈ (A ∩ C)) = let asT:((z_1 ∈ A) × (z_1 ∈ C)) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = h_2 in asT), h_4⟩ in asT in asT)))) in asT))) in asT, let asT:((z_1 ∈ ((A ∩ B) ∪ (A ∩ C))) → (z_1 ∈ (A ∩ (B ∪ C)))) = (λ(h_7:(z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ (A ∩ B)) → C1) → (((z_1 ∈ (A ∩ C)) → C1) → C1)) = h_7 in asT (z_1 ∈ (A ∩ (B ∪ C)))) (λ(h_8:(z_1 ∈ (A ∩ B))). let asT:(z_1 ∈ (A ∩ (B ∪ C))) = let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_8 in asT), let asT:(z_1 ∈ (B ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ B) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (l% snd(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_8 in asT))))) in asT⟩ in asT in asT)) (λ(h_9:(z_1 ∈ (A ∩ C))). let asT:(z_1 ∈ (A ∩ (B ∪ C))) = let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ C)) = h_9 in asT), let asT:(z_1 ∈ (B ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ B) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (r% snd(let asT:((z_1 ∈ A) × (z_1 ∈ C)) = h_9 in asT))))) in asT⟩ in asT in asT))) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-409 `thm_union_distrib_inter_eq` (Derived)

- **Identifier:** `thm_union_distrib_inter_eq` (`NBG-409`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ∪ (B ∩ C)) = ((A ∪ B) ∩ (A ∪ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A u+ (B n* C)) = ((A u+ B) n* (A u+ C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality((A ∪ (B ∩ C)), ((A ∪ B) ∩ (A ∪ C))) let asT:Π(z:Class), ((z ∈ (A ∪ (B ∩ C))) ↔ (z ∈ ((A ∪ B) ∩ (A ∪ C)))) = let asT:Π(z:Class), ((z ∈ (A ∪ (B ∩ C))) ↔ (z ∈ ((A ∪ B) ∩ (A ∪ C)))) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ (B ∩ C))) ↔ (z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))) = let asT:(((z_1 ∈ (A ∪ (B ∩ C))) → (z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))) × ((z_1 ∈ ((A ∪ B) ∩ (A ∪ C))) → (z_1 ∈ (A ∪ (B ∩ C))))) = ⟨let asT:((z_1 ∈ (A ∪ (B ∩ C))) → (z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))) = (λ(h_2:(z_1 ∈ (A ∪ (B ∩ C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ A) → C1) → (((z_1 ∈ (B ∩ C)) → C1) → C1)) = h_2 in asT (z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))) (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ ((A ∪ B) ∩ (A ∪ C))) = let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = ⟨let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (l% h_3)))) in asT, let asT:(z_1 ∈ (A ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (l% h_3)))) in asT⟩ in asT in asT)) (λ(h_4:(z_1 ∈ (B ∩ C))). let asT:(z_1 ∈ ((A ∪ B) ∩ (A ∪ C))) = let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = ⟨let asT:(z_1 ∈ (A ∪ B)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ B) → C1)). (r% fst(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = h_4 in asT))))) in asT, let asT:(z_1 ∈ (A ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (r% snd(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = h_4 in asT))))) in asT⟩ in asT in asT))) in asT, let asT:((z_1 ∈ ((A ∪ B) ∩ (A ∪ C))) → (z_1 ∈ (A ∪ (B ∩ C)))) = (λ(h_9:(z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = fst(let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = h_9 in asT) in asT (z_1 ∈ (A ∪ (B ∩ C)))) (λ(h_10:(z_1 ∈ A)). (((let asT:Π(C1:Prop), (((z_1 ∈ A) → C1) → (((z_1 ∈ C) → C1) → C1)) = snd(let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = h_9 in asT) in asT (z_1 ∈ (A ∪ (B ∩ C)))) (λ(h_12:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ (B ∩ C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ (B ∩ C)) → C1)). (l% h_12)))) in asT)) (λ(h_13:(z_1 ∈ C)). let asT:(z_1 ∈ (A ∪ (B ∩ C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ (B ∩ C)) → C1)). (l% h_10)))) in asT)))) (λ(h_11:(z_1 ∈ B)). (((let asT:Π(C1:Prop), (((z_1 ∈ A) → C1) → (((z_1 ∈ C) → C1) → C1)) = snd(let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = h_9 in asT) in asT (z_1 ∈ (A ∪ (B ∩ C)))) (λ(h_14:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ (B ∩ C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ (B ∩ C)) → C1)). (l% h_14)))) in asT)) (λ(h_15:(z_1 ∈ C)). let asT:(z_1 ∈ (A ∪ (B ∩ C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ A) → C1)). (λ(r%:((z_1 ∈ (B ∩ C)) → C1)). (r% let asT:(z_1 ∈ (B ∩ C)) = let asT:((z_1 ∈ B) × (z_1 ∈ C)) = ⟨h_11, h_15⟩ in asT in asT)))) in asT))))) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-410 `thm_union_emptyset` (Derived)

- **Identifier:** `thm_union_emptyset` (`NBG-410`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∪ ∅) = A)`
- **Statement (ASCII):** `Pi(A:Class), ((A u+ EmptySet) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∪ ∅), A) let asT:Π(z:Class), ((z ∈ (A ∪ ∅)) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∪ ∅)) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ ∅)) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∪ ∅)) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∪ ∅)))) = ⟨let asT:((z_1 ∈ (A ∪ ∅)) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∪ ∅))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ ∅) → C) → C)) = h_2 in asT (z_1 ∈ A)) (λ(h_3:(z_1 ∈ A)). h_3)) (λ(h_4:(z_1 ∈ ∅)). pst_false_elim((z_1 ∈ A), snd(let asT:(set(z_1) × 𝟘) = h_4 in asT))))) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∪ ∅))) = (λ(h_5:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ ∅)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ ∅) → C)). (l% h_5)))) in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-411 `thm_inter_emptyset` (Derived)

- **Identifier:** `thm_inter_emptyset` (`NBG-411`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ ∅) = ∅)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* EmptySet) = EmptySet)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∩ ∅), ∅) let asT:Π(z:Class), ((z ∈ (A ∩ ∅)) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ (A ∩ ∅)) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ ∅)) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ (A ∩ ∅)) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ (A ∩ ∅)))) = ⟨let asT:((z_1 ∈ (A ∩ ∅)) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ (A ∩ ∅))). snd(let asT:((z_1 ∈ A) × (z_1 ∈ ∅)) = h_2 in asT)) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ (A ∩ ∅))) = (λ(h_3:(z_1 ∈ ∅)). pst_false_elim((z_1 ∈ (A ∩ ∅)), snd(let asT:(set(z_1) × 𝟘) = h_3 in asT))) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-412 `thm_inter_universal_class` (Derived)

- **Identifier:** `thm_inter_universal_class` (`NBG-412`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ V) = A)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* V) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∩ V), A) let asT:Π(z:Class), ((z ∈ (A ∩ V)) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∩ V)) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ V)) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∩ V)) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∩ V)))) = ⟨let asT:((z_1 ∈ (A ∩ V)) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∩ V))). fst(let asT:((z_1 ∈ A) × (z_1 ∈ V)) = h_2 in asT)) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∩ V))) = (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∩ V)) = let asT:((z_1 ∈ A) × (z_1 ∈ V)) = ⟨h_3, let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨let asT:set(z_1) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z_1 ∈ Y) → C)). ((k A) h_3))) in asT, (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-413 `thm_union_universal_class` (Derived)

- **Identifier:** `thm_union_universal_class` (`NBG-413`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∪ V) = V)`
- **Statement (ASCII):** `Pi(A:Class), ((A u+ V) = V)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∪ V), V) let asT:Π(z:Class), ((z ∈ (A ∪ V)) ↔ (z ∈ V)) = let asT:Π(z:Class), ((z ∈ (A ∪ V)) ↔ (z ∈ V)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ V)) ↔ (z_1 ∈ V)) = let asT:(((z_1 ∈ (A ∪ V)) → (z_1 ∈ V)) × ((z_1 ∈ V) → (z_1 ∈ (A ∪ V)))) = ⟨let asT:((z_1 ∈ (A ∪ V)) → (z_1 ∈ V)) = (λ(h_2:(z_1 ∈ (A ∪ V))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ V) → C) → C)) = h_2 in asT (z_1 ∈ V)) (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨let asT:set(z_1) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z_1 ∈ Y) → C)). ((k A) h_3))) in asT, (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT)) (λ(h_4:(z_1 ∈ V)). h_4))) in asT, let asT:((z_1 ∈ V) → (z_1 ∈ (A ∪ V))) = (λ(h_5:(z_1 ∈ V)). let asT:(z_1 ∈ (A ∪ V)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ V) → C)). (r% let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨fst(let asT:(set(z_1) × 𝟙) = h_5 in asT), (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT)))) in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-414 `thm_complement_involutive` (Derived)

- **Identifier:** `thm_complement_involutive` (`NBG-414`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (Complement(Complement(A)) = A)`
- **Statement (ASCII):** `Pi(A:Class), (Complement(Complement(A)) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality(Complement(Complement(A)), A) let asT:Π(z:Class), ((z ∈ Complement(Complement(A))) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ Complement(Complement(A))) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ Complement(Complement(A))) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ Complement(Complement(A))) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ Complement(Complement(A))))) = ⟨let asT:((z_1 ∈ Complement(Complement(A))) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ Complement(Complement(A)))). pst_dneg_elim((z_1 ∈ A), (λ(h_6:((z_1 ∈ A) → 𝟘)). (let asT:(((z_1 ∈ A) → 𝟘) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) → 𝟘) → 𝟘)) = (λ(h_3:set(z_1)). (λ(h_4:((z_1 ∈ A) → 𝟘)). (let asT:((z_1 ∈ Complement(A)) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ Complement(A)) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ Complement(A)) = let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = ⟨h_3, h_4⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ Complement(A)) → 𝟘)) = h_2 in asT)) in asT h_6)))) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ Complement(Complement(A)))) = (λ(h_7:(z_1 ∈ A)). let asT:(z_1 ∈ Complement(Complement(A))) = let asT:(set(z_1) × ((z_1 ∈ Complement(A)) → 𝟘)) = ⟨let asT:set(z_1) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z_1 ∈ Y) → C)). ((k A) h_7))) in asT, let asT:((z_1 ∈ Complement(A)) → 𝟘) = (λ(h_8:(z_1 ∈ Complement(A))). (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = h_8 in asT) in asT h_7)) in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-415 `thm_inter_complement` (Derived)

- **Identifier:** `thm_inter_complement` (`NBG-415`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ Complement(A)) = ∅)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* Complement(A)) = EmptySet)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∩ Complement(A)), ∅) let asT:Π(z:Class), ((z ∈ (A ∩ Complement(A))) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ (A ∩ Complement(A))) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ Complement(A))) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ (A ∩ Complement(A))) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ (A ∩ Complement(A))))) = ⟨let asT:((z_1 ∈ (A ∩ Complement(A))) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ (A ∩ Complement(A)))). pst_false_elim((z_1 ∈ ∅), (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(A))) = h_2 in asT) in asT) in asT fst(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(A))) = h_2 in asT)))) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ (A ∩ Complement(A)))) = (λ(h_3:(z_1 ∈ ∅)). pst_false_elim((z_1 ∈ (A ∩ Complement(A))), snd(let asT:(set(z_1) × 𝟘) = h_3 in asT))) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-416 `thm_union_complement` (Derived)

- **Identifier:** `thm_union_complement` (`NBG-416`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∪ Complement(A)) = V)`
- **Statement (ASCII):** `Pi(A:Class), ((A u+ Complement(A)) = V)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∪ Complement(A)), V) let asT:Π(z:Class), ((z ∈ (A ∪ Complement(A))) ↔ (z ∈ V)) = let asT:Π(z:Class), ((z ∈ (A ∪ Complement(A))) ↔ (z ∈ V)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ Complement(A))) ↔ (z_1 ∈ V)) = let asT:(((z_1 ∈ (A ∪ Complement(A))) → (z_1 ∈ V)) × ((z_1 ∈ V) → (z_1 ∈ (A ∪ Complement(A))))) = ⟨let asT:((z_1 ∈ (A ∪ Complement(A))) → (z_1 ∈ V)) = (λ(h_2:(z_1 ∈ (A ∪ Complement(A)))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ Complement(A)) → C) → C)) = h_2 in asT (z_1 ∈ V)) (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨let asT:set(z_1) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z_1 ∈ Y) → C)). ((k A) h_3))) in asT, (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT)) (λ(h_4:(z_1 ∈ Complement(A))). let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = h_4 in asT), (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT))) in asT, let asT:((z_1 ∈ V) → (z_1 ∈ (A ∪ Complement(A)))) = (λ(h_5:(z_1 ∈ V)). pst_dneg_elim((z_1 ∈ (A ∪ Complement(A))), (λ(h_9:((z_1 ∈ (A ∪ Complement(A))) → 𝟘)). (let asT:(((z_1 ∈ A) → 𝟘) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) → 𝟘) → 𝟘)) = (λ(h_11:set(z_1)). (λ(h_12:((z_1 ∈ A) → 𝟘)). (let asT:((z_1 ∈ Complement(A)) → 𝟘) = (λ(h_10:(z_1 ∈ Complement(A))). (let asT:((z_1 ∈ (A ∪ Complement(A))) → 𝟘) = h_9 in asT let asT:(z_1 ∈ (A ∪ Complement(A))) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ Complement(A)) → C)). (r% h_10)))) in asT)) in asT let asT:(z_1 ∈ Complement(A)) = let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = ⟨h_11, h_12⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × 𝟙) = h_5 in asT)) in asT (λ(h_10:(z_1 ∈ A)). (let asT:((z_1 ∈ (A ∪ Complement(A))) → 𝟘) = h_9 in asT let asT:(z_1 ∈ (A ∪ Complement(A))) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ Complement(A)) → C)). (l% h_10)))) in asT)))))) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-417 `thm_complement_union` (Derived)

- **Identifier:** `thm_complement_union` (`NBG-417`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (Complement((A ∪ B)) = (Complement(A) ∩ Complement(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (Complement((A u+ B)) = (Complement(A) n* Complement(B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(Complement((A ∪ B)), (Complement(A) ∩ Complement(B))) let asT:Π(z:Class), ((z ∈ Complement((A ∪ B))) ↔ (z ∈ (Complement(A) ∩ Complement(B)))) = let asT:Π(z:Class), ((z ∈ Complement((A ∪ B))) ↔ (z ∈ (Complement(A) ∩ Complement(B)))) = (λ(z_1:Class). let asT:((z_1 ∈ Complement((A ∪ B))) ↔ (z_1 ∈ (Complement(A) ∩ Complement(B)))) = let asT:(((z_1 ∈ Complement((A ∪ B))) → (z_1 ∈ (Complement(A) ∩ Complement(B)))) × ((z_1 ∈ (Complement(A) ∩ Complement(B))) → (z_1 ∈ Complement((A ∪ B))))) = ⟨let asT:((z_1 ∈ Complement((A ∪ B))) → (z_1 ∈ (Complement(A) ∩ Complement(B)))) = (λ(h_2:(z_1 ∈ Complement((A ∪ B)))). let asT:(z_1 ∈ (Complement(A) ∩ Complement(B))) = let asT:((z_1 ∈ Complement(A)) × (z_1 ∈ Complement(B))) = ⟨let asT:(z_1 ∈ Complement(A)) = let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = h_2 in asT), (λ(h_3:(z_1 ∈ A)). (let asT:((z_1 ∈ (A ∪ B)) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (l% h_3)))) in asT))⟩ in asT in asT, let asT:(z_1 ∈ Complement(B)) = let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = h_2 in asT), (λ(h_3:(z_1 ∈ B)). (let asT:((z_1 ∈ (A ∪ B)) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (r% h_3)))) in asT))⟩ in asT in asT⟩ in asT in asT) in asT, let asT:((z_1 ∈ (Complement(A) ∩ Complement(B))) → (z_1 ∈ Complement((A ∪ B)))) = (λ(h_4:(z_1 ∈ (Complement(A) ∩ Complement(B)))). let asT:(z_1 ∈ Complement((A ∪ B))) = let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:((z_1 ∈ Complement(A)) × (z_1 ∈ Complement(B))) = h_4 in asT) in asT), let asT:((z_1 ∈ (A ∪ B)) → 𝟘) = (λ(h_5:(z_1 ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = h_5 in asT 𝟘) (λ(h_6:(z_1 ∈ A)). (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = fst(let asT:((z_1 ∈ Complement(A)) × (z_1 ∈ Complement(B))) = h_4 in asT) in asT) in asT h_6))) (λ(h_7:(z_1 ∈ B)). (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:((z_1 ∈ Complement(A)) × (z_1 ∈ Complement(B))) = h_4 in asT) in asT) in asT h_7)))) in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-418 `thm_complement_inter` (Derived)

- **Identifier:** `thm_complement_inter` (`NBG-418`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (Complement((A ∩ B)) = (Complement(A) ∪ Complement(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (Complement((A n* B)) = (Complement(A) u+ Complement(B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(Complement((A ∩ B)), (Complement(A) ∪ Complement(B))) let asT:Π(z:Class), ((z ∈ Complement((A ∩ B))) ↔ (z ∈ (Complement(A) ∪ Complement(B)))) = let asT:Π(z:Class), ((z ∈ Complement((A ∩ B))) ↔ (z ∈ (Complement(A) ∪ Complement(B)))) = (λ(z_1:Class). let asT:((z_1 ∈ Complement((A ∩ B))) ↔ (z_1 ∈ (Complement(A) ∪ Complement(B)))) = let asT:(((z_1 ∈ Complement((A ∩ B))) → (z_1 ∈ (Complement(A) ∪ Complement(B)))) × ((z_1 ∈ (Complement(A) ∪ Complement(B))) → (z_1 ∈ Complement((A ∩ B))))) = ⟨let asT:((z_1 ∈ Complement((A ∩ B))) → (z_1 ∈ (Complement(A) ∪ Complement(B)))) = (λ(h_2:(z_1 ∈ Complement((A ∩ B)))). pst_dneg_elim((z_1 ∈ (Complement(A) ∪ Complement(B))), (λ(h_11:((z_1 ∈ (Complement(A) ∪ Complement(B))) → 𝟘)). (let asT:(((z_1 ∈ B) → 𝟘) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ B) → 𝟘) → 𝟘)) = (λ(h_15:set(z_1)). (λ(h_16:((z_1 ∈ B) → 𝟘)). (let asT:((z_1 ∈ Complement(B)) → 𝟘) = (λ(h_12:(z_1 ∈ Complement(B))). (let asT:((z_1 ∈ (Complement(A) ∪ Complement(B))) → 𝟘) = h_11 in asT let asT:(z_1 ∈ (Complement(A) ∪ Complement(B))) = (λ(C:Prop). (λ(l%:((z_1 ∈ Complement(A)) → C)). (λ(r%:((z_1 ∈ Complement(B)) → C)). (r% h_12)))) in asT)) in asT let asT:(z_1 ∈ Complement(B)) = let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = ⟨h_15, h_16⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = h_2 in asT)) in asT let asT:((z_1 ∈ B) → 𝟘) = (λ(h_17:(z_1 ∈ B)). (let asT:(((z_1 ∈ A) → 𝟘) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) → 𝟘) → 𝟘)) = (λ(h_13:set(z_1)). (λ(h_14:((z_1 ∈ A) → 𝟘)). (let asT:((z_1 ∈ Complement(A)) → 𝟘) = (λ(h_12:(z_1 ∈ Complement(A))). (let asT:((z_1 ∈ (Complement(A) ∪ Complement(B))) → 𝟘) = h_11 in asT let asT:(z_1 ∈ (Complement(A) ∪ Complement(B))) = (λ(C:Prop). (λ(l%:((z_1 ∈ Complement(A)) → C)). (λ(r%:((z_1 ∈ Complement(B)) → C)). (l% h_12)))) in asT)) in asT let asT:(z_1 ∈ Complement(A)) = let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = ⟨h_13, h_14⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = h_2 in asT)) in asT let asT:((z_1 ∈ A) → 𝟘) = (λ(h_18:(z_1 ∈ A)). (let asT:((z_1 ∈ B) → 𝟘) = (let asT:((z_1 ∈ A) → ((z_1 ∈ B) → 𝟘)) = (λ(h_3:(z_1 ∈ A)). (λ(h_4:(z_1 ∈ B)). (let asT:((z_1 ∈ (A ∩ B)) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ (A ∩ B)) = let asT:((z_1 ∈ A) × (z_1 ∈ B)) = ⟨h_3, h_4⟩ in asT in asT))) in asT h_18) in asT h_17)) in asT)) in asT)))) in asT, let asT:((z_1 ∈ (Complement(A) ∪ Complement(B))) → (z_1 ∈ Complement((A ∩ B)))) = (λ(h_19:(z_1 ∈ (Complement(A) ∪ Complement(B)))). (((let asT:Π(C:Prop), (((z_1 ∈ Complement(A)) → C) → (((z_1 ∈ Complement(B)) → C) → C)) = h_19 in asT (z_1 ∈ Complement((A ∩ B)))) (λ(h_20:(z_1 ∈ Complement(A))). let asT:(z_1 ∈ Complement((A ∩ B))) = let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = h_20 in asT), let asT:((z_1 ∈ (A ∩ B)) → 𝟘) = (λ(h_22:(z_1 ∈ (A ∩ B))). (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = h_20 in asT) in asT fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_22 in asT))) in asT⟩ in asT in asT)) (λ(h_21:(z_1 ∈ Complement(B))). let asT:(z_1 ∈ Complement((A ∩ B))) = let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = h_21 in asT), let asT:((z_1 ∈ (A ∩ B)) → 𝟘) = (λ(h_23:(z_1 ∈ (A ∩ B))). (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = h_21 in asT) in asT snd(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_23 in asT))) in asT⟩ in asT in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-419 `thm_complement_emptyset` (Derived)

- **Identifier:** `thm_complement_emptyset` (`NBG-419`, kind: `Derived`)
- **Statement (Unicode):** `(Complement(∅) = V)`
- **Statement (ASCII):** `(Complement(EmptySet) = V)`
- **Proof Term:** `(axm_extensionality(Complement(∅), V) let asT:Π(z:Class), ((z ∈ Complement(∅)) ↔ (z ∈ V)) = let asT:Π(z:Class), ((z ∈ Complement(∅)) ↔ (z ∈ V)) = (λ(z_1:Class). let asT:((z_1 ∈ Complement(∅)) ↔ (z_1 ∈ V)) = let asT:(((z_1 ∈ Complement(∅)) → (z_1 ∈ V)) × ((z_1 ∈ V) → (z_1 ∈ Complement(∅)))) = ⟨let asT:((z_1 ∈ Complement(∅)) → (z_1 ∈ V)) = (λ(h_2:(z_1 ∈ Complement(∅))). let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ ∅) → 𝟘)) = h_2 in asT), (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT) in asT, let asT:((z_1 ∈ V) → (z_1 ∈ Complement(∅))) = (λ(h_5:(z_1 ∈ V)). let asT:(z_1 ∈ Complement(∅)) = let asT:(set(z_1) × ((z_1 ∈ ∅) → 𝟘)) = ⟨fst(let asT:(set(z_1) × 𝟙) = h_5 in asT), let asT:((z_1 ∈ ∅) → 𝟘) = (λ(h_6:(z_1 ∈ ∅)). snd(let asT:(set(z_1) × 𝟘) = h_6 in asT)) in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-420 `thm_complement_universal_class` (Derived)

- **Identifier:** `thm_complement_universal_class` (`NBG-420`, kind: `Derived`)
- **Statement (Unicode):** `(Complement(V) = ∅)`
- **Statement (ASCII):** `(Complement(V) = EmptySet)`
- **Proof Term:** `(axm_extensionality(Complement(V), ∅) let asT:Π(z:Class), ((z ∈ Complement(V)) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ Complement(V)) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ Complement(V)) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ Complement(V)) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ Complement(V)))) = ⟨let asT:((z_1 ∈ Complement(V)) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ Complement(V))). let asT:(z_1 ∈ ∅) = let asT:(set(z_1) × 𝟘) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ V) → 𝟘)) = h_2 in asT), (let asT:(𝟙 → 𝟘) = (let asT:(set(z_1) → (𝟙 → 𝟘)) = (λ(h_3:set(z_1)). (λ(h_4:𝟙). (let asT:((z_1 ∈ V) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ V) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨h_3, h_4⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ V) → 𝟘)) = h_2 in asT)) in asT (λ(P:Prop). (λ(h:P). h)))⟩ in asT in asT) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ Complement(V))) = (λ(h_5:(z_1 ∈ ∅)). pst_false_elim((z_1 ∈ Complement(V)), snd(let asT:(set(z_1) × 𝟘) = h_5 in asT))) in asT⟩ in asT in asT) in asT in asT)`
- **Axioms Used:** `axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-421 `thm_difference_as_inter` (Derived)

- **Identifier:** `thm_difference_as_inter` (`NBG-421`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (Difference(A, B) = (A ∩ Complement(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (Difference(A, B) = (A n* Complement(B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(Difference(A, B), (A ∩ Complement(B))) let asT:Π(z:Class), ((z ∈ Difference(A, B)) ↔ (z ∈ (A ∩ Complement(B)))) = let asT:Π(z:Class), ((z ∈ Difference(A, B)) ↔ (z ∈ (A ∩ Complement(B)))) = (λ(z_1:Class). let asT:((z_1 ∈ Difference(A, B)) ↔ (z_1 ∈ (A ∩ Complement(B)))) = let asT:(((z_1 ∈ Difference(A, B)) → (z_1 ∈ (A ∩ Complement(B)))) × ((z_1 ∈ (A ∩ Complement(B))) → (z_1 ∈ Difference(A, B)))) = ⟨let asT:((z_1 ∈ Difference(A, B)) → (z_1 ∈ (A ∩ Complement(B)))) = (λ(h_2:(z_1 ∈ Difference(A, B))). let asT:(z_1 ∈ (A ∩ Complement(B))) = let asT:((z_1 ∈ A) × (z_1 ∈ Complement(B))) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_2 in asT) in asT), let asT:(z_1 ∈ Complement(B)) = let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_2 in asT), snd(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_2 in asT) in asT)⟩ in asT in asT⟩ in asT in asT) in asT, let asT:((z_1 ∈ (A ∩ Complement(B))) → (z_1 ∈ Difference(A, B))) = (λ(h_3:(z_1 ∈ (A ∩ Complement(B)))). let asT:(z_1 ∈ Difference(A, B)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(B))) = h_3 in asT) in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(B))) = h_3 in asT), snd(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(B))) = h_3 in asT) in asT)⟩ in asT in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-422 `thm_difference_self` (Derived)

- **Identifier:** `thm_difference_self` (`NBG-422`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (Difference(A, A) = ∅)`
- **Statement (ASCII):** `Pi(A:Class), (Difference(A, A) = EmptySet)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality(Difference(A, A), ∅) let asT:Π(z:Class), ((z ∈ Difference(A, A)) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ Difference(A, A)) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ Difference(A, A)) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ Difference(A, A)) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ Difference(A, A)))) = ⟨let asT:((z_1 ∈ Difference(A, A)) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ Difference(A, A))). pst_false_elim((z_1 ∈ ∅), (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ A) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ A) → 𝟘))) = h_2 in asT) in asT) in asT fst(let asT:((z_1 ∈ A) × ((z_1 ∈ A) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ A) → 𝟘))) = h_2 in asT) in asT)))) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ Difference(A, A))) = (λ(h_3:(z_1 ∈ ∅)). pst_false_elim((z_1 ∈ Difference(A, A)), snd(let asT:(set(z_1) × 𝟘) = h_3 in asT))) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-423 `thm_difference_union` (Derived)

- **Identifier:** `thm_difference_union` (`NBG-423`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (Difference(A, (B ∪ C)) = (Difference(A, B) ∩ Difference(A, C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (Difference(A, (B u+ C)) = (Difference(A, B) n* Difference(A, C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality(Difference(A, (B ∪ C)), (Difference(A, B) ∩ Difference(A, C))) let asT:Π(z:Class), ((z ∈ Difference(A, (B ∪ C))) ↔ (z ∈ (Difference(A, B) ∩ Difference(A, C)))) = let asT:Π(z:Class), ((z ∈ Difference(A, (B ∪ C))) ↔ (z ∈ (Difference(A, B) ∩ Difference(A, C)))) = (λ(z_1:Class). let asT:((z_1 ∈ Difference(A, (B ∪ C))) ↔ (z_1 ∈ (Difference(A, B) ∩ Difference(A, C)))) = let asT:(((z_1 ∈ Difference(A, (B ∪ C))) → (z_1 ∈ (Difference(A, B) ∩ Difference(A, C)))) × ((z_1 ∈ (Difference(A, B) ∩ Difference(A, C))) → (z_1 ∈ Difference(A, (B ∪ C))))) = ⟨let asT:((z_1 ∈ Difference(A, (B ∪ C))) → (z_1 ∈ (Difference(A, B) ∩ Difference(A, C)))) = (λ(h_2:(z_1 ∈ Difference(A, (B ∪ C)))). let asT:(z_1 ∈ (Difference(A, B) ∩ Difference(A, C))) = let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = ⟨let asT:(z_1 ∈ Difference(A, B)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT) in asT), (λ(h_3:(z_1 ∈ B)). (let asT:((z_1 ∈ (B ∪ C)) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT) in asT) in asT let asT:(z_1 ∈ (B ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ B) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (l% h_3)))) in asT))⟩ in asT in asT⟩ in asT in asT, let asT:(z_1 ∈ Difference(A, C)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT) in asT), (λ(h_3:(z_1 ∈ C)). (let asT:((z_1 ∈ (B ∪ C)) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT) in asT) in asT let asT:(z_1 ∈ (B ∪ C)) = (λ(C1:Prop). (λ(l%:((z_1 ∈ B) → C1)). (λ(r%:((z_1 ∈ C) → C1)). (r% h_3)))) in asT))⟩ in asT in asT⟩ in asT in asT⟩ in asT in asT) in asT, let asT:((z_1 ∈ (Difference(A, B) ∩ Difference(A, C))) → (z_1 ∈ Difference(A, (B ∪ C)))) = (λ(h_4:(z_1 ∈ (Difference(A, B) ∩ Difference(A, C)))). let asT:(z_1 ∈ Difference(A, (B ∪ C))) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = snd(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = h_4 in asT) in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = snd(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = h_4 in asT) in asT) in asT), let asT:((z_1 ∈ (B ∪ C)) → 𝟘) = (λ(h_5:(z_1 ∈ (B ∪ C))). (((let asT:Π(C1:Prop), (((z_1 ∈ B) → C1) → (((z_1 ∈ C) → C1) → C1)) = h_5 in asT 𝟘) (λ(h_6:(z_1 ∈ B)). (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = fst(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = h_4 in asT) in asT) in asT) in asT h_6))) (λ(h_7:(z_1 ∈ C)). (let asT:((z_1 ∈ C) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = snd(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = h_4 in asT) in asT) in asT) in asT h_7)))) in asT⟩ in asT in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-424 `thm_difference_inter` (Derived)

- **Identifier:** `thm_difference_inter` (`NBG-424`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (Difference(A, (B ∩ C)) = (Difference(A, B) ∪ Difference(A, C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (Difference(A, (B n* C)) = (Difference(A, B) u+ Difference(A, C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality(Difference(A, (B ∩ C)), (Difference(A, B) ∪ Difference(A, C))) let asT:Π(z:Class), ((z ∈ Difference(A, (B ∩ C))) ↔ (z ∈ (Difference(A, B) ∪ Difference(A, C)))) = let asT:Π(z:Class), ((z ∈ Difference(A, (B ∩ C))) ↔ (z ∈ (Difference(A, B) ∪ Difference(A, C)))) = (λ(z_1:Class). let asT:((z_1 ∈ Difference(A, (B ∩ C))) ↔ (z_1 ∈ (Difference(A, B) ∪ Difference(A, C)))) = let asT:(((z_1 ∈ Difference(A, (B ∩ C))) → (z_1 ∈ (Difference(A, B) ∪ Difference(A, C)))) × ((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → (z_1 ∈ Difference(A, (B ∩ C))))) = ⟨let asT:((z_1 ∈ Difference(A, (B ∩ C))) → (z_1 ∈ (Difference(A, B) ∪ Difference(A, C)))) = (λ(h_2:(z_1 ∈ Difference(A, (B ∩ C)))). pst_dneg_elim((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))), (λ(h_11:((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → 𝟘)). (let asT:(((z_1 ∈ C) → 𝟘) → 𝟘) = (let asT:((z_1 ∈ A) → (((z_1 ∈ C) → 𝟘) → 𝟘)) = (λ(h_19:(z_1 ∈ A)). (λ(h_20:((z_1 ∈ C) → 𝟘)). (let asT:(((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) → 𝟘)) = (λ(h_17:set(z_1)). (λ(h_18:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))). (let asT:((z_1 ∈ Difference(A, C)) → 𝟘) = (λ(h_12:(z_1 ∈ Difference(A, C))). (let asT:((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → 𝟘) = h_11 in asT let asT:(z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ Difference(A, B)) → C1)). (λ(r%:((z_1 ∈ Difference(A, C)) → C1)). (r% h_12)))) in asT)) in asT let asT:(z_1 ∈ Difference(A, C)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = ⟨h_17, h_18⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT)) in asT let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = ⟨h_19, h_20⟩ in asT in asT))) in asT fst(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT) in asT)) in asT let asT:((z_1 ∈ C) → 𝟘) = (λ(h_21:(z_1 ∈ C)). (let asT:(((z_1 ∈ B) → 𝟘) → 𝟘) = (let asT:((z_1 ∈ A) → (((z_1 ∈ B) → 𝟘) → 𝟘)) = (λ(h_15:(z_1 ∈ A)). (λ(h_16:((z_1 ∈ B) → 𝟘)). (let asT:(((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) → 𝟘)) = (λ(h_13:set(z_1)). (λ(h_14:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))). (let asT:((z_1 ∈ Difference(A, B)) → 𝟘) = (λ(h_12:(z_1 ∈ Difference(A, B))). (let asT:((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → 𝟘) = h_11 in asT let asT:(z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) = (λ(C1:Prop). (λ(l%:((z_1 ∈ Difference(A, B)) → C1)). (λ(r%:((z_1 ∈ Difference(A, C)) → C1)). (l% h_12)))) in asT)) in asT let asT:(z_1 ∈ Difference(A, B)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = ⟨h_13, h_14⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT)) in asT let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = ⟨h_15, h_16⟩ in asT in asT))) in asT fst(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT) in asT)) in asT let asT:((z_1 ∈ B) → 𝟘) = (λ(h_22:(z_1 ∈ B)). (let asT:((z_1 ∈ C) → 𝟘) = (let asT:((z_1 ∈ B) → ((z_1 ∈ C) → 𝟘)) = (λ(h_3:(z_1 ∈ B)). (λ(h_4:(z_1 ∈ C)). (let asT:((z_1 ∈ (B ∩ C)) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT) in asT) in asT let asT:(z_1 ∈ (B ∩ C)) = let asT:((z_1 ∈ B) × (z_1 ∈ C)) = ⟨h_3, h_4⟩ in asT in asT))) in asT h_22) in asT h_21)) in asT)) in asT)))) in asT, let asT:((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → (z_1 ∈ Difference(A, (B ∩ C)))) = (λ(h_23:(z_1 ∈ (Difference(A, B) ∪ Difference(A, C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ Difference(A, B)) → C1) → (((z_1 ∈ Difference(A, C)) → C1) → C1)) = h_23 in asT (z_1 ∈ Difference(A, (B ∩ C)))) (λ(h_24:(z_1 ∈ Difference(A, B))). let asT:(z_1 ∈ Difference(A, (B ∩ C))) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_24 in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_24 in asT) in asT), let asT:((z_1 ∈ (B ∩ C)) → 𝟘) = (λ(h_26:(z_1 ∈ (B ∩ C))). (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_24 in asT) in asT) in asT fst(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = h_26 in asT))) in asT⟩ in asT in asT⟩ in asT in asT)) (λ(h_25:(z_1 ∈ Difference(A, C))). let asT:(z_1 ∈ Difference(A, (B ∩ C))) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = h_25 in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = h_25 in asT) in asT), let asT:((z_1 ∈ (B ∩ C)) → 𝟘) = (λ(h_27:(z_1 ∈ (B ∩ C))). (let asT:((z_1 ∈ C) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = h_25 in asT) in asT) in asT snd(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = h_27 in asT))) in asT⟩ in asT in asT⟩ in asT in asT))) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-425 `thm_union_difference` (Derived)

- **Identifier:** `thm_union_difference` (`NBG-425`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((Difference(A, B) ∪ B) = (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((Difference(A, B) u+ B) = (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((Difference(A, B) ∪ B), (A ∪ B)) let asT:Π(z:Class), ((z ∈ (Difference(A, B) ∪ B)) ↔ (z ∈ (A ∪ B))) = let asT:Π(z:Class), ((z ∈ (Difference(A, B) ∪ B)) ↔ (z ∈ (A ∪ B))) = (λ(z_1:Class). let asT:((z_1 ∈ (Difference(A, B) ∪ B)) ↔ (z_1 ∈ (A ∪ B))) = let asT:(((z_1 ∈ (Difference(A, B) ∪ B)) → (z_1 ∈ (A ∪ B))) × ((z_1 ∈ (A ∪ B)) → (z_1 ∈ (Difference(A, B) ∪ B)))) = ⟨let asT:((z_1 ∈ (Difference(A, B) ∪ B)) → (z_1 ∈ (A ∪ B))) = (λ(h_2:(z_1 ∈ (Difference(A, B) ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ Difference(A, B)) → C) → (((z_1 ∈ B) → C) → C)) = h_2 in asT (z_1 ∈ (A ∪ B))) (λ(h_3:(z_1 ∈ Difference(A, B))). let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (l% fst(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_3 in asT) in asT))))) in asT)) (λ(h_4:(z_1 ∈ B)). let asT:(z_1 ∈ (A ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ A) → C)). (λ(r%:((z_1 ∈ B) → C)). (r% h_4)))) in asT))) in asT, let asT:((z_1 ∈ (A ∪ B)) → (z_1 ∈ (Difference(A, B) ∪ B))) = (λ(h_7:(z_1 ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = h_7 in asT (z_1 ∈ (Difference(A, B) ∪ B))) (λ(h_8:(z_1 ∈ A)). pst_dneg_elim((z_1 ∈ (Difference(A, B) ∪ B)), (λ(h_13:((z_1 ∈ (Difference(A, B) ∪ B)) → 𝟘)). (let asT:(((z_1 ∈ B) → 𝟘) → 𝟘) = (let asT:((z_1 ∈ A) → (((z_1 ∈ B) → 𝟘) → 𝟘)) = (λ(h_17:(z_1 ∈ A)). (λ(h_18:((z_1 ∈ B) → 𝟘)). (let asT:(((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) → 𝟘)) = (λ(h_15:set(z_1)). (λ(h_16:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))). (let asT:((z_1 ∈ Difference(A, B)) → 𝟘) = (λ(h_14:(z_1 ∈ Difference(A, B))). (let asT:((z_1 ∈ (Difference(A, B) ∪ B)) → 𝟘) = h_13 in asT let asT:(z_1 ∈ (Difference(A, B) ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ Difference(A, B)) → C)). (λ(r%:((z_1 ∈ B) → C)). (l% h_14)))) in asT)) in asT let asT:(z_1 ∈ Difference(A, B)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = ⟨h_15, h_16⟩ in asT in asT))) in asT let asT:set(z_1) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z_1 ∈ Y) → C)). ((k A) h_8))) in asT) in asT let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = ⟨h_17, h_18⟩ in asT in asT))) in asT h_8) in asT (λ(h_14:(z_1 ∈ B)). (let asT:((z_1 ∈ (Difference(A, B) ∪ B)) → 𝟘) = h_13 in asT let asT:(z_1 ∈ (Difference(A, B) ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ Difference(A, B)) → C)). (λ(r%:((z_1 ∈ B) → C)). (r% h_14)))) in asT))))))) (λ(h_9:(z_1 ∈ B)). let asT:(z_1 ∈ (Difference(A, B) ∪ B)) = (λ(C:Prop). (λ(l%:((z_1 ∈ Difference(A, B)) → C)). (λ(r%:((z_1 ∈ B) → C)). (r% h_9)))) in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-426 `thm_inter_difference_disjoint` (Derived)

- **Identifier:** `thm_inter_difference_disjoint` (`NBG-426`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((Difference(A, B) ∩ B) = ∅)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((Difference(A, B) n* B) = EmptySet)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((Difference(A, B) ∩ B), ∅) let asT:Π(z:Class), ((z ∈ (Difference(A, B) ∩ B)) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ (Difference(A, B) ∩ B)) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ (Difference(A, B) ∩ B)) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ (Difference(A, B) ∩ B)) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ (Difference(A, B) ∩ B)))) = ⟨let asT:((z_1 ∈ (Difference(A, B) ∩ B)) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ (Difference(A, B) ∩ B))). pst_false_elim((z_1 ∈ ∅), (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = fst(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ B)) = h_2 in asT) in asT) in asT) in asT snd(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ B)) = h_2 in asT)))) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ (Difference(A, B) ∩ B))) = (λ(h_3:(z_1 ∈ ∅)). pst_false_elim((z_1 ∈ (Difference(A, B) ∩ B)), snd(let asT:(set(z_1) × 𝟘) = h_3 in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-427 `thm_upair_comm` (Derived)

- **Identifier:** `thm_upair_comm` (`NBG-427`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ({A, B} = {B, A})`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ({A, B} = {B, A})`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality({A, B}, {B, A}) let asT:Π(z:Class), ((z ∈ {A, B}) ↔ (z ∈ {B, A})) = let asT:Π(z:Class), ((z ∈ {A, B}) ↔ (z ∈ {B, A})) = (λ(z_1:Class). let asT:((z_1 ∈ {A, B}) ↔ (z_1 ∈ {B, A})) = let asT:(((z_1 ∈ {A, B}) → (z_1 ∈ {B, A})) × ((z_1 ∈ {B, A}) → (z_1 ∈ {A, B}))) = ⟨let asT:((z_1 ∈ {A, B}) → (z_1 ∈ {B, A})) = (λ(h_2:(z_1 ∈ {A, B})). (((let asT:Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)) = snd(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = h_2 in asT) in asT (z_1 ∈ {B, A})) (λ(h_3:(z_1 = A)). let asT:(z_1 ∈ {B, A}) = let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = ⟨fst(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = h_2 in asT), let asT:Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)) = (λ(C:Prop). (λ(l%:((z_1 = B) → C)). (λ(r%:((z_1 = A) → C)). (r% h_3)))) in asT⟩ in asT in asT)) (λ(h_4:(z_1 = B)). let asT:(z_1 ∈ {B, A}) = let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = ⟨fst(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = h_2 in asT), let asT:Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)) = (λ(C:Prop). (λ(l%:((z_1 = B) → C)). (λ(r%:((z_1 = A) → C)). (l% h_4)))) in asT⟩ in asT in asT))) in asT, let asT:((z_1 ∈ {B, A}) → (z_1 ∈ {A, B})) = (λ(h_7:(z_1 ∈ {B, A})). (((let asT:Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)) = snd(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = h_7 in asT) in asT (z_1 ∈ {A, B})) (λ(h_8:(z_1 = B)). let asT:(z_1 ∈ {A, B}) = let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = ⟨fst(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = h_7 in asT), let asT:Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)) = (λ(C:Prop). (λ(l%:((z_1 = A) → C)). (λ(r%:((z_1 = B) → C)). (r% h_8)))) in asT⟩ in asT in asT)) (λ(h_9:(z_1 = A)). let asT:(z_1 ∈ {A, B}) = let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = ⟨fst(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = h_7 in asT), let asT:Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)) = (λ(C:Prop). (λ(l%:((z_1 = A) → C)). (λ(r%:((z_1 = B) → C)). (l% h_9)))) in asT⟩ in asT in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-430 `thm_subset_inter` (Derived)

- **Identifier:** `thm_subset_inter` (`NBG-430`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((C ⊆ (A ∩ B)) ↔ ((C ⊆ A) × (C ⊆ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((C c= (A n* B)) <-> ((C c= A) * (C c= B)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((C ⊆ (A ∩ B)) ↔ ((C ⊆ A) × (C ⊆ B))) = let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((C ⊆ (A ∩ B)) ↔ ((C ⊆ A) × (C ⊆ B))) = (λ(A_1:Class). let asT:Π(B:Class), Π(C:Class), ((C ⊆ (A_1 ∩ B)) ↔ ((C ⊆ A_1) × (C ⊆ B))) = (λ(B_2:Class). let asT:Π(C:Class), ((C ⊆ (A_1 ∩ B_2)) ↔ ((C ⊆ A_1) × (C ⊆ B_2))) = (λ(C_3:Class). let asT:((C_3 ⊆ (A_1 ∩ B_2)) ↔ ((C_3 ⊆ A_1) × (C_3 ⊆ B_2))) = let asT:(((C_3 ⊆ (A_1 ∩ B_2)) → ((C_3 ⊆ A_1) × (C_3 ⊆ B_2))) × (((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) → (C_3 ⊆ (A_1 ∩ B_2)))) = ⟨let asT:((C_3 ⊆ (A_1 ∩ B_2)) → ((C_3 ⊆ A_1) × (C_3 ⊆ B_2))) = (λ(h_4:(C_3 ⊆ (A_1 ∩ B_2))). let asT:((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) = let asT:((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) = ⟨let asT:(C_3 ⊆ A_1) = (λ(z_5:Class). let asT:((z_5 ∈ C_3) → (z_5 ∈ A_1)) = (λ(h_6:(z_5 ∈ C_3)). fst(let asT:((z_5 ∈ A_1) × (z_5 ∈ B_2)) = (let asT:((z_5 ∈ C_3) → (z_5 ∈ (A_1 ∩ B_2))) = (let asT:∀(z∈C_3)((z ∈ (A_1 ∩ B_2))) = h_4 in asT z_5) in asT h_6) in asT)) in asT) in asT, let asT:(C_3 ⊆ B_2) = (λ(z_7:Class). let asT:((z_7 ∈ C_3) → (z_7 ∈ B_2)) = (λ(h_8:(z_7 ∈ C_3)). snd(let asT:((z_7 ∈ A_1) × (z_7 ∈ B_2)) = (let asT:((z_7 ∈ C_3) → (z_7 ∈ (A_1 ∩ B_2))) = (let asT:∀(z∈C_3)((z ∈ (A_1 ∩ B_2))) = h_4 in asT z_7) in asT h_8) in asT)) in asT) in asT⟩ in asT in asT) in asT, let asT:(((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) → (C_3 ⊆ (A_1 ∩ B_2))) = (λ(h_9:((C_3 ⊆ A_1) × (C_3 ⊆ B_2))). let asT:(C_3 ⊆ (A_1 ∩ B_2)) = (λ(z_10:Class). let asT:((z_10 ∈ C_3) → (z_10 ∈ (A_1 ∩ B_2))) = (λ(h_11:(z_10 ∈ C_3)). let asT:(z_10 ∈ (A_1 ∩ B_2)) = let asT:((z_10 ∈ A_1) × (z_10 ∈ B_2)) = ⟨(let asT:((z_10 ∈ C_3) → (z_10 ∈ A_1)) = (let asT:∀(z∈C_3)((z ∈ A_1)) = fst(let asT:((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) = h_9 in asT) in asT z_10) in asT h_11), (let asT:((z_10 ∈ C_3) → (z_10 ∈ B_2)) = (let asT:∀(z∈C_3)((z ∈ B_2)) = snd(let asT:((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) = h_9 in asT) in asT z_10) in asT h_11)⟩ in asT in asT) in asT) in asT) in asT⟩ in asT in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-431 `thm_union_subset` (Derived)

- **Identifier:** `thm_union_subset` (`NBG-431`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (((A ∪ B) ⊆ C) ↔ ((A ⊆ C) × (B ⊆ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (((A u+ B) c= C) <-> ((A c= C) * (B c= C)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), Π(C:Class), (((A ∪ B) ⊆ C) ↔ ((A ⊆ C) × (B ⊆ C))) = let asT:Π(A:Class), Π(B:Class), Π(C:Class), (((A ∪ B) ⊆ C) ↔ ((A ⊆ C) × (B ⊆ C))) = (λ(A_1:Class). let asT:Π(B:Class), Π(C:Class), (((A_1 ∪ B) ⊆ C) ↔ ((A_1 ⊆ C) × (B ⊆ C))) = (λ(B_2:Class). let asT:Π(C:Class), (((A_1 ∪ B_2) ⊆ C) ↔ ((A_1 ⊆ C) × (B_2 ⊆ C))) = (λ(C_3:Class). let asT:(((A_1 ∪ B_2) ⊆ C_3) ↔ ((A_1 ⊆ C_3) × (B_2 ⊆ C_3))) = let asT:((((A_1 ∪ B_2) ⊆ C_3) → ((A_1 ⊆ C_3) × (B_2 ⊆ C_3))) × (((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) → ((A_1 ∪ B_2) ⊆ C_3))) = ⟨let asT:(((A_1 ∪ B_2) ⊆ C_3) → ((A_1 ⊆ C_3) × (B_2 ⊆ C_3))) = (λ(h_4:((A_1 ∪ B_2) ⊆ C_3)). let asT:((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) = let asT:((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) = ⟨let asT:(A_1 ⊆ C_3) = (λ(z_5:Class). let asT:((z_5 ∈ A_1) → (z_5 ∈ C_3)) = (λ(h_6:(z_5 ∈ A_1)). (let asT:((z_5 ∈ A_1) → (z_5 ∈ C_3)) = (λ(h_7:(z_5 ∈ A_1)). (let asT:((z_5 ∈ (A_1 ∪ B_2)) → (z_5 ∈ C_3)) = (let asT:∀(z∈(A_1 ∪ B_2))((z ∈ C_3)) = h_4 in asT z_5) in asT let asT:(z_5 ∈ (A_1 ∪ B_2)) = (λ(C:Prop). (λ(l%:((z_5 ∈ A_1) → C)). (λ(r%:((z_5 ∈ B_2) → C)). (l% h_7)))) in asT)) in asT h_6)) in asT) in asT, let asT:(B_2 ⊆ C_3) = (λ(z_8:Class). let asT:((z_8 ∈ B_2) → (z_8 ∈ C_3)) = (λ(h_9:(z_8 ∈ B_2)). (let asT:((z_8 ∈ B_2) → (z_8 ∈ C_3)) = (λ(h_10:(z_8 ∈ B_2)). (let asT:((z_8 ∈ (A_1 ∪ B_2)) → (z_8 ∈ C_3)) = (let asT:∀(z∈(A_1 ∪ B_2))((z ∈ C_3)) = h_4 in asT z_8) in asT let asT:(z_8 ∈ (A_1 ∪ B_2)) = (λ(C:Prop). (λ(l%:((z_8 ∈ A_1) → C)). (λ(r%:((z_8 ∈ B_2) → C)). (r% h_10)))) in asT)) in asT h_9)) in asT) in asT⟩ in asT in asT) in asT, let asT:(((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) → ((A_1 ∪ B_2) ⊆ C_3)) = (λ(h_11:((A_1 ⊆ C_3) × (B_2 ⊆ C_3))). let asT:((A_1 ∪ B_2) ⊆ C_3) = (λ(z_12:Class). let asT:((z_12 ∈ (A_1 ∪ B_2)) → (z_12 ∈ C_3)) = (λ(h_13:(z_12 ∈ (A_1 ∪ B_2))). (((let asT:Π(C:Prop), (((z_12 ∈ A_1) → C) → (((z_12 ∈ B_2) → C) → C)) = h_13 in asT (z_12 ∈ C_3)) (λ(h_14:(z_12 ∈ A_1)). (let asT:((z_12 ∈ A_1) → (z_12 ∈ C_3)) = (let asT:∀(z∈A_1)((z ∈ C_3)) = fst(let asT:((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) = h_11 in asT) in asT z_12) in asT h_14))) (λ(h_15:(z_12 ∈ B_2)). (let asT:((z_12 ∈ B_2) → (z_12 ∈ C_3)) = (let asT:∀(z∈B_2)((z ∈ C_3)) = snd(let asT:((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) = h_11 in asT) in asT z_12) in asT h_15)))) in asT) in asT) in asT⟩ in asT in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-432 `thm_inter_monotone` (Derived)

- **Identifier:** `thm_inter_monotone` (`NBG-432`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∩ C) ⊆ (B ∩ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A c= B) -> ((A n* C) c= (B n* C)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∩ C) ⊆ (B ∩ C))) = let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∩ C) ⊆ (B ∩ C))) = (λ(A_1:Class). let asT:Π(B:Class), Π(C:Class), ((A_1 ⊆ B) → ((A_1 ∩ C) ⊆ (B ∩ C))) = (λ(B_2:Class). let asT:Π(C:Class), ((A_1 ⊆ B_2) → ((A_1 ∩ C) ⊆ (B_2 ∩ C))) = (λ(C_3:Class). let asT:((A_1 ⊆ B_2) → ((A_1 ∩ C_3) ⊆ (B_2 ∩ C_3))) = (λ(h_4:(A_1 ⊆ B_2)). let asT:((A_1 ∩ C_3) ⊆ (B_2 ∩ C_3)) = (λ(z_5:Class). let asT:((z_5 ∈ (A_1 ∩ C_3)) → (z_5 ∈ (B_2 ∩ C_3))) = (λ(h_6:(z_5 ∈ (A_1 ∩ C_3))). let asT:(z_5 ∈ (B_2 ∩ C_3)) = let asT:((z_5 ∈ B_2) × (z_5 ∈ C_3)) = ⟨(let asT:((z_5 ∈ A_1) → (z_5 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_4 in asT z_5) in asT fst(let asT:((z_5 ∈ A_1) × (z_5 ∈ C_3)) = h_6 in asT)), snd(let asT:((z_5 ∈ A_1) × (z_5 ∈ C_3)) = h_6 in asT)⟩ in asT in asT) in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-433 `thm_union_monotone` (Derived)

- **Identifier:** `thm_union_monotone` (`NBG-433`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∪ C) ⊆ (B ∪ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A c= B) -> ((A u+ C) c= (B u+ C)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∪ C) ⊆ (B ∪ C))) = let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∪ C) ⊆ (B ∪ C))) = (λ(A_1:Class). let asT:Π(B:Class), Π(C:Class), ((A_1 ⊆ B) → ((A_1 ∪ C) ⊆ (B ∪ C))) = (λ(B_2:Class). let asT:Π(C:Class), ((A_1 ⊆ B_2) → ((A_1 ∪ C) ⊆ (B_2 ∪ C))) = (λ(C_3:Class). let asT:((A_1 ⊆ B_2) → ((A_1 ∪ C_3) ⊆ (B_2 ∪ C_3))) = (λ(h_4:(A_1 ⊆ B_2)). let asT:((A_1 ∪ C_3) ⊆ (B_2 ∪ C_3)) = (λ(z_5:Class). let asT:((z_5 ∈ (A_1 ∪ C_3)) → (z_5 ∈ (B_2 ∪ C_3))) = (λ(h_6:(z_5 ∈ (A_1 ∪ C_3))). (((let asT:Π(C:Prop), (((z_5 ∈ A_1) → C) → (((z_5 ∈ C_3) → C) → C)) = h_6 in asT (z_5 ∈ (B_2 ∪ C_3))) (λ(h_7:(z_5 ∈ A_1)). let asT:(z_5 ∈ (B_2 ∪ C_3)) = (λ(C:Prop). (λ(l%:((z_5 ∈ B_2) → C)). (λ(r%:((z_5 ∈ C_3) → C)). (l% (let asT:((z_5 ∈ A_1) → (z_5 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_4 in asT z_5) in asT h_7))))) in asT)) (λ(h_8:(z_5 ∈ C_3)). let asT:(z_5 ∈ (B_2 ∪ C_3)) = (λ(C:Prop). (λ(l%:((z_5 ∈ B_2) → C)). (λ(r%:((z_5 ∈ C_3) → C)). (r% h_8)))) in asT))) in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-434 `thm_complement_antitone` (Derived)

- **Identifier:** `thm_complement_antitone` (`NBG-434`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (Complement(B) ⊆ Complement(A)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (Complement(B) c= Complement(A)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (Complement(B) ⊆ Complement(A))) = let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (Complement(B) ⊆ Complement(A))) = (λ(A_1:Class). let asT:Π(B:Class), ((A_1 ⊆ B) → (Complement(B) ⊆ Complement(A_1))) = (λ(B_2:Class). let asT:((A_1 ⊆ B_2) → (Complement(B_2) ⊆ Complement(A_1))) = (λ(h_3:(A_1 ⊆ B_2)). let asT:(Complement(B_2) ⊆ Complement(A_1)) = (λ(z_4:Class). let asT:((z_4 ∈ Complement(B_2)) → (z_4 ∈ Complement(A_1))) = (λ(h_5:(z_4 ∈ Complement(B_2))). let asT:(z_4 ∈ Complement(A_1)) = let asT:(set(z_4) × ((z_4 ∈ A_1) → 𝟘)) = ⟨fst(let asT:(set(z_4) × ((z_4 ∈ B_2) → 𝟘)) = h_5 in asT), let asT:((z_4 ∈ A_1) → 𝟘) = (λ(h_6:(z_4 ∈ A_1)). (let asT:((z_4 ∈ B_2) → 𝟘) = snd(let asT:(set(z_4) × ((z_4 ∈ B_2) → 𝟘)) = h_5 in asT) in asT (let asT:((z_4 ∈ A_1) → (z_4 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_3 in asT z_4) in asT h_6))) in asT⟩ in asT in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-435 `thm_big_union_monotone` (Derived)

- **Identifier:** `thm_big_union_monotone` (`NBG-435`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋃(A) ⊆ ⋃(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (Union(A) c= Union(B)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋃(A) ⊆ ⋃(B))) = let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋃(A) ⊆ ⋃(B))) = (λ(A_1:Class). let asT:Π(B:Class), ((A_1 ⊆ B) → (⋃(A_1) ⊆ ⋃(B))) = (λ(B_2:Class). let asT:((A_1 ⊆ B_2) → (⋃(A_1) ⊆ ⋃(B_2))) = (λ(h_3:(A_1 ⊆ B_2)). let asT:(⋃(A_1) ⊆ ⋃(B_2)) = (λ(z_4:Class). let asT:((z_4 ∈ ⋃(A_1)) → (z_4 ∈ ⋃(B_2))) = (λ(h_5:(z_4 ∈ ⋃(A_1))). ((let asT:∃(y∈A_1)((z_4 ∈ y)) = h_5 in asT (z_4 ∈ ⋃(B_2))) (λ(y_6:Class). (λ(h_7:((y_6 ∈ A_1) × (z_4 ∈ y_6))). let asT:(z_4 ∈ ⋃(B_2)) = (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ B_2) × (z_4 ∈ y)) → C)). ((k y_6) let asT:((y_6 ∈ B_2) × (z_4 ∈ y_6)) = let asT:((y_6 ∈ B_2) × (z_4 ∈ y_6)) = ⟨(let asT:((y_6 ∈ A_1) → (y_6 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_3 in asT y_6) in asT fst(let asT:((y_6 ∈ A_1) × (z_4 ∈ y_6)) = h_7 in asT)), snd(let asT:((y_6 ∈ A_1) × (z_4 ∈ y_6)) = h_7 in asT)⟩ in asT in asT))) in asT)))) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-436 `thm_big_inter_antitone` (Derived)

- **Identifier:** `thm_big_inter_antitone` (`NBG-436`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋂(B) ⊆ ⋂(A)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (Inter(B) c= Inter(A)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋂(B) ⊆ ⋂(A))) = let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋂(B) ⊆ ⋂(A))) = (λ(A_1:Class). let asT:Π(B:Class), ((A_1 ⊆ B) → (⋂(B) ⊆ ⋂(A_1))) = (λ(B_2:Class). let asT:((A_1 ⊆ B_2) → (⋂(B_2) ⊆ ⋂(A_1))) = (λ(h_3:(A_1 ⊆ B_2)). let asT:(⋂(B_2) ⊆ ⋂(A_1)) = (λ(z_4:Class). let asT:((z_4 ∈ ⋂(B_2)) → (z_4 ∈ ⋂(A_1))) = (λ(h_5:(z_4 ∈ ⋂(B_2))). let asT:(z_4 ∈ ⋂(A_1)) = let asT:(set(z_4) × (∀(y∈A_1)((z_4 ∈ y)))) = ⟨fst(let asT:(set(z_4) × (∀(y∈B_2)((z_4 ∈ y)))) = h_5 in asT), let asT:∀(y∈A_1)((z_4 ∈ y)) = (λ(y_6:Class). let asT:((y_6 ∈ A_1) → (z_4 ∈ y_6)) = (λ(h_7:(y_6 ∈ A_1)). (let asT:((y_6 ∈ B_2) → (z_4 ∈ y_6)) = (let asT:∀(y∈B_2)((z_4 ∈ y)) = snd(let asT:(set(z_4) × (∀(y∈B_2)((z_4 ∈ y)))) = h_5 in asT) in asT y_6) in asT (let asT:((y_6 ∈ A_1) → (y_6 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_3 in asT y_6) in asT h_7))) in asT) in asT⟩ in asT in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-437 `thm_member_subset_big_union` (Derived)

- **Identifier:** `thm_member_subset_big_union` (`NBG-437`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ∀(x∈A)((x ⊆ ⋃(A)))`
- **Statement (ASCII):** `Pi(A:Class), forall(x in A)((x c= Union(A)))`
- **Proof Term:** `let asT:Π(A:Class), ∀(x∈A)((x ⊆ ⋃(A))) = let asT:Π(A:Class), ∀(x∈A)((x ⊆ ⋃(A))) = (λ(A_1:Class). let asT:∀(x∈A_1)((x ⊆ ⋃(A_1))) = (λ(x_2:Class). let asT:((x_2 ∈ A_1) → (x_2 ⊆ ⋃(A_1))) = (λ(h_3:(x_2 ∈ A_1)). let asT:(x_2 ⊆ ⋃(A_1)) = (λ(z_4:Class). let asT:((z_4 ∈ x_2) → (z_4 ∈ ⋃(A_1))) = (λ(h_5:(z_4 ∈ x_2)). let asT:(z_4 ∈ ⋃(A_1)) = (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ A_1) × (z_4 ∈ y)) → C)). ((k x_2) let asT:((x_2 ∈ A_1) × (z_4 ∈ x_2)) = let asT:((x_2 ∈ A_1) × (z_4 ∈ x_2)) = ⟨h_3, h_5⟩ in asT in asT))) in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-438 `thm_big_inter_subset_member` (Derived)

- **Identifier:** `thm_big_inter_subset_member` (`NBG-438`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ∀(x∈A)((⋂(A) ⊆ x))`
- **Statement (ASCII):** `Pi(A:Class), forall(x in A)((Inter(A) c= x))`
- **Proof Term:** `let asT:Π(A:Class), ∀(x∈A)((⋂(A) ⊆ x)) = let asT:Π(A:Class), ∀(x∈A)((⋂(A) ⊆ x)) = (λ(A_1:Class). let asT:∀(x∈A_1)((⋂(A_1) ⊆ x)) = (λ(x_2:Class). let asT:((x_2 ∈ A_1) → (⋂(A_1) ⊆ x_2)) = (λ(h_3:(x_2 ∈ A_1)). let asT:(⋂(A_1) ⊆ x_2) = (λ(z_4:Class). let asT:((z_4 ∈ ⋂(A_1)) → (z_4 ∈ x_2)) = (λ(h_5:(z_4 ∈ ⋂(A_1))). (let asT:((x_2 ∈ A_1) → (z_4 ∈ x_2)) = (let asT:∀(y∈A_1)((z_4 ∈ y)) = snd(let asT:(set(z_4) × (∀(y∈A_1)((z_4 ∈ y)))) = h_5 in asT) in asT x_2) in asT h_3)) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-439 `thm_power_monotone` (Derived)

- **Identifier:** `thm_power_monotone` (`NBG-439`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (𝒫(A) ⊆ 𝒫(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (Power(A) c= Power(B)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (𝒫(A) ⊆ 𝒫(B))) = let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (𝒫(A) ⊆ 𝒫(B))) = (λ(A_1:Class). let asT:Π(B:Class), ((A_1 ⊆ B) → (𝒫(A_1) ⊆ 𝒫(B))) = (λ(B_2:Class). let asT:((A_1 ⊆ B_2) → (𝒫(A_1) ⊆ 𝒫(B_2))) = (λ(h_3:(A_1 ⊆ B_2)). let asT:(𝒫(A_1) ⊆ 𝒫(B_2)) = (λ(z_4:Class). let asT:((z_4 ∈ 𝒫(A_1)) → (z_4 ∈ 𝒫(B_2))) = (λ(h_5:(z_4 ∈ 𝒫(A_1))). let asT:(z_4 ∈ 𝒫(B_2)) = let asT:(set(z_4) × (z_4 ⊆ B_2)) = ⟨fst(let asT:(set(z_4) × (z_4 ⊆ A_1)) = h_5 in asT), let asT:(z_4 ⊆ B_2) = (λ(z_6:Class). let asT:((z_6 ∈ z_4) → (z_6 ∈ B_2)) = (λ(h_7:(z_6 ∈ z_4)). (let asT:((z_6 ∈ A_1) → (z_6 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_3 in asT z_6) in asT (let asT:((z_6 ∈ z_4) → (z_6 ∈ A_1)) = (let asT:∀(z∈z_4)((z ∈ A_1)) = snd(let asT:(set(z_4) × (z_4 ⊆ A_1)) = h_5 in asT) in asT z_6) in asT h_7))) in asT) in asT⟩ in asT in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-440 `thm_big_union_least` (Derived)

- **Identifier:** `thm_big_union_least` (`NBG-440`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((∀(x∈A)((x ⊆ B))) → (⋃(A) ⊆ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((forall(x in A)((x c= B))) -> (Union(A) c= B))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((∀(x∈A)((x ⊆ B))) → (⋃(A) ⊆ B)) = let asT:Π(A:Class), Π(B:Class), ((∀(x∈A)((x ⊆ B))) → (⋃(A) ⊆ B)) = (λ(A_1:Class). let asT:Π(B:Class), ((∀(x∈A_1)((x ⊆ B))) → (⋃(A_1) ⊆ B)) = (λ(B_2:Class). let asT:((∀(x∈A_1)((x ⊆ B_2))) → (⋃(A_1) ⊆ B_2)) = (λ(h_3:∀(x∈A_1)((x ⊆ B_2))). let asT:(⋃(A_1) ⊆ B_2) = (λ(z_4:Class). let asT:((z_4 ∈ ⋃(A_1)) → (z_4 ∈ B_2)) = (λ(h_5:(z_4 ∈ ⋃(A_1))). ((let asT:∃(y∈A_1)((z_4 ∈ y)) = h_5 in asT (z_4 ∈ B_2)) (λ(y_6:Class). (λ(h_7:((y_6 ∈ A_1) × (z_4 ∈ y_6))). (let asT:((z_4 ∈ y_6) → (z_4 ∈ B_2)) = (let asT:∀(z∈y_6)((z ∈ B_2)) = (let asT:((y_6 ∈ A_1) → (y_6 ⊆ B_2)) = (let asT:∀(x∈A_1)((x ⊆ B_2)) = h_3 in asT y_6) in asT fst(let asT:((y_6 ∈ A_1) × (z_4 ∈ y_6)) = h_7 in asT)) in asT z_4) in asT snd(let asT:((y_6 ∈ A_1) × (z_4 ∈ y_6)) = h_7 in asT)))))) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-500 `thm_membership_induction` (Derived)

- **Identifier:** `thm_membership_induction` (`NBG-500`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(Class → Prop)), ((Π(x:Class), (set(x) → ((∀(y∈x)((P y))) → (P x)))) → Π(x:Class), (set(x) → (P x)))`
- **Statement (ASCII):** `Pi(P:(Class -> Prop)), ((Pi(x:Class), (set(x) -> ((forall(y in x)((P y))) -> (P x)))) -> Pi(x:Class), (set(x) -> (P x)))`
- **Proof Term:** `(λ(P:(Class → Prop)). (λ(H:Π(x:Class), (set(x) → ((∀(y∈x)((P y))) → (P x)))). (λ(x:Class). (λ(hs:set(x)). snd(((let asT:∀(z∈V)((z ∈ Kappa((λ(k:Class). (P k))))) = axm_regularity(Kappa((λ(k:Class). (P k))), let asT:(𝒫(Kappa((λ(k:Class). (P k)))) ⊆ Kappa((λ(k:Class). (P k)))) = (λ(z:Class). (λ(h:(z ∈ 𝒫(Kappa((λ(k:Class). (P k)))))). let asT:(z ∈ Kappa((λ(k:Class). (P k)))) = let asT:(set(z) × (P z)) = ⟨fst(h), (((H z) fst(h)) (λ(y:Class). (λ(hy:(y ∈ z)). snd(((let asT:∀(z1∈z)((z1 ∈ Kappa((λ(k:Class). (P k))))) = snd(h) in asT y) hy)))))⟩ in asT in asT)) in asT) in asT x) let asT:(x ∈ V) = let asT:(set(x) × 𝟙) = ⟨hs, (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT))))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-501 `thm_no_class_in_itself` (Derived)

- **Identifier:** `thm_no_class_in_itself` (`NBG-501`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), ((x ∈ x) → 𝟘)`
- **Statement (ASCII):** `Pi(x:Class), ((x in x) -> Void)`
- **Proof Term:** `(λ(x:Class). (λ(h:(x ∈ x)). (((thm_membership_induction((λ(w:Class). ((w ∈ w) → 𝟘)), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(((y ∈ y) → 𝟘))). (λ(e:(v ∈ v)). (((ih v) e) e)))))) x) let asT:set(x) = (λ(C:Prop). (λ(k:Π(Y:Class), ((x ∈ Y) → C)). ((k x) h))) in asT) h)))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-502 `thm_no_two_cycle` (Derived)

- **Identifier:** `thm_no_two_cycle` (`NBG-502`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), ((x ∈ y) → ((y ∈ x) → 𝟘))`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), ((x in y) -> ((y in x) -> Void))`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). (λ(h:(x ∈ y)). ((((thm_membership_induction((λ(w:Class). Π(u:Class), ((w ∈ u) → ((u ∈ w) → 𝟘))), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(Π(u:Class), ((y ∈ u) → ((u ∈ y) → 𝟘)))). (λ(u:Class). (λ(e:(v ∈ u)). (λ(f:(u ∈ v)). (((((ih u) f) v) f) e)))))))) x) let asT:set(x) = (λ(C:Prop). (λ(k:Π(Y:Class), ((x ∈ Y) → C)). ((k y) h))) in asT) y) h))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-503 `thm_no_three_cycle` (Derived)

- **Identifier:** `thm_no_three_cycle` (`NBG-503`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), Π(z:Class), ((x ∈ y) → ((y ∈ z) → ((z ∈ x) → 𝟘)))`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), Pi(z:Class), ((x in y) -> ((y in z) -> ((z in x) -> Void)))`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h:(x ∈ y)). (((((thm_membership_induction((λ(w:Class). Π(u:Class), Π(t:Class), ((w ∈ u) → ((u ∈ t) → ((t ∈ w) → 𝟘)))), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(Π(u:Class), Π(t:Class), ((y ∈ u) → ((u ∈ t) → ((t ∈ y) → 𝟘))))). (λ(u:Class). (λ(t:Class). (λ(e:(v ∈ u)). (λ(f:(u ∈ t)). (λ(g:(t ∈ v)). (((((((ih t) g) v) u) g) e) f)))))))))) x) let asT:set(x) = (λ(C:Prop). (λ(k:Π(Y:Class), ((x ∈ Y) → C)). ((k y) h))) in asT) y) z) h)))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-504 `thm_universal_class_proper` (Derived)

- **Identifier:** `thm_universal_class_proper` (`NBG-504`, kind: `Derived`)
- **Statement (Unicode):** `proper(V)`
- **Statement (ASCII):** `proper(V)`
- **Proof Term:** `let asT:proper(V) = (λ(h:set(V)). thm_no_class_in_itself(V, let asT:(V ∈ V) = let asT:(set(V) × 𝟙) = ⟨h, (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT)) in asT`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-505 `thm_minimal_member` (Derived)

- **Identifier:** `thm_minimal_member` (`NBG-505`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((∃(x:Class)((x ∈ A))) → ∃(m∈A)(∀(y∈m)(((y ∈ A) → 𝟘))))`
- **Statement (ASCII):** `Pi(A:Class), ((exists(x:Class)((x in A))) -> exists(m in A)(forall(y in m)(((y in A) -> Void))))`
- **Proof Term:** `(λ(A:Class). (λ(h:∃(x:Class)((x ∈ A))). pst_dneg_elim(∃(m∈A)(∀(y∈m)(((y ∈ A) → 𝟘))), (λ(n:((∃(m∈A)(∀(y∈m)(((y ∈ A) → 𝟘)))) → 𝟘)). ((h 𝟘) (λ(x:Class). (λ(hx:(x ∈ A)). (((thm_membership_induction((λ(w:Class). ((w ∈ A) → 𝟘)), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(((y ∈ A) → 𝟘))). (λ(e:(v ∈ A)). (n (λ(C:Prop). (λ(k:Π(m:Class), (((m ∈ A) × (∀(y∈m)(((y ∈ A) → 𝟘)))) → C)). ((k v) let asT:((v ∈ A) × (∀(y∈v)(((y ∈ A) → 𝟘)))) = ⟨e, ih⟩ in asT))))))))) x) let asT:set(x) = (λ(C:Prop). (λ(k:Π(Y:Class), ((x ∈ Y) → C)). ((k A) hx))) in asT) hx))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-510 `thm_member_of_ordinal` (Derived)

- **Identifier:** `thm_member_of_ordinal` (`NBG-510`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Ord(a) → ((b ∈ a) → Ord(b)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Ord(a) -> ((b in a) -> Ord(b)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(h:Ord(a)). (λ(k:(b ∈ a)). let asT:Ord(b) = let asT:(Tr(b) × (∀(B'∈b)(Tr(B')))) = ⟨((snd(h) b) k), (λ(B':Class). (λ(hB':(B' ∈ b)). ((snd(h) B') ((let asT:∀(z∈b)((z ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = fst(h) in asT b) k) in asT B') hB'))))⟩ in asT in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-511 `thm_ordinals_transitive` (Derived)

- **Identifier:** `thm_ordinals_transitive` (`NBG-511`, kind: `Derived`)
- **Statement (Unicode):** `Tr(On)`
- **Statement (ASCII):** `Tr(On)`
- **Proof Term:** `let asT:Tr(On) = (λ(a:Class). (λ(h:(a ∈ On)). let asT:(a ⊆ On) = (λ(b:Class). (λ(k:(b ∈ a)). let asT:(b ∈ On) = let asT:(set(b) × Ord(b)) = ⟨let asT:set(b) = (λ(C:Prop). (λ(k1:Π(Y:Class), ((b ∈ Y) → C)). ((k1 a) k))) in asT, let asT:Ord(b) = let asT:(Tr(b) × (∀(B'∈b)(Tr(B')))) = ⟨((snd(snd(h)) b) k), (λ(B':Class). (λ(hB':(B' ∈ b)). ((snd(snd(h)) B') ((let asT:∀(z∈b)((z ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = fst(snd(h)) in asT b) k) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT)) in asT)) in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-512 `thm_ordinals_is_ordinal` (Derived)

- **Identifier:** `thm_ordinals_is_ordinal` (`NBG-512`, kind: `Derived`)
- **Statement (Unicode):** `Ord(On)`
- **Statement (ASCII):** `Ord(On)`
- **Proof Term:** `let asT:Ord(On) = let asT:(Tr(On) × (∀(B∈On)(Tr(B)))) = ⟨thm_ordinals_transitive, (λ(B:Class). (λ(h:(B ∈ On)). fst(snd(h))))⟩ in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-513 `thm_ordinals_proper` (Derived)

- **Identifier:** `thm_ordinals_proper` (`NBG-513`, kind: `Derived`)
- **Statement (Unicode):** `proper(On)`
- **Statement (ASCII):** `proper(On)`
- **Proof Term:** `let asT:proper(On) = (λ(h:set(On)). thm_no_class_in_itself(On, let asT:(On ∈ On) = let asT:(set(On) × Ord(On)) = ⟨h, thm_ordinals_is_ordinal⟩ in asT in asT)) in asT`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-514 `thm_ordinal_iff_transitive_class_of_ordinals` (Derived)

- **Identifier:** `thm_ordinal_iff_transitive_class_of_ordinals` (`NBG-514`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (Ord(a) ↔ (Tr(a) × (a ⊆ On)))`
- **Statement (ASCII):** `Pi(a:Class), (Ord(a) <-> (Tr(a) * (a c= On)))`
- **Proof Term:** `(λ(a:Class). let asT:(Ord(a) ↔ (Tr(a) × (a ⊆ On))) = ⟨(λ(h:Ord(a)). let asT:(Tr(a) × (a ⊆ On)) = ⟨fst(h), let asT:(a ⊆ On) = (λ(b:Class). (λ(k:(b ∈ a)). let asT:(b ∈ On) = let asT:(set(b) × Ord(b)) = ⟨let asT:set(b) = (λ(C:Prop). (λ(k1:Π(Y:Class), ((b ∈ Y) → C)). ((k1 a) k))) in asT, let asT:Ord(b) = let asT:(Tr(b) × (∀(B'∈b)(Tr(B')))) = ⟨((snd(h) b) k), (λ(B':Class). (λ(hB':(B' ∈ b)). ((snd(h) B') ((let asT:∀(z∈b)((z ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = fst(h) in asT b) k) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT)) in asT⟩ in asT), (λ(h:(Tr(a) × (a ⊆ On))). let asT:Ord(a) = let asT:(Tr(a) × (∀(B∈a)(Tr(B)))) = ⟨fst(h), (λ(B:Class). (λ(k:(B ∈ a)). fst(snd(((let asT:∀(z∈a)((z ∈ On)) = snd(h) in asT B) k)))))⟩ in asT in asT)⟩ in asT)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-515 `thm_big_union_of_ordinals` (Derived)

- **Identifier:** `thm_big_union_of_ordinals` (`NBG-515`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((∀(y∈A)(Ord(y))) → Ord(⋃(A)))`
- **Statement (ASCII):** `Pi(A:Class), ((forall(y in A)(Ord(y))) -> Ord(Union(A)))`
- **Proof Term:** `(λ(A:Class). (λ(h:∀(y∈A)(Ord(y))). let asT:Ord(⋃(A)) = let asT:(Tr(⋃(A)) × (∀(B∈⋃(A))(Tr(B)))) = ⟨let asT:Tr(⋃(A)) = (λ(B:Class). (λ(k:(B ∈ ⋃(A))). ((let asT:∃(y∈A)((B ∈ y)) = k in asT (B ⊆ ⋃(A))) (λ(y:Class). (λ(hy:((y ∈ A) × (B ∈ y))). let asT:(B ⊆ ⋃(A)) = (λ(z:Class). (λ(hz:(z ∈ B)). let asT:(z ∈ ⋃(A)) = (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ A) × (z ∈ y)) → C)). ((k y) let asT:((y ∈ A) × (z ∈ y)) = ⟨fst(hy), ((let asT:∀(z∈B)((z ∈ y)) = ((let asT:∀(B∈y)((B ⊆ y)) = fst(((h y) fst(hy))) in asT B) snd(hy)) in asT z) hz)⟩ in asT))) in asT)) in asT))))) in asT, (λ(B:Class). (λ(k:(B ∈ ⋃(A))). ((let asT:∃(y∈A)((B ∈ y)) = k in asT Tr(B)) (λ(y:Class). (λ(hy:((y ∈ A) × (B ∈ y))). ((snd(((h y) fst(hy))) B) snd(hy)))))))⟩ in asT in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-516 `thm_big_inter_of_ordinals` (Derived)

- **Identifier:** `thm_big_inter_of_ordinals` (`NBG-516`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ∀(c∈A)(((∀(y∈A)(Ord(y))) → Ord(⋂(A))))`
- **Statement (ASCII):** `Pi(A:Class), forall(c in A)(((forall(y in A)(Ord(y))) -> Ord(Inter(A))))`
- **Proof Term:** `(λ(A:Class). (λ(c:Class). (λ(hc:(c ∈ A)). (λ(h:∀(y∈A)(Ord(y))). let asT:Ord(⋂(A)) = let asT:(Tr(⋂(A)) × (∀(B∈⋂(A))(Tr(B)))) = ⟨let asT:Tr(⋂(A)) = (λ(B:Class). (λ(k:(B ∈ ⋂(A))). let asT:(B ⊆ ⋂(A)) = (λ(z:Class). (λ(hz:(z ∈ B)). let asT:(z ∈ ⋂(A)) = let asT:(set(z) × (∀(y∈A)((z ∈ y)))) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hz))) in asT, (λ(y:Class). (λ(hy:(y ∈ A)). ((let asT:∀(z∈B)((z ∈ y)) = ((let asT:∀(B∈y)((B ⊆ y)) = fst(((h y) hy)) in asT B) ((snd(k) y) hy)) in asT z) hz)))⟩ in asT in asT)) in asT)) in asT, (λ(B:Class). (λ(k:(B ∈ ⋂(A))). ((snd(((h c) hc)) B) ((snd(k) c) hc))))⟩ in asT in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-520 `thm_ordinal_trichotomy` (Derived)

- **Identifier:** `thm_ordinal_trichotomy` (`NBG-520`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → ((a ∈ b) ∨ ((a = b) ∨ (b ∈ a)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> ((a in b) \/ ((a = b) \/ (b in a)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(h:(a ∈ On)). (λ(k:(b ∈ On)). (((((thm_membership_induction((λ(w:Class). (Ord(w) → ∀(b∈On)(((w ∈ b) ∨ ((w = b) ∨ (b ∈ w)))))), (λ(u:Class). (λ(su:set(u)). (λ(ihu:∀(y∈u)((Ord(y) → ∀(b∈On)(((y ∈ b) ∨ ((y = b) ∨ (b ∈ y))))))). (λ(ou:Ord(u)). (λ(b:Class). (λ(hb:(b ∈ On)). (((thm_membership_induction((λ(w:Class). (Ord(w) → ((u ∈ w) ∨ ((u = w) ∨ (w ∈ u))))), (λ(v:Class). (λ(sv:set(v)). (λ(ihv:∀(y∈v)((Ord(y) → ((u ∈ y) ∨ ((u = y) ∨ (y ∈ u)))))). (λ(ov:Ord(v)). pst_dneg_elim(((u ∈ v) ∨ ((u = v) ∨ (v ∈ u))), (λ(no:(((u ∈ v) ∨ ((u = v) ∨ (v ∈ u))) → 𝟘)). (no (λ(C:Prop). (λ(l%:((u ∈ v) → C)). (λ(r%:(((u = v) ∨ (v ∈ u)) → C)). (r% (λ(C:Prop). (λ(l%:((u = v) → C)). (λ(r%:((v ∈ u) → C)). (l% (axm_extensionality(u, v) (λ(x:Class). let asT:((x ∈ u) ↔ (x ∈ v)) = ⟨(λ(hx:(x ∈ u)). (((let asT:Π(C:Prop), (((x ∈ v) → C) → ((((x = v) ∨ (v ∈ x)) → C) → C)) = (((((ihu x) hx) let asT:Ord(x) = let asT:(Tr(x) × (∀(B'∈x)(Tr(B')))) = ⟨((snd(ou) x) hx), (λ(B':Class). (λ(hB':(B' ∈ x)). ((snd(ou) B') ((let asT:∀(z∈x)((z ∈ u)) = ((let asT:∀(B∈u)((B ⊆ u)) = fst(ou) in asT x) hx) in asT B') hB'))))⟩ in asT in asT) v) let asT:(v ∈ On) = let asT:(set(v) × Ord(v)) = ⟨sv, ov⟩ in asT in asT) in asT (x ∈ v)) (λ(c1:(x ∈ v)). c1)) (λ(c2:((x = v) ∨ (v ∈ x))). (((let asT:Π(C:Prop), (((x = v) → C) → (((v ∈ x) → C) → C)) = c2 in asT (x ∈ v)) (λ(c3:(x = v)). pst_false_elim((x ∈ v), ((λ(e:(v ∈ u)). (no (λ(C:Prop). (λ(l%:((u ∈ v) → C)). (λ(r%:(((u = v) ∨ (v ∈ u)) → C)). (r% (λ(C:Prop). (λ(l%:((u = v) → C)). (λ(r%:((v ∈ u) → C)). (r% e)))))))))) transport(Class, (λ(q:Class). (q ∈ u)), x, v, c3, hx))))) (λ(c4:(v ∈ x)). pst_false_elim((x ∈ v), ((λ(e:(v ∈ u)). (no (λ(C:Prop). (λ(l%:((u ∈ v) → C)). (λ(r%:(((u = v) ∨ (v ∈ u)) → C)). (r% (λ(C:Prop). (λ(l%:((u = v) → C)). (λ(r%:((v ∈ u) → C)). (r% e)))))))))) ((let asT:∀(z∈x)((z ∈ u)) = ((let asT:∀(B∈u)((B ⊆ u)) = fst(ou) in asT x) hx) in asT v) c4)))))))), (λ(hx:(x ∈ v)). (((let asT:Π(C:Prop), (((u ∈ x) → C) → ((((u = x) ∨ (x ∈ u)) → C) → C)) = (((ihv x) hx) let asT:Ord(x) = let asT:(Tr(x) × (∀(B'∈x)(Tr(B')))) = ⟨((snd(ov) x) hx), (λ(B':Class). (λ(hB':(B' ∈ x)). ((snd(ov) B') ((let asT:∀(z∈x)((z ∈ v)) = ((let asT:∀(B∈v)((B ⊆ v)) = fst(ov) in asT x) hx) in asT B') hB'))))⟩ in asT in asT) in asT (x ∈ u)) (λ(c1:(u ∈ x)). pst_false_elim((x ∈ u), ((λ(e:(u ∈ v)). (no (λ(C:Prop). (λ(l%:((u ∈ v) → C)). (λ(r%:(((u = v) ∨ (v ∈ u)) → C)). (l% e)))))) ((let asT:∀(z∈x)((z ∈ v)) = ((let asT:∀(B∈v)((B ⊆ v)) = fst(ov) in asT x) hx) in asT u) c1))))) (λ(c2:((u = x) ∨ (x ∈ u))). (((let asT:Π(C:Prop), (((u = x) → C) → (((x ∈ u) → C) → C)) = c2 in asT (x ∈ u)) (λ(c3:(u = x)). pst_false_elim((x ∈ u), ((λ(e:(u ∈ v)). (no (λ(C:Prop). (λ(l%:((u ∈ v) → C)). (λ(r%:(((u = v) ∨ (v ∈ u)) → C)). (l% e)))))) transport(Class, (λ(q:Class). (q ∈ v)), x, u, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) u) x) c3), hx))))) (λ(c4:(x ∈ u)). c4)))))⟩ in asT)))))))))))))))))) b) fst(hb)) snd(hb))))))))) a) fst(h)) snd(h)) b) k)))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_false_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-521 `thm_ordinal_subset_is_less_or_equal` (Derived)

- **Identifier:** `thm_ordinal_subset_is_less_or_equal` (`NBG-521`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → ((a ⊆ b) → ((a ∈ b) ∨ (a = b)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> ((a c= b) -> ((a in b) \/ (a = b)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(s:(a ⊆ b)). (((let asT:Π(C:Prop), (((a ∈ b) → C) → ((((a = b) ∨ (b ∈ a)) → C) → C)) = ((thm_ordinal_trichotomy(a, b) ha) hb) in asT ((a ∈ b) ∨ (a = b))) (λ(c1:(a ∈ b)). (λ(C:Prop). (λ(l%:((a ∈ b) → C)). (λ(r%:((a = b) → C)). (l% c1)))))) (λ(c2:((a = b) ∨ (b ∈ a))). (((let asT:Π(C:Prop), (((a = b) → C) → (((b ∈ a) → C) → C)) = c2 in asT ((a ∈ b) ∨ (a = b))) (λ(c3:(a = b)). (λ(C:Prop). (λ(l%:((a ∈ b) → C)). (λ(r%:((a = b) → C)). (r% c3)))))) (λ(c4:(b ∈ a)). pst_false_elim(((a ∈ b) ∨ (a = b)), thm_no_class_in_itself(b, ((let asT:∀(z∈a)((z ∈ b)) = s in asT b) c4))))))))))))`
- **Axioms Used:** `pst_false_elim, pst_dneg_elim, axm_extensionality, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-522 `thm_ordinals_comparable_by_inclusion` (Derived)

- **Identifier:** `thm_ordinals_comparable_by_inclusion` (`NBG-522`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → ((a ⊆ b) ∨ (b ∈ a))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> ((a c= b) \/ (b in a))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (((let asT:Π(C:Prop), (((a ∈ b) → C) → ((((a = b) ∨ (b ∈ a)) → C) → C)) = ((thm_ordinal_trichotomy(a, b) ha) hb) in asT ((a ⊆ b) ∨ (b ∈ a))) (λ(c1:(a ∈ b)). (λ(C:Prop). (λ(l%:((a ⊆ b) → C)). (λ(r%:((b ∈ a) → C)). (l% ((let asT:∀(B∈b)((B ⊆ b)) = fst(snd(hb)) in asT a) c1))))))) (λ(c2:((a = b) ∨ (b ∈ a))). (((let asT:Π(C:Prop), (((a = b) → C) → (((b ∈ a) → C) → C)) = c2 in asT ((a ⊆ b) ∨ (b ∈ a))) (λ(c3:(a = b)). (λ(C:Prop). (λ(l%:((a ⊆ b) → C)). (λ(r%:((b ∈ a) → C)). (l% transport(Class, (λ(q:Class). (a ⊆ q)), a, b, c3, let asT:(a ⊆ a) = (λ(z:Class). (λ(hz:(z ∈ a)). hz)) in asT))))))) (λ(c4:(b ∈ a)). (λ(C:Prop). (λ(l%:((a ⊆ b) → C)). (λ(r%:((b ∈ a) → C)). (r% c4))))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_false_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-523 `thm_least_ordinal` (Derived)

- **Identifier:** `thm_least_ordinal` (`NBG-523`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ⊆ On) → ((∃(x:Class)((x ∈ A))) → ∃(m∈A)(∀(y∈A)((m ⊆ y)))))`
- **Statement (ASCII):** `Pi(A:Class), ((A c= On) -> ((exists(x:Class)((x in A))) -> exists(m in A)(forall(y in A)((m c= y)))))`
- **Proof Term:** `(λ(A:Class). (λ(s:(A ⊆ On)). (λ(h:∃(x:Class)((x ∈ A))). ((thm_minimal_member(A, h) ∃(m∈A)(∀(y∈A)((m ⊆ y)))) (λ(m:Class). (λ(hm:((m ∈ A) × (∀(y∈m)(((y ∈ A) → 𝟘))))). (λ(C:Prop). (λ(k:Π(m:Class), (((m ∈ A) × (∀(y∈A)((m ⊆ y)))) → C)). ((k m) let asT:((m ∈ A) × (∀(y∈A)((m ⊆ y)))) = ⟨fst(hm), (λ(y:Class). (λ(hy:(y ∈ A)). (((let asT:Π(C:Prop), (((m ⊆ y) → C) → (((y ∈ m) → C) → C)) = ((thm_ordinals_comparable_by_inclusion(m, y) ((let asT:∀(z∈A)((z ∈ On)) = s in asT m) fst(hm))) ((let asT:∀(z∈A)((z ∈ On)) = s in asT y) hy)) in asT (m ⊆ y)) (λ(l:(m ⊆ y)). l)) (λ(r:(y ∈ m)). pst_false_elim((m ⊆ y), (((snd(hm) y) r) hy))))))⟩ in asT)))))))))`
- **Axioms Used:** `pst_false_elim, pst_dneg_elim, axm_regularity, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-524 `thm_transfinite_induction` (Derived)

- **Identifier:** `thm_transfinite_induction` (`NBG-524`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(Class → Prop)), ((∀(a∈On)(((∀(b∈a)((P b))) → (P a)))) → ∀(a∈On)((P a)))`
- **Statement (ASCII):** `Pi(P:(Class -> Prop)), ((forall(a in On)(((forall(b in a)((P b))) -> (P a)))) -> forall(a in On)((P a)))`
- **Proof Term:** `(λ(P:(Class → Prop)). (λ(H:∀(a∈On)(((∀(b∈a)((P b))) → (P a)))). (λ(a:Class). (λ(h:(a ∈ On)). (((thm_membership_induction((λ(w:Class). ((w ∈ On) → (P w))), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(((y ∈ On) → (P y)))). (λ(o:(v ∈ On)). (((H v) o) (λ(b:Class). (λ(hb:(b ∈ v)). (((ih b) hb) let asT:(b ∈ On) = let asT:(set(b) × Ord(b)) = ⟨let asT:set(b) = (λ(C:Prop). (λ(k:Π(Y:Class), ((b ∈ Y) → C)). ((k v) hb))) in asT, let asT:Ord(b) = let asT:(Tr(b) × (∀(B'∈b)(Tr(B')))) = ⟨((snd(snd(o)) b) hb), (λ(B':Class). (λ(hB':(B' ∈ b)). ((snd(snd(o)) B') ((let asT:∀(z∈b)((z ∈ v)) = ((let asT:∀(B∈v)((B ⊆ v)) = fst(snd(o)) in asT b) hb) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT))))))))) a) fst(h)) h)))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-525 `thm_ordinal_class_is_ordinal_or_on` (Derived)

- **Identifier:** `thm_ordinal_class_is_ordinal_or_on` (`NBG-525`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (Ord(a) → ((a ∈ On) ∨ (a = On)))`
- **Statement (ASCII):** `Pi(a:Class), (Ord(a) -> ((a in On) \/ (a = On)))`
- **Proof Term:** `(λ(a:Class). (λ(o:Ord(a)). pst_dneg_elim(((a ∈ On) ∨ (a = On)), (λ(n:(((a ∈ On) ∨ (a = On)) → 𝟘)). (n (λ(C:Prop). (λ(l%:((a ∈ On) → C)). (λ(r%:((a = On) → C)). (r% (axm_extensionality(a, On) (λ(x:Class). let asT:((x ∈ a) ↔ (x ∈ On)) = ⟨((λ(x:Class). (λ(hx:(x ∈ a)). let asT:(x ∈ On) = let asT:(set(x) × Ord(x)) = ⟨let asT:set(x) = (λ(C:Prop). (λ(k:Π(Y:Class), ((x ∈ Y) → C)). ((k a) hx))) in asT, let asT:Ord(x) = let asT:(Tr(x) × (∀(B'∈x)(Tr(B')))) = ⟨((snd(o) x) hx), (λ(B':Class). (λ(hB':(B' ∈ x)). ((snd(o) B') ((let asT:∀(z∈x)((z ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = fst(o) in asT x) hx) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT)) x), (λ(hx:(x ∈ On)). pst_dneg_elim((x ∈ a), (λ(q:((x ∈ a) → 𝟘)). ((λ(e:(a ∈ On)). (n (λ(C:Prop). (λ(l%:((a ∈ On) → C)). (λ(r%:((a = On) → C)). (l% e)))))) let asT:(a ∈ On) = let asT:(set(a) × Ord(a)) = ⟨(axm_heredity(a, x) let asT:((a ⊆ x) × set(x)) = ⟨let asT:(a ⊆ x) = (λ(z:Class). (λ(hz:(z ∈ a)). (((let asT:Π(C:Prop), (((z ∈ x) → C) → ((((z = x) ∨ (x ∈ z)) → C) → C)) = ((thm_ordinal_trichotomy(z, x) let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k a) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(o) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(o) B') ((let asT:∀(z1∈z)((z1 ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = fst(o) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT) hx) in asT (z ∈ x)) (λ(c1:(z ∈ x)). c1)) (λ(c2:((z = x) ∨ (x ∈ z))). (((let asT:Π(C:Prop), (((z = x) → C) → (((x ∈ z) → C) → C)) = c2 in asT (z ∈ x)) (λ(c3:(z = x)). pst_false_elim((z ∈ x), (q transport(Class, (λ(p:Class). (p ∈ a)), z, x, c3, hz))))) (λ(c4:(x ∈ z)). pst_false_elim((z ∈ x), (q ((let asT:∀(z1∈z)((z1 ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = fst(o) in asT z) hz) in asT x) c4))))))))) in asT, fst(hx)⟩ in asT), o⟩ in asT in asT))))⟩ in asT)))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_heredity, pst_false_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-530 `thm_member_of_successor` (Derived)

- **Identifier:** `thm_member_of_successor` (`NBG-530`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set(a) → (a ∈ SuccOrd(a)))`
- **Statement (ASCII):** `Pi(a:Class), (set(a) -> (a in SuccOrd(a)))`
- **Proof Term:** `(λ(a:Class). (λ(h:set(a)). let asT:(a ∈ SuccOrd(a)) = let asT:((a ∈ a) ∨ (set(a) × (a = a))) = (λ(C:Prop). (λ(l%:((a ∈ a) → C)). (λ(r%:((set(a) × (a = a)) → C)). (r% let asT:(set(a) × (a = a)) = ⟨h, refl(a)⟩ in asT)))) in asT in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-531 `thm_successor_not_equal` (Derived)

- **Identifier:** `thm_successor_not_equal` (`NBG-531`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set(a) → ((SuccOrd(a) = a) → 𝟘))`
- **Statement (ASCII):** `Pi(a:Class), (set(a) -> ((SuccOrd(a) = a) -> Void))`
- **Proof Term:** `(λ(a:Class). (λ(h:set(a)). (λ(e:(SuccOrd(a) = a)). thm_no_class_in_itself(a, transport(Class, (λ(q:Class). (a ∈ q)), SuccOrd(a), a, e, let asT:(a ∈ SuccOrd(a)) = let asT:((a ∈ a) ∨ (set(a) × (a = a))) = (λ(C:Prop). (λ(l%:((a ∈ a) → C)). (λ(r%:((set(a) × (a = a)) → C)). (r% let asT:(set(a) × (a = a)) = ⟨h, refl(a)⟩ in asT)))) in asT in asT)))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-532 `thm_successor_injective` (Derived)

- **Identifier:** `thm_successor_injective` (`NBG-532`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (set(a) → (set(b) → ((SuccOrd(a) = SuccOrd(b)) → (a = b))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (set(a) -> (set(b) -> ((SuccOrd(a) = SuccOrd(b)) -> (a = b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:set(a)). (λ(hb:set(b)). (λ(e:(SuccOrd(a) = SuccOrd(b))). (((let asT:Π(C:Prop), (((a ∈ b) → C) → (((set(b) × (a = b)) → C) → C)) = let asT:((a ∈ b) ∨ (set(b) × (a = b))) = transport(Class, (λ(q:Class). (a ∈ q)), SuccOrd(a), SuccOrd(b), e, let asT:(a ∈ SuccOrd(a)) = let asT:((a ∈ a) ∨ (set(a) × (a = a))) = (λ(C:Prop). (λ(l%:((a ∈ a) → C)). (λ(r%:((set(a) × (a = a)) → C)). (r% let asT:(set(a) × (a = a)) = ⟨ha, refl(a)⟩ in asT)))) in asT in asT) in asT in asT (a = b)) (λ(s1:(a ∈ b)). (((let asT:Π(C:Prop), (((b ∈ a) → C) → (((set(a) × (b = a)) → C) → C)) = let asT:((b ∈ a) ∨ (set(a) × (b = a))) = transport(Class, (λ(q:Class). (b ∈ q)), SuccOrd(b), SuccOrd(a), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) SuccOrd(a)) SuccOrd(b)) e), let asT:(b ∈ SuccOrd(b)) = let asT:((b ∈ b) ∨ (set(b) × (b = b))) = (λ(C:Prop). (λ(l%:((b ∈ b) → C)). (λ(r%:((set(b) × (b = b)) → C)). (r% let asT:(set(b) × (b = b)) = ⟨hb, refl(b)⟩ in asT)))) in asT in asT) in asT in asT (a = b)) (λ(t1:(b ∈ a)). pst_false_elim((a = b), ((thm_no_two_cycle(b, a) t1) s1)))) (λ(t2:(set(a) × (b = a))). ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) a) snd(t2)))))) (λ(s2:(set(b) × (a = b))). snd(s2))))))))`
- **Axioms Used:** `pst_false_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-533 `thm_successor_least` (Derived)

- **Identifier:** `thm_successor_least` (`NBG-533`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Ord(b) → ((a ∈ b) → (SuccOrd(a) ⊆ b)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Ord(b) -> ((a in b) -> (SuccOrd(a) c= b)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(o:Ord(b)). (λ(h:(a ∈ b)). let asT:(SuccOrd(a) ⊆ b) = (λ(z:Class). (λ(hz:(z ∈ SuccOrd(a))). (((let asT:Π(C:Prop), (((z ∈ a) → C) → (((set(a) × (z = a)) → C) → C)) = let asT:((z ∈ a) ∨ (set(a) × (z = a))) = hz in asT in asT (z ∈ b)) (λ(s1:(z ∈ a)). ((let asT:∀(z∈a)((z ∈ b)) = ((let asT:∀(B∈b)((B ⊆ b)) = fst(o) in asT a) h) in asT z) s1))) (λ(s2:(set(a) × (z = a))). transport(Class, (λ(q:Class). (q ∈ b)), a, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) a) snd(s2)), h))))) in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-534 `thm_successor_is_ordinal` (Derived)

- **Identifier:** `thm_successor_is_ordinal` (`NBG-534`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((SuccOrd(a) ∈ On))`
- **Statement (ASCII):** `forall(a in On)((SuccOrd(a) in On))`
- **Proof Term:** `(λ(a:Class). (λ(h:(a ∈ On)). let asT:(SuccOrd(a) ∈ On) = let asT:(set(SuccOrd(a)) × Ord(SuccOrd(a))) = ⟨pst_ord_succ_set(a, fst(h)), pst_ord_succ_ord(a, let asT:(set(a) × Ord(a)) = ⟨fst(h), snd(h)⟩ in asT)⟩ in asT in asT))`
- **Axioms Used:** `pst_ord_succ_set, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-535 `thm_successor_monotone` (Derived)

- **Identifier:** `thm_successor_monotone` (`NBG-535`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), ∀(b∈On)(((a ∈ b) → (SuccOrd(a) ∈ SuccOrd(b))))`
- **Statement (ASCII):** `Pi(a:Class), forall(b in On)(((a in b) -> (SuccOrd(a) in SuccOrd(b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(hb:(b ∈ On)). (λ(h:(a ∈ b)). (((let asT:Π(C:Prop), (((SuccOrd(a) ∈ b) → C) → (((SuccOrd(a) = b) → C) → C)) = (((thm_ordinal_subset_is_less_or_equal(SuccOrd(a), b) let asT:(SuccOrd(a) ∈ On) = let asT:(set(SuccOrd(a)) × Ord(SuccOrd(a))) = ⟨pst_ord_succ_set(a, fst(let asT:(a ∈ On) = let asT:(set(a) × Ord(a)) = ⟨let asT:set(a) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k b) h))) in asT, let asT:Ord(a) = let asT:(Tr(a) × (∀(B'∈a)(Tr(B')))) = ⟨((snd(snd(hb)) a) h), (λ(B':Class). (λ(hB':(B' ∈ a)). ((snd(snd(hb)) B') ((let asT:∀(z∈a)((z ∈ b)) = ((let asT:∀(B∈b)((B ⊆ b)) = fst(snd(hb)) in asT a) h) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT)), pst_ord_succ_ord(a, let asT:(set(a) × Ord(a)) = ⟨fst(let asT:(a ∈ On) = let asT:(set(a) × Ord(a)) = ⟨let asT:set(a) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k b) h))) in asT, let asT:Ord(a) = let asT:(Tr(a) × (∀(B'∈a)(Tr(B')))) = ⟨((snd(snd(hb)) a) h), (λ(B':Class). (λ(hB':(B' ∈ a)). ((snd(snd(hb)) B') ((let asT:∀(z∈a)((z ∈ b)) = ((let asT:∀(B∈b)((B ⊆ b)) = fst(snd(hb)) in asT a) h) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT), snd(let asT:(a ∈ On) = let asT:(set(a) × Ord(a)) = ⟨let asT:set(a) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k b) h))) in asT, let asT:Ord(a) = let asT:(Tr(a) × (∀(B'∈a)(Tr(B')))) = ⟨((snd(snd(hb)) a) h), (λ(B':Class). (λ(hB':(B' ∈ a)). ((snd(snd(hb)) B') ((let asT:∀(z∈a)((z ∈ b)) = ((let asT:∀(B∈b)((B ⊆ b)) = fst(snd(hb)) in asT a) h) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT)⟩ in asT)⟩ in asT in asT) hb) ((thm_successor_least(a, b) snd(hb)) h)) in asT (SuccOrd(a) ∈ SuccOrd(b))) (λ(l:(SuccOrd(a) ∈ b)). let asT:(SuccOrd(a) ∈ SuccOrd(b)) = let asT:((SuccOrd(a) ∈ b) ∨ (set(b) × (SuccOrd(a) = b))) = (λ(C:Prop). (λ(l%:((SuccOrd(a) ∈ b) → C)). (λ(r%:((set(b) × (SuccOrd(a) = b)) → C)). (l% l)))) in asT in asT)) (λ(e:(SuccOrd(a) = b)). transport(Class, (λ(q:Class). (q ∈ SuccOrd(b))), b, SuccOrd(a), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) SuccOrd(a)) b) e), let asT:(b ∈ SuccOrd(b)) = let asT:((b ∈ b) ∨ (set(b) × (b = b))) = (λ(C:Prop). (λ(l%:((b ∈ b) → C)). (λ(r%:((set(b) × (b = b)) → C)). (r% let asT:(set(b) × (b = b)) = ⟨fst(hb), refl(b)⟩ in asT)))) in asT in asT)))))))`
- **Axioms Used:** `pst_ord_succ_set, pst_ord_succ_ord, pst_false_elim, pst_dneg_elim, axm_extensionality, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-536 `thm_union_of_successor` (Derived)

- **Identifier:** `thm_union_of_successor` (`NBG-536`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set(a) → (Tr(a) → (⋃(SuccOrd(a)) = a)))`
- **Statement (ASCII):** `Pi(a:Class), (set(a) -> (Tr(a) -> (Union(SuccOrd(a)) = a)))`
- **Proof Term:** `(λ(a:Class). (λ(hs:set(a)). (λ(ta:Tr(a)). (axm_extensionality(⋃(SuccOrd(a)), a) (λ(z:Class). let asT:((z ∈ ⋃(SuccOrd(a))) ↔ (z ∈ a)) = ⟨(λ(h:(z ∈ ⋃(SuccOrd(a)))). ((let asT:∃(y∈SuccOrd(a))((z ∈ y)) = h in asT (z ∈ a)) (λ(y:Class). (λ(hy:((y ∈ SuccOrd(a)) × (z ∈ y))). (((let asT:Π(C:Prop), (((y ∈ a) → C) → (((set(a) × (y = a)) → C) → C)) = let asT:((y ∈ a) ∨ (set(a) × (y = a))) = fst(hy) in asT in asT (z ∈ a)) (λ(s1:(y ∈ a)). ((let asT:∀(z∈y)((z ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = ta in asT y) s1) in asT z) snd(hy)))) (λ(s2:(set(a) × (y = a))). transport(Class, (λ(q:Class). (z ∈ q)), y, a, snd(s2), snd(hy)))))))), (λ(h:(z ∈ a)). let asT:(z ∈ ⋃(SuccOrd(a))) = (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ SuccOrd(a)) × (z ∈ y)) → C)). ((k a) let asT:((a ∈ SuccOrd(a)) × (z ∈ a)) = ⟨let asT:(a ∈ SuccOrd(a)) = let asT:((a ∈ a) ∨ (set(a) × (a = a))) = (λ(C:Prop). (λ(l%:((a ∈ a) → C)). (λ(r%:((set(a) × (a = a)) → C)). (r% let asT:(set(a) × (a = a)) = ⟨hs, refl(a)⟩ in asT)))) in asT in asT, h⟩ in asT))) in asT)⟩ in asT)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-537 `thm_ordinal_successor_or_limit` (Derived)

- **Identifier:** `thm_ordinal_successor_or_limit` (`NBG-537`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)(((∃(b∈a)((a = SuccOrd(b)))) ∨ LimitOrd(a)))`
- **Statement (ASCII):** `forall(a in On)(((exists(b in a)((a = SuccOrd(b)))) \/ LimitOrd(a)))`
- **Proof Term:** `(λ(a:Class). (λ(h:(a ∈ On)). pst_dneg_elim(((∃(b∈a)((a = SuccOrd(b)))) ∨ LimitOrd(a)), (λ(n:(((∃(b∈a)((a = SuccOrd(b)))) ∨ LimitOrd(a)) → 𝟘)). (n (λ(C:Prop). (λ(l%:((∃(b∈a)((a = SuccOrd(b)))) → C)). (λ(r%:(LimitOrd(a) → C)). (r% let asT:LimitOrd(a) = let asT:(Ord(a) × (∀(b∈a)((SuccOrd(b) ∈ a)))) = ⟨snd(h), (λ(b:Class). (λ(hb:(b ∈ a)). (((let asT:Π(C:Prop), (((SuccOrd(b) ∈ a) → C) → (((SuccOrd(b) = a) → C) → C)) = (((thm_ordinal_subset_is_less_or_equal(SuccOrd(b), a) let asT:(SuccOrd(b) ∈ On) = let asT:(set(SuccOrd(b)) × Ord(SuccOrd(b))) = ⟨pst_ord_succ_set(b, fst(let asT:(b ∈ On) = let asT:(set(b) × Ord(b)) = ⟨let asT:set(b) = (λ(C:Prop). (λ(k:Π(Y:Class), ((b ∈ Y) → C)). ((k a) hb))) in asT, let asT:Ord(b) = let asT:(Tr(b) × (∀(B'∈b)(Tr(B')))) = ⟨((snd(snd(h)) b) hb), (λ(B':Class). (λ(hB':(B' ∈ b)). ((snd(snd(h)) B') ((let asT:∀(z∈b)((z ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = fst(snd(h)) in asT b) hb) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT)), pst_ord_succ_ord(b, let asT:(set(b) × Ord(b)) = ⟨fst(let asT:(b ∈ On) = let asT:(set(b) × Ord(b)) = ⟨let asT:set(b) = (λ(C:Prop). (λ(k:Π(Y:Class), ((b ∈ Y) → C)). ((k a) hb))) in asT, let asT:Ord(b) = let asT:(Tr(b) × (∀(B'∈b)(Tr(B')))) = ⟨((snd(snd(h)) b) hb), (λ(B':Class). (λ(hB':(B' ∈ b)). ((snd(snd(h)) B') ((let asT:∀(z∈b)((z ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = fst(snd(h)) in asT b) hb) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT), snd(let asT:(b ∈ On) = let asT:(set(b) × Ord(b)) = ⟨let asT:set(b) = (λ(C:Prop). (λ(k:Π(Y:Class), ((b ∈ Y) → C)). ((k a) hb))) in asT, let asT:Ord(b) = let asT:(Tr(b) × (∀(B'∈b)(Tr(B')))) = ⟨((snd(snd(h)) b) hb), (λ(B':Class). (λ(hB':(B' ∈ b)). ((snd(snd(h)) B') ((let asT:∀(z∈b)((z ∈ a)) = ((let asT:∀(B∈a)((B ⊆ a)) = fst(snd(h)) in asT b) hb) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT)⟩ in asT)⟩ in asT in asT) h) ((thm_successor_least(b, a) snd(h)) hb)) in asT (SuccOrd(b) ∈ a)) (λ(l:(SuccOrd(b) ∈ a)). l)) (λ(e:(SuccOrd(b) = a)). pst_false_elim((SuccOrd(b) ∈ a), (n (λ(C:Prop). (λ(l%:((∃(b∈a)((a = SuccOrd(b)))) → C)). (λ(r%:(LimitOrd(a) → C)). (l% (λ(C:Prop). (λ(k:Π(b:Class), (((b ∈ a) × (a = SuccOrd(b))) → C)). ((k b) let asT:((b ∈ a) × (a = SuccOrd(b))) = ⟨hb, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) SuccOrd(b)) a) e)⟩ in asT)))))))))))))⟩ in asT in asT)))))))))`
- **Axioms Used:** `pst_dneg_elim, pst_ord_succ_set, pst_ord_succ_ord, pst_false_elim, axm_extensionality, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-540 `thm_relation_graph_edge` (Derived)

- **Identifier:** `thm_relation_graph_edge` (`NBG-540`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(R:(Class → (Class → Prop))), Π(s:Class), Π(t:Class), ((DOPair(s, t) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) ↔ ((s ∈ A) × ((t ∈ B) × ((R s) t))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(R:(Class -> (Class -> Prop))), Pi(s:Class), Pi(t:Class), ((DOPair(s, t) in Kappa((fun (p:Class). exists(x in A)(exists(y in B)(((p = DOPair(x, y)) * ((R x) y))))))) <-> ((s in A) * ((t in B) * ((R s) t))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(R:(Class → (Class → Prop))). (λ(s:Class). (λ(t:Class). let asT:((DOPair(s, t) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) ↔ ((s ∈ A) × ((t ∈ B) × ((R s) t)))) = ⟨(λ(h:(DOPair(s, t) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))). ((let asT:∃(x∈A)(∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))) = snd(let asT:(set(DOPair(s, t)) × (∃(x∈A)(∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))))) = h in asT) in asT ((s ∈ A) × ((t ∈ B) × ((R s) t)))) (λ(x:Class). (λ(hx:((x ∈ A) × (∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))))). ((snd(hx) ((s ∈ A) × ((t ∈ B) × ((R s) t)))) (λ(y:Class). (λ(hy:((y ∈ B) × ((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))). let asT:((s ∈ A) × ((t ∈ B) × ((R s) t))) = ⟨transport(Class, (λ(q:Class). (q ∈ A)), x, s, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) s) x) fst((((thm_dunaev_pair_injectivity(s, t) x) y) fst(snd(hy))))), fst(hx)), let asT:((t ∈ B) × ((R s) t)) = ⟨transport(Class, (λ(q:Class). (q ∈ B)), y, t, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) t) y) snd((((thm_dunaev_pair_injectivity(s, t) x) y) fst(snd(hy))))), fst(hy)), transport(Class, (λ(q:Class). ((R s) q)), y, t, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) t) y) snd((((thm_dunaev_pair_injectivity(s, t) x) y) fst(snd(hy))))), transport(Class, (λ(q:Class). ((R q) y)), x, s, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) s) x) fst((((thm_dunaev_pair_injectivity(s, t) x) y) fst(snd(hy))))), snd(snd(hy))))⟩ in asT⟩ in asT))))))), (λ(h:((s ∈ A) × ((t ∈ B) × ((R s) t)))). let asT:(DOPair(s, t) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) = let asT:(set(DOPair(s, t)) × (∃(x∈A)(∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))))) = ⟨(thm_dunaev_pair_set(s, t) let asT:(set(s) × set(t)) = ⟨let asT:set(s) = (λ(C:Prop). (λ(k:Π(Y:Class), ((s ∈ Y) → C)). ((k A) fst(h)))) in asT, let asT:set(t) = (λ(C:Prop). (λ(k:Π(Y:Class), ((t ∈ Y) → C)). ((k B) fst(snd(h))))) in asT⟩ in asT), (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ A) × (∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y))))) → C)). ((k s) let asT:((s ∈ A) × (∃(y∈B)(((DOPair(s, t) = DOPair(s, y)) × ((R s) y))))) = ⟨fst(h), (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ B) × ((DOPair(s, t) = DOPair(s, y)) × ((R s) y))) → C)). ((k t) let asT:((t ∈ B) × ((DOPair(s, t) = DOPair(s, t)) × ((R s) t))) = ⟨fst(snd(h)), let asT:((DOPair(s, t) = DOPair(s, t)) × ((R s) t)) = ⟨refl(DOPair(s, t)), snd(snd(h))⟩ in asT⟩ in asT)))⟩ in asT)))⟩ in asT in asT)⟩ in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-584 `thm_rel_converse_edge` (Derived)

- **Identifier:** `thm_rel_converse_edge` (`NBG-584`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(s:Class), Π(t:Class), (set(s) → (set(t) → ((DOPair(s, t) ∈ RelConverse(R)) ↔ (DOPair(t, s) ∈ R))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(s:Class), Pi(t:Class), (set(s) -> (set(t) -> ((DOPair(s, t) in RelConverse(R)) <-> (DOPair(t, s) in R))))`
- **Proof Term:** `(λ(R:Class). (λ(s:Class). (λ(t:Class). (λ(hs:set(s)). (λ(ht:set(t)). let asT:((DOPair(s, t) ∈ RelConverse(R)) ↔ (DOPair(t, s) ∈ R)) = ⟨(λ(h:(DOPair(s, t) ∈ RelConverse(R))). ((snd(let asT:(set(DOPair(s, t)) × (∃(x:Class)(∃(y:Class)(((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R)))))) = h in asT) (DOPair(t, s) ∈ R)) (λ(x:Class). (λ(hx:∃(y:Class)(((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R)))). ((hx (DOPair(t, s) ∈ R)) (λ(y:Class). (λ(hy:((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R))). transport(Class, (λ(q:Class). (DOPair(t, q) ∈ R)), x, s, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) s) x) fst((((thm_dunaev_pair_injectivity(s, t) x) y) fst(hy)))), transport(Class, (λ(q:Class). (DOPair(q, x) ∈ R)), y, t, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) t) y) snd((((thm_dunaev_pair_injectivity(s, t) x) y) fst(hy)))), snd(hy)))))))))), (λ(h:(DOPair(t, s) ∈ R)). let asT:(DOPair(s, t) ∈ RelConverse(R)) = let asT:(set(DOPair(s, t)) × (∃(x:Class)(∃(y:Class)(((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R)))))) = ⟨(thm_dunaev_pair_set(s, t) let asT:(set(s) × set(t)) = ⟨hs, ht⟩ in asT), (λ(C:Prop). (λ(k:Π(x:Class), ((∃(y:Class)(((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R)))) → C)). ((k s) (λ(C:Prop). (λ(k:Π(y:Class), (((DOPair(s, t) = DOPair(s, y)) × (DOPair(y, s) ∈ R)) → C)). ((k t) let asT:((DOPair(s, t) = DOPair(s, t)) × (DOPair(t, s) ∈ R)) = ⟨refl(DOPair(s, t)), h⟩ in asT))))))⟩ in asT in asT)⟩ in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-106 `thm_dunaev_rel_inverse_involutive` (Derived)

- **Identifier:** `thm_dunaev_rel_inverse_involutive` (`NBG-106`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(s:Class), Π(t:Class), (set(s) → (set(t) → ((DOPair(s, t) ∈ RelConverse(RelConverse(R))) ↔ (DOPair(s, t) ∈ R))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(s:Class), Pi(t:Class), (set(s) -> (set(t) -> ((DOPair(s, t) in RelConverse(RelConverse(R))) <-> (DOPair(s, t) in R))))`
- **Proof Term:** `(λ(R:Class). (λ(s:Class). (λ(t:Class). (λ(hs:set(s)). (λ(ht:set(t)). let asT:((DOPair(s, t) ∈ RelConverse(RelConverse(R))) ↔ (DOPair(s, t) ∈ R)) = ⟨(λ(h:(DOPair(s, t) ∈ RelConverse(RelConverse(R)))). (fst((((thm_rel_converse_edge(R, t) s) ht) hs)) (fst((((thm_rel_converse_edge(RelConverse(R), s) t) hs) ht)) h))), (λ(h:(DOPair(s, t) ∈ R)). (snd((((thm_rel_converse_edge(RelConverse(R), s) t) hs) ht)) (snd((((thm_rel_converse_edge(R, t) s) ht) hs)) h)))⟩ in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-541 `thm_card_less_eq_by_relation` (Derived)

- **Identifier:** `thm_card_less_eq_by_relation` (`NBG-541`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(R:(Class → (Class → Prop))), ((∀(x∈A)(∃(y∈B)(((R x) y)))) → ((Π(x:Class), AtMostOne((λ(y:Class). ((R x) y)))) → ((Π(y:Class), AtMostOne((λ(x:Class). ((R x) y)))) → (A ≼ B))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(R:(Class -> (Class -> Prop))), ((forall(x in A)(exists(y in B)(((R x) y)))) -> ((Pi(x:Class), AtMostOne((fun (y:Class). ((R x) y)))) -> ((Pi(y:Class), AtMostOne((fun (x:Class). ((R x) y)))) -> (A <= B))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(R:(Class → (Class → Prop))). (λ(total:∀(x∈A)(∃(y∈B)(((R x) y)))). (λ(single:Π(x:Class), AtMostOne((λ(y:Class). ((R x) y)))). (λ(injective:Π(y:Class), AtMostOne((λ(x:Class). ((R x) y)))). let asT:(A ≼ B) = (λ(C:Prop). (λ(k:Π(G:Class), (((G : A → B) × Injective(G)) → C)). ((k Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) let asT:((Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))) : A → B) × Injective(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))) = ⟨let asT:(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))) : A → B) = let asT:(function(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) × ((∀(p∈Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))))))) = ⟨let asT:function(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) = (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(e:((DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) × (DOPair(x, z) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))))). ((((let asT:Π(x1:Class), Π(u:Class), (((R x) x1) → (((R x) u) → (x1 = u))) = (single x) in asT y) z) snd(snd((fst((((thm_relation_graph_edge(A, B) R) x) y)) fst(e))))) snd(snd((fst((((thm_relation_graph_edge(A, B) R) x) z)) snd(e))))))))) in asT, let asT:((∀(p∈Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))))))) = ⟨(λ(p:Class). (λ(hp:(p ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))). ((let asT:∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))) = snd(let asT:(set(p) × (∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))) = hp in asT) in asT ∃(x∈A)(∃(y∈B)((p = DOPair(x, y))))) (λ(x:Class). (λ(hx:((x ∈ A) × (∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))). (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ A) × (∃(y∈B)((p = DOPair(x, y))))) → C)). ((k x) let asT:((x ∈ A) × (∃(y∈B)((p = DOPair(x, y))))) = ⟨fst(hx), ((snd(hx) ∃(y∈B)((p = DOPair(x, y)))) (λ(y:Class). (λ(hy:((y ∈ B) × ((p = DOPair(x, y)) × ((R x) y)))). (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ B) × (p = DOPair(x, y))) → C)). ((k y) let asT:((y ∈ B) × (p = DOPair(x, y))) = ⟨fst(hy), fst(snd(hy))⟩ in asT))))))⟩ in asT)))))))), (λ(x:Class). (λ(hx:(x ∈ A)). ((((total x) hx) ∃(y∈B)((DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))))) (λ(y:Class). (λ(hy:((y ∈ B) × ((R x) y))). (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ B) × (DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))) → C)). ((k y) let asT:((y ∈ B) × (DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))) = ⟨fst(hy), (snd((((thm_relation_graph_edge(A, B) R) x) y)) let asT:((x ∈ A) × ((y ∈ B) × ((R x) y))) = ⟨hx, hy⟩ in asT)⟩ in asT))))))))⟩ in asT⟩ in asT in asT, let asT:Injective(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) = (λ(y:Class). let asT:AtMostOne((λ(x:Class). (DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))))) = (λ(x:Class). (λ(u:Class). (λ(e:(DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))). (λ(f:(DOPair(u, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))). ((((let asT:Π(x:Class), Π(u:Class), (((R x) y) → (((R u) y) → (x = u))) = (injective y) in asT x) u) snd(snd((fst((((thm_relation_graph_edge(A, B) R) x) y)) e)))) snd(snd((fst((((thm_relation_graph_edge(A, B) R) u) y)) f)))))))) in asT) in asT⟩ in asT))) in asT))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-542 `thm_subclass_implies_card_less_eq` (Derived)

- **Identifier:** `thm_subclass_implies_card_less_eq` (`NBG-542`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (A ≼ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (A <= B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(s:(A ⊆ B)). ((((thm_card_less_eq_by_relation(A, B) (λ(v:Class). (λ(w:Class). (v = w)))) (λ(x:Class). (λ(hx:(x ∈ A)). (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ B) × (x = y)) → C)). ((k x) let asT:((x ∈ B) × (x = x)) = ⟨((let asT:∀(z∈A)((z ∈ B)) = s in asT x) hx), refl(x)⟩ in asT)))))) (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(e:(x = y)). (λ(f:(x = z)). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) y) x) z) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) x) y) e)) f))))))) (λ(y:Class). (λ(x:Class). (λ(u:Class). (λ(e:(x = y)). (λ(f:(u = y)). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) y) u) e) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) u) y) f)))))))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-543 `thm_card_less_eq_reflexive` (Derived)

- **Identifier:** `thm_card_less_eq_reflexive` (`NBG-543`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (A ≼ A)`
- **Statement (ASCII):** `Pi(A:Class), (A <= A)`
- **Proof Term:** `(λ(A:Class). (thm_subclass_implies_card_less_eq(A, A) let asT:(A ⊆ A) = (λ(z:Class). (λ(hz:(z ∈ A)). hz)) in asT))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-544 `thm_empty_class_card_less_eq` (Derived)

- **Identifier:** `thm_empty_class_card_less_eq` (`NBG-544`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (∅ ≼ A)`
- **Statement (ASCII):** `Pi(A:Class), (EmptySet <= A)`
- **Proof Term:** `(λ(A:Class). (thm_subclass_implies_card_less_eq(∅, A) thm_emptyset_subset_all(A)))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-545 `thm_class_card_less_eq_universal_class` (Derived)

- **Identifier:** `thm_class_card_less_eq_universal_class` (`NBG-545`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (A ≼ V)`
- **Statement (ASCII):** `Pi(A:Class), (A <= V)`
- **Proof Term:** `(λ(A:Class). (thm_subclass_implies_card_less_eq(A, V) let asT:(A ⊆ V) = (λ(z:Class). (λ(hz:(z ∈ A)). let asT:(z ∈ V) = let asT:(set(z) × 𝟙) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) hz))) in asT, (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT)) in asT))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-546 `thm_card_less_eq_transitive` (Derived)

- **Identifier:** `thm_card_less_eq_transitive` (`NBG-546`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ≼ B) → ((B ≼ C) → (A ≼ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A <= B) -> ((B <= C) -> (A <= C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(h:(A ≼ B)). (λ(k:(B ≼ C)). ((let asT:∃(f:Class)(((f : A → B) × Injective(f))) = h in asT (A ≼ C)) (λ(f:Class). (λ(mf:((f : A → B) × Injective(f))). ((let asT:∃(g:Class)(((g : B → C) × Injective(g))) = k in asT (A ≼ C)) (λ(g:Class). (λ(mg:((g : B → C) × Injective(g))). ((((thm_card_less_eq_by_relation(A, C) (λ(v:Class). (λ(w:Class). ∃(m:Class)(((DOPair(v, m) ∈ f) × (DOPair(m, w) ∈ g)))))) (λ(x:Class). (λ(hx:(x ∈ A)). ((((snd(snd(let asT:(function(f) × ((∀(p∈f)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ f)))))) = fst(mf) in asT)) x) hx) ∃(z∈C)(∃(m:Class)(((DOPair(x, m) ∈ f) × (DOPair(m, z) ∈ g))))) (λ(y:Class). (λ(hy:((y ∈ B) × (DOPair(x, y) ∈ f))). ((((snd(snd(let asT:(function(g) × ((∀(p∈g)(∃(x∈B)(∃(y∈C)((p = DOPair(x, y)))))) × (∀(x∈B)(∃(y∈C)((DOPair(x, y) ∈ g)))))) = fst(mg) in asT)) y) fst(hy)) ∃(z∈C)(∃(m:Class)(((DOPair(x, m) ∈ f) × (DOPair(m, z) ∈ g))))) (λ(z:Class). (λ(hz:((z ∈ C) × (DOPair(y, z) ∈ g))). (λ(C1:Prop). (λ(k:Π(z:Class), (((z ∈ C) × (∃(m:Class)(((DOPair(x, m) ∈ f) × (DOPair(m, z) ∈ g))))) → C1)). ((k z) let asT:((z ∈ C) × (∃(m:Class)(((DOPair(x, m) ∈ f) × (DOPair(m, z) ∈ g))))) = ⟨fst(hz), (λ(C:Prop). (λ(k:Π(m:Class), (((DOPair(x, m) ∈ f) × (DOPair(m, z) ∈ g)) → C)). ((k y) let asT:((DOPair(x, y) ∈ f) × (DOPair(y, z) ∈ g)) = ⟨snd(hy), snd(hz)⟩ in asT)))⟩ in asT)))))))))))) (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(e:∃(m:Class)(((DOPair(x, m) ∈ f) × (DOPair(m, y) ∈ g)))). (λ(e':∃(m:Class)(((DOPair(x, m) ∈ f) × (DOPair(m, z) ∈ g)))). ((e (y = z)) (λ(m:Class). (λ(hm:((DOPair(x, m) ∈ f) × (DOPair(m, y) ∈ g))). ((e' (y = z)) (λ(n:Class). (λ(hn:((DOPair(x, n) ∈ f) × (DOPair(n, z) ∈ g))). ((((let asT:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ g) × (DOPair(x, z) ∈ g)) → (y = z)) = fst(let asT:(function(g) × ((∀(p∈g)(∃(x∈B)(∃(y∈C)((p = DOPair(x, y)))))) × (∀(x∈B)(∃(y∈C)((DOPair(x, y) ∈ g)))))) = fst(mg) in asT) in asT n) y) z) let asT:((DOPair(n, y) ∈ g) × (DOPair(n, z) ∈ g)) = ⟨transport(Class, (λ(q:Class). (DOPair(q, y) ∈ g)), m, n, ((((let asT:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ f) × (DOPair(x, z) ∈ f)) → (y = z)) = fst(let asT:(function(f) × ((∀(p∈f)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ f)))))) = fst(mf) in asT) in asT x) m) n) let asT:((DOPair(x, m) ∈ f) × (DOPair(x, n) ∈ f)) = ⟨fst(hm), fst(hn)⟩ in asT), snd(hm)), snd(hn)⟩ in asT))))))))))))) (λ(y:Class). (λ(x:Class). (λ(u:Class). (λ(e:∃(m:Class)(((DOPair(x, m) ∈ f) × (DOPair(m, y) ∈ g)))). (λ(e':∃(m:Class)(((DOPair(u, m) ∈ f) × (DOPair(m, y) ∈ g)))). ((e (x = u)) (λ(m:Class). (λ(hm:((DOPair(x, m) ∈ f) × (DOPair(m, y) ∈ g))). ((e' (x = u)) (λ(n:Class). (λ(hn:((DOPair(u, n) ∈ f) × (DOPair(n, y) ∈ g))). (((((let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))) = snd(mf) in asT n) x) u) transport(Class, (λ(q:Class). (DOPair(x, q) ∈ f)), m, n, (((((let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ g) → ((DOPair(u, y) ∈ g) → (x = u))) = snd(mg) in asT y) m) n) snd(hm)) snd(hn)), fst(hm))) fst(hn)))))))))))))))))))))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-547 `thm_card_less_then_less_eq` (Derived)

- **Identifier:** `thm_card_less_then_less_eq` (`NBG-547`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ≺ B) → ((B ≼ C) → (A ≺ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A < B) -> ((B <= C) -> (A < C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(h:(A ≺ B)). (λ(k:(B ≼ C)). let asT:(A ≺ C) = (λ(e:(C ≼ A)). (let asT:((B ≼ A) → 𝟘) = h in asT (((thm_card_less_eq_transitive(B, C) A) k) e))) in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-548 `thm_card_less_eq_then_less` (Derived)

- **Identifier:** `thm_card_less_eq_then_less` (`NBG-548`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ≼ B) → ((B ≺ C) → (A ≺ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A <= B) -> ((B < C) -> (A < C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(h:(A ≼ B)). (λ(k:(B ≺ C)). let asT:(A ≺ C) = (λ(e:(C ≼ A)). (let asT:((C ≼ B) → 𝟘) = k in asT (((thm_card_less_eq_transitive(C, A) B) e) h))) in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-550 `thm_power_not_card_less_eq` (Derived)

- **Identifier:** `thm_power_not_card_less_eq` (`NBG-550`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (set(A) → ((𝒫(A) ≼ A) → 𝟘))`
- **Statement (ASCII):** `Pi(A:Class), (set(A) -> ((Power(A) <= A) -> Void))`
- **Proof Term:** `(λ(A:Class). (λ(hs:set(A)). (λ(h:(𝒫(A) ≼ A)). ((let asT:∃(f:Class)(((f : 𝒫(A) → A) × Injective(f))) = h in asT 𝟘) (λ(f:Class). (λ(mf:((f : 𝒫(A) → A) × Injective(f))). ((((snd(snd(let asT:(function(f) × ((∀(p∈f)(∃(x∈𝒫(A))(∃(y∈A)((p = DOPair(x, y)))))) × (∀(x∈𝒫(A))(∃(y∈A)((DOPair(x, y) ∈ f)))))) = fst(mf) in asT)) Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) let asT:(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ∈ 𝒫(A)) = let asT:(set(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) × (Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ⊆ A)) = ⟨(axm_heredity(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), A) let asT:((Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ⊆ A) × set(A)) = ⟨let asT:(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ⊆ A) = (λ(z:Class). (λ(hz:(z ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))))). fst(snd(let asT:(set(z) × ((z ∈ A) × (∃(w:Class)(((DOPair(w, z) ∈ f) × ((z ∈ w) → 𝟘)))))) = hz in asT)))) in asT, hs⟩ in asT), let asT:(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ⊆ A) = (λ(z:Class). (λ(hz:(z ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))))). fst(snd(let asT:(set(z) × ((z ∈ A) × (∃(w:Class)(((DOPair(w, z) ∈ f) × ((z ∈ w) → 𝟘)))))) = hz in asT)))) in asT⟩ in asT in asT) 𝟘) (λ(d:Class). (λ(hd:((d ∈ A) × (DOPair(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), d) ∈ f))). ((λ(e:(d ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))))). ((snd(snd(let asT:(set(d) × ((d ∈ A) × (∃(w:Class)(((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘)))))) = e in asT)) 𝟘) (λ(w:Class). (λ(hw:((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘))). (snd(hw) transport(Class, (λ(q:Class). (d ∈ q)), Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), w, (((((let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))) = snd(mf) in asT d) Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) w) snd(hd)) fst(hw)), e)))))) let asT:(d ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) = let asT:(set(d) × ((d ∈ A) × (∃(w:Class)(((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘)))))) = ⟨let asT:set(d) = (λ(C:Prop). (λ(k:Π(Y:Class), ((d ∈ Y) → C)). ((k A) fst(hd)))) in asT, let asT:((d ∈ A) × (∃(w:Class)(((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘))))) = ⟨fst(hd), (λ(C:Prop). (λ(k:Π(w:Class), (((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘)) → C)). ((k Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) let asT:((DOPair(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), d) ∈ f) × ((d ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) → 𝟘)) = ⟨snd(hd), (λ(e:(d ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))))). ((snd(snd(let asT:(set(d) × ((d ∈ A) × (∃(w:Class)(((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘)))))) = e in asT)) 𝟘) (λ(w:Class). (λ(hw:((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘))). (snd(hw) transport(Class, (λ(q:Class). (d ∈ q)), Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), w, (((((let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))) = snd(mf) in asT d) Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) w) snd(hd)) fst(hw)), e))))))⟩ in asT)))⟩ in asT⟩ in asT in asT))))))))))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-551 `thm_set_card_less_than_power` (Derived)

- **Identifier:** `thm_set_card_less_than_power` (`NBG-551`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (set(A) → (A ≺ 𝒫(A)))`
- **Statement (ASCII):** `Pi(A:Class), (set(A) -> (A < Power(A)))`
- **Proof Term:** `(λ(A:Class). (λ(hs:set(A)). let asT:(A ≺ 𝒫(A)) = thm_power_not_card_less_eq(A, hs) in asT))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-552 `thm_set_less_than_universal_class` (Derived)

- **Identifier:** `thm_set_less_than_universal_class` (`NBG-552`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (set(A) → (A ≺ V))`
- **Statement (ASCII):** `Pi(A:Class), (set(A) -> (A < V))`
- **Proof Term:** `(λ(A:Class). (λ(hs:set(A)). (((thm_card_less_then_less_eq(A, 𝒫(A)) V) thm_set_card_less_than_power(A, hs)) thm_class_card_less_eq_universal_class(𝒫(A)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-553 `thm_universe_not_card_less_eq_member` (Derived)

- **Identifier:** `thm_universe_not_card_less_eq_member` (`NBG-553`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), (class-preuniverse(U) → ((a ∈ U) → ((U ≼ a) → 𝟘)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), (class-preuniverse(U) -> ((a in U) -> ((U <= a) -> Void)))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(pre:class-preuniverse(U)). (λ(ha:(a ∈ U)). (λ(h:(U ≼ a)). (thm_power_not_card_less_eq(a, let asT:set(a) = (λ(C:Prop). (λ(k:Π(Y:Class), ((a ∈ Y) → C)). ((k U) ha))) in asT) (((thm_card_less_eq_transitive(𝒫(a), U) a) (thm_subclass_implies_card_less_eq(𝒫(a), U) ((let asT:∀(B∈U)((B ⊆ U)) = fst(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = pre in asT) in asT 𝒫(a)) ((let asT:∀(B∈U)((𝒫(B) ∈ U)) = fst(snd(snd(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = pre in asT))) in asT a) ha)))) h)))))))`
- **Axioms Used:** `axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-554 `thm_universe_inter_on_is_ordinal` (Derived)

- **Identifier:** `thm_universe_inter_on_is_ordinal` (`NBG-554`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (Tr(U) → Ord((U ∩ On)))`
- **Statement (ASCII):** `Pi(U:Class), (Tr(U) -> Ord((U n* On)))`
- **Proof Term:** `(λ(U:Class). (λ(t:Tr(U)). let asT:Ord((U ∩ On)) = let asT:(Tr((U ∩ On)) × (∀(B∈(U ∩ On))(Tr(B)))) = ⟨let asT:Tr((U ∩ On)) = (λ(B:Class). (λ(k:(B ∈ (U ∩ On))). let asT:(B ⊆ (U ∩ On)) = (λ(z:Class). (λ(hz:(z ∈ B)). let asT:(z ∈ (U ∩ On)) = let asT:((z ∈ U) × (z ∈ On)) = ⟨((let asT:∀(z∈B)((z ∈ U)) = ((let asT:∀(B∈U)((B ⊆ U)) = t in asT B) fst(let asT:((B ∈ U) × (B ∈ On)) = k in asT)) in asT z) hz), let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(snd(snd(let asT:((B ∈ U) × (B ∈ On)) = k in asT))) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(snd(snd(let asT:((B ∈ U) × (B ∈ On)) = k in asT))) B') ((let asT:∀(z1∈z)((z1 ∈ B)) = ((let asT:∀(B1∈B)((B1 ⊆ B)) = fst(snd(snd(let asT:((B ∈ U) × (B ∈ On)) = k in asT))) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT⟩ in asT in asT)) in asT)) in asT, (λ(B:Class). (λ(k:(B ∈ (U ∩ On))). fst(snd(snd(let asT:((B ∈ U) × (B ∈ On)) = k in asT)))))⟩ in asT in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-555 `thm_universe_inter_on_not_member` (Derived)

- **Identifier:** `thm_universe_inter_on_not_member` (`NBG-555`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (Tr(U) → (((U ∩ On) ∈ U) → 𝟘))`
- **Statement (ASCII):** `Pi(U:Class), (Tr(U) -> (((U n* On) in U) -> Void))`
- **Proof Term:** `(λ(U:Class). (λ(t:Tr(U)). (λ(h:((U ∩ On) ∈ U)). thm_no_class_in_itself((U ∩ On), let asT:((U ∩ On) ∈ (U ∩ On)) = let asT:(((U ∩ On) ∈ U) × ((U ∩ On) ∈ On)) = ⟨h, let asT:((U ∩ On) ∈ On) = let asT:(set((U ∩ On)) × Ord((U ∩ On))) = ⟨let asT:set((U ∩ On)) = (λ(C:Prop). (λ(k:Π(Y:Class), (((U ∩ On) ∈ Y) → C)). ((k U) h))) in asT, thm_universe_inter_on_is_ordinal(U, t)⟩ in asT in asT⟩ in asT in asT))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-556 `thm_universe_card_less_eq_its_ordinals` (Derived)

- **Identifier:** `thm_universe_card_less_eq_its_ordinals` (`NBG-556`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) → (U ≼ (U ∩ On)))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) -> (U <= (U n* On)))`
- **Proof Term:** `(λ(U:Class). (λ(pre:class-preuniverse(U)). pst_dneg_elim((U ≼ (U ∩ On)), (λ(n:((U ≼ (U ∩ On)) → 𝟘)). ((fst(((let asT:Π(B:Class), ((B ⊆ U) → ((((B ∈ U) → 𝟘) → ((B ≺ U) → 𝟘)) × (((B ≺ U) → 𝟘) → ((B ∈ U) → 𝟘)))) = snd(snd(snd(snd(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = pre in asT)))) in asT (U ∩ On)) let asT:((U ∩ On) ⊆ U) = (λ(z:Class). (λ(hz:(z ∈ (U ∩ On))). fst(let asT:((z ∈ U) × (z ∈ On)) = hz in asT))) in asT)) thm_universe_inter_on_not_member(U, fst(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = pre in asT))) let asT:((U ∩ On) ≺ U) = n in asT)))))`
- **Axioms Used:** `pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-557 `thm_ordinals_not_card_less_eq_ordinal` (Derived)

- **Identifier:** `thm_ordinals_not_card_less_eq_ordinal` (`NBG-557`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)(((On ≼ a) → 𝟘))`
- **Statement (ASCII):** `forall(a in On)(((On <= a) -> Void))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). (λ(h:(On ≼ a)). ((axm_tarski_universes(a, fst(ha)) 𝟘) (λ(U:Class). (λ(hU:(universe(U) × (a ∈ U))). (((thm_universe_not_card_less_eq_member(U, a) snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = fst(hU) in asT) in asT)) snd(hU)) (((thm_card_less_eq_transitive(U, (U ∩ On)) a) thm_universe_card_less_eq_its_ordinals(U, snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = fst(hU) in asT) in asT))) (((thm_card_less_eq_transitive((U ∩ On), On) a) (thm_subclass_implies_card_less_eq((U ∩ On), On) let asT:((U ∩ On) ⊆ On) = (λ(z:Class). (λ(hz:(z ∈ (U ∩ On))). snd(let asT:((z ∈ U) × (z ∈ On)) = hz in asT))) in asT)) h)))))))))`
- **Axioms Used:** `axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-558 `thm_set_card_less_eq_some_ordinal` (Derived)

- **Identifier:** `thm_set_card_less_eq_some_ordinal` (`NBG-558`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), (set(K) → ∃(a∈On)((K ≼ a)))`
- **Statement (ASCII):** `Pi(K:Class), (set(K) -> exists(a in On)((K <= a)))`
- **Proof Term:** `(λ(K:Class). (λ(hs:set(K)). ((axm_tarski_universes(K, hs) ∃(a∈On)((K ≼ a))) (λ(U:Class). (λ(hU:(universe(U) × (K ∈ U))). (λ(C:Prop). (λ(k:Π(a:Class), (((a ∈ On) × (K ≼ a)) → C)). ((k (U ∩ On)) let asT:(((U ∩ On) ∈ On) × (K ≼ (U ∩ On))) = ⟨let asT:((U ∩ On) ∈ On) = let asT:(set((U ∩ On)) × Ord((U ∩ On))) = ⟨(axm_heredity((U ∩ On), U) let asT:(((U ∩ On) ⊆ U) × set(U)) = ⟨let asT:((U ∩ On) ⊆ U) = (λ(z:Class). (λ(hz:(z ∈ (U ∩ On))). fst(let asT:((z ∈ U) × (z ∈ On)) = hz in asT))) in asT, snd(let asT:(class-universe(U) × set(U)) = fst(hU) in asT)⟩ in asT), thm_universe_inter_on_is_ordinal(U, fst(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = fst(hU) in asT) in asT) in asT))⟩ in asT in asT, (((thm_card_less_eq_transitive(K, U) (U ∩ On)) (thm_subclass_implies_card_less_eq(K, U) ((let asT:∀(B∈U)((B ⊆ U)) = fst(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = fst(hU) in asT) in asT) in asT) in asT K) snd(hU)))) thm_universe_card_less_eq_its_ordinals(U, snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = fst(hU) in asT) in asT)))⟩ in asT))))))))`
- **Axioms Used:** `axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-560 `thm_cardinality_without_ordinal_bound` (Derived)

- **Identifier:** `thm_cardinality_without_ordinal_bound` (`NBG-560`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ((∀(a∈On)(((K ≼ a) → 𝟘))) → (CardOf(K) = On))`
- **Statement (ASCII):** `Pi(K:Class), ((forall(a in On)(((K <= a) -> Void))) -> (CardOf(K) = On))`
- **Proof Term:** `(λ(K:Class). (λ(no:∀(a∈On)(((K ≼ a) → 𝟘))). (axm_extensionality(CardOf(K), On) (λ(z:Class). let asT:((z ∈ CardOf(K)) ↔ (z ∈ On)) = ⟨(λ(hz:(z ∈ CardOf(K))). fst(let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))))) = hz in asT)), (λ(hz:(z ∈ On)). let asT:(z ∈ CardOf(K)) = let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))))) = ⟨hz, let asT:(set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y)))) = ⟨fst(hz), (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(K ≼ y)). pst_false_elim((z ∈ y), (((no y) hy) le)))) fst(snd(let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = hb in asT))) snd(snd(let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = hb in asT)))))⟩ in asT⟩ in asT in asT)⟩ in asT))))`
- **Axioms Used:** `axm_extensionality, pst_false_elim`
- **Definitions Used:** `(none)`

### NBG-561 `thm_cardinality_of_ordinals` (Derived)

- **Identifier:** `thm_cardinality_of_ordinals` (`NBG-561`, kind: `Derived`)
- **Statement (Unicode):** `(CardOf(On) = On)`
- **Statement (ASCII):** `(CardOf(On) = On)`
- **Proof Term:** `thm_cardinality_without_ordinal_bound(On, thm_ordinals_not_card_less_eq_ordinal)`
- **Axioms Used:** `axm_extensionality, pst_false_elim, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-562 `thm_cardinality_of_universal_class` (Derived)

- **Identifier:** `thm_cardinality_of_universal_class` (`NBG-562`, kind: `Derived`)
- **Statement (Unicode):** `(CardOf(V) = On)`
- **Statement (ASCII):** `(CardOf(V) = On)`
- **Proof Term:** `thm_cardinality_without_ordinal_bound(V, (λ(a:Class). (λ(ha:(a ∈ On)). let asT:((V ≼ a) → 𝟘) = thm_set_less_than_universal_class(a, fst(ha)) in asT)))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-563 `thm_ordinals_is_cardinal` (Derived)

- **Identifier:** `thm_ordinals_is_cardinal` (`NBG-563`, kind: `Derived`)
- **Statement (Unicode):** `Card(On)`
- **Statement (ASCII):** `Card(On)`
- **Proof Term:** `let asT:Card(On) = (λ(C:Prop). (λ(k:Π(K:Class), ((CardOf(K) = On) → C)). ((k On) thm_cardinality_of_ordinals))) in asT`
- **Axioms Used:** `axm_extensionality, pst_false_elim, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-564 `thm_cardinality_is_ordinal` (Derived)

- **Identifier:** `thm_cardinality_is_ordinal` (`NBG-564`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), Ord(CardOf(K))`
- **Statement (ASCII):** `Pi(K:Class), Ord(CardOf(K))`
- **Proof Term:** `(λ(K:Class). let asT:Ord(CardOf(K)) = let asT:(Tr(CardOf(K)) × (∀(B∈CardOf(K))(Tr(B)))) = ⟨let asT:Tr(CardOf(K)) = (λ(B:Class). (λ(k:(B ∈ CardOf(K))). let asT:(B ⊆ CardOf(K)) = (λ(z:Class). (λ(hz:(z ∈ B)). let asT:(z ∈ CardOf(K)) = let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))))) = ⟨let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(snd(fst(let asT:((B ∈ On) × (set(B) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((B ∈ y))))) = k in asT))) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(snd(fst(let asT:((B ∈ On) × (set(B) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((B ∈ y))))) = k in asT))) B') ((let asT:∀(z1∈z)((z1 ∈ B)) = ((let asT:∀(B1∈B)((B1 ⊆ B)) = fst(snd(fst(let asT:((B ∈ On) × (set(B) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((B ∈ y))))) = k in asT))) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT, let asT:(set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y)))) = ⟨fst(let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k B) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(snd(fst(let asT:((B ∈ On) × (set(B) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((B ∈ y))))) = k in asT))) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(snd(fst(let asT:((B ∈ On) × (set(B) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((B ∈ y))))) = k in asT))) B') ((let asT:∀(z1∈z)((z1 ∈ B)) = ((let asT:∀(B1∈B)((B1 ⊆ B)) = fst(snd(fst(let asT:((B ∈ On) × (set(B) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((B ∈ y))))) = k in asT))) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT), (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(K ≼ y)). ((let asT:∀(z∈B)((z ∈ y)) = ((let asT:∀(B∈y)((B ⊆ y)) = fst(snd(hy)) in asT B) ((snd(snd(let asT:((B ∈ On) × (set(B) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((B ∈ y))))) = k in asT)) y) let asT:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a))))) = let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = ⟨fst(hy), let asT:((y ∈ On) × (K ≼ y)) = ⟨hy, le⟩ in asT⟩ in asT in asT)) in asT z) hz))) fst(snd(let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = hb in asT))) snd(snd(let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = hb in asT)))))⟩ in asT⟩ in asT in asT)) in asT)) in asT, (λ(B:Class). (λ(k:(B ∈ CardOf(K))). fst(snd(fst(let asT:((B ∈ On) × (set(B) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((B ∈ y))))) = k in asT)))))⟩ in asT in asT)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-565 `thm_cardinality_monotone` (Derived)

- **Identifier:** `thm_cardinality_monotone` (`NBG-565`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ≼ B) → (CardOf(A) ⊆ CardOf(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A <= B) -> (CardOf(A) c= CardOf(B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(h:(A ≼ B)). let asT:(CardOf(A) ⊆ CardOf(B)) = (λ(z:Class). (λ(hz:(z ∈ CardOf(A))). let asT:(z ∈ CardOf(B)) = let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (B ≼ a)))))((z ∈ y))))) = ⟨fst(let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (A ≼ a)))))((z ∈ y))))) = hz in asT), let asT:(set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (B ≼ a)))))((z ∈ y)))) = ⟨fst(fst(let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (A ≼ a)))))((z ∈ y))))) = hz in asT)), (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (B ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(B ≼ y)). ((snd(snd(let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (A ≼ a)))))((z ∈ y))))) = hz in asT)) y) let asT:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (A ≼ a))))) = let asT:(set(y) × ((y ∈ On) × (A ≼ y))) = ⟨fst(hy), let asT:((y ∈ On) × (A ≼ y)) = ⟨hy, (((thm_card_less_eq_transitive(A, B) y) h) le)⟩ in asT⟩ in asT in asT))) fst(snd(let asT:(set(y) × ((y ∈ On) × (B ≼ y))) = hb in asT))) snd(snd(let asT:(set(y) × ((y ∈ On) × (B ≼ y))) = hb in asT)))))⟩ in asT⟩ in asT in asT)) in asT)))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-566 `thm_equinumerous_classes_same_cardinality` (Derived)

- **Identifier:** `thm_equinumerous_classes_same_cardinality` (`NBG-566`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ≼ B) → ((B ≼ A) → (CardOf(A) = CardOf(B))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A <= B) -> ((B <= A) -> (CardOf(A) = CardOf(B))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(h:(A ≼ B)). (λ(k:(B ≼ A)). (axm_extensionality(CardOf(A), CardOf(B)) (λ(z:Class). let asT:((z ∈ CardOf(A)) ↔ (z ∈ CardOf(B))) = ⟨(λ(hz:(z ∈ CardOf(A))). ((let asT:∀(z∈CardOf(A))((z ∈ CardOf(B))) = (thm_cardinality_monotone(A, B) h) in asT z) hz)), (λ(hz:(z ∈ CardOf(B))). ((let asT:∀(z∈CardOf(B))((z ∈ CardOf(A))) = (thm_cardinality_monotone(B, A) k) in asT z) hz))⟩ in asT))))))`
- **Axioms Used:** `axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_false_elim, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-567 `thm_cardinality_below_ordinal_bound` (Derived)

- **Identifier:** `thm_cardinality_below_ordinal_bound` (`NBG-567`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ∀(a∈On)(((K ≼ a) → (CardOf(K) ⊆ a)))`
- **Statement (ASCII):** `Pi(K:Class), forall(a in On)(((K <= a) -> (CardOf(K) c= a)))`
- **Proof Term:** `(λ(K:Class). (λ(a:Class). (λ(ha:(a ∈ On)). (λ(h:(K ≼ a)). let asT:(CardOf(K) ⊆ a) = (λ(z:Class). (λ(hz:(z ∈ CardOf(K))). ((snd(snd(let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))))) = hz in asT)) a) let asT:(a ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a))))) = let asT:(set(a) × ((a ∈ On) × (K ≼ a))) = ⟨fst(ha), let asT:((a ∈ On) × (K ≼ a)) = ⟨ha, h⟩ in asT⟩ in asT in asT))) in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-568 `thm_cardinality_is_least_bound` (Derived)

- **Identifier:** `thm_cardinality_is_least_bound` (`NBG-568`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ((∃(a∈On)((K ≼ a))) → ((CardOf(K) ∈ On) × (K ≼ CardOf(K))))`
- **Statement (ASCII):** `Pi(K:Class), ((exists(a in On)((K <= a))) -> ((CardOf(K) in On) * (K <= CardOf(K))))`
- **Proof Term:** `(λ(K:Class). (λ(h:∃(a∈On)((K ≼ a))). (((thm_least_ordinal(Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))), let asT:(Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))) ⊆ On) = (λ(x:Class). (λ(hx:(x ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). fst(snd(let asT:(set(x) × ((x ∈ On) × (K ≼ x))) = hx in asT)))) in asT) ((h ∃(x:Class)((x ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a))))))) (λ(a:Class). (λ(ha:((a ∈ On) × (K ≼ a))). (λ(C:Prop). (λ(k:∀(x∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))(C)). ((k a) let asT:(a ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a))))) = let asT:(set(a) × ((a ∈ On) × (K ≼ a))) = ⟨fst(fst(ha)), let asT:((a ∈ On) × (K ≼ a)) = ⟨fst(ha), snd(ha)⟩ in asT⟩ in asT in asT))))))) ((CardOf(K) ∈ On) × (K ≼ CardOf(K)))) (λ(m:Class). (λ(hm:((m ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a))))) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((m ⊆ y))))). transport(Class, (λ(q:Class). ((q ∈ On) × (K ≼ q))), m, CardOf(K), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) CardOf(K)) m) (axm_extensionality(CardOf(K), m) (λ(z:Class). let asT:((z ∈ CardOf(K)) ↔ (z ∈ m)) = ⟨(λ(hz:(z ∈ CardOf(K))). ((let asT:∀(z∈CardOf(K))((z ∈ m)) = ((thm_cardinality_below_ordinal_bound(K, m) fst(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT))) snd(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT))) in asT z) hz)), (λ(hz:(z ∈ m)). ((let asT:∀(z∈m)((z ∈ CardOf(K))) = let asT:(m ⊆ CardOf(K)) = (λ(z:Class). (λ(hz:(z ∈ m)). let asT:(z ∈ CardOf(K)) = let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))))) = ⟨let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k m) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(snd(fst(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT)))) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(snd(fst(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT)))) B') ((let asT:∀(z1∈z)((z1 ∈ m)) = ((let asT:∀(B∈m)((B ⊆ m)) = fst(snd(fst(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT)))) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT, let asT:(set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y)))) = ⟨fst(let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k m) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(snd(fst(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT)))) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(snd(fst(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT)))) B') ((let asT:∀(z1∈z)((z1 ∈ m)) = ((let asT:∀(B∈m)((B ⊆ m)) = fst(snd(fst(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT)))) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT), (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(K ≼ y)). ((let asT:∀(z∈m)((z ∈ y)) = ((snd(hm) y) let asT:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a))))) = let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = ⟨fst(hy), let asT:((y ∈ On) × (K ≼ y)) = ⟨hy, le⟩ in asT⟩ in asT in asT) in asT z) hz))) fst(snd(let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = hb in asT))) snd(snd(let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = hb in asT)))))⟩ in asT⟩ in asT in asT)) in asT in asT z) hz))⟩ in asT))), let asT:((m ∈ On) × (K ≼ m)) = ⟨fst(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT)), snd(snd(let asT:(set(m) × ((m ∈ On) × (K ≼ m))) = fst(hm) in asT))⟩ in asT))))))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-569 `thm_set_card_less_eq_own_cardinality` (Derived)

- **Identifier:** `thm_set_card_less_eq_own_cardinality` (`NBG-569`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), (set(K) → ((CardOf(K) ∈ On) × (K ≼ CardOf(K))))`
- **Statement (ASCII):** `Pi(K:Class), (set(K) -> ((CardOf(K) in On) * (K <= CardOf(K))))`
- **Proof Term:** `(λ(K:Class). (λ(hs:set(K)). thm_cardinality_is_least_bound(K, thm_set_card_less_eq_some_ordinal(K, hs))))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_dneg_elim, axm_regularity, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-570 `thm_cardinality_idempotent` (Derived)

- **Identifier:** `thm_cardinality_idempotent` (`NBG-570`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), (CardOf(CardOf(K)) = CardOf(K))`
- **Statement (ASCII):** `Pi(K:Class), (CardOf(CardOf(K)) = CardOf(K))`
- **Proof Term:** `(λ(K:Class). pst_dneg_elim((CardOf(CardOf(K)) = CardOf(K)), (λ(n:((CardOf(CardOf(K)) = CardOf(K)) → 𝟘)). ((λ(nb:((∃(a∈On)((K ≼ a))) → 𝟘)). (n transport(Class, (λ(q:Class). (CardOf(q) = q)), On, CardOf(K), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) CardOf(K)) On) thm_cardinality_without_ordinal_bound(K, (λ(a:Class). (λ(ha:(a ∈ On)). (λ(le:(K ≼ a)). (nb (λ(C:Prop). (λ(k:Π(a:Class), (((a ∈ On) × (K ≼ a)) → C)). ((k a) let asT:((a ∈ On) × (K ≼ a)) = ⟨ha, le⟩ in asT))))))))), thm_cardinality_of_ordinals))) (λ(b:∃(a∈On)((K ≼ a))). (n (axm_extensionality(CardOf(CardOf(K)), CardOf(K)) (λ(z:Class). let asT:((z ∈ CardOf(CardOf(K))) ↔ (z ∈ CardOf(K))) = ⟨(λ(hz:(z ∈ CardOf(CardOf(K)))). ((let asT:∀(z∈CardOf(CardOf(K)))((z ∈ CardOf(K))) = ((thm_cardinality_below_ordinal_bound(CardOf(K), CardOf(K)) fst(thm_cardinality_is_least_bound(K, b))) thm_card_less_eq_reflexive(CardOf(K))) in asT z) hz)), (λ(hz:(z ∈ CardOf(K))). ((let asT:∀(z∈CardOf(K))((z ∈ CardOf(CardOf(K)))) = (thm_cardinality_monotone(K, CardOf(K)) snd(thm_cardinality_is_least_bound(K, b))) in asT z) hz))⟩ in asT))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_false_elim, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-571 `thm_cardinal_iff_own_cardinality` (Derived)

- **Identifier:** `thm_cardinal_iff_own_cardinality` (`NBG-571`, kind: `Derived`)
- **Statement (Unicode):** `Π(k:Class), (Card(k) ↔ (CardOf(k) = k))`
- **Statement (ASCII):** `Pi(k:Class), (Card(k) <-> (CardOf(k) = k))`
- **Proof Term:** `(λ(k:Class). let asT:(Card(k) ↔ (CardOf(k) = k)) = ⟨(λ(h:Card(k)). ((let asT:∃(K:Class)((CardOf(K) = k)) = h in asT (CardOf(k) = k)) (λ(K:Class). (λ(e:(CardOf(K) = k)). transport(Class, (λ(q:Class). (CardOf(q) = q)), CardOf(K), k, e, thm_cardinality_idempotent(K)))))), (λ(h:(CardOf(k) = k)). let asT:Card(k) = (λ(C:Prop). (λ(k1:Π(K:Class), ((CardOf(K) = k) → C)). ((k1 k) h))) in asT)⟩ in asT)`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_false_elim, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-572 `thm_cardinality_is_cardinal` (Derived)

- **Identifier:** `thm_cardinality_is_cardinal` (`NBG-572`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), Card(CardOf(K))`
- **Statement (ASCII):** `Pi(K:Class), Card(CardOf(K))`
- **Proof Term:** `(λ(K:Class). (snd(thm_cardinal_iff_own_cardinality(CardOf(K))) thm_cardinality_idempotent(K)))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_false_elim, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-573 `thm_cardinal_is_ordinal` (Derived)

- **Identifier:** `thm_cardinal_is_ordinal` (`NBG-573`, kind: `Derived`)
- **Statement (Unicode):** `Π(k:Class), (Card(k) → Ord(k))`
- **Statement (ASCII):** `Pi(k:Class), (Card(k) -> Ord(k))`
- **Proof Term:** `(λ(k:Class). (λ(h:Card(k)). transport(Class, (λ(q:Class). Ord(q)), CardOf(k), k, (fst(thm_cardinal_iff_own_cardinality(k)) h), thm_cardinality_is_ordinal(k))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_false_elim, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-574 `thm_cardinal_is_initial_ordinal` (Derived)

- **Identifier:** `thm_cardinal_is_initial_ordinal` (`NBG-574`, kind: `Derived`)
- **Statement (Unicode):** `Π(k:Class), (Card(k) → ∀(b∈k)(((k ≼ b) → 𝟘)))`
- **Statement (ASCII):** `Pi(k:Class), (Card(k) -> forall(b in k)(((k <= b) -> Void)))`
- **Proof Term:** `(λ(k:Class). (λ(h:Card(k)). (λ(b:Class). (λ(hb:(b ∈ k)). (λ(le:(k ≼ b)). thm_no_class_in_itself(b, ((let asT:∀(z∈CardOf(k))((z ∈ b)) = ((thm_cardinality_below_ordinal_bound(k, b) let asT:(b ∈ On) = let asT:(set(b) × Ord(b)) = ⟨let asT:set(b) = (λ(C:Prop). (λ(k1:Π(Y:Class), ((b ∈ Y) → C)). ((k1 k) hb))) in asT, let asT:Ord(b) = let asT:(Tr(b) × (∀(B'∈b)(Tr(B')))) = ⟨((snd(thm_cardinal_is_ordinal(k, h)) b) hb), (λ(B':Class). (λ(hB':(B' ∈ b)). ((snd(thm_cardinal_is_ordinal(k, h)) B') ((let asT:∀(z∈b)((z ∈ k)) = ((let asT:∀(B∈k)((B ⊆ k)) = fst(thm_cardinal_is_ordinal(k, h)) in asT b) hb) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT) le) in asT b) transport(Class, (λ(q:Class). (b ∈ q)), k, CardOf(k), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) CardOf(k)) k) (fst(thm_cardinal_iff_own_cardinality(k)) h)), hb))))))))`
- **Axioms Used:** `axm_regularity, pst_dneg_elim, axm_extensionality, pst_false_elim, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-575 `thm_initial_ordinal_is_cardinal` (Derived)

- **Identifier:** `thm_initial_ordinal_is_cardinal` (`NBG-575`, kind: `Derived`)
- **Statement (Unicode):** `Π(c:Class), (Ord(c) → ((∀(b∈c)(((c ≼ b) → 𝟘))) → Card(c)))`
- **Statement (ASCII):** `Pi(c:Class), (Ord(c) -> ((forall(b in c)(((c <= b) -> Void))) -> Card(c)))`
- **Proof Term:** `(λ(c:Class). (λ(o:Ord(c)). (λ(i:∀(b∈c)(((c ≼ b) → 𝟘))). (((let asT:Π(C:Prop), (((c ∈ On) → C) → (((c = On) → C) → C)) = thm_ordinal_class_is_ordinal_or_on(c, o) in asT Card(c)) (λ(on:(c ∈ On)). (snd(thm_cardinal_iff_own_cardinality(c)) (axm_extensionality(CardOf(c), c) (λ(z:Class). let asT:((z ∈ CardOf(c)) ↔ (z ∈ c)) = ⟨(λ(hz:(z ∈ CardOf(c))). ((let asT:∀(z∈CardOf(c))((z ∈ c)) = ((thm_cardinality_below_ordinal_bound(c, c) on) thm_card_less_eq_reflexive(c)) in asT z) hz)), (λ(hz:(z ∈ c)). ((let asT:∀(z∈c)((z ∈ CardOf(c))) = let asT:(c ⊆ CardOf(c)) = (λ(z:Class). (λ(hz:(z ∈ c)). let asT:(z ∈ CardOf(c)) = let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (c ≼ a)))))((z ∈ y))))) = ⟨let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k c) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(o) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(o) B') ((let asT:∀(z1∈z)((z1 ∈ c)) = ((let asT:∀(B∈c)((B ⊆ c)) = fst(o) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT, let asT:(set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (c ≼ a)))))((z ∈ y)))) = ⟨fst(let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k c) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(o) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(o) B') ((let asT:∀(z1∈z)((z1 ∈ c)) = ((let asT:∀(B∈c)((B ⊆ c)) = fst(o) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT), (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (c ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(c ≼ y)). (((let asT:Π(C:Prop), (((z ∈ y) → C) → ((((z = y) ∨ (y ∈ z)) → C) → C)) = ((thm_ordinal_trichotomy(z, y) let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k c) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(o) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(o) B') ((let asT:∀(z1∈z)((z1 ∈ c)) = ((let asT:∀(B∈c)((B ⊆ c)) = fst(o) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT) hy) in asT (z ∈ y)) (λ(c1:(z ∈ y)). c1)) (λ(c2:((z = y) ∨ (y ∈ z))). (((let asT:Π(C:Prop), (((z = y) → C) → (((y ∈ z) → C) → C)) = c2 in asT (z ∈ y)) (λ(c3:(z = y)). pst_false_elim((z ∈ y), (((i z) hz) transport(Class, (λ(q:Class). (c ≼ q)), y, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) y) c3), le))))) (λ(c4:(y ∈ z)). pst_false_elim((z ∈ y), (((i y) ((let asT:∀(z1∈z)((z1 ∈ c)) = ((let asT:∀(B∈c)((B ⊆ c)) = fst(o) in asT z) hz) in asT y) c4)) le)))))))) fst(snd(let asT:(set(y) × ((y ∈ On) × (c ≼ y))) = hb in asT))) snd(snd(let asT:(set(y) × ((y ∈ On) × (c ≼ y))) = hb in asT)))))⟩ in asT⟩ in asT in asT)) in asT in asT z) hz))⟩ in asT))))) (λ(e:(c = On)). transport(Class, (λ(q:Class). Card(q)), On, c, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) c) On) e), thm_ordinals_is_cardinal))))))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_dneg_elim, axm_heredity, axm_regularity, axm_tarski_universes, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-576 `thm_union_of_cardinals_is_cardinal` (Derived)

- **Identifier:** `thm_union_of_cardinals_is_cardinal` (`NBG-576`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((∀(k∈A)(Card(k))) → Card(⋃(A)))`
- **Statement (ASCII):** `Pi(A:Class), ((forall(k in A)(Card(k))) -> Card(Union(A)))`
- **Proof Term:** `(λ(A:Class). (λ(h:∀(k∈A)(Card(k))). (thm_initial_ordinal_is_cardinal(⋃(A), thm_big_union_of_ordinals(A, (λ(y:Class). (λ(hy:(y ∈ A)). thm_cardinal_is_ordinal(y, ((h y) hy)))))) (λ(b:Class). (λ(hb:(b ∈ ⋃(A))). (λ(le:(⋃(A) ≼ b)). ((let asT:∃(y∈A)((b ∈ y)) = hb in asT 𝟘) (λ(y:Class). (λ(hy:((y ∈ A) × (b ∈ y))). (((thm_cardinal_is_initial_ordinal(y, ((h y) fst(hy))) b) snd(hy)) (((thm_card_less_eq_transitive(y, ⋃(A)) b) (thm_subclass_implies_card_less_eq(y, ⋃(A)) let asT:(y ⊆ ⋃(A)) = (λ(z:Class). (λ(hz:(z ∈ y)). let asT:(z ∈ ⋃(A)) = (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ A) × (z ∈ y)) → C)). ((k y) let asT:((y ∈ A) × (z ∈ y)) = ⟨fst(hy), hz⟩ in asT))) in asT)) in asT)) le)))))))))))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_dneg_elim, axm_heredity, axm_regularity, axm_tarski_universes, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-577 `thm_cardinals_unbounded` (Derived)

- **Identifier:** `thm_cardinals_unbounded` (`NBG-577`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)(∃(k:Class)((((k ∈ On) × Card(k)) × (a ∈ k))))`
- **Statement (ASCII):** `forall(a in On)(exists(k:Class)((((k in On) * Card(k)) * (a in k))))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). (λ(C:Prop). (λ(k1:Π(k:Class), ((((k ∈ On) × Card(k)) × (a ∈ k)) → C)). ((k1 CardOf(𝒫(a))) let asT:(((CardOf(𝒫(a)) ∈ On) × Card(CardOf(𝒫(a)))) × (a ∈ CardOf(𝒫(a)))) = ⟨let asT:((CardOf(𝒫(a)) ∈ On) × Card(CardOf(𝒫(a)))) = ⟨fst(thm_set_card_less_eq_own_cardinality(𝒫(a), axm_exponent(a, fst(ha)))), thm_cardinality_is_cardinal(𝒫(a))⟩ in asT, (((let asT:Π(C:Prop), (((CardOf(𝒫(a)) ⊆ a) → C) → (((a ∈ CardOf(𝒫(a))) → C) → C)) = ((thm_ordinals_comparable_by_inclusion(CardOf(𝒫(a)), a) fst(thm_set_card_less_eq_own_cardinality(𝒫(a), axm_exponent(a, fst(ha))))) ha) in asT (a ∈ CardOf(𝒫(a)))) (λ(l:(CardOf(𝒫(a)) ⊆ a)). pst_false_elim((a ∈ CardOf(𝒫(a))), (thm_power_not_card_less_eq(a, fst(ha)) (((thm_card_less_eq_transitive(𝒫(a), CardOf(𝒫(a))) a) snd(thm_set_card_less_eq_own_cardinality(𝒫(a), axm_exponent(a, fst(ha))))) (thm_subclass_implies_card_less_eq(CardOf(𝒫(a)), a) l)))))) (λ(r:(a ∈ CardOf(𝒫(a)))). r))⟩ in asT)))))`
- **Axioms Used:** `axm_exponent, pst_false_elim, axm_extensionality, pst_dneg_elim, axm_regularity, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-578 `thm_cardinal_induction` (Derived)

- **Identifier:** `thm_cardinal_induction` (`NBG-578`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(Class → Prop)), ((∀(k∈On)((Card(k) → ((∀(j∈k)((Card(j) → (P j)))) → (P k))))) → ∀(k∈On)((Card(k) → (P k))))`
- **Statement (ASCII):** `Pi(P:(Class -> Prop)), ((forall(k in On)((Card(k) -> ((forall(j in k)((Card(j) -> (P j)))) -> (P k))))) -> forall(k in On)((Card(k) -> (P k))))`
- **Proof Term:** `(λ(P:(Class → Prop)). (λ(H:∀(k∈On)((Card(k) → ((∀(j∈k)((Card(j) → (P j)))) → (P k))))). thm_transfinite_induction((λ(w:Class). (Card(w) → (P w))), (λ(a:Class). (λ(ha:(a ∈ On)). (λ(ih:∀(b∈a)((Card(b) → (P b)))). (λ(c:Card(a)). ((((H a) ha) c) ih))))))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-579 `thm_least_cardinality_among_ordinals` (Derived)

- **Identifier:** `thm_least_cardinality_among_ordinals` (`NBG-579`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ⊆ On) → ((∃(x:Class)((x ∈ A))) → ∃(m∈A)(∀(y∈A)((m ≼ y)))))`
- **Statement (ASCII):** `Pi(A:Class), ((A c= On) -> ((exists(x:Class)((x in A))) -> exists(m in A)(forall(y in A)((m <= y)))))`
- **Proof Term:** `(λ(A:Class). (λ(s:(A ⊆ On)). (λ(h:∃(x:Class)((x ∈ A))). (((thm_least_ordinal(A, s) h) ∃(m∈A)(∀(y∈A)((m ≼ y)))) (λ(m:Class). (λ(hm:((m ∈ A) × (∀(y∈A)((m ⊆ y))))). (λ(C:Prop). (λ(k:Π(m:Class), (((m ∈ A) × (∀(y∈A)((m ≼ y)))) → C)). ((k m) let asT:((m ∈ A) × (∀(y∈A)((m ≼ y)))) = ⟨fst(hm), (λ(y:Class). (λ(hy:(y ∈ A)). (thm_subclass_implies_card_less_eq(m, y) ((snd(hm) y) hy))))⟩ in asT)))))))))`
- **Axioms Used:** `pst_false_elim, pst_dneg_elim, axm_regularity, axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-580 `thm_cardinality_of_universe` (Derived)

- **Identifier:** `thm_cardinality_of_universe` (`NBG-580`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (universe(U) → (CardOf(U) = (U ∩ On)))`
- **Statement (ASCII):** `Pi(U:Class), (universe(U) -> (CardOf(U) = (U n* On)))`
- **Proof Term:** `(λ(U:Class). (λ(hu:universe(U)). (axm_extensionality(CardOf(U), (U ∩ On)) (λ(z:Class). let asT:((z ∈ CardOf(U)) ↔ (z ∈ (U ∩ On))) = ⟨(λ(hz:(z ∈ CardOf(U))). ((let asT:∀(z∈CardOf(U))((z ∈ (U ∩ On))) = ((thm_cardinality_below_ordinal_bound(U, (U ∩ On)) let asT:((U ∩ On) ∈ On) = let asT:(set((U ∩ On)) × Ord((U ∩ On))) = ⟨(axm_heredity((U ∩ On), U) let asT:(((U ∩ On) ⊆ U) × set(U)) = ⟨let asT:((U ∩ On) ⊆ U) = (λ(z:Class). (λ(hz:(z ∈ (U ∩ On))). fst(let asT:((z ∈ U) × (z ∈ On)) = hz in asT))) in asT, snd(let asT:(class-universe(U) × set(U)) = hu in asT)⟩ in asT), thm_universe_inter_on_is_ordinal(U, fst(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = hu in asT) in asT) in asT))⟩ in asT in asT) thm_universe_card_less_eq_its_ordinals(U, snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = hu in asT) in asT))) in asT z) hz)), (λ(hz:(z ∈ (U ∩ On))). ((let asT:∀(z∈(U ∩ On))((z ∈ CardOf(U))) = let asT:((U ∩ On) ⊆ CardOf(U)) = (λ(z:Class). (λ(hz:(z ∈ (U ∩ On))). let asT:(z ∈ CardOf(U)) = let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (U ≼ a)))))((z ∈ y))))) = ⟨snd(let asT:((z ∈ U) × (z ∈ On)) = hz in asT), let asT:(set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (U ≼ a)))))((z ∈ y)))) = ⟨fst(snd(let asT:((z ∈ U) × (z ∈ On)) = hz in asT)), (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (U ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(U ≼ y)). (((let asT:Π(C:Prop), (((z ∈ y) → C) → ((((z = y) ∨ (y ∈ z)) → C) → C)) = ((thm_ordinal_trichotomy(z, y) snd(let asT:((z ∈ U) × (z ∈ On)) = hz in asT)) hy) in asT (z ∈ y)) (λ(c1:(z ∈ y)). c1)) (λ(c2:((z = y) ∨ (y ∈ z))). (((let asT:Π(C:Prop), (((z = y) → C) → (((y ∈ z) → C) → C)) = c2 in asT (z ∈ y)) (λ(c3:(z = y)). pst_false_elim((z ∈ y), (((thm_universe_not_card_less_eq_member(U, z) snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = hu in asT) in asT)) fst(let asT:((z ∈ U) × (z ∈ On)) = hz in asT)) transport(Class, (λ(q:Class). (U ≼ q)), y, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) y) c3), le))))) (λ(c4:(y ∈ z)). pst_false_elim((z ∈ y), (((thm_universe_not_card_less_eq_member(U, y) snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = hu in asT) in asT)) ((let asT:∀(z1∈z)((z1 ∈ U)) = ((let asT:∀(B∈U)((B ⊆ U)) = fst(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = hu in asT) in asT) in asT) in asT z) fst(let asT:((z ∈ U) × (z ∈ On)) = hz in asT)) in asT y) c4)) le)))))))) fst(snd(let asT:(set(y) × ((y ∈ On) × (U ≼ y))) = hb in asT))) snd(snd(let asT:(set(y) × ((y ∈ On) × (U ≼ y))) = hb in asT)))))⟩ in asT⟩ in asT in asT)) in asT in asT z) hz))⟩ in asT))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, pst_false_elim, pst_dneg_elim, axm_regularity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-581 `thm_omega_injection_shrinks` (Derived)

- **Identifier:** `thm_omega_injection_shrinks` (`NBG-581`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Class), ((ω ≼ SuccOrd(n)) → (ω ≼ n))`
- **Statement (ASCII):** `Pi(n:Class), ((omega <= SuccOrd(n)) -> (omega <= n))`
- **Proof Term:** `(λ(n:Class). (λ(h:(ω ≼ SuccOrd(n))). ((let asT:∃(f:Class)(((f : ω → SuccOrd(n)) × Injective(f))) = h in asT (ω ≼ n)) (λ(f:Class). (λ(mf:((f : ω → SuccOrd(n)) × Injective(f))). ((((thm_card_less_eq_by_relation(ω, n) (λ(v:Class). (λ(w:Class). ((v ∈ ω) × (((DOPair(SuccOrd(v), w) ∈ f) × ((w = n) → 𝟘)) ∨ ((DOPair(SuccOrd(v), n) ∈ f) × (DOPair(∅, w) ∈ f))))))) (λ(x:Class). (λ(hx:(x ∈ ω)). ((((snd(snd(let asT:(function(f) × ((∀(p∈f)(∃(x∈ω)(∃(y∈SuccOrd(n))((p = DOPair(x, y)))))) × (∀(x∈ω)(∃(y∈SuccOrd(n))((DOPair(x, y) ∈ f)))))) = fst(mf) in asT)) SuccOrd(x)) ((snd(pst_ind_elim(ω, thm_omega_ind)) x) hx)) ∃(y∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)))))) (λ(y:Class). (λ(hy:((y ∈ SuccOrd(n)) × (DOPair(SuccOrd(x), y) ∈ f))). (((let asT:Π(C:Prop), (((y ∈ n) → C) → (((set(n) × (y = n)) → C) → C)) = let asT:((y ∈ n) ∨ (set(n) × (y = n))) = fst(hy) in asT in asT ∃(y∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)))))) (λ(s1:(y ∈ n)). (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ n) × ((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))))) → C)). ((k y) let asT:((y ∈ n) × ((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))))) = ⟨s1, let asT:((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)))) = ⟨hx, (λ(C:Prop). (λ(l%:(((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) → C)). (λ(r%:(((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C)). (l% let asT:((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) = ⟨snd(hy), (λ(e:(y = n)). thm_no_class_in_itself(n, transport(Class, (λ(q:Class). (q ∈ n)), y, n, e, s1)))⟩ in asT))))⟩ in asT⟩ in asT))))) (λ(s2:(set(n) × (y = n))). ((((snd(snd(let asT:(function(f) × ((∀(p∈f)(∃(x∈ω)(∃(y∈SuccOrd(n))((p = DOPair(x, y)))))) × (∀(x∈ω)(∃(y∈SuccOrd(n))((DOPair(x, y) ∈ f)))))) = fst(mf) in asT)) ∅) fst(pst_ind_elim(ω, thm_omega_ind))) ∃(y∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)))))) (λ(z:Class). (λ(hz:((z ∈ SuccOrd(n)) × (DOPair(∅, z) ∈ f))). (((let asT:Π(C:Prop), (((z ∈ n) → C) → (((set(n) × (z = n)) → C) → C)) = let asT:((z ∈ n) ∨ (set(n) × (z = n))) = fst(hz) in asT in asT ∃(y∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)))))) (λ(t1:(z ∈ n)). (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ n) × ((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))))) → C)). ((k z) let asT:((z ∈ n) × ((x ∈ ω) × (((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f))))) = ⟨t1, let asT:((x ∈ ω) × (((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)))) = ⟨hx, (λ(C:Prop). (λ(l%:(((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) → C)). (λ(r%:(((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)) → C)). (r% let asT:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)) = ⟨transport(Class, (λ(q:Class). (DOPair(SuccOrd(x), q) ∈ f)), y, n, snd(s2), snd(hy)), snd(hz)⟩ in asT))))⟩ in asT⟩ in asT))))) (λ(t2:(set(n) × (z = n))). pst_false_elim(∃(y∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))))), pst_empty_no_elements(x, transport(Class, (λ(q:Class). (x ∈ q)), SuccOrd(x), ∅, (((((let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))) = snd(mf) in asT n) SuccOrd(x)) ∅) transport(Class, (λ(q:Class). (DOPair(SuccOrd(x), q) ∈ f)), y, n, snd(s2), snd(hy))) transport(Class, (λ(q:Class). (DOPair(∅, q) ∈ f)), z, n, snd(t2), snd(hz))), let asT:(x ∈ SuccOrd(x)) = let asT:((x ∈ x) ∨ (set(x) × (x = x))) = (λ(C:Prop). (λ(l%:((x ∈ x) → C)). (λ(r%:((set(x) × (x = x)) → C)). (r% let asT:(set(x) × (x = x)) = ⟨let asT:set(x) = (λ(C:Prop). (λ(k:Π(Y:Class), ((x ∈ Y) → C)). ((k ω) hx))) in asT, refl(x)⟩ in asT)))) in asT in asT)))))))))))))))) (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(e1:((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))))). (λ(e2:((x ∈ ω) × (((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f))))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C) → C)) = snd(e1) in asT (y = z)) (λ(l1:((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)) → C) → C)) = snd(e2) in asT (y = z)) (λ(l2:((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘))). ((((let asT:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ f) × (DOPair(x, z) ∈ f)) → (y = z)) = fst(let asT:(function(f) × ((∀(p∈f)(∃(x∈ω)(∃(y∈SuccOrd(n))((p = DOPair(x, y)))))) × (∀(x∈ω)(∃(y∈SuccOrd(n))((DOPair(x, y) ∈ f)))))) = fst(mf) in asT) in asT SuccOrd(x)) y) z) let asT:((DOPair(SuccOrd(x), y) ∈ f) × (DOPair(SuccOrd(x), z) ∈ f)) = ⟨fst(l1), fst(l2)⟩ in asT))) (λ(r2:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f))). pst_false_elim((y = z), (snd(l1) ((((let asT:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ f) × (DOPair(x, z) ∈ f)) → (y = z)) = fst(let asT:(function(f) × ((∀(p∈f)(∃(x∈ω)(∃(y∈SuccOrd(n))((p = DOPair(x, y)))))) × (∀(x∈ω)(∃(y∈SuccOrd(n))((DOPair(x, y) ∈ f)))))) = fst(mf) in asT) in asT SuccOrd(x)) y) n) let asT:((DOPair(SuccOrd(x), y) ∈ f) × (DOPair(SuccOrd(x), n) ∈ f)) = ⟨fst(l1), fst(r2)⟩ in asT))))))) (λ(r1:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)) → C) → C)) = snd(e2) in asT (y = z)) (λ(l2:((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘))). pst_false_elim((y = z), (snd(l2) ((((let asT:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ f) × (DOPair(x, z) ∈ f)) → (y = z)) = fst(let asT:(function(f) × ((∀(p∈f)(∃(x∈ω)(∃(y∈SuccOrd(n))((p = DOPair(x, y)))))) × (∀(x∈ω)(∃(y∈SuccOrd(n))((DOPair(x, y) ∈ f)))))) = fst(mf) in asT) in asT SuccOrd(x)) z) n) let asT:((DOPair(SuccOrd(x), z) ∈ f) × (DOPair(SuccOrd(x), n) ∈ f)) = ⟨fst(l2), fst(r1)⟩ in asT))))) (λ(r2:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f))). ((((let asT:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ f) × (DOPair(x, z) ∈ f)) → (y = z)) = fst(let asT:(function(f) × ((∀(p∈f)(∃(x∈ω)(∃(y∈SuccOrd(n))((p = DOPair(x, y)))))) × (∀(x∈ω)(∃(y∈SuccOrd(n))((DOPair(x, y) ∈ f)))))) = fst(mf) in asT) in asT ∅) y) z) let asT:((DOPair(∅, y) ∈ f) × (DOPair(∅, z) ∈ f)) = ⟨snd(r1), snd(r2)⟩ in asT))))))))))) (λ(y:Class). (λ(x:Class). (λ(u:Class). (λ(e1:((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))))). (λ(e2:((u ∈ ω) × (((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f))))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C) → C)) = snd(e1) in asT (x = u)) (λ(l1:((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C) → C)) = snd(e2) in asT (x = u)) (λ(l2:((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘))). (((thm_successor_injective(x, u) let asT:set(x) = (λ(C:Prop). (λ(k:Π(Y:Class), ((x ∈ Y) → C)). ((k ω) fst(e1)))) in asT) let asT:set(u) = (λ(C:Prop). (λ(k:Π(Y:Class), ((u ∈ Y) → C)). ((k ω) fst(e2)))) in asT) (((((let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))) = snd(mf) in asT y) SuccOrd(x)) SuccOrd(u)) fst(l1)) fst(l2))))) (λ(r2:((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f))). pst_false_elim((x = u), pst_empty_no_elements(x, transport(Class, (λ(q:Class). (x ∈ q)), SuccOrd(x), ∅, (((((let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))) = snd(mf) in asT y) SuccOrd(x)) ∅) fst(l1)) snd(r2)), let asT:(x ∈ SuccOrd(x)) = let asT:((x ∈ x) ∨ (set(x) × (x = x))) = (λ(C:Prop). (λ(l%:((x ∈ x) → C)). (λ(r%:((set(x) × (x = x)) → C)). (r% let asT:(set(x) × (x = x)) = ⟨let asT:set(x) = (λ(C:Prop). (λ(k:Π(Y:Class), ((x ∈ Y) → C)). ((k ω) fst(e1)))) in asT, refl(x)⟩ in asT)))) in asT in asT))))))) (λ(r1:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C) → C)) = snd(e2) in asT (x = u)) (λ(l2:((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘))). pst_false_elim((x = u), pst_empty_no_elements(u, transport(Class, (λ(q:Class). (u ∈ q)), SuccOrd(u), ∅, (((((let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))) = snd(mf) in asT y) SuccOrd(u)) ∅) fst(l2)) snd(r1)), let asT:(u ∈ SuccOrd(u)) = let asT:((u ∈ u) ∨ (set(u) × (u = u))) = (λ(C:Prop). (λ(l%:((u ∈ u) → C)). (λ(r%:((set(u) × (u = u)) → C)). (r% let asT:(set(u) × (u = u)) = ⟨let asT:set(u) = (λ(C:Prop). (λ(k:Π(Y:Class), ((u ∈ Y) → C)). ((k ω) fst(e2)))) in asT, refl(u)⟩ in asT)))) in asT in asT))))) (λ(r2:((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f))). (((thm_successor_injective(x, u) let asT:set(x) = (λ(C:Prop). (λ(k:Π(Y:Class), ((x ∈ Y) → C)). ((k ω) fst(e1)))) in asT) let asT:set(u) = (λ(C:Prop). (λ(k:Π(Y:Class), ((u ∈ Y) → C)). ((k ω) fst(e2)))) in asT) (((((let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))) = snd(mf) in asT n) SuccOrd(x)) SuccOrd(u)) fst(r1)) fst(r2))))))))))))))))))`
- **Axioms Used:** `pst_ind_elim, pst_false_elim, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_ind_intro, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-582 `thm_omega_not_card_less_eq_member` (Derived)

- **Identifier:** `thm_omega_not_card_less_eq_member` (`NBG-582`, kind: `Derived`)
- **Statement (Unicode):** `∀(n∈ω)(((ω ≼ n) → 𝟘))`
- **Statement (ASCII):** `forall(n in omega)(((omega <= n) -> Void))`
- **Proof Term:** `(λ(n:Class). (λ(hn:(n ∈ ω)). snd(snd(let asT:(set(n) × ((n ∈ ω) × ((ω ≼ n) → 𝟘))) = (((fst(def_omega(n)) hn) Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘))))) pst_ind_intro(Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘)))), ⟨let asT:(∅ ∈ Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘))))) = let asT:(set(∅) × ((∅ ∈ ω) × ((ω ≼ ∅) → 𝟘))) = ⟨let asT:set(∅) = (λ(C:Prop). (λ(k:Π(Y:Class), ((∅ ∈ Y) → C)). ((k ω) fst(pst_ind_elim(ω, thm_omega_ind))))) in asT, let asT:((∅ ∈ ω) × ((ω ≼ ∅) → 𝟘)) = ⟨fst(pst_ind_elim(ω, thm_omega_ind)), (λ(h:(ω ≼ ∅)). ((let asT:∃(f:Class)(((f : ω → ∅) × Injective(f))) = h in asT 𝟘) (λ(f:Class). (λ(mf:((f : ω → ∅) × Injective(f))). ((((snd(snd(let asT:(function(f) × ((∀(p∈f)(∃(x∈ω)(∃(y∈∅)((p = DOPair(x, y)))))) × (∀(x∈ω)(∃(y∈∅)((DOPair(x, y) ∈ f)))))) = fst(mf) in asT)) ∅) fst(pst_ind_elim(ω, thm_omega_ind))) 𝟘) (λ(y:Class). (λ(hy:((y ∈ ∅) × (DOPair(∅, y) ∈ f))). pst_false_elim(𝟘, pst_empty_no_elements(y, fst(hy))))))))))⟩ in asT⟩ in asT in asT, (λ(y:Class). (λ(hy:(y ∈ Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘)))))). let asT:(SuccOrd(y) ∈ Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘))))) = let asT:(set(SuccOrd(y)) × ((SuccOrd(y) ∈ ω) × ((ω ≼ SuccOrd(y)) → 𝟘))) = ⟨let asT:set(SuccOrd(y)) = (λ(C:Prop). (λ(k:Π(Y:Class), ((SuccOrd(y) ∈ Y) → C)). ((k ω) ((snd(pst_ind_elim(ω, thm_omega_ind)) y) fst(snd(let asT:(set(y) × ((y ∈ ω) × ((ω ≼ y) → 𝟘))) = hy in asT)))))) in asT, let asT:((SuccOrd(y) ∈ ω) × ((ω ≼ SuccOrd(y)) → 𝟘)) = ⟨((snd(pst_ind_elim(ω, thm_omega_ind)) y) fst(snd(let asT:(set(y) × ((y ∈ ω) × ((ω ≼ y) → 𝟘))) = hy in asT))), (λ(h:(ω ≼ SuccOrd(y))). (snd(snd(let asT:(set(y) × ((y ∈ ω) × ((ω ≼ y) → 𝟘))) = hy in asT)) thm_omega_injection_shrinks(y, h)))⟩ in asT⟩ in asT in asT))⟩)) in asT))))`
- **Axioms Used:** `pst_ind_intro, pst_ind_elim, pst_false_elim, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-583 `thm_cardinality_of_omega` (Derived)

- **Identifier:** `thm_cardinality_of_omega` (`NBG-583`, kind: `Derived`)
- **Statement (Unicode):** `(CardOf(ω) = ω)`
- **Statement (ASCII):** `(CardOf(omega) = omega)`
- **Proof Term:** `(axm_extensionality(CardOf(ω), ω) (λ(z:Class). let asT:((z ∈ CardOf(ω)) ↔ (z ∈ ω)) = ⟨(λ(hz:(z ∈ CardOf(ω))). ((let asT:∀(z∈CardOf(ω))((z ∈ ω)) = ((thm_cardinality_below_ordinal_bound(ω, ω) thm_omega_in_on) thm_card_less_eq_reflexive(ω)) in asT z) hz)), (λ(hz:(z ∈ ω)). ((let asT:∀(z∈ω)((z ∈ CardOf(ω))) = let asT:(ω ⊆ CardOf(ω)) = (λ(z:Class). (λ(hz:(z ∈ ω)). let asT:(z ∈ CardOf(ω)) = let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (ω ≼ a)))))((z ∈ y))))) = ⟨let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k ω) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(thm_ord_omega) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(thm_ord_omega) B') ((let asT:∀(z1∈z)((z1 ∈ ω)) = ((let asT:∀(B∈ω)((B ⊆ ω)) = fst(thm_ord_omega) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT, let asT:(set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (ω ≼ a)))))((z ∈ y)))) = ⟨fst(let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k ω) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(thm_ord_omega) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(thm_ord_omega) B') ((let asT:∀(z1∈z)((z1 ∈ ω)) = ((let asT:∀(B∈ω)((B ⊆ ω)) = fst(thm_ord_omega) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT), (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (ω ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(ω ≼ y)). (((let asT:Π(C:Prop), (((z ∈ y) → C) → ((((z = y) ∨ (y ∈ z)) → C) → C)) = ((thm_ordinal_trichotomy(z, y) let asT:(z ∈ On) = let asT:(set(z) × Ord(z)) = ⟨let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k ω) hz))) in asT, let asT:Ord(z) = let asT:(Tr(z) × (∀(B'∈z)(Tr(B')))) = ⟨((snd(thm_ord_omega) z) hz), (λ(B':Class). (λ(hB':(B' ∈ z)). ((snd(thm_ord_omega) B') ((let asT:∀(z1∈z)((z1 ∈ ω)) = ((let asT:∀(B∈ω)((B ⊆ ω)) = fst(thm_ord_omega) in asT z) hz) in asT B') hB'))))⟩ in asT in asT⟩ in asT in asT) hy) in asT (z ∈ y)) (λ(c1:(z ∈ y)). c1)) (λ(c2:((z = y) ∨ (y ∈ z))). (((let asT:Π(C:Prop), (((z = y) → C) → (((y ∈ z) → C) → C)) = c2 in asT (z ∈ y)) (λ(c3:(z = y)). pst_false_elim((z ∈ y), (thm_omega_not_card_less_eq_member(z, hz) transport(Class, (λ(q:Class). (ω ≼ q)), y, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) y) c3), le))))) (λ(c4:(y ∈ z)). pst_false_elim((z ∈ y), (thm_omega_not_card_less_eq_member(y, ((let asT:∀(z1∈z)((z1 ∈ ω)) = ((let asT:∀(B∈ω)((B ⊆ ω)) = fst(thm_ord_omega) in asT z) hz) in asT y) c4)) le)))))))) fst(snd(let asT:(set(y) × ((y ∈ On) × (ω ≼ y))) = hb in asT))) snd(snd(let asT:(set(y) × ((y ∈ On) × (ω ≼ y))) = hb in asT)))))⟩ in asT⟩ in asT in asT)) in asT in asT z) hz))⟩ in asT))`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_on_intro, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-052 `thm_omega_card` (Derived)

- **Identifier:** `thm_omega_card` (`NBG-052`, kind: `Derived`)
- **Statement (Unicode):** `Card(ω)`
- **Statement (ASCII):** `Card(omega)`
- **Proof Term:** `let asT:Card(ω) = (λ(C:Prop). (λ(k:Π(K:Class), ((CardOf(K) = ω) → C)). ((k ω) thm_cardinality_of_omega))) in asT`
- **Axioms Used:** `axm_extensionality, pst_false_elim, pst_on_intro, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

