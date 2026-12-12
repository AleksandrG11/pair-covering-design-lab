# Integer triangular determinant certificate

A second short certificate for the existing [order-10 Latin-square construction](https://hexagonmath.org/2612.01277v1). This is supplementary verification, not a separate new numerical bound.

The integer matrices A, E and U in certificate.json satisfy:

- A is Latin on the symbols 1 through 10.
- E is lower triangular, U is upper triangular, and E A = U.
- det E = 808142917892102167119708163200, which is nonzero.
- det U = 29893241444602912100571624528160650240000.
- By determinant multiplicativity and the diagonal-product formula for triangular matrices, det A = det U / det E = 36,990,043,200.

Run `python verify.py` using Python 3.8+; the verifier checks all 100 multiplication entries and includes five deliberately corrupted certificates. The proof uses only finite integer arithmetic and standard determinant identities. This is not an independent review or a proof of maximality. A Lean formalization is being investigated; this directory does not claim Lean acceptance. The work is supplementary to the contribution disclosure in the source paper.
