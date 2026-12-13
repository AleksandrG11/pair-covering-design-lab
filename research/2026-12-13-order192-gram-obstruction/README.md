# Two square-determinant Gram forms at order 192 that cannot come from rational matrices

13 December 2026. Submitting contributor: Aleksandr Gaifi (ORCID 0009-0005-1975-9900). AI-assisted research note; independent human review and historical priority are not established.

## Precise result

Let n=192, mu=n²(n+1)/12=592896, m=n(n+1)(2n+1)/6−mu=1784864. Write J for the all-ones matrix. Each of the following E is padded with zeros to order n.

```
E4 = [[0,2,-1,-1],[2,0,-1,-1],[-1,-1,0,2],[-1,-1,2,0]]
E6 = [[0,1,1,-1,-1,0],[1,0,1,-1,0,-1],[1,1,0,0,-1,-1],[-1,-1,0,0,1,1],[-1,0,-1,1,0,1],[0,-1,-1,1,1,0]]
```

Both G=mu I+m J+E are positive definite with perfect-square integer determinant. Nevertheless neither is AAᵀ for a rational square matrix A: their local Hasse invariant at p=23 is −1, whereas the identity has +1. This is distinct from the previously published order-ten determinant witness.

## Proof and certificate

For a Latin square with entries 1,…,n, each row has the same sum and squared norm, so AAᵀ−mu I−m J has zero diagonal and zero row sums. Each displayed E has squared upper-triangular cost 12. Positive definiteness follows from strict diagonal dominance of mu I+E and mJ being positive semidefinite.

Let D_k be the leading k-by-k principal determinant of G and D_0=1. For k smaller than the active dimension v, use exact fraction-free elimination. For k≥v, because E annihilates the all-ones vector, the rank-one determinant formula gives D_k=det(mu I_v+E_v) mu^(k−v) (mu+mk)/mu. Rational elimination diagonalizes G with pivots D_k/D_(k−1). Its Hasse invariant is the product of their pairwise Hilbert symbols. For odd prime p and a=p^alpha u, b=p^beta w with p-adic units u,w, the symbol is (-1)^(alpha beta (p−1)/2) (u/p)^beta (w/p)^alpha, where the unit factors are Legendre symbols. Exact evaluation at 23 gives −1 in both cases, including after reversing the active labels. If G=AAᵀ with rational A, positive definiteness makes A invertible and G rationally congruent to I, a contradiction.

## Exact replay

Save the following as verify.js and run node verify.js. The calculation was executed for both matrices and both relabelings; results: positive leading minors, cost 12, square determinant, Hasse invariant −1.

```js
// Node.js 18+, exact integer arithmetic, no dependencies.
const E = [[[0,2,-1,-1],[2,0,-1,-1],[-1,-1,0,2],[-1,-1,2,0]],[[0,1,1,-1,-1,0],[1,0,1,-1,0,-1],[1,1,0,0,-1,-1],[-1,-1,0,0,1,1],[-1,0,-1,1,0,1],[0,-1,-1,1,1,0]]];
function verify(E){
 const n=192n,p=23n,mu=n*n*(n+1n)/12n,m=n*(n+1n)*(2n*n+1n)/6n-mu;
 const v=E.length;
 function check(ok,msg){if(!ok)throw Error(msg)}
 function det(a){a=a.map(r=>r.slice());let last=1n;for(let k=0;k<a.length-1;k++){let d=a[k][k];check(d!==0n,"zero pivot");for(let i=k+1;i<a.length;i++)for(let j=k+1;j<a.length;j++){let t=a[i][j]*d-a[i][k]*a[k][j];check(t%last===0n,"division");a[i][j]=t/last}last=d}return a[a.length-1][a.length-1]}
 function vu(x){let r=0;check(x>0n,"positive");while(x%p===0n){x/=p;r++}return [r,Number(x%p)]}
 function inv(x){for(let i=1;i<23;i++)if(i*x%23===1)return i;throw Error("inverse")}
 function leg(x){for(let i=1;i<23;i++)if(i*i%23===x)return 1;return -1}
 function odd(x){return Math.abs(x)%2===1}
 function square(x){let r=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){let s=(r+x/r)/2n;if(s>=r)return r*r===x;r=s}}
 check(E.every((r,i)=>r.length===v&&r[i]===0&&r.reduce((a,b)=>a+b,0)===0&&r.every((x,j)=>x===E[j][i])),"zero diagonal, symmetric, row sums");
 const cost=E.reduce((s,r,i)=>s+r.slice(i+1).reduce((a,x)=>a+x*x,0),0);
 const b=det(E.map((r,i)=>r.map((x,j)=>BigInt(x)+(i===j?mu:0n))));
 let prev=1n,d=[],D=1n;
 for(let k=1;k<=Number(n);k++){
  if(k<v)D=det(E.slice(0,k).map((r,i)=>r.slice(0,k).map((x,j)=>BigInt(x)+m+(i===j?mu:0n))));
  else{const num=b*mu**BigInt(k-v)*(mu+m*BigInt(k));check(num%mu===0n,"det formula");D=num/mu}
  let [a,u]=vu(D),[c,w]=vu(prev);d.push([a-c,u*inv(w)%23]);prev=D
 }
 let h=1;for(let i=0;i<d.length;i++)for(let j=0;j<i;j++){let [a,u]=d[i],[b,w]=d[j];if(odd(a*b))h*=-1;if(odd(b))h*=leg(u);if(odd(a))h*=leg(w)}
 return {mu:String(mu),m:String(m),cost,determinant_square:square(D),hasse_23:h,positive_leading_minors:true}
}
const out=E.map(verify);
for(let i=0;i<E.length;i++){
 const r=verify(E[i].slice().reverse().map(x=>x.slice().reverse()));
 if(out[i].cost!==12||!out[i].determinant_square||out[i].hasse_23!==-1||JSON.stringify(out[i])!==JSON.stringify(r))throw Error("verification failed");
}
console.log(JSON.stringify(out,null,2));

```

## Scope

The lab's separate low-cost classification and determinant-square census suggest these are the only surviving forms of cost ≤14 at n=192. Completeness of that classification has not been verified for this release. This note establishes exclusion of the two specified forms only. A universal cost ≥16 theorem remains conditional; no exact maximum or historical first is asserted.

Background: [maximum determinant discussion](https://math.stackexchange.com/questions/885481/maximum-determinant-of-latin-squares); [Hasse invariant, Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Hasse_invariant). The Hasse invariant method itself is classical.

## Cost-16 extension

The laboratory has now isolated an additional explicit square-determinant Gram candidate of cost 16. Its active block, padded with zeros to order 192, is:

```
[[0,0,1,1,-1,0,-1,0],[0,0,1,1,0,-1,0,-1],[1,1,0,0,-1,0,0,-1],[1,1,0,0,0,-1,-1,0],[-1,0,-1,0,0,0,1,1],[0,-1,0,-1,0,0,1,1],[-1,0,0,-1,1,1,0,0],[0,-1,-1,0,1,1,0,0]]
```

The same determinant/Hilbert-symbol approach as above gives a square determinant but Hasse invariant −1 at both p=7 and p=23. This pass independently recomputed both invariants and checked invariance after reversing the labels. All leading principal minors were positive. Therefore this third specific Gram matrix is not of the form AAᵀ for rational A.

Exact replay: save this as check_cost16.js and run node check_cost16.js.

```js
const E=[[0,0,1,1,-1,0,-1,0],[0,0,1,1,0,-1,0,-1],[1,1,0,0,-1,0,0,-1],[1,1,0,0,0,-1,-1,0],[-1,0,-1,0,0,0,1,1],[0,-1,0,-1,0,0,1,1],[-1,0,0,-1,1,1,0,0],[0,-1,-1,0,1,1,0,0]];
function verifyThird(E,prime){
 const n=192n,p=BigInt(prime),mu=n*n*(n+1n)/12n,m=n*(n+1n)*(2n*n+1n)/6n-mu;
 const v=E.length;if(!E.every((r,i)=>r.length===v&&r[i]===0&&r.reduce((a,b)=>a+b,0)===0&&r.every((x,j)=>x===E[j][i])))throw Error("balance");
 const cost=E.reduce((s,r,i)=>s+r.slice(i+1).reduce((a,x)=>a+x*x,0),0);
 function det(a){a=a.map(r=>r.slice());let last=1n;for(let k=0;k<a.length-1;k++){let d=a[k][k];if(d===0n)throw Error("pivot");for(let i=k+1;i<a.length;i++)for(let j=k+1;j<a.length;j++){let t=a[i][j]*d-a[i][k]*a[k][j];if(t%last!==0n)throw Error("division");a[i][j]=t/last}last=d}return a.at(-1).at(-1)}
 function vu(x){let r=0;if(x<=0n)throw Error("positive");while(x%p===0n){x/=p;r++}return [r,Number(x%p)]}
 function inv(x){for(let i=1;i<prime;i++)if(i*x%prime===1)return i;throw Error("inverse")}
 function leg(x){for(let i=1;i<prime;i++)if(i*i%prime===x)return 1;return -1}
 function odd(x){return Math.abs(x)%2===1}
 function square(x){let r=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){let s=(r+x/r)/2n;if(s>=r)return r*r===x;r=s}}
 const b=det(E.map((r,i)=>r.map((x,j)=>BigInt(x)+(i===j?mu:0n))));
 let prev=1n,d=[],D=1n;
 for(let k=1;k<=Number(n);k++){
  if(k<v)D=det(E.slice(0,k).map((r,i)=>r.slice(0,k).map((x,j)=>BigInt(x)+m+(i===j?mu:0n))));
  else{const num=b*mu**BigInt(k-v)*(mu+m*BigInt(k));if(num%mu)throw Error("det formula");D=num/mu}
  let [a,u]=vu(D),[c,w]=vu(prev);d.push([a-c,u*inv(w)%prime]);prev=D
 }
 let h=1;for(let i=0;i<d.length;i++)for(let j=0;j<i;j++){let [a,u]=d[i],[b,w]=d[j];if(odd(a*b*(prime-1)/2))h*=-1;if(odd(b))h*=leg(u);if(odd(a))h*=leg(w)}
 return {cost,square:square(D),hasse:h,prime}
}
const out=[7,23].map(p=>verifyThird(E,p));
const rev=[7,23].map(p=>verifyThird(E.slice().reverse().map(r=>r.slice().reverse()),p));
if(out.some((x,i)=>x.cost!==16||!x.square||x.hasse!==-1||JSON.stringify(x)!==JSON.stringify(rev[i])))throw Error("certificate failed");
console.log(out);
```

The separate local cost-16 candidate inventory reports one additional form; it is excluded by this certificate. A claim that these three forms exhaust all square-compatible perturbations of cost ≤16 at order 192 depends on the completeness of the underlying enumeration, which is not fully independently reproduced by this note. The internal extended-census conclusion is cost ≥18 (variance ≥36) for nonsingular Latin squares of order 192, conditional on that completeness. No exact maximum or priority claim is made.
