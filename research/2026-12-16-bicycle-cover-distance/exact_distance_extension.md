# Exact-distance refinement of the generalized bicycle cover family

Research draft, 16 December 2026. AI-assisted derivation, not peer reviewed. Priority not established. Builds on the graph-cover, dimension and cover-witness proofs in the original FAMILY_PROOF.md. This remains the 2+4-term class, not strict 3+3.

## Theorem
Let p be prime, s>=2, q=s², m=pq. Over F_p[Z_m], take A=1-y, B=(1-y^q)(1-y^s). Its connected p-cover over Z_p × Z_m uses A'=A, B'=(1-y^q)(1-xy^s).

- p=2: d=s and d'=2, for every s.
- p=3, 3|s: d=2s and d'=3. Equivalently [[54t²,2,6t]] → [[162t²,6,3]] for s=3t, and d'/d=1/(2t).
- p>=5, p|s: d=2s+1 and d'<=p.

## Proof
In the base X sector, write S_s=1+y+...+y^(s-1), N=1+y+...+y^(m-1), T=(1-y^q)S_s. The original proof establishes v=Tu+cN for every cycle (u,v), with a nontrivial class iff c!=0 or u(1)!=0. The signed swap and inversion identify the two sector distances. It also proves d>=s, d<=2s+1, and d'=p for p=2,3 (d'<=p otherwise).

**Case c!=0.** Put z=S_s u. In each fiber i modulo q, v_(i,j)=z_(i,j)-z_(i,j-1)+c for j∈Z_p. The fiber sum of v is zero. If this fiber is nonzero, it has weight at least two. Otherwise the difference equation with nonzero c implies that the entries of z run through all p field elements, so exactly p-1 are nonzero. Thus, with t_i and l_i the two fiber weights, 1<=t_i/(p-1)+l_i/2. Summing gives q<=s wt(u)/(p-1)+wt(v)/2. Therefore wt(u)+wt(v)>=min((p-1)s,2q).

The explicit logical u=(sum_{j=1}^{p-1} j y^(jq))(sum_{i=0}^{s-1} y^(is)), v=0 has weight (p-1)s. Indeed z is constant j on block j of q consecutive coordinates, (1-y^q)z=N (including the cyclic wrap), and c=-1. It is nontrivial because c!=0. For p=2 this upper bound and the original lower bound give d=s.

**Case c=0 and p|s.** Project u modulo q to U and let F=S_s U. The original fiber moment identity sum_j j v_(i,j)=-F_i and the zero fiber sum imply wt(v)>=2wt(F), since every nonzero F_i requires at least two nonzero entries in that fiber. Consequently wt(U)+2wt(F)<=wt(u)+wt(v).

On Z_q, place coefficients F on directed length-one edges of weight two and -U on directed length-s edges of weight one. They form a graph 1-cycle because (1-y)F=(1-y^s)U. Its support graph has total weighted size at most the logical weight. The cycle space of the support graph is spanned by signed fundamental cycles of a spanning forest, each with weighted length no greater than the support's total weighted size.

Suppose the logical has weight <=2s. Every such fundamental cycle has signed integer counts t of length-s edges and l of length-one edges with st+l=0 mod s² and weighted length <=2s. Thus l is a multiple of s. If |l|>=s, short edges consume the entire budget, so t=0. If |l|<s, l=0 and t is a multiple of s. In both cases t=0 in F_p because p|s. The sum of long-edge coefficients is zero for every fundamental cycle and hence for the given cycle. This means U(1)=u(1)=0, contrary to nontriviality. So c=0 logicals have weight >=2s+1. The cycle u=1,v=T attains it.

For p=3 and 3|s, the c!=0 lower bound is 2s and its explicit witness attains it, while c=0 requires >=2s+1. For p>=5 and p|s, min((p-1)s,2s²)>2s+1, and the c=0 witness is optimal. Cover bounds and ranks are unchanged. QED.

## Limits and priority
The theorem does not establish a positive asymptotic encoding rate, strict 3+3, or unchanged k. It refines an analytic result; finite checks do not establish the general statement. See Symons, Rajput, Browne, arXiv:2511.13560v3 §4.4 Conjecture 2, https://arxiv.org/html/2511.13560v3 ; binary strict-trinomial prior art https://github.com/Chen-chy/bb-double-cover-distance-counterexamples . The arbitrary-term prior-art relationship remains to be reviewed; no first-in-history claim.