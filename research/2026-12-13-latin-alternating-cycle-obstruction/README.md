# An alternating-cycle obstruction to Latin-square Gram matrices at arbitrary cost

13 December 2026. Research note, Al G. (ORCID 0009-0005-1975-9900). AI-assisted mathematical derivation; independent peer review and historical priority pending.

## Theorem

Let n be even, n≥6, and let μ=n²(n+1)/12 be an integer but not a perfect square. Put S=n(n+1)/2 and m=n(n+1)(2n+1)/6−μ. No nonsingular Latin square A with entries 1,…,n can have AAᵀ=μI+mJ+E when E is a nonzero symmetric zero-diagonal matrix with zero row sums, all nonzero off-diagonal entries in {−1,+1}, and every nonisolated vertex of its support graph has degree two.

This excludes this entire family for every cost, rather than only a finite enumeration up to cost 16. No assertion of the global determinant maximum follows.

## Proof

Every connected nontrivial component of the support is a cycle, and the zero row sum forces alternating edge signs, so each cycle has even length 2k≥4. Reorder its vertices by the two bipartition classes. The corresponding matrix has blocks 0, I−P, (I−P)ᵀ, 0, where P is a cyclic permutation matrix of size k (up to permutations and an overall sign). The squared singular values of I−P are λ_j=2−2 cos(2πj/k), for j=0,…,k−1. The eigenvalues of the symmetric block matrix are the positive and negative singular values, counting multiplicity.

Thus the determinant of μI+E on the component is μ² times the product over j=1,…,k−1 of (μ²−λ_j). The nonzero λ_j occur in equal pairs j,k−j except for λ_(k/2)=4 when k is even. The product of the distinct paired factors is an integer polynomial in μ²: the multiset of roots of the integral characteristic polynomial of (I−P)(I−P)ᵀ, after removing 0 and (if present) 4 and halving the remaining multiplicities, is Galois invariant and consists of algebraic integers. Consequently each component contributes a square times μ² and, if k is even, one factor μ²−4.

The vector of ones is a Gram eigenvector with eigenvalue S². E annihilates it. For the entire Gram matrix,
det(AAᵀ)=S² det(μI+E)/μ.
The total rank of E is even. Since n is even, the square class of this determinant is either μ or μ(μ²−4), according to the parity of the number of cycles of length divisible by four. The first class is nonsquare by hypothesis.

Write n=2h. Then μ=h²(2h+1)/3. Integrality implies μ is odd or divisible by four. If μ is odd, the positive integers μ−2, μ, μ+2 are pairwise coprime, so their product cannot be a square when μ is nonsquare. If μ=4q, then μ(μ²−4)=16q(4q²−1). The factors q and 4q²−1 are coprime, and (2q−1)² < 4q²−1 < (2q)² for q≥1. Again the product is not a square. This contradicts det(AAᵀ)=det(A)². ∎

## Corollary

Let C be the sum of squared upper-triangular entries of any nonzero balanced integral perturbation, and v its number of nonisolated vertices. Every active vertex has at least two neighbors, hence v≤number of edges≤C. Equality v=C forces all edge weights to have magnitude one and every degree to equal two. The theorem excludes equality under its hypotheses, so v≤C−1 and rank(E)≤C−2. This is a structural pruning rule that does not require enumerating larger costs. Even in the excluded equality case each alternating cycle has two zero eigenvalues.

## Exact numerical controls

An independent integer determinant checker was executed on 480 nonempty cycle partitions, with n≤40 and at most 24 active vertices, restricting to even integral nonsquare μ. It verifies the predicted square class and rejects square determinants. These controls supplement the proof; the theorem is not inferred from sampling.

Save the following as check.js and run node check.js (Node.js 18+).

```js
function checkCycles(){
 function det(a){a=a.map(r=>r.slice());let prev=1n;for(let k=0;k<a.length-1;k++){let q=a[k][k];if(q===0n)throw Error("zero pivot");for(let i=k+1;i<a.length;i++)for(let j=k+1;j<a.length;j++){let num=q*a[i][j]-a[i][k]*a[k][j];if(num%prev)throw Error("nonintegral");a[i][j]=num/prev}prev=q}return a.at(-1).at(-1)}
 function sqrt(n){if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
 function sq(x){return x>=0n&&sqrt(x)**2n===x}
 let controls=0;function partitions(n,m=4){if(n===0)return [[]];let a=[];for(let l=m;l<=n;l+=2)for(const r of partitions(n-l,l))a.push([l,...r]);return a}
 for(let n=6;n<=40;n+=2){let N=BigInt(n),q=N*N*(N+1n);if(q%12n)continue;let mu=q/12n;if(sq(mu))continue;
  for(let v=4;v<=Math.min(n,24);v+=2)for(const lengths of partitions(v)){
   let E=Array.from({length:v},(_,i)=>Array.from({length:v},(_,j)=>i===j?mu:0n));let offset=0;
   for(let l of lengths){for(let j=0;j<l;j++){let i=offset+j,k=offset+(j+1)%l;E[i][k]=E[k][i]=j%2?-1n:1n;}offset+=l}
   let d=det(E)*mu**BigInt(n-v);if(d%mu)throw Error("division");let t=d/mu;
   if(sq(t))throw Error("Unexpected square");
   let odd=lengths.filter(l=>l%4===0).length%2;let factor=mu*(odd?mu*mu-4n:1n);
   if(t%factor||!sq(t/factor))throw Error("square-class mismatch");
   controls++;
  }
 }
 return controls
}
console.log(checkCycles());
```

The earlier local archive additionally reports 76 cycle determinant controls and 21 matching finite-census profiles. The present release proves only the unit-weight cycle family, not arbitrary weighted degree-two supports. Related context: [Latin determinant discussion](https://math.stackexchange.com/questions/885481/maximum-determinant-of-latin-squares), [the earlier finite cost-16 study](../2026-12-13-latin-cost16-classification/). Literature priority is not established.

## Weighted-cycle extension: a necessary lower bound from prime valuations

A further unpublished result in the same research direction extends the analysis to all integer weights on degree-two supports. Zero row sums imply constant alternating magnitudes a>0 around each cycle. Positive definiteness of the Gram form on the orthogonal complement of 1 forces 2a<μ for cycles of length divisible by four; all factors below are therefore positive. The spectral argument above scales the squared singular values by a². The determinant-square test reduces to the condition that μ times the product of (μ²−4a²) over cycles whose lengths are divisible by four is an integer square.

For each odd prime p with odd e=v_p(μ), at least one factor μ²−4a² must have odd p-valuation. If v_p(a)≠e the valuation of this difference is twice the smaller valuation, hence even. With v_p(a)=e it is even unless 2a/p^e ≡ ±μ/p^e modulo p. Thus a necessary condition is that some length-4k component has weight divisible by p^e and a/p^e≡±r modulo p, where r is the nonzero residue (μ/p^e)/2 modulo p.

Consequently the cost C obeys both bounds:

- C ≥ 4 max_p [p^e min(r,p−r)]².
- C ≥ 4 sum_p p^(2e).

For the second inequality, assign each odd-valuation prime to one component that repairs its valuation. Each assigned component weight is divisible by the product of its assigned prime powers. Its squared weight is at least their squared product, which is at least their squared sum (for distinct primes ≥3; use equality for a singleton). Each such component has at least four edges. Sum the resulting cost inequalities. Taking the larger bound is valid. In the even integral-mean family, the 2-valuation of μ=(n/2)²(n+1)/3 is even, so every nonsquare μ has an odd-valuation odd prime.

This result applies only to degree-two support graphs and is not a lower bound for all balanced perturbations. It does not establish sufficiency.

### Full finite arithmetic census

Independently evaluated all even orders 6≤n≤100000 with integral μ. There are 33,242 nonsquare-μ orders and 90 square-μ orders. The weighted-cycle necessary cost exceeds the following thresholds in the indicated numbers of nonsquare orders:

| Threshold | Orders above threshold |
|---:|---:|
| 18 | 33242 |
| 50 | 33137 |
| 100 | 33137 |
| 1000 | 33017 |
| 10000 | 32744 |
| 1000000 | 30671 |

The independent integer implementation reproduced every aggregate from the original local archive. Examples:

| n | μ | Necessary weighted-cycle cost |
|---:|---:|---:|
| 6 | 21 | 784 |
| 8 | 48 | 36 |
| 12 | 156 | 24336 |
| 14 | 245 | 400 |
| 18 | 513 | 23104 |
| 20 | 700 | 196 |
| 24 | 1200 | 36 |
| 30 | 2325 | 311364 |

Save the following as weighted.js and run node weighted.js.

```js
function valuationCensus(){
 function factors(n){let o=new Map();for(let p=2;p*p<=n;p=p===2?3:p+2){let v=0;while(n%p===0){n/=p;v++}if(v)o.set(p,v)}if(n>1)o.set(n,1);return o}
 const hist={"18":0,"50":0,"100":0,"1000":0,"10000":0,"1000000":0,ideal_square:0};let total=0,examples=[];
 for(let n=6;n<=100000;n+=2){let N=BigInt(n),numerator=N*N*(N+1n);if(numerator%12n)continue;let mu=numerator/12n,d=new Map();for(const [p,e] of factors(n/2))d.set(p,2*e);for(const [p,e] of factors(n+1))d.set(p,(d.get(p)||0)+e);d.set(3,(d.get(3)||0)-1);let product=1n,sum=0n,max=0n;for(const [p,e] of d){if(e<0)throw Error("factor");let P=BigInt(p),q=P**BigInt(e);product*=q;if(e%2){if(p===2)throw Error("2 valuation");sum+=q*q;let r=(mu/q)*((P+1n)/2n)%P;if(r===0n)throw Error("unit");let a=q*(r<P-r?r:P-r);if(a*a>max)max=a*a}}
 if(product!==mu)throw Error("factorization");if(!sum){hist.ideal_square++;continue}let lb=4n*(sum>max?sum:max);total++;for(const k of [18,50,100,1000,10000,1000000])if(lb>BigInt(k))hist[k]++;if(examples.length<8)examples.push([n,mu.toString(),lb.toString()]);
 }return {total,hist,examples}
}
console.log(valuationCensus());
```

The original local study additionally performed 150 determinant controls and 95,858 small square-condition tests (15 passing the necessary square test). These are internal checks, not external peer review or proof of optimality.
