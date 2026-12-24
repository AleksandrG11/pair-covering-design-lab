# C(36,7,2) = 33 and C(49,8,2) >= 45

Aleksandr Gaifi (ORCID 0009-0005-1975-9900). 11 December 2026, revised 24 December 2026.

[Paper (PDF)](paper.pdf)

A computer-assisted proof that there is no 32-block (36,7,2) covering and no 44-block (49,8,2) covering. With Michael Dambmann's published 2008 construction of 33 blocks (not a new contribution) this gives C(36,7,2) = 33; it also gives C(49,8,2) >= 45. Archived baseline: [La Jolla Coverings Repository](https://doi.org/10.5281/zenodo.24119701).

Download [covering_lower_bound_review_v1.zip](covering_lower_bound_review_v1.zip), extract it, and run `python check_all.py` (Python 3.10+, no -O). It regenerates all 52 degree profiles and the 51-branch inventory, checks the exact rational certificates, reruns the residual Gram searches and tests a deliberately invalid certificate.

Joint human-AI work: the author directed the project and checked the work; AI systems substantially produced the arguments, code and text. Not peer reviewed or formalised in a proof assistant; corrections are welcome through this repository's issues.

Archive SHA-256: 9b111f273afcd0c09749638f6764f4ac327dd922a92004952230fcbbca4925a2.

## Live catalogue cross-check (12 December 2026)

The current Covering Repository still lists 32–33 for [(36,7,2)](https://www.coveringrepository.com/systems.aspx?v=36&k=7&t=2&m=2) (33-block construction credited to Michael Dambmann, 25 November 2008) and 44–49 for [(49,8,2)](https://www.coveringrepository.com/systems.aspx?v=49&k=8&t=2&m=2) (49-block cyclic construction credited to Colin Barker, 27 November 2008). Thus the two exclusion targets remain meaningful relative to that live catalogue. This is a dated catalogue comparison, not an exhaustive literature search or a third-party proof endorsement.
