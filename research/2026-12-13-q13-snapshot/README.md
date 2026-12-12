# Exact exclusion of 24 fixed Q13 Gram matrices

This is a finite, reproducible follow-up to the order-10 Latin-square determinant study. It combines the two dated incremental candidate snapshots of 22 and 8 records, deduplicated by the SHA-256 of the exact centered Gram matrix, leaving 24 distinct matrices. This is not a complete inventory of the final Q13 sector.

If L is a nonsingular Latin matrix and G = LL^T, then every column x of L is a permutation of 1,...,10 satisfying x^T G^(-1) x = 1. At least ten such distinct columns are necessary. For each matrix in candidates.json, G is obtained by adding 293 to every entry of the stored centered Gram matrix. The program checks the exact square determinant and enumerates all 10! permutations. Two modular necessary tests filter candidates, and all remaining vectors are evaluated using exact integer arithmetic. A known Latin witness is used as a positive control.

Run `python verify.py` with NumPy installed (normal mode, not -O). The fresh replay in replay.txt verifies all 24 matrices and agrees with their previous computational counts. The largest number of admissible columns is eight. Thus none of these 24 fixed matrices can be the Gram matrix of an invertible order-10 Latin square. This is not a new lower bound, a completed global upper-bound proof, or a claim of independent human review. The complete campaign inventory, remaining candidates and deferred cases still require reconciliation.

Related: [published witness](https://hexagonmath.org/2612.01277v1), [Q12 checkpoint](../2026-12-12-q12-final-sector/). Computational research and preparation involved substantial AI assistance.
