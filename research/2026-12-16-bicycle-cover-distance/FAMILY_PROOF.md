# Arbitrarily severe distance degradation under fixed-degree covers of generalized bivariate bicycle codes

**Research proof draft — 16 December 2026.** Not peer reviewed; priority and originality have not been established. This construction uses two terms in A and four in B (total check weight six), not the narrower three-plus-three subclass. Computation and drafting were AI-assisted. The proof below is an analytic argument, distinct from the finite numerical tests included in this archive.

## Statement

Let p be any prime and s ≥ 2 an integer. Write q=s² and m=pq. Work over F_p. On the base group Z_m, equivalently Z_1 × Z_m, define

    A = 1 − y,
    B = (1 − y^q)(1 − y^s).

On the cover group Z_p × Z_m, define

    A' = 1 − y,
    B' = (1 − y^q)(1 − x y^s).

Use the group-algebra CSS convention with X rows (Ar,Br) and Z rows (B* r,−A* r), where * sends each group element to its inverse. Both Tanner graphs are connected, and forgetting x gives a term- and coefficient-preserving p-sheeted cover. Both have check weight six. The parameters satisfy

    base:  n = 2 p s²,  k = 2,     s ≤ d ≤ 2s+1;
    cover: n' = 2 p² s², k' = 2p,  d' ≤ p.

For p=3, d'=3 exactly (also d'=2 when p=2). Hence at fixed p, d'/d ≤ p/s → 0. In particular s>p gives a strict violation of the proposed lower distance bound. There is no positive size-independent lower ratio in this generalized (2+4)-term class. No claim is made for the strict three-plus-three subclass, for bounded-range geometric locality, for constant encoding rate, or for covers with unchanged k.

## Proof

### 1. CSS condition, graph covering, connectedness, dimension and sector symmetry

The group algebra is commutative. The matrices H_X=[M_A M_B] and H_Z=[M_B^T −M_A^T] commute in the CSS sense: H_X H_Z^T=0. Here M_A and M_B are the circulants implementing the displayed X rows. The cover follows from projection x→1: the two monomials of A' and four monomials of B' project bijectively to the distinct corresponding terms of A and B with the same coefficients. On each qudit or check vertex, every incident edge projects bijectively, including its nonzero coefficient. Each vertex has p preimages. The Tanner graph is connected: support differences in A generate the y-direction, and the difference (1,s) from B' together with (0,1) generates both directions of the cover group. In more detail, pairs of left data vertices connected to a common X-check allow translations by differences in A, and pairs of Z-check vertices sharing an appropriate left data vertex allow differences in B; equivalently a path from an X-check to another via a right data vertex gives the differences in B. Thus all X-check positions are connected, and every data vertex and Z-check is incident to that component. The analogous base graph uses only y. The four B terms are distinct since s<q and q+s<m. The same holds after lifting.

In both algebras B is divisible by A, and B' by A'. Consequently the kernel of r↦(Ar,Br) equals the kernel of multiplication by 1−y. The latter consists of vectors constant along the y-direction, one scalar on the base and p scalars on the cover. Thus X ranks are m−1 and pm−p. Z ranks are the same by inversion and swapping blocks (with a sign), so k=2 and k'=2p.

An X-type logical is represented by (u,v) with B u−A v=0, modulo (Ar,Br). Inversion and the signed swap (u,v)↦(v*,−u*) map the X sector to the Z sector, preserving support size and stabilizer membership. Hence their distances are equal. It suffices to analyze the X sector.

### 2. Base lower bound

Let S_s=1+y+⋯+y^{s−1}, N=1+y+⋯+y^{m−1}, and T=(1−y^q)S_s. Since B=A T, any X cycle has

    v=T u+cN,  c∈F_p.

Indeed the kernel of A is F_p N. A cycle of this form is a stabilizer if and only if c=0 and u(1)=0. The forward direction follows from (u,v)=(Ar,Br); conversely the augmentation-zero subspace is the image of 1−y, so u=Ar implies Tu=Br.

Suppose a nontrivial logical had total weight L=wt(u)+wt(v)<s.

If c≠0, T has weight 2s, so wt(Tu)≤2s wt(u). Adding cN gives

    wt(v) ≥ m−2s wt(u) ≥ p s²−2s(s−1) ≥ 2s,

contrary to L<s. Thus c=0 and u(1)≠0.

Project u to U in F_p[Z_q] by reducing exponents modulo q, and write F=S_s U. Then wt(U)≤wt(u). To bound wt(F), let z=S_s u in F_p[Z_m]. Since v=(1−y^q)z, write the coordinates in each residue class i modulo q as z_{i,j}, v_{i,j} for j∈Z_p. The relation v_{i,j}=z_{i,j}−z_{i,j−1} implies

    Σ_{j=0}^{p−1} j v_{i,j} = −Σ_{j=0}^{p−1} z_{i,j} = −F_i  (in F_p).

The equality uses j modulo p and holds also at the cyclic boundary. Every nonzero F_i therefore requires at least one nonzero coordinate of v. Consequently wt(F)≤wt(v).

Now (1−y)F=(1−y^s)U in F_p[Z_q]. Regard F and −U as coefficients of oriented edges i→i+1 and i→i+s on the cyclic vertex set Z_q. They define a graph 1-cycle (zero boundary). Its support has at most wt(F)+wt(U)≤L<s edges. Over any field, the cycle space of this support graph is spanned by oriented fundamental cycles of a spanning forest. Each such cycle has length at most the total number of support edges, hence <s.

For a fundamental cycle, let t be the signed number of length-s edges and l the signed number of length-one edges, counted as integers. Closure gives s t+l=0 mod q. Since its length is <s, |s t+l|<s²=q, hence s t+l=0 as an integer. If t≠0, then |l|≥s, which is impossible for a cycle of length <s. Thus t=0. The sum of coefficients on the long edges of every such cycle is zero, also in F_p. Linear combination gives U(1)=0. But U(1)=u(1)≠0, a contradiction. This proves d≥s in both sectors.

For the upper bound, take u=1 and v=T. This is a nontrivial logical since u(1)=1, and T has 2s nonzero terms. Thus d≤2s+1.

### 3. The cover has a constant-weight logical

Let w=1+y^q+⋯+y^{(p−1)q}, supported in the x=0 sheet. Then (1−y^q)w=0. The vector (w,0) is a cycle because B'w=0; its weight is p.

Assume it were a stabilizer, so for some r,

    (1−y)r=w,  (1−y^q)(1−xy^s)r=0.

Put C=(1−y^q)r. The first equation gives (1−y)C=0, so C is constant along y in each x-sheet. The second equation becomes (1−x)C=0, so those constants are equal for all x. On every x≠0 sheet, the first equation says (1−y)r_x=0, and therefore C_x=0. Hence C=0. In particular r_0 is q-periodic. But the equation (1−y)r_0=w now reduces on one period to a cyclic first-difference equation with right-hand side consisting of a single 1 at residue zero. The sum of the left-hand side over a period is zero, while the right-hand side sums to 1. Contradiction. Thus (w,0) is a genuine logical, and d'≤p.

For p=3, no weight-one logical exists because every column of both check matrices is nonzero. No weight-two cycle exists because no two columns of either matrix are proportional. Within a two-term block a nonzero translation cannot preserve a pair at separation one on Z_m (m>2); within the four-term block a translation preserving its support must preserve the two occupied x-sheets (on Z_3, a two-element subset has trivial translation stabilizer), and then preserve a pair at separation q on Z_{3q}, also impossible for a nonzero translation since q has order 3. Columns of different blocks have distinct weights two and four. Inversion preserves these facts for the other check matrix. Hence d'≥3, and d'=3. For p=2, the nonzero-column argument already implies d'≥2, so d'=2.

### 4. Consequence

For fixed p, let s grow. The cover degree stays p and both check weights remain six, while d grows at least linearly in s and d'≤p. Thus d'/d→0. The p=3 construction directly violates the lower inequality of Conjecture 2 in Symons, Rajput and Browne (arXiv:2511.13560v3, §4.4), in the generalized BB class used for qudit codes. It is not a claim that the strict trinomial subclass has the same behavior.

## Reproducibility and limitations

- `family_verify.py`: direct matrix construction, modular elimination, weighted graph covering and connectedness checks, explicit logical and projected-stabilizer checks, and independent split-support exhaustive distance exclusions (radii up to four for the base and two for the cover). The finite exclusions are deliberately weaker than the analytic theorem for some parameters. `family_verification.json` records the actual results of 13 parameter tests. All passed. Run with Python 3 + NumPy, without disabling assertions.
- `candidates.json`, `verify.py`, and `verification.json`: four separate finite search discoveries over GF(3), independently verified by direct enumeration of both sectors using only the Python standard library. These are not asserted to be inequivalent or to belong to the parametric family above.
- Previous research on binary double-cover counterexamples must be acknowledged. A prior-art search found Chen-chy/bb-double-cover-distance-counterexamples (binary, including a narrower strict-trinomial class and additional historical arbitrary-term notes). The relationship to those arbitrary-term notes and to other unpublished work requires further examination; the present report makes no first-in-history claim.
- No human referee, external scientific acceptance, or formal proof-assistant certification has occurred. The author/AI contribution record must be handled transparently in any submission.

## References

1. B. C. B. Symons, A. Rajput, D. E. Browne, *Sequences of Bivariate Bicycle Codes from Covering Graphs*, arXiv:2511.13560v3 (2026), https://arxiv.org/html/2511.13560v3 . Conjecture 2 in §4.4 and graph cover conditions in §3.
2. Chen-chy, *BB double-cover distance counterexamples*, https://github.com/Chen-chy/bb-double-cover-distance-counterexamples . Earlier exact binary examples and restricted-class bounds; its own README qualifies the human verification status of the derivations.