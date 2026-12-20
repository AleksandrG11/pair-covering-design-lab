# Candidate lower bound C(29,6,2) >= 30

Status: complete computational replay, **not externally peer reviewed and no claim of novelty or priority**. This is a reproducibility package for a lower-bound candidate, not a grant award. AI-assisted preparation; personal contribution and authorship attestations must be documented by the contributor.

## Necessary conditions
With 29 points and block size 6 each point occurs in at least ceil(28/5)=6 blocks. Thus fewer than 29 blocks are impossible by summing point incidences. If 29 blocks exist, each replication is exactly 6. For binary incidence B, BB^T=J+5I+A, where A is the symmetric loopless excess multiplicity matrix (row sum 2). Its components are cycles of length at least three and doubled edges (length two). D=5I+A is positive definite; BB^T is positive definite and B is invertible, so distinct columns are required. D has row sum 7. The determinant condition is det(BB^T)=36 det(D)/7, a nonnegative integral square. Sherman-Morrison gives (BB^T)^(-1)=D^(-1)-J/252. Thus any column x of weight six obeys x^T D^(-1)x=8/7, and any distinct pair of columns obeys x^T D^(-1)y=1/7. All row/edge pair moments derive from BB^T. The per-component and joint certificate tests enforce necessary conditions, not sufficient conditions.

For the two last profiles, choose a doubled edge; some column contains both endpoints. Under the component dihedral maps and permutation of equal-length components, the enumerated anchor key is complete. For each representative column, every compatible weight-six column is enumerated. Either a required pair has insufficient compatible columns, or an explicit integer pair-weight inequality has nonnegative minimum on every compatible column and strictly negative total required moment. The exact arithmetic, two known-positive cyclic controls, and certificate outputs are in the files.

## Reproduce
Use Python 3.10+ standard library; from this folder run:
```
python verify_all_c29.py
```
The screened bank is regenerated if not cached. The included numerical proposal script is optional and needs NumPy; the certificate replay does not. The exact replay checks all 847 cycle profiles: 423 determinant, 172 absent admissible column, 246 component moments, 4 joint integer separations and 2 anchored profiles (3 anchor orbits). Zero unresolved in this computational case split. Independent review of the mathematical reductions, source provenance/credit, and the current covering tables is still needed. The upper bound and exact value are not claimed here.
