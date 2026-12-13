module

public import CoveringWitnesses

@[expose] public section
set_option maxRecDepth 100000
set_option maxHeartbeats 16000000
namespace CoveringInvariants

/-- Number of blocks containing both specified points. -/
def mult {v : ℕ} (B : List (List (Fin v))) (x y : Fin v) : ℕ :=
  (B.filter fun t => decide (x ∈ t ∧ y ∈ t)).length

/-- Ordered pairs of distinct points whose multiplicity is one. -/
abbrev OncePairs {v : ℕ} (B : List (List (Fin v))) :=
  {p : Fin v × Fin v // p.1 ≠ p.2 ∧ mult B p.1 p.2 = 1}

def onceCount {v : ℕ} (B : List (List (Fin v))) : ℕ :=
  Fintype.card (OncePairs B)

/-- Point relabeling that preserves every pair multiplicity. Every block-family
isomorphism induces such a relabeling. -/
def PairIso {v : ℕ} (A B : List (List (Fin v))) : Prop :=
  ∃ e : Fin v ≃ Fin v, ∀ x y, mult A x y = mult B (e x) (e y)

theorem onceCount_eq_of_pairIso {v : ℕ} {A B : List (List (Fin v))}
    (h : PairIso A B) : onceCount A = onceCount B := by
  rcases h with ⟨e, he⟩
  unfold onceCount
  apply Fintype.card_congr
  exact {
    toFun := fun p => ⟨(e p.val.1, e p.val.2),
      ⟨fun hxy => p.property.1 (e.injective hxy),
        (he p.val.1 p.val.2).symm.trans p.property.2⟩⟩
    invFun := fun p => ⟨(e.symm p.val.1, e.symm p.val.2),
      ⟨fun hxy => p.property.1 (e.symm.injective hxy), by
        rw [he]
        simpa using p.property.2⟩⟩
    left_inv := by intro p; apply Subtype.ext; simp
    right_inv := by intro p; apply Subtype.ext; simp
  }

/-- Farahani v1.5.1, DOI 10.5281/zenodo.24793008.
Copyright (c) 2026 Hossein Farahani, CC BY 4.0.
Adapted from one-based point labels to Fin 58 (zero-based). -/
def prior58 : List (List (Fin 58)) := [
  [0, 1, 10, 11, 17, 19, 36, 43, 49, 55, 56],
  [0, 2, 9, 21, 25, 30, 36, 38, 42, 53, 54],
  [0, 3, 7, 8, 13, 26, 29, 34, 35, 36, 51],
  [0, 4, 14, 15, 17, 18, 31, 36, 37, 39, 56],
  [0, 5, 24, 27, 32, 36, 37, 40, 41, 44, 52],
  [0, 6, 16, 20, 22, 28, 36, 45, 46, 48, 57],
  [0, 12, 14, 19, 23, 31, 33, 36, 47, 49, 50],
  [1, 2, 4, 5, 7, 24, 28, 43, 46, 47, 54],
  [1, 3, 9, 21, 27, 39, 43, 44, 45, 50, 51],
  [1, 6, 15, 26, 29, 32, 33, 40, 42, 43, 48],
  [1, 7, 11, 12, 15, 16, 38, 43, 50, 53, 57],
  [1, 8, 12, 13, 16, 18, 23, 41, 43, 52, 57],
  [1, 14, 20, 22, 25, 30, 31, 34, 35, 37, 43],
  [2, 3, 6, 18, 19, 37, 38, 48, 49, 51, 54],
  [2, 5, 12, 15, 23, 24, 34, 35, 45, 54, 55],
  [2, 8, 13, 17, 20, 22, 32, 40, 50, 54, 56],
  [2, 10, 14, 16, 26, 27, 29, 31, 44, 54, 57],
  [2, 11, 28, 33, 34, 35, 39, 41, 46, 52, 54],
  [3, 4, 11, 12, 20, 22, 23, 27, 42, 44, 51],
  [3, 5, 16, 17, 24, 25, 30, 33, 51, 56, 57],
  [3, 9, 10, 15, 20, 21, 22, 41, 47, 51, 52],
  [3, 14, 28, 31, 32, 38, 40, 46, 51, 53, 55],
  [4, 6, 25, 26, 29, 30, 41, 48, 50, 52, 55],
  [4, 8, 10, 13, 23, 33, 38, 41, 45, 52, 53],
  [4, 9, 16, 19, 21, 32, 34, 35, 40, 49, 57],
  [5, 6, 8, 9, 11, 13, 14, 21, 24, 31, 48],
  [5, 10, 18, 24, 28, 34, 35, 37, 42, 46, 50],
  [5, 19, 20, 22, 24, 26, 29, 38, 39, 49, 53],
  [6, 7, 10, 12, 23, 25, 30, 32, 39, 40, 48],
  [6, 17, 27, 34, 35, 38, 44, 47, 48, 53, 56],
  [7, 9, 18, 20, 21, 22, 27, 33, 37, 44, 55],
  [7, 14, 17, 19, 31, 41, 42, 45, 49, 52, 56],
  [8, 13, 15, 19, 25, 27, 28, 30, 44, 46, 49],
  [8, 13, 16, 18, 37, 39, 42, 47, 53, 55, 57],
  [9, 12, 17, 21, 23, 26, 28, 29, 37, 46, 56],
  [11, 18, 25, 26, 29, 30, 32, 37, 40, 45, 47]
]

theorem count_ours58 : onceCount CoveringWitnesses.blocks58 = 2872 := by decide

theorem count_prior58 : onceCount prior58 = 2876 := by decide

theorem no_pairIso58 : ¬ PairIso CoveringWitnesses.blocks58 prior58 := by
  intro h
  have hc := onceCount_eq_of_pairIso h
  rw [count_ours58, count_prior58] at hc
  omega

#print axioms no_pairIso58

/-- Farahani v1.5.1, DOI 10.5281/zenodo.24793008.
Copyright (c) 2026 Hossein Farahani, CC BY 4.0.
Adapted from one-based point labels to Fin 63 (zero-based). -/
def prior63 : List (List (Fin 63)) := [
  [0, 1, 2, 5, 8, 9, 14, 18, 23, 25, 54, 55],
  [0, 1, 3, 4, 12, 13, 14, 28, 35, 37, 42, 47],
  [0, 3, 14, 15, 27, 31, 38, 39, 41, 51, 58, 60],
  [0, 4, 6, 10, 14, 16, 21, 30, 44, 47, 48, 56],
  [0, 7, 8, 14, 19, 24, 28, 33, 36, 37, 48, 56],
  [0, 11, 14, 17, 20, 29, 43, 45, 50, 52, 53, 61],
  [0, 14, 22, 26, 32, 34, 40, 46, 49, 57, 59, 62],
  [1, 2, 22, 25, 31, 42, 43, 48, 52, 56, 60, 62],
  [1, 5, 7, 11, 21, 23, 24, 27, 34, 40, 42, 61],
  [1, 6, 8, 10, 20, 36, 39, 42, 46, 51, 53, 57],
  [1, 15, 17, 19, 26, 42, 44, 49, 50, 54, 55, 58],
  [1, 16, 18, 29, 30, 32, 33, 38, 41, 42, 45, 59],
  [2, 3, 6, 10, 13, 19, 25, 27, 29, 32, 45, 59],
  [2, 4, 13, 17, 25, 33, 34, 39, 40, 47, 50, 51],
  [2, 7, 12, 20, 24, 25, 32, 38, 41, 44, 53, 59],
  [2, 8, 21, 25, 26, 29, 35, 36, 38, 41, 45, 49],
  [2, 11, 15, 16, 25, 28, 30, 37, 46, 57, 58, 61],
  [3, 5, 13, 17, 23, 38, 41, 46, 48, 50, 56, 57],
  [3, 7, 9, 13, 16, 24, 26, 30, 43, 49, 51, 52],
  [3, 8, 11, 13, 18, 31, 34, 36, 40, 44, 60, 61],
  [3, 13, 15, 20, 21, 22, 33, 53, 54, 55, 58, 62],
  [4, 5, 8, 15, 23, 32, 36, 43, 47, 52, 58, 59],
  [4, 7, 24, 29, 31, 45, 46, 47, 54, 55, 57, 60],
  [4, 9, 10, 11, 19, 20, 22, 38, 41, 47, 61, 62],
  [4, 18, 20, 26, 27, 28, 37, 47, 48, 49, 53, 56],
  [5, 6, 10, 11, 12, 23, 26, 31, 33, 49, 60, 61],
  [5, 16, 19, 20, 23, 30, 31, 34, 35, 40, 53, 60],
  [5, 16, 22, 23, 28, 29, 37, 39, 44, 45, 51, 62],
  [6, 7, 10, 15, 17, 18, 22, 24, 35, 50, 58, 62],
  [6, 9, 17, 21, 28, 31, 32, 37, 50, 53, 59, 60],
  [6, 10, 28, 34, 37, 38, 40, 41, 43, 52, 54, 55],
  [7, 9, 26, 27, 33, 35, 39, 43, 44, 46, 52, 57],
  [8, 12, 16, 17, 22, 27, 30, 36, 50, 54, 55, 62],
  [9, 12, 15, 29, 34, 36, 40, 42, 45, 48, 56, 58],
  [11, 32, 35, 39, 48, 49, 51, 54, 55, 56, 59, 61],
  [12, 18, 19, 21, 24, 30, 39, 43, 46, 51, 52, 57]
]

theorem count_ours63 : onceCount CoveringWitnesses.blocks63 = 3318 := by decide

theorem count_prior63 : onceCount prior63 = 3316 := by decide

theorem no_pairIso63 : ¬ PairIso CoveringWitnesses.blocks63 prior63 := by
  intro h
  have hc := onceCount_eq_of_pairIso h
  rw [count_ours63, count_prior63] at hc
  omega

#print axioms no_pairIso63

/-- Isomorphism of block families, ignoring the order of blocks and the order
of points inside each block. -/
def BlockIso {v : ℕ} (A B : List (List (Fin v))) : Prop :=
  ∃ e : Fin v ≃ Fin v,
    (A.map fun t => t.toFinset.map e.toEmbedding).Perm (B.map List.toFinset)

theorem pairIso_of_blockIso {v : ℕ} {A B : List (List (Fin v))}
    (h : BlockIso A B) : PairIso A B := by
  rcases h with ⟨e, he⟩
  refine ⟨e, ?_⟩
  intro x y
  have hf := (he.filter (fun t : Finset (Fin v) => decide (e x ∈ t ∧ e y ∈ t))).length_eq
  simpa [mult, List.filter_map, Function.comp_def] using hf

theorem no_blockIso58 : ¬ BlockIso CoveringWitnesses.blocks58 prior58 :=
  fun h => no_pairIso58 (pairIso_of_blockIso h)

theorem no_blockIso63 : ¬ BlockIso CoveringWitnesses.blocks63 prior63 :=
  fun h => no_pairIso63 (pairIso_of_blockIso h)

#print axioms no_blockIso58
#print axioms no_blockIso63

end CoveringInvariants
