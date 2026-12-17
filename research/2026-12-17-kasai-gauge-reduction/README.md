# Six-generator reduction and degree-eight growth bound for the square-zero APM–PP family

Research draft, 17 December 2026. AI-assisted derivation and computational verification. No claim of peer review, priority, sharpness or engineering usefulness of the numerical bound.

## Result

For the specific matching array and fixed slope vector of the main APM–PP family of Kenta Kasai, arXiv:2611.28847, with P=192*2^t, D=96*2^floor(t/2), D^2=0 modulo P, the union-of-checks qubit graph admits a uniform degree-eight polynomial ball bound. This sharpens the earlier coarse degree-144 estimate:

    F(r) = 16 (12r^2+1) sum_{j=0}^6 2^j binom(6,j) binom(8r,j).

Consequently the minimum distance satisfies d < 2^87 for every t, and at least k/2 canonical logical X/Z pairs admit representatives of weight < 2^104. These constants remain far too large for practical distance prediction; the question of a useful sharp bound remains open here.

The result uses only the pinned matching array and slopes, square-zero arithmetic and CSS commutation, not the particular values of the shift vector theta.

## Gauge and word certificate

Use 0-based check row i=0,...,5 and qubit type j=0,...,7. Let f_ij be the published affine map from qubit index to check index. Fix r=3,c=2. Relabel qubit coordinates by f_rj and check coordinates by f_rc f_ic^-1. Thus the new block maps are g_ij=f_rc f_ic^-1 f_ij f_rj^-1. The entire row r and column c become identity. The paired cancellation relations g_(3+b,u) g_(a,u)^-1 g_(a,v) g_(3+b,v)^-1=1 remain valid, since the changes of qubit coordinates cancel and the same left and right factors are applied to the matched equalities.

Index block maps by 8i+j+1. There are initially 35 non-tree maps. The included gauge_presentation.json gives 29 word elimination steps: at each step a relator contains a generator exactly once, permitting its exact expression as a word in remaining generators. After substitution and free/cyclic reduction, the six remaining maps are indexed 4,16,38,42,44,46 with slopes s=(1,0,3,0,3,2). Every one of the 48 maps has the explicitly recorded word expression, and seven residual relators hold. certificate_check.py replays every elimination from the original 36 matching relations, rather than assuming a presentation found by heuristic search.

Write the six remaining maps as u -> (1+D*s_i)u+b_i. An evaluated word has normal form

    (v,c): u -> (1+D*s dot v)u + sum_i (v_i+D*c_i)b_i.

Appending a signed generator on the right updates v_i by e and c_i by e*(s dot v)+s_i*[e=-1]. In particular, direct induction gives the integer identity

    2*s dot c = (s dot v)^2 - sum_i v_i*s_i^2.

Composition of two normal forms gives v=v1+v2 and c=c1+c2+(s dot v1)*v2. The seven residual relators have v=0; six nonzero central coefficient rows form the matrix C in gauge_verified.json. Their images D*(C b) vanish modulo P. They annihilate both s and l=(2,1,-1,1,0,0). The Smith diagonal is (1,1,1,2,0,0). Independently, the gcd of all 4-by-4 minors is 2, and the independent annihilating forms establish rank at most 4; hence rank is exactly 4. Thus the row lattice of C has index 2 in its saturation, the common integer kernel of the two forms. For fixed v and l dot c, the identity above fixes s dot c. Such coefficient vectors have at most two classes modulo the row lattice, and all coefficient vectors within a class evaluate to the same affine map. This does not assume that the actual cyclic translation subgroup has bounded order.

## Ball count and distance bound

Every qubit graph step follows g_(i,j')^-1 g_(i,j). Direct normal-form replay of all ordered pairs of different columns in each of six check rows gives

    ||v_step||_1 <= 8,
    |s dot v_step| <= 4,
    |l dot v_step| <= 3,
    |l dot c_step| <= 6.

Under successive composition, |l dot c| is at most 6r+12*r*(r-1)/2 = 6r^2, while ||v||_1 <= 8r. The exact number of six-dimensional integer vectors of L1 norm at most 8r is sum_j 2^j binom(6,j) binom(8r,j). Counting eight possible terminal qubit types, at most two central classes, and at most 12r^2+1 central coordinates proves F(r). It is an upper bound even if different words give identical endpoints.

Apply the peeling and linear-complement argument in the previous note (https://github.com/AleksandrG11/pair-covering-design-lab/blob/9aa4bd2e55ce1faf5a598ff9509b9d519bf2ee22/research/2026-12-17-kasai-structural-bound/README.md). For epsilon=1/4 and R=270, exact integers satisfy (5/4)^270>F(270) and F(270)=126532950258578168374366480<2^87. Retain disjoint pieces of size at most F(270) and delete shells T with |T|<=n/5<k, since k>=n/4. A nonzero logical class represented by a vector vanishing on T exists by dimension counting. At least one restriction to a retained piece is nontrivial, since no opposing check touches distinct pieces. This gives d<=F(270)<2^87.

For epsilon=1/16 and R=1187, (17/16)^1187>F(1187)=17637282515478700150742614283728<2^104. Then |T|<=n/17 and the pairing theorem of the preceding note gives at least k-2|T|>=k/2 canonical pairs supported on individual retained pieces. Both constants are checked by integer exponentiation, without floating point.

## Reproduction

Pinned input rule from https://github.com/kasaikenta/apm-pp-distance-extensions/blob/02401b91357392409ae32bcc660e325ea3876691/data/rules/main.json . The matching array and slopes originate with the published authors; this reduction and certificate are a research extension.

Run `python3 certificate_check.py` using Python 3.10+ and the two included JSON files main.json and gauge_presentation.json. It checks all elimination steps, relators' central coefficients, maximal-minor gcd and transition bounds, and verifies the integer numerical inequalities. It does not require NumPy or SymPy. A second implementation used the upstream Smith routine and checked all actual affine maps and 384 ordered transition pairs at each t=0,...,20, including P=201326592, with zero discrepancies. To rerun gauge_verify.py and odd_orbit_search.py, obtain verify.py and zsnf.py from the pinned upstream commit's scripts directory and place them next to these files. The former checks the actual shifts generated by the upstream rule. Finite controls are not the proof of the infinite statement.

A separate negative experiment covered 4,049,556 pairing patterns (96,418 per sector at 21 sizes) for 2,4,6 selected block types and one point per type in the quotient Z/(P/3); 12,056 passed the first modular screen. No compatible connected pattern was found. Lifting such a pattern to three points per type would have given a verified nontrivial logical operator of weight 6,12 or 18 by its nonzero, non-all-ones block parity. This negative result does not certify any distance lower bound and does not exclude other short logical patterns.

The result is an exact structural refinement of the existing separator argument. It neither proves a useful sharp upper bound nor establishes the novelty of separator arguments in quantum coding theory. External specialist review remains necessary.
