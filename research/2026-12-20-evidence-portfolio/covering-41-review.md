# Candidate exclusion of a 41-block (41,7,2) covering — review note
20 December 2026 • AI-assisted computational investigation • candidate argument, not an accepted theorem

The question is whether 41 blocks of seven points cover every pair of 41 points. Counting forces replication seven if such a covering exists. The incidence matrix B is square, and E = BB^T - 6I - J has diagonal zero and off-diagonal nonnegative integer entries of row sum two. Consequently the excess consists of cycles or double edges.

The completed internal replay summary records 7,245 partitions into parts at least two: 2,075 simple and 5,170 with double edges. The simple-case argument requires a separate review of the determinant, row-moment, common-component and cyclic-search exclusions. In the nonsimple case the summary reports 2,587 determinant exclusions, 787 no-admissible-column exclusions, 1,761 component-moment exclusions, and 35 exact Farkas replays. These counts sum to 5,170. The code attempts to derive the necessary quadratic column condition x^T (6I+E)^(-1) x = 9/8 and then use exact subset enumeration and joint moments. The proof draft treats the 35 certificates as integer separating vectors, not numerical LP assertions.

A third-party 42-block construction was checked in the earlier internal package against all 820 pairs; that construction is not claimed as this project's work. If the lower-bound argument is complete and correct, and the external upper construction is valid, equality follows. Current literature priority, completeness of the enumeration and the prior mathematical reductions need independent review. Neither novelty nor equality is asserted as established here.

Relevant existing literature: Francetić, Herke and Horsley, *More nonexistence results for symmetric pair coverings*, Linear Algebra and its Applications 487 (2015), https://arxiv.org/abs/1505.05949. Reference upper constructions: https://irsi.ai/tables.html.

The following linked [internal proof draft](covering-41-proof-draft.md) is provided as a review artifact; the exact receipt summary is [here](covering-41-replay-summary.json). The source program and full certificate bank have not yet been released in this note.
