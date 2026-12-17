# Distance-16 weight-six CSS group lift and canonical support pruning

Research draft, 17 December 2026. AI-assisted derivation and computational verification. No claim of peer review, priority, global optimality, or an asymptotically growing distance family.

## Result

Using the previously published 5-by-12 pair-partition template of Okada and Kasai (arXiv:2607.14091; the public implementation in `unitaryfoundation/qldpc-challenge`, `notes/348-58-11.md`), construct regular lifts over PSL(2,11), of order 660. The generator order and numbering are defined by `free_lift.group` and `full_relation.presentation` in the included source. For generator tuple `(1,18,233,556)` the two parity matrices have 3300 rows each of weight six, 7920 columns, and total rank 6600. Their binary CSS commutation and data-incidence connectedness are checked. This yields exactly `[[7920,1320,16]]`.

A second tuple `(1,158,387,406)` yields `[[7920,1320,d >= 16]]`, with the same row weight. Its exact distance remains unresolved in this run.

The lower bound for both is certified by complete connected-support enumeration through weight 15 in both CSS sectors, using 12 translation anchors per sector. Both the original sparse-syndrome search and a new canonically pruned implementation independently completed all 24 anchors. The original search visited 551,232,348 and 554,636,709 nodes respectively. The new search visited 314,796,938 and 320,349,775 nodes. These are finite exact-search results, not probabilistic estimates or claims of an independently refereed proof.

For the first tuple a weight-16 logical vector in the X sector has zero-based support:

`0,372,589,1216,1320,1879,1909,2013,2352,2569,3199,3672,4332,4519,4678,5035`.

Its opposing syndrome is zero and it is not in the X stabilizer row space. Both facts were checked using a separate Python bit-vector matrix construction and elimination. The lower-bound receipts are in `confirm_baseline.json` and `frontier_results.json`; the upper witness is in `confirm_canonical.json`.

## Exact pruning lemma

Let C be the opposing kernel of a binary CSS sector and S the stabilizer row space in that sector, so S is contained in C. Choose a minimum-weight vector v in C minus S, and among all minimum-weight vectors choose the lexicographically smallest *sorted support*. For any nonzero stabilizer row s, v+s is still in C minus S. Consequently

    |supp(v) intersect supp(s)| <= |supp(s)|/2.

If equality holds and the least coordinate in supp(s) is not in supp(v), then v+s has the same weight and a lexicographically smaller sorted support, a contradiction. Hence in a weight-six row a canonical minimum logical vector may select at most three coordinates, and when it selects three it must contain the least coordinate of the row.

These rules can be enforced during a monotone support search. Once a row has three selected coordinates, no further coordinate of that row may be added. If its least coordinate is absent at that moment, there is no extension obeying both conditions. The implementation maintains selected-coordinate counts and reversible blocked-coordinate counters. The rule is not an assertion about arbitrary nonminimum logical vectors.

The regular left-translation action preserves stabilizers, kernel, and weight. If the first selected coordinate of the lex-minimum support were not at group identity in its block, translate it to the identity. The translated support has an earlier first coordinate and is a contradiction. Thus the existing translation-anchor reduction remains valid with lex pruning. Connected-support enumeration is sufficient: a disconnected minimum nontrivial cycle decomposes into opposing-kernel vectors on its incidence components; at least one component is nontrivial and would have smaller weight. During enumeration, an unsatisfied check has at least one further selected variable in any completion. Branching on its available variables, excluding earlier alternatives, exhausts all such completions. The implementation stops at a zero-syndrome support; if it is a stabilizer, a larger minimum logical support containing it is impossible because subtracting it reduces weight.

The unpruned search independently confirms the two lower bounds, avoiding reliance on the new lemma alone. On the previous distance-15 control `(16,43,432,350)`, radius-14 exclusion node counts were 146,641,309 (unpruned), 107,686,879 (half-row rule), and 86,241,835 (half-row plus lex rule). This is a 41.2% reduction in enumerated nodes for that control, not a claim of identical wall-clock speedup for all instances. A separate distance-14 control `(16,43,240,527)` retained a weight-14 witness.

## Reproduction and limitations

Python 3 with NumPy, a C++17 compiler. Run `python replay_distance16.py` from this directory. The replay rebuilds the matrices and both search engines, verifies the upper witness, and runs the two complete radius-15 exclusions using both engines. It requires substantial CPU time. A resource limit produces `unknown`, never a lower bound. The second tuple's attempted radius-16 search was terminated by the overall runtime limit; no new lower bound or upper bound is claimed for it. Source includes the public base-template implementation and inherited search routines. The finite results need comparison with the best current constructions under the same constraints and external scientific review; they are not asserted to be a world record.

Previous public source and template: https://github.com/AleksandrG11/pair-covering-design-lab/tree/0eb40569c68972ecb88b7f2e72f854c56413589b/research/2026-12-16-pp-native-census . Local complete evidence archive SHA-256: cc94bcfcf2b2f6db3aab67725a7691c6f6545fb11e318bccffedf50e7c6cf11f. The archive is available with this research session; this note does not imply external review.
