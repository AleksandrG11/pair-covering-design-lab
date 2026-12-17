# Reproduction package — consolidated QEC preprint v0.3

[Published manuscript and complete archive](https://doi.org/10.5281/zenodo.25308524) | [Latest-version DOI](https://doi.org/10.5281/zenodo.25306486) | [Full mathematical argument](manuscript_v03.md)

## Reproduce the numerical evidence

Requirements: Python 3.8 or later; no third-party packages. Run with assertions enabled.

```sh
python3 replay_all.py
```

The replay runs both verification programs in separate Python processes and compares the resulting JSON objects with the archived outputs. It exits nonzero if a script fails, a result differs, or the case counts change.

| Family | Cases | Field characteristics |
|---|---:|---|
| Strict ternary 3+3 | 5 | 3 |
| Generalized 2+4 | 9 | 2, 3, 5, 7 |

The checks establish finite ranks, connectivity and properties of explicit logical witnesses, including corrupted-witness negative controls. They do **not** exhaustively compute minimum distances or independently certify the infinite proofs.

## Cite

Gaifi, A. (2026). *Unbounded Distance Degradation in Fixed-Degree Covers of Bivariate Bicycle Quantum Codes* (Version 0.3). Zenodo. https://doi.org/10.5281/zenodo.25308524

The [CITATION.cff](CITATION.cff) supplies machine-readable citation metadata. The manuscript and DOI record contain the contribution and review statement. External review and historical priority remain unestablished.

## Supplemental finite distance check (17 December 2026)

`python3 verify_finite_distance.py` runs a separately implemented rooted syndrome search and sparse GF(3) stabilizer-span test. The [recorded output](finite_distance_verification.json) establishes a finite computational check of the first main-theorem case: base [[2058,2,d]] with d >= 10, and cover [[6174,4,6]]. This is supplemental evidence, added after the archived v0.3 deposit; it is not in the original DOI package.

Completeness within the cutoff follows by translating an occupied coordinate to the origin, scaling its coefficient to one, and branching on every still-unassigned variable incident to a nonzero syndrome check, with both possible nonzero coefficients. A minimum-weight logical cannot contain a proper nonempty zero-syndrome subvector with matching coefficients, since either that subvector or its complement would be a shorter nontrivial logical. Thus stopping at zero syndrome cannot miss a minimum logical. The two sectors are isometric by signed swap and inversion. Pruning by the number of unsatisfied checks is valid because every additional variable touches only three checks. The search also agrees with a direct brute-force enumeration on a small test instance (period 3, a=1, exact distance 2). It does not establish the exact base distance or certify the infinite theorem.
