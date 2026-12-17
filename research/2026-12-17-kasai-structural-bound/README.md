# Uniform bounded distance and localized canonical logical pairs in square-zero affine permutation CSS families

Research draft, 17 December 2026. AI-assisted derivation and computation; not independently refereed. This note addresses the existence of a finite structural upper bound, not the unknown sharp bound or convergence/attainability. Priority and overlap with existing separator and low-weight-basis results require specialist review.

## 1. Problem and sources

Kenta Kasai, *Increasing Quantum LDPC Code Distance through Explicit Extensions*, arXiv:2611.28847 (21 November 2026), Eq. (8) and Section 4, asks about a size-independent structural distance bound for its main APM–PP family and distance improvement toward it. Its main family has P_t=192·2^t, D_t=96·2^floor(t/2), D_t²=0 modulo P_t, J=3 and L=8. Its binary CSS matrices have 3P_t rows per sector and 8P_t columns. Thus k>=2P_t, even without full row rank. The affine blocks act by f_i(u)=(1+D_t s_i)u+b_i modulo P_t. The 48 integers s_i are fixed; the published main rule has max |s_i|=4. The shifts b_i may vary arbitrarily with P_t in the argument below.

Primary source: https://arxiv.org/abs/2611.28847
Pinned construction rule: https://github.com/kasaikenta/apm-pp-distance-extensions/blob/02401b91357392409ae32bcc660e325ea3876691/data/rules/main.json
Related prior graph-separator methods: N. Baspin and A. Krishna, *Connectivity constrains quantum codes*, Quantum 6, 711 (2022), https://doi.org/10.22331/q-2022-05-13-711. The argument here is a self-contained application of elementary separator reasoning; it does not claim novelty of the general separator principle.

## 2. Uniform growth lemma

Work over Z/PZ, with D²=0. There are at most m affine block maps f_i=(1+D s_i,b_i), with integer |s_i|<=S and S>=1. All maps are permutations, since (1+D s_i)^(-1)=1-D s_i. A commutator f_i f_j f_i^(-1) f_j^(-1) is translation by D(s_i b_j-s_j b_i), and such translations commute with every generator. This also establishes class-at-most-two nilpotence. The following explicit bound does not require a presentation of the group or independent commutator generators.

Every word of length ell in the maps and their inverses can be written as the affine map

    u -> (1+D sum_i v_i s_i)u + sum_i (v_i+D c_i)b_i  (mod P),

where v_i and c_i are integers satisfying sum_i |v_i|<=ell and sum_i |c_i|<=S ell(ell+1)/2. To see this, append f_i^e on the right, e in {-1,1}. If s=sum_j v_j s_j is the previous slope coordinate, update v_i by e and c_i by e*s+S_i*1_{e=-1}, where S_i=s_i. This follows from the inverse's translation -b_i+D s_i b_i. At step j the absolute increment of c_i is at most Sj, since the previous slope coordinate has absolute value at most S(j-1). Induction proves the claimed representation and bounds. This proof uses scalar commutative arithmetic modulo P, not matrix-valued noncommuting slopes.

Let G be the graph on qubit coordinates (block column, lift index) in which every pair of distinct qubits in a common X OR Z check is adjacent. A single graph step is the composition of one block map and the inverse of another, since both coordinates map to the same check index. Any path of length r therefore evaluates a word of length at most 2r. For integer r>=1, the coordinate of an endpoint is determined by its block column and (v,c); consequently every graph ball has size at most

    F(r)=L (4r+1)^m (8 S r²+1)^m.

This is uniform in P, D and every shift. It is an upper bound, not a claim that all coefficient choices give distinct endpoints. A ball in an induced subgraph is contained in the ball of the same radius in the full graph; hence the same upper bound applies. Using the union of both check graphs is legitimate and is needed below for both sectors simultaneously.

## 3. Peeling lemma

Suppose every ball in every member of a finite graph family has size at most a common polynomial F(r). Fix epsilon>0. Choose an integer R>=1 with (1+epsilon)^R>F(R); such an R exists since exponential growth dominates any fixed polynomial.

Start from any vertex of any nonempty induced subgraph. If each of the first R shells had more than epsilon times its preceding ball's size, then the radius-R ball would have more than (1+epsilon)^R vertices, a contradiction. Thus for some r<R, |B(r+1)\B(r)|<=epsilon|B(r)|. Retain B(r), delete its shell, and remove both from the currently active induced graph. Repeat until it is empty.

The retained pieces U_i are disjoint and have no edges between distinct pieces in the full graph, because every neighbor of each retained piece in the remaining graph was deleted with its shell. Each has at most F(R) vertices. If T is the union of deleted shells, then |T|<=epsilon sum_i |U_i|<=epsilon n. The procedure terminates even for a disconnected graph. The argument requires only an upper bound on induced-subgraph balls, not a doubling or lower growth bound.

## 4. Localized logical-pair theorem

Let H_X H_Z^T=0 over F_2 and let Q_X=ker H_Z / row H_X, Q_Z=ker H_X / row H_Z. Each has dimension k=n-rank(H_X)-rank(H_Z). The binary dot product induces a nondegenerate bilinear pairing Q_X x Q_Z: a member of ker H_Z pairing trivially with all ker H_X is in row H_X, and conversely.

Choose a linear complement L_X of row H_X in ker H_Z. Restriction to T has rank at most |T|, so its kernel has dimension at least k-|T|. Every vector in that kernel is supported on the union of U_i. Its restriction to any U_i is individually in ker H_Z, since an opposing check cannot contain qubits in distinct retained pieces. Thus the span A of logical X classes with representatives supported on individual U_i has dimension at least k-|T|. The same proof in the other sector gives dim B>=k-|T| for the span of local logical Z classes.

In the perfect k-dimensional pairing, the radical of the restriction to A x B on the A side is A intersect B^perp, of dimension at most k-dim B. Hence its rank is at least dim A+dim B-k>=k-2|T|. Since X and Z representatives from different U_i have disjoint supports, their pairings vanish. Choose spanning lists of representatives in each piece. The cross-pairing matrix of all lists is block diagonal; its rank is the sum of the ranks of the blocks, even if the original spanning lists are redundant. In each block elementary binary row and column operations give that many identity pairs. These operations only combine representatives supported in the same piece. Their pairing matrix over all pieces is the identity, so the selected classes are independent and form mutually canonical X/Z pairs.

Therefore there are at least max(0,k-2|T|) canonical logical pairs, each of whose two representatives has weight at most F(R). In particular, whenever k>2|T|, the minimum distance is <=F(R). For any fixed rate lower bound rho>0 and desired fraction 1-delta, take epsilon<=delta*rho/2; the bound is independent of blocklength. This establishes existence of almost-complete uniformly bounded-weight paired logical lists, not necessarily a complete basis.

## 5. Explicit specialization to Kasai's main family

For the pinned rule L=8, m=48, S=4, k>=n/4. Take epsilon=1/16 and R=40000. Then 4R+1<2^18 and 32R²+1<2^36, giving F(R)<2^(3+48*(18+36))=2^2595. Also (17/16)^12>2, so (17/16)^R>2^3333>F(R). The peeling and pairing theorem produces at least k-2n/16>=k/2 canonical pairs with both representatives of weight <=2^2595 for every t. In particular, d_t<=2^2595 for every t. This is a deliberately coarse existential bound, not a useful engineering estimate. It proves the size-independent upper-bound portion of the stated question under the published rule. It does NOT determine the optimal constant or prove improvement toward a limiting value.

## 6. Computational controls and limitations

The pinned public generator was executed at t=0,1,2,3,4 (P=192,384,768,1536,3072). The independent checks reconstructed both matrix ranks, checked all opposing syndromes of stabilizer rows, verified 54,144 centrality identities per instance and 500 random signed words per instance against the explicit recurrence. All passed. The measured k values were 388,772,1540,3076,6148. Greedy peeling and direct local logical witness extraction were also tested on all five; those witnesses are upper bounds only. A separate exact binary pairing-rank calculation passed 800 small random matrix controls and all five generated instances. The observed local pairing ranks were 388,772,1540,3076,6148; those finite partitions contained only one large retained piece, so the finite tests do not demonstrate practically low-weight bases. The mathematical bound is independent of those tests.

Two AI adversarial reviews were obtained. One correctly validated the affine commutator and separator argument, but proposed an unjustified degree-3 growth bound and a purported Fourier-derived small constant. Those are rejected: even a cyclic group with m varying generators {1,B,...,B^(m-1)} and modulus exceeding B^m can have at least binomial(r+m,m) distinct elements in a radius-r ball when B>r; cyclicity alone is not a uniform small-degree growth bound. Over characteristic two, even-order Fourier decomposition also requires care. The other review incorrectly treated the integer slopes as possibly noncommuting, asserted induced-subgraph balls need not obey an ambient upper bound, and mistook contradiction for circular reasoning. The explicit recurrence, set inclusion, and linear dimension/pairing arguments above resolve these objections. AI feedback is not independent academic peer review.

The core proof uses elementary established ideas. A specialist should check the precise conjecture interpretation and prior-art overlap before any priority claim. No assertion is made that the bound is sharp, that the conjectured improvement is proven, that this is a major breakthrough, or that an external expert endorses it.