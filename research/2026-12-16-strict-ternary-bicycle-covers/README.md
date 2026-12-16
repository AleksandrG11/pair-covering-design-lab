# Connected three-sheeted covers of ternary bivariate bicycle quantum codes

[Research preprint (Zenodo DOI)](https://doi.org/10.5281/zenodo.25306487) · [Analytic proof](THEOREM.md) · [Finite verification](verify_independent.py)

## Main result

The proposed theorem constructs connected degree-three, term-preserving Tanner graph covers with strict uniform 3+3 checks over GF(3). For m=7^j, j≥3, the base code has parameters [[6m,2,d]]₃ with d≥floor(a/2)+1, a≈√m, while the covering code has parameters [[18m,4,6]]₃. The ratio of distances therefore tends to zero at fixed covering degree if the analytic proof is correct.

The construction targets the lower distance inequality in Conjecture 2 of [Symons, Rajput and Browne](https://arxiv.org/abs/2511.13560). It concerns mathematical quantum error correction, not hardware performance.

## Reproduce the finite checks

Run with Python 3, assertions enabled:

```sh
python3 verify_independent.py
```

The standard-library checker covers finite ranks, connectedness, a weight-six logical witness and rejection of a corrupted cycle. It does not independently establish the exact distance or prove the infinite theorem. Full manuscript, original source and recorded output are available in the DOI deposit.

## Dissemination and review

- [aiXiv:2612.06096](https://aixiv.online/abs/2612.06096), linked preprint record with timestamp and metadata hash; public listing check pending.

- [Delphi Science index and scientific discussion](https://delphi.science/r/zenodo/25306487).
- [ORCID research profile](https://orcid.org/0009-0005-1975-9900), preprint imported by DOI.

- [Zenodo preprint v0.2](https://zenodo.org/records/25306487), published 16 December 2026.
- Hexagon submission **2612.03066**, receipt confirmed; awaiting moderation.
- [Post-Cutoff catalogue submission](https://github.com/icyklop/ai-math-catalogue/issues/7), pending external assessment.
- [Scientific discussion on Reddit](https://www.reddit.com/r/QuantumComputing/comments/1ymk4oy/can_a_connected_degreethree_cover_reduce_the/), awaiting moderation when last checked.
- [X](https://x.com/Aleksandrffi/status/2133302289062572077) · [Bluesky](https://bsky.app/profile/gaifi.bsky.social/post/3n4sv54kroc2s) · [Accessible explanation](https://gaifi2.wordpress.com/2026/12/16/can-graph-covers-make-quantum-codes-less-robust-a-candidate-infinite-counterexample-family/).

The project lead reports human review has been completed. The contribution statement is provided in the manuscript and DOI metadata. Independent external review and scientific priority remain unestablished.
