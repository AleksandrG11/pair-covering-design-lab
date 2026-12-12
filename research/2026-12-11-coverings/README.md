# Two explicit 36-block pair coverings

Computational certificates for C(58,11,2) <= 36 and C(63,12,2) <= 36. Each covers every unordered point pair, using 36 distinct blocks. Both match the 36-block upper bounds already listed in the live Covering Repository, credited there to Hossein F on 23 October 2026 (catalogue links: [(58,11,2)](https://www.coveringrepository.com/systems.aspx?v=58&k=11&t=2&m=2), [(63,12,2)](https://www.coveringrepository.com/systems.aspx?v=63&k=12&t=2&m=2); [cited deposit](https://doi.org/10.5281/zenodo.23489072)). Live catalogue checked 12 December 2026. The historical snapshot of the La Jolla repository reports 37 blocks, but that is not the current best bound. These files document computationally verified examples, not novel improvements or a claim of priority. Both examples are inequivalent to their counterparts in Farahani’s v1.5.1 archive. [See the calculation and reproduce it](comparison.md).

## Reproduce

From this directory, use Python 3.10+ without optimization:

```sh
python3 anc/verify.py
python3 anc/verify_quotient.py
```

The first checks the complete pair coverage and multiplicity histograms; the second expands the weighted quotient constructions and checks that they reproduce the full block lists. Expected results: 1653 and 1953 pairs covered; 40 and 44 quotient classes. See main.tex for the technical note. This is a public computational research artifact, not a peer-reviewed publication. Research and drafting were substantially AI-assisted; personal mathematical understanding has not been established.
