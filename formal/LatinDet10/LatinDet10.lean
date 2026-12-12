module

public import Mathlib

@[expose] public section
set_option maxRecDepth 10000
set_option maxHeartbeats 4000000
set_option warningAsError true
namespace LatinDet10
def A : Matrix (Fin 10) (Fin 10) ℤ := !![5,6,4,3,8,9,1,2,7,10;8,4,9,1,7,3,6,5,10,2;9,2,5,10,3,8,7,1,6,4;10,9,3,6,2,1,4,7,5,8;1,10,2,7,6,5,8,4,9,3;3,5,8,2,1,7,10,6,4,9;6,8,7,5,4,10,2,9,3,1;2,1,6,9,5,4,3,10,8,7;7,3,1,4,10,6,9,8,2,5;4,7,10,8,9,2,5,3,1,6]
def E : Matrix (Fin 10) (Fin 10) ℤ := !![1,0,0,0,0,0,0,0,0,0;-8,5,0,0,0,0,0,0,0,0;5,-11,7,0,0,0,0,0,0,0;-329,187,-179,176,0,0,0,0,0,0;-3154,1063,-189,820,767,0,0,0,0,0;966,-757,57,-18,-505,466,0,0,0,0;-50780,21876,-8919,-21777,40,-71917,98774,0,0,0;1105238,-708609,-459093,724428,-613792,864499,-1021700,590367,0,0;-2693621,1366343,703731,-1475956,1139374,-1821098,2558340,-1088984,302170,0;191606,-123599,-54244,109876,-100719,141226,-178214,67636,-7439,20831]
def U : Matrix (Fin 10) (Fin 10) ℤ := !![5,6,4,3,8,9,1,2,7,10;0,-28,13,-19,-29,-57,22,9,-6,-70;0,0,-44,74,-16,68,-12,-38,-33,56;0,0,0,-1534,-1508,-3656,244,1330,-627,-2224;0,0,0,0,-12116,-22054,11317,7626,-1579,-21309;0,0,0,0,0,7598,-2629,-1146,-3237,10909;0,0,0,0,0,0,-590367,304086,-290085,-1222299;0,0,0,0,0,0,0,2719530,1109862,22644198;0,0,0,0,0,0,0,0,-5811849,-49721706;0,0,0,0,0,0,0,0,0,3682800]
def IsLatin (M : Matrix (Fin 10) (Fin 10) ℤ) : Prop :=
  (∀ i j, 1 ≤ M i j ∧ M i j ≤ 10) ∧
  (∀ i, Function.Injective (M i)) ∧
  (∀ j, Function.Injective (fun i => M i j))
theorem A_latin : IsLatin A := by
  unfold IsLatin
  refine ⟨?_, ?_, ?_⟩
  · intro i j
    fin_cases i <;> fin_cases j <;> decide
  · intro i
    fin_cases i <;> decide
  · intro j
    fin_cases j <;> decide
theorem mul_certificate : E * A = U := by
  ext i j
  fin_cases i <;> fin_cases j <;> norm_num [E, A, U, Matrix.mul_apply, Fin.sum_univ_succ]
theorem E_lower : E.IsLowerTriangular := by decide
theorem U_upper : U.IsUpperTriangular := by decide
theorem A_det : A.det = 36990043200 := by
  have h := congrArg Matrix.det mul_certificate
  rw [Matrix.det_mul, Matrix.det_of_isLowerTriangular E E_lower,
      Matrix.det_of_isUpperTriangular U_upper] at h
  norm_num [E, U, Fin.prod_univ_succ] at h
  omega
theorem exists_latin_det : ∃ M : Matrix (Fin 10) (Fin 10) ℤ, IsLatin M ∧ M.det = 36990043200 :=
  ⟨A, A_latin, A_det⟩
#print axioms exists_latin_det
end LatinDet10
