# Exact finite distance replay and an odd-orbit obstruction for weight-six CSS group lifts

Research draft, 17 December 2026. AI-assisted computation and derivation; no claim of peer review or scientific priority. The starting sparse 5x12 pair-partition template is the published template in unitaryfoundation/qldpc-challenge, notes/348-58-11.md, based on Okada–Kasai arXiv:2607.14091. The finite lifts in this note use PSL(2,11), order 660. We do not claim asymptotically good codes or a world record.

## Replayed finite parameters

Every row has weight six. The native sparse search reconstructs the binary matrices, checks commutation, connectivity and exact ranks, and exhausts both sectors at radius d−1 using 12 translation anchors in each. At radius d it finds and checks a nontrivial logical. Eight tuples of generator indices (ordering defined in free_lift.group) were replayed:

| tuple | n | k | d |
|---|---:|---:|---:|
| 16,107,211,144 |7920|1320|13|
| 36,1,402,499 |7920|1320|13|
| 16,43,240,527 |7920|1320|14|
| 16,43,432,350 |7920|1320|15|
| 16,50,500,437 |7920|1320|15|
| 16,17,576,267 |7920|1320|15|
| 16,31,72,356 |7920|1320|15|
| 1,127,76,356 |7920|1320|15|

The first two d=13 cases reproduce prior HP search results. The subsequent cases resolve formerly unknown distances. These are eight assignments, not a claim of eight inequivalent codes under every possible automorphism. The C++ search is a separate implementation of connected-support exact search, not an independent SAT/LRAT certificate. Python verifies every displayed nontrivial witness. `native_audit.json` contains raw runs; `orbit_audit.json` contains the independent matrix and witness checks. Unknown or timeout is never treated as exclusion. The exactness argument relies on the following complete search: a minimum nontrivial logical has connected support in the data–opposing-check incidence subgraph (otherwise some smaller connected component is nontrivial). Translation puts a vertex of its first occupied block at group identity. Start from that vertex. At each unsatisfied parity row, a completion must include at least one still available incident variable. Branch over these variables with disjoint exclusion of previous choices; a zero syndrome permits a direct stabilizer-membership test. The pruning by max column degree and remaining weight is necessary for any completion. Every anchor is exhausted unless a limit is reported.

## Odd-orbit upper-bound lemma

Let a binary CSS base satisfy X Z^T=0, and let a finite permutation lift also satisfy CSS commutation, with one permutation per nonzero base entry. Choose a connected subset S of data types such that every opposing base check meets S in 0 or 2 types, and the binary indicator of S is outside the base same-sector stabilizer rowspace. Each opposing check with two types induces a perfect matching between their lifted fibers. The resulting graph on lifted data vertices has components projecting onto all of S, with the same number q of vertices over every type: each matching restricts to a bijection on a connected component. Its indicator has zero opposing syndrome. If q is odd, summing each fiber modulo two maps the indicator to the base indicator of S. Fiber summation maps every lifted same-sector stabilizer row to its base row. Therefore the component indicator is nontrivial and d <= q|S|. This is a sufficient condition, not an exact distance formula; no conclusion follows when q is even. For a regular group lift the components over a connected S are translates, so a single component suffices. This yields a fast prefilter based on graph traversal or subgroup orbits, without exact distance search.

For the sparse template, S={1,3,7} in the X sector meets Z rows 0,3,4 in pairs and no other row. Its base indicator has nonzero rowspace residue 84 (integer bitset convention). The cycle voltage is d^-1 c d where c,d denote generator labels 58,59. The component sheet count equals ord(c). Thus for odd ord(c), d_code <= 3 ord(c). In particular ord(c)=5 forces d_code<=15. For the five exact-distance-15 cases the independently verified orbit bounds equal 15. Enumeration gives 13 connected qualifying supports per sector. The filter independently verifies its certificates by syndrome and stabilizer nonmembership on the eight lifted matrices. The lemma should be compared to existing voltage-graph and quantum-code distance bounds before novelty is asserted.

## Reproduction

Python 3, NumPy, g++ with C++17. Run `python replay.py` from this directory; the script reconstructs all matrices and replays the 16 finite radius tests. Run `python orbit_filter.py` for the witness and orbit audit. All code is included; no paid service or credentials needed. The source components include the prior template construction and native enumerator. The data and proof are a scientific draft, not a claim of independently refereed discovery.

Public base source: https://github.com/AleksandrG11/pair-covering-design-lab/tree/0eb40569c68972ecb88b7f2e72f854c56413589b/research/2026-12-16-pp-native-census . The full evidence ZIP accompanies this note; source archive SHA-256 b89d799c2735426aae0969d342248edf1cea42ebd1d16d70cf70707df02fbbb9. The exact-distance replay is also included in the evidence archive.
