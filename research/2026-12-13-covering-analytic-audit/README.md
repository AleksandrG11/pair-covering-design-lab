# Independent computational replay of the pair-covering exclusions

This supplements the [two covering-number candidate results](../2026-12-11-lower-bounds/). It is a new implementation of the computational exclusions, not a new pair of bounds or an independent human review.

## Mathematical method

Write the low-point Gram matrix as K = B + J, where B has singleton blocks d−1 and matching blocks [[d−1,1],[1,d−1]]. Put u=L−2z and s=u/(d−1)+2z/d. For the augmented Gram H with last diagonal m and last off-diagonal d, the Schur complement is S=m−d²s/(1+s). If x,y are low-point vectors and t,w the last coordinates, write c=1ᵀB⁻¹x, e=1ᵀB⁻¹y. Then the bilinear form of H⁻¹ is

xᵀB⁻¹y − ce/(1+s) + (t−dc/(1+s))(w−de/(1+s))/S.

This follows from the rank-one inverse identity for B+J and block elimination. The checker evaluates these expressions exactly using fractions, without forming or inverting H. The residual Gram search maintains orthogonal coordinates and positive weights instead of repeatedly inverting principal submatrices. An admissible added row must have nonnegative remaining squared norm; a positive remainder introduces one dimension. All permitted basis products, repeat-partner counts, and pair budgets are enumerated. The profile and branch inventory is regenerated.

## Reproduction

Extract `covering_lower_bound_review_v1.zip` from the [original proof package](../2026-12-11-lower-bounds/) into a directory. Run `python verify_analytic.py PATH_TO_EXTRACTED_ROOT` (Python 3.10+, standard library). The root must contain results/math_family_proof_v2. A 120-second bound per Gram branch raises an error rather than certifying an unfinished search.

Fresh run on 13 December 2026 (Belgrade): 52 degree profiles; 51 branches excluded (21 column, 18 marked, 12 Gram); 155 exact separating-vector checks; 310 corrupted-vector controls rejected (zero or sign-reversed); 1,632 exact sampled formula comparisons against the earlier dense inverse agreed. See summary.json and formula_crosscheck.json.

The mathematical reductions and priority of the bounds still require independent expert review. No claim of peer review or independent human proof is made. Refer to the original manuscript for provenance.
