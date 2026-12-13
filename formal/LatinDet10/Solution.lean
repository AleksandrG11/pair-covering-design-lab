module

public import LatinDet10

@[expose] public section

namespace PalomarLatinDet10
/-- Entries are in 1–10; each row and each column is injective. -/
def IsLatin (M : Matrix (Fin 10) (Fin 10) ℤ) : Prop :=
  (∀ i j, 1 ≤ M i j ∧ M i j ≤ 10) ∧
  (∀ i, Function.Injective (M i)) ∧
  (∀ j, Function.Injective (fun i => M i j))

/-- An explicit finite witness; no claim about the maximum. -/
theorem exists_latin_det : ∃ M : Matrix (Fin 10) (Fin 10) ℤ, IsLatin M ∧ M.det = 36990043200 := by
  exact LatinDet10.exists_latin_det
end PalomarLatinDet10
