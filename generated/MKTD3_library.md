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

- **At generation time:** 550/550 Mechanically Type-Checked Records (497 Derived Theorems, 46 Conservative Definitions, 7 Irreducible MK/NBG Axioms).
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
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(a:A). (λ(C:Prop). (λ(l:(A → C)). (λ(r:(B → C)). (l a)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-007 `thm_a07` (Derived)

- **Identifier:** `thm_a07` (`NBG-007`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), (B → (A ∨ B))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), (B -> (A \/ B))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(b:B). (λ(C:Prop). (λ(l:(A → C)). (λ(r:(B → C)). (r b)))))))`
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
- **Proof Term:** `(λ(A:Prop). (λ(falsum:𝟘). false_elim(A, falsum)))`
- **Axioms Used:** `(none -- pure lambda-term)`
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

### NBG-014 `thm_true` (Derived)

- **Identifier:** `thm_true` (`NBG-014`, kind: `Derived`)
- **Statement (Unicode):** `𝟙`
- **Statement (ASCII):** `Unit`
- **Proof Term:** `(λ(P:Prop). (λ(h:P). h))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-015 `thm_modus_ponens` (Derived)

- **Identifier:** `thm_modus_ponens` (`NBG-015`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A → B) → (A → B))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A -> B) -> (A -> B))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(f:(A → B)). (λ(a:A). (f a)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-016 `thm_transitivity` (Derived)

- **Identifier:** `thm_transitivity` (`NBG-016`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), Π(C:Prop), ((A → B) → ((B → C) → (A → C)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), Pi(C:Prop), ((A -> B) -> ((B -> C) -> (A -> C)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(C:Prop). (λ(f:(A → B)). (λ(g:(B → C)). (λ(a:A). (g (f a))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-017 `thm_and_comm` (Derived)

- **Identifier:** `thm_and_comm` (`NBG-017`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A × B) → (B × A))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A * B) -> (B * A))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(p:(A × B)). ⟨snd(p), fst(p)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-018 `thm_contraposition` (Derived)

- **Identifier:** `thm_contraposition` (`NBG-018`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A → B) → ((B → 𝟘) → (A → 𝟘)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A -> B) -> ((B -> Void) -> (A -> Void)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). (λ(f:(A → B)). (λ(nb:(B → 𝟘)). (λ(a:A). (nb (f a)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-019 `thm_d01` (Derived)

- **Identifier:** `thm_d01` (`NBG-019`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:(Class → Prop)), ((Π(x:Class), (A → (B x))) → (A → Π(x:Class), (B x)))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:(Class -> Prop)), ((Pi(x:Class), (A -> (B x))) -> (A -> Pi(x:Class), (B x)))`
- **Proof Term:** `(λ(A:Prop). (λ(B:(Class → Prop)). (λ(h:Π(x:Class), (A → (B x))). (λ(a:A). (λ(x:Class). ((h x) a))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-020 `thm_forall_inst` (Derived)

- **Identifier:** `thm_forall_inst` (`NBG-020`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:(Class → Prop)), Π(c:Class), ((Π(x:Class), (B x)) → (B c))`
- **Statement (ASCII):** `Pi(B:(Class -> Prop)), Pi(c:Class), ((Pi(x:Class), (B x)) -> (B c))`
- **Proof Term:** `(λ(B:(Class → Prop)). (λ(c:Class). (λ(h:Π(x:Class), (B x)). (h c))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-021 `thm_exists_intro` (Derived)

- **Identifier:** `thm_exists_intro` (`NBG-021`, kind: `Derived`)
- **Statement (Unicode):** `Π(B:(Class → Prop)), Π(c:Class), ((B c) → ∃(x:Class)((B x)))`
- **Statement (ASCII):** `Pi(B:(Class -> Prop)), Pi(c:Class), ((B c) -> exists(x:Class)((B x)))`
- **Proof Term:** `(λ(B:(Class → Prop)). (λ(c:Class). (λ(witness:(B c)). (λ(C:Prop). (λ(k:Π(x:Class), ((B x) → C)). ((k c) witness))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-022 `def_is_set` (Definitional)

- **Identifier:** `def_is_set` (`NBG-022`, kind: `Definitional`)
- **Statement (Unicode):** `Π(X:Class), (set(X) ↔ (∃(Y:Class)((X ∈ Y))))`
- **Statement (ASCII):** `Pi(X:Class), (set(X) <-> (exists(Y:Class)((X in Y))))`
- **Proof Term:** `(λ(X:Class). ⟨(λ(h:set(X)). h), (λ(h:set(X)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-023 `thm_member_is_set` (Derived)

- **Identifier:** `thm_member_is_set` (`NBG-023`, kind: `Derived`)
- **Statement (Unicode):** `Π(z:Class), Π(A:Class), ((z ∈ A) → set(z))`
- **Statement (ASCII):** `Pi(z:Class), Pi(A:Class), ((z in A) -> set(z))`
- **Proof Term:** `(λ(z:Class). (λ(A:Class). (λ(h:(z ∈ A)). let asT:set(z) = (λ(C:Prop). (λ(k:Π(Y:Class), ((z ∈ Y) → C)). ((k A) h))) in asT)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-024 `def_is_proper` (Definitional)

- **Identifier:** `def_is_proper` (`NBG-024`, kind: `Definitional`)
- **Statement (Unicode):** `Π(K:Class), (proper(K) ↔ (set(K) → 𝟘))`
- **Statement (ASCII):** `Pi(K:Class), (proper(K) <-> (set(K) -> Void))`
- **Proof Term:** `(λ(K:Class). ⟨(λ(h:proper(K)). h), (λ(h:proper(K)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-025 `thm_emptyset_is_subclass` (Derived)

- **Identifier:** `thm_emptyset_is_subclass` (`NBG-025`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), ∀(z∈∅)((z ∈ X))`
- **Statement (ASCII):** `Pi(X:Class), forall(z in EmptySet)((z in X))`
- **Proof Term:** `(λ(X:Class). (λ(z:Class). (λ(h:(z ∈ ∅)). false_elim((z ∈ X), pst_empty_no_elements(z, h)))))`
- **Axioms Used:** `pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-026 `def_empty_set` (Definitional)

- **Identifier:** `def_empty_set` (`NBG-026`, kind: `Definitional`)
- **Statement (Unicode):** `Π(X:Class), ((X = ∅) ↔ (∀(z∈X)(𝟘)))`
- **Statement (ASCII):** `Pi(X:Class), ((X = EmptySet) <-> (forall(z in X)(Void)))`
- **Proof Term:** `(λ(X:Class). ⟨(λ(hEq:(X = ∅)). (λ(z:Class). (λ(hzX:(z ∈ X)). pst_empty_no_elements(z, ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) ∅) hEq) hzX))))), (λ(hNoElts:∀(z∈X)(𝟘)). (axm_extensionality(X, ∅) (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). false_elim((z ∈ ∅), ((hNoElts z) hzX))), thm_emptyset_is_subclass(X, z)⟩)))⟩)`
- **Axioms Used:** `pst_empty_no_elements, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-027 `def_universal_class` (Definitional)

- **Identifier:** `def_universal_class` (`NBG-027`, kind: `Definitional`)
- **Statement (Unicode):** `Π(X:Class), ((X = V) ↔ (Π(z:Class), ((z ∈ X) ↔ set(z))))`
- **Statement (ASCII):** `Pi(X:Class), ((X = V) <-> (Pi(z:Class), ((z in X) <-> set(z))))`
- **Proof Term:** `(λ(X:Class). ⟨(λ(hEq:(X = V)). (λ(z:Class). ⟨(λ(hzX:(z ∈ X)). fst(let asT:(set(z) × 𝟙) = ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) X) V) hEq) hzX) in asT)), (λ(hzSet:set(z)). ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(C:Class). (z ∈ C))) V) X) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) X) V) hEq)) ⟨hzSet, thm_true⟩))⟩)), (λ(hChar:Π(z:Class), ((z ∈ X) ↔ set(z))). (axm_extensionality(X, V) (λ(z:Class). ⟨(λ(_a:(z ∈ X)). ⟨(fst((hChar z)) _a), thm_true⟩), (λ(_b:(z ∈ V)). (snd((hChar z)) fst(let asT:(set(z) × 𝟙) = _b in asT)))⟩)))⟩)`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-028 `thm_every_set_in_v` (Derived)

- **Identifier:** `thm_every_set_in_v` (`NBG-028`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), (set(x) → (x ∈ V))`
- **Statement (ASCII):** `Pi(x:Class), (set(x) -> (x in V))`
- **Proof Term:** `(λ(x:Class). snd(((fst(def_universal_class(V)) refl(V)) x)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-029 `thm_in_v_is_set` (Derived)

- **Identifier:** `thm_in_v_is_set` (`NBG-029`, kind: `Derived`)
- **Statement (Unicode):** `∀(x∈V)(set(x))`
- **Statement (ASCII):** `forall(x in V)(set(x))`
- **Proof Term:** `(λ(x:Class). fst(((fst(def_universal_class(V)) refl(V)) x)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-030 `def_subclass` (Definitional)

- **Identifier:** `def_subclass` (`NBG-030`, kind: `Definitional`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), ((X ⊆ Y) ↔ (∀(z∈X)((z ∈ Y))))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), ((X c= Y) <-> (forall(z in X)((z in Y))))`
- **Proof Term:** `(λ(X:Class). (λ(Y:Class). ⟨(λ(h:(X ⊆ Y)). h), (λ(h:(X ⊆ Y)). h)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-031 `thm_subset_member` (Derived)

- **Identifier:** `thm_subset_member` (`NBG-031`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → ∀(z∈A)((z ∈ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> forall(z in A)((z in B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(s:(A ⊆ B)). (fst(def_subclass(A, B)) s))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-032 `thm_trans_member_subset` (Derived)

- **Identifier:** `thm_trans_member_subset` (`NBG-032`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Tr(a) → ((b ∈ a) → (b ⊆ a)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Tr(a) -> ((b in a) -> (b c= a)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(t:Tr(a)). (λ(k:(b ∈ a)). ((let asT:∀(B∈a)((B ⊆ a)) = t in asT b) k)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-033 `axm_extensionality` (Axiomatic)

- **Identifier:** `axm_extensionality` (`NBG-033`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), ((Π(z:Class), ((z ∈ X) ↔ (z ∈ Y))) → (X = Y))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), ((Pi(z:Class), ((z in X) <-> (z in Y))) -> (X = Y))`
- **Proof Term:** `axm_extensionality`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-034 `axm_heredity` (Axiomatic)

- **Identifier:** `axm_heredity` (`NBG-034`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (((A ⊆ B) × set(B)) → set(A))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (((A c= B) * set(B)) -> set(A))`
- **Proof Term:** `axm_heredity`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-035 `axm_exponent` (Axiomatic)

- **Identifier:** `axm_exponent` (`NBG-035`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(x:Class), (set(x) → set(𝒫(x)))`
- **Statement (ASCII):** `Pi(x:Class), (set(x) -> set(Power(x)))`
- **Proof Term:** `axm_exponent`
- **Axioms Used:** `axm_exponent`
- **Definitions Used:** `(none)`

### NBG-036 `axm_regularity` (Axiomatic)

- **Identifier:** `axm_regularity` (`NBG-036`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(X:Class), ((𝒫(X) ⊆ X) → (V ⊆ X))`
- **Statement (ASCII):** `Pi(X:Class), ((Power(X) c= X) -> (V c= X))`
- **Proof Term:** `axm_regularity`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-037 `def_ord` (Definitional)

- **Identifier:** `def_ord` (`NBG-037`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), (Ord(A) ↔ (Tr(A) × (∀(B∈A)(Tr(B)))))`
- **Statement (ASCII):** `Pi(A:Class), (Ord(A) <-> (Tr(A) * (forall(B in A)(Tr(B)))))`
- **Proof Term:** `(λ(A:Class). ⟨(λ(h:Ord(A)). h), (λ(h:Ord(A)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-038 `axm_global_choice` (Axiomatic)

- **Identifier:** `axm_global_choice` (`NBG-038`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(A:Class), ((∃(x:Class)((x ∈ A))) → (choice(A) ∈ A))`
- **Statement (ASCII):** `Pi(A:Class), ((exists(x:Class)((x in A))) -> (choice(A) in A))`
- **Proof Term:** `axm_global_choice`
- **Axioms Used:** `axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-039 `thm_subset_refl` (Derived)

- **Identifier:** `thm_subset_refl` (`NBG-039`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), ∀(z∈X)((z ∈ X))`
- **Statement (ASCII):** `Pi(X:Class), forall(z in X)((z in X))`
- **Proof Term:** `(λ(X:Class). (λ(z:Class). (λ(hz:(z ∈ X)). hz)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-040 `thm_subset_trans` (Derived)

- **Identifier:** `thm_subset_trans` (`NBG-040`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), Π(Z:Class), ((∀(z∈X)((z ∈ Y))) → ((∀(z∈Y)((z ∈ Z))) → ∀(z∈X)((z ∈ Z))))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), Pi(Z:Class), ((forall(z in X)((z in Y))) -> ((forall(z in Y)((z in Z))) -> forall(z in X)((z in Z))))`
- **Proof Term:** `(λ(X:Class). (λ(Y:Class). (λ(Z:Class). (λ(h1:∀(z∈X)((z ∈ Y))). (λ(h2:∀(z∈Y)((z ∈ Z))). (λ(z:Class). (λ(hz:(z ∈ X)). ((h2 z) ((h1 z) hz)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-041 `def_dunaev_opair` (Definitional)

- **Identifier:** `def_dunaev_opair` (`NBG-041`, kind: `Definitional`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Pair(a, b) = DOPair(a, b))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Pair(a, b) = DOPair(a, b))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). refl(DOPair(a, b))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-042 `def_relational_func` (Definitional)

- **Identifier:** `def_relational_func` (`NBG-042`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), (function(F) ↔ (Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ F) × (DOPair(x, z) ∈ F)) → (y = z))))`
- **Statement (ASCII):** `Pi(F:Class), (function(F) <-> (Pi(x:Class), Pi(y:Class), Pi(z:Class), (((DOPair(x, y) in F) * (DOPair(x, z) in F)) -> (y = z))))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(h:function(F)). h), (λ(h:function(F)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-043 `thm_zero_is_nat` (Derived)

- **Identifier:** `thm_zero_is_nat` (`NBG-043`, kind: `Derived`)
- **Statement (Unicode):** `(0 = 0)`
- **Statement (ASCII):** `(0 = 0)`
- **Proof Term:** `refl(0)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-044 `thm_succ_preserves_nat` (Derived)

- **Identifier:** `thm_succ_preserves_nat` (`NBG-044`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), (succ(n) = succ(n))`
- **Statement (ASCII):** `Pi(n:Nat), (succ(n) = succ(n))`
- **Proof Term:** `(λ(n:Nat). refl(succ(n)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-045 `thm_zero_not_succ` (Derived)

- **Identifier:** `thm_zero_not_succ` (`NBG-045`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), Π(h:(succ(n) = 0)), 𝟘`
- **Statement (ASCII):** `Pi(n:Nat), Pi(h:(succ(n) = 0)), Void`
- **Proof Term:** `(λ(n:Nat). (λ(h:(succ(n) = 0)). pst_peano_zero_not_succ(n, h)))`
- **Axioms Used:** `pst_peano_zero_not_succ`
- **Definitions Used:** `(none)`

### NBG-046 `thm_succ_injective` (Derived)

- **Identifier:** `thm_succ_injective` (`NBG-046`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), Π(m:Nat), Π(h:(succ(n) = succ(m))), (n = m)`
- **Statement (ASCII):** `Pi(n:Nat), Pi(m:Nat), Pi(h:(succ(n) = succ(m))), (n = m)`
- **Proof Term:** `(λ(n:Nat). (λ(m:Nat). (λ(h:(succ(n) = succ(m))). (pst_peano_succ_inj(n, m) h))))`
- **Axioms Used:** `pst_peano_succ_inj`
- **Definitions Used:** `(none)`

### NBG-047 `thm_add_zero_left` (Derived)

- **Identifier:** `thm_add_zero_left` (`NBG-047`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), (nat_rec((λ(_:Nat). Nat), n, (λ(_:Nat). (λ(ih:Nat). succ(ih))), 0) = n)`
- **Statement (ASCII):** `Pi(n:Nat), (nat_rec((fun (_:Nat). Nat), n, (fun (_:Nat). (fun (ih:Nat). succ(ih))), 0) = n)`
- **Proof Term:** `(λ(n:Nat). refl(n))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-048 `thm_mathematical_induction` (Derived)

- **Identifier:** `thm_mathematical_induction` (`NBG-048`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(Nat → Prop)), Π(base:(P 0)), Π(step:Π(n:Nat), Π(ih:(P n)), (P succ(n))), Π(n:Nat), (P n)`
- **Statement (ASCII):** `Pi(P:(Nat -> Prop)), Pi(base:(P 0)), Pi(step:Pi(n:Nat), Pi(ih:(P n)), (P succ(n))), Pi(n:Nat), (P n)`
- **Proof Term:** `(λ(P:(Nat → Prop)). (λ(base:(P 0)). (λ(step:Π(n:Nat), Π(ih:(P n)), (P succ(n))). (λ(n:Nat). nat_rec(P, base, step, n)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-049 `thm_v_ind` (Derived)

- **Identifier:** `thm_v_ind` (`NBG-049`, kind: `Derived`)
- **Statement (Unicode):** `Ind(V)`
- **Statement (ASCII):** `Ind(V)`
- **Proof Term:** `pst_ind_intro(V, ⟨thm_every_set_in_v(∅, pst_empty_set), (λ(y:Class). (λ(hyInV:(y ∈ V)). thm_every_set_in_v(SuccOrd(y), pst_ord_succ_set(y, thm_in_v_is_set(y, hyInV)))))⟩)`
- **Axioms Used:** `pst_ind_intro, pst_empty_set, pst_ord_succ_set, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-050 `def_omega` (Definitional)

- **Identifier:** `def_omega` (`NBG-050`, kind: `Definitional`)
- **Statement (Unicode):** `Π(x:Class), ((x ∈ ω) ↔ (Π(Q:Class), (Ind(Q) → (x ∈ Q))))`
- **Statement (ASCII):** `Pi(x:Class), ((x in omega) <-> (Pi(Q:Class), (Ind(Q) -> (x in Q))))`
- **Proof Term:** `(λ(x:Class). ⟨(λ(h:(x ∈ ω)). h), (λ(h:(x ∈ ω)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-051 `axm_omega_set` (Axiomatic)

- **Identifier:** `axm_omega_set` (`NBG-051`, kind: `Axiomatic`)
- **Statement (Unicode):** `set(ω)`
- **Statement (ASCII):** `set(omega)`
- **Proof Term:** `axm_omega_set`
- **Axioms Used:** `axm_omega_set`
- **Definitions Used:** `(none)`

### NBG-052 `thm_cantor_diagonal_subset` (Derived)

- **Identifier:** `thm_cantor_diagonal_subset` (`NBG-052`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(f:Class), (Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ⊆ A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(f:Class), (Kappa((fun (v:Class). ((v in A) * (exists(w:Class)(((DOPair(w, v) in f) * ((v in w) -> Void))))))) c= A)`
- **Proof Term:** `(λ(A:Class). (λ(f:Class). let asT:(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ⊆ A) = (λ(z:Class). (λ(hz:(z ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))))). fst(snd(let asT:(set(z) × ((z ∈ A) × (∃(w:Class)(((DOPair(w, z) ∈ f) × ((z ∈ w) → 𝟘)))))) = hz in asT)))) in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-053 `thm_cantor_diagonal_not_value` (Derived)

- **Identifier:** `thm_cantor_diagonal_not_value` (`NBG-053`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(f:Class), ∀(d∈A)(((DOPair(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), d) ∈ f) → ((Π(x:Class), Π(u:Class), ((DOPair(x, d) ∈ f) → ((DOPair(u, d) ∈ f) → (x = u)))) → 𝟘)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(f:Class), forall(d in A)(((DOPair(Kappa((fun (v:Class). ((v in A) * (exists(w:Class)(((DOPair(w, v) in f) * ((v in w) -> Void))))))), d) in f) -> ((Pi(x:Class), Pi(u:Class), ((DOPair(x, d) in f) -> ((DOPair(u, d) in f) -> (x = u)))) -> Void)))`
- **Proof Term:** `(λ(A:Class). (λ(f:Class). (λ(d:Class). (λ(hd:(d ∈ A)). (λ(hv:(DOPair(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), d) ∈ f)). (λ(one:Π(x:Class), Π(u:Class), ((DOPair(x, d) ∈ f) → ((DOPair(u, d) ∈ f) → (x = u)))). ((λ(outside:((d ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) → 𝟘)). (outside let asT:(d ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) = let asT:(set(d) × ((d ∈ A) × (∃(w:Class)(((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘)))))) = ⟨(thm_member_is_set(d, A) hd), let asT:((d ∈ A) × (∃(w:Class)(((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘))))) = ⟨hd, (λ(C:Prop). (λ(k:Π(x:Class), (((DOPair(x, d) ∈ f) × ((d ∈ x) → 𝟘)) → C)). ((k Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) let asT:((DOPair(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), d) ∈ f) × ((d ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) → 𝟘)) = ⟨hv, outside⟩ in asT)))⟩ in asT⟩ in asT in asT)) (λ(e:(d ∈ Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))))). ((snd(snd(let asT:(set(d) × ((d ∈ A) × (∃(w:Class)(((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘)))))) = e in asT)) 𝟘) (λ(w:Class). (λ(hw:((DOPair(w, d) ∈ f) × ((d ∈ w) → 𝟘))). (snd(hw) transport(Class, (λ(q:Class). (d ∈ q)), Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), w, ((((one Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) w) hv) fst(hw)), e)))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-054 `thm_card_bound_intro` (Derived)

- **Identifier:** `thm_card_bound_intro` (`NBG-054`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ∀(y∈On)(((K ≼ y) → (y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))))`
- **Statement (ASCII):** `Pi(K:Class), forall(y in On)(((K <= y) -> (y in Kappa((fun (a:Class). ((a in On) * (K <= a)))))))`
- **Proof Term:** `(λ(K:Class). (λ(y:Class). (λ(hy:(y ∈ On)). (λ(le:(K ≼ y)). let asT:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a))))) = let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = ⟨(thm_member_is_set(y, On) hy), let asT:((y ∈ On) × (K ≼ y)) = ⟨hy, le⟩ in asT⟩ in asT in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-055 `thm_card_bound_on` (Derived)

- **Identifier:** `thm_card_bound_on` (`NBG-055`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((y ∈ On))`
- **Statement (ASCII):** `Pi(K:Class), forall(y in Kappa((fun (a:Class). ((a in On) * (K <= a)))))((y in On))`
- **Proof Term:** `(λ(K:Class). (λ(y:Class). (λ(h:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). fst(snd(let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = h in asT)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-056 `thm_card_bound_le` (Derived)

- **Identifier:** `thm_card_bound_le` (`NBG-056`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((K ≼ y))`
- **Statement (ASCII):** `Pi(K:Class), forall(y in Kappa((fun (a:Class). ((a in On) * (K <= a)))))((K <= y))`
- **Proof Term:** `(λ(K:Class). (λ(y:Class). (λ(h:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). snd(snd(let asT:(set(y) × ((y ∈ On) × (K ≼ y))) = h in asT)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-057 `thm_cardinality_member_intro` (Derived)

- **Identifier:** `thm_cardinality_member_intro` (`NBG-057`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ∀(z∈On)(((∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))) → (z ∈ CardOf(K))))`
- **Statement (ASCII):** `Pi(K:Class), forall(z in On)(((forall(y in Kappa((fun (a:Class). ((a in On) * (K <= a)))))((z in y))) -> (z in CardOf(K))))`
- **Proof Term:** `(λ(K:Class). (λ(z:Class). (λ(hz:(z ∈ On)). (λ(below:∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))). let asT:(z ∈ CardOf(K)) = let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))))) = ⟨hz, let asT:(set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y)))) = ⟨(thm_member_is_set(z, On) hz), below⟩ in asT⟩ in asT in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-058 `thm_cardinality_member_on` (Derived)

- **Identifier:** `thm_cardinality_member_on` (`NBG-058`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ∀(z∈CardOf(K))((z ∈ On))`
- **Statement (ASCII):** `Pi(K:Class), forall(z in CardOf(K))((z in On))`
- **Proof Term:** `(λ(K:Class). (λ(z:Class). (λ(h:(z ∈ CardOf(K))). fst(let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))))) = h in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-059 `thm_cardinality_member_below` (Derived)

- **Identifier:** `thm_cardinality_member_below` (`NBG-059`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ∀(z∈CardOf(K))(∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y)))`
- **Statement (ASCII):** `Pi(K:Class), forall(z in CardOf(K))(forall(y in Kappa((fun (a:Class). ((a in On) * (K <= a)))))((z in y)))`
- **Proof Term:** `(λ(K:Class). (λ(z:Class). (λ(h:(z ∈ CardOf(K))). snd(snd(let asT:((z ∈ On) × (set(z) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((z ∈ y))))) = h in asT)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-060 `thm_omega_ind` (Derived)

- **Identifier:** `thm_omega_ind` (`NBG-060`, kind: `Derived`)
- **Statement (Unicode):** `Ind(ω)`
- **Statement (ASCII):** `Ind(omega)`
- **Proof Term:** `pst_ind_intro(ω, ⟨(snd(def_omega(∅)) (λ(Q:Class). (λ(hIndQ:Ind(Q)). fst(pst_ind_elim(Q, hIndQ))))), (λ(y:Class). (λ(hyInOmega:(y ∈ ω)). (snd(def_omega(SuccOrd(y))) (λ(Q:Class). (λ(hIndQ:Ind(Q)). ((snd(pst_ind_elim(Q, hIndQ)) y) (((fst(def_omega(y)) hyInOmega) Q) hIndQ)))))))⟩)`
- **Axioms Used:** `pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-061 `thm_emptyset_in_omega` (Derived)

- **Identifier:** `thm_emptyset_in_omega` (`NBG-061`, kind: `Derived`)
- **Statement (Unicode):** `(∅ ∈ ω)`
- **Statement (ASCII):** `(EmptySet in omega)`
- **Proof Term:** `fst(pst_ind_elim(ω, thm_omega_ind))`
- **Axioms Used:** `pst_ind_elim, pst_ind_intro`
- **Definitions Used:** `(none)`

### NBG-062 `thm_successor_in_omega` (Derived)

- **Identifier:** `thm_successor_in_omega` (`NBG-062`, kind: `Derived`)
- **Statement (Unicode):** `∀(x∈ω)((SuccOrd(x) ∈ ω))`
- **Statement (ASCII):** `forall(x in omega)((SuccOrd(x) in omega))`
- **Proof Term:** `snd(pst_ind_elim(ω, thm_omega_ind))`
- **Axioms Used:** `pst_ind_elim, pst_ind_intro`
- **Definitions Used:** `(none)`

### NBG-063 `thm_tr_omega` (Derived)

- **Identifier:** `thm_tr_omega` (`NBG-063`, kind: `Derived`)
- **Statement (Unicode):** `Tr(ω)`
- **Statement (ASCII):** `Tr(omega)`
- **Proof Term:** `pst_omega_trans_from_ind(thm_omega_ind, pst_omega_elements_trans)`
- **Axioms Used:** `pst_omega_trans_from_ind, pst_omega_elements_trans, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-064 `thm_ord_omega` (Derived)

- **Identifier:** `thm_ord_omega` (`NBG-064`, kind: `Derived`)
- **Statement (Unicode):** `Ord(ω)`
- **Statement (ASCII):** `Ord(omega)`
- **Proof Term:** `(snd(def_ord(ω)) ⟨thm_tr_omega, pst_omega_elements_trans⟩)`
- **Axioms Used:** `pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-065 `thm_omega_in_on` (Derived)

- **Identifier:** `thm_omega_in_on` (`NBG-065`, kind: `Derived`)
- **Statement (Unicode):** `(ω ∈ On)`
- **Statement (ASCII):** `(omega in On)`
- **Proof Term:** `pst_on_intro(ω, ⟨axm_omega_set, thm_ord_omega⟩)`
- **Axioms Used:** `pst_on_intro, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-066 `thm_successor_is_ordinal` (Derived)

- **Identifier:** `thm_successor_is_ordinal` (`NBG-066`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((SuccOrd(a) ∈ On))`
- **Statement (ASCII):** `forall(a in On)((SuccOrd(a) in On))`
- **Proof Term:** `(λ(a:Class). (λ(h:(a ∈ On)). pst_on_intro(SuccOrd(a), ⟨pst_ord_succ_set(a, fst(pst_on_elim(a, h))), pst_ord_succ_ord(a, pst_on_elim(a, h))⟩)))`
- **Axioms Used:** `pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-067 `thm_on_ind` (Derived)

- **Identifier:** `thm_on_ind` (`NBG-067`, kind: `Derived`)
- **Statement (Unicode):** `((∅ ∈ On) × (∀(a∈On)((SuccOrd(a) ∈ On))))`
- **Statement (ASCII):** `((EmptySet in On) * (forall(a in On)((SuccOrd(a) in On))))`
- **Proof Term:** `⟨pst_on_intro(∅, ⟨pst_empty_set, pst_empty_ord⟩), thm_successor_is_ordinal⟩`
- **Axioms Used:** `pst_on_intro, pst_empty_set, pst_empty_ord, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-068 `def_is_card` (Definitional)

- **Identifier:** `def_is_card` (`NBG-068`, kind: `Definitional`)
- **Statement (Unicode):** `Π(C:Class), (Card(C) ↔ (∃(K:Class)((CardOf(K) = C))))`
- **Statement (ASCII):** `Pi(C:Class), (Card(C) <-> (exists(K:Class)((CardOf(K) = C))))`
- **Proof Term:** `(λ(C:Class). ⟨(λ(h:Card(C)). h), (λ(h:Card(C)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-069 `thm_on_card` (Derived)

- **Identifier:** `thm_on_card` (`NBG-069`, kind: `Derived`)
- **Statement (Unicode):** `Card(On)`
- **Statement (ASCII):** `Card(On)`
- **Proof Term:** `(snd(def_is_card(On)) (λ(C:Prop). (λ(k:Π(x:Class), ((CardOf(x) = On) → C)). ((k V) let emptyFamily%:∀(a%∈Kappa((λ(a:Class). ((a ∈ On) × (V ≼ a)))))(𝟘) = (λ(a%:Class). (λ(ha%:(a% ∈ Kappa((λ(a:Class). ((a ∈ On) × (V ≼ a)))))). let elig%:(set(a%) × ((a% ∈ On) × (V ≼ a%))) = ha% in let setA%:set(a%) = fst(elig%) in ((let asT:∃(x:Class)(((x : V → a%) × Injective(x))) = snd(snd(elig%)) in asT 𝟘) (λ(f%:Class). (λ(graph%:((f% : V → a%) × Injective(f%))). ((((snd(snd(let asT:(function(f%) × ((∀(p∈f%)(∃(x∈V)(∃(x1∈a%)((p = DOPair(x, x1)))))) × (∀(x∈V)(∃(x1∈a%)((DOPair(x, x1) ∈ f%)))))) = fst(graph%) in asT)) Kappa((λ(v:Class). ((v ∈ a%) × (∃(w:Class)(((DOPair(w, v) ∈ f%) × ((v ∈ w) → 𝟘)))))))) let asT:(set(Kappa((λ(v:Class). ((v ∈ a%) × (∃(w:Class)(((DOPair(w, v) ∈ f%) × ((v ∈ w) → 𝟘)))))))) × 𝟙) = ⟨(axm_heredity(Kappa((λ(v:Class). ((v ∈ a%) × (∃(w:Class)(((DOPair(w, v) ∈ f%) × ((v ∈ w) → 𝟘))))))), a%) ⟨thm_cantor_diagonal_subset(a%, f%), setA%⟩), thm_true⟩ in asT) 𝟘) (λ(z%:Class). (λ(output%:((z% ∈ a%) × (DOPair(Kappa((λ(v:Class). ((v ∈ a%) × (∃(w:Class)(((DOPair(w, v) ∈ f%) × ((v ∈ w) → 𝟘))))))), z%) ∈ f%))). ((((thm_cantor_diagonal_not_value(a%, f%) z%) fst(output%)) snd(output%)) let asT:Π(x%:Class), Π(u%:Class), ((DOPair(x%, z%) ∈ f%) → ((DOPair(u%, z%) ∈ f%) → (x% = u%))) = (let asT:Π(y:Class), AtMostOne((λ(x:Class). (DOPair(x, y) ∈ f%))) = snd(graph%) in asT z%) in asT))))))))) in (axm_extensionality(CardOf(V), On) (λ(z%:Class). ⟨(λ(h%:(z% ∈ CardOf(V))). fst(let asT:((z% ∈ On) × (z% ∈ ⋂(Kappa((λ(a:Class). ((a ∈ On) × (V ≼ a))))))) = h% in asT)), (λ(h%:(z% ∈ On)). let asT:((z% ∈ On) × (z% ∈ ⋂(Kappa((λ(a:Class). ((a ∈ On) × (V ≼ a))))))) = ⟨h%, let asT:(set(z%) × (∀(a%∈Kappa((λ(a:Class). ((a ∈ On) × (V ≼ a)))))((z% ∈ a%)))) = ⟨(thm_member_is_set(z%, On) h%), (λ(a%:Class). (λ(ha%:(a% ∈ Kappa((λ(a:Class). ((a ∈ On) × (V ≼ a)))))). false_elim((z% ∈ a%), ((emptyFamily% a%) ha%))))⟩ in asT⟩ in asT)⟩))))))`
- **Axioms Used:** `axm_heredity, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-070 `thm_v_not_card` (Derived)

- **Identifier:** `thm_v_not_card` (`NBG-070`, kind: `Derived`)
- **Statement (Unicode):** `(Card(V) → 𝟘)`
- **Statement (ASCII):** `(Card(V) -> Void)`
- **Proof Term:** `(λ(hCardV:Card(V)). (((fst(def_is_card(V)) hCardV) 𝟘) (λ(K:Class). (λ(hEqV:(CardOf(K) = V)). pst_cardof_never_v(K, hEqV)))))`
- **Axioms Used:** `pst_cardof_never_v`
- **Definitions Used:** `(none)`

### NBG-071 `axm_tarski_universes` (Axiomatic)

- **Identifier:** `axm_tarski_universes` (`NBG-071`, kind: `Axiomatic`)
- **Statement (Unicode):** `Π(X:Class), (set(X) → ∃(U:Class)((universe(U) × (X ∈ U))))`
- **Statement (ASCII):** `Pi(X:Class), (set(X) -> exists(U:Class)((universe(U) * (X in U))))`
- **Proof Term:** `axm_tarski_universes`
- **Axioms Used:** `axm_tarski_universes`
- **Definitions Used:** `(none)`

### NBG-072 `def_binary_union` (Definitional)

- **Identifier:** `def_binary_union` (`NBG-072`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(z:Class), ((z ∈ (A ∪ B)) ↔ ((z ∈ A) ∨ (z ∈ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(z:Class), ((z in (A u+ B)) <-> ((z in A) \/ (z in B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∪ B))). h), (λ(h:(z ∈ (A ∪ B))). h)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-073 `def_binary_inter` (Definitional)

- **Identifier:** `def_binary_inter` (`NBG-073`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(z:Class), ((z ∈ (A ∩ B)) ↔ ((z ∈ A) × (z ∈ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(z:Class), ((z in (A n* B)) <-> ((z in A) * (z in B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(z:Class). ⟨(λ(h:(z ∈ (A ∩ B))). h), (λ(h:(z ∈ (A ∩ B))). h)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-074 `def_unary_union` (Definitional)

- **Identifier:** `def_unary_union` (`NBG-074`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(z:Class), ((z ∈ ⋃(A)) ↔ (∃(y∈A)((z ∈ y))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(z:Class), ((z in Union(A)) <-> (exists(y in A)((z in y))))`
- **Proof Term:** `(λ(A:Class). (λ(z:Class). ⟨(λ(h:(z ∈ ⋃(A))). h), (λ(h:(z ∈ ⋃(A))). h)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-075 `def_unary_inter` (Definitional)

- **Identifier:** `def_unary_inter` (`NBG-075`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(z:Class), ((z ∈ ⋂(A)) ↔ (set(z) × (∀(y∈A)((z ∈ y)))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(z:Class), ((z in Inter(A)) <-> (set(z) * (forall(y in A)((z in y)))))`
- **Proof Term:** `(λ(A:Class). (λ(z:Class). ⟨(λ(h:(z ∈ ⋂(A))). h), (λ(h:(z ∈ ⋂(A))). h)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-076 `def_singleton` (Definitional)

- **Identifier:** `def_singleton` (`NBG-076`, kind: `Definitional`)
- **Statement (Unicode):** `Π(a:Class), Π(z:Class), ((z ∈ {a}) ↔ (set(a) × (z = a)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(z:Class), ((z in {a}) <-> (set(a) * (z = a)))`
- **Proof Term:** `(λ(a:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a})). h), (λ(h:(z ∈ {a})). h)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-077 `def_upair` (Definitional)

- **Identifier:** `def_upair` (`NBG-077`, kind: `Definitional`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(z:Class), ((z ∈ {a, b}) ↔ (set(z) × ((z = a) ∨ (z = b))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(z:Class), ((z in {a, b}) <-> (set(z) * ((z = a) \/ (z = b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(z:Class). ⟨(λ(h:(z ∈ {a, b})). h), (λ(h:(z ∈ {a, b})). h)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-078 `thm_russell_class_not_set` (Derived)

- **Identifier:** `thm_russell_class_not_set` (`NBG-078`, kind: `Derived`)
- **Statement (Unicode):** `((∃(R:Class)((set(R) × (Π(x:Class), ((x ∈ R) ↔ (set(x) × ((x ∈ x) → 𝟘))))))) → 𝟘)`
- **Statement (ASCII):** `((exists(R:Class)((set(R) * (Pi(x:Class), ((x in R) <-> (set(x) * ((x in x) -> Void))))))) -> Void)`
- **Proof Term:** `(λ(hExists:∃(R:Class)((set(R) × (Π(x:Class), ((x ∈ R) ↔ (set(x) × ((x ∈ x) → 𝟘))))))). ((hExists 𝟘) (λ(R:Class). (λ(hPairR:(set(R) × (Π(x:Class), ((x ∈ R) ↔ (set(x) × ((x ∈ x) → 𝟘)))))). ((λ(hIn:(R ∈ R)). (snd((fst((snd(hPairR) R)) hIn)) hIn)) (snd((snd(hPairR) R)) ⟨fst(hPairR), (λ(hIn:(R ∈ R)). (snd((fst((snd(hPairR) R)) hIn)) hIn))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-079 `thm_dunaev_tagged_pair_proj` (Derived)

- **Identifier:** `thm_dunaev_tagged_pair_proj` (`NBG-079`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((pr1(DOPair(A, B)) = A) × (pr2(DOPair(A, B)) = B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((pr1(DOPair(A, B)) = A) * (pr2(DOPair(A, B)) = B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). ⟨pst_dunaev_pr1(A, B), pst_dunaev_pr2(A, B)⟩))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-080 `thm_dunaev_pair_injectivity` (Derived)

- **Identifier:** `thm_dunaev_pair_injectivity` (`NBG-080`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), Π(D:Class), ((DOPair(A, B) = DOPair(C, D)) → ((A = C) × (B = D)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), Pi(D:Class), ((DOPair(A, B) = DOPair(C, D)) -> ((A = C) * (B = D)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(D:Class). (λ(hEq:(DOPair(A, B) = DOPair(C, D))). ⟨((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(C, D))) C) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) A) pr1(DOPair(A, B))) pr1(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(A, B))) A) fst(thm_dunaev_tagged_pair_proj(A, B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr1(p1) = pr1(w))), p1, p2, h, refl(pr1(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) fst(thm_dunaev_tagged_pair_proj(C, D))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(C, D))) D) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) B) pr2(DOPair(A, B))) pr2(DOPair(C, D))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr2(DOPair(A, B))) B) snd(thm_dunaev_tagged_pair_proj(A, B)))) ((((λ(p1:Class). (λ(p2:Class). (λ(h:(p1 = p2)). transport(Class, (λ(w:Class). (pr2(p1) = pr2(w))), p1, p2, h, refl(pr2(p1)))))) DOPair(A, B)) DOPair(C, D)) hEq))) snd(thm_dunaev_tagged_pair_proj(C, D)))⟩)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-081 `thm_empty_set_elim` (Derived)

- **Identifier:** `thm_empty_set_elim` (`NBG-081`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), ((∀(z∈X)(𝟘)) → (X = ∅))`
- **Statement (ASCII):** `Pi(X:Class), ((forall(z in X)(Void)) -> (X = EmptySet))`
- **Proof Term:** `(λ(X:Class). snd(def_empty_set(X)))`
- **Axioms Used:** `pst_empty_no_elements, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-082 `thm_emptyset_in_v` (Derived)

- **Identifier:** `thm_emptyset_in_v` (`NBG-082`, kind: `Derived`)
- **Statement (Unicode):** `(∅ ∈ V)`
- **Statement (ASCII):** `(EmptySet in V)`
- **Proof Term:** `thm_every_set_in_v(∅, pst_empty_set)`
- **Axioms Used:** `pst_empty_set, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-083 `thm_omega_in_v` (Derived)

- **Identifier:** `thm_omega_in_v` (`NBG-083`, kind: `Derived`)
- **Statement (Unicode):** `(ω ∈ V)`
- **Statement (ASCII):** `(omega in V)`
- **Proof Term:** `thm_every_set_in_v(ω, axm_omega_set)`
- **Axioms Used:** `axm_omega_set, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-084 `thm_power_omega_is_set` (Derived)

- **Identifier:** `thm_power_omega_is_set` (`NBG-084`, kind: `Derived`)
- **Statement (Unicode):** `set(𝒫(ω))`
- **Statement (ASCII):** `set(Power(omega))`
- **Proof Term:** `axm_exponent(ω, axm_omega_set)`
- **Axioms Used:** `axm_exponent, axm_omega_set`
- **Definitions Used:** `(none)`

### NBG-085 `thm_singleton_self_in` (Derived)

- **Identifier:** `thm_singleton_self_in` (`NBG-085`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set(a) → (a ∈ {a}))`
- **Statement (ASCII):** `Pi(a:Class), (set(a) -> (a in {a}))`
- **Proof Term:** `(λ(a:Class). (λ(hSetA:set(a)). (snd(def_singleton(a, a)) ⟨hSetA, refl(a)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-086 `thm_upair_left_in` (Derived)

- **Identifier:** `thm_upair_left_in` (`NBG-086`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (set(a) → (a ∈ {a, b}))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (set(a) -> (a in {a, b}))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(hSetA:set(a)). (snd((def_upair(a, b) a)) ⟨hSetA, (λ(C:Prop). (λ(l:((a = a) → C)). (λ(r:((a = b) → C)). (l refl(a)))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-087 `thm_upair_right_in` (Derived)

- **Identifier:** `thm_upair_right_in` (`NBG-087`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (set(b) → (b ∈ {a, b}))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (set(b) -> (b in {a, b}))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(hSetB:set(b)). (snd((def_upair(a, b) b)) ⟨hSetB, (λ(C:Prop). (λ(l:((b = a) → C)). (λ(r:((b = b) → C)). (r refl(b)))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-088 `thm_inter_subset_left` (Derived)

- **Identifier:** `thm_inter_subset_left` (`NBG-088`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) ⊆ A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) c= A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass((A ∩ B), A)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). fst((fst((def_binary_inter(A, B) z)) hz)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-089 `thm_inter_subset_right` (Derived)

- **Identifier:** `thm_inter_subset_right` (`NBG-089`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) ⊆ B)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) c= B)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass((A ∩ B), B)) (λ(z:Class). (λ(hz:(z ∈ (A ∩ B))). snd((fst((def_binary_inter(A, B) z)) hz)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-090 `thm_union_subset_left` (Derived)

- **Identifier:** `thm_union_subset_left` (`NBG-090`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (A ⊆ (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (A c= (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass(A, (A ∪ B))) (λ(z:Class). (λ(hz:(z ∈ A)). (snd((def_binary_union(A, B) z)) (λ(C:Prop). (λ(l:((z ∈ A) → C)). (λ(r:((z ∈ B) → C)). (l hz))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-091 `thm_union_subset_right` (Derived)

- **Identifier:** `thm_union_subset_right` (`NBG-091`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (B ⊆ (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (B c= (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass(B, (A ∪ B))) (λ(z:Class). (λ(hz:(z ∈ B)). (snd((def_binary_union(A, B) z)) (λ(C:Prop). (λ(l:((z ∈ A) → C)). (λ(r:((z ∈ B) → C)). (r hz))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-092 `thm_inter_idem_subset` (Derived)

- **Identifier:** `thm_inter_idem_subset` (`NBG-092`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ A) ⊆ A)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* A) c= A)`
- **Proof Term:** `(λ(A:Class). thm_inter_subset_left(A, A))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-093 `thm_union_idem_subset` (Derived)

- **Identifier:** `thm_union_idem_subset` (`NBG-093`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (A ⊆ (A ∪ A))`
- **Statement (ASCII):** `Pi(A:Class), (A c= (A u+ A))`
- **Proof Term:** `(λ(A:Class). thm_union_subset_left(A, A))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-094 `thm_inter_set_left` (Derived)

- **Identifier:** `thm_inter_set_left` (`NBG-094`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (set(A) → set((A ∩ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (set(A) -> set((A n* B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(hSetA:set(A)). (axm_heredity((A ∩ B), A) ⟨thm_inter_subset_left(A, B), hSetA⟩))))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-095 `thm_semi_singleton_sub_char` (Derived)

- **Identifier:** `thm_semi_singleton_sub_char` (`NBG-095`, kind: `Derived`)
- **Statement (Unicode):** `Π(s:Class), Π(A:Class), Π(x:Class), Π(y:Class), (((s ⊆ A) × (Π(u:Class), Π(v:Class), (((u ∈ s) × (v ∈ s)) → (u = v)))) → (((x ∈ s) × (y ∈ s)) → ((x ∈ A) × (x = y))))`
- **Statement (ASCII):** `Pi(s:Class), Pi(A:Class), Pi(x:Class), Pi(y:Class), (((s c= A) * (Pi(u:Class), Pi(v:Class), (((u in s) * (v in s)) -> (u = v)))) -> (((x in s) * (y in s)) -> ((x in A) * (x = y))))`
- **Proof Term:** `(λ(s:Class). (λ(A:Class). (λ(x:Class). (λ(y:Class). (λ(hSSS:((s ⊆ A) × (Π(u:Class), Π(v:Class), (((u ∈ s) × (v ∈ s)) → (u = v))))). (λ(hXY:((x ∈ s) × (y ∈ s))). ⟨(((thm_subset_member(s, A) fst(hSSS)) x) fst(hXY)), (((snd(hSSS) x) y) hXY)⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-096 `thm_family_value_eval` (Derived)

- **Identifier:** `thm_family_value_eval` (`NBG-096`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(x:Class), Π(z:Class), ((x ∈ Dom(F)) → ((Π(s:Class), ((DOPair(x, s) ∈ F) → (s ⊆ z))) → (ValOf(F, x) ⊆ z)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(x:Class), Pi(z:Class), ((x in Dom(F)) -> ((Pi(s:Class), ((DOPair(x, s) in F) -> (s c= z))) -> (ValOf(F, x) c= z)))`
- **Proof Term:** `(λ(F:Class). (λ(x:Class). (λ(z:Class). (λ(hx:(x ∈ Dom(F))). (λ(bound:Π(s:Class), ((DOPair(x, s) ∈ F) → (s ⊆ z))). (snd(def_subclass(ValOf(F, x), z)) (λ(u:Class). (λ(hu:(u ∈ ValOf(F, x))). (((let asT:Π(C:Prop), (((∃(s:Class)(((DOPair(x, s) ∈ F) × (u ∈ s)))) → C) → ((((∃(s:Class)((DOPair(x, s) ∈ F))) → 𝟘) → C) → C)) = snd(let asT:(set(u) × ((∃(s:Class)(((DOPair(x, s) ∈ F) × (u ∈ s)))) ∨ ((∃(s:Class)((DOPair(x, s) ∈ F))) → 𝟘))) = hu in asT) in asT (u ∈ z)) (λ(e:∃(s:Class)(((DOPair(x, s) ∈ F) × (u ∈ s)))). ((e (u ∈ z)) (λ(s:Class). (λ(hs:((DOPair(x, s) ∈ F) × (u ∈ s))). (((thm_subset_member(s, z) ((bound s) fst(hs))) u) snd(hs))))))) (λ(absent:((∃(s:Class)((DOPair(x, s) ∈ F))) → 𝟘)). false_elim((u ∈ z), (absent snd(let asT:(set(x) × (∃(s:Class)((DOPair(x, s) ∈ F)))) = hx in asT)))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-097 `thm_sigma_model_proj` (Derived)

- **Identifier:** `thm_sigma_model_proj` (`NBG-097`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(x:Class), Π(y:Class), ((DOPair(x, y) ∈ SigmaModel(F)) → ((x ∈ Dom(F)) × (y ∈ ValOf(F, x))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(x:Class), Pi(y:Class), ((DOPair(x, y) in SigmaModel(F)) -> ((x in Dom(F)) * (y in ValOf(F, x))))`
- **Proof Term:** `(λ(F:Class). (λ(x:Class). (λ(y:Class). (λ(p:(DOPair(x, y) ∈ SigmaModel(F))). p))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-098 `thm_pi_model_elim` (Derived)

- **Identifier:** `thm_pi_model_elim` (`NBG-098`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(x:Class), ((f ∈ PiModel(F)) → ((x ∈ Dom(F)) → (ValOf(f, x) ∈ ValOf(F, x))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(x:Class), ((f in PiModel(F)) -> ((x in Dom(F)) -> (ValOf(f, x) in ValOf(F, x))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(x:Class). (λ(hf:(f ∈ PiModel(F))). (snd(let asT:(set(f) × (∀(u∈Dom(F))((ValOf(f, u) ∈ ValOf(F, u))))) = hf in asT) x)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-099 `thm_if_dep_true_branch` (Derived)

- **Identifier:** `thm_if_dep_true_branch` (`NBG-099`, kind: `Derived`)
- **Statement (Unicode):** `Π(Phi:Prop), Π(T1:(Phi → Prop)), Π(T2:((Phi → 𝟘) → Prop)), (((Π(h:Phi), (T1 h)) × (Π(nh:(Phi → 𝟘)), (T2 nh))) → Π(h:Phi), (T1 h))`
- **Statement (ASCII):** `Pi(Phi:Prop), Pi(T1:(Phi -> Prop)), Pi(T2:((Phi -> Void) -> Prop)), (((Pi(h:Phi), (T1 h)) * (Pi(nh:(Phi -> Void)), (T2 nh))) -> Pi(h:Phi), (T1 h))`
- **Proof Term:** `(λ(Phi:Prop). (λ(T1:(Phi → Prop)). (λ(T2:((Phi → 𝟘) → Prop)). (λ(branches:((Π(h:Phi), (T1 h)) × (Π(nh:(Phi → 𝟘)), (T2 nh)))). (λ(h:Phi). (fst(branches) h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-100 `thm_if_dep_false_branch` (Derived)

- **Identifier:** `thm_if_dep_false_branch` (`NBG-100`, kind: `Derived`)
- **Statement (Unicode):** `Π(Phi:Prop), Π(T1:(Phi → Prop)), Π(T2:((Phi → 𝟘) → Prop)), (((Π(h:Phi), (T1 h)) × (Π(nh:(Phi → 𝟘)), (T2 nh))) → Π(nh:(Phi → 𝟘)), (T2 nh))`
- **Statement (ASCII):** `Pi(Phi:Prop), Pi(T1:(Phi -> Prop)), Pi(T2:((Phi -> Void) -> Prop)), (((Pi(h:Phi), (T1 h)) * (Pi(nh:(Phi -> Void)), (T2 nh))) -> Pi(nh:(Phi -> Void)), (T2 nh))`
- **Proof Term:** `(λ(Phi:Prop). (λ(T1:(Phi → Prop)). (λ(T2:((Phi → 𝟘) → Prop)). (λ(branches:((Π(h:Phi), (T1 h)) × (Π(nh:(Phi → 𝟘)), (T2 nh)))). (λ(nh:(Phi → 𝟘)). (snd(branches) nh))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-101 `thm_model_stratification_trans` (Derived)

- **Identifier:** `thm_model_stratification_trans` (`NBG-101`, kind: `Derived`)
- **Statement (Unicode):** `Π(W:Class), Π(E:Class), Π(T:Class), Π(F:Class), (((mu_A(W) ⊆ mu_A(E)) × ((mu_A(E) ⊆ mu_A(T)) × (mu_A(T) ⊆ mu_A(F)))) → (mu_A(W) ⊆ mu_A(F)))`
- **Statement (ASCII):** `Pi(W:Class), Pi(E:Class), Pi(T:Class), Pi(F:Class), (((mu_A(W) c= mu_A(E)) * ((mu_A(E) c= mu_A(T)) * (mu_A(T) c= mu_A(F)))) -> (mu_A(W) c= mu_A(F)))`
- **Proof Term:** `(λ(W:Class). (λ(E:Class). (λ(T:Class). (λ(F:Class). (λ(hStrat:((mu_A(W) ⊆ mu_A(E)) × ((mu_A(E) ⊆ mu_A(T)) × (mu_A(T) ⊆ mu_A(F))))). (snd(def_subclass(mu_A(W), mu_A(F))) (λ(z:Class). (λ(hz:(z ∈ mu_A(W))). (((thm_subset_member(mu_A(T), mu_A(F)) snd(snd(hStrat))) z) (((thm_subset_member(mu_A(E), mu_A(T)) fst(snd(hStrat))) z) (((thm_subset_member(mu_A(W), mu_A(E)) fst(hStrat)) z) hz)))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-102 `thm_dunaev_pair_fst_beta` (Derived)

- **Identifier:** `thm_dunaev_pair_fst_beta` (`NBG-102`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), (pr1(DOPair(x, y)) = x)`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), (pr1(DOPair(x, y)) = x)`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). pst_dunaev_pr1(x, y)))`
- **Axioms Used:** `pst_dunaev_pr1`
- **Definitions Used:** `(none)`

### NBG-103 `thm_dunaev_pair_snd_beta` (Derived)

- **Identifier:** `thm_dunaev_pair_snd_beta` (`NBG-103`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), (pr2(DOPair(x, y)) = y)`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), (pr2(DOPair(x, y)) = y)`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). pst_dunaev_pr2(x, y)))`
- **Axioms Used:** `pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-104 `thm_singleton_elem_eq` (Derived)

- **Identifier:** `thm_singleton_elem_eq` (`NBG-104`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), ∀(z∈{a})((z = a))`
- **Statement (ASCII):** `Pi(a:Class), forall(z in {a})((z = a))`
- **Proof Term:** `(λ(a:Class). (λ(z:Class). (λ(hz:(z ∈ {a})). snd((fst(def_singleton(a, z)) hz)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-105 `thm_singleton_subset_upair_left` (Derived)

- **Identifier:** `thm_singleton_subset_upair_left` (`NBG-105`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ({a} ⊆ {a, b})`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ({a} c= {a, b})`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (snd(def_subclass({a}, {a, b})) (λ(z:Class). (λ(hz:(z ∈ {a})). (snd((def_upair(a, b) z)) ⟨(thm_member_is_set(z, {a}) hz), (λ(C:Prop). (λ(l:((z = a) → C)). (λ(r:((z = b) → C)). (l (thm_singleton_elem_eq(a, z) hz)))))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-106 `thm_singleton_subset_upair_right` (Derived)

- **Identifier:** `thm_singleton_subset_upair_right` (`NBG-106`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ({b} ⊆ {a, b})`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ({b} c= {a, b})`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (snd(def_subclass({b}, {a, b})) (λ(z:Class). (λ(hz:(z ∈ {b})). (snd((def_upair(a, b) z)) ⟨(thm_member_is_set(z, {b}) hz), (λ(C:Prop). (λ(l:((z = a) → C)). (λ(r:((z = b) → C)). (r (thm_singleton_elem_eq(b, z) hz)))))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-107 `thm_inter_subset_union` (Derived)

- **Identifier:** `thm_inter_subset_union` (`NBG-107`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) ⊆ (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) c= (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (snd(def_subclass((A ∩ B), (A ∪ B))) (((thm_subset_trans((A ∩ B), A) (A ∪ B)) (thm_subset_member((A ∩ B), A) thm_inter_subset_left(A, B))) (thm_subset_member(A, (A ∪ B)) thm_union_subset_left(A, B))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-108 `thm_inter_set_right` (Derived)

- **Identifier:** `thm_inter_set_right` (`NBG-108`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (set(B) → set((A ∩ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (set(B) -> set((A n* B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(hSetB:set(B)). (axm_heredity((A ∩ B), B) ⟨thm_inter_subset_right(A, B), hSetB⟩))))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-109 `thm_emptyset_subset_all` (Derived)

- **Identifier:** `thm_emptyset_subset_all` (`NBG-109`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), (∅ ⊆ X)`
- **Statement (ASCII):** `Pi(X:Class), (EmptySet c= X)`
- **Proof Term:** `(λ(X:Class). (snd(def_subclass(∅, X)) thm_emptyset_is_subclass(X)))`
- **Axioms Used:** `pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-110 `thm_subset_antisym` (Derived)

- **Identifier:** `thm_subset_antisym` (`NBG-110`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:Class), Π(Y:Class), (((X ⊆ Y) × (Y ⊆ X)) → (X = Y))`
- **Statement (ASCII):** `Pi(X:Class), Pi(Y:Class), (((X c= Y) * (Y c= X)) -> (X = Y))`
- **Proof Term:** `(λ(X:Class). (λ(Y:Class). (λ(hSubPair:((X ⊆ Y) × (Y ⊆ X))). (axm_extensionality(X, Y) (λ(z:Class). ⟨((thm_subset_member(X, Y) fst(hSubPair)) z), ((thm_subset_member(Y, X) snd(hSubPair)) z)⟩)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-111 `thm_subset_v` (Derived)

- **Identifier:** `thm_subset_v` (`NBG-111`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (A ⊆ V)`
- **Statement (ASCII):** `Pi(A:Class), (A c= V)`
- **Proof Term:** `(λ(A:Class). (snd(def_subclass(A, V)) (λ(z:Class). (λ(hz:(z ∈ A)). thm_every_set_in_v(z, (thm_member_is_set(z, A) hz))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-112 `thm_singleton_in_v_if_set` (Derived)

- **Identifier:** `thm_singleton_in_v_if_set` (`NBG-112`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set({a}) → ({a} ∈ V))`
- **Statement (ASCII):** `Pi(a:Class), (set({a}) -> ({a} in V))`
- **Proof Term:** `(λ(a:Class). (λ(hSetSing:set({a})). thm_every_set_in_v({a}, hSetSing)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-113 `thm_power_omega_in_v` (Derived)

- **Identifier:** `thm_power_omega_in_v` (`NBG-113`, kind: `Derived`)
- **Statement (Unicode):** `(𝒫(ω) ∈ V)`
- **Statement (ASCII):** `(Power(omega) in V)`
- **Proof Term:** `thm_every_set_in_v(𝒫(ω), thm_power_omega_is_set)`
- **Axioms Used:** `axm_extensionality, axm_exponent, axm_omega_set`
- **Definitions Used:** `(none)`

### NBG-114 `thm_inter_subset_both` (Derived)

- **Identifier:** `thm_inter_subset_both` (`NBG-114`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (((A ∩ B) ⊆ A) × ((A ∩ B) ⊆ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (((A n* B) c= A) * ((A n* B) c= B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). ⟨thm_inter_subset_left(A, B), thm_inter_subset_right(A, B)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-115 `thm_semi_singleton_eq` (Derived)

- **Identifier:** `thm_semi_singleton_eq` (`NBG-115`, kind: `Derived`)
- **Statement (Unicode):** `Π(s:Class), Π(x:Class), Π(y:Class), ((Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v)))) → ((x ∈ s) → ((y ∈ s) → (x = y))))`
- **Statement (ASCII):** `Pi(s:Class), Pi(x:Class), Pi(y:Class), ((Pi(u:Class), Pi(v:Class), ((u in s) -> ((v in s) -> (u = v)))) -> ((x in s) -> ((y in s) -> (x = y))))`
- **Proof Term:** `(λ(s:Class). (λ(x:Class). (λ(y:Class). (λ(hSemi:Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v)))). (λ(hx:(x ∈ s)). (λ(hy:(y ∈ s)). ((((hSemi x) y) hx) hy)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-116 `thm_semi_singleton_subclass_proj` (Derived)

- **Identifier:** `thm_semi_singleton_subclass_proj` (`NBG-116`, kind: `Derived`)
- **Statement (Unicode):** `Π(s:Class), Π(A:Class), (((s ⊆ A) × (Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v))))) → ((s ⊆ A) × (Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v))))))`
- **Statement (ASCII):** `Pi(s:Class), Pi(A:Class), (((s c= A) * (Pi(u:Class), Pi(v:Class), ((u in s) -> ((v in s) -> (u = v))))) -> ((s c= A) * (Pi(u:Class), Pi(v:Class), ((u in s) -> ((v in s) -> (u = v))))))`
- **Proof Term:** `(λ(s:Class). (λ(A:Class). (λ(hSss:((s ⊆ A) × (Π(u:Class), Π(v:Class), ((u ∈ s) → ((v ∈ s) → (u = v)))))). ⟨fst(hSss), snd(hSss)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-117 `thm_class_lists_dunaev_step` (Derived)

- **Identifier:** `thm_class_lists_dunaev_step` (`NBG-117`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(L:Class), Π(x:Class), Π(xs:Class), ((Π(a:Class), Π(l:Class), ((a ∈ A) → ((l ∈ L) → (DOPair(a, l) ∈ L)))) → (((x ∈ A) × (xs ∈ L)) → (DOPair(x, xs) ∈ L)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(L:Class), Pi(x:Class), Pi(xs:Class), ((Pi(a:Class), Pi(l:Class), ((a in A) -> ((l in L) -> (DOPair(a, l) in L)))) -> (((x in A) * (xs in L)) -> (DOPair(x, xs) in L)))`
- **Proof Term:** `(λ(A:Class). (λ(L:Class). (λ(x:Class). (λ(xs:Class). (λ(hStep:Π(a:Class), Π(l:Class), ((a ∈ A) → ((l ∈ L) → (DOPair(a, l) ∈ L)))). (λ(hPair:((x ∈ A) × (xs ∈ L))). ((((hStep x) xs) fst(hPair)) snd(hPair))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-118 `thm_image_of_singleton` (Derived)

- **Identifier:** `thm_image_of_singleton` (`NBG-118`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(x:Class), (set(x) → (Image(F, {x}) = {ValOf(F, x)}))`
- **Statement (ASCII):** `Pi(F:Class), Pi(x:Class), (set(x) -> (Image(F, {x}) = {ValOf(F, x)}))`
- **Proof Term:** `(λ(F:Class). (λ(x:Class). (λ(hx:set(x)). (axm_extensionality(Image(F, {x}), {ValOf(F, x)}) (λ(y:Class). ⟨(λ(hy:(y ∈ Image(F, {x}))). let equal:(y = ValOf(F, x)) = ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(F, x)) y) ((snd(let asT:(set(y) × (∃(i∈{x})((ValOf(F, i) = y)))) = hy in asT) (ValOf(F, x) = y)) (λ(i:Class). (λ(hi:((i ∈ {x}) × (ValOf(F, i) = y))). transport(Class, (λ(k:Class). (ValOf(F, k) = y)), i, x, (thm_singleton_elem_eq(x, i) fst(hi)), snd(hi)))))) in ⟨transport(Class, (λ(z:Class). set(z)), y, ValOf(F, x), equal, fst(let asT:(set(y) × (∃(i∈{x})((ValOf(F, i) = y)))) = hy in asT)), equal⟩), (λ(hy:(y ∈ {ValOf(F, x)})). ⟨(λ(C:Prop). (λ(k:Π(A:Class), ((y ∈ A) → C)). ((k {ValOf(F, x)}) hy))), (λ(C:Prop). (λ(k:Π(i:Class), (((i ∈ {x}) × (ValOf(F, i) = y)) → C)). ((k x) ⟨thm_singleton_self_in(x, hx), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) ValOf(F, x)) (thm_singleton_elem_eq(ValOf(F, x), y) hy))⟩)))⟩)⟩)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-119 `thm_union_singleton` (Derived)

- **Identifier:** `thm_union_singleton` (`NBG-119`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (set(A) → (⋃({A}) = A))`
- **Statement (ASCII):** `Pi(A:Class), (set(A) -> (Union({A}) = A))`
- **Proof Term:** `(λ(A:Class). (λ(ha:set(A)). (axm_extensionality(⋃({A}), A) (λ(y:Class). ⟨(λ(hy:(y ∈ ⋃({A}))). ((let asT:∃(i∈{A})((y ∈ i)) = hy in asT (y ∈ A)) (λ(i:Class). (λ(hi:((i ∈ {A}) × (y ∈ i))). transport(Class, (λ(k:Class). (y ∈ k)), i, A, (thm_singleton_elem_eq(A, i) fst(hi)), snd(hi)))))), (λ(hy:(y ∈ A)). (λ(C:Prop). (λ(k:Π(i:Class), (((i ∈ {A}) × (y ∈ i)) → C)). ((k A) ⟨thm_singleton_self_in(A, ha), hy⟩))))⟩))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-120 `thm_family_value_vs_image` (Derived)

- **Identifier:** `thm_family_value_vs_image` (`NBG-120`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(x:Class), (set(x) → (set(ValOf(F, x)) → (ValOf(F, x) = ⋃(Image(F, {x})))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(x:Class), (set(x) -> (set(ValOf(F, x)) -> (ValOf(F, x) = Union(Image(F, {x})))))`
- **Proof Term:** `(λ(F:Class). (λ(x:Class). (λ(hx:set(x)). (λ(hv:set(ValOf(F, x))). transport(Class, (λ(k:Class). (ValOf(F, x) = ⋃(k))), {ValOf(F, x)}, Image(F, {x}), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) Image(F, {x})) {ValOf(F, x)}) (thm_image_of_singleton(F, x) hx)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ⋃({ValOf(F, x)})) ValOf(F, x)) thm_union_singleton(ValOf(F, x), hv)))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-121 `thm_indexed_union_closed_elim` (Derived)

- **Identifier:** `thm_indexed_union_closed_elim` (`NBG-121`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (IndexedUnionClosed(U) → Π(D:Class), Π(F:Class), (((D ∈ U) × (ClassFunction(F) × ((D ⊆ Dom(F)) × (Image(F, D) ⊆ U)))) → (⋃(Image(F, D)) ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), (IndexedUnionClosed(U) -> Pi(D:Class), Pi(F:Class), (((D in U) * (ClassFunction(F) * ((D c= Dom(F)) * (Image(F, D) c= U)))) -> (Union(Image(F, D)) in U)))`
- **Proof Term:** `(λ(U:Class). (λ(closed:IndexedUnionClosed(U)). let asT:Π(D:Class), Π(F:Class), (((D ∈ U) × (ClassFunction(F) × ((D ⊆ Dom(F)) × (Image(F, D) ⊆ U)))) → (⋃(Image(F, D)) ∈ U)) = closed in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-122 `thm_inter_assoc` (Derived)

- **Identifier:** `thm_inter_assoc` (`NBG-122`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (((A ∩ B) ∩ C) = (A ∩ (B ∩ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (((A n* B) n* C) = (A n* (B n* C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality(((A ∩ B) ∩ C), (A ∩ (B ∩ C))) let asT:Π(z:Class), ((z ∈ ((A ∩ B) ∩ C)) ↔ (z ∈ (A ∩ (B ∩ C)))) = let asT:Π(z:Class), ((z ∈ ((A ∩ B) ∩ C)) ↔ (z ∈ (A ∩ (B ∩ C)))) = (λ(z_1:Class). let asT:((z_1 ∈ ((A ∩ B) ∩ C)) ↔ (z_1 ∈ (A ∩ (B ∩ C)))) = let asT:(((z_1 ∈ ((A ∩ B) ∩ C)) → (z_1 ∈ (A ∩ (B ∩ C)))) × ((z_1 ∈ (A ∩ (B ∩ C))) → (z_1 ∈ ((A ∩ B) ∩ C)))) = ⟨let asT:((z_1 ∈ ((A ∩ B) ∩ C)) → (z_1 ∈ (A ∩ (B ∩ C)))) = (λ(h_2:(z_1 ∈ ((A ∩ B) ∩ C))). let asT:(z_1 ∈ (A ∩ (B ∩ C))) = let asT:((z_1 ∈ A) × (z_1 ∈ (B ∩ C))) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = fst(let asT:((z_1 ∈ (A ∩ B)) × (z_1 ∈ C)) = h_2 in asT) in asT), let asT:(z_1 ∈ (B ∩ C)) = let asT:((z_1 ∈ B) × (z_1 ∈ C)) = ⟨snd(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = fst(let asT:((z_1 ∈ (A ∩ B)) × (z_1 ∈ C)) = h_2 in asT) in asT), snd(let asT:((z_1 ∈ (A ∩ B)) × (z_1 ∈ C)) = h_2 in asT)⟩ in asT in asT⟩ in asT in asT) in asT, let asT:((z_1 ∈ (A ∩ (B ∩ C))) → (z_1 ∈ ((A ∩ B) ∩ C))) = (λ(h_3:(z_1 ∈ (A ∩ (B ∩ C)))). let asT:(z_1 ∈ ((A ∩ B) ∩ C)) = let asT:((z_1 ∈ (A ∩ B)) × (z_1 ∈ C)) = ⟨let asT:(z_1 ∈ (A ∩ B)) = let asT:((z_1 ∈ A) × (z_1 ∈ B)) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∩ C))) = h_3 in asT), fst(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∩ C))) = h_3 in asT) in asT)⟩ in asT in asT, snd(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∩ C))) = h_3 in asT) in asT)⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-123 `thm_union_distrib_inter` (Derived)

- **Identifier:** `thm_union_distrib_inter` (`NBG-123`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ∪ (B ∩ C)) = ((A ∪ B) ∩ (A ∪ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A u+ (B n* C)) = ((A u+ B) n* (A u+ C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality((A ∪ (B ∩ C)), ((A ∪ B) ∩ (A ∪ C))) let asT:Π(z:Class), ((z ∈ (A ∪ (B ∩ C))) ↔ (z ∈ ((A ∪ B) ∩ (A ∪ C)))) = let asT:Π(z:Class), ((z ∈ (A ∪ (B ∩ C))) ↔ (z ∈ ((A ∪ B) ∩ (A ∪ C)))) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ (B ∩ C))) ↔ (z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))) = let asT:(((z_1 ∈ (A ∪ (B ∩ C))) → (z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))) × ((z_1 ∈ ((A ∪ B) ∩ (A ∪ C))) → (z_1 ∈ (A ∪ (B ∩ C))))) = ⟨let asT:((z_1 ∈ (A ∪ (B ∩ C))) → (z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))) = (λ(h_2:(z_1 ∈ (A ∪ (B ∩ C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ A) → C1) → (((z_1 ∈ (B ∩ C)) → C1) → C1)) = h_2 in asT (z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))) (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ ((A ∪ B) ∩ (A ∪ C))) = let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = ⟨let asT:(z_1 ∈ (A ∪ B)) = (thm_a06((z_1 ∈ A), (z_1 ∈ B)) h_3) in asT, let asT:(z_1 ∈ (A ∪ C)) = (thm_a06((z_1 ∈ A), (z_1 ∈ C)) h_3) in asT⟩ in asT in asT)) (λ(h_4:(z_1 ∈ (B ∩ C))). let asT:(z_1 ∈ ((A ∪ B) ∩ (A ∪ C))) = let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = ⟨let asT:(z_1 ∈ (A ∪ B)) = (thm_a07((z_1 ∈ A), (z_1 ∈ B)) fst(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = h_4 in asT)) in asT, let asT:(z_1 ∈ (A ∪ C)) = (thm_a07((z_1 ∈ A), (z_1 ∈ C)) snd(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = h_4 in asT)) in asT⟩ in asT in asT))) in asT, let asT:((z_1 ∈ ((A ∪ B) ∩ (A ∪ C))) → (z_1 ∈ (A ∪ (B ∩ C)))) = (λ(h_9:(z_1 ∈ ((A ∪ B) ∩ (A ∪ C)))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = fst(let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = h_9 in asT) in asT (z_1 ∈ (A ∪ (B ∩ C)))) (λ(h_10:(z_1 ∈ A)). (((let asT:Π(C1:Prop), (((z_1 ∈ A) → C1) → (((z_1 ∈ C) → C1) → C1)) = snd(let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = h_9 in asT) in asT (z_1 ∈ (A ∪ (B ∩ C)))) (λ(h_12:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ (B ∩ C))) = (thm_a06((z_1 ∈ A), (z_1 ∈ (B ∩ C))) h_12) in asT)) (λ(h_13:(z_1 ∈ C)). let asT:(z_1 ∈ (A ∪ (B ∩ C))) = (thm_a06((z_1 ∈ A), (z_1 ∈ (B ∩ C))) h_10) in asT)))) (λ(h_11:(z_1 ∈ B)). (((let asT:Π(C1:Prop), (((z_1 ∈ A) → C1) → (((z_1 ∈ C) → C1) → C1)) = snd(let asT:((z_1 ∈ (A ∪ B)) × (z_1 ∈ (A ∪ C))) = h_9 in asT) in asT (z_1 ∈ (A ∪ (B ∩ C)))) (λ(h_14:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ (B ∩ C))) = (thm_a06((z_1 ∈ A), (z_1 ∈ (B ∩ C))) h_14) in asT)) (λ(h_15:(z_1 ∈ C)). let asT:(z_1 ∈ (A ∪ (B ∩ C))) = (thm_a07((z_1 ∈ A), (z_1 ∈ (B ∩ C))) let asT:(z_1 ∈ (B ∩ C)) = let asT:((z_1 ∈ B) × (z_1 ∈ C)) = ⟨h_11, h_15⟩ in asT in asT) in asT))))) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-124 `thm_dunaev_pair_fst_snd_eq` (Derived)

- **Identifier:** `thm_dunaev_pair_fst_snd_eq` (`NBG-124`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), ((DOPair(a, b) = DOPair(c, d)) → ((a = c) × (b = d)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), ((DOPair(a, b) = DOPair(c, d)) -> ((a = c) * (b = d)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). ((thm_dunaev_pair_injectivity(a, b) c) d)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-125 `thm_cantor_no_surjection_power` (Derived)

- **Identifier:** `thm_cantor_no_surjection_power` (`NBG-125`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(F:Class), Π(D:Class), ((Π(x:Class), ((x ∈ D) ↔ ((x ∈ A) × ((x ∈ ValOf(F, x)) → 𝟘)))) → ((∃(a∈A)(Π(z:Class), ((z ∈ D) ↔ (z ∈ ValOf(F, a))))) → 𝟘))`
- **Statement (ASCII):** `Pi(A:Class), Pi(F:Class), Pi(D:Class), ((Pi(x:Class), ((x in D) <-> ((x in A) * ((x in ValOf(F, x)) -> Void)))) -> ((exists(a in A)(Pi(z:Class), ((z in D) <-> (z in ValOf(F, a))))) -> Void))`
- **Proof Term:** `(λ(A:Class). (λ(F:Class). (λ(D:Class). (λ(hDiag:Π(x:Class), ((x ∈ D) ↔ ((x ∈ A) × ((x ∈ ValOf(F, x)) → 𝟘)))). (λ(hSurj:∃(a∈A)(Π(z:Class), ((z ∈ D) ↔ (z ∈ ValOf(F, a))))). ((hSurj 𝟘) (λ(a:Class). (λ(hA:((a ∈ A) × (Π(z:Class), ((z ∈ D) ↔ (z ∈ ValOf(F, a)))))). ((λ(hInD:(a ∈ D)). (snd((fst((hDiag a)) hInD)) (fst((snd(hA) a)) hInD))) (snd((hDiag a)) ⟨fst(hA), (λ(hInFa:(a ∈ ValOf(F, a))). ((λ(hInD:(a ∈ D)). (snd((fst((hDiag a)) hInD)) (fst((snd(hA) a)) hInD))) (snd((snd(hA) a)) hInFa)))⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-126 `thm_ord_succ_trans` (Derived)

- **Identifier:** `thm_ord_succ_trans` (`NBG-126`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(x:Class), (((∀(u∈a)((u ⊆ a))) × ((x ⊆ a) → (x ⊆ SuccOrd(a)))) → ((x ∈ a) → (x ⊆ SuccOrd(a))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(x:Class), (((forall(u in a)((u c= a))) * ((x c= a) -> (x c= SuccOrd(a)))) -> ((x in a) -> (x c= SuccOrd(a))))`
- **Proof Term:** `(λ(a:Class). (λ(x:Class). (λ(hTransSucc:((∀(u∈a)((u ⊆ a))) × ((x ⊆ a) → (x ⊆ SuccOrd(a))))). (λ(hxInA:(x ∈ a)). (snd(hTransSucc) ((fst(hTransSucc) x) hxInA))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-127 `thm_knaster_tarski_post_fixed` (Derived)

- **Identifier:** `thm_knaster_tarski_post_fixed` (`NBG-127`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(X:Class), ((Π(B:Class), Π(C:Class), ((B ⊆ C) → (ValOf(F, B) ⊆ ValOf(F, C)))) → (((A ⊆ X) × (ValOf(F, X) ⊆ X)) → (ValOf(F, A) ⊆ X)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(X:Class), ((Pi(B:Class), Pi(C:Class), ((B c= C) -> (ValOf(F, B) c= ValOf(F, C)))) -> (((A c= X) * (ValOf(F, X) c= X)) -> (ValOf(F, A) c= X)))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(X:Class). (λ(hMono:Π(B:Class), Π(C:Class), ((B ⊆ C) → (ValOf(F, B) ⊆ ValOf(F, C)))). (λ(hPost:((A ⊆ X) × (ValOf(F, X) ⊆ X))). (snd(def_subclass(ValOf(F, A), X)) (λ(z:Class). (λ(hz:(z ∈ ValOf(F, A))). (((thm_subset_member(ValOf(F, X), X) snd(hPost)) z) (((thm_subset_member(ValOf(F, A), ValOf(F, X)) (((hMono A) X) fst(hPost))) z) hz))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-128 `thm_dunaev_rel_comp_assoc_proj` (Derived)

- **Identifier:** `thm_dunaev_rel_comp_assoc_proj` (`NBG-128`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(S:Class), Π(T:Class), Π(x:Class), Π(w:Class), ((∃(v:Class)(((∃(x1:Class)(((DOPair(x, x1) ∈ R) × (DOPair(x1, v) ∈ S)))) × (DOPair(v, w) ∈ T)))) → ∃(u:Class)(((DOPair(x, u) ∈ R) × (∃(x:Class)(((DOPair(u, x) ∈ S) × (DOPair(x, w) ∈ T)))))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(S:Class), Pi(T:Class), Pi(x:Class), Pi(w:Class), ((exists(v:Class)(((exists(x1:Class)(((DOPair(x, x1) in R) * (DOPair(x1, v) in S)))) * (DOPair(v, w) in T)))) -> exists(u:Class)(((DOPair(x, u) in R) * (exists(x:Class)(((DOPair(u, x) in S) * (DOPair(x, w) in T)))))))`
- **Proof Term:** `(λ(R:Class). (λ(S:Class). (λ(T:Class). (λ(x:Class). (λ(w:Class). (λ(hComp:∃(v:Class)(((∃(x1:Class)(((DOPair(x, x1) ∈ R) × (DOPair(x1, v) ∈ S)))) × (DOPair(v, w) ∈ T)))). ((hComp ∃(u:Class)(((DOPair(x, u) ∈ R) × (∃(x:Class)(((DOPair(u, x) ∈ S) × (DOPair(x, w) ∈ T))))))) (λ(v:Class). (λ(hv:((∃(x1:Class)(((DOPair(x, x1) ∈ R) × (DOPair(x1, v) ∈ S)))) × (DOPair(v, w) ∈ T))). ((fst(hv) ∃(u:Class)(((DOPair(x, u) ∈ R) × (∃(x:Class)(((DOPair(u, x) ∈ S) × (DOPair(x, w) ∈ T))))))) (λ(u:Class). (λ(hu:((DOPair(x, u) ∈ R) × (DOPair(u, v) ∈ S))). (λ(C:Prop). (λ(k:Π(x1:Class), (((DOPair(x, x1) ∈ R) × (∃(x:Class)(((DOPair(x1, x) ∈ S) × (DOPair(x, w) ∈ T))))) → C)). ((k u) ⟨fst(hu), (λ(C:Prop). (λ(k:Π(x:Class), (((DOPair(u, x) ∈ S) × (DOPair(x, w) ∈ T)) → C)). ((k v) ⟨snd(hu), snd(hv)⟩)))⟩)))))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-129 `thm_universe_power_pair_closure` (Derived)

- **Identifier:** `thm_universe_power_pair_closure` (`NBG-129`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(A:Class), Π(B:Class), (((∀(X∈U)((𝒫(X) ∈ U))) × (Π(X:Class), Π(Y:Class), (((X ∈ U) × (Y ∈ U)) → (DOPair(X, Y) ∈ U)))) → (((A ∈ U) × (B ∈ U)) → (DOPair(𝒫(A), 𝒫(B)) ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(A:Class), Pi(B:Class), (((forall(X in U)((Power(X) in U))) * (Pi(X:Class), Pi(Y:Class), (((X in U) * (Y in U)) -> (DOPair(X, Y) in U)))) -> (((A in U) * (B in U)) -> (DOPair(Power(A), Power(B)) in U)))`
- **Proof Term:** `(λ(U:Class). (λ(A:Class). (λ(B:Class). (λ(hUniv:((∀(X∈U)((𝒫(X) ∈ U))) × (Π(X:Class), Π(Y:Class), (((X ∈ U) × (Y ∈ U)) → (DOPair(X, Y) ∈ U))))). (λ(hAB:((A ∈ U) × (B ∈ U))). (((snd(hUniv) 𝒫(A)) 𝒫(B)) ⟨((fst(hUniv) A) fst(hAB)), ((fst(hUniv) B) snd(hAB))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-130 `thm_dunaev_pair_refl_conj` (Derived)

- **Identifier:** `thm_dunaev_pair_refl_conj` (`NBG-130`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:Class), Π(x:Class), Π(p:Class), ((DOPair(x, p) = DOPair(x, p)) × (((p ∈ P) × (x ∈ V)) → ((DOPair(x, p) = DOPair(x, p)) × (x ∈ V))))`
- **Statement (ASCII):** `Pi(P:Class), Pi(x:Class), Pi(p:Class), ((DOPair(x, p) = DOPair(x, p)) * (((p in P) * (x in V)) -> ((DOPair(x, p) = DOPair(x, p)) * (x in V))))`
- **Proof Term:** `(λ(P:Class). (λ(x:Class). (λ(p:Class). ⟨refl(DOPair(x, p)), (λ(hCond:((p ∈ P) × (x ∈ V))). ⟨refl(DOPair(x, p)), snd(hCond)⟩)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-131 `thm_eq_sym_with_ord` (Derived)

- **Identifier:** `thm_eq_sym_with_ord` (`NBG-131`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(a:Class), ((Ord(a) × (ValOf(F, a) = a)) → (Ord(a) × (a = ValOf(F, a))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(a:Class), ((Ord(a) * (ValOf(F, a) = a)) -> (Ord(a) * (a = ValOf(F, a))))`
- **Proof Term:** `(λ(F:Class). (λ(a:Class). (λ(hFix:(Ord(a) × (ValOf(F, a) = a))). ⟨fst(hFix), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(F, a)) a) snd(hFix))⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-132 `thm_union_in_inter_of_union_closed` (Derived)

- **Identifier:** `thm_union_in_inter_of_union_closed` (`NBG-132`, kind: `Derived`)
- **Statement (Unicode):** `Π(C1:Class), Π(C2:Class), Π(B:Class), ((((B ⊆ C1) × (B ⊆ C2)) × ((Π(D:Class), ((D ⊆ C1) → (⋃(D) ∈ C1))) × (Π(D:Class), ((D ⊆ C2) → (⋃(D) ∈ C2))))) → (⋃(B) ∈ (C1 ∩ C2)))`
- **Statement (ASCII):** `Pi(C1:Class), Pi(C2:Class), Pi(B:Class), ((((B c= C1) * (B c= C2)) * ((Pi(D:Class), ((D c= C1) -> (Union(D) in C1))) * (Pi(D:Class), ((D c= C2) -> (Union(D) in C2))))) -> (Union(B) in (C1 n* C2)))`
- **Proof Term:** `(λ(C1:Class). (λ(C2:Class). (λ(B:Class). (λ(hClub:(((B ⊆ C1) × (B ⊆ C2)) × ((Π(D:Class), ((D ⊆ C1) → (⋃(D) ∈ C1))) × (Π(D:Class), ((D ⊆ C2) → (⋃(D) ∈ C2)))))). (snd((def_binary_inter(C1, C2) ⋃(B))) ⟨((fst(snd(hClub)) B) fst(fst(hClub))), ((snd(snd(hClub)) B) snd(fst(hClub)))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-133 `thm_eq_sym_with_pair_member` (Derived)

- **Identifier:** `thm_eq_sym_with_pair_member` (`NBG-133`, kind: `Derived`)
- **Statement (Unicode):** `Π(u:Class), Π(v:Class), Π(p:Class), Π(b:Class), (((DOPair(u, p) ∈ b) × (u = v)) → ((DOPair(u, p) ∈ b) × (v = u)))`
- **Statement (ASCII):** `Pi(u:Class), Pi(v:Class), Pi(p:Class), Pi(b:Class), (((DOPair(u, p) in b) * (u = v)) -> ((DOPair(u, p) in b) * (v = u)))`
- **Proof Term:** `(λ(u:Class). (λ(v:Class). (λ(p:Class). (λ(b:Class). (λ(hBval:((DOPair(u, p) ∈ b) × (u = v))). ⟨fst(hBval), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) u) v) snd(hBval))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-134 `thm_subclass_union_empty` (Derived)

- **Identifier:** `thm_subclass_union_empty` (`NBG-134`, kind: `Derived`)
- **Statement (Unicode):** `Π(L:Class), ((L ⊆ (L ∪ ∅)) × (∅ ⊆ L))`
- **Statement (ASCII):** `Pi(L:Class), ((L c= (L u+ EmptySet)) * (EmptySet c= L))`
- **Proof Term:** `(λ(L:Class). ⟨thm_union_subset_left(L, ∅), thm_emptyset_is_subclass(L)⟩)`
- **Axioms Used:** `pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-135 `thm_subclass_transfer_pair_member` (Derived)

- **Identifier:** `thm_subclass_transfer_pair_member` (`NBG-135`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(B:Class), Π(x:Class), Π(y:Class), (((F ⊆ B) × ((x ∈ B) × (DOPair(x, y) ∈ F))) → ((x ∈ B) × (DOPair(x, y) ∈ B)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(B:Class), Pi(x:Class), Pi(y:Class), (((F c= B) * ((x in B) * (DOPair(x, y) in F))) -> ((x in B) * (DOPair(x, y) in B)))`
- **Proof Term:** `(λ(F:Class). (λ(B:Class). (λ(x:Class). (λ(y:Class). (λ(hFam:((F ⊆ B) × ((x ∈ B) × (DOPair(x, y) ∈ F)))). ⟨fst(snd(hFam)), (((thm_subset_member(F, B) fst(hFam)) DOPair(x, y)) snd(snd(hFam)))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-136 `thm_eq_sym_mutual_inverse_values` (Derived)

- **Identifier:** `thm_eq_sym_mutual_inverse_values` (`NBG-136`, kind: `Derived`)
- **Statement (Unicode):** `Π(Phi:Class), Π(Psi:Class), Π(u:Class), (((ValOf(Phi, ValOf(Psi, u)) = u) × (ValOf(Psi, ValOf(Phi, u)) = u)) → ((u = ValOf(Phi, ValOf(Psi, u))) × (u = ValOf(Psi, ValOf(Phi, u)))))`
- **Statement (ASCII):** `Pi(Phi:Class), Pi(Psi:Class), Pi(u:Class), (((ValOf(Phi, ValOf(Psi, u)) = u) * (ValOf(Psi, ValOf(Phi, u)) = u)) -> ((u = ValOf(Phi, ValOf(Psi, u))) * (u = ValOf(Psi, ValOf(Phi, u)))))`
- **Proof Term:** `(λ(Phi:Class). (λ(Psi:Class). (λ(u:Class). (λ(hRT:((ValOf(Phi, ValOf(Psi, u)) = u) × (ValOf(Psi, ValOf(Phi, u)) = u))). ⟨((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(Phi, ValOf(Psi, u))) u) fst(hRT)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(Psi, ValOf(Phi, u))) u) snd(hRT))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-137 `thm_closed_under_composite_value` (Derived)

- **Identifier:** `thm_closed_under_composite_value` (`NBG-137`, kind: `Derived`)
- **Statement (Unicode):** `Π(Pos:Class), Π(Pt:Class), Π(Vpot:Class), Π(u:Class), (((∀(f∈Pos)((ValOf(Pt, f) ∈ Pos))) × ((∀(f∈Pos)((ValOf(Vpot, f) ∈ Pos))) × (u ∈ Pos))) → (ValOf(Pt, ValOf(Vpot, u)) ∈ Pos))`
- **Statement (ASCII):** `Pi(Pos:Class), Pi(Pt:Class), Pi(Vpot:Class), Pi(u:Class), (((forall(f in Pos)((ValOf(Pt, f) in Pos))) * ((forall(f in Pos)((ValOf(Vpot, f) in Pos))) * (u in Pos))) -> (ValOf(Pt, ValOf(Vpot, u)) in Pos))`
- **Proof Term:** `(λ(Pos:Class). (λ(Pt:Class). (λ(Vpot:Class). (λ(u:Class). (λ(hFK:((∀(f∈Pos)((ValOf(Pt, f) ∈ Pos))) × ((∀(f∈Pos)((ValOf(Vpot, f) ∈ Pos))) × (u ∈ Pos)))). ((fst(hFK) ValOf(Vpot, u)) ((fst(snd(hFK)) u) snd(snd(hFK)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-138 `thm_reflexive_pair_on_members` (Derived)

- **Identifier:** `thm_reflexive_pair_on_members` (`NBG-138`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(A:Class), (((Π(x:Class), Π(y:Class), (((x ∈ A) × (DOPair(x, y) ∈ R)) → (y ∈ A))) × (Π(x:Class), (DOPair(x, x) ∈ R))) → ∀(x∈A)(((x ∈ A) × (DOPair(x, x) ∈ R))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(A:Class), (((Pi(x:Class), Pi(y:Class), (((x in A) * (DOPair(x, y) in R)) -> (y in A))) * (Pi(x:Class), (DOPair(x, x) in R))) -> forall(x in A)(((x in A) * (DOPair(x, x) in R))))`
- **Proof Term:** `(λ(R:Class). (λ(A:Class). (λ(hSatRefl:((Π(x:Class), Π(y:Class), (((x ∈ A) × (DOPair(x, y) ∈ R)) → (y ∈ A))) × (Π(x:Class), (DOPair(x, x) ∈ R)))). (λ(x:Class). (λ(hxA:(x ∈ A)). ⟨(((fst(hSatRefl) x) x) ⟨hxA, (snd(hSatRefl) x)⟩), (snd(hSatRefl) x)⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-139 `thm_limit_ordinal_successor_closure_proj` (Derived)

- **Identifier:** `thm_limit_ordinal_successor_closure_proj` (`NBG-139`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (LimitOrd(A) → ∀(b∈A)((SuccOrd(b) ∈ A)))`
- **Statement (ASCII):** `Pi(A:Class), (LimitOrd(A) -> forall(b in A)((SuccOrd(b) in A)))`
- **Proof Term:** `(λ(A:Class). (λ(limit:LimitOrd(A)). snd(let asT:(Ord(A) × (∀(b∈A)((SuccOrd(b) ∈ A)))) = limit in asT)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-140 `thm_universe_inter_on_limit_irreflexivity_step` (Derived)

- **Identifier:** `thm_universe_inter_on_limit_irreflexivity_step` (`NBG-140`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(kap:Class), Π(a:Class), (((((a ∈ kap) → (SuccOrd(a) ∈ U)) × ((SuccOrd(a) ∈ U) → (kap ∈ kap))) × (((kap ∈ kap) → 𝟘) × (a ∈ kap))) → 𝟘)`
- **Statement (ASCII):** `Pi(U:Class), Pi(kap:Class), Pi(a:Class), (((((a in kap) -> (SuccOrd(a) in U)) * ((SuccOrd(a) in U) -> (kap in kap))) * (((kap in kap) -> Void) * (a in kap))) -> Void)`
- **Proof Term:** `(λ(U:Class). (λ(kap:Class). (λ(a:Class). (λ(h:((((a ∈ kap) → (SuccOrd(a) ∈ U)) × ((SuccOrd(a) ∈ U) → (kap ∈ kap))) × (((kap ∈ kap) → 𝟘) × (a ∈ kap)))). (fst(snd(h)) (snd(fst(h)) (fst(fst(h)) snd(snd(h)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-141 `thm_von_neumann_stage_sub_universe_step` (Derived)

- **Identifier:** `thm_von_neumann_stage_sub_universe_step` (`NBG-141`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(Vstage:Class), Π(kap:Class), Π(a:Class), Π(x:Class), (((((a ∈ kap) → (ValOf(Vstage, a) ∈ U)) × ((ValOf(Vstage, a) ∈ U) → ((x ∈ ValOf(Vstage, a)) → (x ∈ U)))) × ((a ∈ kap) × (x ∈ ValOf(Vstage, a)))) → (x ∈ U))`
- **Statement (ASCII):** `Pi(U:Class), Pi(Vstage:Class), Pi(kap:Class), Pi(a:Class), Pi(x:Class), (((((a in kap) -> (ValOf(Vstage, a) in U)) * ((ValOf(Vstage, a) in U) -> ((x in ValOf(Vstage, a)) -> (x in U)))) * ((a in kap) * (x in ValOf(Vstage, a)))) -> (x in U))`
- **Proof Term:** `(λ(U:Class). (λ(Vstage:Class). (λ(kap:Class). (λ(a:Class). (λ(x:Class). (λ(h:((((a ∈ kap) → (ValOf(Vstage, a) ∈ U)) × ((ValOf(Vstage, a) ∈ U) → ((x ∈ ValOf(Vstage, a)) → (x ∈ U)))) × ((a ∈ kap) × (x ∈ ValOf(Vstage, a))))). ((snd(fst(h)) (fst(fst(h)) fst(snd(h)))) snd(snd(h)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-142 `thm_universe_sub_von_neumann_stage_rank_step` (Derived)

- **Identifier:** `thm_universe_sub_von_neumann_stage_rank_step` (`NBG-142`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(Vstage:Class), Π(RankOp:Class), Π(kap:Class), Π(x:Class), (((((x ∈ U) → (SuccOrd(ValOf(RankOp, x)) ∈ kap)) × ((x ∈ U) → (x ∈ ValOf(Vstage, SuccOrd(ValOf(RankOp, x)))))) × (((SuccOrd(ValOf(RankOp, x)) ∈ kap) × (x ∈ ValOf(Vstage, SuccOrd(ValOf(RankOp, x))))) → (x ∈ ValOf(Vstage, kap)))) → ((x ∈ U) → (x ∈ ValOf(Vstage, kap))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(Vstage:Class), Pi(RankOp:Class), Pi(kap:Class), Pi(x:Class), (((((x in U) -> (SuccOrd(ValOf(RankOp, x)) in kap)) * ((x in U) -> (x in ValOf(Vstage, SuccOrd(ValOf(RankOp, x)))))) * (((SuccOrd(ValOf(RankOp, x)) in kap) * (x in ValOf(Vstage, SuccOrd(ValOf(RankOp, x))))) -> (x in ValOf(Vstage, kap)))) -> ((x in U) -> (x in ValOf(Vstage, kap))))`
- **Proof Term:** `(λ(U:Class). (λ(Vstage:Class). (λ(RankOp:Class). (λ(kap:Class). (λ(x:Class). (λ(h:((((x ∈ U) → (SuccOrd(ValOf(RankOp, x)) ∈ kap)) × ((x ∈ U) → (x ∈ ValOf(Vstage, SuccOrd(ValOf(RankOp, x)))))) × (((SuccOrd(ValOf(RankOp, x)) ∈ kap) × (x ∈ ValOf(Vstage, SuccOrd(ValOf(RankOp, x))))) → (x ∈ ValOf(Vstage, kap))))). (λ(hxU:(x ∈ U)). (snd(h) ⟨(fst(fst(h)) hxU), (snd(fst(h)) hxU)⟩))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-143 `thm_domain_restriction_elem_iff` (Derived)

- **Identifier:** `thm_domain_restriction_elem_iff` (`NBG-143`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(z:Class), ((z ∈ Restrict(F, A)) ↔ ((z ∈ F) × (pr1(z) ∈ A)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(z:Class), ((z in Restrict(F, A)) <-> ((z in F) * (pr1(z) in A)))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(z:Class). ⟨(λ(h:(z ∈ Restrict(F, A))). h), (λ(h:(z ∈ Restrict(F, A))). h)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-144 `thm_transfinite_approx_coherence_step` (Derived)

- **Identifier:** `thm_transfinite_approx_coherence_step` (`NBG-144`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:Class), Π(g:Class), Π(h:Class), Π(B:Class), (((((B ∈ Dom(g)) → (ValOf(g, B) = ValOf(G, Restrict(g, B)))) × (((B ∈ Dom(h)) × (Restrict(g, B) = Restrict(h, B))) → (ValOf(h, B) = ValOf(G, Restrict(g, B))))) × (((B ∈ Dom(g)) × (B ∈ Dom(h))) × (Restrict(g, B) = Restrict(h, B)))) → ((ValOf(g, B) = ValOf(G, Restrict(g, B))) × (ValOf(g, B) = ValOf(h, B))))`
- **Statement (ASCII):** `Pi(G:Class), Pi(g:Class), Pi(h:Class), Pi(B:Class), (((((B in Dom(g)) -> (ValOf(g, B) = ValOf(G, Restrict(g, B)))) * (((B in Dom(h)) * (Restrict(g, B) = Restrict(h, B))) -> (ValOf(h, B) = ValOf(G, Restrict(g, B))))) * (((B in Dom(g)) * (B in Dom(h))) * (Restrict(g, B) = Restrict(h, B)))) -> ((ValOf(g, B) = ValOf(G, Restrict(g, B))) * (ValOf(g, B) = ValOf(h, B))))`
- **Proof Term:** `(λ(G:Class). (λ(g:Class). (λ(h:Class). (λ(B:Class). (λ(hyp:((((B ∈ Dom(g)) → (ValOf(g, B) = ValOf(G, Restrict(g, B)))) × (((B ∈ Dom(h)) × (Restrict(g, B) = Restrict(h, B))) → (ValOf(h, B) = ValOf(G, Restrict(g, B))))) × (((B ∈ Dom(g)) × (B ∈ Dom(h))) × (Restrict(g, B) = Restrict(h, B))))). ⟨(fst(fst(hyp)) fst(fst(snd(hyp)))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(g, B)) ValOf(G, Restrict(g, B))) ValOf(h, B)) (fst(fst(hyp)) fst(fst(snd(hyp))))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(h, B)) ValOf(G, Restrict(g, B))) (snd(fst(hyp)) ⟨snd(fst(snd(hyp))), snd(snd(hyp))⟩)))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-145 `thm_transfinite_recursion_equation_step` (Derived)

- **Identifier:** `thm_transfinite_recursion_equation_step` (`NBG-145`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:Class), Π(F:Class), Π(g:Class), Π(A:Class), ((((A ∈ Dom(g)) × (Restrict(F, A) = Restrict(g, A))) → (ValOf(g, A) = ValOf(G, Restrict(F, A)))) → (((ValOf(F, A) = ValOf(g, A)) × ((A ∈ Dom(g)) × (Restrict(F, A) = Restrict(g, A)))) → (ValOf(F, A) = ValOf(G, Restrict(F, A)))))`
- **Statement (ASCII):** `Pi(G:Class), Pi(F:Class), Pi(g:Class), Pi(A:Class), ((((A in Dom(g)) * (Restrict(F, A) = Restrict(g, A))) -> (ValOf(g, A) = ValOf(G, Restrict(F, A)))) -> (((ValOf(F, A) = ValOf(g, A)) * ((A in Dom(g)) * (Restrict(F, A) = Restrict(g, A)))) -> (ValOf(F, A) = ValOf(G, Restrict(F, A)))))`
- **Proof Term:** `(λ(G:Class). (λ(F:Class). (λ(g:Class). (λ(A:Class). (λ(hLaw:(((A ∈ Dom(g)) × (Restrict(F, A) = Restrict(g, A))) → (ValOf(g, A) = ValOf(G, Restrict(F, A))))). (λ(w:((ValOf(F, A) = ValOf(g, A)) × ((A ∈ Dom(g)) × (Restrict(F, A) = Restrict(g, A))))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(F, A)) ValOf(g, A)) ValOf(G, Restrict(F, A))) fst(w)) (hLaw snd(w)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-146 `thm_transfinite_recursion_uniqueness_step` (Derived)

- **Identifier:** `thm_transfinite_recursion_uniqueness_step` (`NBG-146`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:Class), Π(F:Class), Π(H:Class), Π(A:Class), (((((A ∈ On) → (ValOf(F, A) = ValOf(G, Restrict(F, A)))) × (((A ∈ On) × (Restrict(F, A) = Restrict(H, A))) → (ValOf(H, A) = ValOf(G, Restrict(F, A))))) × ((A ∈ On) × (Restrict(F, A) = Restrict(H, A)))) → ((ValOf(F, A) = ValOf(G, Restrict(F, A))) × (ValOf(F, A) = ValOf(H, A))))`
- **Statement (ASCII):** `Pi(G:Class), Pi(F:Class), Pi(H:Class), Pi(A:Class), (((((A in On) -> (ValOf(F, A) = ValOf(G, Restrict(F, A)))) * (((A in On) * (Restrict(F, A) = Restrict(H, A))) -> (ValOf(H, A) = ValOf(G, Restrict(F, A))))) * ((A in On) * (Restrict(F, A) = Restrict(H, A)))) -> ((ValOf(F, A) = ValOf(G, Restrict(F, A))) * (ValOf(F, A) = ValOf(H, A))))`
- **Proof Term:** `(λ(G:Class). (λ(F:Class). (λ(H:Class). (λ(A:Class). (λ(hyp:((((A ∈ On) → (ValOf(F, A) = ValOf(G, Restrict(F, A)))) × (((A ∈ On) × (Restrict(F, A) = Restrict(H, A))) → (ValOf(H, A) = ValOf(G, Restrict(F, A))))) × ((A ∈ On) × (Restrict(F, A) = Restrict(H, A))))). ⟨(fst(fst(hyp)) fst(snd(hyp))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(F, A)) ValOf(G, Restrict(F, A))) ValOf(H, A)) (fst(fst(hyp)) fst(snd(hyp)))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(H, A)) ValOf(G, Restrict(F, A))) (snd(fst(hyp)) snd(hyp))))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-147 `thm_von_neumann_hierarchy_by_transfinite_recursion_step` (Derived)

- **Identifier:** `thm_von_neumann_hierarchy_by_transfinite_recursion_step` (`NBG-147`, kind: `Derived`)
- **Statement (Unicode):** `Π(V:Class), Π(A:Class), Π(Ufam:Class), (((ValOf(V, A) = VonNeumannStepG(Restrict(V, A))) × (VonNeumannStepG(Restrict(V, A)) = Ufam)) → (ValOf(V, A) = Ufam))`
- **Statement (ASCII):** `Pi(V:Class), Pi(A:Class), Pi(Ufam:Class), (((ValOf(V, A) = VonNeumannStepG(Restrict(V, A))) * (VonNeumannStepG(Restrict(V, A)) = Ufam)) -> (ValOf(V, A) = Ufam))`
- **Proof Term:** `(λ(V:Class). (λ(A:Class). (λ(Ufam:Class). (λ(h:((ValOf(V, A) = VonNeumannStepG(Restrict(V, A))) × (VonNeumannStepG(Restrict(V, A)) = Ufam))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(V, A)) VonNeumannStepG(Restrict(V, A))) Ufam) fst(h)) snd(h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-148 `thm_sigma_family_model_dependent_pair_bridge` (Derived)

- **Identifier:** `thm_sigma_family_model_dependent_pair_bridge` (`NBG-148`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), (((Σ(x:Class), Σ(y:Class), (DOPair(x, y) ∈ SigmaModel(F))) → Σ(x:Class), Σ(y:Class), ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))) × ((Σ(x:Class), Σ(y:Class), ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))) → Σ(x:Class), Σ(y:Class), (DOPair(x, y) ∈ SigmaModel(F))))`
- **Statement (ASCII):** `Pi(F:Class), (((Sigma(x:Class), Sigma(y:Class), (DOPair(x, y) in SigmaModel(F))) -> Sigma(x:Class), Sigma(y:Class), ((x in Dom(F)) * (y in ValOf(F, x)))) * ((Sigma(x:Class), Sigma(y:Class), ((x in Dom(F)) * (y in ValOf(F, x)))) -> Sigma(x:Class), Sigma(y:Class), (DOPair(x, y) in SigmaModel(F))))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(w:Σ(x:Class), Σ(y:Class), (DOPair(x, y) ∈ SigmaModel(F))). ⟨fst(w), ⟨fst(snd(w)), snd(snd(w))⟩⟩), (λ(w:Σ(x:Class), Σ(y:Class), ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))). ⟨fst(w), ⟨fst(snd(w)), snd(snd(w))⟩⟩)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-149 `thm_pi_family_model_dependent_product_bridge` (Derived)

- **Identifier:** `thm_pi_family_model_dependent_product_bridge` (`NBG-149`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(x:Class), (((f ∈ PiModel(F)) × (x ∈ Dom(F))) → ∃(y:Class)(((y = ValOf(f, x)) × (y ∈ ValOf(F, x)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(x:Class), (((f in PiModel(F)) * (x in Dom(F))) -> exists(y:Class)(((y = ValOf(f, x)) * (y in ValOf(F, x)))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(x:Class). (λ(h:((f ∈ PiModel(F)) × (x ∈ Dom(F)))). let sec:∀(u∈Dom(F))((ValOf(f, u) ∈ ValOf(F, u))) = let member:(set(f) × (∀(u∈Dom(F))((ValOf(f, u) ∈ ValOf(F, u))))) = fst(h) in snd(member) in (λ(C:Prop). (λ(k:Π(y:Class), (((y = ValOf(f, x)) × (y ∈ ValOf(F, x))) → C)). ((k ValOf(f, x)) ⟨refl(ValOf(f, x)), ((sec x) snd(h))⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-150 `thm_reduced_var_subst_hit_and_miss` (Derived)

- **Identifier:** `thm_reduced_var_subst_hit_and_miss` (`NBG-150`, kind: `Derived`)
- **Statement (Unicode):** `Π(t:Class), Π(x:Class), Π(v:Class), Π(u:Class), ((((v = x) × (u ∈ t)) → (u ∈ (SubstVar(t, x) v))) × ((((v = x) → 𝟘) × (u ∈ v)) → (u ∈ (SubstVar(t, x) v))))`
- **Statement (ASCII):** `Pi(t:Class), Pi(x:Class), Pi(v:Class), Pi(u:Class), ((((v = x) * (u in t)) -> (u in (SubstVar(t, x) v))) * ((((v = x) -> Void) * (u in v)) -> (u in (SubstVar(t, x) v))))`
- **Proof Term:** `(λ(t:Class). (λ(x:Class). (λ(v:Class). (λ(u:Class). ⟨(λ(hHit:((v = x) × (u ∈ t))). (λ(C:Prop). (λ(l:(((v = x) × (u ∈ t)) → C)). (λ(r:((((v = x) → 𝟘) × (u ∈ v)) → C)). (l hHit))))), (λ(hMiss:(((v = x) → 𝟘) × (u ∈ v))). (λ(C:Prop). (λ(l:(((v = x) × (u ∈ t)) → C)). (λ(r:((((v = x) → 𝟘) × (u ∈ v)) → C)). (r hMiss)))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-151 `thm_unary_inter_subset_bin_inter` (Derived)

- **Identifier:** `thm_unary_inter_subset_bin_inter` (`NBG-151`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), Π(A:Class), Π(B:Class), (((A ∈ K) × (B ∈ K)) → (⋂(K) ⊆ (A ∩ B)))`
- **Statement (ASCII):** `Pi(K:Class), Pi(A:Class), Pi(B:Class), (((A in K) * (B in K)) -> (Inter(K) c= (A n* B)))`
- **Proof Term:** `(λ(K:Class). (λ(A:Class). (λ(B:Class). (λ(hAB:((A ∈ K) × (B ∈ K))). (λ(z:Class). (λ(hzInterK:(z ∈ ⋂(K))). let hAll:∀(y∈K)((z ∈ y)) = let guarded:(set(z) × (∀(y∈K)((z ∈ y)))) = hzInterK in snd(guarded) in ⟨((hAll A) fst(hAB)), ((hAll B) snd(hAB))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-152 `thm_reduced_var_subst_diagonal_eval` (Derived)

- **Identifier:** `thm_reduced_var_subst_diagonal_eval` (`NBG-152`, kind: `Derived`)
- **Statement (Unicode):** `Π(t:Class), Π(x:Class), ∀(u∈t)((u ∈ (SubstVar(t, x) x)))`
- **Statement (ASCII):** `Pi(t:Class), Pi(x:Class), forall(u in t)((u in (SubstVar(t, x) x)))`
- **Proof Term:** `(λ(t:Class). (λ(x:Class). (λ(u:Class). (λ(huT:(u ∈ t)). (λ(C:Prop). (λ(l:(((x = x) × (u ∈ t)) → C)). (λ(r:((((x = x) → 𝟘) × (u ∈ x)) → C)). (l ⟨refl(x), huT⟩))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-153 `thm_reduced_var_subst_idempotent_self` (Derived)

- **Identifier:** `thm_reduced_var_subst_idempotent_self` (`NBG-153`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(v:Class), Π(u:Class), ((((v = x) ∨ ((v = x) → 𝟘)) × (u ∈ v)) → (u ∈ (SubstVar(x, x) v)))`
- **Statement (ASCII):** `Pi(x:Class), Pi(v:Class), Pi(u:Class), ((((v = x) \/ ((v = x) -> Void)) * (u in v)) -> (u in (SubstVar(x, x) v)))`
- **Proof Term:** `(λ(x:Class). (λ(v:Class). (λ(u:Class). (λ(h:(((v = x) ∨ ((v = x) → 𝟘)) × (u ∈ v))). (((let asT:Π(C:Prop), (((v = x) → C) → ((((v = x) → 𝟘) → C) → C)) = fst(h) in asT (u ∈ (SubstVar(x, x) v))) (λ(hEq:(v = x)). (λ(C:Prop). (λ(l:(((v = x) × (u ∈ x)) → C)). (λ(r:((((v = x) → 𝟘) × (u ∈ v)) → C)). (l ⟨hEq, ((((((λ(P:(Class → Prop)). (λ(x:Class). (λ(y:Class). (λ(h:(x = y)). (λ(px:(P x)). transport(Class, P, x, y, h, px)))))) (λ(w:Class). (u ∈ w))) v) x) hEq) snd(h))⟩)))))) (λ(hNeq:((v = x) → 𝟘)). (λ(C:Prop). (λ(l:(((v = x) × (u ∈ x)) → C)). (λ(r:((((v = x) → 𝟘) × (u ∈ v)) → C)). (r ⟨hNeq, snd(h)⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-154 `thm_intensionality_via_singleton_witness` (Derived)

- **Identifier:** `thm_intensionality_via_singleton_witness` (`NBG-154`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), (((x ∈ {x}) × ((∀(z∈{x})((z ∈ {y}))) × (∀(z∈{y})((z = y))))) → (x = y))`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), (((x in {x}) * ((forall(z in {x})((z in {y}))) * (forall(z in {y})((z = y))))) -> (x = y))`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). (λ(h:((x ∈ {x}) × ((∀(z∈{x})((z ∈ {y}))) × (∀(z∈{y})((z = y)))))). ((snd(snd(h)) x) ((fst(snd(h)) x) fst(h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-155 `thm_irreflexivity_from_well_founded_step` (Derived)

- **Identifier:** `thm_irreflexivity_from_well_founded_step` (`NBG-155`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), (((∀(y∈x)(((y ∈ y) → 𝟘))) × (x ∈ x)) → 𝟘)`
- **Statement (ASCII):** `Pi(x:Class), (((forall(y in x)(((y in y) -> Void))) * (x in x)) -> Void)`
- **Proof Term:** `(λ(x:Class). (λ(h:((∀(y∈x)(((y ∈ y) → 𝟘))) × (x ∈ x))). (((fst(h) x) snd(h)) snd(h))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-156 `thm_burali_forti_ordinal_proper_class_step` (Derived)

- **Identifier:** `thm_burali_forti_ordinal_proper_class_step` (`NBG-156`, kind: `Derived`)
- **Statement (Unicode):** `(((set(On) → (On ∈ On)) × ((On ∈ On) → 𝟘)) → (set(On) → 𝟘))`
- **Statement (ASCII):** `(((set(On) -> (On in On)) * ((On in On) -> Void)) -> (set(On) -> Void))`
- **Proof Term:** `(λ(h:((set(On) → (On ∈ On)) × ((On ∈ On) → 𝟘))). (λ(hSetOn:set(On)). (snd(h) (fst(h) hSetOn))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-157 `thm_exists_exists_swap` (Derived)

- **Identifier:** `thm_exists_exists_swap` (`NBG-157`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → (Class → Prop))), Π(p3:(Class → (Class → Prop))), ((∃(a:Class)(∃(b:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b)))))) → ∃(b:Class)(∃(a:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b))))))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> (Class -> Prop))), Pi(p3:(Class -> (Class -> Prop))), ((exists(a:Class)(exists(b:Class)(((p1 a) * (((p2 b) a) * ((p3 a) b)))))) -> exists(b:Class)(exists(a:Class)(((p1 a) * (((p2 b) a) * ((p3 a) b))))))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → (Class → Prop))). (λ(p3:(Class → (Class → Prop))). (λ(h:∃(a:Class)(∃(b:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b)))))). ((h ∃(b:Class)(∃(a:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b)))))) (λ(a:Class). (λ(ha:∃(b:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b))))). ((ha ∃(b:Class)(∃(a:Class)(((p1 a) × (((p2 b) a) × ((p3 a) b)))))) (λ(b:Class). (λ(hb:((p1 a) × (((p2 b) a) × ((p3 a) b)))). (λ(C:Prop). (λ(k:Π(x:Class), ((∃(a:Class)(((p1 a) × (((p2 x) a) × ((p3 a) x))))) → C)). ((k b) (λ(C:Prop). (λ(k:Π(x:Class), (((p1 x) × (((p2 b) x) × ((p3 x) b))) → C)). ((k a) hb))))))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-158 `thm_not_and_to_impl_not` (Derived)

- **Identifier:** `thm_not_and_to_impl_not` (`NBG-158`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), (((p1 × p2) → 𝟘) → (p1 → (p2 → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), (((p1 * p2) -> Void) -> (p1 -> (p2 -> Void)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(hExcl:((p1 × p2) → 𝟘)). (λ(h1:p1). (λ(h2:p2). (hExcl ⟨h1, h2⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-159 `thm_and_modus_ponens_exists` (Derived)

- **Identifier:** `thm_and_modus_ponens_exists` (`NBG-159`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:(Class → Prop)), ((p1 × (p1 → ∃(s:Class)((p2 s)))) → ∃(s:Class)((p2 s)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:(Class -> Prop)), ((p1 * (p1 -> exists(s:Class)((p2 s)))) -> exists(s:Class)((p2 s)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:(Class → Prop)). (λ(h:(p1 × (p1 → ∃(s:Class)((p2 s))))). (snd(h) fst(h)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-160 `thm_forall_impl_apply` (Derived)

- **Identifier:** `thm_forall_impl_apply` (`NBG-160`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(g:Class), (((Π(x:Class), ((p1 x) → (p2 x))) × (p1 g)) → (p2 g))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(g:Class), (((Pi(x:Class), ((p1 x) -> (p2 x))) * (p1 g)) -> (p2 g))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(g:Class). (λ(hBorel:((Π(x:Class), ((p1 x) → (p2 x))) × (p1 g))). ((fst(hBorel) g) snd(hBorel))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-161 `thm_binary_rule_apply` (Derived)

- **Identifier:** `thm_binary_rule_apply` (`NBG-161`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → (Class → Prop))), Π(T0:Class), Π(P:Class), ((((p1 T0) × (p1 P)) × (Π(A:Class), Π(B:Class), (((p1 A) × (p1 B)) → ((p2 A) B)))) → ((p2 T0) P))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> (Class -> Prop))), Pi(T0:Class), Pi(P:Class), ((((p1 T0) * (p1 P)) * (Pi(A:Class), Pi(B:Class), (((p1 A) * (p1 B)) -> ((p2 A) B)))) -> ((p2 T0) P))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → (Class → Prop))). (λ(T0:Class). (λ(P:Class). (λ(hDP:(((p1 T0) × (p1 P)) × (Π(A:Class), Π(B:Class), (((p1 A) × (p1 B)) → ((p2 A) B))))). (((snd(hDP) T0) P) fst(hDP)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-162 `thm_and_modus_ponens` (Derived)

- **Identifier:** `thm_and_modus_ponens` (`NBG-162`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), ((p1 × (p1 → p2)) → p2)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), ((p1 * (p1 -> p2)) -> p2)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(hYon:(p1 × (p1 → p2))). (snd(hYon) fst(hYon)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-163 `thm_and_impl_carry` (Derived)

- **Identifier:** `thm_and_impl_carry` (`NBG-163`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((p1 × (p2 → p3)) → (p2 → (p1 × p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((p1 * (p2 -> p3)) -> (p2 -> (p1 * p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(hKan:(p1 × (p2 → p3))). (λ(hSubG:p2). ⟨fst(hKan), (snd(hKan) hSubG)⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-164 `thm_or_and_distrib_right` (Derived)

- **Identifier:** `thm_or_and_distrib_right` (`NBG-164`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 ∨ p2) × p3) → ((p1 × p3) ∨ (p2 × p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 \/ p2) * p3) -> ((p1 * p3) \/ (p2 * p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((Π(C:Prop), ((p1 → C) → ((p2 → C) → C))) × p3)). (λ(C:Prop). (λ(fL:((p1 × p3) → C)). (λ(fR:((p2 × p3) → C)). (((fst(h) C) (λ(hxX:p1). (fL ⟨hxX, snd(h)⟩))) (λ(hxY:p2). (fR ⟨hxY, snd(h)⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-165 `thm_and_or_distrib_left` (Derived)

- **Identifier:** `thm_and_or_distrib_left` (`NBG-165`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((p1 × (p2 ∨ p3)) → ((p1 × p2) ∨ (p1 × p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((p1 * (p2 \/ p3)) -> ((p1 * p2) \/ (p1 * p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(p1 × (Π(C:Prop), ((p2 → C) → ((p3 → C) → C))))). (λ(C:Prop). (λ(fL:((p1 × p2) → C)). (λ(fR:((p1 × p3) → C)). (((snd(h) C) (λ(hyY:p2). (fL ⟨fst(h), hyY⟩))) (λ(hyZ:p3). (fR ⟨fst(h), hyZ⟩))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-166 `thm_and_interchange` (Derived)

- **Identifier:** `thm_and_interchange` (`NBG-166`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), (((p1 × p2) × (p3 × p4)) → ((p1 × p3) × (p2 × p4)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), (((p1 * p2) * (p3 * p4)) -> ((p1 * p3) * (p2 * p4)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:((p1 × p2) × (p3 × p4))). ⟨⟨fst(fst(h)), fst(snd(h))⟩, ⟨snd(fst(h)), snd(snd(h))⟩⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-167 `thm_or_both_cases_left` (Derived)

- **Identifier:** `thm_or_both_cases_left` (`NBG-167`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(p2:(Class → Prop)), Π(x:Class), Π(A:Class), (((((p1 x) A) × ((p2 x) → 𝟘)) ∨ (((p1 x) A) × (p2 x))) → ((p1 x) A))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(p2:(Class -> Prop)), Pi(x:Class), Pi(A:Class), (((((p1 x) A) * ((p2 x) -> Void)) \/ (((p1 x) A) * (p2 x))) -> ((p1 x) A))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(p2:(Class → Prop)). (λ(x:Class). (λ(A:Class). (λ(hOr:Π(C:Prop), (((((p1 x) A) × ((p2 x) → 𝟘)) → C) → (((((p1 x) A) × (p2 x)) → C) → C))). (((hOr ((p1 x) A)) (λ(hDiff:(((p1 x) A) × ((p2 x) → 𝟘))). fst(hDiff))) (λ(hInter:(((p1 x) A) × (p2 x))). fst(hInter))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-168 `thm_forall_iff_split` (Derived)

- **Identifier:** `thm_forall_iff_split` (`NBG-168`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), ((Π(X:Class), ((p1 X) ↔ (p2 X))) → ((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p2 X) → (p1 X)))))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), ((Pi(X:Class), ((p1 X) <-> (p2 X))) -> ((Pi(X:Class), ((p1 X) -> (p2 X))) * (Pi(X:Class), ((p2 X) -> (p1 X)))))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(hIff:Π(X:Class), ((p1 X) ↔ (p2 X))). ⟨(λ(X:Class). fst((hIff X))), (λ(X:Class). snd((hIff X)))⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-169 `thm_forall_iff_join` (Derived)

- **Identifier:** `thm_forall_iff_join` (`NBG-169`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), (((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p2 X) → (p1 X)))) → Π(X:Class), ((p1 X) ↔ (p2 X)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), (((Pi(X:Class), ((p1 X) -> (p2 X))) * (Pi(X:Class), ((p2 X) -> (p1 X)))) -> Pi(X:Class), ((p1 X) <-> (p2 X)))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(hConj:((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p2 X) → (p1 X))))). (λ(X:Class). ⟨(fst(hConj) X), (snd(hConj) X)⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-170 `thm_and_map_left` (Derived)

- **Identifier:** `thm_and_map_left` (`NBG-170`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × (p1 → p3)) → (p3 × p2))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * (p1 -> p3)) -> (p3 * p2))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × (p1 → p3))). ⟨(snd(h) fst(fst(h))), snd(fst(h))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-171 `thm_and_map_right` (Derived)

- **Identifier:** `thm_and_map_right` (`NBG-171`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × (p2 → p3)) → (p1 × p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * (p2 -> p3)) -> (p1 * p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × (p2 → p3))). ⟨fst(fst(h)), (snd(h) snd(fst(h)))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-172 `thm_xor_elim_left` (Derived)

- **Identifier:** `thm_xor_elim_left` (`NBG-172`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → (Class → Prop))), Π(x:Class), Π(B:Class), (((((p1 x) × (((p2 x) B) → 𝟘)) ∨ (((p2 x) B) × ((p1 x) → 𝟘))) × ((p1 x) → 𝟘)) → (((p2 x) B) × ((p1 x) → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> (Class -> Prop))), Pi(x:Class), Pi(B:Class), (((((p1 x) * (((p2 x) B) -> Void)) \/ (((p2 x) B) * ((p1 x) -> Void))) * ((p1 x) -> Void)) -> (((p2 x) B) * ((p1 x) -> Void)))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → (Class → Prop))). (λ(x:Class). (λ(B:Class). (λ(h:((Π(C:Prop), ((((p1 x) × (((p2 x) B) → 𝟘)) → C) → (((((p2 x) B) × ((p1 x) → 𝟘)) → C) → C))) × ((p1 x) → 𝟘))). ⟨(((fst(h) ((p2 x) B)) (λ(hL:((p1 x) × (((p2 x) B) → 𝟘))). false_elim(((p2 x) B), (snd(h) fst(hL))))) (λ(hR:(((p2 x) B) × ((p1 x) → 𝟘))). fst(hR))), snd(h)⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-173 `thm_xor_elim_right` (Derived)

- **Identifier:** `thm_xor_elim_right` (`NBG-173`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(p2:(Class → Prop)), Π(x:Class), Π(A:Class), ((((((p1 x) A) × ((p2 x) → 𝟘)) ∨ ((p2 x) × (((p1 x) A) → 𝟘))) × ((p2 x) → 𝟘)) → (((p1 x) A) × ((p2 x) → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(p2:(Class -> Prop)), Pi(x:Class), Pi(A:Class), ((((((p1 x) A) * ((p2 x) -> Void)) \/ ((p2 x) * (((p1 x) A) -> Void))) * ((p2 x) -> Void)) -> (((p1 x) A) * ((p2 x) -> Void)))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(p2:(Class → Prop)). (λ(x:Class). (λ(A:Class). (λ(h:((Π(C:Prop), (((((p1 x) A) × ((p2 x) → 𝟘)) → C) → ((((p2 x) × (((p1 x) A) → 𝟘)) → C) → C))) × ((p2 x) → 𝟘))). ⟨(((fst(h) ((p1 x) A)) (λ(hL:(((p1 x) A) × ((p2 x) → 𝟘))). fst(hL))) (λ(hR:((p2 x) × (((p1 x) A) → 𝟘))). false_elim(((p1 x) A), (snd(h) fst(hR))))), snd(h)⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-174 `thm_modus_ponens_absurd` (Derived)

- **Identifier:** `thm_modus_ponens_absurd` (`NBG-174`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × (p1 → p2)) × (p3 × (p2 → 𝟘))) → 𝟘)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * (p1 -> p2)) * (p3 * (p2 -> Void))) -> Void)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × (p1 → p2)) × (p3 × (p2 → 𝟘)))). (snd(snd(h)) (snd(fst(h)) fst(fst(h))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-175 `thm_and_map_both` (Derived)

- **Identifier:** `thm_and_map_both` (`NBG-175`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), (((p1 × p2) × ((p1 → p3) × (p2 → p4))) → (p3 × p4))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), (((p1 * p2) * ((p1 -> p3) * (p2 -> p4))) -> (p3 * p4))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:((p1 × p2) × ((p1 → p3) × (p2 → p4)))). ⟨(fst(snd(h)) fst(fst(h))), (snd(snd(h)) snd(fst(h)))⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-176 `thm_impl_then_and_rule` (Derived)

- **Identifier:** `thm_impl_then_and_rule` (`NBG-176`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), (((p1 → p2) × ((p2 × p3) → p4)) → ((p1 × p3) → p4))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), (((p1 -> p2) * ((p2 * p3) -> p4)) -> ((p1 * p3) -> p4))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(hSymTrans:((p1 → p2) × ((p2 × p3) → p4))). (λ(hPair:(p1 × p3)). (snd(hSymTrans) ⟨(fst(hSymTrans) fst(hPair)), snd(hPair)⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-177 `thm_forall_impl_and_intro` (Derived)

- **Identifier:** `thm_forall_impl_and_intro` (`NBG-177`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(p3:(Class → Prop)), (((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p1 X) → (p3 X)))) → Π(X:Class), ((p1 X) → ((p2 X) × (p3 X))))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(p3:(Class -> Prop)), (((Pi(X:Class), ((p1 X) -> (p2 X))) * (Pi(X:Class), ((p1 X) -> (p3 X)))) -> Pi(X:Class), ((p1 X) -> ((p2 X) * (p3 X))))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(p3:(Class → Prop)). (λ(hBoth:((Π(X:Class), ((p1 X) → (p2 X))) × (Π(X:Class), ((p1 X) → (p3 X))))). (λ(X:Class). (λ(hxA:(p1 X)). ⟨((fst(hBoth) X) hxA), ((snd(hBoth) X) hxA)⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-178 `thm_forall_impl_trans_through_and` (Derived)

- **Identifier:** `thm_forall_impl_trans_through_and` (`NBG-178`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(p3:(Class → Prop)), Π(p4:(Class → Prop)), (((Π(X:Class), (((p1 X) × (p2 X)) → (p3 X))) × (Π(X:Class), ((p4 X) → ((p1 X) × (p2 X))))) → Π(X:Class), ((p4 X) → (p3 X)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(p3:(Class -> Prop)), Pi(p4:(Class -> Prop)), (((Pi(X:Class), (((p1 X) * (p2 X)) -> (p3 X))) * (Pi(X:Class), ((p4 X) -> ((p1 X) * (p2 X))))) -> Pi(X:Class), ((p4 X) -> (p3 X)))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(p3:(Class → Prop)). (λ(p4:(Class → Prop)). (λ(h:((Π(X:Class), (((p1 X) × (p2 X)) → (p3 X))) × (Π(X:Class), ((p4 X) → ((p1 X) × (p2 X)))))). (λ(X:Class). (λ(hxD:(p4 X)). ((fst(h) X) ((snd(h) X) hxD)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-179 `thm_impl_trans_and` (Derived)

- **Identifier:** `thm_impl_trans_and` (`NBG-179`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 → p2) × (p2 → p3)) → (p1 → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 -> p2) * (p2 -> p3)) -> (p1 -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 → p2) × (p2 → p3))). (λ(hxy:p1). (snd(h) (fst(h) hxy)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-180 `thm_modus_tollens_absurd` (Derived)

- **Identifier:** `thm_modus_tollens_absurd` (`NBG-180`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), (((p1 → p2) × ((p2 → 𝟘) × p1)) → 𝟘)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), (((p1 -> p2) * ((p2 -> Void) * p1)) -> Void)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(h:((p1 → p2) × ((p2 → 𝟘) × p1))). (fst(snd(h)) (fst(h) snd(snd(h)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-181 `thm_impl_and_to_two_ors` (Derived)

- **Identifier:** `thm_impl_and_to_two_ors` (`NBG-181`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), Π(p5:Prop), (((p1 → (p2 × p3)) × p1) → ((p2 ∨ p4) × (p5 ∨ p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), Pi(p5:Prop), (((p1 -> (p2 * p3)) * p1) -> ((p2 \/ p4) * (p5 \/ p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(p5:Prop). (λ(h:((p1 → (p2 × p3)) × p1)). ⟨(λ(C:Prop). (λ(l:(p2 → C)). (λ(r:(p4 → C)). (l fst((fst(h) snd(h))))))), (λ(C:Prop). (λ(l:(p5 → C)). (λ(r:(p3 → C)). (r snd((fst(h) snd(h)))))))⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-182 `thm_impl_back_and_forth` (Derived)

- **Identifier:** `thm_impl_back_and_forth` (`NBG-182`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), (((p1 → p2) × (p2 → (p1 × p1))) → (p1 → (p1 × p2)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), (((p1 -> p2) * (p2 -> (p1 * p1))) -> (p1 -> (p1 * p2)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(hDiag:((p1 → p2) × (p2 → (p1 × p1)))). (λ(hxA:p1). ⟨fst((snd(hDiag) (fst(hDiag) hxA))), (fst(hDiag) hxA)⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-183 `thm_transitive_common_upper_bound` (Derived)

- **Identifier:** `thm_transitive_common_upper_bound` (`NBG-183`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), ((Π(x:Class), Π(y:Class), Π(z:Class), ((((p1 x) y) × ((p1 y) z)) → ((p1 x) z))) → (((((p1 a) b) × ((p1 c) b)) × ((p1 b) d)) → (((p1 a) d) × ((p1 c) d))))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), ((Pi(x:Class), Pi(y:Class), Pi(z:Class), ((((p1 x) y) * ((p1 y) z)) -> ((p1 x) z))) -> (((((p1 a) b) * ((p1 c) b)) * ((p1 b) d)) -> (((p1 a) d) * ((p1 c) d))))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). (λ(hTrans:Π(x:Class), Π(y:Class), Π(z:Class), ((((p1 x) y) × ((p1 y) z)) → ((p1 x) z))). (λ(hUB:((((p1 a) b) × ((p1 c) b)) × ((p1 b) d))). ⟨((((hTrans a) b) d) ⟨fst(fst(hUB)), snd(hUB)⟩), ((((hTrans c) b) d) ⟨snd(fst(hUB)), snd(hUB)⟩)⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-184 `thm_transitive_common_lower_bound` (Derived)

- **Identifier:** `thm_transitive_common_lower_bound` (`NBG-184`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), ((Π(x:Class), Π(y:Class), Π(z:Class), ((((p1 x) y) × ((p1 y) z)) → ((p1 x) z))) → ((((p1 d) b) × (((p1 b) a) × ((p1 b) c))) → (((p1 d) a) × ((p1 d) c))))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), ((Pi(x:Class), Pi(y:Class), Pi(z:Class), ((((p1 x) y) * ((p1 y) z)) -> ((p1 x) z))) -> ((((p1 d) b) * (((p1 b) a) * ((p1 b) c))) -> (((p1 d) a) * ((p1 d) c))))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). (λ(hTrans:Π(x:Class), Π(y:Class), Π(z:Class), ((((p1 x) y) × ((p1 y) z)) → ((p1 x) z))). (λ(hLB:(((p1 d) b) × (((p1 b) a) × ((p1 b) c)))). ⟨((((hTrans d) b) a) ⟨fst(hLB), fst(snd(hLB))⟩), ((((hTrans d) b) c) ⟨fst(hLB), snd(snd(hLB))⟩)⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-185 `thm_not_conclusion_to_not_and` (Derived)

- **Identifier:** `thm_not_conclusion_to_not_and` (`NBG-185`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((((p1 × p2) → p3) × (p3 → 𝟘)) → (p1 → (p2 → 𝟘)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((((p1 * p2) -> p3) * (p3 -> Void)) -> (p1 -> (p2 -> Void)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(((p1 × p2) → p3) × (p3 → 𝟘))). (λ(h1:p1). (λ(h2:p2). (snd(h) (fst(h) ⟨h1, h2⟩))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-186 `thm_impl_chain_apply` (Derived)

- **Identifier:** `thm_impl_chain_apply` (`NBG-186`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((((p1 → p2) × (p2 → p3)) × p1) → p3)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((((p1 -> p2) * (p2 -> p3)) * p1) -> p3)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(((p1 → p2) × (p2 → p3)) × p1)). (snd(fst(h)) (fst(fst(h)) snd(h)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-187 `thm_or_elim_common_goal` (Derived)

- **Identifier:** `thm_or_elim_common_goal` (`NBG-187`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → (Class → Prop))), Π(p2:(Class → (Class → Prop))), Π(p3:(Class → (Class → Prop))), Π(x:Class), Π(A:Class), (((((p1 x) A) → ((p2 x) A)) × (((p3 x) A) → ((p2 x) A))) → ((((p1 x) A) ∨ ((p3 x) A)) → ((p2 x) A)))`
- **Statement (ASCII):** `Pi(p1:(Class -> (Class -> Prop))), Pi(p2:(Class -> (Class -> Prop))), Pi(p3:(Class -> (Class -> Prop))), Pi(x:Class), Pi(A:Class), (((((p1 x) A) -> ((p2 x) A)) * (((p3 x) A) -> ((p2 x) A))) -> ((((p1 x) A) \/ ((p3 x) A)) -> ((p2 x) A)))`
- **Proof Term:** `(λ(p1:(Class → (Class → Prop))). (λ(p2:(Class → (Class → Prop))). (λ(p3:(Class → (Class → Prop))). (λ(x:Class). (λ(A:Class). (λ(h:((((p1 x) A) → ((p2 x) A)) × (((p3 x) A) → ((p2 x) A)))). (λ(hOr:Π(C:Prop), ((((p1 x) A) → C) → ((((p3 x) A) → C) → C))). (((hOr ((p2 x) A)) fst(h)) snd(h)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-188 `thm_impl_and_intro` (Derived)

- **Identifier:** `thm_impl_and_intro` (`NBG-188`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 → p2) × (p1 → p3)) → (p1 → (p2 × p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 -> p2) * (p1 -> p3)) -> (p1 -> (p2 * p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 → p2) × (p1 → p3))). (λ(hx:p1). ⟨(fst(h) hx), (snd(h) hx)⟩)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-189 `thm_and_rule_then_rule` (Derived)

- **Identifier:** `thm_and_rule_then_rule` (`NBG-189`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), Π(p5:Prop), ((((p1 × p2) → p3) × ((p4 × p3) → p5)) → (((p1 × p2) × p4) → p5))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), Pi(p5:Prop), ((((p1 * p2) -> p3) * ((p4 * p3) -> p5)) -> (((p1 * p2) * p4) -> p5))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(p5:Prop). (λ(h:(((p1 × p2) → p3) × ((p4 × p3) → p5))). (λ(hIn:((p1 × p2) × p4)). (snd(h) ⟨snd(hIn), (fst(h) fst(hIn))⟩))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-190 `thm_member_forall_apply` (Derived)

- **Identifier:** `thm_member_forall_apply` (`NBG-190`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(x:Class), (((p1 x) × (Π(Z:Class), ((p1 Z) → (p2 Z)))) → (p2 x))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(x:Class), (((p1 x) * (Pi(Z:Class), ((p1 Z) -> (p2 Z)))) -> (p2 x))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(x:Class). (λ(h:((p1 x) × (Π(Z:Class), ((p1 Z) → (p2 Z))))). ((snd(h) x) fst(h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-191 `thm_impl_trans_keep_premise` (Derived)

- **Identifier:** `thm_impl_trans_keep_premise` (`NBG-191`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 → p2) × ((p1 × p2) → p3)) → (p1 → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 -> p2) * ((p1 * p2) -> p3)) -> (p1 -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 → p2) × ((p1 × p2) → p3))). (λ(hxfx:p1). (snd(h) ⟨hxfx, (fst(h) hxfx)⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-192 `thm_apply_hypothesis` (Derived)

- **Identifier:** `thm_apply_hypothesis` (`NBG-192`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(p3:Prop), (((Π(Y:Class), ((p1 Y) → (p2 Y))) × ((Π(Y:Class), ((p1 Y) → (p2 Y))) → p3)) → p3)`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(p3:Prop), (((Pi(Y:Class), ((p1 Y) -> (p2 Y))) * ((Pi(Y:Class), ((p1 Y) -> (p2 Y))) -> p3)) -> p3)`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(p3:Prop). (λ(h:((Π(Y:Class), ((p1 Y) → (p2 Y))) × ((Π(Y:Class), ((p1 Y) → (p2 Y))) → p3))). (snd(h) fst(h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-193 `thm_impl_and_apply_swap` (Derived)

- **Identifier:** `thm_impl_and_apply_swap` (`NBG-193`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 → (p2 × p3)) × p1) → (p3 × p2))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 -> (p2 * p3)) * p1) -> (p3 * p2))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 → (p2 × p3)) × p1)). ⟨snd((fst(h) snd(h))), fst((fst(h) snd(h)))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-194 `thm_modus_ponens_then_impl` (Derived)

- **Identifier:** `thm_modus_ponens_then_impl` (`NBG-194`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × (p1 → p2)) × (p2 → p3)) → (p1 × p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * (p1 -> p2)) * (p2 -> p3)) -> (p1 * p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × (p1 → p2)) × (p2 → p3))). ⟨fst(fst(h)), (snd(h) (snd(fst(h)) fst(fst(h))))⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-195 `thm_curry` (Derived)

- **Identifier:** `thm_curry` (`NBG-195`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) → p3) → (p1 → (p2 → p3)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) -> p3) -> (p1 -> (p2 -> p3)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) → p3)). (λ(hxA:p1). (λ(hxB:p2). (h ⟨hxA, hxB⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-196 `thm_uncurry` (Derived)

- **Identifier:** `thm_uncurry` (`NBG-196`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((p1 → (p2 → p3)) → ((p1 × p2) → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((p1 -> (p2 -> p3)) -> ((p1 * p2) -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(p1 → (p2 → p3))). (λ(hAB:(p1 × p2)). ((h fst(hAB)) snd(hAB)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-197 `thm_or_both_refuted` (Derived)

- **Identifier:** `thm_or_both_refuted` (`NBG-197`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((((p1 ∨ (p2 × p3)) × (p1 → 𝟘)) × (p3 → 𝟘)) → 𝟘)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((((p1 \/ (p2 * p3)) * (p1 -> Void)) * (p3 -> Void)) -> Void)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(((Π(C:Prop), ((p1 → C) → (((p2 × p3) → C) → C))) × (p1 → 𝟘)) × (p3 → 𝟘))). (((fst(fst(h)) 𝟘) snd(fst(h))) (λ(hR:(p2 × p3)). (snd(h) snd(hR))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-198 `thm_disjunctive_syllogism_under_impl` (Derived)

- **Identifier:** `thm_disjunctive_syllogism_under_impl` (`NBG-198`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:(Class → Prop)), Π(p2:(Class → Prop)), Π(p3:(Class → (Class → Prop))), Π(x:Class), Π(B2:Class), ((((p1 x) → ((p2 x) ∨ ((p3 x) B2))) × (((p1 x) × (p2 x)) → 𝟘)) → ((p1 x) → ((p3 x) B2)))`
- **Statement (ASCII):** `Pi(p1:(Class -> Prop)), Pi(p2:(Class -> Prop)), Pi(p3:(Class -> (Class -> Prop))), Pi(x:Class), Pi(B2:Class), ((((p1 x) -> ((p2 x) \/ ((p3 x) B2))) * (((p1 x) * (p2 x)) -> Void)) -> ((p1 x) -> ((p3 x) B2)))`
- **Proof Term:** `(λ(p1:(Class → Prop)). (λ(p2:(Class → Prop)). (λ(p3:(Class → (Class → Prop))). (λ(x:Class). (λ(B2:Class). (λ(h:(((p1 x) → Π(C:Prop), (((p2 x) → C) → ((((p3 x) B2) → C) → C))) × (((p1 x) × (p2 x)) → 𝟘))). (λ(hxB1:(p1 x)). ((((fst(h) hxB1) ((p3 x) B2)) (λ(hxA:(p2 x)). false_elim(((p3 x) B2), (snd(h) ⟨hxB1, hxA⟩)))) (λ(hxB2:((p3 x) B2)). hxB2)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-199 `thm_and3_drop_middle` (Derived)

- **Identifier:** `thm_and3_drop_middle` (`NBG-199`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × p3) → (p1 × p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * p3) -> (p1 * p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × p3)). ⟨fst(fst(h)), snd(h)⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-200 `thm_and3_drop_first` (Derived)

- **Identifier:** `thm_and3_drop_first` (`NBG-200`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × p3) → (p2 × p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * p3) -> (p2 * p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × p3)). ⟨snd(fst(h)), snd(h)⟩))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-201 `thm_impl_and3_intro` (Derived)

- **Identifier:** `thm_impl_and3_intro` (`NBG-201`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), ((((p1 → p2) × (p1 → p3)) × (p1 → p4)) → (p1 → ((p2 × p3) × p4)))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), ((((p1 -> p2) * (p1 -> p3)) * (p1 -> p4)) -> (p1 -> ((p2 * p3) * p4)))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:(((p1 → p2) × (p1 → p3)) × (p1 → p4))). (λ(huP:p1). ⟨⟨(fst(fst(h)) huP), (snd(fst(h)) huP)⟩, (snd(h) huP)⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-202 `thm_impl_and_proj_right` (Derived)

- **Identifier:** `thm_impl_and_proj_right` (`NBG-202`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), ((p1 → (p2 × p3)) → (p1 → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), ((p1 -> (p2 * p3)) -> (p1 -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:(p1 → (p2 × p3))). (λ(hxEq:p1). snd((h hxEq)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-203 `thm_impl_trans_three` (Derived)

- **Identifier:** `thm_impl_trans_three` (`NBG-203`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), ((((p1 → p2) × (p3 → p4)) × (p1 → p3)) → (p1 → p4))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), ((((p1 -> p2) * (p3 -> p4)) * (p1 -> p3)) -> (p1 -> p4))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:(((p1 → p2) × (p3 → p4)) × (p1 → p3))). (λ(huX:p1). (snd(fst(h)) (snd(h) huX))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-204 `thm_and_right_impl` (Derived)

- **Identifier:** `thm_and_right_impl` (`NBG-204`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), (((p1 × p2) × (p2 → p3)) → (p1 → p3))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), (((p1 * p2) * (p2 -> p3)) -> (p1 -> p3))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(h:((p1 × p2) × (p2 → p3))). (λ(hfHom:p1). (snd(h) snd(fst(h))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-205 `thm_impl_and_intro_then_rule` (Derived)

- **Identifier:** `thm_impl_and_intro_then_rule` (`NBG-205`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), Π(p3:Prop), Π(p4:Prop), ((((p1 → p2) × (p1 → p3)) × ((p2 × p3) → p4)) → (p1 → p4))`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), Pi(p3:Prop), Pi(p4:Prop), ((((p1 -> p2) * (p1 -> p3)) * ((p2 * p3) -> p4)) -> (p1 -> p4))`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(p3:Prop). (λ(p4:Prop). (λ(h:(((p1 → p2) × (p1 → p3)) × ((p2 × p3) → p4))). (λ(hpOm:p1). (snd(h) ⟨(fst(fst(h)) hpOm), (snd(fst(h)) hpOm)⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-206 `thm_modus_ponens_and` (Derived)

- **Identifier:** `thm_modus_ponens_and` (`NBG-206`, kind: `Derived`)
- **Statement (Unicode):** `Π(p1:Prop), Π(p2:Prop), (((p1 → p2) × p1) → p2)`
- **Statement (ASCII):** `Pi(p1:Prop), Pi(p2:Prop), (((p1 -> p2) * p1) -> p2)`
- **Proof Term:** `(λ(p1:Prop). (λ(p2:Prop). (λ(h:((p1 → p2) × p1)). (fst(h) snd(h)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-207 `thm_pigraph_set` (Derived)

- **Identifier:** `thm_pigraph_set` (`NBG-207`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), ∀(f∈PiGraph(F))(set(f))`
- **Statement (ASCII):** `Pi(F:Class), forall(f in PiGraph(F))(set(f))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(h:(f ∈ PiGraph(F))). fst(let asT:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(s:Class)((DOPair(x, s) ∈ f)))) × function(f)))) = h in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-208 `thm_pigraph_pairs` (Derived)

- **Identifier:** `thm_pigraph_pairs` (`NBG-208`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), ∀(f∈PiGraph(F))(∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x))))))))`
- **Statement (ASCII):** `Pi(F:Class), forall(f in PiGraph(F))(forall(p in f)(exists(x:Class)(exists(y:Class)(((p = DOPair(x, y)) * ((x in Dom(F)) * (y in ValOf(F, x))))))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(h:(f ∈ PiGraph(F))). fst(snd(let asT:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(s:Class)((DOPair(x, s) ∈ f)))) × function(f)))) = h in asT)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-209 `thm_pigraph_func` (Derived)

- **Identifier:** `thm_pigraph_func` (`NBG-209`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), ∀(f∈PiGraph(F))(function(f))`
- **Statement (ASCII):** `Pi(F:Class), forall(f in PiGraph(F))(function(f))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(h:(f ∈ PiGraph(F))). snd(snd(snd(let asT:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(s:Class)((DOPair(x, s) ∈ f)))) × function(f)))) = h in asT))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-210 `thm_pigraph_total` (Derived)

- **Identifier:** `thm_pigraph_total` (`NBG-210`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(x:Class), ((f ∈ PiGraph(F)) → ((x ∈ Dom(F)) → ∃(s:Class)((DOPair(x, s) ∈ f))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(x:Class), ((f in PiGraph(F)) -> ((x in Dom(F)) -> exists(s:Class)((DOPair(x, s) in f))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(x:Class). (λ(h:(f ∈ PiGraph(F))). (λ(hx:(x ∈ Dom(F))). ((fst(snd(snd(let asT:(set(f) × ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) × ((∀(x∈Dom(F))(∃(s:Class)((DOPair(x, s) ∈ f)))) × function(f)))) = h in asT))) x) hx))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-211 `thm_pigraph_empty_domain` (Derived)

- **Identifier:** `thm_pigraph_empty_domain` (`NBG-211`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), ((∅ ∈ PiGraph(F)) ↔ (Dom(F) = ∅))`
- **Statement (ASCII):** `Pi(F:Class), ((EmptySet in PiGraph(F)) <-> (Dom(F) = EmptySet))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(section:(∅ ∈ PiGraph(F))). let total:∀(x∈Dom(F))(∃(s:Class)((DOPair(x, s) ∈ ∅))) = (λ(x:Class). (λ(hx:(x ∈ Dom(F))). (((thm_pigraph_total(F, ∅) x) section) hx))) in (axm_extensionality(Dom(F), ∅) (λ(x:Class). ⟨(λ(hx:(x ∈ Dom(F))). ((((total x) hx) (x ∈ ∅)) (λ(y:Class). (λ(entry:(DOPair(x, y) ∈ ∅)). false_elim((x ∈ ∅), pst_empty_no_elements(DOPair(x, y), entry)))))), (λ(hx:(x ∈ ∅)). false_elim((x ∈ Dom(F)), pst_empty_no_elements(x, hx)))⟩))), (λ(empty:(Dom(F) = ∅)). ⟨pst_empty_set, ⟨(λ(p:Class). (λ(hp:(p ∈ ∅)). false_elim(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))), pst_empty_no_elements(p, hp)))), ⟨(λ(x:Class). (λ(hx:(x ∈ Dom(F))). false_elim(∃(s:Class)((DOPair(x, s) ∈ ∅)), pst_empty_no_elements(x, transport(Class, (λ(D:Class). (x ∈ D)), Dom(F), ∅, empty, hx))))), (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h:((DOPair(x, y) ∈ ∅) × (DOPair(x, z) ∈ ∅))). false_elim((y = z), pst_empty_no_elements(DOPair(x, y), fst(h)))))))⟩⟩⟩)⟩)`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-212 `thm_pigraph_set_func` (Derived)

- **Identifier:** `thm_pigraph_set_func` (`NBG-212`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), ∀(f∈PiGraph(F))((set(f) × function(f)))`
- **Statement (ASCII):** `Pi(F:Class), forall(f in PiGraph(F))((set(f) * function(f)))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(h:(f ∈ PiGraph(F))). ⟨(thm_pigraph_set(F, f) h), (thm_pigraph_func(F, f) h)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-213 `thm_pigraph_intro` (Derived)

- **Identifier:** `thm_pigraph_intro` (`NBG-213`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), (set(f) → ((∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))) → ((∀(x∈Dom(F))(∃(s:Class)((DOPair(x, s) ∈ f)))) → (function(f) → (f ∈ PiGraph(F))))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), (set(f) -> ((forall(p in f)(exists(x:Class)(exists(y:Class)(((p = DOPair(x, y)) * ((x in Dom(F)) * (y in ValOf(F, x)))))))) -> ((forall(x in Dom(F))(exists(s:Class)((DOPair(x, s) in f)))) -> (function(f) -> (f in PiGraph(F))))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(hs:set(f)). (λ(hp:∀(p∈f)(∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x)))))))). (λ(ht:∀(x∈Dom(F))(∃(s:Class)((DOPair(x, s) ∈ f)))). (λ(hf:function(f)). ⟨hs, ⟨hp, ⟨ht, hf⟩⟩⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-214 `thm_value_of_graph_pair` (Derived)

- **Identifier:** `thm_value_of_graph_pair` (`NBG-214`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(u:Class), Π(y:Class), (function(F) → ((DOPair(u, y) ∈ F) → (ValOf(F, u) = y)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(u:Class), Pi(y:Class), (function(F) -> ((DOPair(u, y) in F) -> (ValOf(F, u) = y)))`
- **Proof Term:** `(λ(F:Class). (λ(u:Class). (λ(y:Class). (λ(single:function(F)). (λ(hy:(DOPair(u, y) ∈ F)). (axm_extensionality(ValOf(F, u), y) (λ(z:Class). ⟨(λ(hz:(z ∈ ValOf(F, u))). (((let asT:Π(C:Prop), (((∃(s:Class)(((DOPair(u, s) ∈ F) × (z ∈ s)))) → C) → ((((∃(s:Class)((DOPair(u, s) ∈ F))) → 𝟘) → C) → C)) = snd(let asT:(set(z) × ((∃(s:Class)(((DOPair(u, s) ∈ F) × (z ∈ s)))) ∨ ((∃(s:Class)((DOPair(u, s) ∈ F))) → 𝟘))) = hz in asT) in asT (z ∈ y)) (λ(ex1:∃(s:Class)(((DOPair(u, s) ∈ F) × (z ∈ s)))). ((ex1 (z ∈ y)) (λ(s:Class). (λ(hs:((DOPair(u, s) ∈ F) × (z ∈ s))). transport(Class, (λ(w:Class). (z ∈ w)), s, y, ((((let asT:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ F) × (DOPair(x, z) ∈ F)) → (y = z)) = single in asT u) s) y) ⟨fst(hs), hy⟩), snd(hs))))))) (λ(nex:((∃(s:Class)((DOPair(u, s) ∈ F))) → 𝟘)). false_elim((z ∈ y), (nex let asT:∃(s:Class)((DOPair(u, s) ∈ F)) = (λ(C:Prop). (λ(k:Π(s:Class), ((DOPair(u, s) ∈ F) → C)). ((k y) hy))) in asT))))), (λ(hzy:(z ∈ y)). ⟨let asT:∃(Y:Class)((z ∈ Y)) = (thm_member_is_set(z, y) hzy) in asT, (λ(C:Prop). (λ(l:((∃(s:Class)(((DOPair(u, s) ∈ F) × (z ∈ s)))) → C)). (λ(r:(((∃(s:Class)((DOPair(u, s) ∈ F))) → 𝟘) → C)). (l (λ(C:Prop). (λ(k:Π(s:Class), (((DOPair(u, s) ∈ F) × (z ∈ s)) → C)). ((k y) ⟨hy, hzy⟩)))))))⟩)⟩)))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-215 `thm_pigraph_value` (Derived)

- **Identifier:** `thm_pigraph_value` (`NBG-215`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(a:Class), Π(b:Class), ((f ∈ PiGraph(F)) → ((DOPair(a, b) ∈ f) → ((a ∈ Dom(F)) × (b ∈ ValOf(F, a)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(a:Class), Pi(b:Class), ((f in PiGraph(F)) -> ((DOPair(a, b) in f) -> ((a in Dom(F)) * (b in ValOf(F, a)))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(a:Class). (λ(b:Class). (λ(h:(f ∈ PiGraph(F))). (λ(hab:(DOPair(a, b) ∈ f)). (((((thm_pigraph_pairs(F, f) h) DOPair(a, b)) hab) ((a ∈ Dom(F)) × (b ∈ ValOf(F, a)))) (λ(x1:Class). (λ(e1:∃(x:Class)(((DOPair(a, b) = DOPair(x1, x)) × ((x1 ∈ Dom(F)) × (x ∈ ValOf(F, x1)))))). ((e1 ((a ∈ Dom(F)) × (b ∈ ValOf(F, a)))) (λ(y1:Class). (λ(e2:((DOPair(a, b) = DOPair(x1, y1)) × ((x1 ∈ Dom(F)) × (y1 ∈ ValOf(F, x1))))). ⟨transport(Class, (λ(w:Class). (w ∈ Dom(F))), x1, a, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) a) x1) fst((((thm_dunaev_pair_injectivity(a, b) x1) y1) fst(e2)))), fst(snd(e2))), transport(Class, (λ(w:Class). (b ∈ ValOf(F, w))), x1, a, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) a) x1) fst((((thm_dunaev_pair_injectivity(a, b) x1) y1) fst(e2)))), transport(Class, (λ(w:Class). (w ∈ ValOf(F, x1))), y1, b, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) y1) snd((((thm_dunaev_pair_injectivity(a, b) x1) y1) fst(e2)))), snd(snd(e2))))⟩))))))))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-216 `thm_pigraph_sub_pimodel` (Derived)

- **Identifier:** `thm_pigraph_sub_pimodel` (`NBG-216`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), ∀(f∈PiGraph(F))((f ∈ PiModel(F)))`
- **Statement (ASCII):** `Pi(F:Class), forall(f in PiGraph(F))((f in PiModel(F)))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(h:(f ∈ PiGraph(F))). ⟨(thm_pigraph_set(F, f) h), (λ(u:Class). (λ(hu:(u ∈ Dom(F))). (((((thm_pigraph_total(F, f) u) h) hu) (ValOf(f, u) ∈ ValOf(F, u))) (λ(y:Class). (λ(hy:(DOPair(u, y) ∈ f)). transport(Class, (λ(w:Class). (w ∈ ValOf(F, u))), y, ValOf(f, u), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(f, u)) y) (((thm_value_of_graph_pair(f, u) y) (thm_pigraph_func(F, f) h)) hy)), snd(((((thm_pigraph_value(F, f) u) y) h) hy))))))))⟩)))`
- **Axioms Used:** `axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-217 `thm_pigraph_ext` (Derived)

- **Identifier:** `thm_pigraph_ext` (`NBG-217`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(g:Class), ((f ∈ PiGraph(F)) → ((g ∈ PiGraph(F)) → (FamEq(f, g) → (f = g))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(g:Class), ((f in PiGraph(F)) -> ((g in PiGraph(F)) -> (FamEq(f, g) -> (f = g))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(g:Class). (λ(hf:(f ∈ PiGraph(F))). (λ(hg:(g ∈ PiGraph(F))). (λ(hH:FamEq(f, g)). (axm_extensionality(f, g) (λ(p:Class). ⟨(λ(hp:(p ∈ f)). (((((thm_pigraph_pairs(F, f) hf) p) hp) (p ∈ g)) (λ(x:Class). (λ(e1:∃(x1:Class)(((p = DOPair(x, x1)) × ((x ∈ Dom(F)) × (x1 ∈ ValOf(F, x)))))). ((e1 (p ∈ g)) (λ(y:Class). (λ(e2:((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x))))). (((((thm_pigraph_total(F, g) x) hg) fst(snd(e2))) (p ∈ g)) (λ(y2:Class). (λ(hy2:(DOPair(x, y2) ∈ g)). transport(Class, (λ(w:Class). (w ∈ g)), DOPair(x, y2), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y2)) transport(Class, (λ(w:Class). (p = DOPair(x, w))), y, y2, ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) y) ValOf(f, x)) y2) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(f, x)) y) (((thm_value_of_graph_pair(f, x) y) (thm_pigraph_func(F, f) hf)) transport(Class, (λ(w:Class). (w ∈ f)), p, DOPair(x, y), fst(e2), hp)))) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(f, x)) ValOf(g, x)) y2) ((let asT:∀(x∈Dom(g))((ValOf(f, x) = ValOf(g, x))) = hH in asT x) let asT:(x ∈ Dom(g)) = ⟨(λ(C:Prop). (λ(k:Π(x1:Class), ((x ∈ x1) → C)). ((k Dom(F)) fst(snd(e2))))), (λ(C:Prop). (λ(k:Π(x1:Class), ((DOPair(x, x1) ∈ g) → C)). ((k y2) hy2)))⟩ in asT)) (((thm_value_of_graph_pair(g, x) y2) (thm_pigraph_func(F, g) hg)) hy2))), fst(e2))), hy2))))))))))), (λ(hp:(p ∈ g)). (((((thm_pigraph_pairs(F, g) hg) p) hp) (p ∈ f)) (λ(x:Class). (λ(e1:∃(x1:Class)(((p = DOPair(x, x1)) × ((x ∈ Dom(F)) × (x1 ∈ ValOf(F, x)))))). ((e1 (p ∈ f)) (λ(y:Class). (λ(e2:((p = DOPair(x, y)) × ((x ∈ Dom(F)) × (y ∈ ValOf(F, x))))). (((((thm_pigraph_total(F, f) x) hf) fst(snd(e2))) (p ∈ f)) (λ(y2:Class). (λ(hy2:(DOPair(x, y2) ∈ f)). transport(Class, (λ(w:Class). (w ∈ f)), DOPair(x, y2), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y2)) transport(Class, (λ(w:Class). (p = DOPair(x, w))), y, y2, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y2) y) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) y2) ValOf(f, x)) y) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(f, x)) y2) (((thm_value_of_graph_pair(f, x) y2) (thm_pigraph_func(F, f) hf)) hy2))) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(f, x)) ValOf(g, x)) y) ((let asT:∀(x∈Dom(g))((ValOf(f, x) = ValOf(g, x))) = hH in asT x) let asT:(x ∈ Dom(g)) = ⟨(λ(C:Prop). (λ(k:Π(x1:Class), ((x ∈ x1) → C)). ((k Dom(F)) fst(snd(e2))))), (λ(C:Prop). (λ(k:Π(x1:Class), ((DOPair(x, x1) ∈ g) → C)). ((k y) transport(Class, (λ(w:Class). (w ∈ g)), p, DOPair(x, y), fst(e2), hp))))⟩ in asT)) (((thm_value_of_graph_pair(g, x) y) (thm_pigraph_func(F, g) hg)) transport(Class, (λ(w:Class). (w ∈ g)), p, DOPair(x, y), fst(e2), hp))))), fst(e2))), hy2)))))))))))⟩))))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-218 `thm_binary_union_set` (Derived)

- **Identifier:** `thm_binary_union_set` (`NBG-218`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (set(A) → (set(B) → set((A ∪ B))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (set(A) -> (set(B) -> set((A u+ B))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(ha:set(A)). (λ(hb:set(B)). (axm_heredity((A ∪ B), ⋃({A, B})) ⟨(snd(def_subclass((A ∪ B), ⋃({A, B}))) (λ(z:Class). (λ(hz:(z ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z ∈ A) → C) → (((z ∈ B) → C) → C)) = let asT:((z ∈ A) ∨ (z ∈ B)) = hz in asT in asT ∃(w∈{A, B})((z ∈ w))) (λ(hs:(z ∈ A)). (λ(C:Prop). (λ(k:Π(w:Class), (((w ∈ {A, B}) × (z ∈ w)) → C)). ((k A) ⟨(thm_upair_left_in(A, B) ha), hs⟩))))) (λ(hs:(z ∈ B)). (λ(C:Prop). (λ(k:Π(w:Class), (((w ∈ {A, B}) × (z ∈ w)) → C)). ((k B) ⟨(thm_upair_right_in(A, B) hb), hs⟩)))))))), axm_union_set({A, B}, (axm_pair_set(A, B) ⟨ha, hb⟩))⟩)))))`
- **Axioms Used:** `axm_heredity, axm_union_set, axm_pair_set`
- **Definitions Used:** `(none)`

### NBG-219 `thm_mark_set` (Derived)

- **Identifier:** `thm_mark_set` (`NBG-219`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(n:Class), (set(A) → (set(n) → set(mark(A, n))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(n:Class), (set(A) -> (set(n) -> set(mark(A, n))))`
- **Proof Term:** `(λ(A:Class). (λ(n:Class). (λ(hA:set(A)). (λ(hn:set(n)). (axm_heredity(mark(A, n), 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n}))) ⟨(snd(def_subclass(mark(A, n), 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n})))) (λ(z:Class). (λ(hz:(z ∈ mark(A, n))). (((let asT:Π(C:Prop), (((set({∅, n}) × (z = {∅, n})) → C) → (((set(z) × (∃(a∈A)((z = TaggedElement(a, n))))) → C) → C)) = let asT:((set({∅, n}) × (z = {∅, n})) ∨ (set(z) × (∃(a∈A)((z = TaggedElement(a, n)))))) = hz in asT in asT (z ∈ 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n})))) (λ(hdr:(set({∅, n}) × (z = {∅, n}))). let asT:(z ∈ 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n}))) = ⟨(thm_member_is_set(z, mark(A, n)) hz), transport(Class, (λ(q:Class). (q ⊆ (𝒫(𝒫(𝒫(A))) ∪ {n}))), {∅, n}, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) {∅, n}) snd(hdr)), (snd(def_subclass({∅, n}, (𝒫(𝒫(𝒫(A))) ∪ {n}))) (λ(y:Class). (λ(hy:(y ∈ {∅, n})). (((let asT:Π(C:Prop), (((y = ∅) → C) → (((y = n) → C) → C)) = snd((fst((def_upair(∅, n) y)) hy)) in asT (y ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))) (λ(e:(y = ∅)). transport(Class, (λ(k:Class). (k ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))), ∅, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) ∅) e), (((thm_subset_member(𝒫(𝒫(𝒫(A))), (𝒫(𝒫(𝒫(A))) ∪ {n})) thm_union_subset_left(𝒫(𝒫(𝒫(A))), {n})) ∅) let asT:(∅ ∈ 𝒫(𝒫(𝒫(A)))) = ⟨pst_empty_set, thm_emptyset_subset_all(𝒫(𝒫(A)))⟩ in asT)))) (λ(e:(y = n)). transport(Class, (λ(k:Class). (k ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))), n, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) n) e), (((thm_subset_member({n}, (𝒫(𝒫(𝒫(A))) ∪ {n})) thm_union_subset_right(𝒫(𝒫(𝒫(A))), {n})) n) thm_singleton_self_in(n, hn)))))))))⟩ in asT)) (λ(pay:(set(z) × (∃(a∈A)((z = TaggedElement(a, n)))))). ((snd(pay) (z ∈ 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n})))) (λ(a:Class). (λ(ha:((a ∈ A) × (z = TaggedElement(a, n)))). let asT:(z ∈ 𝒫((𝒫(𝒫(𝒫(A))) ∪ {n}))) = ⟨(thm_member_is_set(z, mark(A, n)) hz), transport(Class, (λ(q:Class). (q ⊆ (𝒫(𝒫(𝒫(A))) ∪ {n}))), {{{{a}}}, n}, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) {{{{a}}}, n}) snd(ha)), (snd(def_subclass({{{{a}}}, n}, (𝒫(𝒫(𝒫(A))) ∪ {n}))) (λ(y:Class). (λ(hy:(y ∈ {{{{a}}}, n})). (((let asT:Π(C:Prop), (((y = {{{a}}}) → C) → (((y = n) → C) → C)) = snd((fst((def_upair({{{a}}}, n) y)) hy)) in asT (y ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))) (λ(e:(y = {{{a}}})). transport(Class, (λ(k:Class). (k ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))), {{{a}}}, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) {{{a}}}) e), (((thm_subset_member(𝒫(𝒫(𝒫(A))), (𝒫(𝒫(𝒫(A))) ∪ {n})) thm_union_subset_left(𝒫(𝒫(𝒫(A))), {n})) {{{a}}}) let asT:({{{a}}} ∈ 𝒫(𝒫(𝒫(A)))) = ⟨(axm_heredity({{{a}}}, {{{a}}, {{a}}}) ⟨thm_singleton_subset_upair_left({{a}}, {{a}}), (axm_pair_set({{a}}, {{a}}) ⟨(thm_member_is_set({{a}}, 𝒫(𝒫(A))) let asT:({{a}} ∈ 𝒫(𝒫(A))) = ⟨(axm_heredity({{a}}, {{a}, {a}}) ⟨thm_singleton_subset_upair_left({a}, {a}), (axm_pair_set({a}, {a}) ⟨(thm_member_is_set({a}, 𝒫(A)) let asT:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in asT), (thm_member_is_set({a}, 𝒫(A)) let asT:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in asT)⟩)⟩), (snd(def_subclass({{a}}, 𝒫(A))) (λ(y:Class). (λ(hy:(y ∈ {{a}})). transport(Class, (λ(k:Class). (k ∈ 𝒫(A))), {a}, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) {a}) (thm_singleton_elem_eq({a}, y) hy)), let asT:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in asT))))⟩ in asT), (thm_member_is_set({{a}}, 𝒫(𝒫(A))) let asT:({{a}} ∈ 𝒫(𝒫(A))) = ⟨(axm_heredity({{a}}, {{a}, {a}}) ⟨thm_singleton_subset_upair_left({a}, {a}), (axm_pair_set({a}, {a}) ⟨(thm_member_is_set({a}, 𝒫(A)) let asT:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in asT), (thm_member_is_set({a}, 𝒫(A)) let asT:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in asT)⟩)⟩), (snd(def_subclass({{a}}, 𝒫(A))) (λ(y:Class). (λ(hy:(y ∈ {{a}})). transport(Class, (λ(k:Class). (k ∈ 𝒫(A))), {a}, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) {a}) (thm_singleton_elem_eq({a}, y) hy)), let asT:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in asT))))⟩ in asT)⟩)⟩), (snd(def_subclass({{{a}}}, 𝒫(𝒫(A)))) (λ(y:Class). (λ(hy:(y ∈ {{{a}}})). transport(Class, (λ(k:Class). (k ∈ 𝒫(𝒫(A)))), {{a}}, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) {{a}}) (thm_singleton_elem_eq({{a}}, y) hy)), let asT:({{a}} ∈ 𝒫(𝒫(A))) = ⟨(axm_heredity({{a}}, {{a}, {a}}) ⟨thm_singleton_subset_upair_left({a}, {a}), (axm_pair_set({a}, {a}) ⟨(thm_member_is_set({a}, 𝒫(A)) let asT:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in asT), (thm_member_is_set({a}, 𝒫(A)) let asT:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in asT)⟩)⟩), (snd(def_subclass({{a}}, 𝒫(A))) (λ(y:Class). (λ(hy:(y ∈ {{a}})). transport(Class, (λ(k:Class). (k ∈ 𝒫(A))), {a}, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) {a}) (thm_singleton_elem_eq({a}, y) hy)), let asT:({a} ∈ 𝒫(A)) = ⟨(axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩), (snd(def_subclass({a}, A)) (λ(y:Class). (λ(hy:(y ∈ {a})). transport(Class, (λ(k:Class). (k ∈ A)), a, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) a) (thm_singleton_elem_eq(a, y) hy)), fst(ha)))))⟩ in asT))))⟩ in asT))))⟩ in asT)))) (λ(e:(y = n)). transport(Class, (λ(k:Class). (k ∈ (𝒫(𝒫(𝒫(A))) ∪ {n}))), n, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) n) e), (((thm_subset_member({n}, (𝒫(𝒫(𝒫(A))) ∪ {n})) thm_union_subset_right(𝒫(𝒫(𝒫(A))), {n})) n) thm_singleton_self_in(n, hn)))))))))⟩ in asT)))))))), axm_exponent((𝒫(𝒫(𝒫(A))) ∪ {n}), ((thm_binary_union_set(𝒫(𝒫(𝒫(A))), {n}) axm_exponent(𝒫(𝒫(A)), axm_exponent(𝒫(A), axm_exponent(A, hA)))) (axm_heredity({n}, {n, n}) ⟨thm_singleton_subset_upair_left(n, n), (axm_pair_set(n, n) ⟨hn, hn⟩)⟩)))⟩)))))`
- **Axioms Used:** `axm_heredity, pst_empty_set, axm_pair_set, axm_exponent, pst_empty_no_elements, axm_union_set`
- **Definitions Used:** `(none)`

### NBG-220 `thm_dunaev_pair_set` (Derived)

- **Identifier:** `thm_dunaev_pair_set` (`NBG-220`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((set(A) × set(B)) → set(DOPair(A, B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((set(A) * set(B)) -> set(DOPair(A, B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(h:(set(A) × set(B))). ((thm_binary_union_set(mark(A, {∅}), mark(B, {∅, {∅}})) ((thm_mark_set(A, {∅}) fst(h)) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩))) ((thm_mark_set(B, {∅, {∅}}) snd(h)) (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩))))))`
- **Axioms Used:** `axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-221 `thm_dunaev_pr1_derived` (Derived)

- **Identifier:** `thm_dunaev_pr1_derived` (`NBG-221`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (pr1(DOPair(A, B)) = A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (pr1(DOPair(A, B)) = A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(pr({∅})(DOPair(A, B)), A) (λ(z:Class). ⟨(λ(hP:(z ∈ pr({∅})(DOPair(A, B)))). (((let asT:Π(C1:Prop), ((((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅})))))) → C1) → ((((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}})))))) → C1) → C1)) = let asT:(((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a1∈A)((TaggedElement(z, {∅}) = TaggedElement(a1, {∅})))))) ∨ ((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}}))))))) = snd(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT) in asT in asT (z ∈ A)) (λ(component:((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅}))))))). (((let asT:Π(C1:Prop), (((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) → C1) → (((set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅}))))) → C1) → C1)) = component in asT (z ∈ A)) (λ(h:(set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}}))). (((let asT:Π(C1:Prop), ((({{{z}}} = ∅) → C1) → ((({{{z}}} = {∅}) → C1) → C1)) = snd((fst((def_upair(∅, {∅}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), TaggedElement(z, {∅}), {∅, {∅}}, snd(h), (thm_upair_left_in({{{z}}}, {∅}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩)⟩)⟩))))) in asT (z ∈ A)) (λ(c1:({{{z}}} = ∅)). false_elim((z ∈ A), pst_empty_no_elements({{z}}, transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, ∅, c1, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩))))))) (λ(c2:({{{z}}} = {∅})). false_elim((z ∈ A), pst_empty_no_elements({z}, transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, ∅, (thm_singleton_elem_eq(∅, {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {∅}, c2, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩)))), thm_singleton_self_in({z}, (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩))))))))) (λ(t:(set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅})))))). ((snd(t) (z ∈ A)) (λ(a:Class). (λ(ha:((a ∈ A) × (TaggedElement(z, {∅}) = TaggedElement(a, {∅})))). (((let asT:Π(C1:Prop), ((({{{z}}} = {{{a}}}) → C1) → ((({{{z}}} = {∅}) → C1) → C1)) = snd((fst((def_upair({{{a}}}, {∅}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), TaggedElement(z, {∅}), TaggedElement(a, {∅}), snd(ha), (thm_upair_left_in({{{z}}}, {∅}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩)⟩)⟩))))) in asT (z ∈ A)) (λ(c1:({{{z}}} = {{{a}}})). transport(Class, (λ(w:Class). (w ∈ A)), a, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) a) (thm_singleton_elem_eq(a, z) transport(Class, (λ(w:Class). (z ∈ w)), {z}, {a}, (thm_singleton_elem_eq({a}, {z}) transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, {{a}}, (thm_singleton_elem_eq({{a}}, {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {{{a}}}, c1, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩)))), thm_singleton_self_in({z}, (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)))), thm_singleton_self_in(z, fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT))))), fst(ha)))) (λ(c2:({{{z}}} = {∅})). false_elim((z ∈ A), pst_empty_no_elements({z}, transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, ∅, (thm_singleton_elem_eq(∅, {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {∅}, c2, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩)))), thm_singleton_self_in({z}, (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)))))))))))))) (λ(component:((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}}))))))). (((let asT:Π(C1:Prop), (((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) → C1) → (((set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}}))))) → C1) → C1)) = component in asT (z ∈ A)) (λ(h:(set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}}))). (((let asT:Π(C1:Prop), ((({∅} = ∅) → C1) → ((({∅} = {∅, {∅}}) → C1) → C1)) = snd((fst((def_upair(∅, {∅, {∅}}) {∅})) transport(Class, (λ(w:Class). ({∅} ∈ w)), TaggedElement(z, {∅}), {∅, {∅, {∅}}}, snd(h), (thm_upair_right_in({{{z}}}, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩))))) in asT (z ∈ A)) (λ(e:({∅} = ∅)). false_elim((z ∈ A), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, e, thm_singleton_self_in(∅, pst_empty_set)))))) (λ(e:({∅} = {∅, {∅}})). false_elim((z ∈ A), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, (thm_singleton_elem_eq(∅, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) e), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))))))) (λ(t:(set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}})))))). ((snd(t) (z ∈ A)) (λ(a:Class). (λ(ha:((a ∈ B) × (TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}})))). (((let asT:Π(C1:Prop), ((({∅} = {{{a}}}) → C1) → ((({∅} = {∅, {∅}}) → C1) → C1)) = snd((fst((def_upair({{{a}}}, {∅, {∅}}) {∅})) transport(Class, (λ(w:Class). ({∅} ∈ w)), TaggedElement(z, {∅}), TaggedElement(a, {∅, {∅}}), snd(ha), (thm_upair_right_in({{{z}}}, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩))))) in asT (z ∈ A)) (λ(c1:({∅} = {{{a}}})). false_elim((z ∈ A), pst_empty_no_elements({a}, transport(Class, (λ(w:Class). ({a} ∈ w)), {{a}}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {{a}}) (thm_singleton_elem_eq({{a}}, ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, {{{a}}}, c1, thm_singleton_self_in(∅, pst_empty_set)))), thm_singleton_self_in({a}, (axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, B) fst(ha)), (thm_member_is_set(a, B) fst(ha))⟩)⟩))))))) (λ(e:({∅} = {∅, {∅}})). false_elim((z ∈ A), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, (thm_singleton_elem_eq(∅, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) e), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))))))))))))), (λ(hzA:(z ∈ A)). ⟨(thm_member_is_set(z, A) hzA), (λ(C:Prop). (λ(l:(((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅})))))) → C)). (λ(r:(((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅})) × (∃(a∈B)((TaggedElement(z, {∅}) = TaggedElement(a, {∅, {∅}})))))) → C)). (l (λ(C1:Prop). (λ(l:((set({∅, {∅}}) × (TaggedElement(z, {∅}) = {∅, {∅}})) → C1)). (λ(r:((set(TaggedElement(z, {∅})) × (∃(a∈A)((TaggedElement(z, {∅}) = TaggedElement(a, {∅}))))) → C1)). (r ⟨(axm_pair_set({{{z}}}, {∅}) ⟨(axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨(thm_member_is_set(z, A) hzA), (thm_member_is_set(z, A) hzA)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨(thm_member_is_set(z, A) hzA), (thm_member_is_set(z, A) hzA)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨(thm_member_is_set(z, A) hzA), (thm_member_is_set(z, A) hzA)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨(thm_member_is_set(z, A) hzA), (thm_member_is_set(z, A) hzA)⟩)⟩)⟩)⟩)⟩)⟩), (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩), (λ(C1:Prop). (λ(k:Π(a:Class), (((a ∈ A) × (TaggedElement(z, {∅}) = TaggedElement(a, {∅}))) → C1)). ((k z) ⟨hzA, refl(TaggedElement(z, {∅}))⟩)))⟩))))))))⟩)⟩))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-222 `thm_dunaev_pr2_derived` (Derived)

- **Identifier:** `thm_dunaev_pr2_derived` (`NBG-222`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (pr2(DOPair(A, B)) = B)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (pr2(DOPair(A, B)) = B)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(pr({∅, {∅}})(DOPair(A, B)), B) (λ(z:Class). ⟨(λ(hP:(z ∈ pr({∅, {∅}})(DOPair(A, B)))). (((let asT:Π(C1:Prop), ((((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))) → C1) → ((((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))) → C1) → C1)) = (((let asT:Π(C:Prop), ((((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))) → C) → ((((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))) → C) → C)) = let asT:(((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a1∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a1, {∅})))))) ∨ ((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))))) = snd(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT) in asT in asT (((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))) ∨ ((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))))) (λ(x:((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅}))))))). (λ(C:Prop). (λ(l:(((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))) → C)). (λ(r:(((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))) → C)). (r x)))))) (λ(y:((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))))). (λ(C:Prop). (λ(l:(((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))) → C)). (λ(r:(((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))) → C)). (l y)))))) in asT (z ∈ B)) (λ(component:((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))))). (((let asT:Π(C1:Prop), (((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) → C1) → (((set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))) → C1) → C1)) = component in asT (z ∈ B)) (λ(h:(set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}}))). (((let asT:Π(C1:Prop), ((({{{z}}} = ∅) → C1) → ((({{{z}}} = {∅, {∅}}) → C1) → C1)) = snd((fst((def_upair(∅, {∅, {∅}}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), TaggedElement(z, {∅, {∅}}), {∅, {∅, {∅}}}, snd(h), (thm_upair_left_in({{{z}}}, {∅, {∅}}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩)⟩)⟩))))) in asT (z ∈ B)) (λ(c1:({{{z}}} = ∅)). false_elim((z ∈ B), pst_empty_no_elements({{z}}, transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, ∅, c1, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩))))))) (λ(c2:({{{z}}} = {∅, {∅}})). false_elim((z ∈ B), pst_empty_no_elements(z, transport(Class, (λ(w:Class). (z ∈ w)), {z}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {z}) (thm_singleton_elem_eq({z}, ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, {{z}}, (thm_singleton_elem_eq({{z}}, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {{{z}}}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {{{z}}}) {∅, {∅}}) c2), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))), thm_singleton_self_in(z, fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT))))))))) (λ(t:(set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))). ((snd(t) (z ∈ B)) (λ(a:Class). (λ(ha:((a ∈ B) × (TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))). (((let asT:Π(C1:Prop), ((({{{z}}} = {{{a}}}) → C1) → ((({{{z}}} = {∅, {∅}}) → C1) → C1)) = snd((fst((def_upair({{{a}}}, {∅, {∅}}) {{{z}}})) transport(Class, (λ(w:Class). ({{{z}}} ∈ w)), TaggedElement(z, {∅, {∅}}), TaggedElement(a, {∅, {∅}}), snd(ha), (thm_upair_left_in({{{z}}}, {∅, {∅}}) (axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩)⟩)⟩))))) in asT (z ∈ B)) (λ(c1:({{{z}}} = {{{a}}})). transport(Class, (λ(w:Class). (w ∈ B)), a, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) a) (thm_singleton_elem_eq(a, z) transport(Class, (λ(w:Class). (z ∈ w)), {z}, {a}, (thm_singleton_elem_eq({a}, {z}) transport(Class, (λ(w:Class). ({z} ∈ w)), {{z}}, {{a}}, (thm_singleton_elem_eq({{a}}, {{z}}) transport(Class, (λ(w:Class). ({{z}} ∈ w)), {{{z}}}, {{{a}}}, c1, thm_singleton_self_in({{z}}, (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)⟩)⟩)))), thm_singleton_self_in({z}, (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT), fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)⟩)⟩)))), thm_singleton_self_in(z, fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT))))), fst(ha)))) (λ(c2:({{{z}}} = {∅, {∅}})). false_elim((z ∈ B), pst_empty_no_elements(z, transport(Class, (λ(w:Class). (z ∈ w)), {z}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {z}) (thm_singleton_elem_eq({z}, ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, {{z}}, (thm_singleton_elem_eq({{z}}, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {{{z}}}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {{{z}}}) {∅, {∅}}) c2), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))), thm_singleton_self_in(z, fst(let asT:(set(z) × (TaggedElement(z, {∅, {∅}}) ∈ DOPair(A, B))) = hP in asT)))))))))))))) (λ(component:((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅}))))))). (((let asT:Π(C1:Prop), (((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) → C1) → (((set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅}))))) → C1) → C1)) = component in asT (z ∈ B)) (λ(h:(set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}}))). (((let asT:Π(C1:Prop), ((({∅, {∅}} = ∅) → C1) → ((({∅, {∅}} = {∅}) → C1) → C1)) = snd((fst((def_upair(∅, {∅}) {∅, {∅}})) transport(Class, (λ(w:Class). ({∅, {∅}} ∈ w)), TaggedElement(z, {∅, {∅}}), {∅, {∅}}, snd(h), (thm_upair_right_in({{{z}}}, {∅, {∅}}) (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩))))) in asT (z ∈ B)) (λ(e:({∅, {∅}} = ∅)). false_elim((z ∈ B), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅, {∅}}, ∅, e, (thm_upair_left_in(∅, {∅}) pst_empty_set)))))) (λ(e:({∅, {∅}} = {∅})). false_elim((z ∈ B), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, (thm_singleton_elem_eq(∅, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅, {∅}}) {∅}) e)), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))))))) (λ(t:(set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))). ((snd(t) (z ∈ B)) (λ(a:Class). (λ(ha:((a ∈ A) × (TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))). (((let asT:Π(C1:Prop), ((({∅, {∅}} = {{{a}}}) → C1) → ((({∅, {∅}} = {∅}) → C1) → C1)) = snd((fst((def_upair({{{a}}}, {∅}) {∅, {∅}})) transport(Class, (λ(w:Class). ({∅, {∅}} ∈ w)), TaggedElement(z, {∅, {∅}}), TaggedElement(a, {∅}), snd(ha), (thm_upair_right_in({{{z}}}, {∅, {∅}}) (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩))))) in asT (z ∈ B)) (λ(c1:({∅, {∅}} = {{{a}}})). false_elim((z ∈ B), pst_empty_no_elements({a}, transport(Class, (λ(w:Class). ({a} ∈ w)), {{a}}, ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) {{a}}) (thm_singleton_elem_eq({{a}}, ∅) transport(Class, (λ(w:Class). (∅ ∈ w)), {∅, {∅}}, {{{a}}}, c1, (thm_upair_left_in(∅, {∅}) pst_empty_set)))), thm_singleton_self_in({a}, (axm_heredity({a}, {a, a}) ⟨thm_singleton_subset_upair_left(a, a), (axm_pair_set(a, a) ⟨(thm_member_is_set(a, A) fst(ha)), (thm_member_is_set(a, A) fst(ha))⟩)⟩))))))) (λ(e:({∅, {∅}} = {∅})). false_elim((z ∈ B), pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), {∅}, ∅, (thm_singleton_elem_eq(∅, {∅}) transport(Class, (λ(w:Class). ({∅} ∈ w)), {∅, {∅}}, {∅}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅}) {∅, {∅}}) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {∅, {∅}}) {∅}) e)), (thm_upair_right_in(∅, {∅}) (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)))), thm_singleton_self_in(∅, pst_empty_set)))))))))))))), (λ(hzA:(z ∈ B)). ⟨(thm_member_is_set(z, B) hzA), (λ(C:Prop). (λ(l:(((set({∅, {∅}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈A)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅})))))) → C)). (λ(r:(((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) ∨ (set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}})))))) → C)). (r (λ(C1:Prop). (λ(l:((set({∅, {∅, {∅}}}) × (TaggedElement(z, {∅, {∅}}) = {∅, {∅, {∅}}})) → C1)). (λ(r:((set(TaggedElement(z, {∅, {∅}})) × (∃(a∈B)((TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))))) → C1)). (r ⟨(axm_pair_set({{{z}}}, {∅, {∅}}) ⟨(axm_heredity({{{z}}}, {{{z}}, {{z}}}) ⟨thm_singleton_subset_upair_left({{z}}, {{z}}), (axm_pair_set({{z}}, {{z}}) ⟨(axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨(thm_member_is_set(z, B) hzA), (thm_member_is_set(z, B) hzA)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨(thm_member_is_set(z, B) hzA), (thm_member_is_set(z, B) hzA)⟩)⟩)⟩)⟩), (axm_heredity({{z}}, {{z}, {z}}) ⟨thm_singleton_subset_upair_left({z}, {z}), (axm_pair_set({z}, {z}) ⟨(axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨(thm_member_is_set(z, B) hzA), (thm_member_is_set(z, B) hzA)⟩)⟩), (axm_heredity({z}, {z, z}) ⟨thm_singleton_subset_upair_left(z, z), (axm_pair_set(z, z) ⟨(thm_member_is_set(z, B) hzA), (thm_member_is_set(z, B) hzA)⟩)⟩)⟩)⟩)⟩)⟩), (axm_pair_set(∅, {∅}) ⟨pst_empty_set, (axm_heredity({∅}, {∅, ∅}) ⟨thm_singleton_subset_upair_left(∅, ∅), (axm_pair_set(∅, ∅) ⟨pst_empty_set, pst_empty_set⟩)⟩)⟩)⟩), (λ(C1:Prop). (λ(k:Π(a:Class), (((a ∈ B) × (TaggedElement(z, {∅, {∅}}) = TaggedElement(a, {∅, {∅}}))) → C1)). ((k z) ⟨hzA, refl(TaggedElement(z, {∅, {∅}}))⟩)))⟩))))))))⟩)⟩))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-223 `thm_unit_eta` (Derived)

- **Identifier:** `thm_unit_eta` (`NBG-223`, kind: `Derived`)
- **Statement (Unicode):** `Π(u:Unit), (Tt = u)`
- **Statement (ASCII):** `Pi(u:Unit), (Tt = u)`
- **Proof Term:** `(λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u))`
- **Axioms Used:** `pst_proof_irrelevance`
- **Definitions Used:** `(none)`

### NBG-224 `thm_natw_zero_not_succ` (Derived)

- **Identifier:** `thm_natw_zero_not_succ` (`NBG-224`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:NatW), Π(h:(SuccW(n) = ZeroW)), 𝟘`
- **Statement (ASCII):** `Pi(n:NatW), Pi(h:(SuccW(n) = ZeroW)), Void`
- **Proof Term:** `(λ(n:NatW). (λ(h:(SuccW(n) = ZeroW)). (transport(NatW, (λ(w_q:NatW). (IsZeroW(w_q) → IsZeroW(SuccW(n)))), SuccW(n), ZeroW, h, (λ(w_z:IsZeroW(SuccW(n))). w_z)) (λ(w_P:Prop). (λ(w_h:w_P). w_h)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-225 `thm_natw_succ_inj` (Derived)

- **Identifier:** `thm_natw_succ_inj` (`NBG-225`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:NatW), Π(m:NatW), Π(h:(SuccW(n) = SuccW(m))), (n = m)`
- **Statement (ASCII):** `Pi(n:NatW), Pi(m:NatW), Pi(h:(SuccW(n) = SuccW(m))), (n = m)`
- **Proof Term:** `(λ(n:NatW). (λ(m:NatW). (λ(h:(SuccW(n) = SuccW(m))). transport(NatW, (λ(w_q:NatW). (n = PredW(w_q))), SuccW(n), SuccW(m), h, refl(n)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-226 `thm_natw_induction` (Derived)

- **Identifier:** `thm_natw_induction` (`NBG-226`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(NatW → Prop)), Π(pz:(P ZeroW)), Π(ps:Π(n:NatW), ((P n) → (P SuccW(n)))), Π(n:NatW), (P n)`
- **Statement (ASCII):** `Pi(P:(NatW -> Prop)), Pi(pz:(P ZeroW)), Pi(ps:Pi(n:NatW), ((P n) -> (P SuccW(n)))), Pi(n:NatW), (P n)`
- **Proof Term:** `(λ(P:(NatW → Prop)). (λ(pz:(P ZeroW)). (λ(ps:Π(n:NatW), ((P n) → (P SuccW(n)))). (λ(n:NatW). wrec(Bool, NatArity, P, (λ(x:Bool). (λ(s:Π(w_y:NatArity(x)), NatW). (λ(k:Π(w_y:NatArity(x)), (P (s w_y))). ((sum_rec(Unit, Unit, (λ(w_x2:Bool). Π(s:Π(w_y:NatArity(w_x2)), NatW), Π(k:Π(w_y:NatArity(w_x2)), (P (s w_y))), (P sup(Bool, NatArity, w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:NatArity(inl(Unit, Unit, u))), NatW). (λ(k:Π(w_y:NatArity(inl(Unit, Unit, u))), (P (s w_y))). transport(NatW, P, ZeroW, sup(Bool, NatArity, inl(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (ZeroW = sup(Bool, NatArity, inl(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) u), transport((Empty → NatW), (λ(w_f:(Empty → NatW)). (ZeroW = sup(Bool, NatArity, inl(Unit, Unit, Tt), w_f))), (λ(w_e:Empty). EmptyElim(NatW, w_e)), s, (((pst_funext(Empty, (λ(w_fx:Empty). NatW)) (λ(w_e:Empty). EmptyElim(NatW, w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(NatW, w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(NatW, w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(ZeroW))), pz)))), (λ(u:Unit). (λ(s:Π(w_y:NatArity(inr(Unit, Unit, u))), NatW). (λ(k:Π(w_y:NatArity(inr(Unit, Unit, u))), (P (s w_y))). transport(NatW, P, SuccW((s Tt)), sup(Bool, NatArity, inr(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (SuccW((s Tt)) = sup(Bool, NatArity, inr(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) u), transport((Unit → NatW), (λ(w_f:(Unit → NatW)). (SuccW((s Tt)) = sup(Bool, NatArity, inr(Unit, Unit, Tt), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext(Unit, (λ(w_fx:Unit). NatW)) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) w_y), refl((s Tt))))), refl(SuccW((s Tt))))), ((ps (s Tt)) (k Tt)))))), x) s) k)))), n)))))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext`
- **Definitions Used:** `(none)`

### NBG-227 `thm_listw_cons_not_nil` (Derived)

- **Identifier:** `thm_listw_cons_not_nil` (`NBG-227`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(l:ListW(A)), Π(h:((ConsW(A, a) l) = NilW(A))), 𝟘`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(l:ListW(A)), Pi(h:((ConsW(A, a) l) = NilW(A))), Void`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(l:ListW(A)). (λ(h:((ConsW(A, a) l) = NilW(A))). (transport(ListW(A), (λ(w_q:ListW(A)). (IsNilW(A, w_q) → IsNilW(A, (ConsW(A, a) l)))), (ConsW(A, a) l), NilW(A), h, (λ(w_z:IsNilW(A, (ConsW(A, a) l))). w_z)) (λ(w_P:Prop). (λ(w_h:w_P). w_h)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-228 `thm_listw_cons_inj_head` (Derived)

- **Identifier:** `thm_listw_cons_inj_head` (`NBG-228`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(l:ListW(A)), Π(b:A), Π(k:ListW(A)), Π(h:((ConsW(A, a) l) = (ConsW(A, b) k))), (a = b)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(l:ListW(A)), Pi(b:A), Pi(k:ListW(A)), Pi(h:((ConsW(A, a) l) = (ConsW(A, b) k))), (a = b)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(l:ListW(A)). (λ(b:A). (λ(k:ListW(A)). (λ(h:((ConsW(A, a) l) = (ConsW(A, b) k))). transport(ListW(A), (λ(w_q:ListW(A)). (a = (HeadOrW(A, a) w_q))), (ConsW(A, a) l), (ConsW(A, b) k), h, refl(a))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-229 `thm_listw_cons_inj_tail` (Derived)

- **Identifier:** `thm_listw_cons_inj_tail` (`NBG-229`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(l:ListW(A)), Π(b:A), Π(k:ListW(A)), Π(h:((ConsW(A, a) l) = (ConsW(A, b) k))), (l = k)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(l:ListW(A)), Pi(b:A), Pi(k:ListW(A)), Pi(h:((ConsW(A, a) l) = (ConsW(A, b) k))), (l = k)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(l:ListW(A)). (λ(b:A). (λ(k:ListW(A)). (λ(h:((ConsW(A, a) l) = (ConsW(A, b) k))). transport(ListW(A), (λ(w_q:ListW(A)). (l = TailW(A, w_q))), (ConsW(A, a) l), (ConsW(A, b) k), h, refl(l))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-230 `thm_listw_induction` (Derived)

- **Identifier:** `thm_listw_induction` (`NBG-230`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(P:(ListW(A) → Prop)), Π(pn:(P NilW(A))), Π(pc:Π(h:A), Π(t:ListW(A)), ((P t) → (P (ConsW(A, h) t)))), Π(l:ListW(A)), (P l)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(P:(ListW(A) -> Prop)), Pi(pn:(P NilW(A))), Pi(pc:Pi(h:A), Pi(t:ListW(A)), ((P t) -> (P (ConsW(A, h) t)))), Pi(l:ListW(A)), (P l)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(P:(ListW(A) → Prop)). (λ(pn:(P NilW(A))). (λ(pc:Π(h:A), Π(t:ListW(A)), ((P t) → (P (ConsW(A, h) t)))). (λ(l:ListW(A)). wrec(Sum(Unit, A), ListArity(A), P, (λ(x:Sum(Unit, A)). (λ(s:Π(w_y:ListArity(A, x)), ListW(A)). (λ(k:Π(w_y:ListArity(A, x)), (P (s w_y))). ((sum_rec(Unit, A, (λ(w_x2:Sum(Unit, A)). Π(s:Π(w_y:ListArity(A, w_x2)), ListW(A)), Π(k:Π(w_y:ListArity(A, w_x2)), (P (s w_y))), (P sup(Sum(Unit, A), ListArity(A), w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:ListArity(A, inl(Unit, A, u))), ListW(A)). (λ(k:Π(w_y:ListArity(A, inl(Unit, A, u))), (P (s w_y))). transport(ListW(A), P, NilW(A), sup(Sum(Unit, A), ListArity(A), inl(Unit, A, u), s), transport(Unit, (λ(w_u3:Unit). (NilW(A) = sup(Sum(Unit, A), ListArity(A), inl(Unit, A, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) u), transport((Empty → ListW(A)), (λ(w_f:(Empty → ListW(A))). (NilW(A) = sup(Sum(Unit, A), ListArity(A), inl(Unit, A, Tt), w_f))), (λ(w_e:Empty). EmptyElim(ListW(A), w_e)), s, (((pst_funext(Empty, (λ(w_fx:Empty). ListW(A))) (λ(w_e:Empty). EmptyElim(ListW(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(ListW(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(ListW(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(NilW(A)))), pn)))), (λ(h:A). (λ(s:Π(w_y:ListArity(A, inr(Unit, A, h))), ListW(A)). (λ(k:Π(w_y:ListArity(A, inr(Unit, A, h))), (P (s w_y))). transport(ListW(A), P, (ConsW(A, h) (s Tt)), sup(Sum(Unit, A), ListArity(A), inr(Unit, A, h), s), transport((Unit → ListW(A)), (λ(w_f:(Unit → ListW(A))). ((ConsW(A, h) (s Tt)) = sup(Sum(Unit, A), ListArity(A), inr(Unit, A, h), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext(Unit, (λ(w_fx:Unit). ListW(A))) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) w_y), refl((s Tt))))), refl((ConsW(A, h) (s Tt)))), (((pc h) (s Tt)) (k Tt)))))), x) s) k)))), l))))))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext`
- **Definitions Used:** `(none)`

### NBG-231 `thm_treew_leaf_not_branch` (Derived)

- **Identifier:** `thm_treew_leaf_not_branch` (`NBG-231`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(l:TreeW(A)), Π(r:TreeW(A)), Π(h:((BranchW(A, l) r) = LeafW(A, a))), 𝟘`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(l:TreeW(A)), Pi(r:TreeW(A)), Pi(h:((BranchW(A, l) r) = LeafW(A, a))), Void`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(l:TreeW(A)). (λ(r:TreeW(A)). (λ(h:((BranchW(A, l) r) = LeafW(A, a))). (transport(TreeW(A), (λ(w_q:TreeW(A)). (IsLeafW(A, w_q) → IsLeafW(A, (BranchW(A, l) r)))), (BranchW(A, l) r), LeafW(A, a), h, (λ(w_z:IsLeafW(A, (BranchW(A, l) r))). w_z)) (λ(w_P:Prop). (λ(w_h:w_P). w_h))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-232 `thm_treew_leaf_inj` (Derived)

- **Identifier:** `thm_treew_leaf_inj` (`NBG-232`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(a:A), Π(b:A), Π(h:(LeafW(A, a) = LeafW(A, b))), (a = b)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(a:A), Pi(b:A), Pi(h:(LeafW(A, a) = LeafW(A, b))), (a = b)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(a:A). (λ(b:A). (λ(h:(LeafW(A, a) = LeafW(A, b))). transport(TreeW(A), (λ(w_q:TreeW(A)). (a = (LabelOrW(A, a) w_q))), LeafW(A, a), LeafW(A, b), h, refl(a))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-233 `thm_treew_branch_inj_left` (Derived)

- **Identifier:** `thm_treew_branch_inj_left` (`NBG-233`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(l:TreeW(A)), Π(r:TreeW(A)), Π(l2:TreeW(A)), Π(r2:TreeW(A)), Π(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))), (l = l2)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(l:TreeW(A)), Pi(r:TreeW(A)), Pi(l2:TreeW(A)), Pi(r2:TreeW(A)), Pi(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))), (l = l2)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(l:TreeW(A)). (λ(r:TreeW(A)). (λ(l2:TreeW(A)). (λ(r2:TreeW(A)). (λ(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))). transport(TreeW(A), (λ(w_q:TreeW(A)). (l = LeftW(A, w_q))), (BranchW(A, l) r), (BranchW(A, l2) r2), h, refl(l))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-234 `thm_treew_branch_inj_right` (Derived)

- **Identifier:** `thm_treew_branch_inj_right` (`NBG-234`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(l:TreeW(A)), Π(r:TreeW(A)), Π(l2:TreeW(A)), Π(r2:TreeW(A)), Π(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))), (r = r2)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(l:TreeW(A)), Pi(r:TreeW(A)), Pi(l2:TreeW(A)), Pi(r2:TreeW(A)), Pi(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))), (r = r2)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(l:TreeW(A)). (λ(r:TreeW(A)). (λ(l2:TreeW(A)). (λ(r2:TreeW(A)). (λ(h:((BranchW(A, l) r) = (BranchW(A, l2) r2))). transport(TreeW(A), (λ(w_q:TreeW(A)). (r = RightW(A, w_q))), (BranchW(A, l) r), (BranchW(A, l2) r2), h, refl(r))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-235 `thm_treew_induction` (Derived)

- **Identifier:** `thm_treew_induction` (`NBG-235`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(P:(TreeW(A) → Prop)), Π(pl:Π(a:A), (P LeafW(A, a))), Π(pb:Π(l:TreeW(A)), Π(r:TreeW(A)), ((P l) → ((P r) → (P (BranchW(A, l) r))))), Π(t:TreeW(A)), (P t)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(P:(TreeW(A) -> Prop)), Pi(pl:Pi(a:A), (P LeafW(A, a))), Pi(pb:Pi(l:TreeW(A)), Pi(r:TreeW(A)), ((P l) -> ((P r) -> (P (BranchW(A, l) r))))), Pi(t:TreeW(A)), (P t)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(P:(TreeW(A) → Prop)). (λ(pl:Π(a:A), (P LeafW(A, a))). (λ(pb:Π(l:TreeW(A)), Π(r:TreeW(A)), ((P l) → ((P r) → (P (BranchW(A, l) r))))). (λ(t:TreeW(A)). wrec(Sum(A, Unit), TreeArity(A), P, (λ(x:Sum(A, Unit)). (λ(s:Π(w_y:TreeArity(A, x)), TreeW(A)). (λ(k:Π(w_y:TreeArity(A, x)), (P (s w_y))). ((sum_rec(A, Unit, (λ(w_x2:Sum(A, Unit)). Π(s:Π(w_y:TreeArity(A, w_x2)), TreeW(A)), Π(k:Π(w_y:TreeArity(A, w_x2)), (P (s w_y))), (P sup(Sum(A, Unit), TreeArity(A), w_x2, s))), (λ(a:A). (λ(s:Π(w_y:TreeArity(A, inl(A, Unit, a))), TreeW(A)). (λ(k:Π(w_y:TreeArity(A, inl(A, Unit, a))), (P (s w_y))). transport(TreeW(A), P, LeafW(A, a), sup(Sum(A, Unit), TreeArity(A), inl(A, Unit, a), s), transport((Empty → TreeW(A)), (λ(w_f:(Empty → TreeW(A))). (LeafW(A, a) = sup(Sum(A, Unit), TreeArity(A), inl(A, Unit, a), w_f))), (λ(w_e:Empty). EmptyElim(TreeW(A), w_e)), s, (((pst_funext(Empty, (λ(w_fx:Empty). TreeW(A))) (λ(w_e:Empty). EmptyElim(TreeW(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(TreeW(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(TreeW(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(LeafW(A, a))), (pl a))))), (λ(u:Unit). (λ(s:Π(w_y:TreeArity(A, inr(A, Unit, u))), TreeW(A)). (λ(k:Π(w_y:TreeArity(A, inr(A, Unit, u))), (P (s w_y))). transport(TreeW(A), P, (BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))), sup(Sum(A, Unit), TreeArity(A), inr(A, Unit, u), s), transport(Unit, (λ(w_u3:Unit). ((BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArity(A), inr(A, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) u), transport((Bool → TreeW(A)), (λ(w_f:(Bool → TreeW(A))). ((BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArity(A), inr(A, Unit, Tt), w_f))), (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeW(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)), s, (((pst_funext(Bool, (λ(w_fx:Bool). TreeW(A))) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeW(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b))) s) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b3:Bool). (((λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeW(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)) w_b3) = (s w_b3))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inl(Unit, Unit, Tt)) = (s inl(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) w_v), refl((s inl(Unit, Unit, Tt))))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inr(Unit, Unit, Tt)) = (s inr(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) w_v), refl((s inr(Unit, Unit, Tt))))), w_b))), refl((BranchW(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt)))))), ((((pb (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) (k inl(Unit, Unit, Tt))) (k inr(Unit, Unit, Tt))))))), x) s) k)))), t))))))`
- **Axioms Used:** `pst_funext, pst_proof_irrelevance`
- **Definitions Used:** `(none)`

### NBG-236 `thm_nat_to_natw_round_trip` (Derived)

- **Identifier:** `thm_nat_to_natw_round_trip` (`NBG-236`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Nat), (NatFromW(NatToW(n)) = n)`
- **Statement (ASCII):** `Pi(n:Nat), (NatFromW(NatToW(n)) = n)`
- **Proof Term:** `(λ(n:Nat). nat_rec((λ(w_m:Nat). (NatFromW(NatToW(w_m)) = w_m)), refl(0), (λ(w_k:Nat). (λ(w_ih:(NatFromW(NatToW(w_k)) = w_k)). transport(Nat, (λ(w_q:Nat). (succ(NatFromW(NatToW(w_k))) = succ(w_q))), NatFromW(NatToW(w_k)), w_k, w_ih, refl(succ(NatFromW(NatToW(w_k))))))), n))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-237 `thm_natw_to_nat_round_trip` (Derived)

- **Identifier:** `thm_natw_to_nat_round_trip` (`NBG-237`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:NatW), (NatToW(NatFromW(n)) = n)`
- **Statement (ASCII):** `Pi(n:NatW), (NatToW(NatFromW(n)) = n)`
- **Proof Term:** `(λ(n:NatW). ((thm_natw_induction((λ(w_m:NatW). (NatToW(NatFromW(w_m)) = w_m)), refl(ZeroW)) (λ(w_k:NatW). (λ(w_ih:(NatToW(NatFromW(w_k)) = w_k)). transport(NatW, (λ(w_q:NatW). (SuccW(NatToW(NatFromW(w_k))) = SuccW(w_q))), NatToW(NatFromW(w_k)), w_k, w_ih, refl(SuccW(NatToW(NatFromW(w_k)))))))) n))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext`
- **Definitions Used:** `(none)`

### NBG-238 `thm_list_to_listw_round_trip` (Derived)

- **Identifier:** `thm_list_to_listw_round_trip` (`NBG-238`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(l:List(A)), (ListFromW(A, ListToW(A, l)) = l)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(l:List(A)), (ListFromW(A, ListToW(A, l)) = l)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(l:List(A)). list_rec(A, (λ(w_m:List(A)). (ListFromW(A, ListToW(A, w_m)) = w_m)), refl(nil(A)), (λ(w_h:A). (λ(w_t:List(A)). (λ(w_ih:(ListFromW(A, ListToW(A, w_t)) = w_t)). transport(List(A), (λ(w_q:List(A)). (cons(A, w_h, ListFromW(A, ListToW(A, w_t))) = cons(A, w_h, w_q))), ListFromW(A, ListToW(A, w_t)), w_t, w_ih, refl(cons(A, w_h, ListFromW(A, ListToW(A, w_t)))))))), l)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-239 `thm_listw_to_list_round_trip` (Derived)

- **Identifier:** `thm_listw_to_list_round_trip` (`NBG-239`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(l:ListW(A)), (ListToW(A, ListFromW(A, l)) = l)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(l:ListW(A)), (ListToW(A, ListFromW(A, l)) = l)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(l:ListW(A)). (((thm_listw_induction(A, (λ(w_m:ListW(A)). (ListToW(A, ListFromW(A, w_m)) = w_m))) refl(NilW(A))) (λ(w_h:A). (λ(w_t:ListW(A)). (λ(w_ih:(ListToW(A, ListFromW(A, w_t)) = w_t)). transport(ListW(A), (λ(w_q:ListW(A)). ((ConsW(A, w_h) ListToW(A, ListFromW(A, w_t))) = (ConsW(A, w_h) w_q))), ListToW(A, ListFromW(A, w_t)), w_t, w_ih, refl((ConsW(A, w_h) ListToW(A, ListFromW(A, w_t))))))))) l)))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext`
- **Definitions Used:** `(none)`

### NBG-240 `thm_tree_to_treew_round_trip` (Derived)

- **Identifier:** `thm_tree_to_treew_round_trip` (`NBG-240`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(t:Tree(A)), (TreeFromW(A, TreeToW(A, t)) = t)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(t:Tree(A)), (TreeFromW(A, TreeToW(A, t)) = t)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(t:Tree(A)). tree_rec(A, (λ(w_m:Tree(A)). (TreeFromW(A, TreeToW(A, w_m)) = w_m)), (λ(w_a:A). refl(leaf(A, w_a))), (λ(w_l:Tree(A)). (λ(w_r:Tree(A)). (λ(w_il:(TreeFromW(A, TreeToW(A, w_l)) = w_l)). (λ(w_ir:(TreeFromW(A, TreeToW(A, w_r)) = w_r)). transport(Tree(A), (λ(w_q:Tree(A)). (branch(A, TreeFromW(A, TreeToW(A, w_l)), TreeFromW(A, TreeToW(A, w_r))) = branch(A, w_l, w_q))), TreeFromW(A, TreeToW(A, w_r)), w_r, w_ir, transport(Tree(A), (λ(w_q:Tree(A)). (branch(A, TreeFromW(A, TreeToW(A, w_l)), TreeFromW(A, TreeToW(A, w_r))) = branch(A, w_q, TreeFromW(A, TreeToW(A, w_r))))), TreeFromW(A, TreeToW(A, w_l)), w_l, w_il, refl(branch(A, TreeFromW(A, TreeToW(A, w_l)), TreeFromW(A, TreeToW(A, w_r)))))))))), t)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-241 `thm_treew_to_tree_round_trip` (Derived)

- **Identifier:** `thm_treew_to_tree_round_trip` (`NBG-241`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(t:TreeW(A)), (TreeToW(A, TreeFromW(A, t)) = t)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(t:TreeW(A)), (TreeToW(A, TreeFromW(A, t)) = t)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(t:TreeW(A)). (((thm_treew_induction(A, (λ(w_m:TreeW(A)). (TreeToW(A, TreeFromW(A, w_m)) = w_m))) (λ(w_a:A). refl(LeafW(A, w_a)))) (λ(w_l:TreeW(A)). (λ(w_r:TreeW(A)). (λ(w_il:(TreeToW(A, TreeFromW(A, w_l)) = w_l)). (λ(w_ir:(TreeToW(A, TreeFromW(A, w_r)) = w_r)). transport(TreeW(A), (λ(w_q:TreeW(A)). ((BranchW(A, TreeToW(A, TreeFromW(A, w_l))) TreeToW(A, TreeFromW(A, w_r))) = (BranchW(A, w_l) w_q))), TreeToW(A, TreeFromW(A, w_r)), w_r, w_ir, transport(TreeW(A), (λ(w_q:TreeW(A)). ((BranchW(A, TreeToW(A, TreeFromW(A, w_l))) TreeToW(A, TreeFromW(A, w_r))) = (BranchW(A, w_q) TreeToW(A, TreeFromW(A, w_r))))), TreeToW(A, TreeFromW(A, w_l)), w_l, w_il, refl((BranchW(A, TreeToW(A, TreeFromW(A, w_l))) TreeToW(A, TreeFromW(A, w_r))))))))))) t)))`
- **Axioms Used:** `pst_funext, pst_proof_irrelevance`
- **Definitions Used:** `(none)`

### NBG-242 `thm_small_identity` (Derived)

- **Identifier:** `thm_small_identity` (`NBG-242`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:SmallType_0), (X → X)`
- **Statement (ASCII):** `Pi(X:SmallType_0), (X -> X)`
- **Proof Term:** `(λ(X:SmallType_0). (λ(x:X). x))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-243 `thm_small_identity_by_large` (Derived)

- **Identifier:** `thm_small_identity_by_large` (`NBG-243`, kind: `Derived`)
- **Statement (Unicode):** `Π(X:SmallType_0), (X → X)`
- **Statement (ASCII):** `Pi(X:SmallType_0), (X -> X)`
- **Proof Term:** `(λ(X:SmallType_0). ((λ(Y:LargeType_0). (λ(y:Y). y)) X))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-244 `thm_natws_induction` (Derived)

- **Identifier:** `thm_natws_induction` (`NBG-244`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(NatWS → Prop)), Π(pz:(P ZeroWS)), Π(ps:Π(n:NatWS), ((P n) → (P SuccWS(n)))), Π(n:NatWS), (P n)`
- **Statement (ASCII):** `Pi(P:(NatWS -> Prop)), Pi(pz:(P ZeroWS)), Pi(ps:Pi(n:NatWS), ((P n) -> (P SuccWS(n)))), Pi(n:NatWS), (P n)`
- **Proof Term:** `(λ(P:(NatWS → Prop)). (λ(pz:(P ZeroWS)). (λ(ps:Π(n:NatWS), ((P n) → (P SuccWS(n)))). (λ(n:NatWS). wrec(Bool, NatArityS, P, (λ(x:Bool). (λ(s:Π(w_y:NatArityS(x)), NatWS). (λ(k:Π(w_y:NatArityS(x)), (P (s w_y))). ((sum_rec(Unit, Unit, (λ(w_x2:Bool). Π(s:Π(w_y:NatArityS(w_x2)), NatWS), Π(k:Π(w_y:NatArityS(w_x2)), (P (s w_y))), (P sup(Bool, NatArityS, w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:NatArityS(inl(Unit, Unit, u))), NatWS). (λ(k:Π(w_y:NatArityS(inl(Unit, Unit, u))), (P (s w_y))). transport(NatWS, P, ZeroWS, sup(Bool, NatArityS, inl(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (ZeroWS = sup(Bool, NatArityS, inl(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) u), transport((Empty → NatWS), (λ(w_f:(Empty → NatWS)). (ZeroWS = sup(Bool, NatArityS, inl(Unit, Unit, Tt), w_f))), (λ(w_e:Empty). EmptyElim(NatWS, w_e)), s, (((pst_funext_small(Empty, (λ(w_fx:Empty). NatWS)) (λ(w_e:Empty). EmptyElim(NatWS, w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(NatWS, w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(NatWS, w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(ZeroWS))), pz)))), (λ(u:Unit). (λ(s:Π(w_y:NatArityS(inr(Unit, Unit, u))), NatWS). (λ(k:Π(w_y:NatArityS(inr(Unit, Unit, u))), (P (s w_y))). transport(NatWS, P, SuccWS((s Tt)), sup(Bool, NatArityS, inr(Unit, Unit, u), s), transport(Unit, (λ(w_u3:Unit). (SuccWS((s Tt)) = sup(Bool, NatArityS, inr(Unit, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) u), transport((Unit → NatWS), (λ(w_f:(Unit → NatWS)). (SuccWS((s Tt)) = sup(Bool, NatArityS, inr(Unit, Unit, Tt), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext_small(Unit, (λ(w_fx:Unit). NatWS)) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) w_y), refl((s Tt))))), refl(SuccWS((s Tt))))), ((ps (s Tt)) (k Tt)))))), x) s) k)))), n)))))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext_small`
- **Definitions Used:** `(none)`

### NBG-245 `thm_listws_induction` (Derived)

- **Identifier:** `thm_listws_induction` (`NBG-245`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(P:(ListWS(A) → Prop)), Π(pn:(P NilWS(A))), Π(pc:Π(h:A), Π(t:ListWS(A)), ((P t) → (P (ConsWS(A, h) t)))), Π(l:ListWS(A)), (P l)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(P:(ListWS(A) -> Prop)), Pi(pn:(P NilWS(A))), Pi(pc:Pi(h:A), Pi(t:ListWS(A)), ((P t) -> (P (ConsWS(A, h) t)))), Pi(l:ListWS(A)), (P l)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(P:(ListWS(A) → Prop)). (λ(pn:(P NilWS(A))). (λ(pc:Π(h:A), Π(t:ListWS(A)), ((P t) → (P (ConsWS(A, h) t)))). (λ(l:ListWS(A)). wrec(Sum(Unit, A), ListArityS(A), P, (λ(x:Sum(Unit, A)). (λ(s:Π(w_y:ListArityS(A, x)), ListWS(A)). (λ(k:Π(w_y:ListArityS(A, x)), (P (s w_y))). ((sum_rec(Unit, A, (λ(w_x2:Sum(Unit, A)). Π(s:Π(w_y:ListArityS(A, w_x2)), ListWS(A)), Π(k:Π(w_y:ListArityS(A, w_x2)), (P (s w_y))), (P sup(Sum(Unit, A), ListArityS(A), w_x2, s))), (λ(u:Unit). (λ(s:Π(w_y:ListArityS(A, inl(Unit, A, u))), ListWS(A)). (λ(k:Π(w_y:ListArityS(A, inl(Unit, A, u))), (P (s w_y))). transport(ListWS(A), P, NilWS(A), sup(Sum(Unit, A), ListArityS(A), inl(Unit, A, u), s), transport(Unit, (λ(w_u3:Unit). (NilWS(A) = sup(Sum(Unit, A), ListArityS(A), inl(Unit, A, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) u), transport((Empty → ListWS(A)), (λ(w_f:(Empty → ListWS(A))). (NilWS(A) = sup(Sum(Unit, A), ListArityS(A), inl(Unit, A, Tt), w_f))), (λ(w_e:Empty). EmptyElim(ListWS(A), w_e)), s, (((pst_funext_small(Empty, (λ(w_fx:Empty). ListWS(A))) (λ(w_e:Empty). EmptyElim(ListWS(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(ListWS(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(ListWS(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(NilWS(A)))), pn)))), (λ(h:A). (λ(s:Π(w_y:ListArityS(A, inr(Unit, A, h))), ListWS(A)). (λ(k:Π(w_y:ListArityS(A, inr(Unit, A, h))), (P (s w_y))). transport(ListWS(A), P, (ConsWS(A, h) (s Tt)), sup(Sum(Unit, A), ListArityS(A), inr(Unit, A, h), s), transport((Unit → ListWS(A)), (λ(w_f:(Unit → ListWS(A))). ((ConsWS(A, h) (s Tt)) = sup(Sum(Unit, A), ListArityS(A), inr(Unit, A, h), w_f))), (λ(w_y:Unit). (s Tt)), s, (((pst_funext_small(Unit, (λ(w_fx:Unit). ListWS(A))) (λ(w_y:Unit). (s Tt))) s) (λ(w_y:Unit). transport(Unit, (λ(w_y2:Unit). ((s Tt) = (s w_y2))), Tt, w_y, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) w_y), refl((s Tt))))), refl((ConsWS(A, h) (s Tt)))), (((pc h) (s Tt)) (k Tt)))))), x) s) k)))), l))))))`
- **Axioms Used:** `pst_proof_irrelevance, pst_funext_small`
- **Definitions Used:** `(none)`

### NBG-246 `thm_treews_induction` (Derived)

- **Identifier:** `thm_treews_induction` (`NBG-246`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:LargeType_0), Π(P:(TreeWS(A) → Prop)), Π(pl:Π(a:A), (P LeafWS(A, a))), Π(pb:Π(l:TreeWS(A)), Π(r:TreeWS(A)), ((P l) → ((P r) → (P (BranchWS(A, l) r))))), Π(t:TreeWS(A)), (P t)`
- **Statement (ASCII):** `Pi(A:LargeType_0), Pi(P:(TreeWS(A) -> Prop)), Pi(pl:Pi(a:A), (P LeafWS(A, a))), Pi(pb:Pi(l:TreeWS(A)), Pi(r:TreeWS(A)), ((P l) -> ((P r) -> (P (BranchWS(A, l) r))))), Pi(t:TreeWS(A)), (P t)`
- **Proof Term:** `(λ(A:LargeType_0). (λ(P:(TreeWS(A) → Prop)). (λ(pl:Π(a:A), (P LeafWS(A, a))). (λ(pb:Π(l:TreeWS(A)), Π(r:TreeWS(A)), ((P l) → ((P r) → (P (BranchWS(A, l) r))))). (λ(t:TreeWS(A)). wrec(Sum(A, Unit), TreeArityS(A), P, (λ(x:Sum(A, Unit)). (λ(s:Π(w_y:TreeArityS(A, x)), TreeWS(A)). (λ(k:Π(w_y:TreeArityS(A, x)), (P (s w_y))). ((sum_rec(A, Unit, (λ(w_x2:Sum(A, Unit)). Π(s:Π(w_y:TreeArityS(A, w_x2)), TreeWS(A)), Π(k:Π(w_y:TreeArityS(A, w_x2)), (P (s w_y))), (P sup(Sum(A, Unit), TreeArityS(A), w_x2, s))), (λ(a:A). (λ(s:Π(w_y:TreeArityS(A, inl(A, Unit, a))), TreeWS(A)). (λ(k:Π(w_y:TreeArityS(A, inl(A, Unit, a))), (P (s w_y))). transport(TreeWS(A), P, LeafWS(A, a), sup(Sum(A, Unit), TreeArityS(A), inl(A, Unit, a), s), transport((Empty → TreeWS(A)), (λ(w_f:(Empty → TreeWS(A))). (LeafWS(A, a) = sup(Sum(A, Unit), TreeArityS(A), inl(A, Unit, a), w_f))), (λ(w_e:Empty). EmptyElim(TreeWS(A), w_e)), s, (((pst_funext_small(Empty, (λ(w_fx:Empty). TreeWS(A))) (λ(w_e:Empty). EmptyElim(TreeWS(A), w_e))) s) (λ(w_e:Empty). wrec(Unit, (λ(w_u:Unit). Unit), (λ(w_e2:Empty). (((λ(w_e:Empty). EmptyElim(TreeWS(A), w_e)) w_e) = (s w_e))), (λ(w_ax:Unit). (λ(w_as:Π(w_ay:Unit), Empty). (λ(w_ak:Π(w_ay:Unit), (((λ(w_e:Empty). EmptyElim(TreeWS(A), w_e)) w_e) = (s w_e))). (w_ak Tt)))), w_e))), refl(LeafWS(A, a))), (pl a))))), (λ(u:Unit). (λ(s:Π(w_y:TreeArityS(A, inr(A, Unit, u))), TreeWS(A)). (λ(k:Π(w_y:TreeArityS(A, inr(A, Unit, u))), (P (s w_y))). transport(TreeWS(A), P, (BranchWS(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))), sup(Sum(A, Unit), TreeArityS(A), inr(A, Unit, u), s), transport(Unit, (λ(w_u3:Unit). ((BranchWS(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArityS(A), inr(A, Unit, w_u3), s))), Tt, u, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) u), transport((Bool → TreeWS(A)), (λ(w_f:(Bool → TreeWS(A))). ((BranchWS(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) = sup(Sum(A, Unit), TreeArityS(A), inr(A, Unit, Tt), w_f))), (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeWS(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)), s, (((pst_funext_small(Bool, (λ(w_fx:Bool). TreeWS(A))) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeWS(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b))) s) (λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b3:Bool). (((λ(w_b:Bool). sum_rec(Unit, Unit, (λ(w_b2:Bool). TreeWS(A)), (λ(w_u:Unit). (s inl(Unit, Unit, Tt))), (λ(w_u:Unit). (s inr(Unit, Unit, Tt))), w_b)) w_b3) = (s w_b3))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inl(Unit, Unit, Tt)) = (s inl(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) w_v), refl((s inl(Unit, Unit, Tt))))), (λ(w_v:Unit). transport(Unit, (λ(w_v2:Unit). ((s inr(Unit, Unit, Tt)) = (s inr(Unit, Unit, w_v2)))), Tt, w_v, ((λ(u:Unit). sum_rec(𝟙, 𝟘, (λ(w_u2:Unit). (Tt = w_u2)), (λ(w_p:𝟙). transport(𝟙, (λ(w_p2:𝟙). (Tt = inl(𝟙, 𝟘, w_p2))), (λ(w_P:Prop). (λ(w_h:w_P). w_h)), w_p, (pst_proof_irrelevance(𝟙, (λ(w_P:Prop). (λ(w_h:w_P). w_h))) w_p), refl(Tt))), (λ(w_q:𝟘). false_elim((Tt = inr(𝟙, 𝟘, w_q)), w_q)), u)) w_v), refl((s inr(Unit, Unit, Tt))))), w_b))), refl((BranchWS(A, (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt)))))), ((((pb (s inl(Unit, Unit, Tt))) (s inr(Unit, Unit, Tt))) (k inl(Unit, Unit, Tt))) (k inr(Unit, Unit, Tt))))))), x) s) k)))), t))))))`
- **Axioms Used:** `pst_funext_small, pst_proof_irrelevance`
- **Definitions Used:** `(none)`

### NBG-247 `thm_func_unique` (Derived)

- **Identifier:** `thm_func_unique` (`NBG-247`, kind: `Derived`)
- **Statement (Unicode):** `Π(f:Class), (function(f) → Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ f) × (DOPair(x, z) ∈ f)) → (y = z)))`
- **Statement (ASCII):** `Pi(f:Class), (function(f) -> Pi(x:Class), Pi(y:Class), Pi(z:Class), (((DOPair(x, y) in f) * (DOPair(x, z) in f)) -> (y = z)))`
- **Proof Term:** `(λ(f:Class). (λ(F:function(f)). let asT:Π(x:Class), Π(y:Class), Π(z:Class), (((DOPair(x, y) ∈ f) × (DOPair(x, z) ∈ f)) → (y = z)) = F in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-248 `thm_injective_unique` (Derived)

- **Identifier:** `thm_injective_unique` (`NBG-248`, kind: `Derived`)
- **Statement (Unicode):** `Π(f:Class), (Injective(f) → Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))))`
- **Statement (ASCII):** `Pi(f:Class), (Injective(f) -> Pi(y:Class), Pi(x:Class), Pi(u:Class), ((DOPair(x, y) in f) -> ((DOPair(u, y) in f) -> (x = u))))`
- **Proof Term:** `(λ(f:Class). (λ(J:Injective(f)). let asT:Π(y:Class), Π(x:Class), Π(u:Class), ((DOPair(x, y) ∈ f) → ((DOPair(u, y) ∈ f) → (x = u))) = J in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-249 `thm_preuniverse_trans` (Derived)

- **Identifier:** `thm_preuniverse_trans` (`NBG-249`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) → Tr(U))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) -> Tr(U))`
- **Proof Term:** `(λ(U:Class). (λ(p:class-preuniverse(U)). fst(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = p in asT)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-250 `thm_preuniverse_hereditary` (Derived)

- **Identifier:** `thm_preuniverse_hereditary` (`NBG-250`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) → Hereditary(U))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) -> Hereditary(U))`
- **Proof Term:** `(λ(U:Class). (λ(p:class-preuniverse(U)). fst(snd(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = p in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-251 `thm_preuniverse_powerful` (Derived)

- **Identifier:** `thm_preuniverse_powerful` (`NBG-251`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) → Powerful(U))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) -> Powerful(U))`
- **Proof Term:** `(λ(U:Class). (λ(p:class-preuniverse(U)). fst(snd(snd(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = p in asT)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-252 `thm_preuniverse_pairful` (Derived)

- **Identifier:** `thm_preuniverse_pairful` (`NBG-252`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) → Pairful(U))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) -> Pairful(U))`
- **Proof Term:** `(λ(U:Class). (λ(p:class-preuniverse(U)). fst(snd(snd(snd(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = p in asT))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-253 `thm_preuniverse_tight` (Derived)

- **Identifier:** `thm_preuniverse_tight` (`NBG-253`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) → Tight(U))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) -> Tight(U))`
- **Proof Term:** `(λ(U:Class). (λ(p:class-preuniverse(U)). snd(snd(snd(snd(let asT:(Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))) = p in asT))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-254 `def_class_function` (Definitional)

- **Identifier:** `def_class_function` (`NBG-254`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), (ClassFunction(F) ↔ (F : Dom(F) → V))`
- **Statement (ASCII):** `Pi(F:Class), (ClassFunction(F) <-> (F : Dom(F) -> V))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(h:ClassFunction(F)). h), (λ(h:ClassFunction(F)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-255 `def_identity_class_function` (Definitional)

- **Identifier:** `def_identity_class_function` (`NBG-255`, kind: `Definitional`)
- **Statement (Unicode):** `(IdentityClassFunction = Kappa((λ(p:Class). ∃(x∈V)((p = DOPair(x, x))))))`
- **Statement (ASCII):** `(IdentityClassFunction = Kappa((fun (p:Class). exists(x in V)((p = DOPair(x, x))))))`
- **Proof Term:** `refl(IdentityClassFunction)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-256 `def_indexed_union_closed` (Definitional)

- **Identifier:** `def_indexed_union_closed` (`NBG-256`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (IndexedUnionClosed(U) ↔ (Π(D:Class), Π(F:Class), (((D ∈ U) × (ClassFunction(F) × ((D ⊆ Dom(F)) × (Image(F, D) ⊆ U)))) → (⋃(Image(F, D)) ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), (IndexedUnionClosed(U) <-> (Pi(D:Class), Pi(F:Class), (((D in U) * (ClassFunction(F) * ((D c= Dom(F)) * (Image(F, D) c= U)))) -> (Union(Image(F, D)) in U))))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:IndexedUnionClosed(U)). h), (λ(h:IndexedUnionClosed(U)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-257 `def_family_equality_over` (Definitional)

- **Identifier:** `def_family_equality_over` (`NBG-257`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(G:Class), Π(A:Class), ((FamEqOver(F, G) A) ↔ (∀(x∈A)((ValOf(F, x) = ValOf(G, x)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(G:Class), Pi(A:Class), ((FamEqOver(F, G) A) <-> (forall(x in A)((ValOf(F, x) = ValOf(G, x)))))`
- **Proof Term:** `(λ(F:Class). (λ(G:Class). (λ(A:Class). ⟨(λ(h:(FamEqOver(F, G) A)). h), (λ(h:(FamEqOver(F, G) A)). h)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-258 `def_family_membership_over` (Definitional)

- **Identifier:** `def_family_membership_over` (`NBG-258`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(G:Class), Π(A:Class), ((FamInOver(F, G) A) ↔ (∀(x∈A)((ValOf(F, x) ∈ ValOf(G, x)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(G:Class), Pi(A:Class), ((FamInOver(F, G) A) <-> (forall(x in A)((ValOf(F, x) in ValOf(G, x)))))`
- **Proof Term:** `(λ(F:Class). (λ(G:Class). (λ(A:Class). ⟨(λ(h:(FamInOver(F, G) A)). h), (λ(h:(FamInOver(F, G) A)). h)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-259 `def_family_equality` (Definitional)

- **Identifier:** `def_family_equality` (`NBG-259`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(G:Class), (FamEq(F, G) ↔ (FamEqOver(F, G) Dom(G)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(G:Class), (FamEq(F, G) <-> (FamEqOver(F, G) Dom(G)))`
- **Proof Term:** `(λ(F:Class). (λ(G:Class). ⟨(λ(h:FamEq(F, G)). h), (λ(h:FamEq(F, G)). h)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-260 `def_family_membership` (Definitional)

- **Identifier:** `def_family_membership` (`NBG-260`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(G:Class), (FamIn(F, G) ↔ (FamInOver(F, G) Dom(G)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(G:Class), (FamIn(F, G) <-> (FamInOver(F, G) Dom(G)))`
- **Proof Term:** `(λ(F:Class). (λ(G:Class). ⟨(λ(h:FamIn(F, G)). h), (λ(h:FamIn(F, G)). h)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-261 `def_pointwise_product` (Definitional)

- **Identifier:** `def_pointwise_product` (`NBG-261`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), ((f ∈ PiModel(F)) ↔ (set(f) × FamIn(f, F)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), ((f in PiModel(F)) <-> (set(f) * FamIn(f, F)))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). ⟨(λ(h:(f ∈ PiModel(F))). h), (λ(h:(f ∈ PiModel(F))). h)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-262 `def_relational_image` (Definitional)

- **Identifier:** `def_relational_image` (`NBG-262`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), (Image(F, A) = Kappa((λ(y:Class). ∃(x∈A)((ValOf(F, x) = y)))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), (Image(F, A) = Kappa((fun (y:Class). exists(x in A)((ValOf(F, x) = y)))))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). refl(Image(F, A))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-263 `thm_class_preuniverse_pair_closed` (Derived)

- **Identifier:** `thm_class_preuniverse_pair_closed` (`NBG-263`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) → Π(x:Class), Π(y:Class), (((x ∈ U) × (y ∈ U)) → ({x, y} ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) -> Pi(x:Class), Pi(y:Class), (((x in U) * (y in U)) -> ({x, y} in U)))`
- **Proof Term:** `(λ(U:Class). (λ(pre:class-preuniverse(U)). thm_preuniverse_pairful(U, pre)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-264 `thm_empty_limit_ordinal` (Derived)

- **Identifier:** `thm_empty_limit_ordinal` (`NBG-264`, kind: `Derived`)
- **Statement (Unicode):** `LimitOrd(∅)`
- **Statement (ASCII):** `LimitOrd(EmptySet)`
- **Proof Term:** `⟨pst_empty_ord, (λ(b:Class). (λ(hb:(b ∈ ∅)). false_elim((SuccOrd(b) ∈ ∅), pst_empty_no_elements(b, hb))))⟩`
- **Axioms Used:** `pst_empty_ord, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-265 `thm_omega_nonempty_limit_ordinal` (Derived)

- **Identifier:** `thm_omega_nonempty_limit_ordinal` (`NBG-265`, kind: `Derived`)
- **Statement (Unicode):** `NonemptyLimitOrd(ω)`
- **Statement (ASCII):** `NonemptyLimitOrd(omega)`
- **Proof Term:** `⟨⟨thm_ord_omega, thm_successor_in_omega⟩, (λ(equal:(ω = ∅)). pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), ω, ∅, equal, thm_emptyset_in_omega)))⟩`
- **Axioms Used:** `pst_empty_no_elements, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-266 `thm_omega_not_class_preuniverse` (Derived)

- **Identifier:** `thm_omega_not_class_preuniverse` (`NBG-266`, kind: `Derived`)
- **Statement (Unicode):** `(class-preuniverse(ω) → 𝟘)`
- **Statement (ASCII):** `(class-preuniverse(omega) -> Void)`
- **Proof Term:** `(λ(pre:class-preuniverse(ω)). pst_empty_no_elements(∅, transport(Class, (λ(w:Class). (∅ ∈ w)), SuccOrd(∅), ∅, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ∅) SuccOrd(∅)) (((let asT:Π(C:Prop), (((∅ = SuccOrd(∅)) → C) → (((∅ = SuccOrd(∅)) → C) → C)) = snd((fst((def_upair(SuccOrd(∅), SuccOrd(∅)) ∅)) (((thm_subset_member(SuccOrd(∅), {SuccOrd(∅), SuccOrd(∅)}) ((thm_trans_member_subset({SuccOrd(∅), SuccOrd(∅)}, SuccOrd(∅)) ((snd((fst(def_ord(ω)) thm_ord_omega)) {SuccOrd(∅), SuccOrd(∅)}) (((let asT:Π(x:Class), Π(y:Class), (((x ∈ ω) × (y ∈ ω)) → ({x, y} ∈ ω)) = thm_class_preuniverse_pair_closed(ω, pre) in asT SuccOrd(∅)) SuccOrd(∅)) ⟨thm_successor_in_omega(∅, thm_emptyset_in_omega), thm_successor_in_omega(∅, thm_emptyset_in_omega)⟩))) (thm_upair_left_in(SuccOrd(∅), SuccOrd(∅)) (λ(C:Prop). (λ(k:Π(x:Class), ((SuccOrd(∅) ∈ x) → C)). ((k ω) thm_successor_in_omega(∅, thm_emptyset_in_omega))))))) ∅) (((thm_subset_member({∅}, SuccOrd(∅)) thm_union_subset_right(∅, {∅})) ∅) thm_singleton_self_in(∅, pst_empty_set))))) in asT (∅ = SuccOrd(∅))) (λ(h:(∅ = SuccOrd(∅))). h)) (λ(h:(∅ = SuccOrd(∅))). h))), (((thm_subset_member({∅}, SuccOrd(∅)) thm_union_subset_right(∅, {∅})) ∅) thm_singleton_self_in(∅, pst_empty_set)))))`
- **Axioms Used:** `pst_empty_no_elements, pst_empty_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-267 `def_class_preuniverse` (Definitional)

- **Identifier:** `def_class_preuniverse` (`NBG-267`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) ↔ (Tr(U) × (Hereditary(U) × (Powerful(U) × (Pairful(U) × Tight(U))))))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) <-> (Tr(U) * (Hereditary(U) * (Powerful(U) * (Pairful(U) * Tight(U))))))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:class-preuniverse(U)). h), (λ(h:class-preuniverse(U)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-268 `def_limit_ordinal` (Definitional)

- **Identifier:** `def_limit_ordinal` (`NBG-268`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (LimitOrd(U) ↔ (Ord(U) × (∀(b∈U)((SuccOrd(b) ∈ U)))))`
- **Statement (ASCII):** `Pi(U:Class), (LimitOrd(U) <-> (Ord(U) * (forall(b in U)((SuccOrd(b) in U)))))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:LimitOrd(U)). h), (λ(h:LimitOrd(U)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-269 `def_nonempty_limit_ordinal_class` (Definitional)

- **Identifier:** `def_nonempty_limit_ordinal_class` (`NBG-269`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (NonemptyLimitOrd(U) ↔ (LimitOrd(U) × ((U = ∅) → 𝟘)))`
- **Statement (ASCII):** `Pi(U:Class), (NonemptyLimitOrd(U) <-> (LimitOrd(U) * ((U = EmptySet) -> Void)))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:NonemptyLimitOrd(U)). h), (λ(h:NonemptyLimitOrd(U)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-270 `def_class_universe` (Definitional)

- **Identifier:** `def_class_universe` (`NBG-270`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (class-universe(U) ↔ ((ω ∈ U) × class-preuniverse(U)))`
- **Statement (ASCII):** `Pi(U:Class), (class-universe(U) <-> ((omega in U) * class-preuniverse(U)))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:class-universe(U)). h), (λ(h:class-universe(U)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-271 `def_universe` (Definitional)

- **Identifier:** `def_universe` (`NBG-271`, kind: `Definitional`)
- **Statement (Unicode):** `Π(U:Class), (universe(U) ↔ (class-universe(U) × set(U)))`
- **Statement (ASCII):** `Pi(U:Class), (universe(U) <-> (class-universe(U) * set(U)))`
- **Proof Term:** `(λ(U:Class). ⟨(λ(h:universe(U)). h), (λ(h:universe(U)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-272 `thm_universe_preuniverse` (Derived)

- **Identifier:** `thm_universe_preuniverse` (`NBG-272`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (universe(U) → class-preuniverse(U))`
- **Statement (ASCII):** `Pi(U:Class), (universe(U) -> class-preuniverse(U))`
- **Proof Term:** `(λ(U:Class). (λ(h:universe(U)). snd(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = h in asT) in asT)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-273 `thm_universe_has_omega` (Derived)

- **Identifier:** `thm_universe_has_omega` (`NBG-273`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (universe(U) → (ω ∈ U))`
- **Statement (ASCII):** `Pi(U:Class), (universe(U) -> (omega in U))`
- **Proof Term:** `(λ(U:Class). (λ(h:universe(U)). fst(let asT:((ω ∈ U) × class-preuniverse(U)) = fst(let asT:(class-universe(U) × set(U)) = h in asT) in asT)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-274 `thm_universe_set` (Derived)

- **Identifier:** `thm_universe_set` (`NBG-274`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (universe(U) → set(U))`
- **Statement (ASCII):** `Pi(U:Class), (universe(U) -> set(U))`
- **Proof Term:** `(λ(U:Class). (λ(h:universe(U)). snd(let asT:(class-universe(U) × set(U)) = h in asT)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-275 `def_set1` (Definitional)

- **Identifier:** `def_set1` (`NBG-275`, kind: `Definitional`)
- **Statement (Unicode):** `(set1 = {∅})`
- **Statement (ASCII):** `(set1 = {EmptySet})`
- **Proof Term:** `refl(set1)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-276 `def_set2` (Definitional)

- **Identifier:** `def_set2` (`NBG-276`, kind: `Definitional`)
- **Statement (Unicode):** `(set2 = {∅, set1})`
- **Statement (ASCII):** `(set2 = {EmptySet, set1})`
- **Proof Term:** `refl(set2)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-277 `def_tagged_element` (Definitional)

- **Identifier:** `def_tagged_element` (`NBG-277`, kind: `Definitional`)
- **Statement (Unicode):** `Π(a:Class), Π(n:Class), (TaggedElement(a, n) = {{{{a}}}, n})`
- **Statement (ASCII):** `Pi(a:Class), Pi(n:Class), (TaggedElement(a, n) = {{{{a}}}, n})`
- **Proof Term:** `(λ(a:Class). (λ(n:Class). refl(TaggedElement(a, n))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-278 `def_mark` (Definitional)

- **Identifier:** `def_mark` (`NBG-278`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(n:Class), (mark(A, n) = ({{∅, n}} ∪ Kappa((λ(z:Class). ∃(a∈A)((z = TaggedElement(a, n)))))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(n:Class), (mark(A, n) = ({{EmptySet, n}} u+ Kappa((fun (z:Class). exists(a in A)((z = TaggedElement(a, n)))))))`
- **Proof Term:** `(λ(A:Class). (λ(n:Class). refl(mark(A, n))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-279 `def_tagged_projection` (Definitional)

- **Identifier:** `def_tagged_projection` (`NBG-279`, kind: `Definitional`)
- **Statement (Unicode):** `Π(s:Class), Π(L:Class), (pr(s)(L) = Kappa((λ(a:Class). (TaggedElement(a, s) ∈ L))))`
- **Statement (ASCII):** `Pi(s:Class), Pi(L:Class), (pr(s)(L) = Kappa((fun (a:Class). (TaggedElement(a, s) in L))))`
- **Proof Term:** `(λ(s:Class). (λ(L:Class). refl(pr(s)(L))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-280 `def_first_projection` (Definitional)

- **Identifier:** `def_first_projection` (`NBG-280`, kind: `Definitional`)
- **Statement (Unicode):** `Π(L:Class), (pr1(L) = pr(set1)(L))`
- **Statement (ASCII):** `Pi(L:Class), (pr1(L) = pr(set1)(L))`
- **Proof Term:** `(λ(L:Class). refl(pr1(L)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-281 `def_second_projection` (Definitional)

- **Identifier:** `def_second_projection` (`NBG-281`, kind: `Definitional`)
- **Statement (Unicode):** `Π(L:Class), (pr2(L) = pr(set2)(L))`
- **Statement (ASCII):** `Pi(L:Class), (pr2(L) = pr(set2)(L))`
- **Proof Term:** `(λ(L:Class). refl(pr2(L)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-282 `def_class_map` (Definitional)

- **Identifier:** `def_class_map` (`NBG-282`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(B:Class), ((F : A → B) ↔ (function(F) × ((∀(p∈F)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ F)))))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(B:Class), ((F : A -> B) <-> (function(F) * ((forall(p in F)(exists(x in A)(exists(y in B)((p = DOPair(x, y)))))) * (forall(x in A)(exists(y in B)((DOPair(x, y) in F)))))))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(B:Class). ⟨(λ(h:(F : A → B)). h), (λ(h:(F : A → B)). h)⟩)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-283 `thm_class_map_func` (Derived)

- **Identifier:** `thm_class_map_func` (`NBG-283`, kind: `Derived`)
- **Statement (Unicode):** `Π(f:Class), Π(A:Class), Π(B:Class), ((f : A → B) → function(f))`
- **Statement (ASCII):** `Pi(f:Class), Pi(A:Class), Pi(B:Class), ((f : A -> B) -> function(f))`
- **Proof Term:** `(λ(f:Class). (λ(A:Class). (λ(B:Class). (λ(m:(f : A → B)). fst(let asT:(function(f) × ((∀(p∈f)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ f)))))) = m in asT)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-284 `thm_class_map_total` (Derived)

- **Identifier:** `thm_class_map_total` (`NBG-284`, kind: `Derived`)
- **Statement (Unicode):** `Π(f:Class), Π(A:Class), Π(B:Class), ((f : A → B) → ∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ f))))`
- **Statement (ASCII):** `Pi(f:Class), Pi(A:Class), Pi(B:Class), ((f : A -> B) -> forall(x in A)(exists(y in B)((DOPair(x, y) in f))))`
- **Proof Term:** `(λ(f:Class). (λ(A:Class). (λ(B:Class). (λ(m:(f : A → B)). snd(snd(let asT:(function(f) × ((∀(p∈f)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ f)))))) = m in asT))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-285 `def_at_most_one` (Definitional)

- **Identifier:** `def_at_most_one` (`NBG-285`, kind: `Definitional`)
- **Statement (Unicode):** `Π(P:(Class → Prop)), (AtMostOne(P) ↔ (Π(x:Class), Π(u:Class), ((P x) → ((P u) → (x = u)))))`
- **Statement (ASCII):** `Pi(P:(Class -> Prop)), (AtMostOne(P) <-> (Pi(x:Class), Pi(u:Class), ((P x) -> ((P u) -> (x = u)))))`
- **Proof Term:** `(λ(P:(Class → Prop)). ⟨(λ(h:AtMostOne(P)). h), (λ(h:AtMostOne(P)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-286 `def_injective` (Definitional)

- **Identifier:** `def_injective` (`NBG-286`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), (Injective(F) ↔ (Π(y:Class), AtMostOne((λ(x:Class). (DOPair(x, y) ∈ F)))))`
- **Statement (ASCII):** `Pi(F:Class), (Injective(F) <-> (Pi(y:Class), AtMostOne((fun (x:Class). (DOPair(x, y) in F)))))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(h:Injective(F)). h), (λ(h:Injective(F)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-287 `def_class_injection` (Definitional)

- **Identifier:** `def_class_injection` (`NBG-287`, kind: `Definitional`)
- **Statement (Unicode):** `Π(F:Class), (ClassInjection(F) ↔ (ClassFunction(F) × Injective(F)))`
- **Statement (ASCII):** `Pi(F:Class), (ClassInjection(F) <-> (ClassFunction(F) * Injective(F)))`
- **Proof Term:** `(λ(F:Class). ⟨(λ(h:ClassInjection(F)). h), (λ(h:ClassInjection(F)). h)⟩)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-288 `def_card_less_eq` (Definitional)

- **Identifier:** `def_card_less_eq` (`NBG-288`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ≼ B) ↔ (∃(G:Class)(((G : A → B) × Injective(G)))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A <= B) <-> (exists(G:Class)(((G : A -> B) * Injective(G)))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). ⟨(λ(h:(A ≼ B)). h), (λ(h:(A ≼ B)). h)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-289 `def_or` (Definitional)

- **Identifier:** `def_or` (`NBG-289`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Prop), Π(B:Prop), ((A ∨ B) ↔ (Π(C:Prop), ((A → C) → ((B → C) → C))))`
- **Statement (ASCII):** `Pi(A:Prop), Pi(B:Prop), ((A \/ B) <-> (Pi(C:Prop), ((A -> C) -> ((B -> C) -> C))))`
- **Proof Term:** `(λ(A:Prop). (λ(B:Prop). ⟨(λ(h:(A ∨ B)). h), (λ(h:(A ∨ B)). h)⟩))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-290 `def_complement` (Definitional)

- **Identifier:** `def_complement` (`NBG-290`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), (Complement(A) = Kappa((λ(c:Class). ((c ∈ A) → 𝟘))))`
- **Statement (ASCII):** `Pi(A:Class), (Complement(A) = Kappa((fun (c:Class). ((c in A) -> Void))))`
- **Proof Term:** `(λ(A:Class). refl(Complement(A)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-291 `def_difference` (Definitional)

- **Identifier:** `def_difference` (`NBG-291`, kind: `Definitional`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (Difference(A, B) = Kappa((λ(d:Class). ((d ∈ A) × ((d ∈ B) → 𝟘)))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (Difference(A, B) = Kappa((fun (d:Class). ((d in A) * ((d in B) -> Void)))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). refl(Difference(A, B))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-292 `def_rel_converse` (Definitional)

- **Identifier:** `def_rel_converse` (`NBG-292`, kind: `Definitional`)
- **Statement (Unicode):** `Π(R:Class), (RelConverse(R) = Kappa((λ(p:Class). ∃(x:Class)(∃(y:Class)(((p = DOPair(x, y)) × (DOPair(y, x) ∈ R)))))))`
- **Statement (ASCII):** `Pi(R:Class), (RelConverse(R) = Kappa((fun (p:Class). exists(x:Class)(exists(y:Class)(((p = DOPair(x, y)) * (DOPair(y, x) in R)))))))`
- **Proof Term:** `(λ(R:Class). refl(RelConverse(R)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-293 `thm_inter_comm` (Derived)

- **Identifier:** `thm_inter_comm` (`NBG-293`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ B) = (B ∩ A))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* B) = (B n* A))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((A ∩ B), (B ∩ A)) let asT:Π(z:Class), ((z ∈ (A ∩ B)) ↔ (z ∈ (B ∩ A))) = let asT:Π(z:Class), ((z ∈ (A ∩ B)) ↔ (z ∈ (B ∩ A))) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ B)) ↔ (z_1 ∈ (B ∩ A))) = let asT:(((z_1 ∈ (A ∩ B)) → (z_1 ∈ (B ∩ A))) × ((z_1 ∈ (B ∩ A)) → (z_1 ∈ (A ∩ B)))) = ⟨let asT:((z_1 ∈ (A ∩ B)) → (z_1 ∈ (B ∩ A))) = (λ(h_2:(z_1 ∈ (A ∩ B))). let asT:(z_1 ∈ (B ∩ A)) = let asT:((z_1 ∈ B) × (z_1 ∈ A)) = ⟨snd(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_2 in asT), fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_2 in asT)⟩ in asT in asT) in asT, let asT:((z_1 ∈ (B ∩ A)) → (z_1 ∈ (A ∩ B))) = (λ(h_3:(z_1 ∈ (B ∩ A))). let asT:(z_1 ∈ (A ∩ B)) = let asT:((z_1 ∈ A) × (z_1 ∈ B)) = ⟨snd(let asT:((z_1 ∈ B) × (z_1 ∈ A)) = h_3 in asT), fst(let asT:((z_1 ∈ B) × (z_1 ∈ A)) = h_3 in asT)⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-294 `thm_union_comm` (Derived)

- **Identifier:** `thm_union_comm` (`NBG-294`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∪ B) = (B ∪ A))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A u+ B) = (B u+ A))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((A ∪ B), (B ∪ A)) let asT:Π(z:Class), ((z ∈ (A ∪ B)) ↔ (z ∈ (B ∪ A))) = let asT:Π(z:Class), ((z ∈ (A ∪ B)) ↔ (z ∈ (B ∪ A))) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ B)) ↔ (z_1 ∈ (B ∪ A))) = let asT:(((z_1 ∈ (A ∪ B)) → (z_1 ∈ (B ∪ A))) × ((z_1 ∈ (B ∪ A)) → (z_1 ∈ (A ∪ B)))) = ⟨let asT:((z_1 ∈ (A ∪ B)) → (z_1 ∈ (B ∪ A))) = (λ(h_2:(z_1 ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = h_2 in asT (z_1 ∈ (B ∪ A))) (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ (B ∪ A)) = (thm_a07((z_1 ∈ B), (z_1 ∈ A)) h_3) in asT)) (λ(h_4:(z_1 ∈ B)). let asT:(z_1 ∈ (B ∪ A)) = (thm_a06((z_1 ∈ B), (z_1 ∈ A)) h_4) in asT))) in asT, let asT:((z_1 ∈ (B ∪ A)) → (z_1 ∈ (A ∪ B))) = (λ(h_7:(z_1 ∈ (B ∪ A))). (((let asT:Π(C:Prop), (((z_1 ∈ B) → C) → (((z_1 ∈ A) → C) → C)) = h_7 in asT (z_1 ∈ (A ∪ B))) (λ(h_8:(z_1 ∈ B)). let asT:(z_1 ∈ (A ∪ B)) = (thm_a07((z_1 ∈ A), (z_1 ∈ B)) h_8) in asT)) (λ(h_9:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ B)) = (thm_a06((z_1 ∈ A), (z_1 ∈ B)) h_9) in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-295 `thm_inter_assoc_eq` (Derived)

- **Identifier:** `thm_inter_assoc_eq` (`NBG-295`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (((A ∩ B) ∩ C) = (A ∩ (B ∩ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (((A n* B) n* C) = (A n* (B n* C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (thm_inter_assoc(A, B) C))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-296 `thm_union_assoc` (Derived)

- **Identifier:** `thm_union_assoc` (`NBG-296`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (((A ∪ B) ∪ C) = (A ∪ (B ∪ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (((A u+ B) u+ C) = (A u+ (B u+ C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality(((A ∪ B) ∪ C), (A ∪ (B ∪ C))) let asT:Π(z:Class), ((z ∈ ((A ∪ B) ∪ C)) ↔ (z ∈ (A ∪ (B ∪ C)))) = let asT:Π(z:Class), ((z ∈ ((A ∪ B) ∪ C)) ↔ (z ∈ (A ∪ (B ∪ C)))) = (λ(z_1:Class). let asT:((z_1 ∈ ((A ∪ B) ∪ C)) ↔ (z_1 ∈ (A ∪ (B ∪ C)))) = let asT:(((z_1 ∈ ((A ∪ B) ∪ C)) → (z_1 ∈ (A ∪ (B ∪ C)))) × ((z_1 ∈ (A ∪ (B ∪ C))) → (z_1 ∈ ((A ∪ B) ∪ C)))) = ⟨let asT:((z_1 ∈ ((A ∪ B) ∪ C)) → (z_1 ∈ (A ∪ (B ∪ C)))) = (λ(h_2:(z_1 ∈ ((A ∪ B) ∪ C))). (((let asT:Π(C1:Prop), (((z_1 ∈ (A ∪ B)) → C1) → (((z_1 ∈ C) → C1) → C1)) = h_2 in asT (z_1 ∈ (A ∪ (B ∪ C)))) (λ(h_3:(z_1 ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = h_3 in asT (z_1 ∈ (A ∪ (B ∪ C)))) (λ(h_5:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ (B ∪ C))) = (thm_a06((z_1 ∈ A), (z_1 ∈ (B ∪ C))) h_5) in asT)) (λ(h_6:(z_1 ∈ B)). let asT:(z_1 ∈ (A ∪ (B ∪ C))) = (thm_a07((z_1 ∈ A), (z_1 ∈ (B ∪ C))) let asT:(z_1 ∈ (B ∪ C)) = (thm_a06((z_1 ∈ B), (z_1 ∈ C)) h_6) in asT) in asT)))) (λ(h_4:(z_1 ∈ C)). let asT:(z_1 ∈ (A ∪ (B ∪ C))) = (thm_a07((z_1 ∈ A), (z_1 ∈ (B ∪ C))) let asT:(z_1 ∈ (B ∪ C)) = (thm_a07((z_1 ∈ B), (z_1 ∈ C)) h_4) in asT) in asT))) in asT, let asT:((z_1 ∈ (A ∪ (B ∪ C))) → (z_1 ∈ ((A ∪ B) ∪ C))) = (λ(h_12:(z_1 ∈ (A ∪ (B ∪ C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ A) → C1) → (((z_1 ∈ (B ∪ C)) → C1) → C1)) = h_12 in asT (z_1 ∈ ((A ∪ B) ∪ C))) (λ(h_13:(z_1 ∈ A)). let asT:(z_1 ∈ ((A ∪ B) ∪ C)) = (thm_a06((z_1 ∈ (A ∪ B)), (z_1 ∈ C)) let asT:(z_1 ∈ (A ∪ B)) = (thm_a06((z_1 ∈ A), (z_1 ∈ B)) h_13) in asT) in asT)) (λ(h_14:(z_1 ∈ (B ∪ C))). (((let asT:Π(C1:Prop), (((z_1 ∈ B) → C1) → (((z_1 ∈ C) → C1) → C1)) = h_14 in asT (z_1 ∈ ((A ∪ B) ∪ C))) (λ(h_15:(z_1 ∈ B)). let asT:(z_1 ∈ ((A ∪ B) ∪ C)) = (thm_a06((z_1 ∈ (A ∪ B)), (z_1 ∈ C)) let asT:(z_1 ∈ (A ∪ B)) = (thm_a07((z_1 ∈ A), (z_1 ∈ B)) h_15) in asT) in asT)) (λ(h_16:(z_1 ∈ C)). let asT:(z_1 ∈ ((A ∪ B) ∪ C)) = (thm_a07((z_1 ∈ (A ∪ B)), (z_1 ∈ C)) h_16) in asT))))) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-297 `thm_inter_idem` (Derived)

- **Identifier:** `thm_inter_idem` (`NBG-297`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ A) = A)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* A) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∩ A), A) let asT:Π(z:Class), ((z ∈ (A ∩ A)) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∩ A)) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ A)) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∩ A)) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∩ A)))) = ⟨let asT:((z_1 ∈ (A ∩ A)) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∩ A))). fst(let asT:((z_1 ∈ A) × (z_1 ∈ A)) = h_2 in asT)) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∩ A))) = (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∩ A)) = let asT:((z_1 ∈ A) × (z_1 ∈ A)) = ⟨h_3, h_3⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-298 `thm_union_idem` (Derived)

- **Identifier:** `thm_union_idem` (`NBG-298`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∪ A) = A)`
- **Statement (ASCII):** `Pi(A:Class), ((A u+ A) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∪ A), A) let asT:Π(z:Class), ((z ∈ (A ∪ A)) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∪ A)) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ A)) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∪ A)) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∪ A)))) = ⟨let asT:((z_1 ∈ (A ∪ A)) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∪ A))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ A) → C) → C)) = h_2 in asT (z_1 ∈ A)) (λ(h_3:(z_1 ∈ A)). h_3)) (λ(h_4:(z_1 ∈ A)). h_4))) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∪ A))) = (λ(h_5:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ A)) = (thm_a06((z_1 ∈ A), (z_1 ∈ A)) h_5) in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-299 `thm_inter_absorbs_union` (Derived)

- **Identifier:** `thm_inter_absorbs_union` (`NBG-299`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∩ (A ∪ B)) = A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A n* (A u+ B)) = A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((A ∩ (A ∪ B)), A) let asT:Π(z:Class), ((z ∈ (A ∩ (A ∪ B))) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∩ (A ∪ B))) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ (A ∪ B))) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∩ (A ∪ B))) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∩ (A ∪ B))))) = ⟨let asT:((z_1 ∈ (A ∩ (A ∪ B))) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∩ (A ∪ B)))). fst(let asT:((z_1 ∈ A) × (z_1 ∈ (A ∪ B))) = h_2 in asT)) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∩ (A ∪ B)))) = (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∩ (A ∪ B))) = let asT:((z_1 ∈ A) × (z_1 ∈ (A ∪ B))) = ⟨h_3, let asT:(z_1 ∈ (A ∪ B)) = (thm_a06((z_1 ∈ A), (z_1 ∈ B)) h_3) in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-300 `thm_union_absorbs_inter` (Derived)

- **Identifier:** `thm_union_absorbs_inter` (`NBG-300`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ∪ (A ∩ B)) = A)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A u+ (A n* B)) = A)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((A ∪ (A ∩ B)), A) let asT:Π(z:Class), ((z ∈ (A ∪ (A ∩ B))) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∪ (A ∩ B))) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ (A ∩ B))) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∪ (A ∩ B))) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∪ (A ∩ B))))) = ⟨let asT:((z_1 ∈ (A ∪ (A ∩ B))) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∪ (A ∩ B)))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ (A ∩ B)) → C) → C)) = h_2 in asT (z_1 ∈ A)) (λ(h_3:(z_1 ∈ A)). h_3)) (λ(h_4:(z_1 ∈ (A ∩ B))). fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_4 in asT)))) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∪ (A ∩ B)))) = (λ(h_5:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ (A ∩ B))) = (thm_a06((z_1 ∈ A), (z_1 ∈ (A ∩ B))) h_5) in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-301 `thm_inter_distrib_union` (Derived)

- **Identifier:** `thm_inter_distrib_union` (`NBG-301`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ∩ (B ∪ C)) = ((A ∩ B) ∪ (A ∩ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A n* (B u+ C)) = ((A n* B) u+ (A n* C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality((A ∩ (B ∪ C)), ((A ∩ B) ∪ (A ∩ C))) let asT:Π(z:Class), ((z ∈ (A ∩ (B ∪ C))) ↔ (z ∈ ((A ∩ B) ∪ (A ∩ C)))) = let asT:Π(z:Class), ((z ∈ (A ∩ (B ∪ C))) ↔ (z ∈ ((A ∩ B) ∪ (A ∩ C)))) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ (B ∪ C))) ↔ (z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))) = let asT:(((z_1 ∈ (A ∩ (B ∪ C))) → (z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))) × ((z_1 ∈ ((A ∩ B) ∪ (A ∩ C))) → (z_1 ∈ (A ∩ (B ∪ C))))) = ⟨let asT:((z_1 ∈ (A ∩ (B ∪ C))) → (z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))) = (λ(h_2:(z_1 ∈ (A ∩ (B ∪ C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ B) → C1) → (((z_1 ∈ C) → C1) → C1)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = h_2 in asT) in asT (z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))) (λ(h_3:(z_1 ∈ B)). let asT:(z_1 ∈ ((A ∩ B) ∪ (A ∩ C))) = (thm_a06((z_1 ∈ (A ∩ B)), (z_1 ∈ (A ∩ C))) let asT:(z_1 ∈ (A ∩ B)) = let asT:((z_1 ∈ A) × (z_1 ∈ B)) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = h_2 in asT), h_3⟩ in asT in asT) in asT)) (λ(h_4:(z_1 ∈ C)). let asT:(z_1 ∈ ((A ∩ B) ∪ (A ∩ C))) = (thm_a07((z_1 ∈ (A ∩ B)), (z_1 ∈ (A ∩ C))) let asT:(z_1 ∈ (A ∩ C)) = let asT:((z_1 ∈ A) × (z_1 ∈ C)) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = h_2 in asT), h_4⟩ in asT in asT) in asT))) in asT, let asT:((z_1 ∈ ((A ∩ B) ∪ (A ∩ C))) → (z_1 ∈ (A ∩ (B ∪ C)))) = (λ(h_7:(z_1 ∈ ((A ∩ B) ∪ (A ∩ C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ (A ∩ B)) → C1) → (((z_1 ∈ (A ∩ C)) → C1) → C1)) = h_7 in asT (z_1 ∈ (A ∩ (B ∪ C)))) (λ(h_8:(z_1 ∈ (A ∩ B))). let asT:(z_1 ∈ (A ∩ (B ∪ C))) = let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_8 in asT), let asT:(z_1 ∈ (B ∪ C)) = (thm_a06((z_1 ∈ B), (z_1 ∈ C)) snd(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_8 in asT)) in asT⟩ in asT in asT)) (λ(h_9:(z_1 ∈ (A ∩ C))). let asT:(z_1 ∈ (A ∩ (B ∪ C))) = let asT:((z_1 ∈ A) × (z_1 ∈ (B ∪ C))) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ C)) = h_9 in asT), let asT:(z_1 ∈ (B ∪ C)) = (thm_a07((z_1 ∈ B), (z_1 ∈ C)) snd(let asT:((z_1 ∈ A) × (z_1 ∈ C)) = h_9 in asT)) in asT⟩ in asT in asT))) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-302 `thm_union_distrib_inter_eq` (Derived)

- **Identifier:** `thm_union_distrib_inter_eq` (`NBG-302`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ∪ (B ∩ C)) = ((A ∪ B) ∩ (A ∪ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A u+ (B n* C)) = ((A u+ B) n* (A u+ C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (thm_union_distrib_inter(A, B) C))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-303 `thm_union_emptyset` (Derived)

- **Identifier:** `thm_union_emptyset` (`NBG-303`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∪ ∅) = A)`
- **Statement (ASCII):** `Pi(A:Class), ((A u+ EmptySet) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∪ ∅), A) let asT:Π(z:Class), ((z ∈ (A ∪ ∅)) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∪ ∅)) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ ∅)) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∪ ∅)) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∪ ∅)))) = ⟨let asT:((z_1 ∈ (A ∪ ∅)) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∪ ∅))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ ∅) → C) → C)) = h_2 in asT (z_1 ∈ A)) (λ(h_3:(z_1 ∈ A)). h_3)) (λ(h_4:(z_1 ∈ ∅)). false_elim((z_1 ∈ A), snd(let asT:(set(z_1) × 𝟘) = h_4 in asT))))) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∪ ∅))) = (λ(h_5:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∪ ∅)) = (thm_a06((z_1 ∈ A), (z_1 ∈ ∅)) h_5) in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-304 `thm_inter_emptyset` (Derived)

- **Identifier:** `thm_inter_emptyset` (`NBG-304`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ ∅) = ∅)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* EmptySet) = EmptySet)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∩ ∅), ∅) let asT:Π(z:Class), ((z ∈ (A ∩ ∅)) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ (A ∩ ∅)) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ ∅)) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ (A ∩ ∅)) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ (A ∩ ∅)))) = ⟨let asT:((z_1 ∈ (A ∩ ∅)) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ (A ∩ ∅))). snd(let asT:((z_1 ∈ A) × (z_1 ∈ ∅)) = h_2 in asT)) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ (A ∩ ∅))) = (λ(h_3:(z_1 ∈ ∅)). false_elim((z_1 ∈ (A ∩ ∅)), snd(let asT:(set(z_1) × 𝟘) = h_3 in asT))) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-305 `thm_inter_universal_class` (Derived)

- **Identifier:** `thm_inter_universal_class` (`NBG-305`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ V) = A)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* V) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∩ V), A) let asT:Π(z:Class), ((z ∈ (A ∩ V)) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ (A ∩ V)) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ V)) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ (A ∩ V)) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ (A ∩ V)))) = ⟨let asT:((z_1 ∈ (A ∩ V)) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ (A ∩ V))). fst(let asT:((z_1 ∈ A) × (z_1 ∈ V)) = h_2 in asT)) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ (A ∩ V))) = (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ (A ∩ V)) = let asT:((z_1 ∈ A) × (z_1 ∈ V)) = ⟨h_3, let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨(thm_member_is_set(z_1, A) h_3), (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-306 `thm_union_universal_class` (Derived)

- **Identifier:** `thm_union_universal_class` (`NBG-306`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∪ V) = V)`
- **Statement (ASCII):** `Pi(A:Class), ((A u+ V) = V)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∪ V), V) let asT:Π(z:Class), ((z ∈ (A ∪ V)) ↔ (z ∈ V)) = let asT:Π(z:Class), ((z ∈ (A ∪ V)) ↔ (z ∈ V)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ V)) ↔ (z_1 ∈ V)) = let asT:(((z_1 ∈ (A ∪ V)) → (z_1 ∈ V)) × ((z_1 ∈ V) → (z_1 ∈ (A ∪ V)))) = ⟨let asT:((z_1 ∈ (A ∪ V)) → (z_1 ∈ V)) = (λ(h_2:(z_1 ∈ (A ∪ V))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ V) → C) → C)) = h_2 in asT (z_1 ∈ V)) (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨(thm_member_is_set(z_1, A) h_3), (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT)) (λ(h_4:(z_1 ∈ V)). h_4))) in asT, let asT:((z_1 ∈ V) → (z_1 ∈ (A ∪ V))) = (λ(h_5:(z_1 ∈ V)). let asT:(z_1 ∈ (A ∪ V)) = (thm_a07((z_1 ∈ A), (z_1 ∈ V)) let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨fst(let asT:(set(z_1) × 𝟙) = h_5 in asT), (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT) in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-307 `thm_complement_involutive` (Derived)

- **Identifier:** `thm_complement_involutive` (`NBG-307`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (Complement(Complement(A)) = A)`
- **Statement (ASCII):** `Pi(A:Class), (Complement(Complement(A)) = A)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality(Complement(Complement(A)), A) let asT:Π(z:Class), ((z ∈ Complement(Complement(A))) ↔ (z ∈ A)) = let asT:Π(z:Class), ((z ∈ Complement(Complement(A))) ↔ (z ∈ A)) = (λ(z_1:Class). let asT:((z_1 ∈ Complement(Complement(A))) ↔ (z_1 ∈ A)) = let asT:(((z_1 ∈ Complement(Complement(A))) → (z_1 ∈ A)) × ((z_1 ∈ A) → (z_1 ∈ Complement(Complement(A))))) = ⟨let asT:((z_1 ∈ Complement(Complement(A))) → (z_1 ∈ A)) = (λ(h_2:(z_1 ∈ Complement(Complement(A)))). pst_dneg_elim((z_1 ∈ A), (λ(h_6:((z_1 ∈ A) → 𝟘)). (let asT:(((z_1 ∈ A) → 𝟘) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) → 𝟘) → 𝟘)) = (λ(h_3:set(z_1)). (λ(h_4:((z_1 ∈ A) → 𝟘)). (let asT:((z_1 ∈ Complement(A)) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ Complement(A)) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ Complement(A)) = let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = ⟨h_3, h_4⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ Complement(A)) → 𝟘)) = h_2 in asT)) in asT h_6)))) in asT, let asT:((z_1 ∈ A) → (z_1 ∈ Complement(Complement(A)))) = (λ(h_7:(z_1 ∈ A)). let asT:(z_1 ∈ Complement(Complement(A))) = let asT:(set(z_1) × ((z_1 ∈ Complement(A)) → 𝟘)) = ⟨(thm_member_is_set(z_1, A) h_7), let asT:((z_1 ∈ Complement(A)) → 𝟘) = (λ(h_8:(z_1 ∈ Complement(A))). (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = h_8 in asT) in asT h_7)) in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-308 `thm_inter_complement` (Derived)

- **Identifier:** `thm_inter_complement` (`NBG-308`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∩ Complement(A)) = ∅)`
- **Statement (ASCII):** `Pi(A:Class), ((A n* Complement(A)) = EmptySet)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∩ Complement(A)), ∅) let asT:Π(z:Class), ((z ∈ (A ∩ Complement(A))) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ (A ∩ Complement(A))) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∩ Complement(A))) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ (A ∩ Complement(A))) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ (A ∩ Complement(A))))) = ⟨let asT:((z_1 ∈ (A ∩ Complement(A))) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ (A ∩ Complement(A)))). false_elim((z_1 ∈ ∅), (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(A))) = h_2 in asT) in asT) in asT fst(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(A))) = h_2 in asT)))) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ (A ∩ Complement(A)))) = (λ(h_3:(z_1 ∈ ∅)). false_elim((z_1 ∈ (A ∩ Complement(A))), snd(let asT:(set(z_1) × 𝟘) = h_3 in asT))) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-309 `thm_union_complement` (Derived)

- **Identifier:** `thm_union_complement` (`NBG-309`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ∪ Complement(A)) = V)`
- **Statement (ASCII):** `Pi(A:Class), ((A u+ Complement(A)) = V)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality((A ∪ Complement(A)), V) let asT:Π(z:Class), ((z ∈ (A ∪ Complement(A))) ↔ (z ∈ V)) = let asT:Π(z:Class), ((z ∈ (A ∪ Complement(A))) ↔ (z ∈ V)) = (λ(z_1:Class). let asT:((z_1 ∈ (A ∪ Complement(A))) ↔ (z_1 ∈ V)) = let asT:(((z_1 ∈ (A ∪ Complement(A))) → (z_1 ∈ V)) × ((z_1 ∈ V) → (z_1 ∈ (A ∪ Complement(A))))) = ⟨let asT:((z_1 ∈ (A ∪ Complement(A))) → (z_1 ∈ V)) = (λ(h_2:(z_1 ∈ (A ∪ Complement(A)))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ Complement(A)) → C) → C)) = h_2 in asT (z_1 ∈ V)) (λ(h_3:(z_1 ∈ A)). let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨(thm_member_is_set(z_1, A) h_3), (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT)) (λ(h_4:(z_1 ∈ Complement(A))). let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = h_4 in asT), (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT))) in asT, let asT:((z_1 ∈ V) → (z_1 ∈ (A ∪ Complement(A)))) = (λ(h_5:(z_1 ∈ V)). pst_dneg_elim((z_1 ∈ (A ∪ Complement(A))), (λ(h_9:((z_1 ∈ (A ∪ Complement(A))) → 𝟘)). (let asT:(((z_1 ∈ A) → 𝟘) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) → 𝟘) → 𝟘)) = (λ(h_11:set(z_1)). (λ(h_12:((z_1 ∈ A) → 𝟘)). (let asT:((z_1 ∈ Complement(A)) → 𝟘) = (λ(h_10:(z_1 ∈ Complement(A))). (let asT:((z_1 ∈ (A ∪ Complement(A))) → 𝟘) = h_9 in asT let asT:(z_1 ∈ (A ∪ Complement(A))) = (thm_a07((z_1 ∈ A), (z_1 ∈ Complement(A))) h_10) in asT)) in asT let asT:(z_1 ∈ Complement(A)) = let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = ⟨h_11, h_12⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × 𝟙) = h_5 in asT)) in asT (λ(h_10:(z_1 ∈ A)). (let asT:((z_1 ∈ (A ∪ Complement(A))) → 𝟘) = h_9 in asT let asT:(z_1 ∈ (A ∪ Complement(A))) = (thm_a06((z_1 ∈ A), (z_1 ∈ Complement(A))) h_10) in asT)))))) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-310 `thm_complement_union` (Derived)

- **Identifier:** `thm_complement_union` (`NBG-310`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (Complement((A ∪ B)) = (Complement(A) ∩ Complement(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (Complement((A u+ B)) = (Complement(A) n* Complement(B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(Complement((A ∪ B)), (Complement(A) ∩ Complement(B))) let asT:Π(z:Class), ((z ∈ Complement((A ∪ B))) ↔ (z ∈ (Complement(A) ∩ Complement(B)))) = let asT:Π(z:Class), ((z ∈ Complement((A ∪ B))) ↔ (z ∈ (Complement(A) ∩ Complement(B)))) = (λ(z_1:Class). let asT:((z_1 ∈ Complement((A ∪ B))) ↔ (z_1 ∈ (Complement(A) ∩ Complement(B)))) = let asT:(((z_1 ∈ Complement((A ∪ B))) → (z_1 ∈ (Complement(A) ∩ Complement(B)))) × ((z_1 ∈ (Complement(A) ∩ Complement(B))) → (z_1 ∈ Complement((A ∪ B))))) = ⟨let asT:((z_1 ∈ Complement((A ∪ B))) → (z_1 ∈ (Complement(A) ∩ Complement(B)))) = (λ(h_2:(z_1 ∈ Complement((A ∪ B)))). let asT:(z_1 ∈ (Complement(A) ∩ Complement(B))) = let asT:((z_1 ∈ Complement(A)) × (z_1 ∈ Complement(B))) = ⟨let asT:(z_1 ∈ Complement(A)) = let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = h_2 in asT), (λ(h_3:(z_1 ∈ A)). (let asT:((z_1 ∈ (A ∪ B)) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ (A ∪ B)) = (thm_a06((z_1 ∈ A), (z_1 ∈ B)) h_3) in asT))⟩ in asT in asT, let asT:(z_1 ∈ Complement(B)) = let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = h_2 in asT), (λ(h_3:(z_1 ∈ B)). (let asT:((z_1 ∈ (A ∪ B)) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ (A ∪ B)) = (thm_a07((z_1 ∈ A), (z_1 ∈ B)) h_3) in asT))⟩ in asT in asT⟩ in asT in asT) in asT, let asT:((z_1 ∈ (Complement(A) ∩ Complement(B))) → (z_1 ∈ Complement((A ∪ B)))) = (λ(h_4:(z_1 ∈ (Complement(A) ∩ Complement(B)))). let asT:(z_1 ∈ Complement((A ∪ B))) = let asT:(set(z_1) × ((z_1 ∈ (A ∪ B)) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:((z_1 ∈ Complement(A)) × (z_1 ∈ Complement(B))) = h_4 in asT) in asT), let asT:((z_1 ∈ (A ∪ B)) → 𝟘) = (λ(h_5:(z_1 ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = h_5 in asT 𝟘) (λ(h_6:(z_1 ∈ A)). (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = fst(let asT:((z_1 ∈ Complement(A)) × (z_1 ∈ Complement(B))) = h_4 in asT) in asT) in asT h_6))) (λ(h_7:(z_1 ∈ B)). (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:((z_1 ∈ Complement(A)) × (z_1 ∈ Complement(B))) = h_4 in asT) in asT) in asT h_7)))) in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-311 `thm_complement_inter` (Derived)

- **Identifier:** `thm_complement_inter` (`NBG-311`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (Complement((A ∩ B)) = (Complement(A) ∪ Complement(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (Complement((A n* B)) = (Complement(A) u+ Complement(B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(Complement((A ∩ B)), (Complement(A) ∪ Complement(B))) let asT:Π(z:Class), ((z ∈ Complement((A ∩ B))) ↔ (z ∈ (Complement(A) ∪ Complement(B)))) = let asT:Π(z:Class), ((z ∈ Complement((A ∩ B))) ↔ (z ∈ (Complement(A) ∪ Complement(B)))) = (λ(z_1:Class). let asT:((z_1 ∈ Complement((A ∩ B))) ↔ (z_1 ∈ (Complement(A) ∪ Complement(B)))) = let asT:(((z_1 ∈ Complement((A ∩ B))) → (z_1 ∈ (Complement(A) ∪ Complement(B)))) × ((z_1 ∈ (Complement(A) ∪ Complement(B))) → (z_1 ∈ Complement((A ∩ B))))) = ⟨let asT:((z_1 ∈ Complement((A ∩ B))) → (z_1 ∈ (Complement(A) ∪ Complement(B)))) = (λ(h_2:(z_1 ∈ Complement((A ∩ B)))). pst_dneg_elim((z_1 ∈ (Complement(A) ∪ Complement(B))), (λ(h_11:((z_1 ∈ (Complement(A) ∪ Complement(B))) → 𝟘)). (let asT:(((z_1 ∈ B) → 𝟘) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ B) → 𝟘) → 𝟘)) = (λ(h_15:set(z_1)). (λ(h_16:((z_1 ∈ B) → 𝟘)). (let asT:((z_1 ∈ Complement(B)) → 𝟘) = (λ(h_12:(z_1 ∈ Complement(B))). (let asT:((z_1 ∈ (Complement(A) ∪ Complement(B))) → 𝟘) = h_11 in asT let asT:(z_1 ∈ (Complement(A) ∪ Complement(B))) = (thm_a07((z_1 ∈ Complement(A)), (z_1 ∈ Complement(B))) h_12) in asT)) in asT let asT:(z_1 ∈ Complement(B)) = let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = ⟨h_15, h_16⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = h_2 in asT)) in asT let asT:((z_1 ∈ B) → 𝟘) = (λ(h_17:(z_1 ∈ B)). (let asT:(((z_1 ∈ A) → 𝟘) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) → 𝟘) → 𝟘)) = (λ(h_13:set(z_1)). (λ(h_14:((z_1 ∈ A) → 𝟘)). (let asT:((z_1 ∈ Complement(A)) → 𝟘) = (λ(h_12:(z_1 ∈ Complement(A))). (let asT:((z_1 ∈ (Complement(A) ∪ Complement(B))) → 𝟘) = h_11 in asT let asT:(z_1 ∈ (Complement(A) ∪ Complement(B))) = (thm_a06((z_1 ∈ Complement(A)), (z_1 ∈ Complement(B))) h_12) in asT)) in asT let asT:(z_1 ∈ Complement(A)) = let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = ⟨h_13, h_14⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = h_2 in asT)) in asT let asT:((z_1 ∈ A) → 𝟘) = (λ(h_18:(z_1 ∈ A)). (let asT:((z_1 ∈ B) → 𝟘) = (let asT:((z_1 ∈ A) → ((z_1 ∈ B) → 𝟘)) = (λ(h_3:(z_1 ∈ A)). (λ(h_4:(z_1 ∈ B)). (let asT:((z_1 ∈ (A ∩ B)) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ (A ∩ B)) = let asT:((z_1 ∈ A) × (z_1 ∈ B)) = ⟨h_3, h_4⟩ in asT in asT))) in asT h_18) in asT h_17)) in asT)) in asT)))) in asT, let asT:((z_1 ∈ (Complement(A) ∪ Complement(B))) → (z_1 ∈ Complement((A ∩ B)))) = (λ(h_19:(z_1 ∈ (Complement(A) ∪ Complement(B)))). (((let asT:Π(C:Prop), (((z_1 ∈ Complement(A)) → C) → (((z_1 ∈ Complement(B)) → C) → C)) = h_19 in asT (z_1 ∈ Complement((A ∩ B)))) (λ(h_20:(z_1 ∈ Complement(A))). let asT:(z_1 ∈ Complement((A ∩ B))) = let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = h_20 in asT), let asT:((z_1 ∈ (A ∩ B)) → 𝟘) = (λ(h_22:(z_1 ∈ (A ∩ B))). (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ A) → 𝟘)) = h_20 in asT) in asT fst(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_22 in asT))) in asT⟩ in asT in asT)) (λ(h_21:(z_1 ∈ Complement(B))). let asT:(z_1 ∈ Complement((A ∩ B))) = let asT:(set(z_1) × ((z_1 ∈ (A ∩ B)) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = h_21 in asT), let asT:((z_1 ∈ (A ∩ B)) → 𝟘) = (λ(h_23:(z_1 ∈ (A ∩ B))). (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = h_21 in asT) in asT snd(let asT:((z_1 ∈ A) × (z_1 ∈ B)) = h_23 in asT))) in asT⟩ in asT in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-312 `thm_complement_emptyset` (Derived)

- **Identifier:** `thm_complement_emptyset` (`NBG-312`, kind: `Derived`)
- **Statement (Unicode):** `(Complement(∅) = V)`
- **Statement (ASCII):** `(Complement(EmptySet) = V)`
- **Proof Term:** `(axm_extensionality(Complement(∅), V) let asT:Π(z:Class), ((z ∈ Complement(∅)) ↔ (z ∈ V)) = let asT:Π(z:Class), ((z ∈ Complement(∅)) ↔ (z ∈ V)) = (λ(z_1:Class). let asT:((z_1 ∈ Complement(∅)) ↔ (z_1 ∈ V)) = let asT:(((z_1 ∈ Complement(∅)) → (z_1 ∈ V)) × ((z_1 ∈ V) → (z_1 ∈ Complement(∅)))) = ⟨let asT:((z_1 ∈ Complement(∅)) → (z_1 ∈ V)) = (λ(h_2:(z_1 ∈ Complement(∅))). let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ ∅) → 𝟘)) = h_2 in asT), (λ(P:Prop). (λ(h:P). h))⟩ in asT in asT) in asT, let asT:((z_1 ∈ V) → (z_1 ∈ Complement(∅))) = (λ(h_5:(z_1 ∈ V)). let asT:(z_1 ∈ Complement(∅)) = let asT:(set(z_1) × ((z_1 ∈ ∅) → 𝟘)) = ⟨fst(let asT:(set(z_1) × 𝟙) = h_5 in asT), let asT:((z_1 ∈ ∅) → 𝟘) = (λ(h_6:(z_1 ∈ ∅)). snd(let asT:(set(z_1) × 𝟘) = h_6 in asT)) in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-313 `thm_complement_universal_class` (Derived)

- **Identifier:** `thm_complement_universal_class` (`NBG-313`, kind: `Derived`)
- **Statement (Unicode):** `(Complement(V) = ∅)`
- **Statement (ASCII):** `(Complement(V) = EmptySet)`
- **Proof Term:** `(axm_extensionality(Complement(V), ∅) let asT:Π(z:Class), ((z ∈ Complement(V)) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ Complement(V)) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ Complement(V)) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ Complement(V)) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ Complement(V)))) = ⟨let asT:((z_1 ∈ Complement(V)) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ Complement(V))). let asT:(z_1 ∈ ∅) = let asT:(set(z_1) × 𝟘) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ V) → 𝟘)) = h_2 in asT), (let asT:(𝟙 → 𝟘) = (let asT:(set(z_1) → (𝟙 → 𝟘)) = (λ(h_3:set(z_1)). (λ(h_4:𝟙). (let asT:((z_1 ∈ V) → 𝟘) = snd(let asT:(set(z_1) × ((z_1 ∈ V) → 𝟘)) = h_2 in asT) in asT let asT:(z_1 ∈ V) = let asT:(set(z_1) × 𝟙) = ⟨h_3, h_4⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ V) → 𝟘)) = h_2 in asT)) in asT (λ(P:Prop). (λ(h:P). h)))⟩ in asT in asT) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ Complement(V))) = (λ(h_5:(z_1 ∈ ∅)). false_elim((z_1 ∈ Complement(V)), snd(let asT:(set(z_1) × 𝟘) = h_5 in asT))) in asT⟩ in asT in asT) in asT in asT)`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-314 `thm_difference_as_inter` (Derived)

- **Identifier:** `thm_difference_as_inter` (`NBG-314`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), (Difference(A, B) = (A ∩ Complement(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), (Difference(A, B) = (A n* Complement(B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality(Difference(A, B), (A ∩ Complement(B))) let asT:Π(z:Class), ((z ∈ Difference(A, B)) ↔ (z ∈ (A ∩ Complement(B)))) = let asT:Π(z:Class), ((z ∈ Difference(A, B)) ↔ (z ∈ (A ∩ Complement(B)))) = (λ(z_1:Class). let asT:((z_1 ∈ Difference(A, B)) ↔ (z_1 ∈ (A ∩ Complement(B)))) = let asT:(((z_1 ∈ Difference(A, B)) → (z_1 ∈ (A ∩ Complement(B)))) × ((z_1 ∈ (A ∩ Complement(B))) → (z_1 ∈ Difference(A, B)))) = ⟨let asT:((z_1 ∈ Difference(A, B)) → (z_1 ∈ (A ∩ Complement(B)))) = (λ(h_2:(z_1 ∈ Difference(A, B))). let asT:(z_1 ∈ (A ∩ Complement(B))) = let asT:((z_1 ∈ A) × (z_1 ∈ Complement(B))) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_2 in asT) in asT), let asT:(z_1 ∈ Complement(B)) = let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_2 in asT), snd(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_2 in asT) in asT)⟩ in asT in asT⟩ in asT in asT) in asT, let asT:((z_1 ∈ (A ∩ Complement(B))) → (z_1 ∈ Difference(A, B))) = (λ(h_3:(z_1 ∈ (A ∩ Complement(B)))). let asT:(z_1 ∈ Difference(A, B)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(B))) = h_3 in asT) in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(B))) = h_3 in asT), snd(let asT:(set(z_1) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:((z_1 ∈ A) × (z_1 ∈ Complement(B))) = h_3 in asT) in asT)⟩ in asT in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-315 `thm_difference_self` (Derived)

- **Identifier:** `thm_difference_self` (`NBG-315`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (Difference(A, A) = ∅)`
- **Statement (ASCII):** `Pi(A:Class), (Difference(A, A) = EmptySet)`
- **Proof Term:** `(λ(A:Class). (axm_extensionality(Difference(A, A), ∅) let asT:Π(z:Class), ((z ∈ Difference(A, A)) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ Difference(A, A)) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ Difference(A, A)) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ Difference(A, A)) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ Difference(A, A)))) = ⟨let asT:((z_1 ∈ Difference(A, A)) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ Difference(A, A))). false_elim((z_1 ∈ ∅), (let asT:((z_1 ∈ A) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ A) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ A) → 𝟘))) = h_2 in asT) in asT) in asT fst(let asT:((z_1 ∈ A) × ((z_1 ∈ A) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ A) → 𝟘))) = h_2 in asT) in asT)))) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ Difference(A, A))) = (λ(h_3:(z_1 ∈ ∅)). false_elim((z_1 ∈ Difference(A, A)), snd(let asT:(set(z_1) × 𝟘) = h_3 in asT))) in asT⟩ in asT in asT) in asT in asT))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-316 `thm_difference_union` (Derived)

- **Identifier:** `thm_difference_union` (`NBG-316`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (Difference(A, (B ∪ C)) = (Difference(A, B) ∩ Difference(A, C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (Difference(A, (B u+ C)) = (Difference(A, B) n* Difference(A, C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality(Difference(A, (B ∪ C)), (Difference(A, B) ∩ Difference(A, C))) let asT:Π(z:Class), ((z ∈ Difference(A, (B ∪ C))) ↔ (z ∈ (Difference(A, B) ∩ Difference(A, C)))) = let asT:Π(z:Class), ((z ∈ Difference(A, (B ∪ C))) ↔ (z ∈ (Difference(A, B) ∩ Difference(A, C)))) = (λ(z_1:Class). let asT:((z_1 ∈ Difference(A, (B ∪ C))) ↔ (z_1 ∈ (Difference(A, B) ∩ Difference(A, C)))) = let asT:(((z_1 ∈ Difference(A, (B ∪ C))) → (z_1 ∈ (Difference(A, B) ∩ Difference(A, C)))) × ((z_1 ∈ (Difference(A, B) ∩ Difference(A, C))) → (z_1 ∈ Difference(A, (B ∪ C))))) = ⟨let asT:((z_1 ∈ Difference(A, (B ∪ C))) → (z_1 ∈ (Difference(A, B) ∩ Difference(A, C)))) = (λ(h_2:(z_1 ∈ Difference(A, (B ∪ C)))). let asT:(z_1 ∈ (Difference(A, B) ∩ Difference(A, C))) = let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = ⟨let asT:(z_1 ∈ Difference(A, B)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT) in asT), (λ(h_3:(z_1 ∈ B)). (let asT:((z_1 ∈ (B ∪ C)) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT) in asT) in asT let asT:(z_1 ∈ (B ∪ C)) = (thm_a06((z_1 ∈ B), (z_1 ∈ C)) h_3) in asT))⟩ in asT in asT⟩ in asT in asT, let asT:(z_1 ∈ Difference(A, C)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT) in asT), (λ(h_3:(z_1 ∈ C)). (let asT:((z_1 ∈ (B ∪ C)) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = h_2 in asT) in asT) in asT let asT:(z_1 ∈ (B ∪ C)) = (thm_a07((z_1 ∈ B), (z_1 ∈ C)) h_3) in asT))⟩ in asT in asT⟩ in asT in asT⟩ in asT in asT) in asT, let asT:((z_1 ∈ (Difference(A, B) ∩ Difference(A, C))) → (z_1 ∈ Difference(A, (B ∪ C)))) = (λ(h_4:(z_1 ∈ (Difference(A, B) ∩ Difference(A, C)))). let asT:(z_1 ∈ Difference(A, (B ∪ C))) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = snd(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = h_4 in asT) in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∪ C)) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = snd(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = h_4 in asT) in asT) in asT), let asT:((z_1 ∈ (B ∪ C)) → 𝟘) = (λ(h_5:(z_1 ∈ (B ∪ C))). (((let asT:Π(C1:Prop), (((z_1 ∈ B) → C1) → (((z_1 ∈ C) → C1) → C1)) = h_5 in asT 𝟘) (λ(h_6:(z_1 ∈ B)). (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = fst(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = h_4 in asT) in asT) in asT) in asT h_6))) (λ(h_7:(z_1 ∈ C)). (let asT:((z_1 ∈ C) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = snd(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ Difference(A, C))) = h_4 in asT) in asT) in asT) in asT h_7)))) in asT⟩ in asT in asT⟩ in asT in asT) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-317 `thm_difference_inter` (Derived)

- **Identifier:** `thm_difference_inter` (`NBG-317`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (Difference(A, (B ∩ C)) = (Difference(A, B) ∪ Difference(A, C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (Difference(A, (B n* C)) = (Difference(A, B) u+ Difference(A, C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (axm_extensionality(Difference(A, (B ∩ C)), (Difference(A, B) ∪ Difference(A, C))) let asT:Π(z:Class), ((z ∈ Difference(A, (B ∩ C))) ↔ (z ∈ (Difference(A, B) ∪ Difference(A, C)))) = let asT:Π(z:Class), ((z ∈ Difference(A, (B ∩ C))) ↔ (z ∈ (Difference(A, B) ∪ Difference(A, C)))) = (λ(z_1:Class). let asT:((z_1 ∈ Difference(A, (B ∩ C))) ↔ (z_1 ∈ (Difference(A, B) ∪ Difference(A, C)))) = let asT:(((z_1 ∈ Difference(A, (B ∩ C))) → (z_1 ∈ (Difference(A, B) ∪ Difference(A, C)))) × ((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → (z_1 ∈ Difference(A, (B ∩ C))))) = ⟨let asT:((z_1 ∈ Difference(A, (B ∩ C))) → (z_1 ∈ (Difference(A, B) ∪ Difference(A, C)))) = (λ(h_2:(z_1 ∈ Difference(A, (B ∩ C)))). pst_dneg_elim((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))), (λ(h_11:((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → 𝟘)). (let asT:(((z_1 ∈ C) → 𝟘) → 𝟘) = (let asT:((z_1 ∈ A) → (((z_1 ∈ C) → 𝟘) → 𝟘)) = (λ(h_19:(z_1 ∈ A)). (λ(h_20:((z_1 ∈ C) → 𝟘)). (let asT:(((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) → 𝟘)) = (λ(h_17:set(z_1)). (λ(h_18:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))). (let asT:((z_1 ∈ Difference(A, C)) → 𝟘) = (λ(h_12:(z_1 ∈ Difference(A, C))). (let asT:((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → 𝟘) = h_11 in asT let asT:(z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) = (thm_a07((z_1 ∈ Difference(A, B)), (z_1 ∈ Difference(A, C))) h_12) in asT)) in asT let asT:(z_1 ∈ Difference(A, C)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = ⟨h_17, h_18⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT)) in asT let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = ⟨h_19, h_20⟩ in asT in asT))) in asT fst(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT) in asT)) in asT let asT:((z_1 ∈ C) → 𝟘) = (λ(h_21:(z_1 ∈ C)). (let asT:(((z_1 ∈ B) → 𝟘) → 𝟘) = (let asT:((z_1 ∈ A) → (((z_1 ∈ B) → 𝟘) → 𝟘)) = (λ(h_15:(z_1 ∈ A)). (λ(h_16:((z_1 ∈ B) → 𝟘)). (let asT:(((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) → 𝟘)) = (λ(h_13:set(z_1)). (λ(h_14:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))). (let asT:((z_1 ∈ Difference(A, B)) → 𝟘) = (λ(h_12:(z_1 ∈ Difference(A, B))). (let asT:((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → 𝟘) = h_11 in asT let asT:(z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) = (thm_a06((z_1 ∈ Difference(A, B)), (z_1 ∈ Difference(A, C))) h_12) in asT)) in asT let asT:(z_1 ∈ Difference(A, B)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = ⟨h_13, h_14⟩ in asT in asT))) in asT fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT)) in asT let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = ⟨h_15, h_16⟩ in asT in asT))) in asT fst(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT) in asT)) in asT let asT:((z_1 ∈ B) → 𝟘) = (λ(h_22:(z_1 ∈ B)). (let asT:((z_1 ∈ C) → 𝟘) = (let asT:((z_1 ∈ B) → ((z_1 ∈ C) → 𝟘)) = (λ(h_3:(z_1 ∈ B)). (λ(h_4:(z_1 ∈ C)). (let asT:((z_1 ∈ (B ∩ C)) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = h_2 in asT) in asT) in asT let asT:(z_1 ∈ (B ∩ C)) = let asT:((z_1 ∈ B) × (z_1 ∈ C)) = ⟨h_3, h_4⟩ in asT in asT))) in asT h_22) in asT h_21)) in asT)) in asT)))) in asT, let asT:((z_1 ∈ (Difference(A, B) ∪ Difference(A, C))) → (z_1 ∈ Difference(A, (B ∩ C)))) = (λ(h_23:(z_1 ∈ (Difference(A, B) ∪ Difference(A, C)))). (((let asT:Π(C1:Prop), (((z_1 ∈ Difference(A, B)) → C1) → (((z_1 ∈ Difference(A, C)) → C1) → C1)) = h_23 in asT (z_1 ∈ Difference(A, (B ∩ C)))) (λ(h_24:(z_1 ∈ Difference(A, B))). let asT:(z_1 ∈ Difference(A, (B ∩ C))) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_24 in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_24 in asT) in asT), let asT:((z_1 ∈ (B ∩ C)) → 𝟘) = (λ(h_26:(z_1 ∈ (B ∩ C))). (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_24 in asT) in asT) in asT fst(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = h_26 in asT))) in asT⟩ in asT in asT⟩ in asT in asT)) (λ(h_25:(z_1 ∈ Difference(A, C))). let asT:(z_1 ∈ Difference(A, (B ∩ C))) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘))) = ⟨fst(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = h_25 in asT), let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ (B ∩ C)) → 𝟘)) = ⟨fst(let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = h_25 in asT) in asT), let asT:((z_1 ∈ (B ∩ C)) → 𝟘) = (λ(h_27:(z_1 ∈ (B ∩ C))). (let asT:((z_1 ∈ C) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ C) → 𝟘))) = h_25 in asT) in asT) in asT snd(let asT:((z_1 ∈ B) × (z_1 ∈ C)) = h_27 in asT))) in asT⟩ in asT in asT⟩ in asT in asT))) in asT⟩ in asT in asT) in asT in asT))))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-318 `thm_union_difference` (Derived)

- **Identifier:** `thm_union_difference` (`NBG-318`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((Difference(A, B) ∪ B) = (A ∪ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((Difference(A, B) u+ B) = (A u+ B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((Difference(A, B) ∪ B), (A ∪ B)) let asT:Π(z:Class), ((z ∈ (Difference(A, B) ∪ B)) ↔ (z ∈ (A ∪ B))) = let asT:Π(z:Class), ((z ∈ (Difference(A, B) ∪ B)) ↔ (z ∈ (A ∪ B))) = (λ(z_1:Class). let asT:((z_1 ∈ (Difference(A, B) ∪ B)) ↔ (z_1 ∈ (A ∪ B))) = let asT:(((z_1 ∈ (Difference(A, B) ∪ B)) → (z_1 ∈ (A ∪ B))) × ((z_1 ∈ (A ∪ B)) → (z_1 ∈ (Difference(A, B) ∪ B)))) = ⟨let asT:((z_1 ∈ (Difference(A, B) ∪ B)) → (z_1 ∈ (A ∪ B))) = (λ(h_2:(z_1 ∈ (Difference(A, B) ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ Difference(A, B)) → C) → (((z_1 ∈ B) → C) → C)) = h_2 in asT (z_1 ∈ (A ∪ B))) (λ(h_3:(z_1 ∈ Difference(A, B))). let asT:(z_1 ∈ (A ∪ B)) = (thm_a06((z_1 ∈ A), (z_1 ∈ B)) fst(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = h_3 in asT) in asT)) in asT)) (λ(h_4:(z_1 ∈ B)). let asT:(z_1 ∈ (A ∪ B)) = (thm_a07((z_1 ∈ A), (z_1 ∈ B)) h_4) in asT))) in asT, let asT:((z_1 ∈ (A ∪ B)) → (z_1 ∈ (Difference(A, B) ∪ B))) = (λ(h_7:(z_1 ∈ (A ∪ B))). (((let asT:Π(C:Prop), (((z_1 ∈ A) → C) → (((z_1 ∈ B) → C) → C)) = h_7 in asT (z_1 ∈ (Difference(A, B) ∪ B))) (λ(h_8:(z_1 ∈ A)). pst_dneg_elim((z_1 ∈ (Difference(A, B) ∪ B)), (λ(h_13:((z_1 ∈ (Difference(A, B) ∪ B)) → 𝟘)). (let asT:(((z_1 ∈ B) → 𝟘) → 𝟘) = (let asT:((z_1 ∈ A) → (((z_1 ∈ B) → 𝟘) → 𝟘)) = (λ(h_17:(z_1 ∈ A)). (λ(h_18:((z_1 ∈ B) → 𝟘)). (let asT:(((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) → 𝟘) = (let asT:(set(z_1) → (((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) → 𝟘)) = (λ(h_15:set(z_1)). (λ(h_16:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))). (let asT:((z_1 ∈ Difference(A, B)) → 𝟘) = (λ(h_14:(z_1 ∈ Difference(A, B))). (let asT:((z_1 ∈ (Difference(A, B) ∪ B)) → 𝟘) = h_13 in asT let asT:(z_1 ∈ (Difference(A, B) ∪ B)) = (thm_a06((z_1 ∈ Difference(A, B)), (z_1 ∈ B)) h_14) in asT)) in asT let asT:(z_1 ∈ Difference(A, B)) = let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = ⟨h_15, h_16⟩ in asT in asT))) in asT (thm_member_is_set(z_1, A) h_8)) in asT let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = ⟨h_17, h_18⟩ in asT in asT))) in asT h_8) in asT (λ(h_14:(z_1 ∈ B)). (let asT:((z_1 ∈ (Difference(A, B) ∪ B)) → 𝟘) = h_13 in asT let asT:(z_1 ∈ (Difference(A, B) ∪ B)) = (thm_a07((z_1 ∈ Difference(A, B)), (z_1 ∈ B)) h_14) in asT))))))) (λ(h_9:(z_1 ∈ B)). let asT:(z_1 ∈ (Difference(A, B) ∪ B)) = (thm_a07((z_1 ∈ Difference(A, B)), (z_1 ∈ B)) h_9) in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim`
- **Definitions Used:** `(none)`

### NBG-319 `thm_inter_difference_disjoint` (Derived)

- **Identifier:** `thm_inter_difference_disjoint` (`NBG-319`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((Difference(A, B) ∩ B) = ∅)`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((Difference(A, B) n* B) = EmptySet)`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality((Difference(A, B) ∩ B), ∅) let asT:Π(z:Class), ((z ∈ (Difference(A, B) ∩ B)) ↔ (z ∈ ∅)) = let asT:Π(z:Class), ((z ∈ (Difference(A, B) ∩ B)) ↔ (z ∈ ∅)) = (λ(z_1:Class). let asT:((z_1 ∈ (Difference(A, B) ∩ B)) ↔ (z_1 ∈ ∅)) = let asT:(((z_1 ∈ (Difference(A, B) ∩ B)) → (z_1 ∈ ∅)) × ((z_1 ∈ ∅) → (z_1 ∈ (Difference(A, B) ∩ B)))) = ⟨let asT:((z_1 ∈ (Difference(A, B) ∩ B)) → (z_1 ∈ ∅)) = (λ(h_2:(z_1 ∈ (Difference(A, B) ∩ B))). false_elim((z_1 ∈ ∅), (let asT:((z_1 ∈ B) → 𝟘) = snd(let asT:((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘)) = snd(let asT:(set(z_1) × ((z_1 ∈ A) × ((z_1 ∈ B) → 𝟘))) = fst(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ B)) = h_2 in asT) in asT) in asT) in asT snd(let asT:((z_1 ∈ Difference(A, B)) × (z_1 ∈ B)) = h_2 in asT)))) in asT, let asT:((z_1 ∈ ∅) → (z_1 ∈ (Difference(A, B) ∩ B))) = (λ(h_3:(z_1 ∈ ∅)). false_elim((z_1 ∈ (Difference(A, B) ∩ B)), snd(let asT:(set(z_1) × 𝟘) = h_3 in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-320 `thm_upair_comm` (Derived)

- **Identifier:** `thm_upair_comm` (`NBG-320`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ({A, B} = {B, A})`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ({A, B} = {B, A})`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (axm_extensionality({A, B}, {B, A}) let asT:Π(z:Class), ((z ∈ {A, B}) ↔ (z ∈ {B, A})) = let asT:Π(z:Class), ((z ∈ {A, B}) ↔ (z ∈ {B, A})) = (λ(z_1:Class). let asT:((z_1 ∈ {A, B}) ↔ (z_1 ∈ {B, A})) = let asT:(((z_1 ∈ {A, B}) → (z_1 ∈ {B, A})) × ((z_1 ∈ {B, A}) → (z_1 ∈ {A, B}))) = ⟨let asT:((z_1 ∈ {A, B}) → (z_1 ∈ {B, A})) = (λ(h_2:(z_1 ∈ {A, B})). (((let asT:Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)) = snd(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = h_2 in asT) in asT (z_1 ∈ {B, A})) (λ(h_3:(z_1 = A)). let asT:(z_1 ∈ {B, A}) = let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = ⟨fst(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = h_2 in asT), let asT:Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)) = (thm_a07((z_1 = B), (z_1 = A)) h_3) in asT⟩ in asT in asT)) (λ(h_4:(z_1 = B)). let asT:(z_1 ∈ {B, A}) = let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = ⟨fst(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = h_2 in asT), let asT:Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)) = (thm_a06((z_1 = B), (z_1 = A)) h_4) in asT⟩ in asT in asT))) in asT, let asT:((z_1 ∈ {B, A}) → (z_1 ∈ {A, B})) = (λ(h_7:(z_1 ∈ {B, A})). (((let asT:Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)) = snd(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = h_7 in asT) in asT (z_1 ∈ {A, B})) (λ(h_8:(z_1 = B)). let asT:(z_1 ∈ {A, B}) = let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = ⟨fst(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = h_7 in asT), let asT:Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)) = (thm_a07((z_1 = A), (z_1 = B)) h_8) in asT⟩ in asT in asT)) (λ(h_9:(z_1 = A)). let asT:(z_1 ∈ {A, B}) = let asT:(set(z_1) × (Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)))) = ⟨fst(let asT:(set(z_1) × (Π(C:Prop), (((z_1 = B) → C) → (((z_1 = A) → C) → C)))) = h_7 in asT), let asT:Π(C:Prop), (((z_1 = A) → C) → (((z_1 = B) → C) → C)) = (thm_a06((z_1 = A), (z_1 = B)) h_9) in asT⟩ in asT in asT))) in asT⟩ in asT in asT) in asT in asT)))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-321 `thm_subset_inter` (Derived)

- **Identifier:** `thm_subset_inter` (`NBG-321`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((C ⊆ (A ∩ B)) ↔ ((C ⊆ A) × (C ⊆ B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((C c= (A n* B)) <-> ((C c= A) * (C c= B)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((C ⊆ (A ∩ B)) ↔ ((C ⊆ A) × (C ⊆ B))) = let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((C ⊆ (A ∩ B)) ↔ ((C ⊆ A) × (C ⊆ B))) = (λ(A_1:Class). let asT:Π(B:Class), Π(C:Class), ((C ⊆ (A_1 ∩ B)) ↔ ((C ⊆ A_1) × (C ⊆ B))) = (λ(B_2:Class). let asT:Π(C:Class), ((C ⊆ (A_1 ∩ B_2)) ↔ ((C ⊆ A_1) × (C ⊆ B_2))) = (λ(C_3:Class). let asT:((C_3 ⊆ (A_1 ∩ B_2)) ↔ ((C_3 ⊆ A_1) × (C_3 ⊆ B_2))) = let asT:(((C_3 ⊆ (A_1 ∩ B_2)) → ((C_3 ⊆ A_1) × (C_3 ⊆ B_2))) × (((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) → (C_3 ⊆ (A_1 ∩ B_2)))) = ⟨let asT:((C_3 ⊆ (A_1 ∩ B_2)) → ((C_3 ⊆ A_1) × (C_3 ⊆ B_2))) = (λ(h_4:(C_3 ⊆ (A_1 ∩ B_2))). let asT:((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) = let asT:((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) = ⟨let asT:(C_3 ⊆ A_1) = (λ(z_5:Class). let asT:((z_5 ∈ C_3) → (z_5 ∈ A_1)) = (λ(h_6:(z_5 ∈ C_3)). fst(let asT:((z_5 ∈ A_1) × (z_5 ∈ B_2)) = (let asT:((z_5 ∈ C_3) → (z_5 ∈ (A_1 ∩ B_2))) = (let asT:∀(z∈C_3)((z ∈ (A_1 ∩ B_2))) = h_4 in asT z_5) in asT h_6) in asT)) in asT) in asT, let asT:(C_3 ⊆ B_2) = (λ(z_7:Class). let asT:((z_7 ∈ C_3) → (z_7 ∈ B_2)) = (λ(h_8:(z_7 ∈ C_3)). snd(let asT:((z_7 ∈ A_1) × (z_7 ∈ B_2)) = (let asT:((z_7 ∈ C_3) → (z_7 ∈ (A_1 ∩ B_2))) = (let asT:∀(z∈C_3)((z ∈ (A_1 ∩ B_2))) = h_4 in asT z_7) in asT h_8) in asT)) in asT) in asT⟩ in asT in asT) in asT, let asT:(((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) → (C_3 ⊆ (A_1 ∩ B_2))) = (λ(h_9:((C_3 ⊆ A_1) × (C_3 ⊆ B_2))). let asT:(C_3 ⊆ (A_1 ∩ B_2)) = (λ(z_10:Class). let asT:((z_10 ∈ C_3) → (z_10 ∈ (A_1 ∩ B_2))) = (λ(h_11:(z_10 ∈ C_3)). let asT:(z_10 ∈ (A_1 ∩ B_2)) = let asT:((z_10 ∈ A_1) × (z_10 ∈ B_2)) = ⟨(let asT:((z_10 ∈ C_3) → (z_10 ∈ A_1)) = (let asT:∀(z∈C_3)((z ∈ A_1)) = fst(let asT:((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) = h_9 in asT) in asT z_10) in asT h_11), (let asT:((z_10 ∈ C_3) → (z_10 ∈ B_2)) = (let asT:∀(z∈C_3)((z ∈ B_2)) = snd(let asT:((C_3 ⊆ A_1) × (C_3 ⊆ B_2)) = h_9 in asT) in asT z_10) in asT h_11)⟩ in asT in asT) in asT) in asT) in asT⟩ in asT in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-322 `thm_union_subset` (Derived)

- **Identifier:** `thm_union_subset` (`NBG-322`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), (((A ∪ B) ⊆ C) ↔ ((A ⊆ C) × (B ⊆ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), (((A u+ B) c= C) <-> ((A c= C) * (B c= C)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), Π(C:Class), (((A ∪ B) ⊆ C) ↔ ((A ⊆ C) × (B ⊆ C))) = let asT:Π(A:Class), Π(B:Class), Π(C:Class), (((A ∪ B) ⊆ C) ↔ ((A ⊆ C) × (B ⊆ C))) = (λ(A_1:Class). let asT:Π(B:Class), Π(C:Class), (((A_1 ∪ B) ⊆ C) ↔ ((A_1 ⊆ C) × (B ⊆ C))) = (λ(B_2:Class). let asT:Π(C:Class), (((A_1 ∪ B_2) ⊆ C) ↔ ((A_1 ⊆ C) × (B_2 ⊆ C))) = (λ(C_3:Class). let asT:(((A_1 ∪ B_2) ⊆ C_3) ↔ ((A_1 ⊆ C_3) × (B_2 ⊆ C_3))) = let asT:((((A_1 ∪ B_2) ⊆ C_3) → ((A_1 ⊆ C_3) × (B_2 ⊆ C_3))) × (((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) → ((A_1 ∪ B_2) ⊆ C_3))) = ⟨let asT:(((A_1 ∪ B_2) ⊆ C_3) → ((A_1 ⊆ C_3) × (B_2 ⊆ C_3))) = (λ(h_4:((A_1 ∪ B_2) ⊆ C_3)). let asT:((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) = let asT:((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) = ⟨let asT:(A_1 ⊆ C_3) = (λ(z_5:Class). let asT:((z_5 ∈ A_1) → (z_5 ∈ C_3)) = (λ(h_6:(z_5 ∈ A_1)). (let asT:((z_5 ∈ A_1) → (z_5 ∈ C_3)) = (λ(h_7:(z_5 ∈ A_1)). (let asT:((z_5 ∈ (A_1 ∪ B_2)) → (z_5 ∈ C_3)) = (let asT:∀(z∈(A_1 ∪ B_2))((z ∈ C_3)) = h_4 in asT z_5) in asT let asT:(z_5 ∈ (A_1 ∪ B_2)) = (thm_a06((z_5 ∈ A_1), (z_5 ∈ B_2)) h_7) in asT)) in asT h_6)) in asT) in asT, let asT:(B_2 ⊆ C_3) = (λ(z_8:Class). let asT:((z_8 ∈ B_2) → (z_8 ∈ C_3)) = (λ(h_9:(z_8 ∈ B_2)). (let asT:((z_8 ∈ B_2) → (z_8 ∈ C_3)) = (λ(h_10:(z_8 ∈ B_2)). (let asT:((z_8 ∈ (A_1 ∪ B_2)) → (z_8 ∈ C_3)) = (let asT:∀(z∈(A_1 ∪ B_2))((z ∈ C_3)) = h_4 in asT z_8) in asT let asT:(z_8 ∈ (A_1 ∪ B_2)) = (thm_a07((z_8 ∈ A_1), (z_8 ∈ B_2)) h_10) in asT)) in asT h_9)) in asT) in asT⟩ in asT in asT) in asT, let asT:(((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) → ((A_1 ∪ B_2) ⊆ C_3)) = (λ(h_11:((A_1 ⊆ C_3) × (B_2 ⊆ C_3))). let asT:((A_1 ∪ B_2) ⊆ C_3) = (λ(z_12:Class). let asT:((z_12 ∈ (A_1 ∪ B_2)) → (z_12 ∈ C_3)) = (λ(h_13:(z_12 ∈ (A_1 ∪ B_2))). (((let asT:Π(C:Prop), (((z_12 ∈ A_1) → C) → (((z_12 ∈ B_2) → C) → C)) = h_13 in asT (z_12 ∈ C_3)) (λ(h_14:(z_12 ∈ A_1)). (let asT:((z_12 ∈ A_1) → (z_12 ∈ C_3)) = (let asT:∀(z∈A_1)((z ∈ C_3)) = fst(let asT:((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) = h_11 in asT) in asT z_12) in asT h_14))) (λ(h_15:(z_12 ∈ B_2)). (let asT:((z_12 ∈ B_2) → (z_12 ∈ C_3)) = (let asT:∀(z∈B_2)((z ∈ C_3)) = snd(let asT:((A_1 ⊆ C_3) × (B_2 ⊆ C_3)) = h_11 in asT) in asT z_12) in asT h_15)))) in asT) in asT) in asT⟩ in asT in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-323 `thm_inter_monotone` (Derived)

- **Identifier:** `thm_inter_monotone` (`NBG-323`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∩ C) ⊆ (B ∩ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A c= B) -> ((A n* C) c= (B n* C)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∩ C) ⊆ (B ∩ C))) = let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∩ C) ⊆ (B ∩ C))) = (λ(A_1:Class). let asT:Π(B:Class), Π(C:Class), ((A_1 ⊆ B) → ((A_1 ∩ C) ⊆ (B ∩ C))) = (λ(B_2:Class). let asT:Π(C:Class), ((A_1 ⊆ B_2) → ((A_1 ∩ C) ⊆ (B_2 ∩ C))) = (λ(C_3:Class). let asT:((A_1 ⊆ B_2) → ((A_1 ∩ C_3) ⊆ (B_2 ∩ C_3))) = (λ(h_4:(A_1 ⊆ B_2)). let asT:((A_1 ∩ C_3) ⊆ (B_2 ∩ C_3)) = (λ(z_5:Class). let asT:((z_5 ∈ (A_1 ∩ C_3)) → (z_5 ∈ (B_2 ∩ C_3))) = (λ(h_6:(z_5 ∈ (A_1 ∩ C_3))). let asT:(z_5 ∈ (B_2 ∩ C_3)) = let asT:((z_5 ∈ B_2) × (z_5 ∈ C_3)) = ⟨(let asT:((z_5 ∈ A_1) → (z_5 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_4 in asT z_5) in asT fst(let asT:((z_5 ∈ A_1) × (z_5 ∈ C_3)) = h_6 in asT)), snd(let asT:((z_5 ∈ A_1) × (z_5 ∈ C_3)) = h_6 in asT)⟩ in asT in asT) in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-324 `thm_union_monotone` (Derived)

- **Identifier:** `thm_union_monotone` (`NBG-324`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∪ C) ⊆ (B ∪ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A c= B) -> ((A u+ C) c= (B u+ C)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∪ C) ⊆ (B ∪ C))) = let asT:Π(A:Class), Π(B:Class), Π(C:Class), ((A ⊆ B) → ((A ∪ C) ⊆ (B ∪ C))) = (λ(A_1:Class). let asT:Π(B:Class), Π(C:Class), ((A_1 ⊆ B) → ((A_1 ∪ C) ⊆ (B ∪ C))) = (λ(B_2:Class). let asT:Π(C:Class), ((A_1 ⊆ B_2) → ((A_1 ∪ C) ⊆ (B_2 ∪ C))) = (λ(C_3:Class). let asT:((A_1 ⊆ B_2) → ((A_1 ∪ C_3) ⊆ (B_2 ∪ C_3))) = (λ(h_4:(A_1 ⊆ B_2)). let asT:((A_1 ∪ C_3) ⊆ (B_2 ∪ C_3)) = (λ(z_5:Class). let asT:((z_5 ∈ (A_1 ∪ C_3)) → (z_5 ∈ (B_2 ∪ C_3))) = (λ(h_6:(z_5 ∈ (A_1 ∪ C_3))). (((let asT:Π(C:Prop), (((z_5 ∈ A_1) → C) → (((z_5 ∈ C_3) → C) → C)) = h_6 in asT (z_5 ∈ (B_2 ∪ C_3))) (λ(h_7:(z_5 ∈ A_1)). let asT:(z_5 ∈ (B_2 ∪ C_3)) = (thm_a06((z_5 ∈ B_2), (z_5 ∈ C_3)) (let asT:((z_5 ∈ A_1) → (z_5 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_4 in asT z_5) in asT h_7)) in asT)) (λ(h_8:(z_5 ∈ C_3)). let asT:(z_5 ∈ (B_2 ∪ C_3)) = (thm_a07((z_5 ∈ B_2), (z_5 ∈ C_3)) h_8) in asT))) in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-325 `thm_complement_antitone` (Derived)

- **Identifier:** `thm_complement_antitone` (`NBG-325`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (Complement(B) ⊆ Complement(A)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (Complement(B) c= Complement(A)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (Complement(B) ⊆ Complement(A))) = let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (Complement(B) ⊆ Complement(A))) = (λ(A_1:Class). let asT:Π(B:Class), ((A_1 ⊆ B) → (Complement(B) ⊆ Complement(A_1))) = (λ(B_2:Class). let asT:((A_1 ⊆ B_2) → (Complement(B_2) ⊆ Complement(A_1))) = (λ(h_3:(A_1 ⊆ B_2)). let asT:(Complement(B_2) ⊆ Complement(A_1)) = (λ(z_4:Class). let asT:((z_4 ∈ Complement(B_2)) → (z_4 ∈ Complement(A_1))) = (λ(h_5:(z_4 ∈ Complement(B_2))). let asT:(z_4 ∈ Complement(A_1)) = let asT:(set(z_4) × ((z_4 ∈ A_1) → 𝟘)) = ⟨fst(let asT:(set(z_4) × ((z_4 ∈ B_2) → 𝟘)) = h_5 in asT), let asT:((z_4 ∈ A_1) → 𝟘) = (λ(h_6:(z_4 ∈ A_1)). (let asT:((z_4 ∈ B_2) → 𝟘) = snd(let asT:(set(z_4) × ((z_4 ∈ B_2) → 𝟘)) = h_5 in asT) in asT (let asT:((z_4 ∈ A_1) → (z_4 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_3 in asT z_4) in asT h_6))) in asT⟩ in asT in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-326 `thm_big_union_monotone` (Derived)

- **Identifier:** `thm_big_union_monotone` (`NBG-326`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋃(A) ⊆ ⋃(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (Union(A) c= Union(B)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋃(A) ⊆ ⋃(B))) = let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋃(A) ⊆ ⋃(B))) = (λ(A_1:Class). let asT:Π(B:Class), ((A_1 ⊆ B) → (⋃(A_1) ⊆ ⋃(B))) = (λ(B_2:Class). let asT:((A_1 ⊆ B_2) → (⋃(A_1) ⊆ ⋃(B_2))) = (λ(h_3:(A_1 ⊆ B_2)). let asT:(⋃(A_1) ⊆ ⋃(B_2)) = (λ(z_4:Class). let asT:((z_4 ∈ ⋃(A_1)) → (z_4 ∈ ⋃(B_2))) = (λ(h_5:(z_4 ∈ ⋃(A_1))). ((let asT:∃(y∈A_1)((z_4 ∈ y)) = h_5 in asT (z_4 ∈ ⋃(B_2))) (λ(y_6:Class). (λ(h_7:((y_6 ∈ A_1) × (z_4 ∈ y_6))). let asT:(z_4 ∈ ⋃(B_2)) = (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ B_2) × (z_4 ∈ y)) → C)). ((k y_6) let asT:((y_6 ∈ B_2) × (z_4 ∈ y_6)) = let asT:((y_6 ∈ B_2) × (z_4 ∈ y_6)) = ⟨(let asT:((y_6 ∈ A_1) → (y_6 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_3 in asT y_6) in asT fst(let asT:((y_6 ∈ A_1) × (z_4 ∈ y_6)) = h_7 in asT)), snd(let asT:((y_6 ∈ A_1) × (z_4 ∈ y_6)) = h_7 in asT)⟩ in asT in asT))) in asT)))) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-327 `thm_big_inter_antitone` (Derived)

- **Identifier:** `thm_big_inter_antitone` (`NBG-327`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋂(B) ⊆ ⋂(A)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (Inter(B) c= Inter(A)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋂(B) ⊆ ⋂(A))) = let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (⋂(B) ⊆ ⋂(A))) = (λ(A_1:Class). let asT:Π(B:Class), ((A_1 ⊆ B) → (⋂(B) ⊆ ⋂(A_1))) = (λ(B_2:Class). let asT:((A_1 ⊆ B_2) → (⋂(B_2) ⊆ ⋂(A_1))) = (λ(h_3:(A_1 ⊆ B_2)). let asT:(⋂(B_2) ⊆ ⋂(A_1)) = (λ(z_4:Class). let asT:((z_4 ∈ ⋂(B_2)) → (z_4 ∈ ⋂(A_1))) = (λ(h_5:(z_4 ∈ ⋂(B_2))). let asT:(z_4 ∈ ⋂(A_1)) = let asT:(set(z_4) × (∀(y∈A_1)((z_4 ∈ y)))) = ⟨fst(let asT:(set(z_4) × (∀(y∈B_2)((z_4 ∈ y)))) = h_5 in asT), let asT:∀(y∈A_1)((z_4 ∈ y)) = (λ(y_6:Class). let asT:((y_6 ∈ A_1) → (z_4 ∈ y_6)) = (λ(h_7:(y_6 ∈ A_1)). (let asT:((y_6 ∈ B_2) → (z_4 ∈ y_6)) = (let asT:∀(y∈B_2)((z_4 ∈ y)) = snd(let asT:(set(z_4) × (∀(y∈B_2)((z_4 ∈ y)))) = h_5 in asT) in asT y_6) in asT (let asT:((y_6 ∈ A_1) → (y_6 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_3 in asT y_6) in asT h_7))) in asT) in asT⟩ in asT in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-328 `thm_member_subset_big_union` (Derived)

- **Identifier:** `thm_member_subset_big_union` (`NBG-328`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ∀(x∈A)((x ⊆ ⋃(A)))`
- **Statement (ASCII):** `Pi(A:Class), forall(x in A)((x c= Union(A)))`
- **Proof Term:** `let asT:Π(A:Class), ∀(x∈A)((x ⊆ ⋃(A))) = let asT:Π(A:Class), ∀(x∈A)((x ⊆ ⋃(A))) = (λ(A_1:Class). let asT:∀(x∈A_1)((x ⊆ ⋃(A_1))) = (λ(x_2:Class). let asT:((x_2 ∈ A_1) → (x_2 ⊆ ⋃(A_1))) = (λ(h_3:(x_2 ∈ A_1)). let asT:(x_2 ⊆ ⋃(A_1)) = (λ(z_4:Class). let asT:((z_4 ∈ x_2) → (z_4 ∈ ⋃(A_1))) = (λ(h_5:(z_4 ∈ x_2)). let asT:(z_4 ∈ ⋃(A_1)) = (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ A_1) × (z_4 ∈ y)) → C)). ((k x_2) let asT:((x_2 ∈ A_1) × (z_4 ∈ x_2)) = let asT:((x_2 ∈ A_1) × (z_4 ∈ x_2)) = ⟨h_3, h_5⟩ in asT in asT))) in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-329 `thm_big_inter_subset_member` (Derived)

- **Identifier:** `thm_big_inter_subset_member` (`NBG-329`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ∀(x∈A)((⋂(A) ⊆ x))`
- **Statement (ASCII):** `Pi(A:Class), forall(x in A)((Inter(A) c= x))`
- **Proof Term:** `let asT:Π(A:Class), ∀(x∈A)((⋂(A) ⊆ x)) = let asT:Π(A:Class), ∀(x∈A)((⋂(A) ⊆ x)) = (λ(A_1:Class). let asT:∀(x∈A_1)((⋂(A_1) ⊆ x)) = (λ(x_2:Class). let asT:((x_2 ∈ A_1) → (⋂(A_1) ⊆ x_2)) = (λ(h_3:(x_2 ∈ A_1)). let asT:(⋂(A_1) ⊆ x_2) = (λ(z_4:Class). let asT:((z_4 ∈ ⋂(A_1)) → (z_4 ∈ x_2)) = (λ(h_5:(z_4 ∈ ⋂(A_1))). (let asT:((x_2 ∈ A_1) → (z_4 ∈ x_2)) = (let asT:∀(y∈A_1)((z_4 ∈ y)) = snd(let asT:(set(z_4) × (∀(y∈A_1)((z_4 ∈ y)))) = h_5 in asT) in asT x_2) in asT h_3)) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-330 `thm_power_monotone` (Derived)

- **Identifier:** `thm_power_monotone` (`NBG-330`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (𝒫(A) ⊆ 𝒫(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (Power(A) c= Power(B)))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (𝒫(A) ⊆ 𝒫(B))) = let asT:Π(A:Class), Π(B:Class), ((A ⊆ B) → (𝒫(A) ⊆ 𝒫(B))) = (λ(A_1:Class). let asT:Π(B:Class), ((A_1 ⊆ B) → (𝒫(A_1) ⊆ 𝒫(B))) = (λ(B_2:Class). let asT:((A_1 ⊆ B_2) → (𝒫(A_1) ⊆ 𝒫(B_2))) = (λ(h_3:(A_1 ⊆ B_2)). let asT:(𝒫(A_1) ⊆ 𝒫(B_2)) = (λ(z_4:Class). let asT:((z_4 ∈ 𝒫(A_1)) → (z_4 ∈ 𝒫(B_2))) = (λ(h_5:(z_4 ∈ 𝒫(A_1))). let asT:(z_4 ∈ 𝒫(B_2)) = let asT:(set(z_4) × (z_4 ⊆ B_2)) = ⟨fst(let asT:(set(z_4) × (z_4 ⊆ A_1)) = h_5 in asT), let asT:(z_4 ⊆ B_2) = (λ(z_6:Class). let asT:((z_6 ∈ z_4) → (z_6 ∈ B_2)) = (λ(h_7:(z_6 ∈ z_4)). (let asT:((z_6 ∈ A_1) → (z_6 ∈ B_2)) = (let asT:∀(z∈A_1)((z ∈ B_2)) = h_3 in asT z_6) in asT (let asT:((z_6 ∈ z_4) → (z_6 ∈ A_1)) = (let asT:∀(z∈z_4)((z ∈ A_1)) = snd(let asT:(set(z_4) × (z_4 ⊆ A_1)) = h_5 in asT) in asT z_6) in asT h_7))) in asT) in asT⟩ in asT in asT) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-331 `thm_big_union_least` (Derived)

- **Identifier:** `thm_big_union_least` (`NBG-331`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((∀(x∈A)((x ⊆ B))) → (⋃(A) ⊆ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((forall(x in A)((x c= B))) -> (Union(A) c= B))`
- **Proof Term:** `let asT:Π(A:Class), Π(B:Class), ((∀(x∈A)((x ⊆ B))) → (⋃(A) ⊆ B)) = let asT:Π(A:Class), Π(B:Class), ((∀(x∈A)((x ⊆ B))) → (⋃(A) ⊆ B)) = (λ(A_1:Class). let asT:Π(B:Class), ((∀(x∈A_1)((x ⊆ B))) → (⋃(A_1) ⊆ B)) = (λ(B_2:Class). let asT:((∀(x∈A_1)((x ⊆ B_2))) → (⋃(A_1) ⊆ B_2)) = (λ(h_3:∀(x∈A_1)((x ⊆ B_2))). let asT:(⋃(A_1) ⊆ B_2) = (λ(z_4:Class). let asT:((z_4 ∈ ⋃(A_1)) → (z_4 ∈ B_2)) = (λ(h_5:(z_4 ∈ ⋃(A_1))). ((let asT:∃(y∈A_1)((z_4 ∈ y)) = h_5 in asT (z_4 ∈ B_2)) (λ(y_6:Class). (λ(h_7:((y_6 ∈ A_1) × (z_4 ∈ y_6))). (let asT:((z_4 ∈ y_6) → (z_4 ∈ B_2)) = (let asT:∀(z∈y_6)((z ∈ B_2)) = (let asT:((y_6 ∈ A_1) → (y_6 ⊆ B_2)) = (let asT:∀(x∈A_1)((x ⊆ B_2)) = h_3 in asT y_6) in asT fst(let asT:((y_6 ∈ A_1) × (z_4 ∈ y_6)) = h_7 in asT)) in asT z_4) in asT snd(let asT:((y_6 ∈ A_1) × (z_4 ∈ y_6)) = h_7 in asT)))))) in asT) in asT) in asT) in asT) in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-332 `thm_member_of_ordinal` (Derived)

- **Identifier:** `thm_member_of_ordinal` (`NBG-332`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Ord(a) → ((b ∈ a) → Ord(b)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Ord(a) -> ((b in a) -> Ord(b)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(o:Ord(a)). (λ(k:(b ∈ a)). let asT:Ord(b) = let asT:(Tr(b) × (∀(B'∈b)(Tr(B')))) = ⟨((snd(o) b) k), (λ(B':Class). (λ(hB':(B' ∈ b)). ((snd(o) B') (((thm_subset_member(b, a) ((thm_trans_member_subset(a, b) fst(o)) k)) B') hB'))))⟩ in asT in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-333 `thm_ordinal_member_in_on` (Derived)

- **Identifier:** `thm_ordinal_member_in_on` (`NBG-333`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Ord(a) → ((b ∈ a) → (b ∈ On)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Ord(a) -> ((b in a) -> (b in On)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(o:Ord(a)). (λ(k:(b ∈ a)). let asT:(b ∈ On) = let asT:(set(b) × Ord(b)) = ⟨(thm_member_is_set(b, a) k), ((thm_member_of_ordinal(a, b) o) k)⟩ in asT in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-334 `thm_membership_induction` (Derived)

- **Identifier:** `thm_membership_induction` (`NBG-334`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(Class → Prop)), ((Π(x:Class), (set(x) → ((∀(y∈x)((P y))) → (P x)))) → Π(x:Class), (set(x) → (P x)))`
- **Statement (ASCII):** `Pi(P:(Class -> Prop)), ((Pi(x:Class), (set(x) -> ((forall(y in x)((P y))) -> (P x)))) -> Pi(x:Class), (set(x) -> (P x)))`
- **Proof Term:** `(λ(P:(Class → Prop)). (λ(H:Π(x:Class), (set(x) → ((∀(y∈x)((P y))) → (P x)))). (λ(x:Class). (λ(hs:set(x)). snd((((thm_subset_member(V, Kappa((λ(k:Class). (P k)))) axm_regularity(Kappa((λ(k:Class). (P k))), let asT:(𝒫(Kappa((λ(k:Class). (P k)))) ⊆ Kappa((λ(k:Class). (P k)))) = (λ(z:Class). (λ(h:(z ∈ 𝒫(Kappa((λ(k:Class). (P k)))))). let asT:(z ∈ Kappa((λ(k:Class). (P k)))) = let asT:(set(z) × (P z)) = ⟨fst(h), (((H z) fst(h)) (λ(y:Class). (λ(hy:(y ∈ z)). snd((((thm_subset_member(z, Kappa((λ(k:Class). (P k)))) snd(h)) y) hy)))))⟩ in asT in asT)) in asT)) x) let asT:(x ∈ V) = let asT:(set(x) × 𝟙) = ⟨hs, thm_true⟩ in asT in asT))))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-335 `thm_no_class_in_itself` (Derived)

- **Identifier:** `thm_no_class_in_itself` (`NBG-335`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), ((x ∈ x) → 𝟘)`
- **Statement (ASCII):** `Pi(x:Class), ((x in x) -> Void)`
- **Proof Term:** `(λ(x:Class). (λ(h:(x ∈ x)). (((thm_membership_induction((λ(w:Class). ((w ∈ w) → 𝟘)), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(((y ∈ y) → 𝟘))). (λ(e:(v ∈ v)). (((ih v) e) e)))))) x) (thm_member_is_set(x, x) h)) h)))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-336 `thm_no_two_cycle` (Derived)

- **Identifier:** `thm_no_two_cycle` (`NBG-336`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), ((x ∈ y) → ((y ∈ x) → 𝟘))`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), ((x in y) -> ((y in x) -> Void))`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). (λ(h:(x ∈ y)). ((((thm_membership_induction((λ(w:Class). Π(u:Class), ((w ∈ u) → ((u ∈ w) → 𝟘))), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(Π(u:Class), ((y ∈ u) → ((u ∈ y) → 𝟘)))). (λ(u:Class). (λ(e:(v ∈ u)). (λ(f:(u ∈ v)). (((((ih u) f) v) f) e)))))))) x) (thm_member_is_set(x, y) h)) y) h))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-337 `thm_no_three_cycle` (Derived)

- **Identifier:** `thm_no_three_cycle` (`NBG-337`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(y:Class), Π(z:Class), ((x ∈ y) → ((y ∈ z) → ((z ∈ x) → 𝟘)))`
- **Statement (ASCII):** `Pi(x:Class), Pi(y:Class), Pi(z:Class), ((x in y) -> ((y in z) -> ((z in x) -> Void)))`
- **Proof Term:** `(λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h:(x ∈ y)). (((((thm_membership_induction((λ(w:Class). Π(u:Class), Π(t:Class), ((w ∈ u) → ((u ∈ t) → ((t ∈ w) → 𝟘)))), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(Π(u:Class), Π(t:Class), ((y ∈ u) → ((u ∈ t) → ((t ∈ y) → 𝟘))))). (λ(u:Class). (λ(t:Class). (λ(e:(v ∈ u)). (λ(f:(u ∈ t)). (λ(g:(t ∈ v)). (((((((ih t) g) v) u) g) e) f)))))))))) x) (thm_member_is_set(x, y) h)) y) z) h)))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-338 `thm_universal_class_proper` (Derived)

- **Identifier:** `thm_universal_class_proper` (`NBG-338`, kind: `Derived`)
- **Statement (Unicode):** `proper(V)`
- **Statement (ASCII):** `proper(V)`
- **Proof Term:** `let asT:proper(V) = (λ(h:set(V)). thm_no_class_in_itself(V, let asT:(V ∈ V) = let asT:(set(V) × 𝟙) = ⟨h, thm_true⟩ in asT in asT)) in asT`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-339 `thm_minimal_member` (Derived)

- **Identifier:** `thm_minimal_member` (`NBG-339`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((∃(x:Class)((x ∈ A))) → ∃(m∈A)(∀(y∈m)(((y ∈ A) → 𝟘))))`
- **Statement (ASCII):** `Pi(A:Class), ((exists(x:Class)((x in A))) -> exists(m in A)(forall(y in m)(((y in A) -> Void))))`
- **Proof Term:** `(λ(A:Class). (λ(h:∃(x:Class)((x ∈ A))). pst_dneg_elim(∃(m∈A)(∀(y∈m)(((y ∈ A) → 𝟘))), (λ(n:((∃(m∈A)(∀(y∈m)(((y ∈ A) → 𝟘)))) → 𝟘)). ((h 𝟘) (λ(x:Class). (λ(hx:(x ∈ A)). (((thm_membership_induction((λ(w:Class). ((w ∈ A) → 𝟘)), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(((y ∈ A) → 𝟘))). (λ(e:(v ∈ A)). (n (λ(C:Prop). (λ(k:Π(m:Class), (((m ∈ A) × (∀(y∈m)(((y ∈ A) → 𝟘)))) → C)). ((k v) let asT:((v ∈ A) × (∀(y∈v)(((y ∈ A) → 𝟘)))) = ⟨e, ih⟩ in asT))))))))) x) (thm_member_is_set(x, A) hx)) hx))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-340 `thm_ordinals_transitive` (Derived)

- **Identifier:** `thm_ordinals_transitive` (`NBG-340`, kind: `Derived`)
- **Statement (Unicode):** `Tr(On)`
- **Statement (ASCII):** `Tr(On)`
- **Proof Term:** `let asT:Tr(On) = (λ(a:Class). (λ(h:(a ∈ On)). let asT:(a ⊆ On) = (λ(b:Class). (λ(k:(b ∈ a)). ((thm_ordinal_member_in_on(a, b) snd(h)) k))) in asT)) in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-341 `thm_ordinals_is_ordinal` (Derived)

- **Identifier:** `thm_ordinals_is_ordinal` (`NBG-341`, kind: `Derived`)
- **Statement (Unicode):** `Ord(On)`
- **Statement (ASCII):** `Ord(On)`
- **Proof Term:** `let asT:Ord(On) = let asT:(Tr(On) × (∀(B∈On)(Tr(B)))) = ⟨thm_ordinals_transitive, (λ(B:Class). (λ(h:(B ∈ On)). fst(snd(h))))⟩ in asT in asT`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-342 `thm_ordinals_proper` (Derived)

- **Identifier:** `thm_ordinals_proper` (`NBG-342`, kind: `Derived`)
- **Statement (Unicode):** `proper(On)`
- **Statement (ASCII):** `proper(On)`
- **Proof Term:** `let asT:proper(On) = (λ(h:set(On)). thm_no_class_in_itself(On, let asT:(On ∈ On) = let asT:(set(On) × Ord(On)) = ⟨h, thm_ordinals_is_ordinal⟩ in asT in asT)) in asT`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-343 `thm_ordinal_iff_transitive_class_of_ordinals` (Derived)

- **Identifier:** `thm_ordinal_iff_transitive_class_of_ordinals` (`NBG-343`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (Ord(a) ↔ (Tr(a) × (a ⊆ On)))`
- **Statement (ASCII):** `Pi(a:Class), (Ord(a) <-> (Tr(a) * (a c= On)))`
- **Proof Term:** `(λ(a:Class). let asT:(Ord(a) ↔ (Tr(a) × (a ⊆ On))) = ⟨(λ(h:Ord(a)). let asT:(Tr(a) × (a ⊆ On)) = ⟨fst(h), let asT:(a ⊆ On) = (λ(b:Class). (λ(k:(b ∈ a)). ((thm_ordinal_member_in_on(a, b) h) k))) in asT⟩ in asT), (λ(h:(Tr(a) × (a ⊆ On))). let asT:Ord(a) = let asT:(Tr(a) × (∀(B∈a)(Tr(B)))) = ⟨fst(h), (λ(B:Class). (λ(k:(B ∈ a)). fst(snd((((thm_subset_member(a, On) snd(h)) B) k)))))⟩ in asT in asT)⟩ in asT)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-344 `thm_big_union_of_ordinals` (Derived)

- **Identifier:** `thm_big_union_of_ordinals` (`NBG-344`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((∀(y∈A)(Ord(y))) → Ord(⋃(A)))`
- **Statement (ASCII):** `Pi(A:Class), ((forall(y in A)(Ord(y))) -> Ord(Union(A)))`
- **Proof Term:** `(λ(A:Class). (λ(h:∀(y∈A)(Ord(y))). let asT:Ord(⋃(A)) = let asT:(Tr(⋃(A)) × (∀(B∈⋃(A))(Tr(B)))) = ⟨let asT:Tr(⋃(A)) = (λ(B:Class). (λ(k:(B ∈ ⋃(A))). ((let asT:∃(y∈A)((B ∈ y)) = k in asT (B ⊆ ⋃(A))) (λ(y:Class). (λ(hy:((y ∈ A) × (B ∈ y))). let asT:(B ⊆ ⋃(A)) = (λ(z:Class). (λ(hz:(z ∈ B)). let asT:(z ∈ ⋃(A)) = (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ A) × (z ∈ x)) → C)). ((k y) let asT:((y ∈ A) × (z ∈ y)) = ⟨fst(hy), (((thm_subset_member(B, y) ((thm_trans_member_subset(y, B) fst(((h y) fst(hy)))) snd(hy))) z) hz)⟩ in asT))) in asT)) in asT))))) in asT, (λ(B:Class). (λ(k:(B ∈ ⋃(A))). ((let asT:∃(y∈A)((B ∈ y)) = k in asT Tr(B)) (λ(y:Class). (λ(hy:((y ∈ A) × (B ∈ y))). ((snd(((h y) fst(hy))) B) snd(hy)))))))⟩ in asT in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-345 `thm_big_inter_of_ordinals` (Derived)

- **Identifier:** `thm_big_inter_of_ordinals` (`NBG-345`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ∀(c∈A)(((∀(y∈A)(Ord(y))) → Ord(⋂(A))))`
- **Statement (ASCII):** `Pi(A:Class), forall(c in A)(((forall(y in A)(Ord(y))) -> Ord(Inter(A))))`
- **Proof Term:** `(λ(A:Class). (λ(c:Class). (λ(hc:(c ∈ A)). (λ(h:∀(y∈A)(Ord(y))). let asT:Ord(⋂(A)) = let asT:(Tr(⋂(A)) × (∀(B∈⋂(A))(Tr(B)))) = ⟨let asT:Tr(⋂(A)) = (λ(B:Class). (λ(k:(B ∈ ⋂(A))). let asT:(B ⊆ ⋂(A)) = (λ(z:Class). (λ(hz:(z ∈ B)). let asT:(z ∈ ⋂(A)) = let asT:(set(z) × (∀(y∈A)((z ∈ y)))) = ⟨(thm_member_is_set(z, B) hz), (λ(y:Class). (λ(hy:(y ∈ A)). (((thm_subset_member(B, y) ((thm_trans_member_subset(y, B) fst(((h y) hy))) ((snd(k) y) hy))) z) hz)))⟩ in asT in asT)) in asT)) in asT, (λ(B:Class). (λ(k:(B ∈ ⋂(A))). ((snd(((h c) hc)) B) ((snd(k) c) hc))))⟩ in asT in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-346 `thm_inter_of_two_ordinals` (Derived)

- **Identifier:** `thm_inter_of_two_ordinals` (`NBG-346`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Ord(a) → (Ord(b) → Ord((a ∩ b))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Ord(a) -> (Ord(b) -> Ord((a n* b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(oa:Ord(a)). (λ(ob:Ord(b)). let asT:Ord((a ∩ b)) = let asT:(Tr((a ∩ b)) × (∀(B∈(a ∩ b))(Tr(B)))) = ⟨let asT:Tr((a ∩ b)) = (λ(B:Class). (λ(k:(B ∈ (a ∩ b))). let asT:(B ⊆ (a ∩ b)) = (λ(z:Class). (λ(hz:(z ∈ B)). let asT:(z ∈ (a ∩ b)) = let asT:((z ∈ a) × (z ∈ b)) = ⟨(((thm_subset_member(B, a) ((thm_trans_member_subset(a, B) fst(oa)) fst(k))) z) hz), (((thm_subset_member(B, b) ((thm_trans_member_subset(b, B) fst(ob)) snd(k))) z) hz)⟩ in asT in asT)) in asT)) in asT, (λ(B:Class). (λ(k:(B ∈ (a ∩ b))). ((snd(oa) B) fst(k))))⟩ in asT in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-347 `thm_union_of_two_ordinals` (Derived)

- **Identifier:** `thm_union_of_two_ordinals` (`NBG-347`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Ord(a) → (Ord(b) → Ord((a ∪ b))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Ord(a) -> (Ord(b) -> Ord((a u+ b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(oa:Ord(a)). (λ(ob:Ord(b)). let asT:Ord((a ∪ b)) = let asT:(Tr((a ∪ b)) × (∀(B∈(a ∪ b))(Tr(B)))) = ⟨let asT:Tr((a ∪ b)) = (λ(B:Class). (λ(k:(B ∈ (a ∪ b))). let asT:(B ⊆ (a ∪ b)) = (λ(z:Class). (λ(hz:(z ∈ B)). (((let asT:Π(C:Prop), (((B ∈ a) → C) → (((B ∈ b) → C) → C)) = (fst((def_binary_union(a, b) B)) k) in asT (z ∈ (a ∪ b))) (λ(l:(B ∈ a)). (((thm_subset_member(a, (a ∪ b)) thm_union_subset_left(a, b)) z) (((thm_subset_member(B, a) ((thm_trans_member_subset(a, B) fst(oa)) l)) z) hz)))) (λ(r:(B ∈ b)). (((thm_subset_member(b, (a ∪ b)) thm_union_subset_right(a, b)) z) (((thm_subset_member(B, b) ((thm_trans_member_subset(b, B) fst(ob)) r)) z) hz)))))) in asT)) in asT, (λ(B:Class). (λ(k:(B ∈ (a ∪ b))). (((let asT:Π(C:Prop), (((B ∈ a) → C) → (((B ∈ b) → C) → C)) = (fst((def_binary_union(a, b) B)) k) in asT Tr(B)) (λ(l:(B ∈ a)). ((snd(oa) B) l))) (λ(r:(B ∈ b)). ((snd(ob) B) r)))))⟩ in asT in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-348 `thm_ordinal_member_reaches` (Derived)

- **Identifier:** `thm_ordinal_member_reaches` (`NBG-348`, kind: `Derived`)
- **Statement (Unicode):** `Π(u:Class), Π(x:Class), Π(v:Class), (Ord(u) → ((x ∈ u) → (((x = v) ∨ (v ∈ x)) → (v ∈ u))))`
- **Statement (ASCII):** `Pi(u:Class), Pi(x:Class), Pi(v:Class), (Ord(u) -> ((x in u) -> (((x = v) \/ (v in x)) -> (v in u))))`
- **Proof Term:** `(λ(u:Class). (λ(x:Class). (λ(v:Class). (λ(ou:Ord(u)). (λ(hx:(x ∈ u)). (λ(c:((x = v) ∨ (v ∈ x))). (((let asT:Π(C:Prop), (((x = v) → C) → (((v ∈ x) → C) → C)) = c in asT (v ∈ u)) (λ(e:(x = v)). transport(Class, (λ(q:Class). (q ∈ u)), x, v, e, hx))) (λ(m:(v ∈ x)). (((thm_subset_member(x, u) ((thm_trans_member_subset(u, x) fst(ou)) hx)) v) m)))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-349 `thm_ordinal_trichotomy` (Derived)

- **Identifier:** `thm_ordinal_trichotomy` (`NBG-349`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → ((a ∈ b) ∨ ((a = b) ∨ (b ∈ a)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> ((a in b) \/ ((a = b) \/ (b in a)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(h:(a ∈ On)). (λ(k:(b ∈ On)). (((((thm_membership_induction((λ(w:Class). (Ord(w) → ∀(b∈On)(((w ∈ b) ∨ ((w = b) ∨ (b ∈ w)))))), (λ(u:Class). (λ(su:set(u)). (λ(ihu:∀(y∈u)((Ord(y) → ∀(b∈On)(((y ∈ b) ∨ ((y = b) ∨ (b ∈ y))))))). (λ(ou:Ord(u)). (λ(b:Class). (λ(hb:(b ∈ On)). (((thm_membership_induction((λ(w:Class). (Ord(w) → ((u ∈ w) ∨ ((u = w) ∨ (w ∈ u))))), (λ(v:Class). (λ(sv:set(v)). (λ(ihv:∀(y∈v)((Ord(y) → ((u ∈ y) ∨ ((u = y) ∨ (y ∈ u)))))). (λ(ov:Ord(v)). pst_dneg_elim(((u ∈ v) ∨ ((u = v) ∨ (v ∈ u))), (λ(no:(((u ∈ v) ∨ ((u = v) ∨ (v ∈ u))) → 𝟘)). (((λ(noUV:((u ∈ v) → 𝟘)). (λ(noVU:((v ∈ u) → 𝟘)). (no (λ(C:Prop). (λ(l:((u ∈ v) → C)). (λ(r:(((u = v) ∨ (v ∈ u)) → C)). (r (λ(C:Prop). (λ(l:((u = v) → C)). (λ(r:((v ∈ u) → C)). (l (axm_extensionality(u, v) (λ(x:Class). let asT:((x ∈ u) ↔ (x ∈ v)) = ⟨(λ(hx:(x ∈ u)). (((let asT:Π(C:Prop), (((x ∈ v) → C) → ((((x = v) ∨ (v ∈ x)) → C) → C)) = (((((ihu x) hx) ((thm_member_of_ordinal(u, x) ou) hx)) v) let asT:(v ∈ On) = let asT:(set(v) × Ord(v)) = ⟨sv, ov⟩ in asT in asT) in asT (x ∈ v)) (λ(c1:(x ∈ v)). c1)) (λ(c2:((x = v) ∨ (v ∈ x))). false_elim((x ∈ v), (noVU ((((thm_ordinal_member_reaches(u, x) v) ou) hx) c2)))))), (λ(hx:(x ∈ v)). (((let asT:Π(C:Prop), (((u ∈ x) → C) → ((((u = x) ∨ (x ∈ u)) → C) → C)) = (((ihv x) hx) ((thm_member_of_ordinal(v, x) ov) hx)) in asT (x ∈ u)) (λ(c1:(u ∈ x)). false_elim((x ∈ u), (noUV (((thm_subset_member(x, v) ((thm_trans_member_subset(v, x) fst(ov)) hx)) u) c1))))) (λ(c2:((u = x) ∨ (x ∈ u))). (((let asT:Π(C:Prop), (((u = x) → C) → (((x ∈ u) → C) → C)) = c2 in asT (x ∈ u)) (λ(c3:(u = x)). false_elim((x ∈ u), (noUV transport(Class, (λ(q:Class). (q ∈ v)), x, u, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) u) x) c3), hx))))) (λ(c4:(x ∈ u)). c4)))))⟩ in asT))))))))))))) (λ(e:(u ∈ v)). (no (λ(C:Prop). (λ(l:((u ∈ v) → C)). (λ(r:(((u = v) ∨ (v ∈ u)) → C)). (l e))))))) (λ(e:(v ∈ u)). (no (λ(C:Prop). (λ(l:((u ∈ v) → C)). (λ(r:(((u = v) ∨ (v ∈ u)) → C)). (r (λ(C:Prop). (λ(l:((u = v) → C)). (λ(r:((v ∈ u) → C)). (r e)))))))))))))))))) b) fst(hb)) snd(hb))))))))) a) fst(h)) snd(h)) b) k)))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-350 `thm_ordinal_subset_is_less_or_equal` (Derived)

- **Identifier:** `thm_ordinal_subset_is_less_or_equal` (`NBG-350`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → ((a ⊆ b) → ((a ∈ b) ∨ (a = b)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> ((a c= b) -> ((a in b) \/ (a = b)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(s:(a ⊆ b)). (((let asT:Π(C:Prop), (((a ∈ b) → C) → ((((a = b) ∨ (b ∈ a)) → C) → C)) = ((thm_ordinal_trichotomy(a, b) ha) hb) in asT ((a ∈ b) ∨ (a = b))) (λ(c1:(a ∈ b)). (λ(C:Prop). (λ(l:((a ∈ b) → C)). (λ(r:((a = b) → C)). (l c1)))))) (λ(c2:((a = b) ∨ (b ∈ a))). (((let asT:Π(C:Prop), (((a = b) → C) → (((b ∈ a) → C) → C)) = c2 in asT ((a ∈ b) ∨ (a = b))) (λ(c3:(a = b)). (λ(C:Prop). (λ(l:((a ∈ b) → C)). (λ(r:((a = b) → C)). (r c3)))))) (λ(c4:(b ∈ a)). false_elim(((a ∈ b) ∨ (a = b)), thm_no_class_in_itself(b, (((thm_subset_member(a, b) s) b) c4))))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-351 `thm_ordinal_subset_then_member` (Derived)

- **Identifier:** `thm_ordinal_subset_then_member` (`NBG-351`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((c ∈ On) → ((a ⊆ b) → ((b ∈ c) → (a ∈ c)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((c in On) -> ((a c= b) -> ((b in c) -> (a in c)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hc:(c ∈ On)). (λ(s:(a ⊆ b)). (λ(h:(b ∈ c)). (((let asT:Π(C:Prop), (((a ∈ b) → C) → (((a = b) → C) → C)) = (((thm_ordinal_subset_is_less_or_equal(a, b) ha) ((thm_ordinal_member_in_on(c, b) snd(hc)) h)) s) in asT (a ∈ c)) (λ(l:(a ∈ b)). (((thm_subset_member(b, c) ((thm_trans_member_subset(c, b) fst(snd(hc))) h)) a) l))) (λ(e:(a = b)). transport(Class, (λ(w:Class). (w ∈ c)), b, a, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) a) b) e), h))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-352 `thm_ordinals_comparable_by_inclusion` (Derived)

- **Identifier:** `thm_ordinals_comparable_by_inclusion` (`NBG-352`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → ((a ⊆ b) ∨ (b ∈ a))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> ((a c= b) \/ (b in a))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (((let asT:Π(C:Prop), (((a ∈ b) → C) → ((((a = b) ∨ (b ∈ a)) → C) → C)) = ((thm_ordinal_trichotomy(a, b) ha) hb) in asT ((a ⊆ b) ∨ (b ∈ a))) (λ(c1:(a ∈ b)). (λ(C:Prop). (λ(l:((a ⊆ b) → C)). (λ(r:((b ∈ a) → C)). (l ((thm_trans_member_subset(b, a) fst(snd(hb))) c1))))))) (λ(c2:((a = b) ∨ (b ∈ a))). (((let asT:Π(C:Prop), (((a = b) → C) → (((b ∈ a) → C) → C)) = c2 in asT ((a ⊆ b) ∨ (b ∈ a))) (λ(c3:(a = b)). (λ(C:Prop). (λ(l:((a ⊆ b) → C)). (λ(r:((b ∈ a) → C)). (l transport(Class, (λ(q:Class). (a ⊆ q)), a, b, c3, let asT:(a ⊆ a) = (λ(z:Class). (λ(hz:(z ∈ a)). hz)) in asT))))))) (λ(c4:(b ∈ a)). (λ(C:Prop). (λ(l:((a ⊆ b) → C)). (λ(r:((b ∈ a) → C)). (r c4))))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-353 `thm_least_ordinal` (Derived)

- **Identifier:** `thm_least_ordinal` (`NBG-353`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ⊆ On) → ((∃(x:Class)((x ∈ A))) → ∃(m∈A)(∀(y∈A)((m ⊆ y)))))`
- **Statement (ASCII):** `Pi(A:Class), ((A c= On) -> ((exists(x:Class)((x in A))) -> exists(m in A)(forall(y in A)((m c= y)))))`
- **Proof Term:** `(λ(A:Class). (λ(s:(A ⊆ On)). (λ(h:∃(x:Class)((x ∈ A))). ((thm_minimal_member(A, h) ∃(m∈A)(∀(y∈A)((m ⊆ y)))) (λ(m:Class). (λ(hm:((m ∈ A) × (∀(y∈m)(((y ∈ A) → 𝟘))))). (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ A) × (∀(y∈A)((x ⊆ y)))) → C)). ((k m) let asT:((m ∈ A) × (∀(y∈A)((m ⊆ y)))) = ⟨fst(hm), (λ(y:Class). (λ(hy:(y ∈ A)). (((let asT:Π(C:Prop), (((m ⊆ y) → C) → (((y ∈ m) → C) → C)) = ((thm_ordinals_comparable_by_inclusion(m, y) (((thm_subset_member(A, On) s) m) fst(hm))) (((thm_subset_member(A, On) s) y) hy)) in asT (m ⊆ y)) (λ(l:(m ⊆ y)). l)) (λ(r:(y ∈ m)). false_elim((m ⊆ y), (((snd(hm) y) r) hy))))))⟩ in asT)))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_regularity, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-354 `thm_transfinite_induction` (Derived)

- **Identifier:** `thm_transfinite_induction` (`NBG-354`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(Class → Prop)), ((∀(a∈On)(((∀(b∈a)((P b))) → (P a)))) → ∀(a∈On)((P a)))`
- **Statement (ASCII):** `Pi(P:(Class -> Prop)), ((forall(a in On)(((forall(b in a)((P b))) -> (P a)))) -> forall(a in On)((P a)))`
- **Proof Term:** `(λ(P:(Class → Prop)). (λ(H:∀(a∈On)(((∀(b∈a)((P b))) → (P a)))). (λ(a:Class). (λ(h:(a ∈ On)). (((thm_membership_induction((λ(w:Class). ((w ∈ On) → (P w))), (λ(v:Class). (λ(hs:set(v)). (λ(ih:∀(y∈v)(((y ∈ On) → (P y)))). (λ(o:(v ∈ On)). (((H v) o) (λ(b:Class). (λ(hb:(b ∈ v)). (((ih b) hb) ((thm_ordinal_member_in_on(v, b) snd(o)) hb)))))))))) a) fst(h)) h)))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-355 `thm_ordinal_class_is_ordinal_or_on` (Derived)

- **Identifier:** `thm_ordinal_class_is_ordinal_or_on` (`NBG-355`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (Ord(a) → ((a ∈ On) ∨ (a = On)))`
- **Statement (ASCII):** `Pi(a:Class), (Ord(a) -> ((a in On) \/ (a = On)))`
- **Proof Term:** `(λ(a:Class). (λ(o:Ord(a)). pst_dneg_elim(((a ∈ On) ∨ (a = On)), (λ(n:(((a ∈ On) ∨ (a = On)) → 𝟘)). (n (λ(C:Prop). (λ(l:((a ∈ On) → C)). (λ(r:((a = On) → C)). (r (axm_extensionality(a, On) (λ(x:Class). let asT:((x ∈ a) ↔ (x ∈ On)) = ⟨((λ(x:Class). (λ(hx:(x ∈ a)). ((thm_ordinal_member_in_on(a, x) o) hx))) x), (λ(hx:(x ∈ On)). pst_dneg_elim((x ∈ a), (λ(q:((x ∈ a) → 𝟘)). ((λ(e:(a ∈ On)). (n (λ(C:Prop). (λ(l:((a ∈ On) → C)). (λ(r:((a = On) → C)). (l e)))))) let asT:(a ∈ On) = let asT:(set(a) × Ord(a)) = ⟨(axm_heredity(a, x) let asT:((a ⊆ x) × set(x)) = ⟨let asT:(a ⊆ x) = (λ(z:Class). (λ(hz:(z ∈ a)). (((let asT:Π(C:Prop), (((z ∈ x) → C) → ((((z = x) ∨ (x ∈ z)) → C) → C)) = ((thm_ordinal_trichotomy(z, x) ((thm_ordinal_member_in_on(a, z) o) hz)) hx) in asT (z ∈ x)) (λ(c1:(z ∈ x)). c1)) (λ(c2:((z = x) ∨ (x ∈ z))). false_elim((z ∈ x), (q ((((thm_ordinal_member_reaches(a, z) x) o) hz) c2))))))) in asT, fst(hx)⟩ in asT), o⟩ in asT in asT))))⟩ in asT)))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_heredity, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-356 `thm_strict_subclass_of_ordinal_is_member` (Derived)

- **Identifier:** `thm_strict_subclass_of_ordinal_is_member` (`NBG-356`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Ord(a) → (Ord(b) → ((a ⊆ b) → (((a = b) → 𝟘) → (a ∈ b)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Ord(a) -> (Ord(b) -> ((a c= b) -> (((a = b) -> Void) -> (a in b)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(oa:Ord(a)). (λ(ob:Ord(b)). (λ(s:(a ⊆ b)). (λ(n:((a = b) → 𝟘)). (((let asT:Π(C:Prop), (((b ∈ On) → C) → (((b = On) → C) → C)) = thm_ordinal_class_is_ordinal_or_on(b, ob) in asT (a ∈ b)) (λ(hb:(b ∈ On)). (((let asT:Π(C:Prop), (((a ∈ b) → C) → (((a = b) → C) → C)) = (((thm_ordinal_subset_is_less_or_equal(a, b) ⟨(axm_heredity(a, b) ⟨s, fst(hb)⟩), oa⟩) hb) s) in asT (a ∈ b)) (λ(c:(a ∈ b)). c)) (λ(e:(a = b)). false_elim((a ∈ b), (n e)))))) (λ(eb:(b = On)). (((let asT:Π(C:Prop), (((a ∈ On) → C) → (((a = On) → C) → C)) = thm_ordinal_class_is_ordinal_or_on(a, oa) in asT (a ∈ b)) (λ(ha:(a ∈ On)). transport(Class, (λ(q:Class). (a ∈ q)), On, b, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) On) eb), ha))) (λ(ea:(a = On)). false_elim((a ∈ b), (n ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) a) On) b) ea) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) On) eb))))))))))))))`
- **Axioms Used:** `axm_heredity, pst_dneg_elim, axm_extensionality, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-357 `thm_successor_member_cases` (Derived)

- **Identifier:** `thm_successor_member_cases` (`NBG-357`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(a:Class), ((x ∈ SuccOrd(a)) → ((x ∈ a) ∨ (x = a)))`
- **Statement (ASCII):** `Pi(x:Class), Pi(a:Class), ((x in SuccOrd(a)) -> ((x in a) \/ (x = a)))`
- **Proof Term:** `(λ(x:Class). (λ(a:Class). (λ(h:(x ∈ SuccOrd(a))). (((let asT:Π(C:Prop), (((x ∈ a) → C) → (((set(a) × (x = a)) → C) → C)) = h in asT ((x ∈ a) ∨ (x = a))) (λ(l:(x ∈ a)). (λ(C:Prop). (λ(l1:((x ∈ a) → C)). (λ(r:((x = a) → C)). (l1 l)))))) (λ(r:(set(a) × (x = a))). (λ(C:Prop). (λ(l:((x ∈ a) → C)). (λ(r1:((x = a) → C)). (r1 snd(r))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-358 `thm_member_in_successor` (Derived)

- **Identifier:** `thm_member_in_successor` (`NBG-358`, kind: `Derived`)
- **Statement (Unicode):** `Π(x:Class), Π(a:Class), ((x ∈ a) → (x ∈ SuccOrd(a)))`
- **Statement (ASCII):** `Pi(x:Class), Pi(a:Class), ((x in a) -> (x in SuccOrd(a)))`
- **Proof Term:** `(λ(x:Class). (λ(a:Class). (λ(h:(x ∈ a)). let asT:(x ∈ SuccOrd(a)) = let asT:((x ∈ a) ∨ (set(a) × (x = a))) = (λ(C:Prop). (λ(l:((x ∈ a) → C)). (λ(r:((set(a) × (x = a)) → C)). (l h)))) in asT in asT)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-359 `thm_member_of_successor` (Derived)

- **Identifier:** `thm_member_of_successor` (`NBG-359`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set(a) → (a ∈ SuccOrd(a)))`
- **Statement (ASCII):** `Pi(a:Class), (set(a) -> (a in SuccOrd(a)))`
- **Proof Term:** `(λ(a:Class). (λ(h:set(a)). let asT:(a ∈ SuccOrd(a)) = let asT:((a ∈ a) ∨ (set(a) × (a = a))) = (λ(C:Prop). (λ(l:((a ∈ a) → C)). (λ(r:((set(a) × (a = a)) → C)). (r let asT:(set(a) × (a = a)) = ⟨h, refl(a)⟩ in asT)))) in asT in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-360 `thm_successor_not_equal` (Derived)

- **Identifier:** `thm_successor_not_equal` (`NBG-360`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set(a) → ((SuccOrd(a) = a) → 𝟘))`
- **Statement (ASCII):** `Pi(a:Class), (set(a) -> ((SuccOrd(a) = a) -> Void))`
- **Proof Term:** `(λ(a:Class). (λ(h:set(a)). (λ(e:(SuccOrd(a) = a)). thm_no_class_in_itself(a, transport(Class, (λ(q:Class). (a ∈ q)), SuccOrd(a), a, e, thm_member_of_successor(a, h))))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-361 `thm_successor_injective` (Derived)

- **Identifier:** `thm_successor_injective` (`NBG-361`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (set(a) → (set(b) → ((SuccOrd(a) = SuccOrd(b)) → (a = b))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (set(a) -> (set(b) -> ((SuccOrd(a) = SuccOrd(b)) -> (a = b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:set(a)). (λ(hb:set(b)). (λ(e:(SuccOrd(a) = SuccOrd(b))). (((let asT:Π(C:Prop), (((a ∈ b) → C) → (((a = b) → C) → C)) = (thm_successor_member_cases(a, b) transport(Class, (λ(w:Class). (a ∈ w)), SuccOrd(a), SuccOrd(b), e, thm_member_of_successor(a, ha))) in asT (a = b)) (λ(s1:(a ∈ b)). (((let asT:Π(C:Prop), (((b ∈ a) → C) → (((b = a) → C) → C)) = (thm_successor_member_cases(b, a) transport(Class, (λ(w:Class). (b ∈ w)), SuccOrd(b), SuccOrd(a), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) SuccOrd(a)) SuccOrd(b)) e), thm_member_of_successor(b, hb))) in asT (a = b)) (λ(t1:(b ∈ a)). false_elim((a = b), ((thm_no_two_cycle(b, a) t1) s1)))) (λ(t2:(b = a)). ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) a) t2))))) (λ(s2:(a = b)). s2)))))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-362 `thm_successor_least` (Derived)

- **Identifier:** `thm_successor_least` (`NBG-362`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (Ord(b) → ((a ∈ b) → (SuccOrd(a) ⊆ b)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (Ord(b) -> ((a in b) -> (SuccOrd(a) c= b)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(o:Ord(b)). (λ(h:(a ∈ b)). let asT:(SuccOrd(a) ⊆ b) = (λ(z:Class). (λ(hz:(z ∈ SuccOrd(a))). (((let asT:Π(C:Prop), (((z ∈ a) → C) → (((z = a) → C) → C)) = (thm_successor_member_cases(z, a) hz) in asT (z ∈ b)) (λ(s1:(z ∈ a)). (((thm_subset_member(a, b) ((thm_trans_member_subset(b, a) fst(o)) h)) z) s1))) (λ(s2:(z = a)). transport(Class, (λ(k:Class). (k ∈ b)), a, z, ((((λ(x:Class). (λ(y:Class). (λ(h1:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h1, refl(x))))) z) a) s2), h))))) in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-363 `thm_successor_member_or_equal` (Derived)

- **Identifier:** `thm_successor_member_or_equal` (`NBG-363`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), ∀(b∈On)(((a ∈ b) → ((SuccOrd(a) ∈ b) ∨ (SuccOrd(a) = b))))`
- **Statement (ASCII):** `Pi(a:Class), forall(b in On)(((a in b) -> ((SuccOrd(a) in b) \/ (SuccOrd(a) = b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(hb:(b ∈ On)). (λ(h:(a ∈ b)). (((thm_ordinal_subset_is_less_or_equal(SuccOrd(a), b) thm_successor_is_ordinal(a, ((thm_ordinal_member_in_on(b, a) snd(hb)) h))) hb) ((thm_successor_least(a, b) snd(hb)) h))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-364 `thm_successor_monotone` (Derived)

- **Identifier:** `thm_successor_monotone` (`NBG-364`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), ∀(b∈On)(((a ∈ b) → (SuccOrd(a) ∈ SuccOrd(b))))`
- **Statement (ASCII):** `Pi(a:Class), forall(b in On)(((a in b) -> (SuccOrd(a) in SuccOrd(b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(hb:(b ∈ On)). (λ(h:(a ∈ b)). (((let asT:Π(C:Prop), (((SuccOrd(a) ∈ b) → C) → (((SuccOrd(a) = b) → C) → C)) = ((thm_successor_member_or_equal(a, b) hb) h) in asT (SuccOrd(a) ∈ SuccOrd(b))) (λ(l:(SuccOrd(a) ∈ b)). (thm_member_in_successor(SuccOrd(a), b) l))) (λ(e:(SuccOrd(a) = b)). transport(Class, (λ(k:Class). (k ∈ SuccOrd(b))), b, SuccOrd(a), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) SuccOrd(a)) b) e), thm_member_of_successor(b, fst(hb)))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-365 `thm_union_of_successor` (Derived)

- **Identifier:** `thm_union_of_successor` (`NBG-365`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), (set(a) → (Tr(a) → (⋃(SuccOrd(a)) = a)))`
- **Statement (ASCII):** `Pi(a:Class), (set(a) -> (Tr(a) -> (Union(SuccOrd(a)) = a)))`
- **Proof Term:** `(λ(a:Class). (λ(hs:set(a)). (λ(ta:Tr(a)). (axm_extensionality(⋃(SuccOrd(a)), a) (λ(z:Class). let asT:((z ∈ ⋃(SuccOrd(a))) ↔ (z ∈ a)) = ⟨(λ(h:(z ∈ ⋃(SuccOrd(a)))). ((let asT:∃(x∈SuccOrd(a))((z ∈ x)) = h in asT (z ∈ a)) (λ(y:Class). (λ(hy:((y ∈ SuccOrd(a)) × (z ∈ y))). (((let asT:Π(C:Prop), (((y ∈ a) → C) → (((y = a) → C) → C)) = (thm_successor_member_cases(y, a) fst(hy)) in asT (z ∈ a)) (λ(s1:(y ∈ a)). (((thm_subset_member(y, a) ((thm_trans_member_subset(a, y) ta) s1)) z) snd(hy)))) (λ(s2:(y = a)). transport(Class, (λ(w:Class). (z ∈ w)), y, a, s2, snd(hy)))))))), (λ(h:(z ∈ a)). let asT:(z ∈ ⋃(SuccOrd(a))) = (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ SuccOrd(a)) × (z ∈ x)) → C)). ((k a) let asT:((a ∈ SuccOrd(a)) × (z ∈ a)) = ⟨thm_member_of_successor(a, hs), h⟩ in asT))) in asT)⟩ in asT)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-366 `thm_ordinal_successor_or_limit` (Derived)

- **Identifier:** `thm_ordinal_successor_or_limit` (`NBG-366`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)(((∃(b∈a)((a = SuccOrd(b)))) ∨ LimitOrd(a)))`
- **Statement (ASCII):** `forall(a in On)(((exists(b in a)((a = SuccOrd(b)))) \/ LimitOrd(a)))`
- **Proof Term:** `(λ(a:Class). (λ(h:(a ∈ On)). pst_dneg_elim(((∃(x∈a)((a = SuccOrd(x)))) ∨ LimitOrd(a)), (λ(n:(((∃(x∈a)((a = SuccOrd(x)))) ∨ LimitOrd(a)) → 𝟘)). (n (λ(C:Prop). (λ(l:((∃(x∈a)((a = SuccOrd(x)))) → C)). (λ(r:(LimitOrd(a) → C)). (r let asT:LimitOrd(a) = let asT:(Ord(a) × (∀(b∈a)((SuccOrd(b) ∈ a)))) = ⟨snd(h), (λ(b:Class). (λ(hb:(b ∈ a)). (((let asT:Π(C:Prop), (((SuccOrd(b) ∈ a) → C) → (((SuccOrd(b) = a) → C) → C)) = ((thm_successor_member_or_equal(b, a) h) hb) in asT (SuccOrd(b) ∈ a)) (λ(l:(SuccOrd(b) ∈ a)). l)) (λ(e:(SuccOrd(b) = a)). false_elim((SuccOrd(b) ∈ a), (n (λ(C:Prop). (λ(l:((∃(x∈a)((a = SuccOrd(x)))) → C)). (λ(r:(LimitOrd(a) → C)). (l (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ a) × (a = SuccOrd(x))) → C)). ((k b) let asT:((b ∈ a) × (a = SuccOrd(b))) = ⟨hb, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) SuccOrd(b)) a) e)⟩ in asT)))))))))))))⟩ in asT in asT)))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-367 `thm_relation_graph_edge` (Derived)

- **Identifier:** `thm_relation_graph_edge` (`NBG-367`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(R:(Class → (Class → Prop))), Π(s:Class), Π(t:Class), ((DOPair(s, t) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) ↔ ((s ∈ A) × ((t ∈ B) × ((R s) t))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(R:(Class -> (Class -> Prop))), Pi(s:Class), Pi(t:Class), ((DOPair(s, t) in Kappa((fun (p:Class). exists(x in A)(exists(y in B)(((p = DOPair(x, y)) * ((R x) y))))))) <-> ((s in A) * ((t in B) * ((R s) t))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(R:(Class → (Class → Prop))). (λ(s:Class). (λ(t:Class). let asT:((DOPair(s, t) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) ↔ ((s ∈ A) × ((t ∈ B) × ((R s) t)))) = ⟨(λ(h:(DOPair(s, t) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))). ((let asT:∃(x∈A)(∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))) = snd(let asT:(set(DOPair(s, t)) × (∃(x∈A)(∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))))) = h in asT) in asT ((s ∈ A) × ((t ∈ B) × ((R s) t)))) (λ(x:Class). (λ(hx:((x ∈ A) × (∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))))). ((snd(hx) ((s ∈ A) × ((t ∈ B) × ((R s) t)))) (λ(y:Class). (λ(hy:((y ∈ B) × ((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))). let asT:((s ∈ A) × ((t ∈ B) × ((R s) t))) = ⟨transport(Class, (λ(k:Class). (k ∈ A)), x, s, ((((λ(x1:Class). (λ(y1:Class). (λ(h:(x1 = y1)). transport(Class, (λ(w:Class). (w = x1)), x1, y1, h, refl(x1))))) s) x) fst((((thm_dunaev_pair_injectivity(s, t) x) y) fst(snd(hy))))), fst(hx)), let asT:((t ∈ B) × ((R s) t)) = ⟨transport(Class, (λ(k:Class). (k ∈ B)), y, t, ((((λ(x1:Class). (λ(y1:Class). (λ(h:(x1 = y1)). transport(Class, (λ(w:Class). (w = x1)), x1, y1, h, refl(x1))))) t) y) snd((((thm_dunaev_pair_injectivity(s, t) x) y) fst(snd(hy))))), fst(hy)), transport(Class, (λ(q:Class). ((R s) q)), y, t, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) t) y) snd((((thm_dunaev_pair_injectivity(s, t) x) y) fst(snd(hy))))), transport(Class, (λ(q:Class). ((R q) y)), x, s, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) s) x) fst((((thm_dunaev_pair_injectivity(s, t) x) y) fst(snd(hy))))), snd(snd(hy))))⟩ in asT⟩ in asT))))))), (λ(h:((s ∈ A) × ((t ∈ B) × ((R s) t)))). let asT:(DOPair(s, t) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) = let asT:(set(DOPair(s, t)) × (∃(x∈A)(∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y)))))) = ⟨(thm_dunaev_pair_set(s, t) let asT:(set(s) × set(t)) = ⟨(thm_member_is_set(s, A) fst(h)), (thm_member_is_set(t, B) fst(snd(h)))⟩ in asT), (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ A) × (∃(y∈B)(((DOPair(s, t) = DOPair(x, y)) × ((R x) y))))) → C)). ((k s) let asT:((s ∈ A) × (∃(y∈B)(((DOPair(s, t) = DOPair(s, y)) × ((R s) y))))) = ⟨fst(h), (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ B) × ((DOPair(s, t) = DOPair(s, x)) × ((R s) x))) → C)). ((k t) let asT:((t ∈ B) × ((DOPair(s, t) = DOPair(s, t)) × ((R s) t))) = ⟨fst(snd(h)), let asT:((DOPair(s, t) = DOPair(s, t)) × ((R s) t)) = ⟨refl(DOPair(s, t)), snd(snd(h))⟩ in asT⟩ in asT)))⟩ in asT)))⟩ in asT in asT)⟩ in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-368 `thm_rel_converse_edge` (Derived)

- **Identifier:** `thm_rel_converse_edge` (`NBG-368`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(s:Class), Π(t:Class), (set(s) → (set(t) → ((DOPair(s, t) ∈ RelConverse(R)) ↔ (DOPair(t, s) ∈ R))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(s:Class), Pi(t:Class), (set(s) -> (set(t) -> ((DOPair(s, t) in RelConverse(R)) <-> (DOPair(t, s) in R))))`
- **Proof Term:** `(λ(R:Class). (λ(s:Class). (λ(t:Class). (λ(hs:set(s)). (λ(ht:set(t)). let asT:((DOPair(s, t) ∈ RelConverse(R)) ↔ (DOPair(t, s) ∈ R)) = ⟨(λ(h:(DOPair(s, t) ∈ RelConverse(R))). ((snd(let asT:(set(DOPair(s, t)) × (∃(x:Class)(∃(y:Class)(((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R)))))) = h in asT) (DOPair(t, s) ∈ R)) (λ(x:Class). (λ(hx:∃(y:Class)(((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R)))). ((hx (DOPair(t, s) ∈ R)) (λ(y:Class). (λ(hy:((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R))). transport(Class, (λ(q:Class). (DOPair(t, q) ∈ R)), x, s, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) s) x) fst((((thm_dunaev_pair_injectivity(s, t) x) y) fst(hy)))), transport(Class, (λ(q:Class). (DOPair(q, x) ∈ R)), y, t, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) t) y) snd((((thm_dunaev_pair_injectivity(s, t) x) y) fst(hy)))), snd(hy)))))))))), (λ(h:(DOPair(t, s) ∈ R)). let asT:(DOPair(s, t) ∈ RelConverse(R)) = let asT:(set(DOPair(s, t)) × (∃(x:Class)(∃(y:Class)(((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R)))))) = ⟨(thm_dunaev_pair_set(s, t) let asT:(set(s) × set(t)) = ⟨hs, ht⟩ in asT), (λ(C:Prop). (λ(k:Π(x:Class), ((∃(y:Class)(((DOPair(s, t) = DOPair(x, y)) × (DOPair(y, x) ∈ R)))) → C)). ((k s) (λ(C:Prop). (λ(k:Π(y:Class), (((DOPair(s, t) = DOPair(s, y)) × (DOPair(y, s) ∈ R)) → C)). ((k t) let asT:((DOPair(s, t) = DOPair(s, t)) × (DOPair(t, s) ∈ R)) = ⟨refl(DOPair(s, t)), h⟩ in asT))))))⟩ in asT in asT)⟩ in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-369 `thm_dunaev_rel_inverse_involutive` (Derived)

- **Identifier:** `thm_dunaev_rel_inverse_involutive` (`NBG-369`, kind: `Derived`)
- **Statement (Unicode):** `Π(R:Class), Π(s:Class), Π(t:Class), (set(s) → (set(t) → ((DOPair(s, t) ∈ RelConverse(RelConverse(R))) ↔ (DOPair(s, t) ∈ R))))`
- **Statement (ASCII):** `Pi(R:Class), Pi(s:Class), Pi(t:Class), (set(s) -> (set(t) -> ((DOPair(s, t) in RelConverse(RelConverse(R))) <-> (DOPair(s, t) in R))))`
- **Proof Term:** `(λ(R:Class). (λ(s:Class). (λ(t:Class). (λ(hs:set(s)). (λ(ht:set(t)). let asT:((DOPair(s, t) ∈ RelConverse(RelConverse(R))) ↔ (DOPair(s, t) ∈ R)) = ⟨(λ(h:(DOPair(s, t) ∈ RelConverse(RelConverse(R)))). (fst((((thm_rel_converse_edge(R, t) s) ht) hs)) (fst((((thm_rel_converse_edge(RelConverse(R), s) t) hs) ht)) h))), (λ(h:(DOPair(s, t) ∈ R)). (snd((((thm_rel_converse_edge(RelConverse(R), s) t) hs) ht)) (snd((((thm_rel_converse_edge(R, t) s) ht) hs)) h)))⟩ in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-370 `thm_card_less_eq_by_relation` (Derived)

- **Identifier:** `thm_card_less_eq_by_relation` (`NBG-370`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(R:(Class → (Class → Prop))), ((∀(x∈A)(∃(y∈B)(((R x) y)))) → ((Π(x:Class), AtMostOne((λ(y:Class). ((R x) y)))) → ((Π(y:Class), AtMostOne((λ(x:Class). ((R x) y)))) → (A ≼ B))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(R:(Class -> (Class -> Prop))), ((forall(x in A)(exists(y in B)(((R x) y)))) -> ((Pi(x:Class), AtMostOne((fun (y:Class). ((R x) y)))) -> ((Pi(y:Class), AtMostOne((fun (x:Class). ((R x) y)))) -> (A <= B))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(R:(Class → (Class → Prop))). (λ(total:∀(x∈A)(∃(x1∈B)(((R x) x1)))). (λ(single:Π(x:Class), AtMostOne((λ(y:Class). ((R x) y)))). (λ(injective:Π(y:Class), AtMostOne((λ(x:Class). ((R x) y)))). let asT:(A ≼ B) = (λ(C:Prop). (λ(k:Π(x:Class), (((x : A → B) × Injective(x)) → C)). ((k Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) let asT:((Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))) : A → B) × Injective(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))) = ⟨let asT:(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))) : A → B) = let asT:(function(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) × ((∀(p∈Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))))))) = ⟨let asT:function(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) = (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(e:((DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) × (DOPair(x, z) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))))). ((((let asT:Π(x1:Class), Π(u:Class), (((R x) x1) → (((R x) u) → (x1 = u))) = (single x) in asT y) z) snd(snd((fst((((thm_relation_graph_edge(A, B) R) x) y)) fst(e))))) snd(snd((fst((((thm_relation_graph_edge(A, B) R) x) z)) snd(e))))))))) in asT, let asT:((∀(p∈Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(x1∈B)((DOPair(x, x1) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))))))) = ⟨(λ(p:Class). (λ(hp:(p ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))). ((let asT:∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))) = snd(let asT:(set(p) × (∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))) = hp in asT) in asT ∃(x∈A)(∃(y∈B)((p = DOPair(x, y))))) (λ(x:Class). (λ(hx:((x ∈ A) × (∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))). (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ A) × (∃(y∈B)((p = DOPair(x1, y))))) → C)). ((k x) let asT:((x ∈ A) × (∃(y∈B)((p = DOPair(x, y))))) = ⟨fst(hx), ((snd(hx) ∃(y∈B)((p = DOPair(x, y)))) (λ(y:Class). (λ(hy:((y ∈ B) × ((p = DOPair(x, y)) × ((R x) y)))). (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ B) × (p = DOPair(x, x1))) → C)). ((k y) let asT:((y ∈ B) × (p = DOPair(x, y))) = ⟨fst(hy), fst(snd(hy))⟩ in asT))))))⟩ in asT)))))))), (λ(x:Class). (λ(hx:(x ∈ A)). ((((total x) hx) ∃(x1∈B)((DOPair(x, x1) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))))) (λ(y:Class). (λ(hy:((y ∈ B) × ((R x) y))). (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ B) × (DOPair(x, x1) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))) → C)). ((k y) let asT:((y ∈ B) × (DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))) = ⟨fst(hy), (snd((((thm_relation_graph_edge(A, B) R) x) y)) let asT:((x ∈ A) × ((y ∈ B) × ((R x) y))) = ⟨hx, hy⟩ in asT)⟩ in asT))))))))⟩ in asT⟩ in asT in asT, let asT:Injective(Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))) = (λ(y:Class). let asT:AtMostOne((λ(x:Class). (DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y))))))))) = (λ(x:Class). (λ(u:Class). (λ(e:(DOPair(x, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))). (λ(f:(DOPair(u, y) ∈ Kappa((λ(p:Class). ∃(x∈A)(∃(y∈B)(((p = DOPair(x, y)) × ((R x) y)))))))). ((((let asT:Π(x:Class), Π(u:Class), (((R x) y) → (((R u) y) → (x = u))) = (injective y) in asT x) u) snd(snd((fst((((thm_relation_graph_edge(A, B) R) x) y)) e)))) snd(snd((fst((((thm_relation_graph_edge(A, B) R) u) y)) f)))))))) in asT) in asT⟩ in asT))) in asT))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-371 `thm_subclass_implies_card_less_eq` (Derived)

- **Identifier:** `thm_subclass_implies_card_less_eq` (`NBG-371`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ⊆ B) → (A ≼ B))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A c= B) -> (A <= B))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(s:(A ⊆ B)). ((((thm_card_less_eq_by_relation(A, B) (λ(v:Class). (λ(w:Class). (v = w)))) (λ(x:Class). (λ(hx:(x ∈ A)). (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ B) × (x = y)) → C)). ((k x) let asT:((x ∈ B) × (x = x)) = ⟨(((thm_subset_member(A, B) s) x) hx), refl(x)⟩ in asT)))))) (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(e:(x = y)). (λ(f:(x = z)). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) y) x) z) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) x) y) e)) f))))))) (λ(y:Class). (λ(x:Class). (λ(u:Class). (λ(e:(x = y)). (λ(f:(u = y)). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) y) u) e) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) u) y) f)))))))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-372 `thm_card_less_eq_reflexive` (Derived)

- **Identifier:** `thm_card_less_eq_reflexive` (`NBG-372`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (A ≼ A)`
- **Statement (ASCII):** `Pi(A:Class), (A <= A)`
- **Proof Term:** `(λ(A:Class). (thm_subclass_implies_card_less_eq(A, A) let asT:(A ⊆ A) = (λ(z:Class). (λ(hz:(z ∈ A)). hz)) in asT))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-373 `thm_empty_class_card_less_eq` (Derived)

- **Identifier:** `thm_empty_class_card_less_eq` (`NBG-373`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (∅ ≼ A)`
- **Statement (ASCII):** `Pi(A:Class), (EmptySet <= A)`
- **Proof Term:** `(λ(A:Class). (thm_subclass_implies_card_less_eq(∅, A) thm_emptyset_subset_all(A)))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-374 `thm_class_card_less_eq_universal_class` (Derived)

- **Identifier:** `thm_class_card_less_eq_universal_class` (`NBG-374`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (A ≼ V)`
- **Statement (ASCII):** `Pi(A:Class), (A <= V)`
- **Proof Term:** `(λ(A:Class). (thm_subclass_implies_card_less_eq(A, V) thm_subset_v(A)))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-375 `thm_rel_comp_total` (Derived)

- **Identifier:** `thm_rel_comp_total` (`NBG-375`, kind: `Derived`)
- **Statement (Unicode):** `Π(f:Class), Π(g:Class), Π(A:Class), Π(B:Class), Π(C:Class), ((f : A → B) → ((g : B → C) → ∀(x∈A)(∃(z∈C)(∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, z) ∈ g)))))))`
- **Statement (ASCII):** `Pi(f:Class), Pi(g:Class), Pi(A:Class), Pi(B:Class), Pi(C:Class), ((f : A -> B) -> ((g : B -> C) -> forall(x in A)(exists(z in C)(exists(x1:Class)(((DOPair(x, x1) in f) * (DOPair(x1, z) in g)))))))`
- **Proof Term:** `(λ(f:Class). (λ(g:Class). (λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(mf:(f : A → B)). (λ(mg:(g : B → C)). (λ(x:Class). (λ(hx:(x ∈ A)). ((((((thm_class_map_total(f, A) B) mf) x) hx) ∃(z∈C)(∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, z) ∈ g))))) (λ(y:Class). (λ(hy:((y ∈ B) × (DOPair(x, y) ∈ f))). ((((((thm_class_map_total(g, B) C) mg) y) fst(hy)) ∃(z∈C)(∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, z) ∈ g))))) (λ(z:Class). (λ(hz:((z ∈ C) × (DOPair(y, z) ∈ g))). (λ(C1:Prop). (λ(k:Π(z1:Class), (((z1 ∈ C) × (∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, z1) ∈ g))))) → C1)). ((k z) let asT:((z ∈ C) × (∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, z) ∈ g))))) = ⟨fst(hz), (λ(C:Prop). (λ(k:Π(x1:Class), (((DOPair(x, x1) ∈ f) × (DOPair(x1, z) ∈ g)) → C)). ((k y) let asT:((DOPair(x, y) ∈ f) × (DOPair(y, z) ∈ g)) = ⟨snd(hy), snd(hz)⟩ in asT)))⟩ in asT))))))))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-376 `thm_rel_comp_functional` (Derived)

- **Identifier:** `thm_rel_comp_functional` (`NBG-376`, kind: `Derived`)
- **Statement (Unicode):** `Π(f:Class), Π(g:Class), (function(f) → (function(g) → Π(x:Class), AtMostOne((λ(y:Class). ∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, y) ∈ g)))))))`
- **Statement (ASCII):** `Pi(f:Class), Pi(g:Class), (function(f) -> (function(g) -> Pi(x:Class), AtMostOne((fun (y:Class). exists(x1:Class)(((DOPair(x, x1) in f) * (DOPair(x1, y) in g)))))))`
- **Proof Term:** `(λ(f:Class). (λ(g:Class). (λ(ff:function(f)). (λ(fg:function(g)). (λ(x:Class). let asT:AtMostOne((λ(y:Class). ∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, y) ∈ g))))) = (λ(y:Class). (λ(z:Class). (λ(e:∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, y) ∈ g)))). (λ(e':∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, z) ∈ g)))). ((let asT:∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, y) ∈ g))) = e in asT (y = z)) (λ(m:Class). (λ(hm:((DOPair(x, m) ∈ f) × (DOPair(m, y) ∈ g))). ((let asT:∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, z) ∈ g))) = e' in asT (y = z)) (λ(n:Class). (λ(hn:((DOPair(x, n) ∈ f) × (DOPair(n, z) ∈ g))). ((((thm_func_unique(g, fg) n) y) z) let asT:((DOPair(n, y) ∈ g) × (DOPair(n, z) ∈ g)) = ⟨transport(Class, (λ(q:Class). (DOPair(q, y) ∈ g)), m, n, ((((thm_func_unique(f, ff) x) m) n) let asT:((DOPair(x, m) ∈ f) × (DOPair(x, n) ∈ f)) = ⟨fst(hm), fst(hn)⟩ in asT), snd(hm)), snd(hn)⟩ in asT))))))))))) in asT)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-377 `thm_rel_comp_injective` (Derived)

- **Identifier:** `thm_rel_comp_injective` (`NBG-377`, kind: `Derived`)
- **Statement (Unicode):** `Π(f:Class), Π(g:Class), (Injective(f) → (Injective(g) → Π(y:Class), AtMostOne((λ(x:Class). ∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, y) ∈ g)))))))`
- **Statement (ASCII):** `Pi(f:Class), Pi(g:Class), (Injective(f) -> (Injective(g) -> Pi(y:Class), AtMostOne((fun (x:Class). exists(x1:Class)(((DOPair(x, x1) in f) * (DOPair(x1, y) in g)))))))`
- **Proof Term:** `(λ(f:Class). (λ(g:Class). (λ(jf:Injective(f)). (λ(jg:Injective(g)). (λ(y:Class). let asT:AtMostOne((λ(x:Class). ∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, y) ∈ g))))) = (λ(x:Class). (λ(u:Class). (λ(e:∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, y) ∈ g)))). (λ(e':∃(x:Class)(((DOPair(u, x) ∈ f) × (DOPair(x, y) ∈ g)))). ((let asT:∃(x1:Class)(((DOPair(x, x1) ∈ f) × (DOPair(x1, y) ∈ g))) = e in asT (x = u)) (λ(m:Class). (λ(hm:((DOPair(x, m) ∈ f) × (DOPair(m, y) ∈ g))). ((let asT:∃(x:Class)(((DOPair(u, x) ∈ f) × (DOPair(x, y) ∈ g))) = e' in asT (x = u)) (λ(n:Class). (λ(hn:((DOPair(u, n) ∈ f) × (DOPair(n, y) ∈ g))). (((((thm_injective_unique(f, jf) n) x) u) transport(Class, (λ(q:Class). (DOPair(x, q) ∈ f)), m, n, (((((thm_injective_unique(g, jg) y) m) n) snd(hm)) snd(hn)), fst(hm))) fst(hn)))))))))))) in asT)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-378 `thm_card_less_eq_transitive` (Derived)

- **Identifier:** `thm_card_less_eq_transitive` (`NBG-378`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ≼ B) → ((B ≼ C) → (A ≼ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A <= B) -> ((B <= C) -> (A <= C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(h:(A ≼ B)). (λ(k:(B ≼ C)). ((let asT:∃(x:Class)(((x : A → B) × Injective(x))) = h in asT (A ≼ C)) (λ(f:Class). (λ(mf:((f : A → B) × Injective(f))). ((let asT:∃(x:Class)(((x : B → C) × Injective(x))) = k in asT (A ≼ C)) (λ(g:Class). (λ(mg:((g : B → C) × Injective(g))). ((((thm_card_less_eq_by_relation(A, C) (λ(v:Class). (λ(w:Class). ∃(x:Class)(((DOPair(v, x) ∈ f) × (DOPair(x, w) ∈ g)))))) (((((thm_rel_comp_total(f, g) A) B) C) fst(mf)) fst(mg))) ((thm_rel_comp_functional(f, g) ((thm_class_map_func(f, A) B) fst(mf))) ((thm_class_map_func(g, B) C) fst(mg)))) ((thm_rel_comp_injective(f, g) snd(mf)) snd(mg))))))))))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-379 `thm_card_less_then_less_eq` (Derived)

- **Identifier:** `thm_card_less_then_less_eq` (`NBG-379`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ≺ B) → ((B ≼ C) → (A ≺ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A < B) -> ((B <= C) -> (A < C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(h:(A ≺ B)). (λ(k:(B ≼ C)). let asT:(A ≺ C) = (λ(e:(C ≼ A)). (let asT:((B ≼ A) → 𝟘) = h in asT (((thm_card_less_eq_transitive(B, C) A) k) e))) in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-380 `thm_card_less_eq_then_less` (Derived)

- **Identifier:** `thm_card_less_eq_then_less` (`NBG-380`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), Π(C:Class), ((A ≼ B) → ((B ≺ C) → (A ≺ C)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), Pi(C:Class), ((A <= B) -> ((B < C) -> (A < C)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(h:(A ≼ B)). (λ(k:(B ≺ C)). let asT:(A ≺ C) = (λ(e:(C ≼ A)). (let asT:((C ≼ B) → 𝟘) = k in asT (((thm_card_less_eq_transitive(C, A) B) e) h))) in asT)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-381 `thm_power_not_card_less_eq` (Derived)

- **Identifier:** `thm_power_not_card_less_eq` (`NBG-381`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (set(A) → ((𝒫(A) ≼ A) → 𝟘))`
- **Statement (ASCII):** `Pi(A:Class), (set(A) -> ((Power(A) <= A) -> Void))`
- **Proof Term:** `(λ(A:Class). (λ(hs:set(A)). (λ(h:(𝒫(A) ≼ A)). ((let asT:∃(x:Class)(((x : 𝒫(A) → A) × Injective(x))) = h in asT 𝟘) (λ(f:Class). (λ(mf:((f : 𝒫(A) → A) × Injective(f))). ((((((thm_class_map_total(f, 𝒫(A)) A) fst(mf)) Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) let asT:(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ∈ 𝒫(A)) = let asT:(set(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘)))))))) × (Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ⊆ A)) = ⟨(axm_heredity(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), A) let asT:((Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))) ⊆ A) × set(A)) = ⟨thm_cantor_diagonal_subset(A, f), hs⟩ in asT), thm_cantor_diagonal_subset(A, f)⟩ in asT in asT) 𝟘) (λ(d:Class). (λ(hd:((d ∈ A) × (DOPair(Kappa((λ(v:Class). ((v ∈ A) × (∃(w:Class)(((DOPair(w, v) ∈ f) × ((v ∈ w) → 𝟘))))))), d) ∈ f))). ((((thm_cantor_diagonal_not_value(A, f) d) fst(hd)) snd(hd)) (thm_injective_unique(f, snd(mf)) d)))))))))))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-382 `thm_set_card_less_than_power` (Derived)

- **Identifier:** `thm_set_card_less_than_power` (`NBG-382`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (set(A) → (A ≺ 𝒫(A)))`
- **Statement (ASCII):** `Pi(A:Class), (set(A) -> (A < Power(A)))`
- **Proof Term:** `(λ(A:Class). (λ(hs:set(A)). let asT:(A ≺ 𝒫(A)) = thm_power_not_card_less_eq(A, hs) in asT))`
- **Axioms Used:** `axm_heredity`
- **Definitions Used:** `(none)`

### NBG-383 `thm_set_less_than_universal_class` (Derived)

- **Identifier:** `thm_set_less_than_universal_class` (`NBG-383`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), (set(A) → (A ≺ V))`
- **Statement (ASCII):** `Pi(A:Class), (set(A) -> (A < V))`
- **Proof Term:** `(λ(A:Class). (λ(hs:set(A)). (((thm_card_less_then_less_eq(A, 𝒫(A)) V) thm_set_card_less_than_power(A, hs)) thm_class_card_less_eq_universal_class(𝒫(A)))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-384 `thm_universe_not_card_less_eq_member` (Derived)

- **Identifier:** `thm_universe_not_card_less_eq_member` (`NBG-384`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), (class-preuniverse(U) → ((a ∈ U) → ((U ≼ a) → 𝟘)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), (class-preuniverse(U) -> ((a in U) -> ((U <= a) -> Void)))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(pre:class-preuniverse(U)). (λ(ha:(a ∈ U)). (λ(h:(U ≼ a)). (thm_power_not_card_less_eq(a, (thm_member_is_set(a, U) ha)) (((thm_card_less_eq_transitive(𝒫(a), U) a) (thm_subclass_implies_card_less_eq(𝒫(a), U) ((thm_trans_member_subset(U, 𝒫(a)) thm_preuniverse_trans(U, pre)) ((let asT:∀(B∈U)((𝒫(B) ∈ U)) = thm_preuniverse_powerful(U, pre) in asT a) ha)))) h)))))))`
- **Axioms Used:** `axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-385 `thm_universe_inter_on_is_ordinal` (Derived)

- **Identifier:** `thm_universe_inter_on_is_ordinal` (`NBG-385`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (Tr(U) → Ord((U ∩ On)))`
- **Statement (ASCII):** `Pi(U:Class), (Tr(U) -> Ord((U n* On)))`
- **Proof Term:** `(λ(U:Class). (λ(t:Tr(U)). let asT:Ord((U ∩ On)) = let asT:(Tr((U ∩ On)) × (∀(B∈(U ∩ On))(Tr(B)))) = ⟨let asT:Tr((U ∩ On)) = (λ(B:Class). (λ(k:(B ∈ (U ∩ On))). let asT:(B ⊆ (U ∩ On)) = (λ(z:Class). (λ(hz:(z ∈ B)). let asT:(z ∈ (U ∩ On)) = let asT:((z ∈ U) × (z ∈ On)) = ⟨(((thm_subset_member(B, U) ((thm_trans_member_subset(U, B) t) fst(let asT:((B ∈ U) × (B ∈ On)) = k in asT))) z) hz), ((thm_ordinal_member_in_on(B, z) snd(snd(let asT:((B ∈ U) × (B ∈ On)) = k in asT))) hz)⟩ in asT in asT)) in asT)) in asT, (λ(B:Class). (λ(k:(B ∈ (U ∩ On))). fst(snd(snd(let asT:((B ∈ U) × (B ∈ On)) = k in asT)))))⟩ in asT in asT))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-386 `thm_universe_inter_on_not_member` (Derived)

- **Identifier:** `thm_universe_inter_on_not_member` (`NBG-386`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (Tr(U) → (((U ∩ On) ∈ U) → 𝟘))`
- **Statement (ASCII):** `Pi(U:Class), (Tr(U) -> (((U n* On) in U) -> Void))`
- **Proof Term:** `(λ(U:Class). (λ(t:Tr(U)). (λ(h:((U ∩ On) ∈ U)). thm_no_class_in_itself((U ∩ On), let asT:((U ∩ On) ∈ (U ∩ On)) = let asT:(((U ∩ On) ∈ U) × ((U ∩ On) ∈ On)) = ⟨h, let asT:((U ∩ On) ∈ On) = let asT:(set((U ∩ On)) × Ord((U ∩ On))) = ⟨(thm_member_is_set((U ∩ On), U) h), thm_universe_inter_on_is_ordinal(U, t)⟩ in asT in asT⟩ in asT in asT))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-387 `thm_universe_card_less_eq_its_ordinals` (Derived)

- **Identifier:** `thm_universe_card_less_eq_its_ordinals` (`NBG-387`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (class-preuniverse(U) → (U ≼ (U ∩ On)))`
- **Statement (ASCII):** `Pi(U:Class), (class-preuniverse(U) -> (U <= (U n* On)))`
- **Proof Term:** `(λ(U:Class). (λ(pre:class-preuniverse(U)). pst_dneg_elim((U ≼ (U ∩ On)), (λ(n:((U ≼ (U ∩ On)) → 𝟘)). ((fst(((let asT:Π(B:Class), ((B ⊆ U) → ((((B ∈ U) → 𝟘) → ((B ≺ U) → 𝟘)) × (((B ≺ U) → 𝟘) → ((B ∈ U) → 𝟘)))) = thm_preuniverse_tight(U, pre) in asT (U ∩ On)) thm_inter_subset_left(U, On))) thm_universe_inter_on_not_member(U, thm_preuniverse_trans(U, pre))) let asT:((U ∩ On) ≺ U) = n in asT)))))`
- **Axioms Used:** `pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-388 `thm_ordinals_not_card_less_eq_ordinal` (Derived)

- **Identifier:** `thm_ordinals_not_card_less_eq_ordinal` (`NBG-388`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)(((On ≼ a) → 𝟘))`
- **Statement (ASCII):** `forall(a in On)(((On <= a) -> Void))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). (λ(h:(On ≼ a)). ((axm_tarski_universes(a, fst(ha)) 𝟘) (λ(U:Class). (λ(hU:(universe(U) × (a ∈ U))). (((thm_universe_not_card_less_eq_member(U, a) thm_universe_preuniverse(U, fst(hU))) snd(hU)) (((thm_card_less_eq_transitive(U, (U ∩ On)) a) thm_universe_card_less_eq_its_ordinals(U, thm_universe_preuniverse(U, fst(hU)))) (((thm_card_less_eq_transitive((U ∩ On), On) a) (thm_subclass_implies_card_less_eq((U ∩ On), On) let asT:((U ∩ On) ⊆ On) = (λ(z:Class). (λ(hz:(z ∈ (U ∩ On))). snd(let asT:((z ∈ U) × (z ∈ On)) = hz in asT))) in asT)) h)))))))))`
- **Axioms Used:** `axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-389 `thm_set_card_less_eq_some_ordinal` (Derived)

- **Identifier:** `thm_set_card_less_eq_some_ordinal` (`NBG-389`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), (set(K) → ∃(a∈On)((K ≼ a)))`
- **Statement (ASCII):** `Pi(K:Class), (set(K) -> exists(a in On)((K <= a)))`
- **Proof Term:** `(λ(K:Class). (λ(hs:set(K)). ((axm_tarski_universes(K, hs) ∃(x∈On)((K ≼ x))) (λ(U:Class). (λ(hU:(universe(U) × (K ∈ U))). (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ On) × (K ≼ x)) → C)). ((k (U ∩ On)) let asT:(((U ∩ On) ∈ On) × (K ≼ (U ∩ On))) = ⟨let asT:((U ∩ On) ∈ On) = let asT:(set((U ∩ On)) × Ord((U ∩ On))) = ⟨(axm_heredity((U ∩ On), U) let asT:(((U ∩ On) ⊆ U) × set(U)) = ⟨thm_inter_subset_left(U, On), thm_universe_set(U, fst(hU))⟩ in asT), thm_universe_inter_on_is_ordinal(U, thm_preuniverse_trans(U, thm_universe_preuniverse(U, fst(hU))))⟩ in asT in asT, (((thm_card_less_eq_transitive(K, U) (U ∩ On)) (thm_subclass_implies_card_less_eq(K, U) ((thm_trans_member_subset(U, K) thm_preuniverse_trans(U, thm_universe_preuniverse(U, fst(hU)))) snd(hU)))) thm_universe_card_less_eq_its_ordinals(U, thm_universe_preuniverse(U, fst(hU))))⟩ in asT))))))))`
- **Axioms Used:** `axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-390 `thm_cardinality_without_ordinal_bound` (Derived)

- **Identifier:** `thm_cardinality_without_ordinal_bound` (`NBG-390`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ((∀(a∈On)(((K ≼ a) → 𝟘))) → (CardOf(K) = On))`
- **Statement (ASCII):** `Pi(K:Class), ((forall(a in On)(((K <= a) -> Void))) -> (CardOf(K) = On))`
- **Proof Term:** `(λ(K:Class). (λ(no:∀(a∈On)(((K ≼ a) → 𝟘))). (axm_extensionality(CardOf(K), On) (λ(z:Class). let asT:((z ∈ CardOf(K)) ↔ (z ∈ On)) = ⟨(λ(hz:(z ∈ CardOf(K))). (thm_cardinality_member_on(K, z) hz)), (λ(hz:(z ∈ On)). ((thm_cardinality_member_intro(K, z) hz) (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(K ≼ y)). false_elim((z ∈ y), (((no y) hy) le)))) (thm_card_bound_on(K, y) hb)) (thm_card_bound_le(K, y) hb))))))⟩ in asT))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-391 `thm_cardinality_of_ordinals` (Derived)

- **Identifier:** `thm_cardinality_of_ordinals` (`NBG-391`, kind: `Derived`)
- **Statement (Unicode):** `(CardOf(On) = On)`
- **Statement (ASCII):** `(CardOf(On) = On)`
- **Proof Term:** `thm_cardinality_without_ordinal_bound(On, thm_ordinals_not_card_less_eq_ordinal)`
- **Axioms Used:** `axm_extensionality, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-392 `thm_cardinality_of_universal_class` (Derived)

- **Identifier:** `thm_cardinality_of_universal_class` (`NBG-392`, kind: `Derived`)
- **Statement (Unicode):** `(CardOf(V) = On)`
- **Statement (ASCII):** `(CardOf(V) = On)`
- **Proof Term:** `thm_cardinality_without_ordinal_bound(V, (λ(a:Class). (λ(ha:(a ∈ On)). let asT:((V ≼ a) → 𝟘) = thm_set_less_than_universal_class(a, fst(ha)) in asT)))`
- **Axioms Used:** `axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-393 `thm_ordinals_is_cardinal` (Derived)

- **Identifier:** `thm_ordinals_is_cardinal` (`NBG-393`, kind: `Derived`)
- **Statement (Unicode):** `Card(On)`
- **Statement (ASCII):** `Card(On)`
- **Proof Term:** `let asT:Card(On) = (λ(C:Prop). (λ(k:Π(K:Class), ((CardOf(K) = On) → C)). ((k On) thm_cardinality_of_ordinals))) in asT`
- **Axioms Used:** `axm_extensionality, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-394 `thm_cardinality_is_ordinal` (Derived)

- **Identifier:** `thm_cardinality_is_ordinal` (`NBG-394`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), Ord(CardOf(K))`
- **Statement (ASCII):** `Pi(K:Class), Ord(CardOf(K))`
- **Proof Term:** `(λ(K:Class). let asT:Ord(CardOf(K)) = let asT:(Tr(CardOf(K)) × (∀(B∈CardOf(K))(Tr(B)))) = ⟨let asT:Tr(CardOf(K)) = (λ(B:Class). (λ(k:(B ∈ CardOf(K))). let asT:(B ⊆ CardOf(K)) = (λ(z:Class). (λ(hz:(z ∈ B)). ((thm_cardinality_member_intro(K, z) ((thm_ordinal_member_in_on(B, z) snd((thm_cardinality_member_on(K, B) k))) hz)) (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(K ≼ y)). (((thm_subset_member(B, y) ((thm_trans_member_subset(y, B) fst(snd(hy))) (((thm_cardinality_member_below(K, B) k) y) ((thm_card_bound_intro(K, y) hy) le)))) z) hz))) (thm_card_bound_on(K, y) hb)) (thm_card_bound_le(K, y) hb))))))) in asT)) in asT, (λ(B:Class). (λ(k:(B ∈ CardOf(K))). fst(snd((thm_cardinality_member_on(K, B) k)))))⟩ in asT in asT)`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-395 `thm_cardinality_monotone` (Derived)

- **Identifier:** `thm_cardinality_monotone` (`NBG-395`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ≼ B) → (CardOf(A) ⊆ CardOf(B)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A <= B) -> (CardOf(A) c= CardOf(B)))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(h:(A ≼ B)). let asT:(CardOf(A) ⊆ CardOf(B)) = (λ(z:Class). (λ(hz:(z ∈ CardOf(A))). ((thm_cardinality_member_intro(B, z) (thm_cardinality_member_on(A, z) hz)) (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (B ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(B ≼ y)). (((thm_cardinality_member_below(A, z) hz) y) ((thm_card_bound_intro(A, y) hy) (((thm_card_less_eq_transitive(A, B) y) h) le))))) (thm_card_bound_on(B, y) hb)) (thm_card_bound_le(B, y) hb))))))) in asT)))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-396 `thm_equinumerous_classes_same_cardinality` (Derived)

- **Identifier:** `thm_equinumerous_classes_same_cardinality` (`NBG-396`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(B:Class), ((A ≼ B) → ((B ≼ A) → (CardOf(A) = CardOf(B))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(B:Class), ((A <= B) -> ((B <= A) -> (CardOf(A) = CardOf(B))))`
- **Proof Term:** `(λ(A:Class). (λ(B:Class). (λ(h:(A ≼ B)). (λ(k:(B ≼ A)). (axm_extensionality(CardOf(A), CardOf(B)) (λ(z:Class). let asT:((z ∈ CardOf(A)) ↔ (z ∈ CardOf(B))) = ⟨(λ(hz:(z ∈ CardOf(A))). (((thm_subset_member(CardOf(A), CardOf(B)) (thm_cardinality_monotone(A, B) h)) z) hz)), (λ(hz:(z ∈ CardOf(B))). (((thm_subset_member(CardOf(B), CardOf(A)) (thm_cardinality_monotone(B, A) k)) z) hz))⟩ in asT))))))`
- **Axioms Used:** `axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-397 `thm_cardinality_below_ordinal_bound` (Derived)

- **Identifier:** `thm_cardinality_below_ordinal_bound` (`NBG-397`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ∀(a∈On)(((K ≼ a) → (CardOf(K) ⊆ a)))`
- **Statement (ASCII):** `Pi(K:Class), forall(a in On)(((K <= a) -> (CardOf(K) c= a)))`
- **Proof Term:** `(λ(K:Class). (λ(a:Class). (λ(ha:(a ∈ On)). (λ(h:(K ≼ a)). let asT:(CardOf(K) ⊆ a) = (λ(z:Class). (λ(hz:(z ∈ CardOf(K))). (((thm_cardinality_member_below(K, z) hz) a) ((thm_card_bound_intro(K, a) ha) h)))) in asT))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-398 `thm_cardinality_is_least_bound` (Derived)

- **Identifier:** `thm_cardinality_is_least_bound` (`NBG-398`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), ((∃(a∈On)((K ≼ a))) → ((CardOf(K) ∈ On) × (K ≼ CardOf(K))))`
- **Statement (ASCII):** `Pi(K:Class), ((exists(a in On)((K <= a))) -> ((CardOf(K) in On) * (K <= CardOf(K))))`
- **Proof Term:** `(λ(K:Class). (λ(h:∃(x∈On)((K ≼ x))). (((thm_least_ordinal(Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))), let asT:(Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))) ⊆ On) = (λ(x:Class). (λ(hx:(x ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). (thm_card_bound_on(K, x) hx))) in asT) ((h ∃(x:Class)((x ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a))))))) (λ(a:Class). (λ(ha:((a ∈ On) × (K ≼ a))). (λ(C:Prop). (λ(k:∀(x∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))(C)). ((k a) ((thm_card_bound_intro(K, a) fst(ha)) snd(ha))))))))) ((CardOf(K) ∈ On) × (K ≼ CardOf(K)))) (λ(m:Class). (λ(hm:((m ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a))))) × (∀(y∈Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))((m ⊆ y))))). transport(Class, (λ(q:Class). ((q ∈ On) × (K ≼ q))), m, CardOf(K), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) CardOf(K)) m) (axm_extensionality(CardOf(K), m) (λ(z:Class). let asT:((z ∈ CardOf(K)) ↔ (z ∈ m)) = ⟨(λ(hz:(z ∈ CardOf(K))). (((thm_subset_member(CardOf(K), m) ((thm_cardinality_below_ordinal_bound(K, m) (thm_card_bound_on(K, m) fst(hm))) (thm_card_bound_le(K, m) fst(hm)))) z) hz)), (λ(hz:(z ∈ m)). (((thm_subset_member(m, CardOf(K)) let asT:(m ⊆ CardOf(K)) = (λ(z:Class). (λ(hz:(z ∈ m)). ((thm_cardinality_member_intro(K, z) ((thm_ordinal_member_in_on(m, z) snd((thm_card_bound_on(K, m) fst(hm)))) hz)) (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (K ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(K ≼ y)). (((thm_subset_member(m, y) ((snd(hm) y) ((thm_card_bound_intro(K, y) hy) le))) z) hz))) (thm_card_bound_on(K, y) hb)) (thm_card_bound_le(K, y) hb))))))) in asT) z) hz))⟩ in asT))), let asT:((m ∈ On) × (K ≼ m)) = ⟨(thm_card_bound_on(K, m) fst(hm)), (thm_card_bound_le(K, m) fst(hm))⟩ in asT))))))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-399 `thm_set_card_less_eq_own_cardinality` (Derived)

- **Identifier:** `thm_set_card_less_eq_own_cardinality` (`NBG-399`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), (set(K) → ((CardOf(K) ∈ On) × (K ≼ CardOf(K))))`
- **Statement (ASCII):** `Pi(K:Class), (set(K) -> ((CardOf(K) in On) * (K <= CardOf(K))))`
- **Proof Term:** `(λ(K:Class). (λ(hs:set(K)). thm_cardinality_is_least_bound(K, thm_set_card_less_eq_some_ordinal(K, hs))))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim, axm_regularity, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-400 `thm_cardinality_idempotent` (Derived)

- **Identifier:** `thm_cardinality_idempotent` (`NBG-400`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), (CardOf(CardOf(K)) = CardOf(K))`
- **Statement (ASCII):** `Pi(K:Class), (CardOf(CardOf(K)) = CardOf(K))`
- **Proof Term:** `(λ(K:Class). pst_dneg_elim((CardOf(CardOf(K)) = CardOf(K)), (λ(n:((CardOf(CardOf(K)) = CardOf(K)) → 𝟘)). ((λ(nb:((∃(a∈On)((K ≼ a))) → 𝟘)). (n transport(Class, (λ(q:Class). (CardOf(q) = q)), On, CardOf(K), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) CardOf(K)) On) thm_cardinality_without_ordinal_bound(K, (λ(a:Class). (λ(ha:(a ∈ On)). (λ(le:(K ≼ a)). (nb (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ On) × (K ≼ x)) → C)). ((k a) let asT:((a ∈ On) × (K ≼ a)) = ⟨ha, le⟩ in asT))))))))), thm_cardinality_of_ordinals))) (λ(b:∃(a∈On)((K ≼ a))). (n (axm_extensionality(CardOf(CardOf(K)), CardOf(K)) (λ(z:Class). let asT:((z ∈ CardOf(CardOf(K))) ↔ (z ∈ CardOf(K))) = ⟨(λ(hz:(z ∈ CardOf(CardOf(K)))). (((thm_subset_member(CardOf(CardOf(K)), CardOf(K)) ((thm_cardinality_below_ordinal_bound(CardOf(K), CardOf(K)) fst(thm_cardinality_is_least_bound(K, b))) thm_card_less_eq_reflexive(CardOf(K)))) z) hz)), (λ(hz:(z ∈ CardOf(K))). (((thm_subset_member(CardOf(K), CardOf(CardOf(K))) (thm_cardinality_monotone(K, CardOf(K)) snd(thm_cardinality_is_least_bound(K, b)))) z) hz))⟩ in asT))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-401 `thm_cardinal_iff_own_cardinality` (Derived)

- **Identifier:** `thm_cardinal_iff_own_cardinality` (`NBG-401`, kind: `Derived`)
- **Statement (Unicode):** `Π(k:Class), (Card(k) ↔ (CardOf(k) = k))`
- **Statement (ASCII):** `Pi(k:Class), (Card(k) <-> (CardOf(k) = k))`
- **Proof Term:** `(λ(k:Class). let asT:(Card(k) ↔ (CardOf(k) = k)) = ⟨(λ(h:Card(k)). ((let asT:∃(K:Class)((CardOf(K) = k)) = h in asT (CardOf(k) = k)) (λ(K:Class). (λ(e:(CardOf(K) = k)). transport(Class, (λ(q:Class). (CardOf(q) = q)), CardOf(K), k, e, thm_cardinality_idempotent(K)))))), (λ(h:(CardOf(k) = k)). let asT:Card(k) = (λ(C:Prop). (λ(k1:Π(K:Class), ((CardOf(K) = k) → C)). ((k1 k) h))) in asT)⟩ in asT)`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-402 `thm_cardinality_is_cardinal` (Derived)

- **Identifier:** `thm_cardinality_is_cardinal` (`NBG-402`, kind: `Derived`)
- **Statement (Unicode):** `Π(K:Class), Card(CardOf(K))`
- **Statement (ASCII):** `Pi(K:Class), Card(CardOf(K))`
- **Proof Term:** `(λ(K:Class). (snd(thm_cardinal_iff_own_cardinality(CardOf(K))) thm_cardinality_idempotent(K)))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-403 `thm_cardinal_is_ordinal` (Derived)

- **Identifier:** `thm_cardinal_is_ordinal` (`NBG-403`, kind: `Derived`)
- **Statement (Unicode):** `Π(k:Class), (Card(k) → Ord(k))`
- **Statement (ASCII):** `Pi(k:Class), (Card(k) -> Ord(k))`
- **Proof Term:** `(λ(k:Class). (λ(h:Card(k)). transport(Class, (λ(q:Class). Ord(q)), CardOf(k), k, (fst(thm_cardinal_iff_own_cardinality(k)) h), thm_cardinality_is_ordinal(k))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-404 `thm_cardinal_is_initial_ordinal` (Derived)

- **Identifier:** `thm_cardinal_is_initial_ordinal` (`NBG-404`, kind: `Derived`)
- **Statement (Unicode):** `Π(k:Class), (Card(k) → ∀(b∈k)(((k ≼ b) → 𝟘)))`
- **Statement (ASCII):** `Pi(k:Class), (Card(k) -> forall(b in k)(((k <= b) -> Void)))`
- **Proof Term:** `(λ(k:Class). (λ(h:Card(k)). (λ(b:Class). (λ(hb:(b ∈ k)). (λ(le:(k ≼ b)). thm_no_class_in_itself(b, (((thm_subset_member(CardOf(k), b) ((thm_cardinality_below_ordinal_bound(k, b) ((thm_ordinal_member_in_on(k, b) thm_cardinal_is_ordinal(k, h)) hb)) le)) b) transport(Class, (λ(w:Class). (b ∈ w)), k, CardOf(k), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) CardOf(k)) k) (fst(thm_cardinal_iff_own_cardinality(k)) h)), hb))))))))`
- **Axioms Used:** `axm_regularity, pst_dneg_elim, axm_extensionality, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-405 `thm_initial_ordinal_is_cardinal` (Derived)

- **Identifier:** `thm_initial_ordinal_is_cardinal` (`NBG-405`, kind: `Derived`)
- **Statement (Unicode):** `Π(c:Class), (Ord(c) → ((∀(b∈c)(((c ≼ b) → 𝟘))) → Card(c)))`
- **Statement (ASCII):** `Pi(c:Class), (Ord(c) -> ((forall(b in c)(((c <= b) -> Void))) -> Card(c)))`
- **Proof Term:** `(λ(c:Class). (λ(o:Ord(c)). (λ(i:∀(b∈c)(((c ≼ b) → 𝟘))). (((let asT:Π(C:Prop), (((c ∈ On) → C) → (((c = On) → C) → C)) = thm_ordinal_class_is_ordinal_or_on(c, o) in asT Card(c)) (λ(on:(c ∈ On)). (snd(thm_cardinal_iff_own_cardinality(c)) (axm_extensionality(CardOf(c), c) (λ(z:Class). let asT:((z ∈ CardOf(c)) ↔ (z ∈ c)) = ⟨(λ(hz:(z ∈ CardOf(c))). (((thm_subset_member(CardOf(c), c) ((thm_cardinality_below_ordinal_bound(c, c) on) thm_card_less_eq_reflexive(c))) z) hz)), (λ(hz:(z ∈ c)). (((thm_subset_member(c, CardOf(c)) let asT:(c ⊆ CardOf(c)) = (λ(z:Class). (λ(hz:(z ∈ c)). ((thm_cardinality_member_intro(c, z) ((thm_ordinal_member_in_on(c, z) o) hz)) (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (c ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(c ≼ y)). (((let asT:Π(C:Prop), (((z ∈ y) → C) → ((((z = y) ∨ (y ∈ z)) → C) → C)) = ((thm_ordinal_trichotomy(z, y) ((thm_ordinal_member_in_on(c, z) o) hz)) hy) in asT (z ∈ y)) (λ(c1:(z ∈ y)). c1)) (λ(c2:((z = y) ∨ (y ∈ z))). (((let asT:Π(C:Prop), (((z = y) → C) → (((y ∈ z) → C) → C)) = c2 in asT (z ∈ y)) (λ(c3:(z = y)). false_elim((z ∈ y), (((i z) hz) transport(Class, (λ(q:Class). (c ≼ q)), y, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) y) c3), le))))) (λ(c4:(y ∈ z)). false_elim((z ∈ y), (((i y) (((thm_subset_member(z, c) ((thm_trans_member_subset(c, z) fst(o)) hz)) y) c4)) le)))))))) (thm_card_bound_on(c, y) hb)) (thm_card_bound_le(c, y) hb))))))) in asT) z) hz))⟩ in asT))))) (λ(e:(c = On)). transport(Class, (λ(q:Class). Card(q)), On, c, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) c) On) e), thm_ordinals_is_cardinal))))))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim, axm_heredity, axm_regularity, axm_tarski_universes, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-406 `thm_union_of_cardinals_is_cardinal` (Derived)

- **Identifier:** `thm_union_of_cardinals_is_cardinal` (`NBG-406`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((∀(k∈A)(Card(k))) → Card(⋃(A)))`
- **Statement (ASCII):** `Pi(A:Class), ((forall(k in A)(Card(k))) -> Card(Union(A)))`
- **Proof Term:** `(λ(A:Class). (λ(h:∀(k∈A)(Card(k))). (thm_initial_ordinal_is_cardinal(⋃(A), thm_big_union_of_ordinals(A, (λ(y:Class). (λ(hy:(y ∈ A)). thm_cardinal_is_ordinal(y, ((h y) hy)))))) (λ(b:Class). (λ(hb:(b ∈ ⋃(A))). (λ(le:(⋃(A) ≼ b)). ((let asT:∃(y∈A)((b ∈ y)) = hb in asT 𝟘) (λ(y:Class). (λ(hy:((y ∈ A) × (b ∈ y))). (((thm_cardinal_is_initial_ordinal(y, ((h y) fst(hy))) b) snd(hy)) (((thm_card_less_eq_transitive(y, ⋃(A)) b) (thm_subclass_implies_card_less_eq(y, ⋃(A)) let asT:(y ⊆ ⋃(A)) = (λ(z:Class). (λ(hz:(z ∈ y)). let asT:(z ∈ ⋃(A)) = (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ A) × (z ∈ x)) → C)). ((k y) let asT:((y ∈ A) × (z ∈ y)) = ⟨fst(hy), hz⟩ in asT))) in asT)) in asT)) le)))))))))))`
- **Axioms Used:** `axm_extensionality, pst_dneg_elim, axm_heredity, axm_regularity, axm_tarski_universes, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-407 `thm_cardinals_unbounded` (Derived)

- **Identifier:** `thm_cardinals_unbounded` (`NBG-407`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)(∃(k:Class)((((k ∈ On) × Card(k)) × (a ∈ k))))`
- **Statement (ASCII):** `forall(a in On)(exists(k:Class)((((k in On) * Card(k)) * (a in k))))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). (λ(C:Prop). (λ(k:Π(k:Class), ((((k ∈ On) × Card(k)) × (a ∈ k)) → C)). ((k CardOf(𝒫(a))) let asT:(((CardOf(𝒫(a)) ∈ On) × Card(CardOf(𝒫(a)))) × (a ∈ CardOf(𝒫(a)))) = ⟨let asT:((CardOf(𝒫(a)) ∈ On) × Card(CardOf(𝒫(a)))) = ⟨fst(thm_set_card_less_eq_own_cardinality(𝒫(a), axm_exponent(a, fst(ha)))), thm_cardinality_is_cardinal(𝒫(a))⟩ in asT, (((let asT:Π(C:Prop), (((CardOf(𝒫(a)) ⊆ a) → C) → (((a ∈ CardOf(𝒫(a))) → C) → C)) = ((thm_ordinals_comparable_by_inclusion(CardOf(𝒫(a)), a) fst(thm_set_card_less_eq_own_cardinality(𝒫(a), axm_exponent(a, fst(ha))))) ha) in asT (a ∈ CardOf(𝒫(a)))) (λ(l:(CardOf(𝒫(a)) ⊆ a)). false_elim((a ∈ CardOf(𝒫(a))), (thm_power_not_card_less_eq(a, fst(ha)) (((thm_card_less_eq_transitive(𝒫(a), CardOf(𝒫(a))) a) snd(thm_set_card_less_eq_own_cardinality(𝒫(a), axm_exponent(a, fst(ha))))) (thm_subclass_implies_card_less_eq(CardOf(𝒫(a)), a) l)))))) (λ(r:(a ∈ CardOf(𝒫(a)))). r))⟩ in asT)))))`
- **Axioms Used:** `axm_exponent, axm_extensionality, pst_dneg_elim, axm_regularity, axm_tarski_universes, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-408 `thm_cardinal_induction` (Derived)

- **Identifier:** `thm_cardinal_induction` (`NBG-408`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(Class → Prop)), ((∀(k∈On)((Card(k) → ((∀(j∈k)((Card(j) → (P j)))) → (P k))))) → ∀(k∈On)((Card(k) → (P k))))`
- **Statement (ASCII):** `Pi(P:(Class -> Prop)), ((forall(k in On)((Card(k) -> ((forall(j in k)((Card(j) -> (P j)))) -> (P k))))) -> forall(k in On)((Card(k) -> (P k))))`
- **Proof Term:** `(λ(P:(Class → Prop)). (λ(H:∀(k∈On)((Card(k) → ((∀(j∈k)((Card(j) → (P j)))) → (P k))))). thm_transfinite_induction((λ(w:Class). (Card(w) → (P w))), (λ(a:Class). (λ(ha:(a ∈ On)). (λ(ih:∀(b∈a)((Card(b) → (P b)))). (λ(c:Card(a)). ((((H a) ha) c) ih))))))))`
- **Axioms Used:** `axm_regularity`
- **Definitions Used:** `(none)`

### NBG-409 `thm_least_cardinality_among_ordinals` (Derived)

- **Identifier:** `thm_least_cardinality_among_ordinals` (`NBG-409`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), ((A ⊆ On) → ((∃(x:Class)((x ∈ A))) → ∃(m∈A)(∀(y∈A)((m ≼ y)))))`
- **Statement (ASCII):** `Pi(A:Class), ((A c= On) -> ((exists(x:Class)((x in A))) -> exists(m in A)(forall(y in A)((m <= y)))))`
- **Proof Term:** `(λ(A:Class). (λ(s:(A ⊆ On)). (λ(h:∃(x:Class)((x ∈ A))). (((thm_least_ordinal(A, s) h) ∃(m∈A)(∀(y∈A)((m ≼ y)))) (λ(m:Class). (λ(hm:((m ∈ A) × (∀(y∈A)((m ⊆ y))))). (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ A) × (∀(y∈A)((x ≼ y)))) → C)). ((k m) let asT:((m ∈ A) × (∀(y∈A)((m ≼ y)))) = ⟨fst(hm), (λ(y:Class). (λ(hy:(y ∈ A)). (thm_subclass_implies_card_less_eq(m, y) ((snd(hm) y) hy))))⟩ in asT)))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_regularity, axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-410 `thm_cardinality_of_universe` (Derived)

- **Identifier:** `thm_cardinality_of_universe` (`NBG-410`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), (universe(U) → (CardOf(U) = (U ∩ On)))`
- **Statement (ASCII):** `Pi(U:Class), (universe(U) -> (CardOf(U) = (U n* On)))`
- **Proof Term:** `(λ(U:Class). (λ(hu:universe(U)). (axm_extensionality(CardOf(U), (U ∩ On)) (λ(z:Class). let asT:((z ∈ CardOf(U)) ↔ (z ∈ (U ∩ On))) = ⟨(λ(hz:(z ∈ CardOf(U))). (((thm_subset_member(CardOf(U), (U ∩ On)) ((thm_cardinality_below_ordinal_bound(U, (U ∩ On)) let asT:((U ∩ On) ∈ On) = let asT:(set((U ∩ On)) × Ord((U ∩ On))) = ⟨(axm_heredity((U ∩ On), U) let asT:(((U ∩ On) ⊆ U) × set(U)) = ⟨thm_inter_subset_left(U, On), thm_universe_set(U, hu)⟩ in asT), thm_universe_inter_on_is_ordinal(U, thm_preuniverse_trans(U, thm_universe_preuniverse(U, hu)))⟩ in asT in asT) thm_universe_card_less_eq_its_ordinals(U, thm_universe_preuniverse(U, hu)))) z) hz)), (λ(hz:(z ∈ (U ∩ On))). (((thm_subset_member((U ∩ On), CardOf(U)) let asT:((U ∩ On) ⊆ CardOf(U)) = (λ(z:Class). (λ(hz:(z ∈ (U ∩ On))). ((thm_cardinality_member_intro(U, z) snd(let asT:((z ∈ U) × (z ∈ On)) = hz in asT)) (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (U ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(U ≼ y)). (((let asT:Π(C:Prop), (((z ∈ y) → C) → ((((z = y) ∨ (y ∈ z)) → C) → C)) = ((thm_ordinal_trichotomy(z, y) snd(let asT:((z ∈ U) × (z ∈ On)) = hz in asT)) hy) in asT (z ∈ y)) (λ(c1:(z ∈ y)). c1)) (λ(c2:((z = y) ∨ (y ∈ z))). (((let asT:Π(C:Prop), (((z = y) → C) → (((y ∈ z) → C) → C)) = c2 in asT (z ∈ y)) (λ(c3:(z = y)). false_elim((z ∈ y), (((thm_universe_not_card_less_eq_member(U, z) thm_universe_preuniverse(U, hu)) fst(let asT:((z ∈ U) × (z ∈ On)) = hz in asT)) transport(Class, (λ(q:Class). (U ≼ q)), y, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) y) c3), le))))) (λ(c4:(y ∈ z)). false_elim((z ∈ y), (((thm_universe_not_card_less_eq_member(U, y) thm_universe_preuniverse(U, hu)) (((thm_subset_member(z, U) ((thm_trans_member_subset(U, z) thm_preuniverse_trans(U, thm_universe_preuniverse(U, hu))) fst(let asT:((z ∈ U) × (z ∈ On)) = hz in asT))) y) c4)) le)))))))) (thm_card_bound_on(U, y) hb)) (thm_card_bound_le(U, y) hb))))))) in asT) z) hz))⟩ in asT))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, pst_dneg_elim, axm_regularity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-411 `thm_omega_injection_shrinks` (Derived)

- **Identifier:** `thm_omega_injection_shrinks` (`NBG-411`, kind: `Derived`)
- **Statement (Unicode):** `Π(n:Class), ((ω ≼ SuccOrd(n)) → (ω ≼ n))`
- **Statement (ASCII):** `Pi(n:Class), ((omega <= SuccOrd(n)) -> (omega <= n))`
- **Proof Term:** `(λ(n:Class). (λ(h:(ω ≼ SuccOrd(n))). ((let asT:∃(x:Class)(((x : ω → SuccOrd(n)) × Injective(x))) = h in asT (ω ≼ n)) (λ(f:Class). (λ(mf:((f : ω → SuccOrd(n)) × Injective(f))). ((((thm_card_less_eq_by_relation(ω, n) (λ(v:Class). (λ(w:Class). ((v ∈ ω) × (((DOPair(SuccOrd(v), w) ∈ f) × ((w = n) → 𝟘)) ∨ ((DOPair(SuccOrd(v), n) ∈ f) × (DOPair(∅, w) ∈ f))))))) (λ(x:Class). (λ(hx:(x ∈ ω)). ((((((thm_class_map_total(f, ω) SuccOrd(n)) fst(mf)) SuccOrd(x)) thm_successor_in_omega(x, hx)) ∃(x1∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), x1) ∈ f) × ((x1 = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, x1) ∈ f)))))) (λ(y:Class). (λ(hy:((y ∈ SuccOrd(n)) × (DOPair(SuccOrd(x), y) ∈ f))). (((let asT:Π(C:Prop), (((y ∈ n) → C) → (((y = n) → C) → C)) = (thm_successor_member_cases(y, n) fst(hy)) in asT ∃(x1∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), x1) ∈ f) × ((x1 = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, x1) ∈ f)))))) (λ(s1:(y ∈ n)). (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ n) × ((x ∈ ω) × (((DOPair(SuccOrd(x), x1) ∈ f) × ((x1 = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, x1) ∈ f))))) → C)). ((k y) let asT:((y ∈ n) × ((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))))) = ⟨s1, let asT:((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)))) = ⟨hx, (λ(C:Prop). (λ(l:(((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) → C)). (λ(r:(((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C)). (l let asT:((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) = ⟨snd(hy), (λ(e:(y = n)). thm_no_class_in_itself(n, transport(Class, (λ(q:Class). (q ∈ n)), y, n, e, s1)))⟩ in asT))))⟩ in asT⟩ in asT))))) (λ(s2:(y = n)). ((((((thm_class_map_total(f, ω) SuccOrd(n)) fst(mf)) ∅) thm_emptyset_in_omega) ∃(x1∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), x1) ∈ f) × ((x1 = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, x1) ∈ f)))))) (λ(z:Class). (λ(hz:((z ∈ SuccOrd(n)) × (DOPair(∅, z) ∈ f))). (((let asT:Π(C:Prop), (((z ∈ n) → C) → (((z = n) → C) → C)) = (thm_successor_member_cases(z, n) fst(hz)) in asT ∃(x1∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), x1) ∈ f) × ((x1 = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, x1) ∈ f)))))) (λ(t1:(z ∈ n)). (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ n) × ((x ∈ ω) × (((DOPair(SuccOrd(x), x1) ∈ f) × ((x1 = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, x1) ∈ f))))) → C)). ((k z) let asT:((z ∈ n) × ((x ∈ ω) × (((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f))))) = ⟨t1, let asT:((x ∈ ω) × (((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)))) = ⟨hx, (λ(C:Prop). (λ(l:(((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) → C)). (λ(r:(((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)) → C)). (r let asT:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)) = ⟨transport(Class, (λ(q:Class). (DOPair(SuccOrd(x), q) ∈ f)), y, n, s2, snd(hy)), snd(hz)⟩ in asT))))⟩ in asT⟩ in asT))))) (λ(t2:(z = n)). false_elim(∃(x1∈n)(((x ∈ ω) × (((DOPair(SuccOrd(x), x1) ∈ f) × ((x1 = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, x1) ∈ f))))), pst_empty_no_elements(x, transport(Class, (λ(w:Class). (x ∈ w)), SuccOrd(x), ∅, (((((thm_injective_unique(f, snd(mf)) n) SuccOrd(x)) ∅) transport(Class, (λ(q:Class). (DOPair(SuccOrd(x), q) ∈ f)), y, n, s2, snd(hy))) transport(Class, (λ(q:Class). (DOPair(∅, q) ∈ f)), z, n, t2, snd(hz))), thm_member_of_successor(x, (thm_member_is_set(x, ω) hx)))))))))))))))))) (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(e1:((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))))). (λ(e2:((x ∈ ω) × (((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f))))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C) → C)) = snd(e1) in asT (y = z)) (λ(l1:((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)) → C) → C)) = snd(e2) in asT (y = z)) (λ(l2:((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘))). ((((thm_func_unique(f, ((thm_class_map_func(f, ω) SuccOrd(n)) fst(mf))) SuccOrd(x)) y) z) let asT:((DOPair(SuccOrd(x), y) ∈ f) × (DOPair(SuccOrd(x), z) ∈ f)) = ⟨fst(l1), fst(l2)⟩ in asT))) (λ(r2:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f))). false_elim((y = z), (snd(l1) ((((thm_func_unique(f, ((thm_class_map_func(f, ω) SuccOrd(n)) fst(mf))) SuccOrd(x)) y) n) let asT:((DOPair(SuccOrd(x), y) ∈ f) × (DOPair(SuccOrd(x), n) ∈ f)) = ⟨fst(l1), fst(r2)⟩ in asT))))))) (λ(r1:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f)) → C) → C)) = snd(e2) in asT (y = z)) (λ(l2:((DOPair(SuccOrd(x), z) ∈ f) × ((z = n) → 𝟘))). false_elim((y = z), (snd(l2) ((((thm_func_unique(f, ((thm_class_map_func(f, ω) SuccOrd(n)) fst(mf))) SuccOrd(x)) z) n) let asT:((DOPair(SuccOrd(x), z) ∈ f) × (DOPair(SuccOrd(x), n) ∈ f)) = ⟨fst(l2), fst(r1)⟩ in asT))))) (λ(r2:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, z) ∈ f))). ((((thm_func_unique(f, ((thm_class_map_func(f, ω) SuccOrd(n)) fst(mf))) ∅) y) z) let asT:((DOPair(∅, y) ∈ f) × (DOPair(∅, z) ∈ f)) = ⟨snd(r1), snd(r2)⟩ in asT))))))))))) (λ(y:Class). (λ(x:Class). (λ(u:Class). (λ(e1:((x ∈ ω) × (((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))))). (λ(e2:((u ∈ ω) × (((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘)) ∨ ((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f))))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C) → C)) = snd(e1) in asT (x = u)) (λ(l1:((DOPair(SuccOrd(x), y) ∈ f) × ((y = n) → 𝟘))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C) → C)) = snd(e2) in asT (x = u)) (λ(l2:((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘))). (((thm_successor_injective(x, u) (thm_member_is_set(x, ω) fst(e1))) (thm_member_is_set(u, ω) fst(e2))) (((((thm_injective_unique(f, snd(mf)) y) SuccOrd(x)) SuccOrd(u)) fst(l1)) fst(l2))))) (λ(r2:((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f))). false_elim((x = u), pst_empty_no_elements(x, transport(Class, (λ(w:Class). (x ∈ w)), SuccOrd(x), ∅, (((((thm_injective_unique(f, snd(mf)) y) SuccOrd(x)) ∅) fst(l1)) snd(r2)), thm_member_of_successor(x, (thm_member_is_set(x, ω) fst(e1)))))))))) (λ(r1:((DOPair(SuccOrd(x), n) ∈ f) × (DOPair(∅, y) ∈ f))). (((let asT:Π(C:Prop), ((((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘)) → C) → ((((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f)) → C) → C)) = snd(e2) in asT (x = u)) (λ(l2:((DOPair(SuccOrd(u), y) ∈ f) × ((y = n) → 𝟘))). false_elim((x = u), pst_empty_no_elements(u, transport(Class, (λ(w:Class). (u ∈ w)), SuccOrd(u), ∅, (((((thm_injective_unique(f, snd(mf)) y) SuccOrd(u)) ∅) fst(l2)) snd(r1)), thm_member_of_successor(u, (thm_member_is_set(u, ω) fst(e2)))))))) (λ(r2:((DOPair(SuccOrd(u), n) ∈ f) × (DOPair(∅, y) ∈ f))). (((thm_successor_injective(x, u) (thm_member_is_set(x, ω) fst(e1))) (thm_member_is_set(u, ω) fst(e2))) (((((thm_injective_unique(f, snd(mf)) n) SuccOrd(x)) SuccOrd(u)) fst(r1)) fst(r2))))))))))))))))))`
- **Axioms Used:** `pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_ind_elim, pst_ind_intro, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-412 `thm_omega_not_card_less_eq_member` (Derived)

- **Identifier:** `thm_omega_not_card_less_eq_member` (`NBG-412`, kind: `Derived`)
- **Statement (Unicode):** `∀(n∈ω)(((ω ≼ n) → 𝟘))`
- **Statement (ASCII):** `forall(n in omega)(((omega <= n) -> Void))`
- **Proof Term:** `(λ(n:Class). (λ(hn:(n ∈ ω)). snd(snd(let asT:(set(n) × ((n ∈ ω) × ((ω ≼ n) → 𝟘))) = (((fst(def_omega(n)) hn) Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘))))) pst_ind_intro(Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘)))), ⟨let asT:(∅ ∈ Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘))))) = let asT:(set(∅) × ((∅ ∈ ω) × ((ω ≼ ∅) → 𝟘))) = ⟨(thm_member_is_set(∅, ω) thm_emptyset_in_omega), let asT:((∅ ∈ ω) × ((ω ≼ ∅) → 𝟘)) = ⟨thm_emptyset_in_omega, (λ(h:(ω ≼ ∅)). ((let asT:∃(x:Class)(((x : ω → ∅) × Injective(x))) = h in asT 𝟘) (λ(f:Class). (λ(mf:((f : ω → ∅) × Injective(f))). ((((((thm_class_map_total(f, ω) ∅) fst(mf)) ∅) thm_emptyset_in_omega) 𝟘) (λ(y:Class). (λ(hy:((y ∈ ∅) × (DOPair(∅, y) ∈ f))). false_elim(𝟘, pst_empty_no_elements(y, fst(hy))))))))))⟩ in asT⟩ in asT in asT, (λ(y:Class). (λ(hy:(y ∈ Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘)))))). let asT:(SuccOrd(y) ∈ Kappa((λ(n:Class). ((n ∈ ω) × ((ω ≼ n) → 𝟘))))) = let asT:(set(SuccOrd(y)) × ((SuccOrd(y) ∈ ω) × ((ω ≼ SuccOrd(y)) → 𝟘))) = ⟨(thm_member_is_set(SuccOrd(y), ω) thm_successor_in_omega(y, fst(snd(let asT:(set(y) × ((y ∈ ω) × ((ω ≼ y) → 𝟘))) = hy in asT)))), let asT:((SuccOrd(y) ∈ ω) × ((ω ≼ SuccOrd(y)) → 𝟘)) = ⟨thm_successor_in_omega(y, fst(snd(let asT:(set(y) × ((y ∈ ω) × ((ω ≼ y) → 𝟘))) = hy in asT))), (λ(h:(ω ≼ SuccOrd(y))). (snd(snd(let asT:(set(y) × ((y ∈ ω) × ((ω ≼ y) → 𝟘))) = hy in asT)) thm_omega_injection_shrinks(y, h)))⟩ in asT⟩ in asT in asT))⟩)) in asT))))`
- **Axioms Used:** `pst_ind_intro, pst_empty_no_elements, pst_ind_elim, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-413 `thm_cardinality_of_omega` (Derived)

- **Identifier:** `thm_cardinality_of_omega` (`NBG-413`, kind: `Derived`)
- **Statement (Unicode):** `(CardOf(ω) = ω)`
- **Statement (ASCII):** `(CardOf(omega) = omega)`
- **Proof Term:** `(axm_extensionality(CardOf(ω), ω) (λ(z:Class). let asT:((z ∈ CardOf(ω)) ↔ (z ∈ ω)) = ⟨(λ(hz:(z ∈ CardOf(ω))). (((thm_subset_member(CardOf(ω), ω) ((thm_cardinality_below_ordinal_bound(ω, ω) thm_omega_in_on) thm_card_less_eq_reflexive(ω))) z) hz)), (λ(hz:(z ∈ ω)). (((thm_subset_member(ω, CardOf(ω)) let asT:(ω ⊆ CardOf(ω)) = (λ(z:Class). (λ(hz:(z ∈ ω)). ((thm_cardinality_member_intro(ω, z) ((thm_ordinal_member_in_on(ω, z) thm_ord_omega) hz)) (λ(y:Class). (λ(hb:(y ∈ Kappa((λ(a:Class). ((a ∈ On) × (ω ≼ a)))))). (((λ(hy:(y ∈ On)). (λ(le:(ω ≼ y)). (((let asT:Π(C:Prop), (((z ∈ y) → C) → ((((z = y) ∨ (y ∈ z)) → C) → C)) = ((thm_ordinal_trichotomy(z, y) ((thm_ordinal_member_in_on(ω, z) thm_ord_omega) hz)) hy) in asT (z ∈ y)) (λ(c1:(z ∈ y)). c1)) (λ(c2:((z = y) ∨ (y ∈ z))). (((let asT:Π(C:Prop), (((z = y) → C) → (((y ∈ z) → C) → C)) = c2 in asT (z ∈ y)) (λ(c3:(z = y)). false_elim((z ∈ y), (thm_omega_not_card_less_eq_member(z, hz) transport(Class, (λ(q:Class). (ω ≼ q)), y, z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) y) c3), le))))) (λ(c4:(y ∈ z)). false_elim((z ∈ y), (thm_omega_not_card_less_eq_member(y, (((thm_subset_member(z, ω) ((thm_trans_member_subset(ω, z) fst(thm_ord_omega)) hz)) y) c4)) le)))))))) (thm_card_bound_on(ω, y) hb)) (thm_card_bound_le(ω, y) hb))))))) in asT) z) hz))⟩ in asT))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-414 `thm_omega_card` (Derived)

- **Identifier:** `thm_omega_card` (`NBG-414`, kind: `Derived`)
- **Statement (Unicode):** `Card(ω)`
- **Statement (ASCII):** `Card(omega)`
- **Proof Term:** `let asT:Card(ω) = (λ(C:Prop). (λ(k:Π(K:Class), ((CardOf(K) = ω) → C)). ((k ω) thm_cardinality_of_omega))) in asT`
- **Axioms Used:** `axm_extensionality, pst_on_intro, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim, pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dneg_elim, axm_regularity`
- **Definitions Used:** `(none)`

### NBG-415 `thm_choice_in_fiber` (Derived)

- **Identifier:** `thm_choice_in_fiber` (`NBG-415`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(x:Class), Π(R:(Class → (Class → Prop))), ((∀(z∈A)(∃(y∈x)(((R y) z)))) → ∀(z∈A)(((choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z))))) ∈ x) × ((R choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))) z))))`
- **Statement (ASCII):** `Pi(A:Class), Pi(x:Class), Pi(R:(Class -> (Class -> Prop))), ((forall(z in A)(exists(y in x)(((R y) z)))) -> forall(z in A)(((choice(Kappa((fun (y:Class). ((y in x) * ((R y) z))))) in x) * ((R choice(Kappa((fun (y:Class). ((y in x) * ((R y) z)))))) z))))`
- **Proof Term:** `(λ(A:Class). (λ(x:Class). (λ(R:(Class → (Class → Prop))). (λ(c:∀(z∈A)(∃(y∈x)(((R y) z)))). (λ(z:Class). (λ(hz:(z ∈ A)). snd(let asT:(set(choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))) × ((choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z))))) ∈ x) × ((R choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))) z))) = axm_global_choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))), ((((c z) hz) ∃(y:Class)((y ∈ Kappa((λ(y:Class). ((y ∈ x) × ((R y) z))))))) (λ(y:Class). (λ(hy:((y ∈ x) × ((R y) z))). (λ(C:Prop). (λ(k:∀(x1∈Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))(C)). ((k y) let asT:(y ∈ Kappa((λ(y:Class). ((y ∈ x) × ((R y) z))))) = let asT:(set(y) × ((y ∈ x) × ((R y) z))) = ⟨(thm_member_is_set(y, x) fst(hy)), hy⟩ in asT in asT))))))) in asT)))))))`
- **Axioms Used:** `axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-416 `thm_covered_class_card_less_eq` (Derived)

- **Identifier:** `thm_covered_class_card_less_eq` (`NBG-416`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(x:Class), Π(R:(Class → (Class → Prop))), ((∀(z∈A)(∃(y∈x)(((R y) z)))) → ((Π(y:Class), AtMostOne((λ(z:Class). ((R y) z)))) → (A ≼ x)))`
- **Statement (ASCII):** `Pi(A:Class), Pi(x:Class), Pi(R:(Class -> (Class -> Prop))), ((forall(z in A)(exists(y in x)(((R y) z)))) -> ((Pi(y:Class), AtMostOne((fun (z:Class). ((R y) z)))) -> (A <= x)))`
- **Proof Term:** `(λ(A:Class). (λ(x:Class). (λ(R:(Class → (Class → Prop))). (λ(c:∀(z∈A)(∃(y∈x)(((R y) z)))). (λ(f:Π(y:Class), AtMostOne((λ(z:Class). ((R y) z)))). ((((thm_card_less_eq_by_relation(A, x) (λ(z:Class). (λ(y:Class). ((z ∈ A) × (y = choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))))))) (λ(z:Class). (λ(hz:(z ∈ A)). (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ x) × ((z ∈ A) × (y = choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))))) → C)). ((k choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))) ⟨fst(((((thm_choice_in_fiber(A, x) R) c) z) hz)), ⟨hz, refl(choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z))))))⟩⟩)))))) (λ(z:Class). let asT:AtMostOne((λ(y:Class). ((z ∈ A) × (y = choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z))))))))) = (λ(y:Class). (λ(u:Class). (λ(p:((z ∈ A) × (y = choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))))). (λ(q:((z ∈ A) × (u = choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) y) choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))) u) snd(p)) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) u) choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))) snd(q))))))) in asT)) (λ(y:Class). let asT:AtMostOne((λ(z:Class). ((z ∈ A) × (y = choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z))))))))) = (λ(z:Class). (λ(u:Class). (λ(p:((z ∈ A) × (y = choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))))). (λ(q:((u ∈ A) × (y = choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) u)))))))). ((((let asT:Π(v:Class), Π(w:Class), (((R y) v) → (((R y) w) → (v = w))) = (f y) in asT z) u) transport(Class, (λ(w:Class). ((R w) z)), choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z))))), y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) z)))))) snd(p)), snd(((((thm_choice_in_fiber(A, x) R) c) z) fst(p))))) transport(Class, (λ(w:Class). ((R w) u)), choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) u))))), y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) choice(Kappa((λ(y:Class). ((y ∈ x) × ((R y) u)))))) snd(q)), snd(((((thm_choice_in_fiber(A, x) R) c) u) fst(q))))))))) in asT)))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-417 `thm_universe_small_subclass_is_member` (Derived)

- **Identifier:** `thm_universe_small_subclass_is_member` (`NBG-417`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(A:Class), Π(x:Class), (class-preuniverse(U) → ((A ⊆ U) → ((x ∈ U) → ((A ≼ x) → (A ∈ U)))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(A:Class), Pi(x:Class), (class-preuniverse(U) -> ((A c= U) -> ((x in U) -> ((A <= x) -> (A in U)))))`
- **Proof Term:** `(λ(U:Class). (λ(A:Class). (λ(x:Class). (λ(pre:class-preuniverse(U)). (λ(s:(A ⊆ U)). (λ(hx:(x ∈ U)). (λ(le:(A ≼ x)). pst_dneg_elim((A ∈ U), (λ(n:((A ∈ U) → 𝟘)). ((fst(((let asT:Π(B:Class), ((B ⊆ U) → ((((B ∈ U) → 𝟘) → ((B ≺ U) → 𝟘)) × (((B ≺ U) → 𝟘) → ((B ∈ U) → 𝟘)))) = thm_preuniverse_tight(U, pre) in asT A) s)) n) let asT:(A ≺ U) = (λ(h:(U ≼ A)). (((thm_universe_not_card_less_eq_member(U, x) pre) hx) (((thm_card_less_eq_transitive(U, A) x) h) le))) in asT))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-418 `thm_universe_covered_subclass_is_member` (Derived)

- **Identifier:** `thm_universe_covered_subclass_is_member` (`NBG-418`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(A:Class), Π(x:Class), Π(R:(Class → (Class → Prop))), (class-preuniverse(U) → ((A ⊆ U) → ((x ∈ U) → ((∀(z∈A)(∃(y∈x)(((R y) z)))) → ((Π(y:Class), AtMostOne((λ(z:Class). ((R y) z)))) → (A ∈ U))))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(A:Class), Pi(x:Class), Pi(R:(Class -> (Class -> Prop))), (class-preuniverse(U) -> ((A c= U) -> ((x in U) -> ((forall(z in A)(exists(y in x)(((R y) z)))) -> ((Pi(y:Class), AtMostOne((fun (z:Class). ((R y) z)))) -> (A in U))))))`
- **Proof Term:** `(λ(U:Class). (λ(A:Class). (λ(x:Class). (λ(R:(Class → (Class → Prop))). (λ(pre:class-preuniverse(U)). (λ(s:(A ⊆ U)). (λ(hx:(x ∈ U)). (λ(c:∀(z∈A)(∃(y∈x)(((R y) z)))). (λ(f:Π(y:Class), AtMostOne((λ(z:Class). ((R y) z)))). (((((thm_universe_small_subclass_is_member(U, A) x) pre) s) hx) (((thm_covered_class_card_less_eq(A, x) R) c) f)))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-419 `thm_upair_member_cases` (Derived)

- **Identifier:** `thm_upair_member_cases` (`NBG-419`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ∀(z∈{a, b})(((z = a) ∨ (z = b)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), forall(z in {a, b})(((z = a) \/ (z = b)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(z:Class). (λ(h:(z ∈ {a, b})). snd((fst((def_upair(a, b) z)) h))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-420 `thm_upair_self_member` (Derived)

- **Identifier:** `thm_upair_self_member` (`NBG-420`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), ∀(z∈{a, a})((z = a))`
- **Statement (ASCII):** `Pi(a:Class), forall(z in {a, a})((z = a))`
- **Proof Term:** `(λ(a:Class). (λ(z:Class). (λ(h:(z ∈ {a, a})). (((let asT:Π(C:Prop), (((z = a) → C) → (((z = a) → C) → C)) = ((thm_upair_member_cases(a, a) z) h) in asT (z = a)) (λ(e:(z = a)). e)) (λ(e:(z = a)). e)))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-421 `thm_kuratowski_pair_first` (Derived)

- **Identifier:** `thm_kuratowski_pair_first` (`NBG-421`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), (set(a) → (set(c) → (({{a, a}, {a, b}} = {{c, c}, {c, d}}) → (c = a))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), (set(a) -> (set(c) -> (({{a, a}, {a, b}} = {{c, c}, {c, d}}) -> (c = a))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). (λ(ha:set(a)). (λ(hc:set(c)). (λ(e:({{a, a}, {a, b}} = {{c, c}, {c, d}})). (((let asT:Π(C:Prop), ((({a, a} = {c, c}) → C) → ((({a, a} = {c, d}) → C) → C)) = ((thm_upair_member_cases({c, c}, {c, d}) {a, a}) transport(Class, (λ(w:Class). ({a, a} ∈ w)), {{a, a}, {a, b}}, {{c, c}, {c, d}}, e, (thm_upair_left_in({a, a}, {a, b}) (axm_pair_set(a, a) ⟨ha, ha⟩)))) in asT (c = a)) (λ(q:({a, a} = {c, c})). (thm_upair_self_member(a, c) transport(Class, (λ(w:Class). (c ∈ w)), {c, c}, {a, a}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {a, a}) {c, c}) q), (thm_upair_left_in(c, c) hc))))) (λ(q:({a, a} = {c, d})). (thm_upair_self_member(a, c) transport(Class, (λ(w:Class). (c ∈ w)), {c, d}, {a, a}, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {a, a}) {c, d}) q), (thm_upair_left_in(c, d) hc))))))))))))`
- **Axioms Used:** `axm_pair_set`
- **Definitions Used:** `(none)`

### NBG-422 `thm_kuratowski_pair_second_cases` (Derived)

- **Identifier:** `thm_kuratowski_pair_second_cases` (`NBG-422`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), (set(a) → (set(b) → (({{a, a}, {a, b}} = {{c, c}, {c, d}}) → ((b = c) ∨ (b = d)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), (set(a) -> (set(b) -> (({{a, a}, {a, b}} = {{c, c}, {c, d}}) -> ((b = c) \/ (b = d)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). (λ(ha:set(a)). (λ(hb:set(b)). (λ(e:({{a, a}, {a, b}} = {{c, c}, {c, d}})). (((let asT:Π(C:Prop), ((({a, b} = {c, c}) → C) → ((({a, b} = {c, d}) → C) → C)) = ((thm_upair_member_cases({c, c}, {c, d}) {a, b}) transport(Class, (λ(w:Class). ({a, b} ∈ w)), {{a, a}, {a, b}}, {{c, c}, {c, d}}, e, (thm_upair_right_in({a, a}, {a, b}) (axm_pair_set(a, b) ⟨ha, hb⟩)))) in asT ((b = c) ∨ (b = d))) (λ(q:({a, b} = {c, c})). (λ(C:Prop). (λ(l:((b = c) → C)). (λ(r:((b = d) → C)). (l (thm_upair_self_member(c, b) transport(Class, (λ(w:Class). (b ∈ w)), {a, b}, {c, c}, q, (thm_upair_right_in(a, b) hb))))))))) (λ(q:({a, b} = {c, d})). ((thm_upair_member_cases(c, d) b) transport(Class, (λ(w:Class). (b ∈ w)), {a, b}, {c, d}, q, (thm_upair_right_in(a, b) hb))))))))))))`
- **Axioms Used:** `axm_pair_set`
- **Definitions Used:** `(none)`

### NBG-423 `thm_kuratowski_pair_injectivity` (Derived)

- **Identifier:** `thm_kuratowski_pair_injectivity` (`NBG-423`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), (set(a) → (set(b) → (set(c) → (set(d) → (({{a, a}, {a, b}} = {{c, c}, {c, d}}) → ((a = c) × (b = d)))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), (set(a) -> (set(b) -> (set(c) -> (set(d) -> (({{a, a}, {a, b}} = {{c, c}, {c, d}}) -> ((a = c) * (b = d)))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). (λ(ha:set(a)). (λ(hb:set(b)). (λ(hc:set(c)). (λ(hd:set(d)). (λ(e:({{a, a}, {a, b}} = {{c, c}, {c, d}})). ⟨(((((thm_kuratowski_pair_first(c, d) a) b) hc) ha) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {{a, a}, {a, b}}) {{c, c}, {c, d}}) e)), (((let asT:Π(C:Prop), (((b = c) → C) → (((b = d) → C) → C)) = (((((thm_kuratowski_pair_second_cases(a, b) c) d) ha) hb) e) in asT (b = d)) (λ(q:(b = c)). (((let asT:Π(C:Prop), (((d = a) → C) → (((d = b) → C) → C)) = (((((thm_kuratowski_pair_second_cases(c, d) a) b) hc) hd) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) {{a, a}, {a, b}}) {{c, c}, {c, d}}) e)) in asT (b = d)) (λ(r:(d = a)). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) b) c) d) q) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) c) a) d) (((((thm_kuratowski_pair_first(a, b) c) d) ha) hc) e)) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) d) a) r))))) (λ(r:(d = b)). ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) d) b) r))))) (λ(q:(b = d)). q))⟩)))))))))`
- **Axioms Used:** `axm_pair_set`
- **Definitions Used:** `(none)`

### NBG-424 `thm_universe_subset_member` (Derived)

- **Identifier:** `thm_universe_subset_member` (`NBG-424`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(A:Class), Π(x:Class), (class-preuniverse(U) → ((A ⊆ x) → ((x ∈ U) → (A ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(A:Class), Pi(x:Class), (class-preuniverse(U) -> ((A c= x) -> ((x in U) -> (A in U))))`
- **Proof Term:** `(λ(U:Class). (λ(A:Class). (λ(x:Class). (λ(pre:class-preuniverse(U)). (λ(s:(A ⊆ x)). (λ(hx:(x ∈ U)). (((let asT:Π(B:Class), Π(X:Class), (((B ⊆ X) × (X ∈ U)) → (B ∈ U)) = thm_preuniverse_hereditary(U, pre) in asT A) x) ⟨s, hx⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-425 `thm_universe_member_member` (Derived)

- **Identifier:** `thm_universe_member_member` (`NBG-425`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(x:Class), Π(y:Class), (class-preuniverse(U) → ((x ∈ U) → ((y ∈ x) → (y ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(x:Class), Pi(y:Class), (class-preuniverse(U) -> ((x in U) -> ((y in x) -> (y in U))))`
- **Proof Term:** `(λ(U:Class). (λ(x:Class). (λ(y:Class). (λ(pre:class-preuniverse(U)). (λ(hx:(x ∈ U)). (λ(hy:(y ∈ x)). (((thm_subset_member(x, U) ((thm_trans_member_subset(U, x) thm_preuniverse_trans(U, pre)) hx)) y) hy)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-426 `thm_reached_single_valued` (Derived)

- **Identifier:** `thm_reached_single_valued` (`NBG-426`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(g:Class), Π(y:Class), (Injective(g) → ((y ∈ U) → Π(w:Class), AtMostOne((λ(z:Class). ∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((z ∈ U) × ({{y, y}, {y, z}} ∈ h)))))))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(g:Class), Pi(y:Class), (Injective(g) -> ((y in U) -> Pi(w:Class), AtMostOne((fun (z:Class). exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((z in U) * ({{y, y}, {y, z}} in h)))))))))`
- **Proof Term:** `(λ(U:Class). (λ(g:Class). (λ(y:Class). (λ(inj:Injective(g)). (λ(hy:(y ∈ U)). (λ(w:Class). let asT:AtMostOne((λ(v:Class). ∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) = (λ(v:Class). (λ(u:Class). (λ(p:∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h)))))). (λ(q:∃(h:Class)(((Π(y1:Class), Π(v:Class), Π(w1:Class), ((y1 ∈ U) → ((v ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v = w1))))))) × ((DOPair(h, w) ∈ g) × ((u ∈ U) × ({{y, y}, {y, u}} ∈ h)))))). ((p (v = u)) (λ(h:Class). (λ(hh:((Π(y:Class), Π(v:Class), Π(w:Class), ((y ∈ U) → ((v ∈ U) → ((w ∈ U) → (({{y, y}, {y, v}} ∈ h) → (({{y, y}, {y, w}} ∈ h) → (v = w))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))). ((q (v = u)) (λ(k:Class). (λ(hk:((Π(y:Class), Π(v:Class), Π(w:Class), ((y ∈ U) → ((v ∈ U) → ((w ∈ U) → (({{y, y}, {y, v}} ∈ k) → (({{y, y}, {y, w}} ∈ k) → (v = w))))))) × ((DOPair(k, w) ∈ g) × ((u ∈ U) × ({{y, y}, {y, u}} ∈ k))))). ((((((((fst(hh) y) v) u) hy) fst(snd(snd(hh)))) fst(snd(snd(hk)))) snd(snd(snd(hh)))) transport(Class, (λ(q:Class). ({{y, y}, {y, u}} ∈ q)), k, h, (((((thm_injective_unique(g, inj) w) k) h) fst(snd(hk))) fst(snd(hh))), snd(snd(snd(hk))))))))))))))) in asT))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-427 `thm_unreached_value_exists` (Derived)

- **Identifier:** `thm_unreached_value_exists` (`NBG-427`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(g:Class), Π(y:Class), (class-preuniverse(U) → (Injective(g) → ((y ∈ U) → ∃(v∈U)(((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(g:Class), Pi(y:Class), (class-preuniverse(U) -> (Injective(g) -> ((y in U) -> exists(v in U)(((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((v in U) * ({{y, y}, {y, v}} in h))))))) -> Void)))))`
- **Proof Term:** `(λ(U:Class). (λ(g:Class). (λ(y:Class). (λ(pre:class-preuniverse(U)). (λ(inj:Injective(g)). (λ(hy:(y ∈ U)). pst_dneg_elim(∃(v∈U)(((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)), (λ(n:((∃(v∈U)(((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))) → 𝟘)). (((thm_universe_not_card_less_eq_member(U, y) pre) hy) (((thm_covered_class_card_less_eq(U, y) (λ(w:Class). (λ(v:Class). ∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h)))))))) (λ(v:Class). (λ(hv:(v ∈ U)). pst_dneg_elim(∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h)))))), (λ(m:((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)). (n (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((x ∈ U) × ({{y, y}, {y, x}} ∈ h))))))) → 𝟘)) → C)). ((k v) ⟨hv, m⟩))))))))) (((thm_reached_single_valued(U, g) y) inj) hy)))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-428 `thm_diagonal_value_unreached` (Derived)

- **Identifier:** `thm_diagonal_value_unreached` (`NBG-428`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(g:Class), Π(y:Class), (class-preuniverse(U) → (Injective(g) → ((y ∈ U) → ((choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))) ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))) ∈ U) × ({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}} ∈ h))))))) → 𝟘)))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(g:Class), Pi(y:Class), (class-preuniverse(U) -> (Injective(g) -> ((y in U) -> ((choice(Kappa((fun (v:Class). ((v in U) * ((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((v in U) * ({{y, y}, {y, v}} in h))))))) -> Void))))) in U) * ((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((choice(Kappa((fun (v:Class). ((v in U) * ((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((v in U) * ({{y, y}, {y, v}} in h))))))) -> Void))))) in U) * ({{y, y}, {y, choice(Kappa((fun (v:Class). ((v in U) * ((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((v in U) * ({{y, y}, {y, v}} in h))))))) -> Void)))))}} in h))))))) -> Void)))))`
- **Proof Term:** `(λ(U:Class). (λ(g:Class). (λ(y:Class). (λ(pre:class-preuniverse(U)). (λ(inj:Injective(g)). (λ(hy:(y ∈ U)). snd(let asT:(set(choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))) × ((choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))) ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))) ∈ U) × ({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}} ∈ h))))))) → 𝟘))) = axm_global_choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))), ((((((thm_unreached_value_exists(U, g) y) pre) inj) hy) ∃(v:Class)((v ∈ Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))))) (λ(v:Class). (λ(hv:((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))). (λ(C:Prop). (λ(k:∀(x∈Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))(C)). ((k v) let asT:(v ∈ Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))) = let asT:(set(v) × ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))) = ⟨(thm_member_is_set(v, U) fst(hv)), hv⟩ in asT in asT))))))) in asT)))))))`
- **Axioms Used:** `axm_global_choice, pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-429 `thm_universe_kuratowski_pair` (Derived)

- **Identifier:** `thm_universe_kuratowski_pair` (`NBG-429`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), Π(b:Class), (class-preuniverse(U) → ((a ∈ U) → ((b ∈ U) → ({{a, a}, {a, b}} ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), Pi(b:Class), (class-preuniverse(U) -> ((a in U) -> ((b in U) -> ({{a, a}, {a, b}} in U))))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(b:Class). (λ(pre:class-preuniverse(U)). (λ(ha:(a ∈ U)). (λ(hb:(b ∈ U)). (((thm_class_preuniverse_pair_closed(U, pre) {a, a}) {a, b}) ⟨(((thm_class_preuniverse_pair_closed(U, pre) a) a) ⟨ha, ha⟩), (((thm_class_preuniverse_pair_closed(U, pre) a) b) ⟨ha, hb⟩)⟩)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-430 `thm_diagonal_graph_in_universe` (Derived)

- **Identifier:** `thm_diagonal_graph_in_universe` (`NBG-430`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(g:Class), Π(x:Class), (class-preuniverse(U) → (Injective(g) → ((x ∈ U) → (Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})))) ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(g:Class), Pi(x:Class), (class-preuniverse(U) -> (Injective(g) -> ((x in U) -> (Kappa((fun (p:Class). exists(y in x)((p = {{y, y}, {y, choice(Kappa((fun (v:Class). ((v in U) * ((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((v in U) * ({{y, y}, {y, v}} in h))))))) -> Void)))))}})))) in U))))`
- **Proof Term:** `(λ(U:Class). (λ(g:Class). (λ(x:Class). (λ(pre:class-preuniverse(U)). (λ(inj:Injective(g)). (λ(hx:(x ∈ U)). (((((((thm_universe_covered_subclass_is_member(U, Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}))))) x) (λ(y:Class). (λ(p:Class). (p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})))) pre) let asT:(Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})))) ⊆ U) = (λ(p:Class). (λ(hp:(p ∈ Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})))))). ((snd(hp) (p ∈ U)) (λ(y:Class). (λ(hy:((y ∈ x) × (p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}))). transport(Class, (λ(q:Class). (q ∈ U)), {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}, p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}) snd(hy)), ((((thm_universe_kuratowski_pair(U, y) choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))) pre) ((((thm_universe_member_member(U, x) y) pre) hx) fst(hy))) fst(((((thm_diagonal_value_unreached(U, g) y) pre) inj) ((((thm_universe_member_member(U, x) y) pre) hx) fst(hy))))))))))) in asT) hx) (λ(p:Class). (λ(hp:(p ∈ Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})))))). snd(hp)))) (λ(y:Class). let asT:AtMostOne((λ(p:Class). (p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}))) = (λ(p:Class). (λ(q:Class). (λ(ep:(p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})). (λ(eq:(q = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) p) {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}) q) ep) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) q) {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}) eq)))))) in asT))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-431 `thm_diagonal_graph_value` (Derived)

- **Identifier:** `thm_diagonal_graph_value` (`NBG-431`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(g:Class), Π(x:Class), Π(y:Class), Π(v:Class), (class-preuniverse(U) → (Injective(g) → ((x ∈ U) → ((y ∈ U) → ((v ∈ U) → (({{y, y}, {y, v}} ∈ Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}))))) → (v = choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))))))))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(g:Class), Pi(x:Class), Pi(y:Class), Pi(v:Class), (class-preuniverse(U) -> (Injective(g) -> ((x in U) -> ((y in U) -> ((v in U) -> (({{y, y}, {y, v}} in Kappa((fun (p:Class). exists(y in x)((p = {{y, y}, {y, choice(Kappa((fun (v:Class). ((v in U) * ((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((v in U) * ({{y, y}, {y, v}} in h))))))) -> Void)))))}}))))) -> (v = choice(Kappa((fun (v:Class). ((v in U) * ((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((v in U) * ({{y, y}, {y, v}} in h))))))) -> Void))))))))))))`
- **Proof Term:** `(λ(U:Class). (λ(g:Class). (λ(x:Class). (λ(y:Class). (λ(v:Class). (λ(pre:class-preuniverse(U)). (λ(inj:Injective(g)). (λ(hx:(x ∈ U)). (λ(hy:(y ∈ U)). (λ(hv:(v ∈ U)). (λ(h:({{y, y}, {y, v}} ∈ Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})))))). ((snd(h) (v = choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))))) (λ(z:Class). (λ(hz:((z ∈ x) × ({{y, y}, {y, v}} = {{z, z}, {z, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈z)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{z, z}, {z, v}} ∈ h))))))) → 𝟘)))))}}))). ((λ(both:((y = z) × (v = choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈z)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{z, z}, {z, v}} ∈ h))))))) → 𝟘)))))))). transport(Class, (λ(q:Class). (v = choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈q)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{q, q}, {q, v}} ∈ h))))))) → 𝟘))))))), z, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) z) fst(both)), snd(both))) (((((((thm_kuratowski_pair_injectivity(y, v) z) choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈z)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{z, z}, {z, v}} ∈ h))))))) → 𝟘)))))) (thm_member_is_set(y, U) hy)) (thm_member_is_set(v, U) hv)) (thm_member_is_set(z, x) fst(hz))) (thm_member_is_set(choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈z)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{z, z}, {z, v}} ∈ h))))))) → 𝟘))))), U) fst(((((thm_diagonal_value_unreached(U, g) z) pre) inj) ((((thm_universe_member_member(U, x) z) pre) hx) fst(hz)))))) snd(hz)))))))))))))))))`
- **Axioms Used:** `axm_pair_set, axm_global_choice, pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-432 `thm_diagonal_graph_function` (Derived)

- **Identifier:** `thm_diagonal_graph_function` (`NBG-432`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(g:Class), Π(x:Class), (class-preuniverse(U) → (Injective(g) → ((x ∈ U) → Π(y:Class), Π(v:Class), Π(w:Class), ((y ∈ U) → ((v ∈ U) → ((w ∈ U) → (({{y, y}, {y, v}} ∈ Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}))))) → (({{y, y}, {y, w}} ∈ Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}))))) → (v = w)))))))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(g:Class), Pi(x:Class), (class-preuniverse(U) -> (Injective(g) -> ((x in U) -> Pi(y:Class), Pi(v:Class), Pi(w:Class), ((y in U) -> ((v in U) -> ((w in U) -> (({{y, y}, {y, v}} in Kappa((fun (p:Class). exists(y in x)((p = {{y, y}, {y, choice(Kappa((fun (v:Class). ((v in U) * ((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((v in U) * ({{y, y}, {y, v}} in h))))))) -> Void)))))}}))))) -> (({{y, y}, {y, w}} in Kappa((fun (p:Class). exists(y in x)((p = {{y, y}, {y, choice(Kappa((fun (v:Class). ((v in U) * ((exists(w in y)(exists(h:Class)(((Pi(y1:Class), Pi(v1:Class), Pi(w1:Class), ((y1 in U) -> ((v1 in U) -> ((w1 in U) -> (({{y1, y1}, {y1, v1}} in h) -> (({{y1, y1}, {y1, w1}} in h) -> (v1 = w1))))))) * ((DOPair(h, w) in g) * ((v in U) * ({{y, y}, {y, v}} in h))))))) -> Void)))))}}))))) -> (v = w)))))))))`
- **Proof Term:** `(λ(U:Class). (λ(g:Class). (λ(x:Class). (λ(pre:class-preuniverse(U)). (λ(inj:Injective(g)). (λ(hx:(x ∈ U)). (λ(y:Class). (λ(v:Class). (λ(w:Class). (λ(hy:(y ∈ U)). (λ(hv:(v ∈ U)). (λ(hw:(w ∈ U)). (λ(p:({{y, y}, {y, v}} ∈ Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})))))). (λ(q:({{y, y}, {y, w}} ∈ Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})))))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) v) choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))) w) (((((((((thm_diagonal_graph_value(U, g) x) y) v) pre) inj) hx) hy) hv) p)) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) w) choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))) (((((((((thm_diagonal_graph_value(U, g) x) y) w) pre) inj) hx) hy) hw) q)))))))))))))))))`
- **Axioms Used:** `axm_pair_set, axm_global_choice, pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-433 `thm_universe_union_not_larger` (Derived)

- **Identifier:** `thm_universe_union_not_larger` (`NBG-433`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(x:Class), (class-preuniverse(U) → ((x ∈ U) → ((U ≼ ⋃(x)) → 𝟘)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(x:Class), (class-preuniverse(U) -> ((x in U) -> ((U <= Union(x)) -> Void)))`
- **Proof Term:** `(λ(U:Class). (λ(x:Class). (λ(pre:class-preuniverse(U)). (λ(hx:(x ∈ U)). (λ(le:(U ≼ ⋃(x))). ((let asT:∃(g:Class)(((g : U → ⋃(x)) × Injective(g))) = le in asT 𝟘) (λ(g:Class). (λ(hg:((g : U → ⋃(x)) × Injective(g))). ((((((thm_class_map_total(g, U) ⋃(x)) fst(hg)) Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}))))) ((((thm_diagonal_graph_in_universe(U, g) x) pre) snd(hg)) hx)) 𝟘) (λ(w:Class). (λ(hw:((w ∈ ⋃(x)) × (DOPair(Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})))), w) ∈ g))). ((let asT:∃(y∈x)((w ∈ y)) = fst(hw) in asT 𝟘) (λ(y:Class). (λ(hy:((y ∈ x) × (w ∈ y))). ((λ(un:((choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))) ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))) ∈ U) × ({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}} ∈ h))))))) → 𝟘))). (snd(un) (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ y) × (∃(h:Class)(((Π(y1:Class), Π(v:Class), Π(w1:Class), ((y1 ∈ U) → ((v ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v = w1))))))) × ((DOPair(h, x1) ∈ g) × ((choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))) ∈ U) × ({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}} ∈ h))))))) → C)). ((k w) ⟨snd(hy), (λ(C:Prop). (λ(k:Π(h:Class), (((Π(y:Class), Π(v:Class), Π(w:Class), ((y ∈ U) → ((v ∈ U) → ((w ∈ U) → (({{y, y}, {y, v}} ∈ h) → (({{y, y}, {y, w}} ∈ h) → (v = w))))))) × ((DOPair(h, w) ∈ g) × ((choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘))))) ∈ U) × ({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}} ∈ h)))) → C)). ((k Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}))))) ⟨((((thm_diagonal_graph_function(U, g) x) pre) snd(hg)) hx), ⟨snd(hw), ⟨fst(un), let asT:({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}} ∈ Kappa((λ(p:Class). ∃(y∈x)((p = {{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}))))) = let asT:(set({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}) × (∃(z∈x)(({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}} = {{z, z}, {z, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈z)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{z, z}, {z, v}} ∈ h))))))) → 𝟘)))))}})))) = ⟨(thm_member_is_set({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}}, U) ((((thm_universe_kuratowski_pair(U, y) choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))) pre) ((((thm_universe_member_member(U, x) y) pre) hx) fst(hy))) fst(un))), (λ(C:Prop). (λ(k:Π(z:Class), (((z ∈ x) × ({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}} = {{z, z}, {z, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈z)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{z, z}, {z, v}} ∈ h))))))) → 𝟘)))))}})) → C)). ((k y) ⟨fst(hy), refl({{y, y}, {y, choice(Kappa((λ(v:Class). ((v ∈ U) × ((∃(w∈y)(∃(h:Class)(((Π(y1:Class), Π(v1:Class), Π(w1:Class), ((y1 ∈ U) → ((v1 ∈ U) → ((w1 ∈ U) → (({{y1, y1}, {y1, v1}} ∈ h) → (({{y1, y1}, {y1, w1}} ∈ h) → (v1 = w1))))))) × ((DOPair(h, w) ∈ g) × ((v ∈ U) × ({{y, y}, {y, v}} ∈ h))))))) → 𝟘)))))}})⟩)))⟩ in asT in asT⟩⟩⟩)))⟩))))) ((((thm_diagonal_value_unreached(U, g) y) pre) snd(hg)) ((((thm_universe_member_member(U, x) y) pre) hx) fst(hy))))))))))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-434 `thm_universe_union_closed` (Derived)

- **Identifier:** `thm_universe_union_closed` (`NBG-434`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(x:Class), (class-preuniverse(U) → ((x ∈ U) → (⋃(x) ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(x:Class), (class-preuniverse(U) -> ((x in U) -> (Union(x) in U)))`
- **Proof Term:** `(λ(U:Class). (λ(x:Class). (λ(pre:class-preuniverse(U)). (λ(hx:(x ∈ U)). pst_dneg_elim((⋃(x) ∈ U), (λ(n:((⋃(x) ∈ U) → 𝟘)). ((fst(((let asT:Π(B:Class), ((B ⊆ U) → ((((B ∈ U) → 𝟘) → ((B ≺ U) → 𝟘)) × (((B ≺ U) → 𝟘) → ((B ∈ U) → 𝟘)))) = thm_preuniverse_tight(U, pre) in asT ⋃(x)) (thm_big_union_least(x, U) (λ(y:Class). (λ(hy:(y ∈ x)). ((thm_trans_member_subset(U, y) thm_preuniverse_trans(U, pre)) ((((thm_universe_member_member(U, x) y) pre) hx) hy))))))) n) let asT:(⋃(x) ≺ U) = ((thm_universe_union_not_larger(U, x) pre) hx) in asT)))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-435 `thm_universe_singleton_closed` (Derived)

- **Identifier:** `thm_universe_singleton_closed` (`NBG-435`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), (class-preuniverse(U) → ((a ∈ U) → ({a} ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), (class-preuniverse(U) -> ((a in U) -> ({a} in U)))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(pre:class-preuniverse(U)). (λ(ha:(a ∈ U)). ((((thm_universe_subset_member(U, {a}) {a, a}) pre) thm_singleton_subset_upair_left(a, a)) (((thm_class_preuniverse_pair_closed(U, pre) a) a) ⟨ha, ha⟩))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-436 `thm_universe_binary_union_closed` (Derived)

- **Identifier:** `thm_universe_binary_union_closed` (`NBG-436`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), Π(b:Class), (class-preuniverse(U) → ((a ∈ U) → ((b ∈ U) → ((a ∪ b) ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), Pi(b:Class), (class-preuniverse(U) -> ((a in U) -> ((b in U) -> ((a u+ b) in U))))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(b:Class). (λ(pre:class-preuniverse(U)). (λ(ha:(a ∈ U)). (λ(hb:(b ∈ U)). ((((thm_universe_subset_member(U, (a ∪ b)) ⋃({a, b})) pre) (snd((thm_union_subset(a, b) ⋃({a, b}))) ⟨(thm_member_subset_big_union({a, b}, a) (thm_upair_left_in(a, b) (thm_member_is_set(a, U) ha))), (thm_member_subset_big_union({a, b}, b) (thm_upair_right_in(a, b) (thm_member_is_set(b, U) hb)))⟩)) ((thm_universe_union_closed(U, {a, b}) pre) (((thm_class_preuniverse_pair_closed(U, pre) a) b) ⟨ha, hb⟩)))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-437 `thm_universe_successor_closed` (Derived)

- **Identifier:** `thm_universe_successor_closed` (`NBG-437`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), (class-preuniverse(U) → ((a ∈ U) → (SuccOrd(a) ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), (class-preuniverse(U) -> ((a in U) -> (SuccOrd(a) in U)))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(pre:class-preuniverse(U)). (λ(ha:(a ∈ U)). let asT:(SuccOrd(a) ∈ U) = ((((thm_universe_binary_union_closed(U, a) {a}) pre) ha) ((thm_universe_singleton_closed(U, a) pre) ha)) in asT))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-438 `thm_universe_emptyset` (Derived)

- **Identifier:** `thm_universe_emptyset` (`NBG-438`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), (class-preuniverse(U) → ((a ∈ U) → (∅ ∈ U)))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), (class-preuniverse(U) -> ((a in U) -> (EmptySet in U)))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(pre:class-preuniverse(U)). (λ(ha:(a ∈ U)). ((((thm_universe_subset_member(U, ∅) a) pre) thm_emptyset_subset_all(a)) ha)))))`
- **Axioms Used:** `pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-439 `thm_universe_mark_closed` (Derived)

- **Identifier:** `thm_universe_mark_closed` (`NBG-439`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), Π(n:Class), (class-preuniverse(U) → ((a ∈ U) → ((n ∈ U) → (mark(a, n) ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), Pi(n:Class), (class-preuniverse(U) -> ((a in U) -> ((n in U) -> (mark(a, n) in U))))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(n:Class). (λ(pre:class-preuniverse(U)). (λ(ha:(a ∈ U)). (λ(hn:(n ∈ U)). ((λ(tagged:∀(x∈a)((TaggedElement(x, n) ∈ U))). let asT:(mark(a, n) ∈ U) = ((((thm_universe_binary_union_closed(U, {{∅, n}}) Kappa((λ(z:Class). ∃(x∈a)((z = TaggedElement(x, n)))))) pre) ((thm_universe_singleton_closed(U, {∅, n}) pre) (((thm_class_preuniverse_pair_closed(U, pre) ∅) n) ⟨((thm_universe_emptyset(U, a) pre) ha), hn⟩))) (((((((thm_universe_covered_subclass_is_member(U, Kappa((λ(z:Class). ∃(x∈a)((z = TaggedElement(x, n)))))) a) (λ(x:Class). (λ(z:Class). (z = TaggedElement(x, n))))) pre) let asT:(Kappa((λ(z:Class). ∃(x∈a)((z = TaggedElement(x, n))))) ⊆ U) = (λ(z:Class). (λ(hz:(z ∈ Kappa((λ(z:Class). ∃(x∈a)((z = TaggedElement(x, n))))))). ((snd(hz) (z ∈ U)) (λ(x:Class). (λ(hx:((x ∈ a) × (z = TaggedElement(x, n)))). transport(Class, (λ(q:Class). (q ∈ U)), TaggedElement(x, n), z, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) TaggedElement(x, n)) snd(hx)), ((tagged x) fst(hx)))))))) in asT) ha) (λ(z:Class). (λ(hz:(z ∈ Kappa((λ(z:Class). ∃(x∈a)((z = TaggedElement(x, n))))))). snd(hz)))) (λ(x:Class). let asT:AtMostOne((λ(z:Class). (z = TaggedElement(x, n)))) = (λ(z:Class). (λ(u:Class). (λ(p:(z = TaggedElement(x, n))). (λ(q:(u = TaggedElement(x, n))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) z) TaggedElement(x, n)) u) p) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) u) TaggedElement(x, n)) q)))))) in asT))) in asT) (λ(x:Class). (λ(hx:(x ∈ a)). let asT:(TaggedElement(x, n) ∈ U) = (((thm_class_preuniverse_pair_closed(U, pre) {{{x}}}) n) ⟨((thm_universe_singleton_closed(U, {{x}}) pre) ((thm_universe_singleton_closed(U, {x}) pre) ((thm_universe_singleton_closed(U, x) pre) ((((thm_universe_member_member(U, a) x) pre) ha) hx)))), hn⟩) in asT)))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-440 `thm_universe_pair_closed` (Derived)

- **Identifier:** `thm_universe_pair_closed` (`NBG-440`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), Π(b:Class), (class-preuniverse(U) → ((a ∈ U) → ((b ∈ U) → (DOPair(a, b) ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), Pi(b:Class), (class-preuniverse(U) -> ((a in U) -> ((b in U) -> (DOPair(a, b) in U))))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(b:Class). (λ(pre:class-preuniverse(U)). (λ(ha:(a ∈ U)). (λ(hb:(b ∈ U)). ((λ(one:({∅} ∈ U)). let asT:(DOPair(a, b) ∈ U) = ((((thm_universe_binary_union_closed(U, mark(a, {∅})) mark(b, {∅, {∅}})) pre) ((((thm_universe_mark_closed(U, a) {∅}) pre) ha) one)) ((((thm_universe_mark_closed(U, b) {∅, {∅}}) pre) hb) (((thm_class_preuniverse_pair_closed(U, pre) ∅) {∅}) ⟨((thm_universe_emptyset(U, a) pre) ha), one⟩))) in asT) ((thm_universe_singleton_closed(U, ∅) pre) ((thm_universe_emptyset(U, a) pre) ha)))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-441 `thm_universe_map_is_member` (Derived)

- **Identifier:** `thm_universe_map_is_member` (`NBG-441`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(b:Class), Π(f:Class), (class-preuniverse(U) → ((b ∈ U) → ((f : b → U) → (f ∈ U))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(b:Class), Pi(f:Class), (class-preuniverse(U) -> ((b in U) -> ((f : b -> U) -> (f in U))))`
- **Proof Term:** `(λ(U:Class). (λ(b:Class). (λ(f:Class). (λ(pre:class-preuniverse(U)). (λ(hb:(b ∈ U)). (λ(m:(f : b → U)). (((((((thm_universe_covered_subclass_is_member(U, f) b) (λ(x:Class). (λ(p:Class). ∃(y:Class)(((p = DOPair(x, y)) × (DOPair(x, y) ∈ f)))))) pre) let asT:(f ⊆ U) = (λ(p:Class). (λ(hp:(p ∈ f)). ((((fst(snd(let asT:(function(f) × ((∀(p∈f)(∃(x∈b)(∃(y∈U)((p = DOPair(x, y)))))) × (∀(x∈b)(∃(y∈U)((DOPair(x, y) ∈ f)))))) = m in asT)) p) hp) (p ∈ U)) (λ(x:Class). (λ(hx:((x ∈ b) × (∃(y∈U)((p = DOPair(x, y)))))). ((snd(hx) (p ∈ U)) (λ(y:Class). (λ(hy:((y ∈ U) × (p = DOPair(x, y)))). transport(Class, (λ(q:Class). (q ∈ U)), DOPair(x, y), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y)) snd(hy)), ((((thm_universe_pair_closed(U, x) y) pre) ((((thm_universe_member_member(U, b) x) pre) hb) fst(hx))) fst(hy))))))))))) in asT) hb) (λ(p:Class). (λ(hp:(p ∈ f)). ((((fst(snd(let asT:(function(f) × ((∀(p∈f)(∃(x∈b)(∃(y∈U)((p = DOPair(x, y)))))) × (∀(x∈b)(∃(y∈U)((DOPair(x, y) ∈ f)))))) = m in asT)) p) hp) ∃(x∈b)(∃(y:Class)(((p = DOPair(x, y)) × (DOPair(x, y) ∈ f))))) (λ(x:Class). (λ(hx:((x ∈ b) × (∃(y∈U)((p = DOPair(x, y)))))). (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ b) × (∃(y:Class)(((p = DOPair(x1, y)) × (DOPair(x1, y) ∈ f))))) → C)). ((k x) ⟨fst(hx), ((snd(hx) ∃(y:Class)(((p = DOPair(x, y)) × (DOPair(x, y) ∈ f)))) (λ(y:Class). (λ(hy:((y ∈ U) × (p = DOPair(x, y)))). (λ(C:Prop). (λ(k:Π(x1:Class), (((p = DOPair(x, x1)) × (DOPair(x, x1) ∈ f)) → C)). ((k y) ⟨snd(hy), transport(Class, (λ(q:Class). (q ∈ f)), p, DOPair(x, y), snd(hy), hp)⟩))))))⟩))))))))) (λ(x:Class). let asT:AtMostOne((λ(p:Class). ∃(y:Class)(((p = DOPair(x, y)) × (DOPair(x, y) ∈ f))))) = (λ(p:Class). (λ(q:Class). (λ(hp:∃(y:Class)(((p = DOPair(x, y)) × (DOPair(x, y) ∈ f)))). (λ(hq:∃(y:Class)(((q = DOPair(x, y)) × (DOPair(x, y) ∈ f)))). ((hp (p = q)) (λ(y:Class). (λ(hy:((p = DOPair(x, y)) × (DOPair(x, y) ∈ f))). ((hq (p = q)) (λ(z:Class). (λ(hz:((q = DOPair(x, z)) × (DOPair(x, z) ∈ f))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) p) DOPair(x, y)) q) fst(hy)) transport(Class, (λ(w:Class). (DOPair(x, w) = q)), z, y, ((((thm_func_unique(f, ((thm_class_map_func(f, b) U) m)) x) z) y) ⟨snd(hz), snd(hy)⟩), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) q) DOPair(x, z)) fst(hz)))))))))))))) in asT))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-442 `thm_sets_in_common_universe` (Derived)

- **Identifier:** `thm_sets_in_common_universe` (`NBG-442`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), (set(a) → (set(b) → ∃(U:Class)((universe(U) × ((a ∈ U) × (b ∈ U))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), (set(a) -> (set(b) -> exists(U:Class)((universe(U) * ((a in U) * (b in U))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:set(a)). (λ(hb:set(b)). ((axm_tarski_universes({a, b}, (axm_pair_set(a, b) ⟨ha, hb⟩)) ∃(U:Class)((universe(U) × ((a ∈ U) × (b ∈ U))))) (λ(U:Class). (λ(hU:(universe(U) × ({a, b} ∈ U))). (λ(C:Prop). (λ(k:Π(x:Class), ((universe(x) × ((a ∈ x) × (b ∈ x))) → C)). ((k U) ⟨fst(hU), ⟨((((thm_universe_member_member(U, {a, b}) a) thm_universe_preuniverse(U, fst(hU))) snd(hU)) (thm_upair_left_in(a, b) ha)), ((((thm_universe_member_member(U, {a, b}) b) thm_universe_preuniverse(U, fst(hU))) snd(hU)) (thm_upair_right_in(a, b) hb))⟩⟩))))))))))`
- **Axioms Used:** `axm_tarski_universes, axm_pair_set`
- **Definitions Used:** `(none)`

### NBG-443 `thm_class_map_weaken` (Derived)

- **Identifier:** `thm_class_map_weaken` (`NBG-443`, kind: `Derived`)
- **Statement (Unicode):** `Π(f:Class), Π(A:Class), Π(B:Class), Π(C:Class), ((f : A → B) → ((B ⊆ C) → (f : A → C)))`
- **Statement (ASCII):** `Pi(f:Class), Pi(A:Class), Pi(B:Class), Pi(C:Class), ((f : A -> B) -> ((B c= C) -> (f : A -> C)))`
- **Proof Term:** `(λ(f:Class). (λ(A:Class). (λ(B:Class). (λ(C:Class). (λ(m:(f : A → B)). (λ(s:(B ⊆ C)). let asT:(f : A → C) = let asT:(function(f) × ((∀(p∈f)(∃(x∈A)(∃(y∈C)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈C)((DOPair(x, y) ∈ f)))))) = ⟨((thm_class_map_func(f, A) B) m), ⟨(λ(p:Class). (λ(hp:(p ∈ f)). ((((fst(snd(let asT:(function(f) × ((∀(p∈f)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ f)))))) = m in asT)) p) hp) ∃(x∈A)(∃(y∈C)((p = DOPair(x, y))))) (λ(x:Class). (λ(hx:((x ∈ A) × (∃(y∈B)((p = DOPair(x, y)))))). (λ(C1:Prop). (λ(k:Π(x1:Class), (((x1 ∈ A) × (∃(y∈C)((p = DOPair(x1, y))))) → C1)). ((k x) ⟨fst(hx), ((snd(hx) ∃(y∈C)((p = DOPair(x, y)))) (λ(y:Class). (λ(hy:((y ∈ B) × (p = DOPair(x, y)))). (λ(C1:Prop). (λ(k:Π(x1:Class), (((x1 ∈ C) × (p = DOPair(x, x1))) → C1)). ((k y) ⟨(((thm_subset_member(B, C) s) y) fst(hy)), snd(hy)⟩))))))⟩)))))))), (λ(x:Class). (λ(hx:(x ∈ A)). ((((((thm_class_map_total(f, A) B) m) x) hx) ∃(y∈C)((DOPair(x, y) ∈ f))) (λ(y:Class). (λ(hy:((y ∈ B) × (DOPair(x, y) ∈ f))). (λ(C1:Prop). (λ(k:Π(x1:Class), (((x1 ∈ C) × (DOPair(x, x1) ∈ f)) → C1)). ((k y) ⟨(((thm_subset_member(B, C) s) y) fst(hy)), snd(hy)⟩))))))))⟩⟩ in asT in asT))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-444 `thm_map_between_sets_is_set` (Derived)

- **Identifier:** `thm_map_between_sets_is_set` (`NBG-444`, kind: `Derived`)
- **Statement (Unicode):** `Π(f:Class), Π(a:Class), Π(B:Class), (set(a) → (set(B) → ((f : a → B) → set(f))))`
- **Statement (ASCII):** `Pi(f:Class), Pi(a:Class), Pi(B:Class), (set(a) -> (set(B) -> ((f : a -> B) -> set(f))))`
- **Proof Term:** `(λ(f:Class). (λ(a:Class). (λ(B:Class). (λ(ha:set(a)). (λ(hB:set(B)). (λ(m:(f : a → B)). ((((thm_sets_in_common_universe(a, B) ha) hB) set(f)) (λ(U:Class). (λ(hU:(universe(U) × ((a ∈ U) × (B ∈ U)))). (thm_member_is_set(f, U) ((((thm_universe_map_is_member(U, a) f) thm_universe_preuniverse(U, fst(hU))) fst(snd(hU))) ((((thm_class_map_weaken(f, a) B) U) m) ((thm_trans_member_subset(U, B) thm_preuniverse_trans(U, thm_universe_preuniverse(U, fst(hU)))) snd(snd(hU)))))))))))))))`
- **Axioms Used:** `axm_tarski_universes, axm_pair_set, pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-445 `thm_recursion_graph_closed` (Derived)

- **Identifier:** `thm_recursion_graph_closed` (`NBG-445`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), Π(b:Class), Π(f:Class), ((b ∈ On) → ((f ⊆ RecOn(G)) → ((f : b → V) → (set(f) → (set((G f)) → (DOPair(b, (G f)) ∈ RecOn(G)))))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), Pi(b:Class), Pi(f:Class), ((b in On) -> ((f c= RecOn(G)) -> ((f : b -> V) -> (set(f) -> (set((G f)) -> (DOPair(b, (G f)) in RecOn(G)))))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(b:Class). (λ(f:Class). (λ(hb:(b ∈ On)). (λ(s:(f ⊆ RecOn(G))). (λ(m:(f : b → V)). (λ(sf:set(f)). (λ(sg:set((G f))). let asT:(DOPair(b, (G f)) ∈ RecOn(G)) = let asT:(set(DOPair(b, (G f))) × (Π(X:Class), ((Π(b:Class), Π(f:Class), ((b ∈ On) → ((f ⊆ X) → ((f : b → V) → (set(f) → (set((G f)) → (DOPair(b, (G f)) ∈ X))))))) → (DOPair(b, (G f)) ∈ X)))) = ⟨(thm_dunaev_pair_set(b, (G f)) ⟨fst(hb), sg⟩), (λ(X:Class). (λ(c:Π(b:Class), Π(f:Class), ((b ∈ On) → ((f ⊆ X) → ((f : b → V) → (set(f) → (set((G f)) → (DOPair(b, (G f)) ∈ X))))))). (((((((c b) f) hb) let asT:(f ⊆ X) = (λ(z:Class). (λ(hz:(z ∈ f)). ((snd(let asT:(set(z) × (Π(X:Class), ((Π(b:Class), Π(f:Class), ((b ∈ On) → ((f ⊆ X) → ((f : b → V) → (set(f) → (set((G f)) → (DOPair(b, (G f)) ∈ X))))))) → (z ∈ X)))) = (((thm_subset_member(f, RecOn(G)) s) z) hz) in asT) X) c))) in asT) m) sf) sg)))⟩ in asT in asT))))))))`
- **Axioms Used:** `axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-446 `thm_derived_in_recursion_graph` (Derived)

- **Identifier:** `thm_derived_in_recursion_graph` (`NBG-446`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), Π(p:Class), ((∃(b:Class)(∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f))))))))))) → (p ∈ RecOn(G)))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), Pi(p:Class), ((exists(b:Class)(exists(f:Class)(((b in On) * ((f c= RecOn(G)) * ((f : b -> V) * (set(f) * (set((G f)) * (p = DOPair(b, (G f))))))))))) -> (p in RecOn(G)))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(p:Class). (λ(d:∃(b:Class)(∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f))))))))))). ((d (p ∈ RecOn(G))) (λ(b:Class). (λ(hb:∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f)))))))))). ((hb (p ∈ RecOn(G))) (λ(f:Class). (λ(h:((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f))))))))). transport(Class, (λ(q:Class). (q ∈ RecOn(G))), DOPair(b, (G f)), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(b, (G f))) snd(snd(snd(snd(snd(h)))))), ((((((thm_recursion_graph_closed(G, b) f) fst(h)) fst(snd(h))) fst(snd(snd(h)))) fst(snd(snd(snd(h))))) fst(snd(snd(snd(snd(h))))))))))))))))`
- **Axioms Used:** `axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-447 `thm_recursion_graph_member_derived` (Derived)

- **Identifier:** `thm_recursion_graph_member_derived` (`NBG-447`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), ∀(p∈RecOn(G))(∃(b:Class)(∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f)))))))))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), forall(p in RecOn(G))(exists(b:Class)(exists(f:Class)(((b in On) * ((f c= RecOn(G)) * ((f : b -> V) * (set(f) * (set((G f)) * (p = DOPair(b, (G f)))))))))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(p:Class). (λ(h:(p ∈ RecOn(G))). snd(let asT:(set(p) × (∃(b:Class)(∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f)))))))))))) = ((snd(let asT:(set(p) × (Π(X:Class), ((Π(b:Class), Π(f:Class), ((b ∈ On) → ((f ⊆ X) → ((f : b → V) → (set(f) → (set((G f)) → (DOPair(b, (G f)) ∈ X))))))) → (p ∈ X)))) = h in asT) Kappa((λ(p:Class). ∃(b:Class)(∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f))))))))))))) (λ(b:Class). (λ(f:Class). (λ(hb:(b ∈ On)). (λ(s:(f ⊆ Kappa((λ(p:Class). ∃(b:Class)(∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f)))))))))))))). (λ(m:(f : b → V)). (λ(sf:set(f)). (λ(sg:set((G f))). let asT:(DOPair(b, (G f)) ∈ Kappa((λ(p:Class). ∃(b:Class)(∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f))))))))))))) = let asT:(set(DOPair(b, (G f))) × (∃(b1:Class)(∃(f1:Class)(((b1 ∈ On) × ((f1 ⊆ RecOn(G)) × ((f1 : b1 → V) × (set(f1) × (set((G f1)) × (DOPair(b, (G f)) = DOPair(b1, (G f1)))))))))))) = ⟨(thm_dunaev_pair_set(b, (G f)) ⟨fst(hb), sg⟩), (λ(C:Prop). (λ(k:Π(c:Class), ((∃(f1:Class)(((c ∈ On) × ((f1 ⊆ RecOn(G)) × ((f1 : c → V) × (set(f1) × (set((G f1)) × (DOPair(b, (G f)) = DOPair(c, (G f1)))))))))) → C)). ((k b) (λ(C:Prop). (λ(k:Π(g:Class), (((b ∈ On) × ((g ⊆ RecOn(G)) × ((g : b → V) × (set(g) × (set((G g)) × (DOPair(b, (G f)) = DOPair(b, (G g)))))))) → C)). ((k f) ⟨hb, ⟨let asT:(f ⊆ RecOn(G)) = (λ(z:Class). (λ(hz:(z ∈ f)). (thm_derived_in_recursion_graph(G, z) snd(let asT:(set(z) × (∃(b:Class)(∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (z = DOPair(b, (G f)))))))))))) = (((thm_subset_member(f, Kappa((λ(p:Class). ∃(b:Class)(∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f))))))))))))) s) z) hz) in asT)))) in asT, ⟨m, ⟨sf, ⟨sg, refl(DOPair(b, (G f)))⟩⟩⟩⟩⟩))))))⟩ in asT in asT)))))))) in asT))))`
- **Axioms Used:** `axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-448 `thm_recursion_graph_pair` (Derived)

- **Identifier:** `thm_recursion_graph_pair` (`NBG-448`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), Π(b:Class), Π(y:Class), ((DOPair(b, y) ∈ RecOn(G)) → ((b ∈ On) × (∃(f:Class)(((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (y = (G f)))))))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), Pi(b:Class), Pi(y:Class), ((DOPair(b, y) in RecOn(G)) -> ((b in On) * (exists(f:Class)(((f c= RecOn(G)) * ((f : b -> V) * (set(f) * (y = (G f)))))))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(b:Class). (λ(y:Class). (λ(h:(DOPair(b, y) ∈ RecOn(G))). (((thm_recursion_graph_member_derived(G, DOPair(b, y)) h) ((b ∈ On) × (∃(f:Class)(((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (y = (G f))))))))) (λ(c:Class). (λ(hc:∃(f:Class)(((c ∈ On) × ((f ⊆ RecOn(G)) × ((f : c → V) × (set(f) × (set((G f)) × (DOPair(b, y) = DOPair(c, (G f)))))))))). ((hc ((b ∈ On) × (∃(f:Class)(((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (y = (G f))))))))) (λ(f:Class). (λ(d:((c ∈ On) × ((f ⊆ RecOn(G)) × ((f : c → V) × (set(f) × (set((G f)) × (DOPair(b, y) = DOPair(c, (G f))))))))). ((λ(e:((b = c) × (y = (G f)))). ⟨transport(Class, (λ(q:Class). (q ∈ On)), c, b, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) c) fst(e)), fst(d)), (λ(C:Prop). (λ(k:Π(x:Class), (((x ⊆ RecOn(G)) × ((x : b → V) × (set(x) × (y = (G x))))) → C)). ((k f) ⟨fst(snd(d)), ⟨transport(Class, (λ(q:Class). (f : q → V)), c, b, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) b) c) fst(e)), fst(snd(snd(d)))), ⟨fst(snd(snd(snd(d)))), snd(e)⟩⟩⟩)))⟩) (((thm_dunaev_pair_injectivity(b, y) c) (G f)) snd(snd(snd(snd(snd(d)))))))))))))))))`
- **Axioms Used:** `axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-449 `thm_pair_in_restriction` (Derived)

- **Identifier:** `thm_pair_in_restriction` (`NBG-449`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(b:Class), Π(x:Class), Π(y:Class), ((x ∈ b) → ((DOPair(x, y) ∈ F) → (DOPair(x, y) ∈ Restrict(F, b))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(b:Class), Pi(x:Class), Pi(y:Class), ((x in b) -> ((DOPair(x, y) in F) -> (DOPair(x, y) in Restrict(F, b))))`
- **Proof Term:** `(λ(F:Class). (λ(b:Class). (λ(x:Class). (λ(y:Class). (λ(hx:(x ∈ b)). (λ(h:(DOPair(x, y) ∈ F)). let asT:(DOPair(x, y) ∈ Restrict(F, b)) = let asT:((DOPair(x, y) ∈ F) × (pr1(DOPair(x, y)) ∈ b)) = ⟨h, transport(Class, (λ(q:Class). (q ∈ b)), x, pr1(DOPair(x, y)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) pr1(DOPair(x, y))) x) thm_dunaev_pr1_derived(x, y)), hx)⟩ in asT in asT))))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-450 `thm_pair_of_restriction` (Derived)

- **Identifier:** `thm_pair_of_restriction` (`NBG-450`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(b:Class), Π(x:Class), Π(y:Class), ((DOPair(x, y) ∈ Restrict(F, b)) → ((x ∈ b) × (DOPair(x, y) ∈ F)))`
- **Statement (ASCII):** `Pi(F:Class), Pi(b:Class), Pi(x:Class), Pi(y:Class), ((DOPair(x, y) in Restrict(F, b)) -> ((x in b) * (DOPair(x, y) in F)))`
- **Proof Term:** `(λ(F:Class). (λ(b:Class). (λ(x:Class). (λ(y:Class). (λ(h:(DOPair(x, y) ∈ Restrict(F, b))). ((λ(k:((DOPair(x, y) ∈ F) × (pr1(DOPair(x, y)) ∈ b))). ⟨transport(Class, (λ(q:Class). (q ∈ b)), pr1(DOPair(x, y)), x, thm_dunaev_pr1_derived(x, y), snd(k)), fst(k)⟩) let asT:((DOPair(x, y) ∈ F) × (pr1(DOPair(x, y)) ∈ b)) = h in asT))))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-451 `thm_recursion_graph_pairs_only` (Derived)

- **Identifier:** `thm_recursion_graph_pairs_only` (`NBG-451`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), ∀(p∈RecOn(G))(∃(x:Class)(∃(y:Class)((p = DOPair(x, y)))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), forall(p in RecOn(G))(exists(x:Class)(exists(y:Class)((p = DOPair(x, y)))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(p:Class). (λ(h:(p ∈ RecOn(G))). (((thm_recursion_graph_member_derived(G, p) h) ∃(x:Class)(∃(y:Class)((p = DOPair(x, y))))) (λ(c:Class). (λ(hc:∃(f:Class)(((c ∈ On) × ((f ⊆ RecOn(G)) × ((f : c → V) × (set(f) × (set((G f)) × (p = DOPair(c, (G f)))))))))). ((hc ∃(x:Class)(∃(y:Class)((p = DOPair(x, y))))) (λ(f:Class). (λ(d:((c ∈ On) × ((f ⊆ RecOn(G)) × ((f : c → V) × (set(f) × (set((G f)) × (p = DOPair(c, (G f))))))))). (λ(C:Prop). (λ(k:Π(x:Class), ((∃(y:Class)((p = DOPair(x, y)))) → C)). ((k c) (λ(C:Prop). (λ(k:Π(y:Class), ((p = DOPair(c, y)) → C)). ((k (G f)) snd(snd(snd(snd(snd(d))))))))))))))))))))`
- **Axioms Used:** `axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements`
- **Definitions Used:** `(none)`

### NBG-452 `thm_class_map_pairs_only` (Derived)

- **Identifier:** `thm_class_map_pairs_only` (`NBG-452`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(B:Class), ((F : A → B) → ∀(p∈F)(∃(x:Class)(∃(y:Class)((p = DOPair(x, y))))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(B:Class), ((F : A -> B) -> forall(p in F)(exists(x:Class)(exists(y:Class)((p = DOPair(x, y))))))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(B:Class). (λ(m:(F : A → B)). (λ(p:Class). (λ(hp:(p ∈ F)). ((((fst(snd(let asT:(function(F) × ((∀(p∈F)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ F)))))) = m in asT)) p) hp) ∃(x:Class)(∃(y:Class)((p = DOPair(x, y))))) (λ(x:Class). (λ(hx:((x ∈ A) × (∃(y∈B)((p = DOPair(x, y)))))). ((snd(hx) ∃(x:Class)(∃(y:Class)((p = DOPair(x, y))))) (λ(y:Class). (λ(hy:((y ∈ B) × (p = DOPair(x, y)))). (λ(C:Prop). (λ(k:Π(x1:Class), ((∃(y:Class)((p = DOPair(x1, y)))) → C)). ((k x) (λ(C:Prop). (λ(k:Π(x1:Class), ((p = DOPair(x, x1)) → C)). ((k y) snd(hy)))))))))))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-453 `thm_class_map_pair` (Derived)

- **Identifier:** `thm_class_map_pair` (`NBG-453`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(B:Class), Π(x:Class), Π(y:Class), ((F : A → B) → ((DOPair(x, y) ∈ F) → ((x ∈ A) × (y ∈ B))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(B:Class), Pi(x:Class), Pi(y:Class), ((F : A -> B) -> ((DOPair(x, y) in F) -> ((x in A) * (y in B))))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(B:Class). (λ(x:Class). (λ(y:Class). (λ(m:(F : A → B)). (λ(h:(DOPair(x, y) ∈ F)). ((((fst(snd(let asT:(function(F) × ((∀(p∈F)(∃(x∈A)(∃(y∈B)((p = DOPair(x, y)))))) × (∀(x∈A)(∃(y∈B)((DOPair(x, y) ∈ F)))))) = m in asT)) DOPair(x, y)) h) ((x ∈ A) × (y ∈ B))) (λ(u:Class). (λ(hu:((u ∈ A) × (∃(y1∈B)((DOPair(x, y) = DOPair(u, y1)))))). ((snd(hu) ((x ∈ A) × (y ∈ B))) (λ(v:Class). (λ(hv:((v ∈ B) × (DOPair(x, y) = DOPair(u, v)))). ((λ(e:((x = u) × (y = v))). ⟨transport(Class, (λ(k:Class). (k ∈ A)), u, x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) u) fst(e)), fst(hu)), transport(Class, (λ(k:Class). (k ∈ B)), v, y, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) y) v) snd(e)), fst(hv))⟩) (((thm_dunaev_pair_injectivity(x, y) u) v) snd(hv))))))))))))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-454 `thm_pair_classes_equal` (Derived)

- **Identifier:** `thm_pair_classes_equal` (`NBG-454`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(H:Class), ((∀(p∈F)(∃(x:Class)(∃(y:Class)((p = DOPair(x, y)))))) → ((∀(p∈H)(∃(x:Class)(∃(y:Class)((p = DOPair(x, y)))))) → ((Π(x:Class), Π(y:Class), ((DOPair(x, y) ∈ F) ↔ (DOPair(x, y) ∈ H))) → (F = H))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(H:Class), ((forall(p in F)(exists(x:Class)(exists(y:Class)((p = DOPair(x, y)))))) -> ((forall(p in H)(exists(x:Class)(exists(y:Class)((p = DOPair(x, y)))))) -> ((Pi(x:Class), Pi(y:Class), ((DOPair(x, y) in F) <-> (DOPair(x, y) in H))) -> (F = H))))`
- **Proof Term:** `(λ(F:Class). (λ(H:Class). (λ(pf:∀(p∈F)(∃(x:Class)(∃(y:Class)((p = DOPair(x, y)))))). (λ(ph:∀(p∈H)(∃(x:Class)(∃(y:Class)((p = DOPair(x, y)))))). (λ(e:Π(x:Class), Π(y:Class), ((DOPair(x, y) ∈ F) ↔ (DOPair(x, y) ∈ H))). (axm_extensionality(F, H) (λ(p:Class). ⟨(λ(hp:(p ∈ F)). ((((pf p) hp) (p ∈ H)) (λ(x:Class). (λ(hx:∃(y:Class)((p = DOPair(x, y)))). ((hx (p ∈ H)) (λ(y:Class). (λ(q:(p = DOPair(x, y))). transport(Class, (λ(w:Class). (w ∈ H)), DOPair(x, y), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y)) q), (fst(((e x) y)) transport(Class, (λ(w:Class). (w ∈ F)), p, DOPair(x, y), q, hp)))))))))), (λ(hp:(p ∈ H)). ((((ph p) hp) (p ∈ F)) (λ(x:Class). (λ(hx:∃(y:Class)((p = DOPair(x, y)))). ((hx (p ∈ F)) (λ(y:Class). (λ(q:(p = DOPair(x, y))). transport(Class, (λ(w:Class). (w ∈ F)), DOPair(x, y), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y)) q), (snd(((e x) y)) transport(Class, (λ(w:Class). (w ∈ H)), p, DOPair(x, y), q, hp))))))))))⟩)))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-455 `thm_restriction_pairs_only` (Derived)

- **Identifier:** `thm_restriction_pairs_only` (`NBG-455`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(b:Class), ((∀(p∈F)(∃(x:Class)(∃(y:Class)((p = DOPair(x, y)))))) → ∀(p∈Restrict(F, b))(∃(x:Class)(∃(y:Class)((p = DOPair(x, y))))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(b:Class), ((forall(p in F)(exists(x:Class)(exists(y:Class)((p = DOPair(x, y)))))) -> forall(p in Restrict(F, b))(exists(x:Class)(exists(y:Class)((p = DOPair(x, y))))))`
- **Proof Term:** `(λ(F:Class). (λ(b:Class). (λ(h:∀(p∈F)(∃(x:Class)(∃(y:Class)((p = DOPair(x, y)))))). (λ(p:Class). (λ(hp:(p ∈ Restrict(F, b))). ((h p) fst(let asT:((p ∈ F) × (pr1(p) ∈ b)) = hp in asT)))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-456 `thm_function_inside_is_restriction` (Derived)

- **Identifier:** `thm_function_inside_is_restriction` (`NBG-456`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(f:Class), Π(b:Class), ((∀(p∈F)(∃(x:Class)(∃(y:Class)((p = DOPair(x, y)))))) → ((f ⊆ F) → ((f : b → V) → ((∀(c∈b)(Π(y:Class), Π(z:Class), ((DOPair(c, y) ∈ F) → ((DOPair(c, z) ∈ F) → (y = z))))) → (f = Restrict(F, b))))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(f:Class), Pi(b:Class), ((forall(p in F)(exists(x:Class)(exists(y:Class)((p = DOPair(x, y)))))) -> ((f c= F) -> ((f : b -> V) -> ((forall(c in b)(Pi(y:Class), Pi(z:Class), ((DOPair(c, y) in F) -> ((DOPair(c, z) in F) -> (y = z))))) -> (f = Restrict(F, b))))))`
- **Proof Term:** `(λ(F:Class). (λ(f:Class). (λ(b:Class). (λ(po:∀(p∈F)(∃(x:Class)(∃(y:Class)((p = DOPair(x, y)))))). (λ(s:(f ⊆ F)). (λ(m:(f : b → V)). (λ(one:∀(c∈b)(Π(y:Class), Π(z:Class), ((DOPair(c, y) ∈ F) → ((DOPair(c, z) ∈ F) → (y = z))))). (((thm_pair_classes_equal(f, Restrict(F, b)) ((thm_class_map_pairs_only(f, b) V) m)) (thm_restriction_pairs_only(F, b) po)) (λ(x:Class). (λ(y:Class). ⟨(λ(h:(DOPair(x, y) ∈ f)). ((((thm_pair_in_restriction(F, b) x) y) fst((((((thm_class_map_pair(f, b) V) x) y) m) h))) (((thm_subset_member(f, F) s) DOPair(x, y)) h))), (λ(h:(DOPair(x, y) ∈ Restrict(F, b))). ((λ(k:((x ∈ b) × (DOPair(x, y) ∈ F))). ((((((thm_class_map_total(f, b) V) m) x) fst(k)) (DOPair(x, y) ∈ f)) (λ(z:Class). (λ(hz:((z ∈ V) × (DOPair(x, z) ∈ f))). transport(Class, (λ(w:Class). (DOPair(x, w) ∈ f)), z, y, ((((((one x) fst(k)) z) y) (((thm_subset_member(f, F) s) DOPair(x, z)) snd(hz))) snd(k)), snd(hz)))))) (((thm_pair_of_restriction(F, b) x) y) h)))⟩))))))))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_empty_set, pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-457 `thm_recursion_one_value` (Derived)

- **Identifier:** `thm_recursion_one_value` (`NBG-457`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), Π(M:Class), Π(b:Class), (((∃(y∈M)((DOPair(b, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(b, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), b)))))) → Π(y:Class), Π(z:Class), ((DOPair(b, y) ∈ RecOn(G)) → ((DOPair(b, z) ∈ RecOn(G)) → (y = z))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), Pi(M:Class), Pi(b:Class), (((exists(y in M)((DOPair(b, y) in RecOn(G)))) * (Pi(y:Class), ((DOPair(b, y) in RecOn(G)) -> (y = (G Restrict(RecOn(G), b)))))) -> Pi(y:Class), Pi(z:Class), ((DOPair(b, y) in RecOn(G)) -> ((DOPair(b, z) in RecOn(G)) -> (y = z))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(M:Class). (λ(b:Class). (λ(h:((∃(y∈M)((DOPair(b, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(b, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), b))))))). (λ(y:Class). (λ(z:Class). (λ(hy:(DOPair(b, y) ∈ RecOn(G))). (λ(hz:(DOPair(b, z) ∈ RecOn(G))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) y) (G Restrict(RecOn(G), b))) z) ((snd(h) y) hy)) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) z) (G Restrict(RecOn(G), b))) ((snd(h) z) hz)))))))))))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-458 `thm_recursion_restriction_map` (Derived)

- **Identifier:** `thm_recursion_restriction_map` (`NBG-458`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), Π(M:Class), Π(b:Class), ((∀(c∈b)(((∃(y∈M)((DOPair(c, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(c, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), c)))))))) → (Restrict(RecOn(G), b) : b → M))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), Pi(M:Class), Pi(b:Class), ((forall(c in b)(((exists(y in M)((DOPair(c, y) in RecOn(G)))) * (Pi(y:Class), ((DOPair(c, y) in RecOn(G)) -> (y = (G Restrict(RecOn(G), c)))))))) -> (Restrict(RecOn(G), b) : b -> M))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(M:Class). (λ(b:Class). (λ(ih:∀(c∈b)(((∃(y∈M)((DOPair(c, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(c, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), c)))))))). let asT:(Restrict(RecOn(G), b) : b → M) = let asT:(function(Restrict(RecOn(G), b)) × ((∀(p∈Restrict(RecOn(G), b))(∃(x∈b)(∃(y∈M)((p = DOPair(x, y)))))) × (∀(x∈b)(∃(y∈M)((DOPair(x, y) ∈ Restrict(RecOn(G), b))))))) = ⟨let asT:function(Restrict(RecOn(G), b)) = (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h:((DOPair(x, y) ∈ Restrict(RecOn(G), b)) × (DOPair(x, z) ∈ Restrict(RecOn(G), b)))). ((((((thm_recursion_one_value(G, M) x) ((ih x) fst((((thm_pair_of_restriction(RecOn(G), b) x) y) fst(h))))) y) z) snd((((thm_pair_of_restriction(RecOn(G), b) x) y) fst(h)))) snd((((thm_pair_of_restriction(RecOn(G), b) x) z) snd(h)))))))) in asT, ⟨(λ(p:Class). (λ(hp:(p ∈ Restrict(RecOn(G), b))). (((((thm_restriction_pairs_only(RecOn(G), b) thm_recursion_graph_pairs_only(G)) p) hp) ∃(x∈b)(∃(y∈M)((p = DOPair(x, y))))) (λ(x:Class). (λ(hx:∃(y:Class)((p = DOPair(x, y)))). ((hx ∃(x∈b)(∃(y∈M)((p = DOPair(x, y))))) (λ(y:Class). (λ(e:(p = DOPair(x, y))). ((λ(k:((x ∈ b) × (DOPair(x, y) ∈ RecOn(G)))). (λ(C:Prop). (λ(k1:Π(x1:Class), (((x1 ∈ b) × (∃(y∈M)((p = DOPair(x1, y))))) → C)). ((k1 x) ⟨fst(k), (λ(C:Prop). (λ(k1:Π(x1:Class), (((x1 ∈ M) × (p = DOPair(x, x1))) → C)). ((k1 y) ⟨((fst(((ih x) fst(k))) (y ∈ M)) (λ(z:Class). (λ(hz:((z ∈ M) × (DOPair(x, z) ∈ RecOn(G)))). transport(Class, (λ(w:Class). (w ∈ M)), z, y, ((((((thm_recursion_one_value(G, M) x) ((ih x) fst(k))) z) y) snd(hz)) snd(k)), fst(hz))))), e⟩)))⟩)))) (((thm_pair_of_restriction(RecOn(G), b) x) y) transport(Class, (λ(w:Class). (w ∈ Restrict(RecOn(G), b))), p, DOPair(x, y), e, hp))))))))))), (λ(x:Class). (λ(hx:(x ∈ b)). ((fst(((ih x) hx)) ∃(y∈M)((DOPair(x, y) ∈ Restrict(RecOn(G), b)))) (λ(y:Class). (λ(hy:((y ∈ M) × (DOPair(x, y) ∈ RecOn(G)))). (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ M) × (DOPair(x, x1) ∈ Restrict(RecOn(G), b))) → C)). ((k y) ⟨fst(hy), ((((thm_pair_in_restriction(RecOn(G), b) x) y) hx) snd(hy))⟩))))))))⟩⟩ in asT in asT))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_empty_set, axm_union_set, axm_exponent`
- **Definitions Used:** `(none)`

### NBG-459 `thm_recursion_step` (Derived)

- **Identifier:** `thm_recursion_step` (`NBG-459`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), Π(a:Class), Π(M:Class), Π(b:Class), ((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M)))))) → ((b ∈ a) → ((b ∈ On) → ((∀(c∈b)(((∃(y∈M)((DOPair(c, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(c, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), c)))))))) → ((∃(y∈M)((DOPair(b, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(b, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), b))))))))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), Pi(a:Class), Pi(M:Class), Pi(b:Class), ((set(M) * (Pi(b:Class), Pi(f:Class), ((b in a) -> ((f : b -> M) -> (set(f) -> ((G f) in M)))))) -> ((b in a) -> ((b in On) -> ((forall(c in b)(((exists(y in M)((DOPair(c, y) in RecOn(G)))) * (Pi(y:Class), ((DOPair(c, y) in RecOn(G)) -> (y = (G Restrict(RecOn(G), c)))))))) -> ((exists(y in M)((DOPair(b, y) in RecOn(G)))) * (Pi(y:Class), ((DOPair(b, y) in RecOn(G)) -> (y = (G Restrict(RecOn(G), b))))))))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(a:Class). (λ(M:Class). (λ(b:Class). (λ(sb:(set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))). (λ(hb:(b ∈ a)). (λ(ob:(b ∈ On)). (λ(ih:∀(c∈b)(((∃(y∈M)((DOPair(c, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(c, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), c)))))))). ((λ(m:(Restrict(RecOn(G), b) : b → M)). ((λ(sr:set(Restrict(RecOn(G), b))). ((λ(hv:((G Restrict(RecOn(G), b)) ∈ M)). ⟨(λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ M) × (DOPair(b, y) ∈ RecOn(G))) → C)). ((k (G Restrict(RecOn(G), b))) ⟨hv, ((((((thm_recursion_graph_closed(G, b) Restrict(RecOn(G), b)) ob) let asT:(Restrict(RecOn(G), b) ⊆ RecOn(G)) = (λ(p:Class). (λ(hp:(p ∈ Restrict(RecOn(G), b))). fst(let asT:((p ∈ RecOn(G)) × (pr1(p) ∈ b)) = hp in asT))) in asT) ((((thm_class_map_weaken(Restrict(RecOn(G), b), b) M) V) m) thm_subset_v(M))) sr) (thm_member_is_set((G Restrict(RecOn(G), b)), M) hv))⟩))), (λ(y:Class). (λ(hy:(DOPair(b, y) ∈ RecOn(G))). ((snd(((thm_recursion_graph_pair(G, b) y) hy)) (y = (G Restrict(RecOn(G), b)))) (λ(f:Class). (λ(hf:((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (y = (G f)))))). transport(Class, (λ(w:Class). (y = (G w))), f, Restrict(RecOn(G), b), (((((thm_function_inside_is_restriction(RecOn(G), f) b) thm_recursion_graph_pairs_only(G)) fst(hf)) fst(snd(hf))) (λ(c:Class). (λ(hc:(c ∈ b)). ((thm_recursion_one_value(G, M) c) ((ih c) hc))))), snd(snd(snd(hf)))))))))⟩) (((((snd(sb) b) Restrict(RecOn(G), b)) hb) m) sr))) ((((thm_map_between_sets_is_set(Restrict(RecOn(G), b), b) M) fst(ob)) fst(sb)) m))) ((thm_recursion_restriction_map(G, M) b) ih))))))))))`
- **Axioms Used:** `axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-460 `thm_recursion_below` (Derived)

- **Identifier:** `thm_recursion_below` (`NBG-460`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), Π(a:Class), Π(M:Class), (Tr(a) → ((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M)))))) → ∀(b∈On)(((b ∈ a) → ((∃(y∈M)((DOPair(b, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(b, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), b))))))))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), Pi(a:Class), Pi(M:Class), (Tr(a) -> ((set(M) * (Pi(b:Class), Pi(f:Class), ((b in a) -> ((f : b -> M) -> (set(f) -> ((G f) in M)))))) -> forall(b in On)(((b in a) -> ((exists(y in M)((DOPair(b, y) in RecOn(G)))) * (Pi(y:Class), ((DOPair(b, y) in RecOn(G)) -> (y = (G Restrict(RecOn(G), b))))))))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(a:Class). (λ(M:Class). (λ(ta:Tr(a)). (λ(sb:(set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))). (λ(b:Class). (λ(ob:(b ∈ On)). ((thm_transfinite_induction((λ(b:Class). ((b ∈ a) → ((∃(y∈M)((DOPair(b, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(b, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), b)))))))), (λ(b:Class). (λ(ob:(b ∈ On)). (λ(ih:∀(c∈b)(((c ∈ a) → ((∃(y∈M)((DOPair(c, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(c, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), c))))))))). (λ(hb:(b ∈ a)). ((((((thm_recursion_step(G, a) M) b) sb) hb) ob) (λ(c:Class). (λ(hc:(c ∈ b)). (((ih c) hc) (((thm_subset_member(b, a) ((thm_trans_member_subset(a, b) ta) hb)) c) hc)))))))))) b) ob))))))))`
- **Axioms Used:** `axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-461 `thm_recursion_at_every_ordinal` (Derived)

- **Identifier:** `thm_recursion_at_every_ordinal` (`NBG-461`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), ((∀(a∈On)(∃(M:Class)((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))))) → ∀(a∈On)(∃(M:Class)(((∃(y∈M)((DOPair(a, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(a, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), a)))))))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), ((forall(a in On)(exists(M:Class)((set(M) * (Pi(b:Class), Pi(f:Class), ((b in a) -> ((f : b -> M) -> (set(f) -> ((G f) in M))))))))) -> forall(a in On)(exists(M:Class)(((exists(y in M)((DOPair(a, y) in RecOn(G)))) * (Pi(y:Class), ((DOPair(a, y) in RecOn(G)) -> (y = (G Restrict(RecOn(G), a)))))))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(H:∀(a∈On)(∃(M:Class)((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))))). (λ(a:Class). (λ(ha:(a ∈ On)). ((((H SuccOrd(a)) thm_successor_is_ordinal(a, ha)) ∃(M:Class)(((∃(y∈M)((DOPair(a, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(a, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), a)))))))) (λ(M:Class). (λ(hM:(set(M) × (Π(b:Class), Π(f:Class), ((b ∈ SuccOrd(a)) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))). (λ(C:Prop). (λ(k:Π(x:Class), (((∃(y∈x)((DOPair(a, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(a, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), a)))))) → C)). ((k M) ((((((thm_recursion_below(G, SuccOrd(a)) M) fst(snd(thm_successor_is_ordinal(a, ha)))) hM) a) ha) thm_member_of_successor(a, fst(ha)))))))))))))`
- **Axioms Used:** `pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-462 `thm_recursion_is_function_on_ordinals` (Derived)

- **Identifier:** `thm_recursion_is_function_on_ordinals` (`NBG-462`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), ((∀(a∈On)(∃(M:Class)((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))))) → (RecOn(G) : On → V))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), ((forall(a in On)(exists(M:Class)((set(M) * (Pi(b:Class), Pi(f:Class), ((b in a) -> ((f : b -> M) -> (set(f) -> ((G f) in M))))))))) -> (RecOn(G) : On -> V))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(H:∀(a∈On)(∃(M:Class)((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))))). let asT:(RecOn(G) : On → V) = let asT:(function(RecOn(G)) × ((∀(p∈RecOn(G))(∃(x∈On)(∃(y∈V)((p = DOPair(x, y)))))) × (∀(x∈On)(∃(y∈V)((DOPair(x, y) ∈ RecOn(G))))))) = ⟨let asT:function(RecOn(G)) = (λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h:((DOPair(x, y) ∈ RecOn(G)) × (DOPair(x, z) ∈ RecOn(G)))). ((((thm_recursion_at_every_ordinal(G, H) x) fst(((thm_recursion_graph_pair(G, x) y) fst(h)))) (y = z)) (λ(M:Class). (λ(r:((∃(y∈M)((DOPair(x, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(x, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), x))))))). ((((((thm_recursion_one_value(G, M) x) r) y) z) fst(h)) snd(h))))))))) in asT, ⟨(λ(p:Class). (λ(hp:(p ∈ RecOn(G))). (((thm_recursion_graph_member_derived(G, p) hp) ∃(x∈On)(∃(y∈V)((p = DOPair(x, y))))) (λ(b:Class). (λ(hb:∃(f:Class)(((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f)))))))))). ((hb ∃(x∈On)(∃(y∈V)((p = DOPair(x, y))))) (λ(f:Class). (λ(d:((b ∈ On) × ((f ⊆ RecOn(G)) × ((f : b → V) × (set(f) × (set((G f)) × (p = DOPair(b, (G f))))))))). (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ On) × (∃(y∈V)((p = DOPair(x, y))))) → C)). ((k b) ⟨fst(d), (λ(C:Prop). (λ(k:Π(y:Class), (((y ∈ V) × (p = DOPair(b, y))) → C)). ((k (G f)) ⟨thm_every_set_in_v((G f), fst(snd(snd(snd(snd(d)))))), snd(snd(snd(snd(snd(d)))))⟩)))⟩))))))))))), (λ(x:Class). (λ(hx:(x ∈ On)). ((((thm_recursion_at_every_ordinal(G, H) x) hx) ∃(y∈V)((DOPair(x, y) ∈ RecOn(G)))) (λ(M:Class). (λ(r:((∃(y∈M)((DOPair(x, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(x, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), x))))))). ((fst(r) ∃(y∈V)((DOPair(x, y) ∈ RecOn(G)))) (λ(y:Class). (λ(hy:((y ∈ M) × (DOPair(x, y) ∈ RecOn(G)))). (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ V) × (DOPair(x, x1) ∈ RecOn(G))) → C)). ((k y) ⟨thm_every_set_in_v(y, (thm_member_is_set(y, M) fst(hy))), snd(hy)⟩)))))))))))⟩⟩ in asT in asT))`
- **Axioms Used:** `pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-463 `thm_class_map_value_pair` (Derived)

- **Identifier:** `thm_class_map_value_pair` (`NBG-463`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(A:Class), Π(B:Class), Π(x:Class), ((F : A → B) → ((x ∈ A) → ((ValOf(F, x) ∈ B) × (DOPair(x, ValOf(F, x)) ∈ F))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(A:Class), Pi(B:Class), Pi(x:Class), ((F : A -> B) -> ((x in A) -> ((ValOf(F, x) in B) * (DOPair(x, ValOf(F, x)) in F))))`
- **Proof Term:** `(λ(F:Class). (λ(A:Class). (λ(B:Class). (λ(x:Class). (λ(m:(F : A → B)). (λ(hx:(x ∈ A)). ((((((thm_class_map_total(F, A) B) m) x) hx) ((ValOf(F, x) ∈ B) × (DOPair(x, ValOf(F, x)) ∈ F))) (λ(y:Class). (λ(hy:((y ∈ B) × (DOPair(x, y) ∈ F))). transport(Class, (λ(w:Class). ((w ∈ B) × (DOPair(x, w) ∈ F))), y, ValOf(F, x), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(F, x)) y) (((thm_value_of_graph_pair(F, x) y) ((thm_class_map_func(F, A) B) m)) snd(hy))), hy))))))))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-464 `thm_transfinite_recursion` (Derived)

- **Identifier:** `thm_transfinite_recursion` (`NBG-464`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), ((∀(a∈On)(∃(M:Class)((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))))) → ((RecOn(G) : On → V) × (∀(a∈On)((ValOf(RecOn(G), a) = (G Restrict(RecOn(G), a)))))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), ((forall(a in On)(exists(M:Class)((set(M) * (Pi(b:Class), Pi(f:Class), ((b in a) -> ((f : b -> M) -> (set(f) -> ((G f) in M))))))))) -> ((RecOn(G) : On -> V) * (forall(a in On)((ValOf(RecOn(G), a) = (G Restrict(RecOn(G), a)))))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(H:∀(a∈On)(∃(M:Class)((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))))). ⟨thm_recursion_is_function_on_ordinals(G, H), (λ(a:Class). (λ(ha:(a ∈ On)). ((((thm_recursion_at_every_ordinal(G, H) a) ha) (ValOf(RecOn(G), a) = (G Restrict(RecOn(G), a)))) (λ(M:Class). (λ(r:((∃(y∈M)((DOPair(a, y) ∈ RecOn(G)))) × (Π(y:Class), ((DOPair(a, y) ∈ RecOn(G)) → (y = (G Restrict(RecOn(G), a))))))). ((snd(r) ValOf(RecOn(G), a)) snd(((((thm_class_map_value_pair(RecOn(G), On) V) a) thm_recursion_is_function_on_ordinals(G, H)) ha))))))))⟩))`
- **Axioms Used:** `pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-465 `thm_equal_values_equal_restrictions` (Derived)

- **Identifier:** `thm_equal_values_equal_restrictions` (`NBG-465`, kind: `Derived`)
- **Statement (Unicode):** `Π(F:Class), Π(H:Class), Π(a:Class), ((F : On → V) → ((H : On → V) → ((a ∈ On) → ((∀(b∈a)((ValOf(F, b) = ValOf(H, b)))) → (Restrict(F, a) ⊆ Restrict(H, a))))))`
- **Statement (ASCII):** `Pi(F:Class), Pi(H:Class), Pi(a:Class), ((F : On -> V) -> ((H : On -> V) -> ((a in On) -> ((forall(b in a)((ValOf(F, b) = ValOf(H, b)))) -> (Restrict(F, a) c= Restrict(H, a))))))`
- **Proof Term:** `(λ(F:Class). (λ(H:Class). (λ(a:Class). (λ(mf:(F : On → V)). (λ(mh:(H : On → V)). (λ(ha:(a ∈ On)). (λ(e:∀(b∈a)((ValOf(F, b) = ValOf(H, b)))). let asT:(Restrict(F, a) ⊆ Restrict(H, a)) = (λ(p:Class). (λ(hp:(p ∈ Restrict(F, a))). (((((thm_restriction_pairs_only(F, a) ((thm_class_map_pairs_only(F, On) V) mf)) p) hp) (p ∈ Restrict(H, a))) (λ(x:Class). (λ(hx:∃(y:Class)((p = DOPair(x, y)))). ((hx (p ∈ Restrict(H, a))) (λ(y:Class). (λ(q:(p = DOPair(x, y))). ((λ(k:((x ∈ a) × (DOPair(x, y) ∈ F))). transport(Class, (λ(w:Class). (w ∈ Restrict(H, a))), DOPair(x, y), p, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) p) DOPair(x, y)) q), ((((thm_pair_in_restriction(H, a) x) y) fst(k)) transport(Class, (λ(w:Class). (DOPair(x, w) ∈ H)), ValOf(H, x), y, ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(H, x)) ValOf(F, x)) y) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(F, x)) ValOf(H, x)) ((e x) fst(k)))) (((thm_value_of_graph_pair(F, x) y) ((thm_class_map_func(F, On) V) mf)) snd(k))), snd(((((thm_class_map_value_pair(H, On) V) x) mh) ((thm_ordinal_member_in_on(a, x) snd(ha)) fst(k)))))))) (((thm_pair_of_restriction(F, a) x) y) transport(Class, (λ(w:Class). (w ∈ Restrict(F, a))), p, DOPair(x, y), q, hp))))))))))) in asT)))))))`
- **Axioms Used:** `axm_extensionality, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-466 `thm_recursion_values_unique` (Derived)

- **Identifier:** `thm_recursion_values_unique` (`NBG-466`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), Π(F:Class), Π(H:Class), (((F : On → V) × (∀(a∈On)((ValOf(F, a) = (G Restrict(F, a)))))) → (((H : On → V) × (∀(a∈On)((ValOf(H, a) = (G Restrict(H, a)))))) → ∀(a∈On)((ValOf(F, a) = ValOf(H, a)))))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), Pi(F:Class), Pi(H:Class), (((F : On -> V) * (forall(a in On)((ValOf(F, a) = (G Restrict(F, a)))))) -> (((H : On -> V) * (forall(a in On)((ValOf(H, a) = (G Restrict(H, a)))))) -> forall(a in On)((ValOf(F, a) = ValOf(H, a)))))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(F:Class). (λ(H:Class). (λ(hf:((F : On → V) × (∀(a∈On)((ValOf(F, a) = (G Restrict(F, a))))))). (λ(hh:((H : On → V) × (∀(a∈On)((ValOf(H, a) = (G Restrict(H, a))))))). thm_transfinite_induction((λ(a:Class). (ValOf(F, a) = ValOf(H, a))), (λ(a:Class). (λ(ha:(a ∈ On)). (λ(ih:∀(b∈a)((ValOf(F, b) = ValOf(H, b)))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(F, a)) (G Restrict(F, a))) ValOf(H, a)) ((snd(hf) a) ha)) transport(Class, (λ(w:Class). ((G w) = ValOf(H, a))), Restrict(H, a), Restrict(F, a), (thm_subset_antisym(Restrict(H, a), Restrict(F, a)) ⟨(((((thm_equal_values_equal_restrictions(H, F) a) fst(hh)) fst(hf)) ha) (λ(b:Class). (λ(hb:(b ∈ a)). ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(F, b)) ValOf(H, b)) ((ih b) hb))))), (((((thm_equal_values_equal_restrictions(F, H) a) fst(hf)) fst(hh)) ha) ih)⟩), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(H, a)) (G Restrict(H, a))) ((snd(hh) a) ha)))))))))))))`
- **Axioms Used:** `axm_regularity, axm_extensionality, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-467 `thm_transfinite_recursion_unique` (Derived)

- **Identifier:** `thm_transfinite_recursion_unique` (`NBG-467`, kind: `Derived`)
- **Statement (Unicode):** `Π(G:(Class → Class)), Π(F:Class), Π(H:Class), (((F : On → V) × (∀(a∈On)((ValOf(F, a) = (G Restrict(F, a)))))) → (((H : On → V) × (∀(a∈On)((ValOf(H, a) = (G Restrict(H, a)))))) → (F = H)))`
- **Statement (ASCII):** `Pi(G:(Class -> Class)), Pi(F:Class), Pi(H:Class), (((F : On -> V) * (forall(a in On)((ValOf(F, a) = (G Restrict(F, a)))))) -> (((H : On -> V) * (forall(a in On)((ValOf(H, a) = (G Restrict(H, a)))))) -> (F = H)))`
- **Proof Term:** `(λ(G:(Class → Class)). (λ(F:Class). (λ(H:Class). (λ(hf:((F : On → V) × (∀(a∈On)((ValOf(F, a) = (G Restrict(F, a))))))). (λ(hh:((H : On → V) × (∀(a∈On)((ValOf(H, a) = (G Restrict(H, a))))))). (((thm_pair_classes_equal(F, H) ((thm_class_map_pairs_only(F, On) V) fst(hf))) ((thm_class_map_pairs_only(H, On) V) fst(hh))) (λ(x:Class). (λ(y:Class). ⟨(λ(h:(DOPair(x, y) ∈ F)). ((λ(hx:(x ∈ On)). transport(Class, (λ(w:Class). (DOPair(x, w) ∈ H)), ValOf(H, x), y, ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(H, x)) ValOf(F, x)) y) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(F, x)) ValOf(H, x)) (((((thm_recursion_values_unique(G, F) H) hf) hh) x) hx))) (((thm_value_of_graph_pair(F, x) y) ((thm_class_map_func(F, On) V) fst(hf))) h)), snd(((((thm_class_map_value_pair(H, On) V) x) fst(hh)) hx)))) fst((((((thm_class_map_pair(F, On) V) x) y) fst(hf)) h)))), (λ(h:(DOPair(x, y) ∈ H)). ((λ(hx:(x ∈ On)). transport(Class, (λ(w:Class). (DOPair(x, w) ∈ F)), ValOf(F, x), y, ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) ValOf(F, x)) ValOf(H, x)) y) (((((thm_recursion_values_unique(G, F) H) hf) hh) x) hx)) (((thm_value_of_graph_pair(H, x) y) ((thm_class_map_func(H, On) V) fst(hh))) h)), snd(((((thm_class_map_value_pair(F, On) V) x) fst(hf)) hx)))) fst((((((thm_class_map_pair(H, On) V) x) y) fst(hh)) h))))⟩))))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_empty_set, pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-468 `thm_universe_bounds_step` (Derived)

- **Identifier:** `thm_universe_bounds_step` (`NBG-468`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(G:(Class → Class)), Π(p:Class), Π(a:Class), Π(U:Class), ((Π(U:Class), Π(b:Class), Π(f:Class), (universe(U) → ((p ∈ U) → ((b ∈ U) → ((f : b → (U ∩ C)) → ((f ∈ U) → ((G f) ∈ (U ∩ C)))))))) → (universe(U) → ((p ∈ U) → ((a ⊆ U) → (set((U ∩ C)) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → (U ∩ C)) → (set(f) → ((G f) ∈ (U ∩ C)))))))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(G:(Class -> Class)), Pi(p:Class), Pi(a:Class), Pi(U:Class), ((Pi(U:Class), Pi(b:Class), Pi(f:Class), (universe(U) -> ((p in U) -> ((b in U) -> ((f : b -> (U n* C)) -> ((f in U) -> ((G f) in (U n* C)))))))) -> (universe(U) -> ((p in U) -> ((a c= U) -> (set((U n* C)) * (Pi(b:Class), Pi(f:Class), ((b in a) -> ((f : b -> (U n* C)) -> (set(f) -> ((G f) in (U n* C)))))))))))`
- **Proof Term:** `(λ(C:Class). (λ(G:(Class → Class)). (λ(p:Class). (λ(a:Class). (λ(U:Class). (λ(H:Π(U:Class), Π(b:Class), Π(f:Class), (universe(U) → ((p ∈ U) → ((b ∈ U) → ((f : b → (U ∩ C)) → ((f ∈ U) → ((G f) ∈ (U ∩ C)))))))). (λ(uu:universe(U)). (λ(hp:(p ∈ U)). (λ(ha:(a ⊆ U)). ⟨(thm_inter_set_left(U, C) thm_universe_set(U, uu)), (λ(b:Class). (λ(f:Class). (λ(hb:(b ∈ a)). (λ(m:(f : b → (U ∩ C))). (λ(sf:set(f)). ((((((((H U) b) f) uu) hp) (((thm_subset_member(a, U) ha) b) hb)) m) ((((thm_universe_map_is_member(U, b) f) thm_universe_preuniverse(U, uu)) (((thm_subset_member(a, U) ha) b) hb)) ((((thm_class_map_weaken(f, b) (U ∩ C)) U) m) thm_inter_subset_left(U, C)))))))))⟩)))))))))`
- **Axioms Used:** `axm_heredity, pst_dneg_elim, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-469 `thm_universe_step_bounded` (Derived)

- **Identifier:** `thm_universe_step_bounded` (`NBG-469`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(G:(Class → Class)), Π(p:Class), (set(p) → ((Π(U:Class), Π(b:Class), Π(f:Class), (universe(U) → ((p ∈ U) → ((b ∈ U) → ((f : b → (U ∩ C)) → ((f ∈ U) → ((G f) ∈ (U ∩ C)))))))) → ∀(a∈On)(∃(M:Class)((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M))))))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(G:(Class -> Class)), Pi(p:Class), (set(p) -> ((Pi(U:Class), Pi(b:Class), Pi(f:Class), (universe(U) -> ((p in U) -> ((b in U) -> ((f : b -> (U n* C)) -> ((f in U) -> ((G f) in (U n* C)))))))) -> forall(a in On)(exists(M:Class)((set(M) * (Pi(b:Class), Pi(f:Class), ((b in a) -> ((f : b -> M) -> (set(f) -> ((G f) in M))))))))))`
- **Proof Term:** `(λ(C:Class). (λ(G:(Class → Class)). (λ(p:Class). (λ(sp:set(p)). (λ(H:Π(U:Class), Π(b:Class), Π(f:Class), (universe(U) → ((p ∈ U) → ((b ∈ U) → ((f : b → (U ∩ C)) → ((f ∈ U) → ((G f) ∈ (U ∩ C)))))))). (λ(a:Class). (λ(ha:(a ∈ On)). ((((thm_sets_in_common_universe(a, p) fst(ha)) sp) ∃(M:Class)((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M)))))))) (λ(U:Class). (λ(hU:(universe(U) × ((a ∈ U) × (p ∈ U)))). (λ(C1:Prop). (λ(k:Π(M:Class), ((set(M) × (Π(b:Class), Π(f:Class), ((b ∈ a) → ((f : b → M) → (set(f) → ((G f) ∈ M)))))) → C1)). ((k (U ∩ C)) (((((((thm_universe_bounds_step(C, G) p) a) U) H) fst(hU)) snd(snd(hU))) ((thm_trans_member_subset(U, a) thm_preuniverse_trans(U, thm_universe_preuniverse(U, fst(hU)))) fst(snd(hU)))))))))))))))))`
- **Axioms Used:** `axm_tarski_universes, axm_pair_set, axm_heredity, pst_dneg_elim, pst_dunaev_pr1, pst_dunaev_pr2, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-470 `thm_recursion_value_in_universe` (Derived)

- **Identifier:** `thm_recursion_value_in_universe` (`NBG-470`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(G:(Class → Class)), Π(p:Class), Π(a:Class), Π(U:Class), (set(p) → ((Π(U:Class), Π(b:Class), Π(f:Class), (universe(U) → ((p ∈ U) → ((b ∈ U) → ((f : b → (U ∩ C)) → ((f ∈ U) → ((G f) ∈ (U ∩ C)))))))) → (universe(U) → ((p ∈ U) → ((a ∈ On) → ((a ∈ U) → (ValOf(RecOn(G), a) ∈ (U ∩ C))))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(G:(Class -> Class)), Pi(p:Class), Pi(a:Class), Pi(U:Class), (set(p) -> ((Pi(U:Class), Pi(b:Class), Pi(f:Class), (universe(U) -> ((p in U) -> ((b in U) -> ((f : b -> (U n* C)) -> ((f in U) -> ((G f) in (U n* C)))))))) -> (universe(U) -> ((p in U) -> ((a in On) -> ((a in U) -> (ValOf(RecOn(G), a) in (U n* C))))))))`
- **Proof Term:** `(λ(C:Class). (λ(G:(Class → Class)). (λ(p:Class). (λ(a:Class). (λ(U:Class). (λ(sp:set(p)). (λ(H:Π(U:Class), Π(b:Class), Π(f:Class), (universe(U) → ((p ∈ U) → ((b ∈ U) → ((f : b → (U ∩ C)) → ((f ∈ U) → ((G f) ∈ (U ∩ C)))))))). (λ(uu:universe(U)). (λ(hp:(p ∈ U)). (λ(oa:(a ∈ On)). (λ(ha:(a ∈ U)). ((fst(((((((thm_recursion_below(G, SuccOrd(a)) (U ∩ C)) fst(snd(thm_successor_is_ordinal(a, oa)))) (((((((thm_universe_bounds_step(C, G) p) SuccOrd(a)) U) H) uu) hp) ((thm_trans_member_subset(U, SuccOrd(a)) thm_preuniverse_trans(U, thm_universe_preuniverse(U, uu))) ((thm_universe_successor_closed(U, a) thm_universe_preuniverse(U, uu)) ha)))) a) oa) thm_member_of_successor(a, fst(oa)))) (ValOf(RecOn(G), a) ∈ (U ∩ C))) (λ(y:Class). (λ(hy:((y ∈ (U ∩ C)) × (DOPair(a, y) ∈ RecOn(G)))). transport(Class, (λ(w:Class). (w ∈ (U ∩ C))), y, ValOf(RecOn(G), a), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(RecOn(G), a)) y) (((thm_value_of_graph_pair(RecOn(G), a) y) ((thm_class_map_func(RecOn(G), On) V) thm_recursion_is_function_on_ordinals(G, (((thm_universe_step_bounded(C, G) p) sp) H)))) snd(hy))), fst(hy))))))))))))))))`
- **Axioms Used:** `axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-471 `thm_pair_gives_single_valued` (Derived)

- **Identifier:** `thm_pair_gives_single_valued` (`NBG-471`, kind: `Derived`)
- **Statement (Unicode):** `Π(S:(Class → Class)), Π(q:Class), AtMostOne((λ(z:Class). ∃(c:Class)(∃(y:Class)(((q = DOPair(c, y)) × (z = (S y)))))))`
- **Statement (ASCII):** `Pi(S:(Class -> Class)), Pi(q:Class), AtMostOne((fun (z:Class). exists(c:Class)(exists(y:Class)(((q = DOPair(c, y)) * (z = (S y)))))))`
- **Proof Term:** `(λ(S:(Class → Class)). (λ(q:Class). let asT:AtMostOne((λ(z:Class). ∃(c:Class)(∃(y:Class)(((q = DOPair(c, y)) × (z = (S y))))))) = (λ(z:Class). (λ(u:Class). (λ(hz:∃(c:Class)(∃(y:Class)(((q = DOPair(c, y)) × (z = (S y)))))). (λ(hu:∃(c:Class)(∃(y:Class)(((q = DOPair(c, y)) × (u = (S y)))))). ((hz (z = u)) (λ(c:Class). (λ(hc:∃(y:Class)(((q = DOPair(c, y)) × (z = (S y))))). ((hc (z = u)) (λ(y:Class). (λ(hy:((q = DOPair(c, y)) × (z = (S y)))). ((hu (z = u)) (λ(d:Class). (λ(hd:∃(y:Class)(((q = DOPair(d, y)) × (u = (S y))))). ((hd (z = u)) (λ(v:Class). (λ(hv:((q = DOPair(d, v)) × (u = (S v)))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) z) (S y)) u) snd(hy)) transport(Class, (λ(w:Class). ((S w) = u)), v, y, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) y) v) snd((((thm_dunaev_pair_injectivity(c, y) d) v) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) DOPair(c, y)) q) DOPair(d, v)) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) q) DOPair(c, y)) fst(hy))) fst(hv))))), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) u) (S v)) snd(hv)))))))))))))))))))) in asT))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-472 `thm_applied_values_subset` (Derived)

- **Identifier:** `thm_applied_values_subset` (`NBG-472`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(U:Class), Π(b:Class), Π(f:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → (universe(U) → ((p ∈ U) → ((f : b → (U ∩ C)) → (Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))) ⊆ (U ∩ C))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(U:Class), Pi(b:Class), Pi(f:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> (universe(U) -> ((p in U) -> ((f : b -> (U n* C)) -> (Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y))))))) c= (U n* C))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(U:Class). (λ(b:Class). (λ(f:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(uu:universe(U)). (λ(hp:(p ∈ U)). (λ(m:(f : b → (U ∩ C))). let asT:(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))) ⊆ (U ∩ C)) = (λ(z:Class). (λ(hz:(z ∈ Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))). ((snd(hz) (z ∈ (U ∩ C))) (λ(c:Class). (λ(hc:∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))). ((hc (z ∈ (U ∩ C))) (λ(y:Class). (λ(hy:((DOPair(c, y) ∈ f) × (z = (S y)))). transport(Class, (λ(k:Class). (k ∈ (U ∩ C))), (S y), z, ((((λ(x:Class). (λ(y1:Class). (λ(h:(x = y1)). transport(Class, (λ(w:Class). (w = x)), x, y1, h, refl(x))))) z) (S y)) snd(hy)), (((((snd(snd(snd(H))) U) y) uu) hp) snd((((((thm_class_map_pair(f, b) (U ∩ C)) c) y) m) fst(hy))))))))))))) in asT)))))))))))`
- **Axioms Used:** `pst_dunaev_pr1, pst_dunaev_pr2`
- **Definitions Used:** `(none)`

### NBG-473 `thm_applied_values_in_universe` (Derived)

- **Identifier:** `thm_applied_values_in_universe` (`NBG-473`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(U:Class), Π(b:Class), Π(f:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → (universe(U) → ((p ∈ U) → ((f : b → (U ∩ C)) → ((f ∈ U) → (Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))) ∈ U))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(U:Class), Pi(b:Class), Pi(f:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> (universe(U) -> ((p in U) -> ((f : b -> (U n* C)) -> ((f in U) -> (Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y))))))) in U))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(U:Class). (λ(b:Class). (λ(f:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(uu:universe(U)). (λ(hp:(p ∈ U)). (λ(m:(f : b → (U ∩ C))). (λ(hf:(f ∈ U)). (((((((thm_universe_covered_subclass_is_member(U, Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y)))))))) f) (λ(q:Class). (λ(z:Class). ∃(c:Class)(∃(y:Class)(((q = DOPair(c, y)) × (z = (S y)))))))) thm_universe_preuniverse(U, uu)) let asT:(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))) ⊆ U) = (λ(z:Class). (λ(hz:(z ∈ Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))). fst(let asT:((z ∈ U) × (z ∈ C)) = (((thm_subset_member(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))), (U ∩ C)) (((((((((thm_applied_values_subset(C, A) S) p) U) b) f) H) uu) hp) m)) z) hz) in asT))) in asT) hf) (λ(z:Class). (λ(hz:(z ∈ Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))). ((snd(hz) ∃(q∈f)(∃(c:Class)(∃(y:Class)(((q = DOPair(c, y)) × (z = (S y))))))) (λ(c:Class). (λ(hc:∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))). ((hc ∃(q∈f)(∃(c:Class)(∃(y:Class)(((q = DOPair(c, y)) × (z = (S y))))))) (λ(y:Class). (λ(hy:((DOPair(c, y) ∈ f) × (z = (S y)))). (λ(C:Prop). (λ(k:Π(q:Class), (((q ∈ f) × (∃(c:Class)(∃(y:Class)(((q = DOPair(c, y)) × (z = (S y))))))) → C)). ((k DOPair(c, y)) ⟨fst(hy), (λ(C:Prop). (λ(k:Π(d:Class), ((∃(y1:Class)(((DOPair(c, y) = DOPair(d, y1)) × (z = (S y1))))) → C)). ((k c) (λ(C:Prop). (λ(k:Π(v:Class), (((DOPair(c, y) = DOPair(c, v)) × (z = (S v))) → C)). ((k y) ⟨refl(DOPair(c, y)), snd(hy)⟩))))))⟩)))))))))))) thm_pair_gives_single_valued(S))))))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-474 `thm_iteration_universe_step` (Derived)

- **Identifier:** `thm_iteration_universe_step` (`NBG-474`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → Π(U:Class), Π(b:Class), Π(f:Class), (universe(U) → ((p ∈ U) → ((b ∈ U) → ((f : b → (U ∩ C)) → ((f ∈ U) → ((A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))) ∈ (U ∩ C))))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> Pi(U:Class), Pi(b:Class), Pi(f:Class), (universe(U) -> ((p in U) -> ((b in U) -> ((f : b -> (U n* C)) -> ((f in U) -> ((A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y))))))))) in (U n* C))))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(U:Class). (λ(b:Class). (λ(f:Class). (λ(uu:universe(U)). (λ(hp:(p ∈ U)). (λ(hb:(b ∈ U)). (λ(m:(f : b → (U ∩ C))). (λ(hf:(f ∈ U)). ((λ(k:(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))) ∈ U)). let asT:((A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))) ∈ (U ∩ C)) = let asT:(((A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))) ∈ U) × ((A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))) ∈ C)) = ⟨((((thm_universe_binary_union_closed(U, A) ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))) thm_universe_preuniverse(U, uu)) fst((((fst(snd(snd(H))) U) uu) hp))) ((thm_universe_union_closed(U, Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y)))))))) thm_universe_preuniverse(U, uu)) k)), (((((fst(snd(H)) A) Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y)))))))) snd((((fst(snd(snd(H))) U) uu) hp))) (thm_member_is_set(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))), U) k)) let asT:(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))) ⊆ C) = (λ(z:Class). (λ(hz:(z ∈ Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))). snd(let asT:((z ∈ U) × (z ∈ C)) = (((thm_subset_member(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))), (U ∩ C)) (((((((((thm_applied_values_subset(C, A) S) p) U) b) f) H) uu) hp) m)) z) hz) in asT))) in asT)⟩ in asT in asT) ((((((((((thm_applied_values_in_universe(C, A) S) p) U) b) f) H) uu) hp) m) hf)))))))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_heredity, pst_dunaev_pr1, pst_dunaev_pr2, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-475 `thm_iteration_is_function_on_ordinals` (Derived)

- **Identifier:** `thm_iteration_is_function_on_ordinals` (`NBG-475`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))) : On → V) × (∀(a∈On)((ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), a) = (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), a)) × (z = (S y))))))))))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((RecOn((fun (f:Class). (A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y))))))))))) : On -> V) * (forall(a in On)((ValOf(RecOn((fun (f:Class). (A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y))))))))))), a) = (A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in Restrict(RecOn((fun (f:Class). (A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y))))))))))), a)) * (z = (S y))))))))))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). thm_transfinite_recursion((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y)))))))))), (((thm_universe_step_bounded(C, (λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))) p) fst(H)) (((thm_iteration_universe_step(C, A) S) p) H))))))))`
- **Axioms Used:** `pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, axm_extensionality, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-476 `thm_iteration_is_recursion_value` (Derived)

- **Identifier:** `thm_iteration_is_recursion_value` (`NBG-476`, kind: `Derived`)
- **Statement (Unicode):** `Π(A:Class), Π(S:(Class → Class)), Π(b:Class), ((OrdIter(A, S) b) = ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b))`
- **Statement (ASCII):** `Pi(A:Class), Pi(S:(Class -> Class)), Pi(b:Class), ((OrdIter(A, S) b) = ValOf(RecOn((fun (f:Class). (A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y))))))))))), b))`
- **Proof Term:** `(λ(A:Class). (λ(S:(Class → Class)). (λ(b:Class). (axm_extensionality((OrdIter(A, S) b), ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) (λ(x:Class). ⟨(λ(h:(x ∈ (OrdIter(A, S) b))). snd(let asT:(set(x) × (x ∈ ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b))) = h in asT)), (λ(h:(x ∈ ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b))). let asT:(x ∈ (OrdIter(A, S) b)) = let asT:(set(x) × (x ∈ ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b))) = ⟨(thm_member_is_set(x, ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) h), h⟩ in asT in asT)⟩)))))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-477 `thm_iteration_in_universe` (Derived)

- **Identifier:** `thm_iteration_in_universe` (`NBG-477`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(b:Class), Π(U:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → (universe(U) → ((p ∈ U) → ((b ∈ On) → ((b ∈ U) → ((OrdIter(A, S) b) ∈ (U ∩ C)))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(b:Class), Pi(U:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> (universe(U) -> ((p in U) -> ((b in On) -> ((b in U) -> ((OrdIter(A, S) b) in (U n* C)))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(b:Class). (λ(U:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(uu:universe(U)). (λ(hp:(p ∈ U)). (λ(ob:(b ∈ On)). (λ(hb:(b ∈ U)). transport(Class, (λ(k:Class). (k ∈ (U ∩ C))), ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b), (OrdIter(A, S) b), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) (OrdIter(A, S) b)) ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) (thm_iteration_is_recursion_value(A, S) b)), (((((((((thm_recursion_value_in_universe(C, (λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))) p) b) U) fst(H)) (((thm_iteration_universe_step(C, A) S) p) H)) uu) hp) ob) hb)))))))))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-478 `thm_iteration_in_class` (Derived)

- **Identifier:** `thm_iteration_in_class` (`NBG-478`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(b:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((b ∈ On) → ((OrdIter(A, S) b) ∈ C)))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(b:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((b in On) -> ((OrdIter(A, S) b) in C)))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(b:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(ob:(b ∈ On)). ((((thm_sets_in_common_universe(p, b) fst(H)) fst(ob)) ((OrdIter(A, S) b) ∈ C)) (λ(U:Class). (λ(hU:(universe(U) × ((p ∈ U) × (b ∈ U)))). snd(let asT:(((OrdIter(A, S) b) ∈ U) × ((OrdIter(A, S) b) ∈ C)) = (((((((((thm_iteration_in_universe(C, A) S) p) b) U) H) fst(hU)) fst(snd(hU))) ob) snd(snd(hU))) in asT)))))))))))`
- **Axioms Used:** `axm_tarski_universes, axm_pair_set, axm_extensionality, axm_regularity, axm_heredity, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, pst_dneg_elim, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-479 `thm_operation_value_set` (Derived)

- **Identifier:** `thm_operation_value_set` (`NBG-479`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(x:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((x ∈ C) → set((S x))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(x:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((x in C) -> set((S x))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(x:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(hx:(x ∈ C)). ((((thm_sets_in_common_universe(p, x) fst(H)) (thm_member_is_set(x, C) hx)) set((S x))) (λ(U:Class). (λ(hU:(universe(U) × ((p ∈ U) × (x ∈ U)))). (thm_member_is_set((S x), (U ∩ C)) (((((snd(snd(snd(H))) U) x) fst(hU)) fst(snd(hU))) ⟨snd(snd(hU)), hx⟩))))))))))))`
- **Axioms Used:** `axm_tarski_universes, axm_pair_set`
- **Definitions Used:** `(none)`

### NBG-480 `thm_iteration_graph_pair` (Derived)

- **Identifier:** `thm_iteration_graph_pair` (`NBG-480`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(c:Class), Π(y:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((DOPair(c, y) ∈ RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y)))))))))))) → (y = (OrdIter(A, S) c))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(c:Class), Pi(y:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((DOPair(c, y) in RecOn((fun (f:Class). (A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y)))))))))))) -> (y = (OrdIter(A, S) c))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(c:Class). (λ(y:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(h:(DOPair(c, y) ∈ RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))))). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) y) ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), c)) (OrdIter(A, S) c)) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), c)) y) (((thm_value_of_graph_pair(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), c) y) ((thm_class_map_func(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), On) V) fst((((thm_iteration_is_function_on_ordinals(C, A) S) p) H)))) h))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) (OrdIter(A, S) c)) ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), c)) (thm_iteration_is_recursion_value(A, S) c)))))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-481 `thm_iteration_pair_in_graph` (Derived)

- **Identifier:** `thm_iteration_pair_in_graph` (`NBG-481`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(c:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((c ∈ On) → (DOPair(c, (OrdIter(A, S) c)) ∈ RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(c:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((c in On) -> (DOPair(c, (OrdIter(A, S) c)) in RecOn((fun (f:Class). (A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y))))))))))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(c:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(oc:(c ∈ On)). transport(Class, (λ(w:Class). (DOPair(c, w) ∈ RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))))), ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), c), (OrdIter(A, S) c), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) (OrdIter(A, S) c)) ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), c)) (thm_iteration_is_recursion_value(A, S) c)), snd(((((thm_class_map_value_pair(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), On) V) c) fst((((thm_iteration_is_function_on_ordinals(C, A) S) p) H))) oc))))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-482 `thm_iteration_equation` (Derived)

- **Identifier:** `thm_iteration_equation` (`NBG-482`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(b:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((b ∈ On) → ((OrdIter(A, S) b) = (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))))))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(b:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((b in On) -> ((OrdIter(A, S) b) = (A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in Restrict(RecOn((fun (f:Class). (A u+ Union(Kappa((fun (z:Class). exists(c:Class)(exists(y:Class)(((DOPair(c, y) in f) * (z = (S y))))))))))), b)) * (z = (S y))))))))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(b:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(ob:(b ∈ On)). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) (OrdIter(A, S) b)) ValOf(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y)))))))))) (thm_iteration_is_recursion_value(A, S) b)) ((snd((((thm_iteration_is_function_on_ordinals(C, A) S) p) H)) b) ob)))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-483 `thm_iteration_member` (Derived)

- **Identifier:** `thm_iteration_member` (`NBG-483`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(b:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((b ∈ On) → Π(x:Class), ((x ∈ (OrdIter(A, S) b)) ↔ ((x ∈ A) ∨ (∃(c∈b)((x ∈ (S (OrdIter(A, S) c)))))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(b:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((b in On) -> Pi(x:Class), ((x in (OrdIter(A, S) b)) <-> ((x in A) \/ (exists(c in b)((x in (S (OrdIter(A, S) c)))))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(b:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(ob:(b ∈ On)). (λ(x:Class). ⟨(λ(h:(x ∈ (OrdIter(A, S) b))). (((let asT:Π(C1:Prop), (((x ∈ A) → C1) → (((x ∈ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))))))) → C1) → C1)) = let asT:((x ∈ A) ∨ (x ∈ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y)))))))))) = transport(Class, (λ(w:Class). (x ∈ w)), (OrdIter(A, S) b), (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))))))), (((((thm_iteration_equation(C, A) S) p) b) H) ob), h) in asT in asT ((x ∈ A) ∨ (∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))))) (λ(hA:(x ∈ A)). (λ(C:Prop). (λ(l:((x ∈ A) → C)). (λ(r:((∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))) → C)). (l hA)))))) (λ(hU:(x ∈ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y)))))))))). ((let asT:∃(z∈Kappa((λ(z1:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z1 = (S y))))))))((x ∈ z)) = hU in asT ((x ∈ A) ∨ (∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))))) (λ(z:Class). (λ(hz:((z ∈ Kappa((λ(z1:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z1 = (S y)))))))) × (x ∈ z))). ((snd(fst(hz)) ((x ∈ A) ∨ (∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))))) (λ(c:Class). (λ(hc:∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))). ((hc ((x ∈ A) ∨ (∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))))) (λ(y:Class). (λ(hy:((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y)))). ((λ(k:((c ∈ b) × (DOPair(c, y) ∈ RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y)))))))))))))). (λ(C1:Prop). (λ(l:((x ∈ A) → C1)). (λ(r:((∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))) → C1)). (r (λ(C1:Prop). (λ(k1:Π(x1:Class), (((x1 ∈ b) × (x ∈ (S (OrdIter(A, S) x1)))) → C1)). ((k1 c) ⟨fst(k), transport(Class, (λ(w:Class). (x ∈ (S w))), y, (OrdIter(A, S) c), ((((((thm_iteration_graph_pair(C, A) S) p) c) y) H) snd(k)), transport(Class, (λ(w:Class). (x ∈ w)), z, (S y), snd(hy), snd(hz)))⟩)))))))) (((thm_pair_of_restriction(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b) c) y) fst(hy))))))))))))))), (λ(h:((x ∈ A) ∨ (∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))))). transport(Class, (λ(w:Class). (x ∈ w)), (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))))))), (OrdIter(A, S) b), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) (OrdIter(A, S) b)) (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y)))))))))) (((((thm_iteration_equation(C, A) S) p) b) H) ob)), let asT:(x ∈ (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y)))))))))) = let asT:((x ∈ A) ∨ (x ∈ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y)))))))))) = (((let asT:Π(C1:Prop), (((x ∈ A) → C1) → (((∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))) → C1) → C1)) = h in asT ((x ∈ A) ∨ (x ∈ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))))))))) (λ(hA:(x ∈ A)). (λ(C:Prop). (λ(l:((x ∈ A) → C)). (λ(r:((x ∈ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))))))) → C)). (l hA)))))) (λ(hE:∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))). ((hE ((x ∈ A) ∨ (x ∈ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))))))))) (λ(c:Class). (λ(hc:((c ∈ b) × (x ∈ (S (OrdIter(A, S) c))))). ((λ(oc:(c ∈ On)). (λ(C1:Prop). (λ(l:((x ∈ A) → C1)). (λ(r:((x ∈ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))))))) → C1)). (r let asT:(x ∈ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y))))))))) = (λ(C1:Prop). (λ(k:Π(z:Class), (((z ∈ Kappa((λ(z1:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z1 = (S y)))))))) × (x ∈ z)) → C1)). ((k (S (OrdIter(A, S) c))) ⟨let asT:((S (OrdIter(A, S) c)) ∈ Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × (z = (S y)))))))) = let asT:(set((S (OrdIter(A, S) c))) × (∃(d:Class)(∃(y:Class)(((DOPair(d, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × ((S (OrdIter(A, S) c)) = (S y))))))) = ⟨(((((thm_operation_value_set(C, A) S) p) (OrdIter(A, S) c)) H) (((((thm_iteration_in_class(C, A) S) p) c) H) oc)), (λ(C1:Prop). (λ(k:Π(d:Class), ((∃(y:Class)(((DOPair(d, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × ((S (OrdIter(A, S) c)) = (S y))))) → C1)). ((k c) (λ(C1:Prop). (λ(k:Π(y:Class), (((DOPair(c, y) ∈ Restrict(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b)) × ((S (OrdIter(A, S) c)) = (S y))) → C1)). ((k (OrdIter(A, S) c)) ⟨((((thm_pair_in_restriction(RecOn((λ(f:Class). (A ∪ ⋃(Kappa((λ(z:Class). ∃(c:Class)(∃(y:Class)(((DOPair(c, y) ∈ f) × (z = (S y))))))))))), b) c) (OrdIter(A, S) c)) fst(hc)) (((((thm_iteration_pair_in_graph(C, A) S) p) c) H) oc)), refl((S (OrdIter(A, S) c)))⟩))))))⟩ in asT in asT, snd(hc)⟩))) in asT))))) ((thm_ordinal_member_in_on(b, c) snd(ob)) fst(hc)))))))) in asT in asT))⟩))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-484 `thm_iteration_start_subset` (Derived)

- **Identifier:** `thm_iteration_start_subset` (`NBG-484`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(b:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((b ∈ On) → (A ⊆ (OrdIter(A, S) b))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(b:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((b in On) -> (A c= (OrdIter(A, S) b))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(b:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(ob:(b ∈ On)). let asT:(A ⊆ (OrdIter(A, S) b)) = (λ(x:Class). (λ(hx:(x ∈ A)). (snd(((((((thm_iteration_member(C, A) S) p) b) H) ob) x)) (λ(C:Prop). (λ(l:((x ∈ A) → C)). (λ(r:((∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))) → C)). (l hx))))))) in asT)))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-485 `thm_iteration_below_subset` (Derived)

- **Identifier:** `thm_iteration_below_subset` (`NBG-485`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(b:Class), Π(c:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((b ∈ On) → ((c ∈ b) → ((S (OrdIter(A, S) c)) ⊆ (OrdIter(A, S) b)))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(b:Class), Pi(c:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((b in On) -> ((c in b) -> ((S (OrdIter(A, S) c)) c= (OrdIter(A, S) b)))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(b:Class). (λ(c:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(ob:(b ∈ On)). (λ(hc:(c ∈ b)). let asT:((S (OrdIter(A, S) c)) ⊆ (OrdIter(A, S) b)) = (λ(x:Class). (λ(hx:(x ∈ (S (OrdIter(A, S) c)))). (snd(((((((thm_iteration_member(C, A) S) p) b) H) ob) x)) (λ(C:Prop). (λ(l:((x ∈ A) → C)). (λ(r:((∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))) → C)). (r (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ b) × (x ∈ (S (OrdIter(A, S) x1)))) → C)). ((k c) ⟨hc, hx⟩)))))))))) in asT)))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-486 `thm_iteration_zero` (Derived)

- **Identifier:** `thm_iteration_zero` (`NBG-486`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((OrdIter(A, S) ∅) = A))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((OrdIter(A, S) EmptySet) = A))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (axm_extensionality((OrdIter(A, S) ∅), A) (λ(x:Class). ⟨(λ(h:(x ∈ (OrdIter(A, S) ∅))). (((let asT:Π(C1:Prop), (((x ∈ A) → C1) → (((∃(c∈∅)((x ∈ (S (OrdIter(A, S) c))))) → C1) → C1)) = (fst(((((((thm_iteration_member(C, A) S) p) ∅) H) fst(thm_on_ind)) x)) h) in asT (x ∈ A)) (λ(hA:(x ∈ A)). hA)) (λ(hE:∃(c∈∅)((x ∈ (S (OrdIter(A, S) c))))). ((hE (x ∈ A)) (λ(c:Class). (λ(hc:((c ∈ ∅) × (x ∈ (S (OrdIter(A, S) c))))). false_elim((x ∈ A), pst_empty_no_elements(c, fst(hc))))))))), (λ(h:(x ∈ A)). (((thm_subset_member(A, (OrdIter(A, S) ∅)) (((((thm_iteration_start_subset(C, A) S) p) ∅) H) fst(thm_on_ind))) x) h))⟩)))))))`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-487 `thm_iteration_monotone` (Derived)

- **Identifier:** `thm_iteration_monotone` (`NBG-487`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(b:Class), Π(c:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((b ∈ On) → ((c ∈ On) → ((c ⊆ b) → ((OrdIter(A, S) c) ⊆ (OrdIter(A, S) b))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(b:Class), Pi(c:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((b in On) -> ((c in On) -> ((c c= b) -> ((OrdIter(A, S) c) c= (OrdIter(A, S) b))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(b:Class). (λ(c:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(ob:(b ∈ On)). (λ(oc:(c ∈ On)). (λ(s:(c ⊆ b)). let asT:((OrdIter(A, S) c) ⊆ (OrdIter(A, S) b)) = (λ(x:Class). (λ(hx:(x ∈ (OrdIter(A, S) c))). (((let asT:Π(C1:Prop), (((x ∈ A) → C1) → (((∃(d∈c)((x ∈ (S (OrdIter(A, S) d))))) → C1) → C1)) = (fst(((((((thm_iteration_member(C, A) S) p) c) H) oc) x)) hx) in asT (x ∈ (OrdIter(A, S) b))) (λ(hA:(x ∈ A)). (((thm_subset_member(A, (OrdIter(A, S) b)) (((((thm_iteration_start_subset(C, A) S) p) b) H) ob)) x) hA))) (λ(hE:∃(d∈c)((x ∈ (S (OrdIter(A, S) d))))). ((hE (x ∈ (OrdIter(A, S) b))) (λ(d:Class). (λ(hd:((d ∈ c) × (x ∈ (S (OrdIter(A, S) d))))). (((thm_subset_member((S (OrdIter(A, S) d)), (OrdIter(A, S) b)) (((((((thm_iteration_below_subset(C, A) S) p) b) d) H) ob) (((thm_subset_member(c, b) s) d) fst(hd)))) x) snd(hd))))))))) in asT))))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-488 `thm_iteration_successor` (Derived)

- **Identifier:** `thm_iteration_successor` (`NBG-488`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(b:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((b ∈ On) → (((OrdIter(A, S) b) ⊆ (S (OrdIter(A, S) b))) → ((OrdIter(A, S) SuccOrd(b)) = (S (OrdIter(A, S) b))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(b:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((b in On) -> (((OrdIter(A, S) b) c= (S (OrdIter(A, S) b))) -> ((OrdIter(A, S) SuccOrd(b)) = (S (OrdIter(A, S) b))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(b:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(ob:(b ∈ On)). (λ(inc:((OrdIter(A, S) b) ⊆ (S (OrdIter(A, S) b)))). (axm_extensionality((OrdIter(A, S) SuccOrd(b)), (S (OrdIter(A, S) b))) (λ(x:Class). ⟨(λ(h:(x ∈ (OrdIter(A, S) SuccOrd(b)))). (((let asT:Π(C1:Prop), (((x ∈ A) → C1) → (((∃(c∈SuccOrd(b))((x ∈ (S (OrdIter(A, S) c))))) → C1) → C1)) = (fst(((((((thm_iteration_member(C, A) S) p) SuccOrd(b)) H) thm_successor_is_ordinal(b, ob)) x)) h) in asT (x ∈ (S (OrdIter(A, S) b)))) (λ(hA:(x ∈ A)). (((thm_subset_member((OrdIter(A, S) b), (S (OrdIter(A, S) b))) inc) x) (((thm_subset_member(A, (OrdIter(A, S) b)) (((((thm_iteration_start_subset(C, A) S) p) b) H) ob)) x) hA)))) (λ(hE:∃(c∈SuccOrd(b))((x ∈ (S (OrdIter(A, S) c))))). ((hE (x ∈ (S (OrdIter(A, S) b)))) (λ(c:Class). (λ(hc:((c ∈ SuccOrd(b)) × (x ∈ (S (OrdIter(A, S) c))))). (((let asT:Π(C1:Prop), (((c ∈ b) → C1) → (((c = b) → C1) → C1)) = (thm_successor_member_cases(c, b) fst(hc)) in asT (x ∈ (S (OrdIter(A, S) b)))) (λ(l:(c ∈ b)). (((thm_subset_member((OrdIter(A, S) b), (S (OrdIter(A, S) b))) inc) x) (((thm_subset_member((S (OrdIter(A, S) c)), (OrdIter(A, S) b)) (((((((thm_iteration_below_subset(C, A) S) p) b) c) H) ob) l)) x) snd(hc))))) (λ(e:(c = b)). transport(Class, (λ(w:Class). (x ∈ (S (OrdIter(A, S) w)))), c, b, e, snd(hc)))))))))), (λ(h:(x ∈ (S (OrdIter(A, S) b)))). (((thm_subset_member((S (OrdIter(A, S) b)), (OrdIter(A, S) SuccOrd(b))) (((((((thm_iteration_below_subset(C, A) S) p) SuccOrd(b)) b) H) thm_successor_is_ordinal(b, ob)) thm_member_of_successor(b, fst(ob)))) x) h))⟩))))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-489 `thm_iteration_limit` (Derived)

- **Identifier:** `thm_iteration_limit` (`NBG-489`, kind: `Derived`)
- **Statement (Unicode):** `Π(C:Class), Π(A:Class), Π(S:(Class → Class)), Π(p:Class), Π(b:Class), ((set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C))))))))) → ((b ∈ On) → (NonemptyLimitOrd(b) → Π(x:Class), ((x ∈ (OrdIter(A, S) b)) ↔ (∃(c∈b)((x ∈ (OrdIter(A, S) c))))))))`
- **Statement (ASCII):** `Pi(C:Class), Pi(A:Class), Pi(S:(Class -> Class)), Pi(p:Class), Pi(b:Class), ((set(p) * ((Pi(a:Class), Pi(k:Class), ((a in C) -> (set(k) -> ((k c= C) -> ((a u+ Union(k)) in C))))) * ((Pi(U:Class), (universe(U) -> ((p in U) -> (A in (U n* C))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((p in U) -> ((x in (U n* C)) -> ((S x) in (U n* C))))))))) -> ((b in On) -> (NonemptyLimitOrd(b) -> Pi(x:Class), ((x in (OrdIter(A, S) b)) <-> (exists(c in b)((x in (OrdIter(A, S) c))))))))`
- **Proof Term:** `(λ(C:Class). (λ(A:Class). (λ(S:(Class → Class)). (λ(p:Class). (λ(b:Class). (λ(H:(set(p) × ((Π(a:Class), Π(k:Class), ((a ∈ C) → (set(k) → ((k ⊆ C) → ((a ∪ ⋃(k)) ∈ C))))) × ((Π(U:Class), (universe(U) → ((p ∈ U) → (A ∈ (U ∩ C))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((p ∈ U) → ((x ∈ (U ∩ C)) → ((S x) ∈ (U ∩ C)))))))))). (λ(ob:(b ∈ On)). (λ(lim:NonemptyLimitOrd(b)). (λ(x:Class). ⟨(λ(h:(x ∈ (OrdIter(A, S) b))). (((let asT:Π(C1:Prop), (((x ∈ A) → C1) → (((∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))) → C1) → C1)) = (fst(((((((thm_iteration_member(C, A) S) p) b) H) ob) x)) h) in asT ∃(c∈b)((x ∈ (OrdIter(A, S) c)))) (λ(hA:(x ∈ A)). pst_dneg_elim(∃(c∈b)((x ∈ (OrdIter(A, S) c))), (λ(n:((∃(c∈b)((x ∈ (OrdIter(A, S) c)))) → 𝟘)). (snd((fst(def_nonempty_limit_ordinal_class(b)) lim)) thm_empty_set_elim(b, (λ(c:Class). (λ(hc:(c ∈ b)). (n (λ(C1:Prop). (λ(k:Π(x1:Class), (((x1 ∈ b) × (x ∈ (OrdIter(A, S) x1))) → C1)). ((k c) ⟨hc, (((thm_subset_member(A, (OrdIter(A, S) c)) (((((thm_iteration_start_subset(C, A) S) p) c) H) ((thm_ordinal_member_in_on(b, c) snd(ob)) hc))) x) hA)⟩)))))))))))) (λ(hE:∃(c∈b)((x ∈ (S (OrdIter(A, S) c))))). ((hE ∃(c∈b)((x ∈ (OrdIter(A, S) c)))) (λ(c:Class). (λ(hc:((c ∈ b) × (x ∈ (S (OrdIter(A, S) c))))). ((λ(oc:(c ∈ On)). (λ(C1:Prop). (λ(k:Π(x1:Class), (((x1 ∈ b) × (x ∈ (OrdIter(A, S) x1))) → C1)). ((k SuccOrd(c)) ⟨((snd((fst(def_limit_ordinal(b)) fst((fst(def_nonempty_limit_ordinal_class(b)) lim)))) c) fst(hc)), (((thm_subset_member((S (OrdIter(A, S) c)), (OrdIter(A, S) SuccOrd(c))) (((((((thm_iteration_below_subset(C, A) S) p) SuccOrd(c)) c) H) thm_successor_is_ordinal(c, oc)) thm_member_of_successor(c, fst(oc)))) x) snd(hc))⟩)))) ((thm_ordinal_member_in_on(b, c) snd(ob)) fst(hc))))))))), (λ(h:∃(c∈b)((x ∈ (OrdIter(A, S) c)))). ((h (x ∈ (OrdIter(A, S) b))) (λ(c:Class). (λ(hc:((c ∈ b) × (x ∈ (OrdIter(A, S) c)))). (((thm_subset_member((OrdIter(A, S) c), (OrdIter(A, S) b)) ((((((((thm_iteration_monotone(C, A) S) p) b) c) H) ob) ((thm_ordinal_member_in_on(b, c) snd(ob)) fst(hc))) ((thm_trans_member_subset(b, c) fst(snd(ob))) fst(hc)))) x) snd(hc))))))⟩)))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-490 `thm_ordinals_closed_under_unions` (Derived)

- **Identifier:** `thm_ordinals_closed_under_unions` (`NBG-490`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(k:Class), ((a ∈ On) → (set(k) → ((k ⊆ On) → ((a ∪ ⋃(k)) ∈ On))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(k:Class), ((a in On) -> (set(k) -> ((k c= On) -> ((a u+ Union(k)) in On))))`
- **Proof Term:** `(λ(a:Class). (λ(k:Class). (λ(ha:(a ∈ On)). (λ(sk:set(k)). (λ(s:(k ⊆ On)). let asT:((a ∪ ⋃(k)) ∈ On) = ⟨((thm_binary_union_set(a, ⋃(k)) fst(ha)) axm_union_set(k, sk)), ((thm_union_of_two_ordinals(a, ⋃(k)) snd(ha)) thm_big_union_of_ordinals(k, (λ(y:Class). (λ(hy:(y ∈ k)). snd((((thm_subset_member(k, On) s) y) hy))))))⟩ in asT)))))`
- **Axioms Used:** `axm_union_set, axm_heredity, axm_pair_set`
- **Definitions Used:** `(none)`

### NBG-491 `thm_one_is_successor_of_zero` (Derived)

- **Identifier:** `thm_one_is_successor_of_zero` (`NBG-491`, kind: `Derived`)
- **Statement (Unicode):** `(set1 = SuccOrd(∅))`
- **Statement (ASCII):** `(set1 = SuccOrd(EmptySet))`
- **Proof Term:** `((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) SuccOrd(∅)) set1) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) (∅ ∪ {∅})) ({∅} ∪ ∅)) {∅}) thm_union_comm(∅, {∅})) thm_union_emptyset({∅})))`
- **Axioms Used:** `axm_extensionality`
- **Definitions Used:** `(none)`

### NBG-492 `thm_one_is_ordinal` (Derived)

- **Identifier:** `thm_one_is_ordinal` (`NBG-492`, kind: `Derived`)
- **Statement (Unicode):** `(set1 ∈ On)`
- **Statement (ASCII):** `(set1 in On)`
- **Proof Term:** `transport(Class, (λ(k:Class). (k ∈ On)), SuccOrd(∅), set1, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) set1) SuccOrd(∅)) thm_one_is_successor_of_zero), thm_successor_is_ordinal(∅, fst(thm_on_ind)))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, pst_empty_set, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-493 `thm_omega_induction` (Derived)

- **Identifier:** `thm_omega_induction` (`NBG-493`, kind: `Derived`)
- **Statement (Unicode):** `Π(P:(Class → Prop)), ((P ∅) → ((∀(n∈ω)(((P n) → (P SuccOrd(n))))) → ∀(n∈ω)((P n))))`
- **Statement (ASCII):** `Pi(P:(Class -> Prop)), ((P EmptySet) -> ((forall(n in omega)(((P n) -> (P SuccOrd(n))))) -> forall(n in omega)((P n))))`
- **Proof Term:** `(λ(P:(Class → Prop)). (λ(zero:(P ∅)). (λ(step:∀(n∈ω)(((P n) → (P SuccOrd(n))))). (λ(n:Class). (λ(hn:(n ∈ ω)). snd(snd(let asT:(set(n) × ((n ∈ ω) × (P n))) = (((fst(def_omega(n)) hn) Kappa((λ(k:Class). ((k ∈ ω) × (P k))))) let asT:Ind(Kappa((λ(k:Class). ((k ∈ ω) × (P k))))) = ⟨let asT:(∅ ∈ Kappa((λ(k:Class). ((k ∈ ω) × (P k))))) = ⟨pst_empty_set, ⟨thm_emptyset_in_omega, zero⟩⟩ in asT, (λ(k:Class). (λ(hk:(k ∈ Kappa((λ(k:Class). ((k ∈ ω) × (P k)))))). let asT:(SuccOrd(k) ∈ Kappa((λ(k:Class). ((k ∈ ω) × (P k))))) = ⟨(thm_member_is_set(SuccOrd(k), ω) thm_successor_in_omega(k, fst(snd(hk)))), ⟨thm_successor_in_omega(k, fst(snd(hk))), (((step k) fst(snd(hk))) snd(snd(hk)))⟩⟩ in asT))⟩ in asT) in asT)))))))`
- **Axioms Used:** `pst_empty_set, pst_ind_elim, pst_ind_intro`
- **Definitions Used:** `(none)`

### NBG-494 `thm_sum_iterable` (Derived)

- **Identifier:** `thm_sum_iterable` (`NBG-494`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((set(a) × ((Π(a1:Class), Π(k:Class), ((a1 ∈ On) → (set(k) → ((k ⊆ On) → ((a1 ∪ ⋃(k)) ∈ On))))) × ((Π(U:Class), (universe(U) → ((a ∈ U) → (a ∈ (U ∩ On))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((a ∈ U) → ((x ∈ (U ∩ On)) → (SuccOrd(x) ∈ (U ∩ On))))))))))`
- **Statement (ASCII):** `forall(a in On)((set(a) * ((Pi(a1:Class), Pi(k:Class), ((a1 in On) -> (set(k) -> ((k c= On) -> ((a1 u+ Union(k)) in On))))) * ((Pi(U:Class), (universe(U) -> ((a in U) -> (a in (U n* On))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((a in U) -> ((x in (U n* On)) -> (SuccOrd(x) in (U n* On))))))))))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). ⟨fst(ha), ⟨thm_ordinals_closed_under_unions, ⟨(λ(U:Class). (λ(uu:universe(U)). (λ(hp:(a ∈ U)). let asT:(a ∈ (U ∩ On)) = ⟨hp, ha⟩ in asT))), (λ(U:Class). (λ(x:Class). (λ(uu:universe(U)). (λ(hp:(a ∈ U)). (λ(hx:(x ∈ (U ∩ On))). let asT:(SuccOrd(x) ∈ (U ∩ On)) = ⟨((thm_universe_successor_closed(U, x) thm_universe_preuniverse(U, uu)) fst(hx)), thm_successor_is_ordinal(x, snd(hx))⟩ in asT)))))⟩⟩⟩))`
- **Axioms Used:** `axm_union_set, axm_heredity, axm_pair_set, pst_dneg_elim, pst_dunaev_pr1, pst_dunaev_pr2, pst_empty_set, axm_exponent, pst_empty_no_elements, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-495 `thm_ordinal_sum_is_ordinal` (Derived)

- **Identifier:** `thm_ordinal_sum_is_ordinal` (`NBG-495`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (OrdSum(a, b) ∈ On)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (OrdSum(a, b) in On)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (((((thm_iteration_in_class(On, a) (λ(x:Class). SuccOrd(x))) a) b) thm_sum_iterable(a, ha)) hb)))))`
- **Axioms Used:** `axm_tarski_universes, axm_pair_set, axm_extensionality, axm_regularity, axm_heredity, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, pst_dneg_elim, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-496 `thm_ordinal_sum_in_universe` (Derived)

- **Identifier:** `thm_ordinal_sum_in_universe` (`NBG-496`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), Π(b:Class), (universe(U) → ((a ∈ (U ∩ On)) → ((b ∈ (U ∩ On)) → (OrdSum(a, b) ∈ (U ∩ On)))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), Pi(b:Class), (universe(U) -> ((a in (U n* On)) -> ((b in (U n* On)) -> (OrdSum(a, b) in (U n* On)))))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(b:Class). (λ(uu:universe(U)). (λ(ha:(a ∈ (U ∩ On))). (λ(hb:(b ∈ (U ∩ On))). (((((((((thm_iteration_in_universe(On, a) (λ(x:Class). SuccOrd(x))) a) b) U) thm_sum_iterable(a, snd(ha))) uu) fst(ha)) snd(hb)) fst(hb))))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord`
- **Definitions Used:** `(none)`

### NBG-497 `thm_ordinal_sum_zero` (Derived)

- **Identifier:** `thm_ordinal_sum_zero` (`NBG-497`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((OrdSum(a, ∅) = a))`
- **Statement (ASCII):** `forall(a in On)((OrdSum(a, EmptySet) = a))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). (((thm_iteration_zero(On, a) (λ(x:Class). SuccOrd(x))) a) thm_sum_iterable(a, ha))))`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-498 `thm_ordinal_sum_successor` (Derived)

- **Identifier:** `thm_ordinal_sum_successor` (`NBG-498`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (OrdSum(a, SuccOrd(b)) = SuccOrd(OrdSum(a, b)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (OrdSum(a, SuccOrd(b)) = SuccOrd(OrdSum(a, b)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). ((((((thm_iteration_successor(On, a) (λ(x:Class). SuccOrd(x))) a) b) thm_sum_iterable(a, ha)) hb) let asT:(OrdSum(a, b) ⊆ SuccOrd(OrdSum(a, b))) = (λ(z:Class). (λ(hz:(z ∈ OrdSum(a, b))). (thm_member_in_successor(z, OrdSum(a, b)) hz))) in asT)))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-499 `thm_ordinal_sum_limit` (Derived)

- **Identifier:** `thm_ordinal_sum_limit` (`NBG-499`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (NonemptyLimitOrd(b) → Π(x:Class), ((x ∈ OrdSum(a, b)) ↔ (∃(c∈b)((x ∈ OrdSum(a, c))))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (NonemptyLimitOrd(b) -> Pi(x:Class), ((x in OrdSum(a, b)) <-> (exists(c in b)((x in OrdSum(a, c))))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(lim:NonemptyLimitOrd(b)). ((((((thm_iteration_limit(On, a) (λ(x:Class). SuccOrd(x))) a) b) thm_sum_iterable(a, ha)) hb) lim))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-500 `thm_ordinal_sum_left_subset` (Derived)

- **Identifier:** `thm_ordinal_sum_left_subset` (`NBG-500`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (a ⊆ OrdSum(a, b))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (a c= OrdSum(a, b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (((((thm_iteration_start_subset(On, a) (λ(x:Class). SuccOrd(x))) a) b) thm_sum_iterable(a, ha)) hb)))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-501 `thm_ordinal_sum_strictly_monotone` (Derived)

- **Identifier:** `thm_ordinal_sum_strictly_monotone` (`NBG-501`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ b) → (OrdSum(a, c) ∈ OrdSum(a, b)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in b) -> (OrdSum(a, c) in OrdSum(a, b)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ b)). (((thm_subset_member(SuccOrd(OrdSum(a, c)), OrdSum(a, b)) (((((((thm_iteration_below_subset(On, a) (λ(x:Class). SuccOrd(x))) a) b) c) thm_sum_iterable(a, ha)) hb) hc)) OrdSum(a, c)) thm_member_of_successor(OrdSum(a, c), fst(((thm_ordinal_sum_is_ordinal(a, c) ha) ((thm_ordinal_member_in_on(b, c) snd(hb)) hc)))))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-502 `thm_ordinal_sum_member` (Derived)

- **Identifier:** `thm_ordinal_sum_member` (`NBG-502`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → Π(x:Class), ((x ∈ OrdSum(a, b)) ↔ ((x ∈ a) ∨ (∃(c∈b)((x = OrdSum(a, c))))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> Pi(x:Class), ((x in OrdSum(a, b)) <-> ((x in a) \/ (exists(c in b)((x = OrdSum(a, c))))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(x:Class). ⟨((thm_transfinite_induction((λ(b:Class). ((x ∈ OrdSum(a, b)) → ((x ∈ a) ∨ (∃(c∈b)((x = OrdSum(a, c))))))), (λ(b:Class). (λ(hb:(b ∈ On)). (λ(ih:∀(c∈b)(((x ∈ OrdSum(a, c)) → ((x ∈ a) ∨ (∃(c1∈c)((x = OrdSum(a, c1)))))))). (λ(h:(x ∈ OrdSum(a, b))). (((let asT:Π(C:Prop), (((x ∈ a) → C) → (((∃(c∈b)((x ∈ SuccOrd((OrdIter(a, (λ(x:Class). SuccOrd(x))) c))))) → C) → C)) = (fst(((((((thm_iteration_member(On, a) (λ(x:Class). SuccOrd(x))) a) b) thm_sum_iterable(a, ha)) hb) x)) h) in asT ((x ∈ a) ∨ (∃(c∈b)((x = OrdSum(a, c)))))) (λ(l:(x ∈ a)). (λ(C:Prop). (λ(l1:((x ∈ a) → C)). (λ(r:((∃(c∈b)((x = OrdSum(a, c)))) → C)). (l1 l)))))) (λ(r:∃(c∈b)((x ∈ SuccOrd((OrdIter(a, (λ(x:Class). SuccOrd(x))) c))))). ((r ((x ∈ a) ∨ (∃(c∈b)((x = OrdSum(a, c)))))) (λ(c:Class). (λ(hc:((c ∈ b) × (x ∈ SuccOrd((OrdIter(a, (λ(x:Class). SuccOrd(x))) c))))). (((let asT:Π(C:Prop), (((x ∈ OrdSum(a, c)) → C) → (((x = OrdSum(a, c)) → C) → C)) = (thm_successor_member_cases(x, OrdSum(a, c)) snd(hc)) in asT ((x ∈ a) ∨ (∃(c∈b)((x = OrdSum(a, c)))))) (λ(k:(x ∈ OrdSum(a, c))). (((let asT:Π(C:Prop), (((x ∈ a) → C) → (((∃(c1∈c)((x = OrdSum(a, c1)))) → C) → C)) = (((ih c) fst(hc)) k) in asT ((x ∈ a) ∨ (∃(c∈b)((x = OrdSum(a, c)))))) (λ(l:(x ∈ a)). (λ(C:Prop). (λ(l1:((x ∈ a) → C)). (λ(r:((∃(c∈b)((x = OrdSum(a, c)))) → C)). (l1 l)))))) (λ(t:∃(c1∈c)((x = OrdSum(a, c1)))). ((t ((x ∈ a) ∨ (∃(c∈b)((x = OrdSum(a, c)))))) (λ(d:Class). (λ(hd:((d ∈ c) × (x = OrdSum(a, d)))). (λ(C:Prop). (λ(l:((x ∈ a) → C)). (λ(r:((∃(c1∈b)((x = OrdSum(a, c1)))) → C)). (r (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ b) × (x = OrdSum(a, x1))) → C)). ((k d) ⟨(((thm_subset_member(c, b) ((thm_trans_member_subset(b, c) fst(snd(hb))) fst(hc))) d) fst(hd)), snd(hd)⟩)))))))))))))) (λ(e:(x = OrdSum(a, c))). (λ(C:Prop). (λ(l:((x ∈ a) → C)). (λ(r:((∃(c1∈b)((x = OrdSum(a, c1)))) → C)). (r (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ b) × (x = OrdSum(a, x1))) → C)). ((k c) ⟨fst(hc), e⟩))))))))))))))))))) b) hb), (λ(h:((x ∈ a) ∨ (∃(c∈b)((x = OrdSum(a, c)))))). (((let asT:Π(C:Prop), (((x ∈ a) → C) → (((∃(c∈b)((x = OrdSum(a, c)))) → C) → C)) = h in asT (x ∈ OrdSum(a, b))) (λ(l:(x ∈ a)). (((thm_subset_member(a, OrdSum(a, b)) ((thm_ordinal_sum_left_subset(a, b) ha) hb)) x) l))) (λ(t:∃(c∈b)((x = OrdSum(a, c)))). ((t (x ∈ OrdSum(a, b))) (λ(c:Class). (λ(hc:((c ∈ b) × (x = OrdSum(a, c)))). transport(Class, (λ(k:Class). (k ∈ OrdSum(a, b))), OrdSum(a, c), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(a, c)) snd(hc)), ((((thm_ordinal_sum_strictly_monotone(a, b) c) ha) hb) fst(hc)))))))))⟩)))))`
- **Axioms Used:** `axm_regularity, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-503 `thm_ordinal_sum_right_monotone` (Derived)

- **Identifier:** `thm_ordinal_sum_right_monotone` (`NBG-503`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ On) → ((c ⊆ b) → (OrdSum(a, c) ⊆ OrdSum(a, b))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in On) -> ((c c= b) -> (OrdSum(a, c) c= OrdSum(a, b))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ On)). (λ(s:(c ⊆ b)). ((((((((thm_iteration_monotone(On, a) (λ(x:Class). SuccOrd(x))) a) b) c) thm_sum_iterable(a, ha)) hb) hc) s))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-504 `thm_ordinal_sum_zero_left` (Derived)

- **Identifier:** `thm_ordinal_sum_zero_left` (`NBG-504`, kind: `Derived`)
- **Statement (Unicode):** `∀(b∈On)((OrdSum(∅, b) = b))`
- **Statement (ASCII):** `forall(b in On)((OrdSum(EmptySet, b) = b))`
- **Proof Term:** `thm_transfinite_induction((λ(b:Class). (OrdSum(∅, b) = b)), (λ(b:Class). (λ(hb:(b ∈ On)). (λ(ih:∀(c∈b)((OrdSum(∅, c) = c))). (axm_extensionality(OrdSum(∅, b), b) (λ(x:Class). ⟨(λ(h:(x ∈ OrdSum(∅, b))). (((let asT:Π(C:Prop), (((x ∈ ∅) → C) → (((∃(c∈b)((x = OrdSum(∅, c)))) → C) → C)) = (fst((((thm_ordinal_sum_member(∅, b) fst(thm_on_ind)) hb) x)) h) in asT (x ∈ b)) (λ(l:(x ∈ ∅)). false_elim((x ∈ b), pst_empty_no_elements(x, l)))) (λ(t:∃(c∈b)((x = OrdSum(∅, c)))). ((t (x ∈ b)) (λ(c:Class). (λ(hc:((c ∈ b) × (x = OrdSum(∅, c)))). transport(Class, (λ(k:Class). (k ∈ b)), c, x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) c) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) OrdSum(∅, c)) c) snd(hc)) ((ih c) fst(hc)))), fst(hc)))))))), (λ(h:(x ∈ b)). (snd((((thm_ordinal_sum_member(∅, b) fst(thm_on_ind)) hb) x)) (λ(C:Prop). (λ(l:((x ∈ ∅) → C)). (λ(r:((∃(c∈b)((x = OrdSum(∅, c)))) → C)). (r (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ b) × (x = OrdSum(∅, x1))) → C)). ((k x) ⟨h, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(∅, x)) x) ((ih x) h))⟩)))))))))⟩))))))`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-505 `thm_ordinal_sum_associative` (Derived)

- **Identifier:** `thm_ordinal_sum_associative` (`NBG-505`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ On) → (OrdSum(OrdSum(a, b), c) = OrdSum(a, OrdSum(b, c))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in On) -> (OrdSum(OrdSum(a, b), c) = OrdSum(a, OrdSum(b, c))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (thm_transfinite_induction((λ(c:Class). (OrdSum(OrdSum(a, b), c) = OrdSum(a, OrdSum(b, c)))), (λ(c:Class). (λ(hc:(c ∈ On)). (λ(ih:∀(d∈c)((OrdSum(OrdSum(a, b), d) = OrdSum(a, OrdSum(b, d))))). (axm_extensionality(OrdSum(OrdSum(a, b), c), OrdSum(a, OrdSum(b, c))) (λ(x:Class). ⟨(λ(h:(x ∈ OrdSum(OrdSum(a, b), c))). (snd((((thm_ordinal_sum_member(a, OrdSum(b, c)) ha) ((thm_ordinal_sum_is_ordinal(b, c) hb) hc)) x)) (((let asT:Π(C:Prop), (((x ∈ OrdSum(a, b)) → C) → (((∃(c1∈c)((x = OrdSum(OrdSum(a, b), c1)))) → C) → C)) = (fst((((thm_ordinal_sum_member(OrdSum(a, b), c) ((thm_ordinal_sum_is_ordinal(a, b) ha) hb)) hc) x)) h) in asT ((x ∈ a) ∨ (∃(c1∈OrdSum(b, c))((x = OrdSum(a, c1)))))) (λ(l:(x ∈ OrdSum(a, b))). (((let asT:Π(C:Prop), (((x ∈ a) → C) → (((∃(c∈b)((x = OrdSum(a, c)))) → C) → C)) = (fst((((thm_ordinal_sum_member(a, b) ha) hb) x)) l) in asT ((x ∈ a) ∨ (∃(c1∈OrdSum(b, c))((x = OrdSum(a, c1)))))) (λ(k:(x ∈ a)). (λ(C:Prop). (λ(l:((x ∈ a) → C)). (λ(r:((∃(c1∈OrdSum(b, c))((x = OrdSum(a, c1)))) → C)). (l k)))))) (λ(t:∃(c∈b)((x = OrdSum(a, c)))). ((t ((x ∈ a) ∨ (∃(c1∈OrdSum(b, c))((x = OrdSum(a, c1)))))) (λ(e:Class). (λ(he:((e ∈ b) × (x = OrdSum(a, e)))). (λ(C:Prop). (λ(l:((x ∈ a) → C)). (λ(r:((∃(c1∈OrdSum(b, c))((x = OrdSum(a, c1)))) → C)). (r (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ OrdSum(b, c)) × (x = OrdSum(a, x1))) → C)). ((k e) ⟨(((thm_subset_member(b, OrdSum(b, c)) ((thm_ordinal_sum_left_subset(b, c) hb) hc)) e) fst(he)), snd(he)⟩)))))))))))))) (λ(t:∃(c1∈c)((x = OrdSum(OrdSum(a, b), c1)))). ((t ((x ∈ a) ∨ (∃(c1∈OrdSum(b, c))((x = OrdSum(a, c1)))))) (λ(d:Class). (λ(hd:((d ∈ c) × (x = OrdSum(OrdSum(a, b), d)))). (λ(C:Prop). (λ(l:((x ∈ a) → C)). (λ(r:((∃(c1∈OrdSum(b, c))((x = OrdSum(a, c1)))) → C)). (r (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ OrdSum(b, c)) × (x = OrdSum(a, x1))) → C)). ((k OrdSum(b, d)) ⟨((((thm_ordinal_sum_strictly_monotone(b, c) d) hb) hc) fst(hd)), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) OrdSum(OrdSum(a, b), d)) OrdSum(a, OrdSum(b, d))) snd(hd)) ((ih d) fst(hd)))⟩)))))))))))))), (λ(h:(x ∈ OrdSum(a, OrdSum(b, c)))). (snd((((thm_ordinal_sum_member(OrdSum(a, b), c) ((thm_ordinal_sum_is_ordinal(a, b) ha) hb)) hc) x)) (((let asT:Π(C:Prop), (((x ∈ a) → C) → (((∃(c1∈OrdSum(b, c))((x = OrdSum(a, c1)))) → C) → C)) = (fst((((thm_ordinal_sum_member(a, OrdSum(b, c)) ha) ((thm_ordinal_sum_is_ordinal(b, c) hb) hc)) x)) h) in asT ((x ∈ OrdSum(a, b)) ∨ (∃(c1∈c)((x = OrdSum(OrdSum(a, b), c1)))))) (λ(l:(x ∈ a)). (λ(C:Prop). (λ(l1:((x ∈ OrdSum(a, b)) → C)). (λ(r:((∃(c1∈c)((x = OrdSum(OrdSum(a, b), c1)))) → C)). (l1 (((thm_subset_member(a, OrdSum(a, b)) ((thm_ordinal_sum_left_subset(a, b) ha) hb)) x) l))))))) (λ(t:∃(c1∈OrdSum(b, c))((x = OrdSum(a, c1)))). ((t ((x ∈ OrdSum(a, b)) ∨ (∃(c1∈c)((x = OrdSum(OrdSum(a, b), c1)))))) (λ(e:Class). (λ(he:((e ∈ OrdSum(b, c)) × (x = OrdSum(a, e)))). (((let asT:Π(C:Prop), (((e ∈ b) → C) → (((∃(c1∈c)((e = OrdSum(b, c1)))) → C) → C)) = (fst((((thm_ordinal_sum_member(b, c) hb) hc) e)) fst(he)) in asT ((x ∈ OrdSum(a, b)) ∨ (∃(c1∈c)((x = OrdSum(OrdSum(a, b), c1)))))) (λ(k:(e ∈ b)). (λ(C:Prop). (λ(l:((x ∈ OrdSum(a, b)) → C)). (λ(r:((∃(c1∈c)((x = OrdSum(OrdSum(a, b), c1)))) → C)). (l transport(Class, (λ(k1:Class). (k1 ∈ OrdSum(a, b))), OrdSum(a, e), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(a, e)) snd(he)), ((((thm_ordinal_sum_strictly_monotone(a, b) e) ha) hb) k)))))))) (λ(u:∃(c1∈c)((e = OrdSum(b, c1)))). ((u ((x ∈ OrdSum(a, b)) ∨ (∃(c1∈c)((x = OrdSum(OrdSum(a, b), c1)))))) (λ(d:Class). (λ(hd:((d ∈ c) × (e = OrdSum(b, d)))). (λ(C:Prop). (λ(l:((x ∈ OrdSum(a, b)) → C)). (λ(r:((∃(c1∈c)((x = OrdSum(OrdSum(a, b), c1)))) → C)). (r (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ c) × (x = OrdSum(OrdSum(a, b), x1))) → C)). ((k d) ⟨fst(hd), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) OrdSum(a, OrdSum(b, d))) OrdSum(OrdSum(a, b), d)) transport(Class, (λ(w:Class). (x = OrdSum(a, w))), e, OrdSum(b, d), snd(hd), snd(he))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(OrdSum(a, b), d)) OrdSum(a, OrdSum(b, d))) ((ih d) fst(hd))))⟩)))))))))))))))))))⟩)))))) c))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-506 `thm_ordinal_sum_left_cancel` (Derived)

- **Identifier:** `thm_ordinal_sum_left_cancel` (`NBG-506`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ On) → ((OrdSum(a, b) = OrdSum(a, c)) → (b = c)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in On) -> ((OrdSum(a, b) = OrdSum(a, c)) -> (b = c)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ On)). (λ(e:(OrdSum(a, b) = OrdSum(a, c))). (((let asT:Π(C:Prop), (((b ∈ c) → C) → ((((b = c) ∨ (c ∈ b)) → C) → C)) = ((thm_ordinal_trichotomy(b, c) hb) hc) in asT (b = c)) (λ(l:(b ∈ c)). false_elim((b = c), thm_no_class_in_itself(OrdSum(a, b), transport(Class, (λ(w:Class). (OrdSum(a, b) ∈ w)), OrdSum(a, c), OrdSum(a, b), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(a, b)) OrdSum(a, c)) e), ((((thm_ordinal_sum_strictly_monotone(a, c) b) ha) hc) l)))))) (λ(r:((b = c) ∨ (c ∈ b))). (((let asT:Π(C:Prop), (((b = c) → C) → (((c ∈ b) → C) → C)) = r in asT (b = c)) (λ(q:(b = c)). q)) (λ(g:(c ∈ b)). false_elim((b = c), thm_no_class_in_itself(OrdSum(a, c), transport(Class, (λ(w:Class). (OrdSum(a, c) ∈ w)), OrdSum(a, b), OrdSum(a, c), e, ((((thm_ordinal_sum_strictly_monotone(a, b) c) ha) hb) g)))))))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-507 `thm_ordinal_sum_left_monotone` (Derived)

- **Identifier:** `thm_ordinal_sum_left_monotone` (`NBG-507`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(d:Class), Π(b:Class), ((a ∈ On) → ((d ∈ On) → ((a ⊆ d) → ((b ∈ On) → (OrdSum(a, b) ⊆ OrdSum(d, b))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(d:Class), Pi(b:Class), ((a in On) -> ((d in On) -> ((a c= d) -> ((b in On) -> (OrdSum(a, b) c= OrdSum(d, b))))))`
- **Proof Term:** `(λ(a:Class). (λ(d:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hd:(d ∈ On)). (λ(s:(a ⊆ d)). (thm_transfinite_induction((λ(b:Class). (OrdSum(a, b) ⊆ OrdSum(d, b))), (λ(b:Class). (λ(hb:(b ∈ On)). (λ(ih:∀(c∈b)((OrdSum(a, c) ⊆ OrdSum(d, c)))). let asT:(OrdSum(a, b) ⊆ OrdSum(d, b)) = (λ(x:Class). (λ(hx:(x ∈ OrdSum(a, b))). (((let asT:Π(C:Prop), (((x ∈ a) → C) → (((∃(c∈b)((x = OrdSum(a, c)))) → C) → C)) = (fst((((thm_ordinal_sum_member(a, b) ha) hb) x)) hx) in asT (x ∈ OrdSum(d, b))) (λ(l:(x ∈ a)). (((thm_subset_member(d, OrdSum(d, b)) ((thm_ordinal_sum_left_subset(d, b) hd) hb)) x) (((thm_subset_member(a, d) s) x) l)))) (λ(t:∃(c∈b)((x = OrdSum(a, c)))). ((t (x ∈ OrdSum(d, b))) (λ(c:Class). (λ(hc:((c ∈ b) × (x = OrdSum(a, c)))). ((λ(oc:(c ∈ On)). transport(Class, (λ(k:Class). (k ∈ OrdSum(d, b))), OrdSum(a, c), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(a, c)) snd(hc)), (((((thm_ordinal_subset_then_member(OrdSum(a, c), OrdSum(d, c)) OrdSum(d, b)) ((thm_ordinal_sum_is_ordinal(a, c) ha) oc)) ((thm_ordinal_sum_is_ordinal(d, b) hd) hb)) ((ih c) fst(hc))) ((((thm_ordinal_sum_strictly_monotone(d, b) c) hd) hb) fst(hc))))) ((thm_ordinal_member_in_on(b, c) snd(hb)) fst(hc)))))))))) in asT)))) b)))))))`
- **Axioms Used:** `axm_regularity, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-508 `thm_ordinal_sum_right_subset` (Derived)

- **Identifier:** `thm_ordinal_sum_right_subset` (`NBG-508`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (b ⊆ OrdSum(a, b))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (b c= OrdSum(a, b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). transport(Class, (λ(w:Class). (w ⊆ OrdSum(a, b))), OrdSum(∅, b), b, thm_ordinal_sum_zero_left(b, hb), (((((thm_ordinal_sum_left_monotone(∅, a) b) fst(thm_on_ind)) ha) thm_emptyset_subset_all(a)) hb))))))`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-509 `thm_ordinal_subtraction` (Derived)

- **Identifier:** `thm_ordinal_subtraction` (`NBG-509`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → ((a ⊆ b) → ∃(c∈On)((b = OrdSum(a, c))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> ((a c= b) -> exists(c in On)((b = OrdSum(a, c))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(s:(a ⊆ b)). (((let asT:Π(C:Prop), (((b ∈ OrdSum(a, b)) → C) → (((b = OrdSum(a, b)) → C) → C)) = (((thm_ordinal_subset_is_less_or_equal(b, OrdSum(a, b)) hb) ((thm_ordinal_sum_is_ordinal(a, b) ha) hb)) ((thm_ordinal_sum_right_subset(a, b) ha) hb)) in asT ∃(c∈On)((b = OrdSum(a, c)))) (λ(h:(b ∈ OrdSum(a, b))). (((let asT:Π(C:Prop), (((b ∈ a) → C) → (((∃(c∈b)((b = OrdSum(a, c)))) → C) → C)) = (fst((((thm_ordinal_sum_member(a, b) ha) hb) b)) h) in asT ∃(c∈On)((b = OrdSum(a, c)))) (λ(l:(b ∈ a)). false_elim(∃(c∈On)((b = OrdSum(a, c))), thm_no_class_in_itself(b, (((thm_subset_member(a, b) s) b) l))))) (λ(t:∃(c∈b)((b = OrdSum(a, c)))). ((t ∃(c∈On)((b = OrdSum(a, c)))) (λ(c:Class). (λ(hc:((c ∈ b) × (b = OrdSum(a, c)))). (λ(C:Prop). (λ(k:Π(x:Class), (((x ∈ On) × (b = OrdSum(a, x))) → C)). ((k c) ⟨((thm_ordinal_member_in_on(b, c) snd(hb)) fst(hc)), snd(hc)⟩)))))))))) (λ(e:(b = OrdSum(a, b))). (λ(C:Prop). (λ(k:Π(c:Class), (((c ∈ On) × (b = OrdSum(a, c))) → C)). ((k b) ⟨hb, e⟩))))))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, axm_regularity, axm_tarski_universes, axm_pair_set, axm_heredity, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-510 `thm_ordinal_sum_one` (Derived)

- **Identifier:** `thm_ordinal_sum_one` (`NBG-510`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((OrdSum(a, set1) = SuccOrd(a)))`
- **Statement (ASCII):** `forall(a in On)((OrdSum(a, set1) = SuccOrd(a)))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). transport(Class, (λ(w:Class). (OrdSum(a, w) = SuccOrd(a))), SuccOrd(∅), set1, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) set1) SuccOrd(∅)) thm_one_is_successor_of_zero), transport(Class, (λ(w:Class). (OrdSum(a, SuccOrd(∅)) = SuccOrd(w))), OrdSum(a, ∅), a, thm_ordinal_sum_zero(a, ha), ((thm_ordinal_sum_successor(a, ∅) ha) fst(thm_on_ind))))))`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-511 `thm_sum_in_omega` (Derived)

- **Identifier:** `thm_sum_in_omega` (`NBG-511`, kind: `Derived`)
- **Statement (Unicode):** `Π(m:Class), Π(n:Class), ((m ∈ ω) → ((n ∈ ω) → (OrdSum(m, n) ∈ ω)))`
- **Statement (ASCII):** `Pi(m:Class), Pi(n:Class), ((m in omega) -> ((n in omega) -> (OrdSum(m, n) in omega)))`
- **Proof Term:** `(λ(m:Class). (λ(n:Class). (λ(hm:(m ∈ ω)). ((thm_omega_induction((λ(n:Class). (OrdSum(m, n) ∈ ω)), transport(Class, (λ(k:Class). (k ∈ ω)), m, OrdSum(m, ∅), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(m, ∅)) m) thm_ordinal_sum_zero(m, ((thm_ordinal_member_in_on(ω, m) snd(thm_omega_in_on)) hm))), hm)) (λ(n:Class). (λ(hn:(n ∈ ω)). (λ(ih:(OrdSum(m, n) ∈ ω)). transport(Class, (λ(k:Class). (k ∈ ω)), SuccOrd(OrdSum(m, n)), OrdSum(m, SuccOrd(n)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(m, SuccOrd(n))) SuccOrd(OrdSum(m, n))) ((thm_ordinal_sum_successor(m, n) ((thm_ordinal_member_in_on(ω, m) snd(thm_omega_in_on)) hm)) ((thm_ordinal_member_in_on(ω, n) snd(thm_omega_in_on)) hn))), thm_successor_in_omega(OrdSum(m, n), ih)))))) n))))`
- **Axioms Used:** `pst_empty_set, pst_ind_elim, pst_ind_intro, axm_extensionality, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind`
- **Definitions Used:** `(none)`

### NBG-512 `thm_one_in_omega` (Derived)

- **Identifier:** `thm_one_in_omega` (`NBG-512`, kind: `Derived`)
- **Statement (Unicode):** `(set1 ∈ ω)`
- **Statement (ASCII):** `(set1 in omega)`
- **Proof Term:** `transport(Class, (λ(k:Class). (k ∈ ω)), SuccOrd(∅), set1, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) set1) SuccOrd(∅)) thm_one_is_successor_of_zero), thm_successor_in_omega(∅, thm_emptyset_in_omega))`
- **Axioms Used:** `axm_extensionality, pst_ind_elim, pst_ind_intro`
- **Definitions Used:** `(none)`

### NBG-513 `thm_finite_plus_omega` (Derived)

- **Identifier:** `thm_finite_plus_omega` (`NBG-513`, kind: `Derived`)
- **Statement (Unicode):** `∀(m∈ω)((OrdSum(m, ω) = ω))`
- **Statement (ASCII):** `forall(m in omega)((OrdSum(m, omega) = omega))`
- **Proof Term:** `(λ(m:Class). (λ(hm:(m ∈ ω)). ((λ(om:(m ∈ On)). (thm_subset_antisym(OrdSum(m, ω), ω) ⟨let asT:(OrdSum(m, ω) ⊆ ω) = (λ(x:Class). (λ(hx:(x ∈ OrdSum(m, ω))). (((let asT:Π(C:Prop), (((x ∈ m) → C) → (((∃(c∈ω)((x = OrdSum(m, c)))) → C) → C)) = (fst((((thm_ordinal_sum_member(m, ω) om) thm_omega_in_on) x)) hx) in asT (x ∈ ω)) (λ(l:(x ∈ m)). (((thm_subset_member(m, ω) ((thm_trans_member_subset(ω, m) thm_tr_omega) hm)) x) l))) (λ(t:∃(c∈ω)((x = OrdSum(m, c)))). ((t (x ∈ ω)) (λ(c:Class). (λ(hc:((c ∈ ω) × (x = OrdSum(m, c)))). transport(Class, (λ(k:Class). (k ∈ ω)), OrdSum(m, c), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(m, c)) snd(hc)), ((thm_sum_in_omega(m, c) hm) fst(hc)))))))))) in asT, ((thm_ordinal_sum_right_subset(m, ω) om) thm_omega_in_on)⟩)) ((thm_ordinal_member_in_on(ω, m) snd(thm_omega_in_on)) hm))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-514 `thm_ordinal_sum_not_commutative` (Derived)

- **Identifier:** `thm_ordinal_sum_not_commutative` (`NBG-514`, kind: `Derived`)
- **Statement (Unicode):** `((OrdSum(set1, ω) = OrdSum(ω, set1)) → 𝟘)`
- **Statement (ASCII):** `((OrdSum(set1, omega) = OrdSum(omega, set1)) -> Void)`
- **Proof Term:** `(λ(e:(OrdSum(set1, ω) = OrdSum(ω, set1))). (thm_successor_not_equal(ω, fst(thm_omega_in_on)) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) SuccOrd(ω)) OrdSum(ω, set1)) ω) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(ω, set1)) SuccOrd(ω)) thm_ordinal_sum_one(ω, thm_omega_in_on))) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) OrdSum(ω, set1)) OrdSum(set1, ω)) ω) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(set1, ω)) OrdSum(ω, set1)) e)) thm_finite_plus_omega(set1, thm_one_in_omega)))))`
- **Axioms Used:** `axm_regularity, pst_on_intro, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim, axm_extensionality, pst_empty_no_elements, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-515 `thm_product_iterable` (Derived)

- **Identifier:** `thm_product_iterable` (`NBG-515`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((set(a) × ((Π(a1:Class), Π(k:Class), ((a1 ∈ On) → (set(k) → ((k ⊆ On) → ((a1 ∪ ⋃(k)) ∈ On))))) × ((Π(U:Class), (universe(U) → ((a ∈ U) → (∅ ∈ (U ∩ On))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((a ∈ U) → ((x ∈ (U ∩ On)) → (OrdSum(x, a) ∈ (U ∩ On))))))))))`
- **Statement (ASCII):** `forall(a in On)((set(a) * ((Pi(a1:Class), Pi(k:Class), ((a1 in On) -> (set(k) -> ((k c= On) -> ((a1 u+ Union(k)) in On))))) * ((Pi(U:Class), (universe(U) -> ((a in U) -> (EmptySet in (U n* On))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((a in U) -> ((x in (U n* On)) -> (OrdSum(x, a) in (U n* On))))))))))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). ⟨fst(ha), ⟨thm_ordinals_closed_under_unions, ⟨(λ(U:Class). (λ(uu:universe(U)). (λ(hp:(a ∈ U)). let asT:(∅ ∈ (U ∩ On)) = ⟨((thm_universe_emptyset(U, a) thm_universe_preuniverse(U, uu)) hp), fst(thm_on_ind)⟩ in asT))), (λ(U:Class). (λ(x:Class). (λ(uu:universe(U)). (λ(hp:(a ∈ U)). (λ(hx:(x ∈ (U ∩ On))). ((((thm_ordinal_sum_in_universe(U, x) a) uu) hx) let asT:(a ∈ (U ∩ On)) = ⟨hp, ha⟩ in asT))))))⟩⟩⟩))`
- **Axioms Used:** `axm_union_set, axm_heredity, axm_pair_set, pst_empty_no_elements, pst_on_intro, pst_empty_set, pst_empty_ord, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_extensionality, axm_regularity, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-516 `thm_ordinal_product_is_ordinal` (Derived)

- **Identifier:** `thm_ordinal_product_is_ordinal` (`NBG-516`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (OrdProduct(a, b) ∈ On)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (OrdProduct(a, b) in On)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (((((thm_iteration_in_class(On, ∅) (λ(x:Class). OrdSum(x, a))) a) b) thm_product_iterable(a, ha)) hb)))))`
- **Axioms Used:** `axm_tarski_universes, axm_pair_set, axm_extensionality, axm_regularity, axm_heredity, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, pst_dneg_elim, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-517 `thm_ordinal_product_in_universe` (Derived)

- **Identifier:** `thm_ordinal_product_in_universe` (`NBG-517`, kind: `Derived`)
- **Statement (Unicode):** `Π(U:Class), Π(a:Class), Π(b:Class), (universe(U) → ((a ∈ (U ∩ On)) → ((b ∈ (U ∩ On)) → (OrdProduct(a, b) ∈ (U ∩ On)))))`
- **Statement (ASCII):** `Pi(U:Class), Pi(a:Class), Pi(b:Class), (universe(U) -> ((a in (U n* On)) -> ((b in (U n* On)) -> (OrdProduct(a, b) in (U n* On)))))`
- **Proof Term:** `(λ(U:Class). (λ(a:Class). (λ(b:Class). (λ(uu:universe(U)). (λ(ha:(a ∈ (U ∩ On))). (λ(hb:(b ∈ (U ∩ On))). (((((((((thm_iteration_in_universe(On, ∅) (λ(x:Class). OrdSum(x, a))) a) b) U) thm_product_iterable(a, snd(ha))) uu) fst(ha)) snd(hb)) fst(hb))))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-518 `thm_ordinal_product_zero` (Derived)

- **Identifier:** `thm_ordinal_product_zero` (`NBG-518`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((OrdProduct(a, ∅) = ∅))`
- **Statement (ASCII):** `forall(a in On)((OrdProduct(a, EmptySet) = EmptySet))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). (((thm_iteration_zero(On, ∅) (λ(x:Class). OrdSum(x, a))) a) thm_product_iterable(a, ha))))`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-519 `thm_ordinal_product_successor` (Derived)

- **Identifier:** `thm_ordinal_product_successor` (`NBG-519`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (OrdProduct(a, SuccOrd(b)) = OrdSum(OrdProduct(a, b), a))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (OrdProduct(a, SuccOrd(b)) = OrdSum(OrdProduct(a, b), a))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). ((((((thm_iteration_successor(On, ∅) (λ(x:Class). OrdSum(x, a))) a) b) thm_product_iterable(a, ha)) hb) ((thm_ordinal_sum_left_subset(OrdProduct(a, b), a) ((thm_ordinal_product_is_ordinal(a, b) ha) hb)) ha))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-520 `thm_ordinal_product_limit` (Derived)

- **Identifier:** `thm_ordinal_product_limit` (`NBG-520`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (NonemptyLimitOrd(b) → Π(x:Class), ((x ∈ OrdProduct(a, b)) ↔ (∃(c∈b)((x ∈ OrdProduct(a, c))))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (NonemptyLimitOrd(b) -> Pi(x:Class), ((x in OrdProduct(a, b)) <-> (exists(c in b)((x in OrdProduct(a, c))))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(lim:NonemptyLimitOrd(b)). ((((((thm_iteration_limit(On, ∅) (λ(x:Class). OrdSum(x, a))) a) b) thm_product_iterable(a, ha)) hb) lim))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-521 `thm_ordinal_product_next_subset` (Derived)

- **Identifier:** `thm_ordinal_product_next_subset` (`NBG-521`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ b) → (OrdSum(OrdProduct(a, c), a) ⊆ OrdProduct(a, b)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in b) -> (OrdSum(OrdProduct(a, c), a) c= OrdProduct(a, b)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ b)). (((((((thm_iteration_below_subset(On, ∅) (λ(x:Class). OrdSum(x, a))) a) b) c) thm_product_iterable(a, ha)) hb) hc)))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-522 `thm_ordinal_product_right_monotone` (Derived)

- **Identifier:** `thm_ordinal_product_right_monotone` (`NBG-522`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ On) → ((c ⊆ b) → (OrdProduct(a, c) ⊆ OrdProduct(a, b))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in On) -> ((c c= b) -> (OrdProduct(a, c) c= OrdProduct(a, b))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ On)). (λ(s:(c ⊆ b)). ((((((((thm_iteration_monotone(On, ∅) (λ(x:Class). OrdSum(x, a))) a) b) c) thm_product_iterable(a, ha)) hb) hc) s))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-523 `thm_ordinal_product_member` (Derived)

- **Identifier:** `thm_ordinal_product_member` (`NBG-523`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → Π(x:Class), ((x ∈ OrdProduct(a, b)) ↔ (∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d))))))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> Pi(x:Class), ((x in OrdProduct(a, b)) <-> (exists(c:Class)(exists(d:Class)(((c in b) * ((d in a) * (x = OrdSum(OrdProduct(a, c), d))))))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(x:Class). ⟨((thm_transfinite_induction((λ(b:Class). ((x ∈ OrdProduct(a, b)) → ∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d)))))))), (λ(b:Class). (λ(hb:(b ∈ On)). (λ(ih:∀(c∈b)(((x ∈ OrdProduct(a, c)) → ∃(c1:Class)(∃(d:Class)(((c1 ∈ c) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c1), d))))))))). (λ(h:(x ∈ OrdProduct(a, b))). (((let asT:Π(C:Prop), (((x ∈ ∅) → C) → (((∃(c∈b)((x ∈ OrdSum((OrdIter(∅, (λ(x:Class). OrdSum(x, a))) c), a)))) → C) → C)) = (fst(((((((thm_iteration_member(On, ∅) (λ(x:Class). OrdSum(x, a))) a) b) thm_product_iterable(a, ha)) hb) x)) h) in asT ∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d))))))) (λ(l:(x ∈ ∅)). false_elim(∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d)))))), pst_empty_no_elements(x, l)))) (λ(r:∃(c∈b)((x ∈ OrdSum((OrdIter(∅, (λ(x:Class). OrdSum(x, a))) c), a)))). ((r ∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d))))))) (λ(c:Class). (λ(hc:((c ∈ b) × (x ∈ OrdSum((OrdIter(∅, (λ(x:Class). OrdSum(x, a))) c), a)))). (((let asT:Π(C:Prop), (((x ∈ OrdProduct(a, c)) → C) → (((∃(c1∈a)((x = OrdSum(OrdProduct(a, c), c1)))) → C) → C)) = (fst((((thm_ordinal_sum_member(OrdProduct(a, c), a) ((thm_ordinal_product_is_ordinal(a, c) ha) ((thm_ordinal_member_in_on(b, c) snd(hb)) fst(hc)))) ha) x)) snd(hc)) in asT ∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d))))))) (λ(k:(x ∈ OrdProduct(a, c))). (((((ih c) fst(hc)) k) ∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d))))))) (λ(e:Class). (λ(he:∃(d:Class)(((e ∈ c) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, e), d)))))). ((he ∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d))))))) (λ(d:Class). (λ(hd:((e ∈ c) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, e), d))))). (λ(C:Prop). (λ(k:Π(x1:Class), ((∃(d1:Class)(((x1 ∈ b) × ((d1 ∈ a) × (x = OrdSum(OrdProduct(a, x1), d1)))))) → C)). ((k e) (λ(C:Prop). (λ(k:Π(x1:Class), (((e ∈ b) × ((x1 ∈ a) × (x = OrdSum(OrdProduct(a, e), x1)))) → C)). ((k d) ⟨(((thm_subset_member(c, b) ((thm_trans_member_subset(b, c) fst(snd(hb))) fst(hc))) e) fst(hd)), ⟨fst(snd(hd)), snd(snd(hd))⟩⟩)))))))))))))) (λ(t:∃(c1∈a)((x = OrdSum(OrdProduct(a, c), c1)))). ((t ∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d))))))) (λ(d:Class). (λ(hd:((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d)))). (λ(C:Prop). (λ(k:Π(x1:Class), ((∃(d1:Class)(((x1 ∈ b) × ((d1 ∈ a) × (x = OrdSum(OrdProduct(a, x1), d1)))))) → C)). ((k c) (λ(C:Prop). (λ(k:Π(x1:Class), (((c ∈ b) × ((x1 ∈ a) × (x = OrdSum(OrdProduct(a, c), x1)))) → C)). ((k d) ⟨fst(hc), ⟨fst(hd), snd(hd)⟩⟩))))))))))))))))))))) b) hb), (λ(h:∃(c:Class)(∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d))))))). ((h (x ∈ OrdProduct(a, b))) (λ(c:Class). (λ(hc:∃(d:Class)(((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d)))))). ((hc (x ∈ OrdProduct(a, b))) (λ(d:Class). (λ(hd:((c ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, c), d))))). (((thm_subset_member(OrdSum(OrdProduct(a, c), a), OrdProduct(a, b)) ((((thm_ordinal_product_next_subset(a, b) c) ha) hb) fst(hd))) x) transport(Class, (λ(k:Class). (k ∈ OrdSum(OrdProduct(a, c), a))), OrdSum(OrdProduct(a, c), d), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(OrdProduct(a, c), d)) snd(snd(hd))), ((((thm_ordinal_sum_strictly_monotone(OrdProduct(a, c), a) d) ((thm_ordinal_product_is_ordinal(a, c) ha) ((thm_ordinal_member_in_on(b, c) snd(hb)) fst(hd)))) ha) fst(snd(hd))))))))))))⟩)))))`
- **Axioms Used:** `pst_empty_no_elements, axm_regularity, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-524 `thm_ordinal_product_pair_member` (Derived)

- **Identifier:** `thm_ordinal_product_pair_member` (`NBG-524`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), Π(d:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ b) → ((d ∈ a) → (OrdSum(OrdProduct(a, c), d) ∈ OrdProduct(a, b))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), Pi(d:Class), ((a in On) -> ((b in On) -> ((c in b) -> ((d in a) -> (OrdSum(OrdProduct(a, c), d) in OrdProduct(a, b))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(d:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ b)). (λ(hd:(d ∈ a)). (snd((((thm_ordinal_product_member(a, b) ha) hb) OrdSum(OrdProduct(a, c), d))) (λ(C:Prop). (λ(k:Π(x1:Class), ((∃(d1:Class)(((x1 ∈ b) × ((d1 ∈ a) × (OrdSum(OrdProduct(a, c), d) = OrdSum(OrdProduct(a, x1), d1)))))) → C)). ((k c) (λ(C:Prop). (λ(k:Π(x1:Class), (((c ∈ b) × ((x1 ∈ a) × (OrdSum(OrdProduct(a, c), d) = OrdSum(OrdProduct(a, c), x1)))) → C)). ((k d) ⟨hc, ⟨hd, refl(OrdSum(OrdProduct(a, c), d))⟩⟩)))))))))))))))`
- **Axioms Used:** `pst_empty_no_elements, axm_regularity, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-525 `thm_ordinal_product_strictly_monotone` (Derived)

- **Identifier:** `thm_ordinal_product_strictly_monotone` (`NBG-525`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((∅ ∈ a) → ((b ∈ On) → ((c ∈ b) → (OrdProduct(a, c) ∈ OrdProduct(a, b))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((EmptySet in a) -> ((b in On) -> ((c in b) -> (OrdProduct(a, c) in OrdProduct(a, b))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(pos:(∅ ∈ a)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ b)). transport(Class, (λ(w:Class). (w ∈ OrdProduct(a, b))), OrdSum(OrdProduct(a, c), ∅), OrdProduct(a, c), thm_ordinal_sum_zero(OrdProduct(a, c), ((thm_ordinal_product_is_ordinal(a, c) ha) ((thm_ordinal_member_in_on(b, c) snd(hb)) hc))), ((((((thm_ordinal_product_pair_member(a, b) c) ∅) ha) hb) hc) pos)))))))))`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-526 `thm_ordinal_product_zero_left` (Derived)

- **Identifier:** `thm_ordinal_product_zero_left` (`NBG-526`, kind: `Derived`)
- **Statement (Unicode):** `∀(b∈On)((OrdProduct(∅, b) = ∅))`
- **Statement (ASCII):** `forall(b in On)((OrdProduct(EmptySet, b) = EmptySet))`
- **Proof Term:** `(λ(b:Class). (λ(hb:(b ∈ On)). thm_empty_set_elim(OrdProduct(∅, b), (λ(x:Class). (λ(h:(x ∈ OrdProduct(∅, b))). (((fst((((thm_ordinal_product_member(∅, b) fst(thm_on_ind)) hb) x)) h) 𝟘) (λ(c:Class). (λ(hc:∃(d:Class)(((c ∈ b) × ((d ∈ ∅) × (x = OrdSum(OrdProduct(∅, c), d)))))). ((hc 𝟘) (λ(d:Class). (λ(hd:((c ∈ b) × ((d ∈ ∅) × (x = OrdSum(OrdProduct(∅, c), d))))). pst_empty_no_elements(d, fst(snd(hd))))))))))))))`
- **Axioms Used:** `pst_empty_no_elements, axm_extensionality, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-527 `thm_zero_in_one` (Derived)

- **Identifier:** `thm_zero_in_one` (`NBG-527`, kind: `Derived`)
- **Statement (Unicode):** `(∅ ∈ set1)`
- **Statement (ASCII):** `(EmptySet in set1)`
- **Proof Term:** `thm_singleton_self_in(∅, pst_empty_set)`
- **Axioms Used:** `pst_empty_set`
- **Definitions Used:** `(none)`

### NBG-528 `thm_member_of_one` (Derived)

- **Identifier:** `thm_member_of_one` (`NBG-528`, kind: `Derived`)
- **Statement (Unicode):** `∀(x∈set1)((x = ∅))`
- **Statement (ASCII):** `forall(x in set1)((x = EmptySet))`
- **Proof Term:** `(λ(x:Class). (λ(h:(x ∈ set1)). (thm_singleton_elem_eq(∅, x) h)))`
- **Axioms Used:** `(none -- pure lambda-term)`
- **Definitions Used:** `(none)`

### NBG-529 `thm_ordinal_product_one` (Derived)

- **Identifier:** `thm_ordinal_product_one` (`NBG-529`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((OrdProduct(a, set1) = a))`
- **Statement (ASCII):** `forall(a in On)((OrdProduct(a, set1) = a))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). transport(Class, (λ(w:Class). (OrdProduct(a, w) = a)), SuccOrd(∅), set1, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) set1) SuccOrd(∅)) thm_one_is_successor_of_zero), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) OrdProduct(a, SuccOrd(∅))) OrdSum(OrdProduct(a, ∅), a)) a) ((thm_ordinal_product_successor(a, ∅) ha) fst(thm_on_ind))) transport(Class, (λ(w:Class). (OrdSum(w, a) = a)), ∅, OrdProduct(a, ∅), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdProduct(a, ∅)) ∅) thm_ordinal_product_zero(a, ha)), thm_ordinal_sum_zero_left(a, ha))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-530 `thm_ordinal_product_one_left` (Derived)

- **Identifier:** `thm_ordinal_product_one_left` (`NBG-530`, kind: `Derived`)
- **Statement (Unicode):** `∀(b∈On)((OrdProduct(set1, b) = b))`
- **Statement (ASCII):** `forall(b in On)((OrdProduct(set1, b) = b))`
- **Proof Term:** `thm_transfinite_induction((λ(b:Class). (OrdProduct(set1, b) = b)), (λ(b:Class). (λ(hb:(b ∈ On)). (λ(ih:∀(c∈b)((OrdProduct(set1, c) = c))). ((λ(value:∀(c∈b)((OrdSum(OrdProduct(set1, c), ∅) = c))). (axm_extensionality(OrdProduct(set1, b), b) (λ(x:Class). ⟨(λ(h:(x ∈ OrdProduct(set1, b))). (((fst((((thm_ordinal_product_member(set1, b) thm_one_is_ordinal) hb) x)) h) (x ∈ b)) (λ(c:Class). (λ(hc:∃(d:Class)(((c ∈ b) × ((d ∈ set1) × (x = OrdSum(OrdProduct(set1, c), d)))))). ((hc (x ∈ b)) (λ(d:Class). (λ(hd:((c ∈ b) × ((d ∈ set1) × (x = OrdSum(OrdProduct(set1, c), d))))). transport(Class, (λ(k:Class). (k ∈ b)), c, x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) c) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) OrdSum(OrdProduct(set1, c), ∅)) c) transport(Class, (λ(w:Class). (x = OrdSum(OrdProduct(set1, c), w))), d, ∅, thm_member_of_one(d, fst(snd(hd))), snd(snd(hd)))) ((value c) fst(hd)))), fst(hd))))))))), (λ(h:(x ∈ b)). (snd((((thm_ordinal_product_member(set1, b) thm_one_is_ordinal) hb) x)) (λ(C:Prop). (λ(k:Π(x1:Class), ((∃(d:Class)(((x1 ∈ b) × ((d ∈ set1) × (x = OrdSum(OrdProduct(set1, x1), d)))))) → C)). ((k x) (λ(C:Prop). (λ(k:Π(x1:Class), (((x ∈ b) × ((x1 ∈ set1) × (x = OrdSum(OrdProduct(set1, x), x1)))) → C)). ((k ∅) ⟨h, ⟨thm_zero_in_one, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(OrdProduct(set1, x), ∅)) x) ((value x) h))⟩⟩))))))))⟩))) (λ(c:Class). (λ(hc:(c ∈ b)). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) OrdSum(OrdProduct(set1, c), ∅)) OrdProduct(set1, c)) c) thm_ordinal_sum_zero(OrdProduct(set1, c), ((thm_ordinal_product_is_ordinal(set1, c) thm_one_is_ordinal) ((thm_ordinal_member_in_on(b, c) snd(hb)) hc)))) ((ih c) hc)))))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-531 `thm_ordinal_product_distributive` (Derived)

- **Identifier:** `thm_ordinal_product_distributive` (`NBG-531`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ On) → (OrdProduct(a, OrdSum(b, c)) = OrdSum(OrdProduct(a, b), OrdProduct(a, c))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in On) -> (OrdProduct(a, OrdSum(b, c)) = OrdSum(OrdProduct(a, b), OrdProduct(a, c))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (thm_transfinite_induction((λ(c:Class). (OrdProduct(a, OrdSum(b, c)) = OrdSum(OrdProduct(a, b), OrdProduct(a, c)))), (λ(c:Class). (λ(hc:(c ∈ On)). (λ(ih:∀(g∈c)((OrdProduct(a, OrdSum(b, g)) = OrdSum(OrdProduct(a, b), OrdProduct(a, g))))). ((λ(value:Π(g:Class), Π(d:Class), ((g ∈ c) → ((d ∈ a) → (OrdSum(OrdProduct(a, OrdSum(b, g)), d) = OrdSum(OrdProduct(a, b), OrdSum(OrdProduct(a, g), d)))))). (axm_extensionality(OrdProduct(a, OrdSum(b, c)), OrdSum(OrdProduct(a, b), OrdProduct(a, c))) (λ(x:Class). ⟨(λ(h:(x ∈ OrdProduct(a, OrdSum(b, c)))). (((fst((((thm_ordinal_product_member(a, OrdSum(b, c)) ha) ((thm_ordinal_sum_is_ordinal(b, c) hb) hc)) x)) h) (x ∈ OrdSum(OrdProduct(a, b), OrdProduct(a, c)))) (λ(e:Class). (λ(he:∃(d:Class)(((e ∈ OrdSum(b, c)) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, e), d)))))). ((he (x ∈ OrdSum(OrdProduct(a, b), OrdProduct(a, c)))) (λ(d:Class). (λ(hd:((e ∈ OrdSum(b, c)) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, e), d))))). (snd((((thm_ordinal_sum_member(OrdProduct(a, b), OrdProduct(a, c)) ((thm_ordinal_product_is_ordinal(a, b) ha) hb)) ((thm_ordinal_product_is_ordinal(a, c) ha) hc)) x)) (((let asT:Π(C:Prop), (((e ∈ b) → C) → (((∃(c1∈c)((e = OrdSum(b, c1)))) → C) → C)) = (fst((((thm_ordinal_sum_member(b, c) hb) hc) e)) fst(hd)) in asT ((x ∈ OrdProduct(a, b)) ∨ (∃(c1∈OrdProduct(a, c))((x = OrdSum(OrdProduct(a, b), c1)))))) (λ(k:(e ∈ b)). (λ(C:Prop). (λ(l:((x ∈ OrdProduct(a, b)) → C)). (λ(r:((∃(c1∈OrdProduct(a, c))((x = OrdSum(OrdProduct(a, b), c1)))) → C)). (l transport(Class, (λ(k1:Class). (k1 ∈ OrdProduct(a, b))), OrdSum(OrdProduct(a, e), d), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(OrdProduct(a, e), d)) snd(snd(hd))), ((((((thm_ordinal_product_pair_member(a, b) e) d) ha) hb) k) fst(snd(hd)))))))))) (λ(t:∃(c1∈c)((e = OrdSum(b, c1)))). ((t ((x ∈ OrdProduct(a, b)) ∨ (∃(c1∈OrdProduct(a, c))((x = OrdSum(OrdProduct(a, b), c1)))))) (λ(g:Class). (λ(hg:((g ∈ c) × (e = OrdSum(b, g)))). (λ(C:Prop). (λ(l:((x ∈ OrdProduct(a, b)) → C)). (λ(r:((∃(c1∈OrdProduct(a, c))((x = OrdSum(OrdProduct(a, b), c1)))) → C)). (r (λ(C:Prop). (λ(k:Π(x1:Class), (((x1 ∈ OrdProduct(a, c)) × (x = OrdSum(OrdProduct(a, b), x1))) → C)). ((k OrdSum(OrdProduct(a, g), d)) ⟨((((((thm_ordinal_product_pair_member(a, c) g) d) ha) hc) fst(hg)) fst(snd(hd))), ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) OrdSum(OrdProduct(a, OrdSum(b, g)), d)) OrdSum(OrdProduct(a, b), OrdSum(OrdProduct(a, g), d))) transport(Class, (λ(w:Class). (x = OrdSum(OrdProduct(a, w), d))), e, OrdSum(b, g), snd(hg), snd(snd(hd)))) ((((value g) d) fst(hg)) fst(snd(hd))))⟩)))))))))))))))))))), (λ(h:(x ∈ OrdSum(OrdProduct(a, b), OrdProduct(a, c)))). (((let asT:Π(C:Prop), (((x ∈ OrdProduct(a, b)) → C) → (((∃(c1∈OrdProduct(a, c))((x = OrdSum(OrdProduct(a, b), c1)))) → C) → C)) = (fst((((thm_ordinal_sum_member(OrdProduct(a, b), OrdProduct(a, c)) ((thm_ordinal_product_is_ordinal(a, b) ha) hb)) ((thm_ordinal_product_is_ordinal(a, c) ha) hc)) x)) h) in asT (x ∈ OrdProduct(a, OrdSum(b, c)))) (λ(l:(x ∈ OrdProduct(a, b))). (((thm_subset_member(OrdProduct(a, b), OrdProduct(a, OrdSum(b, c))) (((((thm_ordinal_product_right_monotone(a, OrdSum(b, c)) b) ha) ((thm_ordinal_sum_is_ordinal(b, c) hb) hc)) hb) ((thm_ordinal_sum_left_subset(b, c) hb) hc))) x) l))) (λ(t:∃(c1∈OrdProduct(a, c))((x = OrdSum(OrdProduct(a, b), c1)))). ((t (x ∈ OrdProduct(a, OrdSum(b, c)))) (λ(e:Class). (λ(he:((e ∈ OrdProduct(a, c)) × (x = OrdSum(OrdProduct(a, b), e)))). (((fst((((thm_ordinal_product_member(a, c) ha) hc) e)) fst(he)) (x ∈ OrdProduct(a, OrdSum(b, c)))) (λ(g:Class). (λ(hg:∃(d:Class)(((g ∈ c) × ((d ∈ a) × (e = OrdSum(OrdProduct(a, g), d)))))). ((hg (x ∈ OrdProduct(a, OrdSum(b, c)))) (λ(d:Class). (λ(hd:((g ∈ c) × ((d ∈ a) × (e = OrdSum(OrdProduct(a, g), d))))). transport(Class, (λ(k:Class). (k ∈ OrdProduct(a, OrdSum(b, c)))), OrdSum(OrdProduct(a, OrdSum(b, g)), d), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(OrdProduct(a, OrdSum(b, g)), d)) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) OrdSum(OrdProduct(a, b), OrdSum(OrdProduct(a, g), d))) OrdSum(OrdProduct(a, OrdSum(b, g)), d)) transport(Class, (λ(w:Class). (x = OrdSum(OrdProduct(a, b), w))), e, OrdSum(OrdProduct(a, g), d), snd(snd(hd)), snd(he))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(OrdProduct(a, OrdSum(b, g)), d)) OrdSum(OrdProduct(a, b), OrdSum(OrdProduct(a, g), d))) ((((value g) d) fst(hd)) fst(snd(hd)))))), ((((((thm_ordinal_product_pair_member(a, OrdSum(b, c)) OrdSum(b, g)) d) ha) ((thm_ordinal_sum_is_ordinal(b, c) hb) hc)) ((((thm_ordinal_sum_strictly_monotone(b, c) g) hb) hc) fst(hd))) fst(snd(hd))))))))))))))))⟩))) (λ(g:Class). (λ(d:Class). (λ(hg:(g ∈ c)). (λ(hd:(d ∈ a)). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) OrdSum(OrdProduct(a, OrdSum(b, g)), d)) OrdSum(OrdSum(OrdProduct(a, b), OrdProduct(a, g)), d)) OrdSum(OrdProduct(a, b), OrdSum(OrdProduct(a, g), d))) transport(Class, (λ(w:Class). (OrdSum(OrdProduct(a, OrdSum(b, g)), d) = OrdSum(w, d))), OrdProduct(a, OrdSum(b, g)), OrdSum(OrdProduct(a, b), OrdProduct(a, g)), ((ih g) hg), refl(OrdSum(OrdProduct(a, OrdSum(b, g)), d)))) ((((thm_ordinal_sum_associative(OrdProduct(a, b), OrdProduct(a, g)) d) ((thm_ordinal_product_is_ordinal(a, b) ha) hb)) ((thm_ordinal_product_is_ordinal(a, g) ha) ((thm_ordinal_member_in_on(c, g) snd(hc)) hg))) ((thm_ordinal_member_in_on(a, d) snd(ha)) hd)))))))))))) c))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-532 `thm_ordinal_product_associative` (Derived)

- **Identifier:** `thm_ordinal_product_associative` (`NBG-532`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ On) → (OrdProduct(OrdProduct(a, b), c) = OrdProduct(a, OrdProduct(b, c))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in On) -> (OrdProduct(OrdProduct(a, b), c) = OrdProduct(a, OrdProduct(b, c))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (thm_transfinite_induction((λ(c:Class). (OrdProduct(OrdProduct(a, b), c) = OrdProduct(a, OrdProduct(b, c)))), (λ(c:Class). (λ(hc:(c ∈ On)). (λ(ih:∀(e∈c)((OrdProduct(OrdProduct(a, b), e) = OrdProduct(a, OrdProduct(b, e))))). ((λ(value:Π(e:Class), Π(g:Class), Π(d:Class), ((e ∈ c) → ((g ∈ b) → ((d ∈ a) → (OrdSum(OrdProduct(OrdProduct(a, b), e), OrdSum(OrdProduct(a, g), d)) = OrdSum(OrdProduct(a, OrdSum(OrdProduct(b, e), g)), d)))))). (axm_extensionality(OrdProduct(OrdProduct(a, b), c), OrdProduct(a, OrdProduct(b, c))) (λ(x:Class). ⟨(λ(h:(x ∈ OrdProduct(OrdProduct(a, b), c))). (((fst((((thm_ordinal_product_member(OrdProduct(a, b), c) ((thm_ordinal_product_is_ordinal(a, b) ha) hb)) hc) x)) h) (x ∈ OrdProduct(a, OrdProduct(b, c)))) (λ(e:Class). (λ(he:∃(d:Class)(((e ∈ c) × ((d ∈ OrdProduct(a, b)) × (x = OrdSum(OrdProduct(OrdProduct(a, b), e), d)))))). ((he (x ∈ OrdProduct(a, OrdProduct(b, c)))) (λ(f:Class). (λ(hf:((e ∈ c) × ((f ∈ OrdProduct(a, b)) × (x = OrdSum(OrdProduct(OrdProduct(a, b), e), f))))). (((fst((((thm_ordinal_product_member(a, b) ha) hb) f)) fst(snd(hf))) (x ∈ OrdProduct(a, OrdProduct(b, c)))) (λ(g:Class). (λ(hg:∃(d:Class)(((g ∈ b) × ((d ∈ a) × (f = OrdSum(OrdProduct(a, g), d)))))). ((hg (x ∈ OrdProduct(a, OrdProduct(b, c)))) (λ(d:Class). (λ(hd:((g ∈ b) × ((d ∈ a) × (f = OrdSum(OrdProduct(a, g), d))))). transport(Class, (λ(k:Class). (k ∈ OrdProduct(a, OrdProduct(b, c)))), OrdSum(OrdProduct(a, OrdSum(OrdProduct(b, e), g)), d), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(OrdProduct(a, OrdSum(OrdProduct(b, e), g)), d)) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) OrdSum(OrdProduct(OrdProduct(a, b), e), OrdSum(OrdProduct(a, g), d))) OrdSum(OrdProduct(a, OrdSum(OrdProduct(b, e), g)), d)) transport(Class, (λ(w:Class). (x = OrdSum(OrdProduct(OrdProduct(a, b), e), w))), f, OrdSum(OrdProduct(a, g), d), snd(snd(hd)), snd(snd(hf)))) ((((((value e) g) d) fst(hf)) fst(hd)) fst(snd(hd))))), ((((((thm_ordinal_product_pair_member(a, OrdProduct(b, c)) OrdSum(OrdProduct(b, e), g)) d) ha) ((thm_ordinal_product_is_ordinal(b, c) hb) hc)) ((((((thm_ordinal_product_pair_member(b, c) e) g) hb) hc) fst(hf)) fst(hd))) fst(snd(hd))))))))))))))))), (λ(h:(x ∈ OrdProduct(a, OrdProduct(b, c)))). (((fst((((thm_ordinal_product_member(a, OrdProduct(b, c)) ha) ((thm_ordinal_product_is_ordinal(b, c) hb) hc)) x)) h) (x ∈ OrdProduct(OrdProduct(a, b), c))) (λ(f:Class). (λ(hf:∃(d:Class)(((f ∈ OrdProduct(b, c)) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, f), d)))))). ((hf (x ∈ OrdProduct(OrdProduct(a, b), c))) (λ(d:Class). (λ(hd:((f ∈ OrdProduct(b, c)) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, f), d))))). (((fst((((thm_ordinal_product_member(b, c) hb) hc) f)) fst(hd)) (x ∈ OrdProduct(OrdProduct(a, b), c))) (λ(e:Class). (λ(he:∃(d:Class)(((e ∈ c) × ((d ∈ b) × (f = OrdSum(OrdProduct(b, e), d)))))). ((he (x ∈ OrdProduct(OrdProduct(a, b), c))) (λ(g:Class). (λ(hg:((e ∈ c) × ((g ∈ b) × (f = OrdSum(OrdProduct(b, e), g))))). transport(Class, (λ(k:Class). (k ∈ OrdProduct(OrdProduct(a, b), c))), OrdSum(OrdProduct(OrdProduct(a, b), e), OrdSum(OrdProduct(a, g), d)), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(OrdProduct(OrdProduct(a, b), e), OrdSum(OrdProduct(a, g), d))) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) OrdSum(OrdProduct(a, OrdSum(OrdProduct(b, e), g)), d)) OrdSum(OrdProduct(OrdProduct(a, b), e), OrdSum(OrdProduct(a, g), d))) transport(Class, (λ(w:Class). (x = OrdSum(OrdProduct(a, w), d))), f, OrdSum(OrdProduct(b, e), g), snd(snd(hg)), snd(snd(hd)))) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(OrdProduct(OrdProduct(a, b), e), OrdSum(OrdProduct(a, g), d))) OrdSum(OrdProduct(a, OrdSum(OrdProduct(b, e), g)), d)) ((((((value e) g) d) fst(hg)) fst(snd(hg))) fst(snd(hd)))))), ((((((thm_ordinal_product_pair_member(OrdProduct(a, b), c) e) OrdSum(OrdProduct(a, g), d)) ((thm_ordinal_product_is_ordinal(a, b) ha) hb)) hc) fst(hg)) ((((((thm_ordinal_product_pair_member(a, b) g) d) ha) hb) fst(snd(hg))) fst(snd(hd))))))))))))))))))⟩))) (λ(e:Class). (λ(g:Class). (λ(d:Class). (λ(he:(e ∈ c)). (λ(hg:(g ∈ b)). (λ(hd:(d ∈ a)). (((λ(oe:(e ∈ On)). (λ(og:(g ∈ On)). ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) OrdSum(OrdProduct(OrdProduct(a, b), e), OrdSum(OrdProduct(a, g), d))) OrdSum(OrdSum(OrdProduct(a, OrdProduct(b, e)), OrdProduct(a, g)), d)) OrdSum(OrdProduct(a, OrdSum(OrdProduct(b, e), g)), d)) transport(Class, (λ(w:Class). (OrdSum(w, OrdSum(OrdProduct(a, g), d)) = OrdSum(OrdSum(OrdProduct(a, OrdProduct(b, e)), OrdProduct(a, g)), d))), OrdProduct(a, OrdProduct(b, e)), OrdProduct(OrdProduct(a, b), e), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdProduct(OrdProduct(a, b), e)) OrdProduct(a, OrdProduct(b, e))) ((ih e) he)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(OrdSum(OrdProduct(a, OrdProduct(b, e)), OrdProduct(a, g)), d)) OrdSum(OrdProduct(a, OrdProduct(b, e)), OrdSum(OrdProduct(a, g), d))) ((((thm_ordinal_sum_associative(OrdProduct(a, OrdProduct(b, e)), OrdProduct(a, g)) d) ((thm_ordinal_product_is_ordinal(a, OrdProduct(b, e)) ha) ((thm_ordinal_product_is_ordinal(b, e) hb) oe))) ((thm_ordinal_product_is_ordinal(a, g) ha) og)) ((thm_ordinal_member_in_on(a, d) snd(ha)) hd))))) transport(Class, (λ(w:Class). (OrdSum(w, d) = OrdSum(OrdProduct(a, OrdSum(OrdProduct(b, e), g)), d))), OrdProduct(a, OrdSum(OrdProduct(b, e), g)), OrdSum(OrdProduct(a, OrdProduct(b, e)), OrdProduct(a, g)), ((((thm_ordinal_product_distributive(a, OrdProduct(b, e)) g) ha) ((thm_ordinal_product_is_ordinal(b, e) hb) oe)) og), refl(OrdSum(OrdProduct(a, OrdSum(OrdProduct(b, e), g)), d)))))) ((thm_ordinal_member_in_on(c, e) snd(hc)) he)) ((thm_ordinal_member_in_on(b, g) snd(hb)) hg))))))))))))) c))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-533 `thm_ordinal_product_right_subset` (Derived)

- **Identifier:** `thm_ordinal_product_right_subset` (`NBG-533`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((∅ ∈ a) → ((b ∈ On) → (b ⊆ OrdProduct(a, b)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((EmptySet in a) -> ((b in On) -> (b c= OrdProduct(a, b)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(pos:(∅ ∈ a)). (thm_transfinite_induction((λ(b:Class). (b ⊆ OrdProduct(a, b))), (λ(b:Class). (λ(hb:(b ∈ On)). (λ(ih:∀(c∈b)((c ⊆ OrdProduct(a, c)))). let asT:(b ⊆ OrdProduct(a, b)) = (λ(x:Class). (λ(hx:(x ∈ b)). (((((thm_ordinal_subset_then_member(x, OrdProduct(a, x)) OrdProduct(a, b)) ((thm_ordinal_member_in_on(b, x) snd(hb)) hx)) ((thm_ordinal_product_is_ordinal(a, b) ha) hb)) ((ih x) hx)) (((((thm_ordinal_product_strictly_monotone(a, b) x) ha) pos) hb) hx)))) in asT)))) b)))))`
- **Axioms Used:** `axm_regularity, pst_dneg_elim, axm_extensionality, axm_tarski_universes, axm_pair_set, axm_heredity, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-534 `thm_ordinal_division` (Derived)

- **Identifier:** `thm_ordinal_division` (`NBG-534`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((∅ ∈ a) → ((b ∈ On) → ∃(c:Class)(∃(d:Class)(((c ∈ On) × ((d ∈ a) × (b = OrdSum(OrdProduct(a, c), d)))))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((EmptySet in a) -> ((b in On) -> exists(c:Class)(exists(d:Class)(((c in On) * ((d in a) * (b = OrdSum(OrdProduct(a, c), d)))))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(pos:(∅ ∈ a)). (λ(hb:(b ∈ On)). (((fst((((thm_ordinal_product_member(a, SuccOrd(b)) ha) thm_successor_is_ordinal(b, hb)) b)) (((((thm_ordinal_subset_then_member(b, OrdProduct(a, b)) OrdProduct(a, SuccOrd(b))) hb) ((thm_ordinal_product_is_ordinal(a, SuccOrd(b)) ha) thm_successor_is_ordinal(b, hb))) (((thm_ordinal_product_right_subset(a, b) ha) pos) hb)) (((((thm_ordinal_product_strictly_monotone(a, SuccOrd(b)) b) ha) pos) thm_successor_is_ordinal(b, hb)) thm_member_of_successor(b, fst(hb))))) ∃(c:Class)(∃(d:Class)(((c ∈ On) × ((d ∈ a) × (b = OrdSum(OrdProduct(a, c), d))))))) (λ(c:Class). (λ(hc:∃(d:Class)(((c ∈ SuccOrd(b)) × ((d ∈ a) × (b = OrdSum(OrdProduct(a, c), d)))))). ((hc ∃(c:Class)(∃(d:Class)(((c ∈ On) × ((d ∈ a) × (b = OrdSum(OrdProduct(a, c), d))))))) (λ(d:Class). (λ(hd:((c ∈ SuccOrd(b)) × ((d ∈ a) × (b = OrdSum(OrdProduct(a, c), d))))). (λ(C:Prop). (λ(k:Π(x:Class), ((∃(d:Class)(((x ∈ On) × ((d ∈ a) × (b = OrdSum(OrdProduct(a, x), d)))))) → C)). ((k c) (λ(C:Prop). (λ(k:Π(x:Class), (((c ∈ On) × ((x ∈ a) × (b = OrdSum(OrdProduct(a, c), x)))) → C)). ((k d) ⟨((thm_ordinal_member_in_on(SuccOrd(b), c) snd(thm_successor_is_ordinal(b, hb))) fst(hd)), snd(hd)⟩)))))))))))))))))`
- **Axioms Used:** `pst_empty_no_elements, axm_regularity, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-535 `thm_product_in_omega` (Derived)

- **Identifier:** `thm_product_in_omega` (`NBG-535`, kind: `Derived`)
- **Statement (Unicode):** `Π(m:Class), Π(n:Class), ((m ∈ ω) → ((n ∈ ω) → (OrdProduct(m, n) ∈ ω)))`
- **Statement (ASCII):** `Pi(m:Class), Pi(n:Class), ((m in omega) -> ((n in omega) -> (OrdProduct(m, n) in omega)))`
- **Proof Term:** `(λ(m:Class). (λ(n:Class). (λ(hm:(m ∈ ω)). ((thm_omega_induction((λ(n:Class). (OrdProduct(m, n) ∈ ω)), transport(Class, (λ(k:Class). (k ∈ ω)), ∅, OrdProduct(m, ∅), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdProduct(m, ∅)) ∅) thm_ordinal_product_zero(m, ((thm_ordinal_member_in_on(ω, m) snd(thm_omega_in_on)) hm))), thm_emptyset_in_omega)) (λ(n:Class). (λ(hn:(n ∈ ω)). (λ(ih:(OrdProduct(m, n) ∈ ω)). transport(Class, (λ(k:Class). (k ∈ ω)), OrdSum(OrdProduct(m, n), m), OrdProduct(m, SuccOrd(n)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdProduct(m, SuccOrd(n))) OrdSum(OrdProduct(m, n), m)) ((thm_ordinal_product_successor(m, n) ((thm_ordinal_member_in_on(ω, m) snd(thm_omega_in_on)) hm)) ((thm_ordinal_member_in_on(ω, n) snd(thm_omega_in_on)) hn))), ((thm_sum_in_omega(OrdProduct(m, n), m) ih) hm)))))) n))))`
- **Axioms Used:** `pst_empty_set, pst_ind_elim, pst_ind_intro, axm_extensionality, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind`
- **Definitions Used:** `(none)`

### NBG-536 `thm_finite_times_omega` (Derived)

- **Identifier:** `thm_finite_times_omega` (`NBG-536`, kind: `Derived`)
- **Statement (Unicode):** `∀(m∈ω)(((∅ ∈ m) → (OrdProduct(m, ω) = ω)))`
- **Statement (ASCII):** `forall(m in omega)(((EmptySet in m) -> (OrdProduct(m, omega) = omega)))`
- **Proof Term:** `(λ(m:Class). (λ(hm:(m ∈ ω)). (λ(pos:(∅ ∈ m)). ((λ(om:(m ∈ On)). (thm_subset_antisym(OrdProduct(m, ω), ω) ⟨let asT:(OrdProduct(m, ω) ⊆ ω) = (λ(x:Class). (λ(hx:(x ∈ OrdProduct(m, ω))). (((fst((((thm_ordinal_product_member(m, ω) om) thm_omega_in_on) x)) hx) (x ∈ ω)) (λ(c:Class). (λ(hc:∃(d:Class)(((c ∈ ω) × ((d ∈ m) × (x = OrdSum(OrdProduct(m, c), d)))))). ((hc (x ∈ ω)) (λ(d:Class). (λ(hd:((c ∈ ω) × ((d ∈ m) × (x = OrdSum(OrdProduct(m, c), d))))). transport(Class, (λ(k:Class). (k ∈ ω)), OrdSum(OrdProduct(m, c), d), x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) OrdSum(OrdProduct(m, c), d)) snd(snd(hd))), ((thm_sum_in_omega(OrdProduct(m, c), d) ((thm_product_in_omega(m, c) hm) fst(hd))) (((thm_subset_member(m, ω) ((thm_trans_member_subset(ω, m) thm_tr_omega) hm)) d) fst(snd(hd))))))))))))) in asT, (((thm_ordinal_product_right_subset(m, ω) om) pos) thm_omega_in_on)⟩)) ((thm_ordinal_member_in_on(ω, m) snd(thm_omega_in_on)) hm)))))`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-537 `thm_ordinal_product_not_commutative` (Derived)

- **Identifier:** `thm_ordinal_product_not_commutative` (`NBG-537`, kind: `Derived`)
- **Statement (Unicode):** `((OrdProduct(SuccOrd(set1), ω) = OrdProduct(ω, SuccOrd(set1))) → 𝟘)`
- **Statement (ASCII):** `((OrdProduct(SuccOrd(set1), omega) = OrdProduct(omega, SuccOrd(set1))) -> Void)`
- **Proof Term:** `(λ(e:(OrdProduct(SuccOrd(set1), ω) = OrdProduct(ω, SuccOrd(set1)))). thm_no_class_in_itself(ω, transport(Class, (λ(w:Class). (ω ∈ w)), OrdProduct(ω, SuccOrd(set1)), ω, ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) OrdProduct(ω, SuccOrd(set1))) OrdProduct(SuccOrd(set1), ω)) ω) ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdProduct(SuccOrd(set1), ω)) OrdProduct(ω, SuccOrd(set1))) e)) (thm_finite_times_omega(SuccOrd(set1), thm_successor_in_omega(set1, thm_one_in_omega)) (thm_member_in_successor(∅, set1) thm_zero_in_one))), transport(Class, (λ(w:Class). (w ∈ OrdProduct(ω, SuccOrd(set1)))), OrdProduct(ω, set1), ω, thm_ordinal_product_one(ω, thm_omega_in_on), (((((thm_ordinal_product_strictly_monotone(ω, SuccOrd(set1)) set1) thm_omega_in_on) thm_emptyset_in_omega) thm_successor_is_ordinal(set1, thm_one_is_ordinal)) thm_member_of_successor(set1, fst(thm_one_is_ordinal)))))))`
- **Axioms Used:** `axm_regularity, axm_extensionality, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord, axm_omega_set, pst_omega_elements_trans, pst_omega_trans_from_ind, pst_ind_intro, pst_ind_elim`
- **Definitions Used:** `(none)`

### NBG-538 `thm_power_iterable` (Derived)

- **Identifier:** `thm_power_iterable` (`NBG-538`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((set(a) × ((Π(a1:Class), Π(k:Class), ((a1 ∈ On) → (set(k) → ((k ⊆ On) → ((a1 ∪ ⋃(k)) ∈ On))))) × ((Π(U:Class), (universe(U) → ((a ∈ U) → (set1 ∈ (U ∩ On))))) × (Π(U:Class), Π(x:Class), (universe(U) → ((a ∈ U) → ((x ∈ (U ∩ On)) → (OrdProduct(x, a) ∈ (U ∩ On))))))))))`
- **Statement (ASCII):** `forall(a in On)((set(a) * ((Pi(a1:Class), Pi(k:Class), ((a1 in On) -> (set(k) -> ((k c= On) -> ((a1 u+ Union(k)) in On))))) * ((Pi(U:Class), (universe(U) -> ((a in U) -> (set1 in (U n* On))))) * (Pi(U:Class), Pi(x:Class), (universe(U) -> ((a in U) -> ((x in (U n* On)) -> (OrdProduct(x, a) in (U n* On))))))))))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). ⟨fst(ha), ⟨thm_ordinals_closed_under_unions, ⟨(λ(U:Class). (λ(uu:universe(U)). (λ(hp:(a ∈ U)). let asT:(set1 ∈ (U ∩ On)) = ⟨((thm_universe_singleton_closed(U, ∅) thm_universe_preuniverse(U, uu)) ((thm_universe_emptyset(U, a) thm_universe_preuniverse(U, uu)) hp)), thm_one_is_ordinal⟩ in asT))), (λ(U:Class). (λ(x:Class). (λ(uu:universe(U)). (λ(hp:(a ∈ U)). (λ(hx:(x ∈ (U ∩ On))). ((((thm_ordinal_product_in_universe(U, x) a) uu) hx) let asT:(a ∈ (U ∩ On)) = ⟨hp, ha⟩ in asT))))))⟩⟩⟩))`
- **Axioms Used:** `axm_union_set, axm_heredity, axm_pair_set, pst_empty_no_elements, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, pst_empty_set, pst_empty_ord, axm_regularity, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice`
- **Definitions Used:** `(none)`

### NBG-539 `thm_ordinal_power_is_ordinal` (Derived)

- **Identifier:** `thm_ordinal_power_is_ordinal` (`NBG-539`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (OrdPower(a, b) ∈ On)))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (OrdPower(a, b) in On)))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (((((thm_iteration_in_class(On, set1) (λ(x:Class). OrdProduct(x, a))) a) b) thm_power_iterable(a, ha)) hb)))))`
- **Axioms Used:** `axm_tarski_universes, axm_pair_set, axm_extensionality, axm_regularity, axm_heredity, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, pst_dneg_elim, axm_global_choice, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-540 `thm_ordinal_power_zero` (Derived)

- **Identifier:** `thm_ordinal_power_zero` (`NBG-540`, kind: `Derived`)
- **Statement (Unicode):** `∀(a∈On)((OrdPower(a, ∅) = set1))`
- **Statement (ASCII):** `forall(a in On)((OrdPower(a, EmptySet) = set1))`
- **Proof Term:** `(λ(a:Class). (λ(ha:(a ∈ On)). (((thm_iteration_zero(On, set1) (λ(x:Class). OrdProduct(x, a))) a) thm_power_iterable(a, ha))))`
- **Axioms Used:** `axm_extensionality, pst_empty_no_elements, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-541 `thm_ordinal_power_positive` (Derived)

- **Identifier:** `thm_ordinal_power_positive` (`NBG-541`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (∅ ∈ OrdPower(a, b))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (EmptySet in OrdPower(a, b))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (((thm_subset_member(set1, OrdPower(a, b)) (((((thm_iteration_start_subset(On, set1) (λ(x:Class). OrdProduct(x, a))) a) b) thm_power_iterable(a, ha)) hb)) ∅) thm_zero_in_one)))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-542 `thm_ordinal_product_left_subset` (Derived)

- **Identifier:** `thm_ordinal_product_left_subset` (`NBG-542`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → ((∅ ∈ b) → (a ⊆ OrdProduct(a, b)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> ((EmptySet in b) -> (a c= OrdProduct(a, b)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(pos:(∅ ∈ b)). let asT:(a ⊆ OrdProduct(a, b)) = (λ(x:Class). (λ(hx:(x ∈ a)). (snd((((thm_ordinal_product_member(a, b) ha) hb) x)) (λ(C:Prop). (λ(k:Π(x1:Class), ((∃(d:Class)(((x1 ∈ b) × ((d ∈ a) × (x = OrdSum(OrdProduct(a, x1), d)))))) → C)). ((k ∅) (λ(C:Prop). (λ(k:Π(x1:Class), (((∅ ∈ b) × ((x1 ∈ a) × (x = OrdSum(OrdProduct(a, ∅), x1)))) → C)). ((k x) ⟨pos, ⟨hx, transport(Class, (λ(w:Class). (x = OrdSum(w, x))), ∅, OrdProduct(a, ∅), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdProduct(a, ∅)) ∅) thm_ordinal_product_zero(a, ha)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdSum(∅, x)) x) thm_ordinal_sum_zero_left(x, ((thm_ordinal_member_in_on(a, x) snd(ha)) hx))))⟩⟩))))))))) in asT)))))`
- **Axioms Used:** `pst_empty_no_elements, axm_regularity, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-543 `thm_ordinal_power_successor` (Derived)

- **Identifier:** `thm_ordinal_power_successor` (`NBG-543`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((∅ ∈ a) → ((b ∈ On) → (OrdPower(a, SuccOrd(b)) = OrdProduct(OrdPower(a, b), a)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((EmptySet in a) -> ((b in On) -> (OrdPower(a, SuccOrd(b)) = OrdProduct(OrdPower(a, b), a)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(pos:(∅ ∈ a)). (λ(hb:(b ∈ On)). ((((((thm_iteration_successor(On, set1) (λ(x:Class). OrdProduct(x, a))) a) b) thm_power_iterable(a, ha)) hb) (((thm_ordinal_product_left_subset(OrdPower(a, b), a) ((thm_ordinal_power_is_ordinal(a, b) ha) hb)) ha) pos)))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-544 `thm_ordinal_power_limit` (Derived)

- **Identifier:** `thm_ordinal_power_limit` (`NBG-544`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → (NonemptyLimitOrd(b) → Π(x:Class), ((x ∈ OrdPower(a, b)) ↔ (∃(c∈b)((x ∈ OrdPower(a, c))))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> (NonemptyLimitOrd(b) -> Pi(x:Class), ((x in OrdPower(a, b)) <-> (exists(c in b)((x in OrdPower(a, c))))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(lim:NonemptyLimitOrd(b)). ((((((thm_iteration_limit(On, set1) (λ(x:Class). OrdProduct(x, a))) a) b) thm_power_iterable(a, ha)) hb) lim))))))`
- **Axioms Used:** `pst_dneg_elim, axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-545 `thm_ordinal_power_next_subset` (Derived)

- **Identifier:** `thm_ordinal_power_next_subset` (`NBG-545`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ b) → (OrdProduct(OrdPower(a, c), a) ⊆ OrdPower(a, b)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in b) -> (OrdProduct(OrdPower(a, c), a) c= OrdPower(a, b)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ b)). (((((((thm_iteration_below_subset(On, set1) (λ(x:Class). OrdProduct(x, a))) a) b) c) thm_power_iterable(a, ha)) hb) hc)))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-546 `thm_ordinal_power_right_monotone` (Derived)

- **Identifier:** `thm_ordinal_power_right_monotone` (`NBG-546`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ On) → ((c ⊆ b) → (OrdPower(a, c) ⊆ OrdPower(a, b))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in On) -> ((c c= b) -> (OrdPower(a, c) c= OrdPower(a, b))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ On)). (λ(s:(c ⊆ b)). ((((((((thm_iteration_monotone(On, set1) (λ(x:Class). OrdProduct(x, a))) a) b) c) thm_power_iterable(a, ha)) hb) hc) s))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-547 `thm_ordinal_power_strictly_monotone` (Derived)

- **Identifier:** `thm_ordinal_power_strictly_monotone` (`NBG-547`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((set1 ∈ a) → ((b ∈ On) → ((c ∈ b) → (OrdPower(a, c) ∈ OrdPower(a, b))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((set1 in a) -> ((b in On) -> ((c in b) -> (OrdPower(a, c) in OrdPower(a, b))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(one:(set1 ∈ a)). (λ(hb:(b ∈ On)). (λ(hc:(c ∈ b)). ((λ(op:(OrdPower(a, c) ∈ On)). (((thm_subset_member(OrdProduct(OrdPower(a, c), a), OrdPower(a, b)) ((((thm_ordinal_power_next_subset(a, b) c) ha) hb) hc)) OrdPower(a, c)) transport(Class, (λ(w:Class). (w ∈ OrdProduct(OrdPower(a, c), a))), OrdProduct(OrdPower(a, c), set1), OrdPower(a, c), thm_ordinal_product_one(OrdPower(a, c), op), (((((thm_ordinal_product_strictly_monotone(OrdPower(a, c), a) set1) op) ((thm_ordinal_power_positive(a, c) ha) ((thm_ordinal_member_in_on(b, c) snd(hb)) hc))) ha) one)))) ((thm_ordinal_power_is_ordinal(a, c) ha) ((thm_ordinal_member_in_on(b, c) snd(hb)) hc))))))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-548 `thm_ordinal_power_member` (Derived)

- **Identifier:** `thm_ordinal_power_member` (`NBG-548`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), ((a ∈ On) → ((b ∈ On) → Π(x:Class), ((x ∈ OrdPower(a, b)) ↔ ((x ∈ set1) ∨ (∃(c∈b)((x ∈ OrdProduct(OrdPower(a, c), a))))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), ((a in On) -> ((b in On) -> Pi(x:Class), ((x in OrdPower(a, b)) <-> ((x in set1) \/ (exists(c in b)((x in OrdProduct(OrdPower(a, c), a))))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (λ(x:Class). ((((((thm_iteration_member(On, set1) (λ(x:Class). OrdProduct(x, a))) a) b) thm_power_iterable(a, ha)) hb) x))))))`
- **Axioms Used:** `axm_extensionality, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_regularity, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-549 `thm_ordinal_power_of_sum` (Derived)

- **Identifier:** `thm_ordinal_power_of_sum` (`NBG-549`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ On) → (OrdPower(a, OrdSum(b, c)) = OrdProduct(OrdPower(a, b), OrdPower(a, c))))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in On) -> (OrdPower(a, OrdSum(b, c)) = OrdProduct(OrdPower(a, b), OrdPower(a, c))))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (thm_transfinite_induction((λ(c:Class). (OrdPower(a, OrdSum(b, c)) = OrdProduct(OrdPower(a, b), OrdPower(a, c)))), (λ(c:Class). (λ(hc:(c ∈ On)). (λ(ih:∀(d∈c)((OrdPower(a, OrdSum(b, d)) = OrdProduct(OrdPower(a, b), OrdPower(a, d))))). (((((λ(op:(OrdPower(a, b) ∈ On)). (λ(oq:(OrdPower(a, c) ∈ On)). (λ(os:(OrdSum(b, c) ∈ On)). (λ(value:∀(d∈c)((OrdProduct(OrdPower(a, OrdSum(b, d)), a) = OrdProduct(OrdPower(a, b), OrdProduct(OrdPower(a, d), a))))). (axm_extensionality(OrdPower(a, OrdSum(b, c)), OrdProduct(OrdPower(a, b), OrdPower(a, c))) (λ(x:Class). ⟨(λ(h:(x ∈ OrdPower(a, OrdSum(b, c)))). ((λ(low:((x ∈ OrdPower(a, b)) → (x ∈ OrdProduct(OrdPower(a, b), OrdPower(a, c))))). (((let asT:Π(C:Prop), (((x ∈ set1) → C) → (((∃(c1∈OrdSum(b, c))((x ∈ OrdProduct(OrdPower(a, c1), a)))) → C) → C)) = (fst((((thm_ordinal_power_member(a, OrdSum(b, c)) ha) os) x)) h) in asT (x ∈ OrdProduct(OrdPower(a, b), OrdPower(a, c)))) (λ(l:(x ∈ set1)). (low (((thm_subset_member(set1, OrdPower(a, b)) (((((thm_iteration_start_subset(On, set1) (λ(x:Class). OrdProduct(x, a))) a) b) thm_power_iterable(a, ha)) hb)) x) l)))) (λ(t:∃(c1∈OrdSum(b, c))((x ∈ OrdProduct(OrdPower(a, c1), a)))). ((t (x ∈ OrdProduct(OrdPower(a, b), OrdPower(a, c)))) (λ(e:Class). (λ(he:((e ∈ OrdSum(b, c)) × (x ∈ OrdProduct(OrdPower(a, e), a)))). (((let asT:Π(C:Prop), (((e ∈ b) → C) → (((∃(c1∈c)((e = OrdSum(b, c1)))) → C) → C)) = (fst((((thm_ordinal_sum_member(b, c) hb) hc) e)) fst(he)) in asT (x ∈ OrdProduct(OrdPower(a, b), OrdPower(a, c)))) (λ(k:(e ∈ b)). (low (((thm_subset_member(OrdProduct(OrdPower(a, e), a), OrdPower(a, b)) ((((thm_ordinal_power_next_subset(a, b) e) ha) hb) k)) x) snd(he))))) (λ(u:∃(c1∈c)((e = OrdSum(b, c1)))). ((u (x ∈ OrdProduct(OrdPower(a, b), OrdPower(a, c)))) (λ(d:Class). (λ(hd:((d ∈ c) × (e = OrdSum(b, d)))). ((λ(od:(d ∈ On)). (((thm_subset_member(OrdProduct(OrdPower(a, b), OrdProduct(OrdPower(a, d), a)), OrdProduct(OrdPower(a, b), OrdPower(a, c))) (((((thm_ordinal_product_right_monotone(OrdPower(a, b), OrdPower(a, c)) OrdProduct(OrdPower(a, d), a)) op) oq) ((thm_ordinal_product_is_ordinal(OrdPower(a, d), a) ((thm_ordinal_power_is_ordinal(a, d) ha) od)) ha)) ((((thm_ordinal_power_next_subset(a, c) d) ha) hc) fst(hd)))) x) transport(Class, (λ(w:Class). (x ∈ w)), OrdProduct(OrdPower(a, OrdSum(b, d)), a), OrdProduct(OrdPower(a, b), OrdProduct(OrdPower(a, d), a)), ((value d) fst(hd)), transport(Class, (λ(w:Class). (x ∈ OrdProduct(OrdPower(a, w), a))), e, OrdSum(b, d), snd(hd), snd(he))))) ((thm_ordinal_member_in_on(c, d) snd(hc)) fst(hd)))))))))))))) (λ(l:(x ∈ OrdPower(a, b))). (((thm_subset_member(OrdPower(a, b), OrdProduct(OrdPower(a, b), OrdPower(a, c))) (((thm_ordinal_product_left_subset(OrdPower(a, b), OrdPower(a, c)) op) oq) ((thm_ordinal_power_positive(a, c) ha) hc))) x) l)))), (λ(h:(x ∈ OrdProduct(OrdPower(a, b), OrdPower(a, c)))). (((fst((((thm_ordinal_product_member(OrdPower(a, b), OrdPower(a, c)) op) oq) x)) h) (x ∈ OrdPower(a, OrdSum(b, c)))) (λ(e:Class). (λ(he:∃(d:Class)(((e ∈ OrdPower(a, c)) × ((d ∈ OrdPower(a, b)) × (x = OrdSum(OrdProduct(OrdPower(a, b), e), d)))))). ((he (x ∈ OrdPower(a, OrdSum(b, c)))) (λ(d:Class). (λ(hd:((e ∈ OrdPower(a, c)) × ((d ∈ OrdPower(a, b)) × (x = OrdSum(OrdProduct(OrdPower(a, b), e), d))))). (((let asT:Π(C:Prop), (((e ∈ set1) → C) → (((∃(c1∈c)((e ∈ OrdProduct(OrdPower(a, c1), a)))) → C) → C)) = (fst((((thm_ordinal_power_member(a, c) ha) hc) e)) fst(hd)) in asT (x ∈ OrdPower(a, OrdSum(b, c)))) (λ(l:(e ∈ set1)). (((thm_subset_member(OrdPower(a, b), OrdPower(a, OrdSum(b, c))) (((((thm_ordinal_power_right_monotone(a, OrdSum(b, c)) b) ha) os) hb) ((thm_ordinal_sum_left_subset(b, c) hb) hc))) x) transport(Class, (λ(k:Class). (k ∈ OrdPower(a, b))), d, x, ((((λ(x1:Class). (λ(y:Class). (λ(h:(x1 = y)). transport(Class, (λ(w:Class). (w = x1)), x1, y, h, refl(x1))))) x) d) ((((((λ(x:Class). (λ(y:Class). (λ(z:Class). (λ(h1:(x = y)). (λ(h2:(y = z)). transport(Class, (λ(w:Class). (x = w)), y, z, h2, h1)))))) x) OrdSum(∅, d)) d) transport(Class, (λ(w:Class). (x = OrdSum(w, d))), OrdProduct(OrdPower(a, b), ∅), ∅, thm_ordinal_product_zero(OrdPower(a, b), op), transport(Class, (λ(w:Class). (x = OrdSum(OrdProduct(OrdPower(a, b), w), d))), e, ∅, thm_member_of_one(e, l), snd(snd(hd))))) thm_ordinal_sum_zero_left(d, ((thm_ordinal_member_in_on(OrdPower(a, b), d) snd(op)) fst(snd(hd)))))), fst(snd(hd)))))) (λ(t:∃(c1∈c)((e ∈ OrdProduct(OrdPower(a, c1), a)))). ((t (x ∈ OrdPower(a, OrdSum(b, c)))) (λ(g:Class). (λ(hg:((g ∈ c) × (e ∈ OrdProduct(OrdPower(a, g), a)))). (((thm_subset_member(OrdProduct(OrdPower(a, OrdSum(b, g)), a), OrdPower(a, OrdSum(b, c))) ((((thm_ordinal_power_next_subset(a, OrdSum(b, c)) OrdSum(b, g)) ha) os) ((((thm_ordinal_sum_strictly_monotone(b, c) g) hb) hc) fst(hg)))) x) transport(Class, (λ(w:Class). (x ∈ w)), OrdProduct(OrdPower(a, b), OrdProduct(OrdPower(a, g), a)), OrdProduct(OrdPower(a, OrdSum(b, g)), a), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdProduct(OrdPower(a, OrdSum(b, g)), a)) OrdProduct(OrdPower(a, b), OrdProduct(OrdPower(a, g), a))) ((value g) fst(hg))), (snd((((thm_ordinal_product_member(OrdPower(a, b), OrdProduct(OrdPower(a, g), a)) op) ((thm_ordinal_product_is_ordinal(OrdPower(a, g), a) ((thm_ordinal_power_is_ordinal(a, g) ha) ((thm_ordinal_member_in_on(c, g) snd(hc)) fst(hg)))) ha)) x)) (λ(C:Prop). (λ(k:Π(x1:Class), ((∃(d1:Class)(((x1 ∈ OrdProduct(OrdPower(a, g), a)) × ((d1 ∈ OrdPower(a, b)) × (x = OrdSum(OrdProduct(OrdPower(a, b), x1), d1)))))) → C)). ((k e) (λ(C:Prop). (λ(k:Π(x1:Class), (((e ∈ OrdProduct(OrdPower(a, g), a)) × ((x1 ∈ OrdPower(a, b)) × (x = OrdSum(OrdProduct(OrdPower(a, b), e), x1)))) → C)). ((k d) ⟨snd(hg), ⟨fst(snd(hd)), snd(snd(hd))⟩⟩)))))))))))))))))))))⟩)))))) ((thm_ordinal_power_is_ordinal(a, b) ha) hb)) ((thm_ordinal_power_is_ordinal(a, c) ha) hc)) ((thm_ordinal_sum_is_ordinal(b, c) hb) hc)) (λ(d:Class). (λ(hd:(d ∈ c)). transport(Class, (λ(w:Class). (OrdProduct(w, a) = OrdProduct(OrdPower(a, b), OrdProduct(OrdPower(a, d), a)))), OrdProduct(OrdPower(a, b), OrdPower(a, d)), OrdPower(a, OrdSum(b, d)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdPower(a, OrdSum(b, d))) OrdProduct(OrdPower(a, b), OrdPower(a, d))) ((ih d) hd)), ((((thm_ordinal_product_associative(OrdPower(a, b), OrdPower(a, d)) a) ((thm_ordinal_power_is_ordinal(a, b) ha) hb)) ((thm_ordinal_power_is_ordinal(a, d) ha) ((thm_ordinal_member_in_on(c, d) snd(hc)) hd))) ha))))))))) c))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

### NBG-550 `thm_ordinal_power_of_product` (Derived)

- **Identifier:** `thm_ordinal_power_of_product` (`NBG-550`, kind: `Derived`)
- **Statement (Unicode):** `Π(a:Class), Π(b:Class), Π(c:Class), ((a ∈ On) → ((b ∈ On) → ((c ∈ On) → (OrdPower(a, OrdProduct(b, c)) = OrdPower(OrdPower(a, b), c)))))`
- **Statement (ASCII):** `Pi(a:Class), Pi(b:Class), Pi(c:Class), ((a in On) -> ((b in On) -> ((c in On) -> (OrdPower(a, OrdProduct(b, c)) = OrdPower(OrdPower(a, b), c)))))`
- **Proof Term:** `(λ(a:Class). (λ(b:Class). (λ(c:Class). (λ(ha:(a ∈ On)). (λ(hb:(b ∈ On)). (thm_transfinite_induction((λ(c:Class). (OrdPower(a, OrdProduct(b, c)) = OrdPower(OrdPower(a, b), c))), (λ(c:Class). (λ(hc:(c ∈ On)). (λ(ih:∀(e∈c)((OrdPower(a, OrdProduct(b, e)) = OrdPower(OrdPower(a, b), e)))). ((((λ(op:(OrdPower(a, b) ∈ On)). (λ(os:(OrdProduct(b, c) ∈ On)). (λ(value:∀(e∈c)((OrdPower(a, OrdSum(OrdProduct(b, e), b)) = OrdProduct(OrdPower(OrdPower(a, b), e), OrdPower(a, b))))). (axm_extensionality(OrdPower(a, OrdProduct(b, c)), OrdPower(OrdPower(a, b), c)) (λ(x:Class). ⟨(λ(h:(x ∈ OrdPower(a, OrdProduct(b, c)))). (((let asT:Π(C:Prop), (((x ∈ set1) → C) → (((∃(c1∈OrdProduct(b, c))((x ∈ OrdProduct(OrdPower(a, c1), a)))) → C) → C)) = (fst((((thm_ordinal_power_member(a, OrdProduct(b, c)) ha) os) x)) h) in asT (x ∈ OrdPower(OrdPower(a, b), c))) (λ(l:(x ∈ set1)). (((thm_subset_member(set1, OrdPower(OrdPower(a, b), c)) (((((thm_iteration_start_subset(On, set1) (λ(x:Class). OrdProduct(x, OrdPower(a, b)))) OrdPower(a, b)) c) thm_power_iterable(OrdPower(a, b), op)) hc)) x) l))) (λ(t:∃(c1∈OrdProduct(b, c))((x ∈ OrdProduct(OrdPower(a, c1), a)))). ((t (x ∈ OrdPower(OrdPower(a, b), c))) (λ(f:Class). (λ(hf:((f ∈ OrdProduct(b, c)) × (x ∈ OrdProduct(OrdPower(a, f), a)))). (((fst((((thm_ordinal_product_member(b, c) hb) hc) f)) fst(hf)) (x ∈ OrdPower(OrdPower(a, b), c))) (λ(e:Class). (λ(he:∃(d:Class)(((e ∈ c) × ((d ∈ b) × (f = OrdSum(OrdProduct(b, e), d)))))). ((he (x ∈ OrdPower(OrdPower(a, b), c))) (λ(g:Class). (λ(hg:((e ∈ c) × ((g ∈ b) × (f = OrdSum(OrdProduct(b, e), g))))). ((λ(obe:(OrdProduct(b, e) ∈ On)). (((thm_subset_member(OrdProduct(OrdPower(OrdPower(a, b), e), OrdPower(a, b)), OrdPower(OrdPower(a, b), c)) ((((thm_ordinal_power_next_subset(OrdPower(a, b), c) e) op) hc) fst(hg))) x) transport(Class, (λ(w:Class). (x ∈ w)), OrdPower(a, OrdSum(OrdProduct(b, e), b)), OrdProduct(OrdPower(OrdPower(a, b), e), OrdPower(a, b)), ((value e) fst(hg)), (((thm_subset_member(OrdProduct(OrdPower(a, f), a), OrdPower(a, OrdSum(OrdProduct(b, e), b))) ((((thm_ordinal_power_next_subset(a, OrdSum(OrdProduct(b, e), b)) f) ha) ((thm_ordinal_sum_is_ordinal(OrdProduct(b, e), b) obe) hb)) transport(Class, (λ(k:Class). (k ∈ OrdSum(OrdProduct(b, e), b))), OrdSum(OrdProduct(b, e), g), f, ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) f) OrdSum(OrdProduct(b, e), g)) snd(snd(hg))), ((((thm_ordinal_sum_strictly_monotone(OrdProduct(b, e), b) g) obe) hb) fst(snd(hg)))))) x) snd(hf))))) ((thm_ordinal_product_is_ordinal(b, e) hb) ((thm_ordinal_member_in_on(c, e) snd(hc)) fst(hg)))))))))))))))), (λ(h:(x ∈ OrdPower(OrdPower(a, b), c))). (((let asT:Π(C:Prop), (((x ∈ set1) → C) → (((∃(c1∈c)((x ∈ OrdProduct(OrdPower(OrdPower(a, b), c1), OrdPower(a, b))))) → C) → C)) = (fst((((thm_ordinal_power_member(OrdPower(a, b), c) op) hc) x)) h) in asT (x ∈ OrdPower(a, OrdProduct(b, c)))) (λ(l:(x ∈ set1)). (((thm_subset_member(set1, OrdPower(a, OrdProduct(b, c))) (((((thm_iteration_start_subset(On, set1) (λ(x:Class). OrdProduct(x, a))) a) OrdProduct(b, c)) thm_power_iterable(a, ha)) os)) x) l))) (λ(t:∃(c1∈c)((x ∈ OrdProduct(OrdPower(OrdPower(a, b), c1), OrdPower(a, b))))). ((t (x ∈ OrdPower(a, OrdProduct(b, c)))) (λ(e:Class). (λ(he:((e ∈ c) × (x ∈ OrdProduct(OrdPower(OrdPower(a, b), e), OrdPower(a, b))))). (((thm_subset_member(OrdPower(a, OrdSum(OrdProduct(b, e), b)), OrdPower(a, OrdProduct(b, c))) (((((thm_ordinal_power_right_monotone(a, OrdProduct(b, c)) OrdSum(OrdProduct(b, e), b)) ha) os) ((thm_ordinal_sum_is_ordinal(OrdProduct(b, e), b) ((thm_ordinal_product_is_ordinal(b, e) hb) ((thm_ordinal_member_in_on(c, e) snd(hc)) fst(he)))) hb)) ((((thm_ordinal_product_next_subset(b, c) e) hb) hc) fst(he)))) x) transport(Class, (λ(w:Class). (x ∈ w)), OrdProduct(OrdPower(OrdPower(a, b), e), OrdPower(a, b)), OrdPower(a, OrdSum(OrdProduct(b, e), b)), ((((λ(x:Class). (λ(y:Class). (λ(h:(x = y)). transport(Class, (λ(w:Class). (w = x)), x, y, h, refl(x))))) OrdPower(a, OrdSum(OrdProduct(b, e), b))) OrdProduct(OrdPower(OrdPower(a, b), e), OrdPower(a, b))) ((value e) fst(he))), snd(he)))))))))⟩))))) ((thm_ordinal_power_is_ordinal(a, b) ha) hb)) ((thm_ordinal_product_is_ordinal(b, c) hb) hc)) (λ(e:Class). (λ(he:(e ∈ c)). transport(Class, (λ(w:Class). (OrdPower(a, OrdSum(OrdProduct(b, e), b)) = OrdProduct(w, OrdPower(a, b)))), OrdPower(a, OrdProduct(b, e)), OrdPower(OrdPower(a, b), e), ((ih e) he), ((((thm_ordinal_power_of_sum(a, OrdProduct(b, e)) b) ha) ((thm_ordinal_product_is_ordinal(b, e) hb) ((thm_ordinal_member_in_on(c, e) snd(hc)) he))) hb))))))))) c))))))`
- **Axioms Used:** `axm_extensionality, axm_regularity, pst_on_intro, pst_ord_succ_set, pst_on_elim, pst_ord_succ_ord, axm_heredity, axm_pair_set, pst_empty_set, axm_union_set, axm_exponent, pst_empty_no_elements, pst_dunaev_pr1, pst_dunaev_pr2, axm_tarski_universes, pst_dneg_elim, axm_global_choice, pst_empty_ord`
- **Definitions Used:** `(none)`

