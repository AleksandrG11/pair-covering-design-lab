# Verify the Latin-square witness in seconds

Download `verify.py` and run `python verify.py` (Python 3.8+, standard library only). The matrix is from [Hexagon 2612.01277v1](https://hexagonmath.org/2612.01277v1). It is checked for the Latin property and its determinant is evaluated both by rational elimination and modular elimination with Chinese remainder reconstruction.

| Prime | Determinant residue |
|---:|---:|
| 100003 | 33533 |
| 100019 | 16430 |
| 100043 | 44337 |

The product of the primes is 1,000,650,100,302,451. Hadamard's inequality bounds the absolute determinant by 385^5 = 8,458,700,490,625 because every row contains 1 through 10. Since the modulus exceeds twice that bound, the residues uniquely determine the integer determinant within the bound. Reconstruction gives +36,990,043,200. An invalid matrix is rejected even under `python -O`.

This verifies an explicit lower-bound witness, not maximality or global novelty. This supplementary checker was generated with AI assistance; it is not an independent human review. [Full deposit](https://doi.org/10.5281/zenodo.25070622) · [External catalogue suggestion](https://github.com/icyklop/ai-math-catalogue/issues/1).
