# Multiple invariants distinguishing two pair-covering constructions

The two explicit constructions in [Hexagon 2612.01382v1](https://hexagonmath.org/2612.01382v1) attain already-known upper bounds. They are compared here with the corresponding 36-block examples in [Hossein Farahani's v1.5.1 release](https://doi.org/10.5281/zenodo.24793008). The original archive's SHA-256 is fixed in the verifier. The source archive identifies the design records as CC BY 4.0, Copyright (c) 2026 Hossein Farahani.

## A second structural invariant

For each point x let S(x) be its set of incident block indices. The relation x ~ y iff S(x) = S(y) partitions the points into incidence-twin classes. Any isomorphism induces a bijection of these classes, preserving their sizes: a bijection of blocks preserves equality of incidence sets. Thus the number of classes is an isomorphism invariant.

| Points | Here: classes | Farahani: classes | Here: pairs occurring once | Farahani: pairs occurring once |
|---:|---:|---:|---:|---:|
| 58 | 40 | 38 | 1,436 | 1,438 |
| 63 | 44 | 45 | 1,659 | 1,658 |

Both quotient counts differ. The block-intersection histograms differ as well, and the full histograms are in results.json. The 63-point examples have identical degree distributions, so this finer comparison is useful.

## Reproduction

Download the original v1.5.1 ZIP from the DOI above, and run `python verify.py PATH_TO_ZIP`. Python 3.10+ and standard library only. The verifier checks all four complete coverings, pair multiplicities by bit masks and direct enumeration, degree and incidence sums, positive relabeling controls and deliberately malformed blocks. The prior designs are obtained from the credited source rather than redistributed in this directory. Fresh checks passed in ordinary and optimized Python modes.

The conclusions concern these two specific earlier examples. They do not establish that either numerical bound is new, that the designs are distinct from all earlier examples, or that expert review has occurred. See the original work for contribution disclosures.
