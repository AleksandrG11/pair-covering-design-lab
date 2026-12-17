# Exact distance-17 weight-six CSS group lift

Research draft, 17 December 2026. AI-assisted derivation and computational verification. No claim of peer review, world record, novelty or global optimality.

## Finite result

The 5-by-12 pair-partition template described in the prior research note, lifted over PSL(2,11) of order 660, with generator indices (1,158,387,406) in the existing source numbering, gives the binary CSS code [[7920,1320,17]]. Each check matrix has 3300 rows of weight six and rank 3300. The rate is 1/6. The two matrices commute and the incidence graph is connected.

The original sparse-syndrome connected-support enumerator ran in Google Colab and produced these complete lower-bound receipts:

| Radius | Nodes | Excluded anchors | Status |
|---|---:|---:|---|
| 15 | 554636709 | 24 | excluded |
| 16 | 2108163081 | 24 | excluded |
| 17 | 2953225384 | 1 | weight-17 X witness |

The third run is a witness, not a complete exclusion. Thus the radius-16 exclusion and the weight-17 witness together establish exact distance 17.

Zero-based X logical support:
660,1214,1334,2159,2654,2697,3077,3974,3988,4118,4219,4405,4754,5294,6089,7317,7697.

An independent Python matrix reconstruction and rowspace elimination on HP reproduced the two ranks, commutation, connectedness, zero opposing syndrome and nonmembership in the X stabilizer rowspace. It verified this upper-bound witness; the lower bound relies on the complete Colab enumeration, not an independent SAT proof.

## Reproduction

Prior source archive: https://github.com/AleksandrG11/pair-covering-design-lab/tree/0eb40569c68972ecb88b7f2e72f854c56413589b/research/2026-12-16-pp-native-census

Prior exact distance-16 result and pruning argument:
https://github.com/AleksandrG11/pair-covering-design-lab/blob/3cc1c36b405d9f7270619f6d92e0645d1a9e4713/research/2026-12-17-pp-distance16/README.md

Use the source archive's cloud_census.setup(11), export, and batch functions and compile fast_search.cpp with g++ -O3 -std=c++17. For tuple (1,158,387,406), run radius 16 with cap 6000000000 and per-sector limit 7200 seconds, followed by radius 17 with cap 20000000000 and per-sector limit 14400 seconds. Resource-limited searches are unknown; only all 24 excluded translation anchors prove the lower bound.

These are finite exact computational results. Comparison against the current literature in the same parameter class and independent external review remain necessary.
