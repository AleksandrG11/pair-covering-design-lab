# Eight fixed Gram candidates excluded by exact permutation-column tests

Technical research checkpoint, 12 December 2026. This is a follow-up to [the order-10 determinant note](https://hexagonmath.org/2612.01277v1), not a claim to have settled the maximum.

For a nonsingular Latin matrix L of order 10 on 1,...,10, put G = LL^T. Every column x of L is a permutation of 1,...,10 and satisfies x^T G^{-1} x = 1, because L^T G^{-1}L = I. Hence at least ten distinct permutation vectors must satisfy this equality. For each candidate in candidates.json, G is obtained by adding 293 to every entry of its centered Gram matrix. The exact determinant of G equals the square of the reported candidate determinant.

The finite campaign for the (12,0,0,0) anomaly sector reports 42,399,783 orbit classes and 1,482,602,462 matrix checks, with no held cases; a second arithmetic audit reports the same counts. Eight saved square-determinant candidates were then tested against all 10! permutations. Seven admit zero unit-norm columns and the eighth admits six. None can be realized by a Latin square. The matrix-level test uses exact rational inversion, modular necessary conditions and unbounded integer checks of the surviving columns.

## Reproduce

```sh
python -m pip install numpy
python verify.py
```

The portable verifier was run successfully on the research workstation. It checks the eight fixed candidates and a positive control. It does **not** independently regenerate the 42 million orbit classes, replay the full enumeration, establish global coverage of all anomaly sectors, or prove a new global determinant bound. The campaign totals are reported receipts. The current global lower bound claim remains the explicit construction, not a proven maximum. Research and preparation involved substantial computational and AI assistance; independent human review is pending.
