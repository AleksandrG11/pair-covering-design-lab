# Winding-loop coefficients for finite cylindrical Ising models with directional Markov bond correlations

13 December 2026. Al G. (ORCID 0009-0005-1975-9900). AI-assisted analytical research note. Independent expert review and priority not established.

## Scope and model

This analytical study is distinct from our previous numerical finite-temperature comparisons. Consider an H-row cylinder, even circumference L divisible by four, H≥8, periodic horizontal and free vertical boundaries, coupling K times signs x for horizontal and y for vertical bonds. Put t=tanh K. The antiperiodic model flips a horizontal seam; define D(t)=log Z_P−log Z_AP. Each bond-field is generated independently. For a field of h rows and L columns, initially draw independent signs with mean m=1−2p. In the axial mode, choose an independent uniform phase in {0,1,2,3} per column and partition into disjoint complete four-site axial chains, discarding incomplete end chains. In the transverse mode, independently phase-shift each cyclic row, partition into L/4 length-four chains. In either mode select N=L floor((h−3)/4) chains uniformly without replacement and, on each selected chain, copy the previous sign with probability rho at each of its three steps, otherwise retain the independent original sign. Thus both modes have the same expected marginal and number of copying trials. Require 0<m<1 and 0<rho≤1. The vertical field has h=H−1. Selection induces dependence between chain locations but, conditional on locations and copying decisions, all independent sign clusters have mean m.

## First two coefficients: strict directional inequality

The high-temperature even-subgraph expansion writes the partition functions, after their common prefactor, as E(t)±O(t), with E and O the even- and odd-winding sums. Each subgraph contributes its product of signs times t to its edge count. Hence D=2[O/E+(O/E)^3/3+…]. The least odd-winding subgraphs are the H horizontal rings of length L. Bipartiteness excludes odd lengths. The leading coefficient is 2 times the sum of the ring products.

In axial disorder, conditioning on selected chains and phases, distinct columns contribute independent sign variables; the expected ring product is m^L. In transverse disorder let f_j denote the expectation of a product of j consecutive stationary Markov signs. Conditioning on the previous sign gives f_0=1, f_1=m, f_j=rho f_(j−2)+(1−rho)m f_(j−1). In particular f_2=rho+(1−rho)m² and f_4>m⁴. If k of L/4 marked segments of a row are selected, the expected ring product is m^(L−4k) f_4^k. The variable k has hypergeometric distribution with population HL/4, marked count L/4 and sample size L floor((H−3)/4). Since k>0 has positive probability, the expected transverse leading coefficient strictly exceeds the axial coefficient. At rho=0 the coefficients agree.

At degree L+2 the odd-winding even subgraph consists of L horizontal edges and two vertical edges. The vertical edges cross the same adjacent-row boundary in distinct columns; the horizontal arcs on the two rows are complementary. There are (H−1)L(L−1) such subgraphs. E−1 begins at degree four, so there is no denominator correction yet. The expected axial coefficient equals 2(H−1)L(L−1)m^(L+2), because all horizontal bonds are in distinct columns and the two vertical bonds are in distinct columns, with independent fields. In the transverse construction, condition on copying decisions. A cluster with q marked bonds contributes m if q is odd, 1 if even; both are ≥m^q, strictly for q≥2. Thus every subgraph contribution in expectation is at least the axial expectation. Adjacent vertical bonds have positive probability of belonging to a common copied cluster (for H≥8), so at least one term is strict. Therefore the first two directional coefficients are strictly positive. This proves positivity of the expected directional difference for sufficiently small positive t for each fixed finite geometry and parameters, not arbitrary temperature.

Local exact checks: 135 configurations for each of these two coefficients; 32 transfer-matrix controls for the leading term and 36 cycle-space controls for the first correction. The leading coefficient was also checked against four batches of 12,000 independent disorder draws. These are internal verification results.

## Third coefficient: weak-correlation threshold

At degree L+4, the coefficient of D is 2(O_(L+4)−O_L E_4). The local derivation separates winding paths with L horizontal edges and cyclic total height variation four from ring–plaquette terms; disjoint ring and plaquette contributions cancel. The remaining touching plaquettes subtract terms from the winding contribution. This expression is tested by cycle-space enumeration; the third coefficient need not be positive for all parameters.

Let X=3 floor((H−3)/4)/H and Y=3 floor((H−4)/4)/(H−1). These are the probabilities a cyclic adjacent pair belongs to a selected chain in transverse horizontal and vertical fields. Define C(n,k)=binomial(n,k) with value zero outside 0≤k≤n, and

T=2 C(L,2)(L−2)(H−2)+6 C(L,3)(L−3)(H−2)+C(L,4)(L−4)[2(H−1)+4(H−2)],

U=L[4(H−2)+4(L−2)(H−2)+C(L−2,2)(2(H−1)+2(H−2))],

V=[4 C(L,2)+6 C(L,3)] 3 floor((H−4)/4).

The three terms of T count the same-height horizontal adjacencies of cyclic height increment patterns (2,−2), permutations of (2,−1,−1) and its negative, and permutations of (1,1,−1,−1). Of the six arrangements in the last pattern, two have range one and four range two. U counts overlapping intervals at consecutive opposite vertical jumps. V is the axial weighted adjacency contribution from jumps of magnitude two. Let A=TX+UY−V, B=2(H−1)L[(L−2)X+Y]. The locally derived derivative at rho=0 of the third directional coefficient is

2(1−m²)m^L(Am²−B).

For A>B>0 this derivative changes sign at p*=(1−sqrt(B/A))/2. At fixed positive H/L and large L through multiples of four, A~3HL^5/16 and B~3HL²/2, so 1/2−p*~sqrt(2)L^(−3/2). This is a sign threshold of a Taylor coefficient in weak disorder correlation, not a thermodynamic phase transition. The local path-sum computation matched the closed form exactly for 15 geometries. The full path counting argument still needs independent review; the following table and replay certify the arithmetic of the closed form, not independent proof of every combinatorial count.

| L | H | p* | L³(1/2−p*)² |
|---:|---:|---:|---:|
| 4 | 8 | 0.1464466094 | 8.00000000 |
| 8 | 16 | 0.4129121952 | 3.88315430 |
| 12 | 24 | 0.4575533197 | 3.11337332 |
| 16 | 32 | 0.4739087618 | 2.78836310 |
| 20 | 40 | 0.4819389696 | 2.60960654 |
| 32 | 64 | 0.4915094184 | 2.36224435 |
| 64 | 128 | 0.4971204011 | 2.17372164 |
| 128 | 256 | 0.4990028832 | 2.08507626 |
| 256 | 512 | 0.4996511180 | 2.04209984 |
| 512 | 1024 | 0.4998772923 | 2.02094131 |
| 1024 | 2048 | 0.4999567291 | 2.01044362 |
| 4096 | 8192 | 0.4999946017 | 2.00260585 |
| 16384 | 32768 | 0.4999993255 | 2.00065115 |

All 39 closed-form rational A,B records were independently recalculated in this pass with BigInt, without rounding. Save the code below as threshold.js and run node threshold.js.

```js
function coeff(L,H){let C=(n,k)=>{if(k<0||k>n)return 0n;let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i);return r};let l=BigInt(L),h=BigInt(H),x=3n*BigInt(Math.floor((H-3)/4)),y=3n*BigInt(Math.floor((H-4)/4)),D=h*(h-1n);let T=2n*C(L,2)*(l-2n)*(h-2n)+6n*C(L,3)*(l-3n)*(h-2n)+C(L,4)*(l-4n)*(2n*(h-1n)+4n*(h-2n));let U=l*(4n*(h-2n)+4n*(l-2n)*(h-2n)+C(L-2,2)*(2n*(h-1n)+2n*(h-2n)));let V=(4n*C(L,2)+6n*C(L,3))*y;let A=T*x*(h-1n)+U*y*h-V*D,B=2n*(h-1n)*l*((l-2n)*x*(h-1n)+y*h);return [A,B,D]}
for(const L of [4,8,12,16,20,32,64,128,256,512,1024,4096,16384])for(const aspect of [2,4,6]){const H=L*aspect,[A,B,D]=coeff(L,H);if(!(A>B&&B>0n))throw Error("threshold not defined");console.log(L,H,A.toString()+"/"+D.toString(),B.toString()+"/"+D.toString(),(1-Math.sqrt(Number(B)/Number(A)))/2)}

```

## Related literature and limitations

The even-subgraph expansion and winding-sector partition functions are classical; see [Ising duality and boundary sectors](https://integrable.org/statistical-mechanics/ising-duality-and-boundary-sectors/) and [Boundary disorder correlation for the Ising model on a cylinder](https://arxiv.org/abs/2407.03100). The proposed contribution concerns this explicitly defined matched chain generator, not a claim of priority for the graphical expansion or of a new universal law. The previous [numerical experiment](../2026-12-12-ising-disorder/) is supporting context, not counted as another analytical discovery. Full original computation archives are not mirrored; independent peer review and literature priority remain pending.

## Arbitrary segment lengths: existence and asymptotic invariance of the weak-correlation threshold

Extend the matched-chain generator from b=4 to any integer b≥2. Require even L≥4 divisible by b and H≥max(8,2b). In a field with h rows, use uniform phases modulo b and exactly L floor((h−b+1)/b) selected chains, with the same copying rule. The weak-correlation derivative depends only on single adjacent copied pairs, since at rho=0 terms with two copies are second order. The transverse adjacency probabilities become X=(b−1) floor((H−b+1)/b)/H and Y=(b−1) floor((H−b)/b)/(H−1). Across the axial vertical field, the adjacency probabilities sum to (b−1) floor((H−b)/b), because each selected chain contributes b−1 adjacent pairs and columns are exchangeable.

Retain T,U from the previous section, and define V'=[4 C(L,2)+6 C(L,3)](H−1). Then A=TX+(U−V')Y, B=2(H−1)L[(L−2)X+Y]. The derivative remains 2(1−m²)m^L(Am²−B).

For u=L−4, v=H−8, let P0,P1,Q0,Q1 be polynomials given by these ascending coefficient lists:

| Polynomial | Coefficients in increasing powers of u |
|---|---|
| P0 | 2112, 4920, 3950, 1457, 262, 19 |
| P1 | 384, 840, 654, 237, 42, 3 |
| Q0 | 0, 56, 38, 6 |
| Q1 | 8, 14, 7, 1 |

Direct polynomial expansion yields T−2(H−1)L(L−2)=(P0(u)+vP1(u))/12 and U−V'−2(H−1)L=Q0(u)+vQ1(u). All coefficients are nonnegative, P0 has positive constant term, and X>0. Hence A−B>0, B>0 on the stated domain. The derivative sign threshold p*=(1−sqrt(B/A))/2 therefore exists for every such geometry. At fixed b and positive fixed aspect H/L, both X and Y tend to (b−1)/b; the leading factor cancels in B/A~8/L³, yielding 1/2−p*~sqrt(2)L^(−3/2), independent of fixed segment length.

[Exact offline Python verifier](verify_segments.py): checks the polynomial identities by degree-bounded interpolation, reproduces 9 independent path enumeration controls including odd b, and matches all 39 previous length-four rational values. The released script was executed successfully on HP (exit 0, 4.36 seconds reported by the execution tool). It requires only the Python standard library; run python verify_segments.py. The verification of the counting formulas on finite controls and the algebraic positivity certificate are distinct from a complete formalization of the high-temperature graphical reduction. This is an extension of the existing analytic study rather than another counted discovery. Not a thermodynamic phase transition, not independent peer review.

## Finite-correlation root collision in four geometries

For b=4, the expected directional difference of the third winding coefficient is a polynomial in x=m² and rho, with degree in x at most (L+4)/2 and degree in rho at most 3 floor((L+4)/2). Local computation reconstructed rational coefficients by interpolation at degree-bounded nodes and checked a fresh rational holdout rho=7/31 and previously computed finite-rho values. All 64 scheduled evaluations were completed. The exact factor rho(1−x) is positive on the open unit square; divide it out and clear positive denominators to obtain the integer bivariate polynomial Q(x,rho).

For each of four finite geometries, use the exact resultant in x of Q and its x derivative, and the endpoint polynomials Q(0,rho), Q(1,rho). The resultant identifies candidate multiple roots; the endpoint polynomials detect possible root entry/exit. Isolate real roots in rho∈(0,1) with rational Sturm intervals, then count interior x roots in each intervening cell and on either side of every critical interval. The single root-count reduction in each case is from two to zero. The endpoints and the leading x coefficient do not vanish within that reduction interval. The negative sign between the two roots before the reduction, positive endpoints, and positive value after the reduction were checked exactly. Other resultant roots need not change interior root counts.

| L | H | Exact lower rho | Exact upper rho | Approximate critical interval | Interior root count |
|---:|---:|---:|---:|---|---|
| 4 | 8 | 143726623/268435456 | 574906493/1073741824 | 0.535423394–0.535423395 | 2 → 0 |
| 4 | 16 | 448285791/1073741824 | 14008931/33554432 | 0.417498677–0.417498678 | 2 → 0 |
| 8 | 16 | 19825761/67108864 | 317212177/1073741824 | 0.295426860–0.295426861 | 2 → 0 |
| 8 | 32 | 141026511/536870912 | 282053023/1073741824 | 0.262682347–0.262682348 | 2 → 0 |

The local archive has an additional independent rational-polynomial replay of all four cases and 20 earlier univariate root counts. This release provides the [exact rational coefficients and integer polynomial certificates](release_bifurcation.json) with all large integers represented as decimal strings, and an [offline verifier](verify_bifurcation.py) that recomputes the resultant, endpoint polynomials, Sturm isolations, cell counts, and sign checks. Run python verify_bifurcation.py in this directory. The complete released-equivalent script passed all four geometries on HP (exit code 0; reported runtime 46.91 seconds). The script verifies algebraic consequences of the stored coefficient polynomial, not the full preceding combinatorial reconstruction. These finite-coefficient root collisions are not thermodynamic phase transitions, and priority and external peer review remain unresolved.
