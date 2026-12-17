# Unbounded distance degradation in covers of bivariate bicycle quantum codes

**[Latest consolidated research preprint — version 0.3](https://doi.org/10.5281/zenodo.25308524)** · [Permanent DOI (always resolves to latest version)](https://doi.org/10.5281/zenodo.25306486) · [Full proof and reproduction files](v03/)

## Results

The consolidated manuscript develops four complementary results concerning the minimum distance of connected term-preserving covers of quantum CSS codes:

1. **Strict ternary 3+3 family.** Fixed-degree-three connected covers of codes with base parameters [[6m,2,d]]₃ and d growing without bound have covering parameters [[18m,4,6]]₃, according to the analytic proof.
2. **Generalized 2+4 family.** Over any prime field GF(p), the base distance grows at least linearly in s, whereas the degree-p cover has a logical witness of weight p.
3. **Exact-distance refinements.** Selected characteristics and parameters attain explicit base-distance formulas.
4. **Low-weight exclusion.** Uniform ternary trinomial codes exclude certain low minimum distances under the stated hypotheses.

The arguments address the lower distance inequality in Conjecture 2 of [Symons, Rajput and Browne](https://arxiv.org/abs/2511.13560). These results are about mathematical quantum error correction, not hardware performance.

## Reproduction

- [Consolidated proof](v03/manuscript_v03.md)
- [Generalized finite checker](v03/verify_generalized.py) and [recorded output](v03/generalized_verification.json)
- [Strict ternary finite checker](v03/verify_independent.py) and [recorded output](v03/strict_verification_replay.json)

[One-command reproduction](v03/replay_all.py): `python3 replay_all.py` from the v03 directory. [Citation metadata](v03/CITATION.cff).

Both checkers use Python 3 and its standard library; run with assertions enabled. Together they replay fourteen parameter configurations over GF(2), GF(3), GF(5) and GF(7), checking ranks, connectivity and explicit logical witnesses. They do not independently compute all minimum distances or certify the general analytic proofs. The original local exhaustive-search files have not been recovered. The complete versioned PDF and source archive are available at the DOI.

- [Supplemental finite distance certificate](v03/verify_finite_distance.py) and [output](v03/finite_distance_verification.json), added 17 December: base [[2058,2,d]] with d ≥ 10; cover [[6174,4,6]], via bounded syndrome search and stabilizer-span checks. Separate from the original v0.3 archive.

## Dissemination and review

- [Zenodo v0.3](https://zenodo.org/records/25308524), published 16 December 2026; [earlier v0.2](https://zenodo.org/records/25306487) remains an archival version.
- Hexagon **2612.03066**: revised consolidated package received and server PDF compiled successfully; public moderation pending.
- [aiXiv:2612.06096v2](https://aixiv.online/abs/2612.06096): consolidated version with PDF and source; [public quantum-physics listing](https://aixiv.online/list/quant-ph) confirmed 17 December 2026.
- [Delphi Science — consolidated revision](https://delphi.science/r/zenodo/25308524).
- [ORCID research profile](https://orcid.org/0009-0005-1975-9900).
- [QIQCOP Zoo proposal #218](https://github.com/Naixu-Guo/quantum-open-problems/issues/218): submitted, open; catalog inclusion and mathematical assessment pending.
- Editorial story proposals: [QuantumNews](https://quantumnews.ai/contact/) and [Quantum Spectator](https://quantumspectator.com/contact/) confirmed receipt via their web forms. No editorial publication or citation confirmed.
- [Post-Cutoff catalogue submission](https://github.com/icyklop/ai-math-catalogue/issues/7), external assessment pending.
- [Reddit discussion](https://www.reddit.com/r/QuantumComputing/comments/1ymk4oy/can_a_connected_degreethree_cover_reduce_the/) · [X](https://x.com/Aleksandrffi/status/2133302289062572077) · [Bluesky](https://bsky.app/profile/gaifi.bsky.social/post/3n4sv54kroc2s) · [Bluesky v0.3 update](https://bsky.app/profile/gaifi.bsky.social/post/3n4u5md5nc22b) · [Accessible explanation](https://gaifi2.wordpress.com/2026/12/16/can-graph-covers-make-quantum-codes-less-robust-a-candidate-infinite-counterexample-family/).

The project lead confirms completed human review of the mathematical work. The contribution statement is in the manuscript and Zenodo metadata. Independent external peer review and scientific priority remain unestablished.

Historical strict-family source: [THEOREM.md](THEOREM.md).
