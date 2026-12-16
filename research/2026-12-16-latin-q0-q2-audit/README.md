# Independent order-10 Latin Gram audit: q=0,1,2

16 December 2026. Supplementary AI-assisted verification of the existing Latin-square research, not a separate discovery, formal proof-assistant certificate, or independent human peer review.

The audit enumerated 641,296 symmetry-reduced representatives across all nine special-edge cases. Exact Bareiss determinants and three independent modular residues agreed; no determinant quotient was square. A separate memoized Python count reproduced all nine counts. Thus q≥3 for order-10 Latin Gram matrices in the existing reduction. The previously derived spectral product inequality then yields 36,990,043,200 ≤ M(10) ≤ 37,146,177,145 (the lower bound is the existing published witness). This is a stronger upper bound than the published 37,160,294,985 estimate, but weaker than previous project bounds conditional on larger-sector exclusions. No historical priority is asserted.

| q | Special edges (weights) | Representatives | Square quotients |
|---|---|---:|---:|
|0|none|133105|0|
|1|−1|83022|0|
|1|2|76335|0|
|2|disjoint −1,−1|227070|0|
|2|disjoint −1,2|12524|0|
|2|disjoint 2,2|11135|0|
|2|adjacent −1,−1|51005|0|
|2|adjacent −1,2|47100|0|
|2|adjacent 2,2|0|0|

## Reduction and completeness

Put G=AAᵀ=293J+92I+E; E has integral symmetric zero-diagonal entries and row sums 3. As det(A) is divisible by 55 and G and 92I+E agree off the all-ones line, det(92I+E)/95=(det(A)/55)². For q=Σ(i<j) Eij(Eij−1)/2 ≤2, exceptional entries are only −1 and 2, each contributing one. Two exceptional edges are either adjacent or disjoint, and their weights may be ordered by exchanging them. Fix these edges by relabeling. Untouched vertices can be permuted to fix the ordinary neighbors of vertex zero among them to an initial segment; all choices among touched vertices are enumerated. Ordinary edges form a simple graph with prescribed residual degrees, excluding the exceptional edges. Recursion chooses the complete forward neighborhood of each vertex. Counts are representatives with possible duplicates, not distinct isomorphism classes.

For q≤2, each absolute off-diagonal row sum is at most 7, so 92I+E is positive definite with eigenvalues between 85 and 99. All minors of order r are bounded by 99^r, and Bareiss intermediate products fit signed 128-bit arithmetic (2·99^18 < 2^127). Three modular primes have product exceeding 99^10.

The nine nontrivial Gram eigenvalues have mean μ=275/3 and variance sum 20+4q. By log-concavity and the multiplier argument in the existing project, product at variance at least V0 is bounded by (μ+8h)(μ−h)^8 where h=sqrt(V0/72). For V0=32, rationally rounding h down gives a rigorous upper estimate, and rounding det(A) down to a multiple of 55 gives 37,146,177,145. Singular A is trivial. The existing witness is described in [Hexagon 2612.01277v1](https://hexagonmath.org/2612.01277v1).

The source and replay outputs were executed on 16 December in the computational environment available to the project; the HP full-sector inventory was not accessible. The following source files reproduce the audit: audit.cpp and count_check.py. No new external acceptance is claimed.
