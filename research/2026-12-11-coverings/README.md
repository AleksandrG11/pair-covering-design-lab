# Two explicit 36-block pair coverings

Computational certificates for C(58,11,2) <= 36 and C(63,12,2) <= 36. Each covers every unordered point pair, using 36 distinct blocks. Both improve the upper bound of 37 in the 2026-11-10 archived La Jolla Coverings Repository (https://doi.org/10.5281/zenodo.24119701); current world priority and optimality are not established.

## Reproduce

From this directory, use Python 3.10+ without optimization:

```sh
python3 anc/verify.py
python3 anc/verify_quotient.py
```

The first checks the complete pair coverage and multiplicity histograms; the second expands the weighted quotient constructions and checks that they reproduce the full block lists. Expected results: 1653 and 1953 pairs covered; 40 and 44 quotient classes. See main.tex for the technical note. This is a public computational research artifact, not a peer-reviewed publication. Research and drafting were substantially AI-assisted; personal mathematical understanding has not been established.
