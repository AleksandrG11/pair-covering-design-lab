# Seven-symbol zero-error communication: an explanation and reproducible finite example

A contribution prepared for review in connection with [AIM problem 260](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/260-seven-cycle-shannon-capacity.md). AI-assisted computational and expository work; not a solution of the open problem, and not a claim of a new record. The human entrant must read, understand, check and approve the explanation before any contest entry.

## Why the problem matters
A channel uses symbols 0,...,6 arranged around a circle. A symbol may be confused with either neighboring symbol. Two length-k words can be decoded without confusion if at least one coordinate differs by something other than 0 or ±1 modulo 7. Let a_k be the maximum number of pairwise distinguishable words. Concatenating codes shows a_(k+l) ≥ a_k a_l. The asymptotic rate is log2 Θ(C7) bits per channel use, where Θ is the supremum of a_k^(1/k).

For k=1, {0,2,4} is a code of size 3. At k=2 the attached certificate contains ten words, giving Θ ≥ sqrt(10) ≈ 3.1623. This lower bound is illustrative, not the current record. The improvement comes from using pairs of symbols jointly rather than using the same three-symbol alphabet independently at each position.

## A finite certificate and a worthwhile failure
Our earlier periodic fifth-power search constructed a code of 343 words (49 orbits under translation by (0,0,1,1,3)), verified independently against all 58,653 distinct pairs. Its lower bound 343^(1/5) ≈ 3.214096 is below the published frontier, so the experiment is not a discovery. The associated finite search completed 2,688 heuristic jobs; failure to find a larger certificate proves no impossibility. [Machine-readable certificate](c7-witness.json).

A symmetry reduction is useful because a candidate orbit may be tested for internal confusability, then tested against other candidate orbits. But the restriction to one translation direction excludes other code constructions and can lose optimal solutions. This is why a computational lower-bound search and a mathematical upper-bound proof are different scientific tasks.

## A short upper-bound argument
Let c = cos(π/7). Take seven unit vectors with Gram matrix G = I + A/(2c), where A is the adjacency matrix of the cyclic graph C7. Its eigenvalues are 1 + cos(2πj/7)/c, for j=0,...,6; every one is nonnegative, since the smallest cosine is -c. Thus G is positive semidefinite, and such vectors exist. Nonadjacent vertices have orthogonal vectors.

Normalize the sum of these vectors to a unit vector h. The row sum of G is 1+1/c, so each squared projection onto h equals (1+1/c)/7. In a length-k tensor-product representation, distinct zero-error codewords have orthogonal vectors (by at least one nonconfusable coordinate). Applying Bessel's inequality to h⊗k gives a_k ((1+1/c)/7)^k ≤ 1. Taking kth roots yields Θ(C7) ≤ 7c/(1+c) ≈ 3.317667.

## What remains unresolved
AIM's dated review cites a 2026 lower bound 3.25883262... while the classical upper bound above is 3.317667.... The exact capacity is still the stated open target. Our finite witness neither reaches the cited lower bound nor closes this interval.

References: Lovász, *On the Shannon capacity of a graph* (1979), https://doi.org/10.1109/TIT.1979.1055985 ; Tandon, *Strengthening Recursive Constructions for Zero-Error Shannon Capacity*, https://arxiv.org/abs/2608.30273 ; AIM problem 260 at the pinned repository commit cited above.
