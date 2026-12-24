"""Independent C(29,6,2) anchor verification: no NumPy, SciPy, legacy bank or orbit-matrix import.
Every weight-six subset is tested exactly. A double edge must be in a column.
Dihedral normal forms exhaust anchor orbits. Pair weights are explicit.
"""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
from pathlib import Path
from math import lcm,comb
import json

def matrices(B,k):
    n=sum(B);D=[[0]*n for _ in range(n)];blocks=[];p=0
    for a in B:
        I=tuple(range(p,p+a));blocks.append(I)
        for t,i in enumerate(I):
            D[i][i]=k-1
            D[i][I[(t+1)%a]]+=1
            D[i][I[(t-1)%a]]+=1
        p+=a
    L=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(D)]
    for i in range(n):
        z=next(j for j in range(i,n) if L[j][i]); L[z],L[i]=L[i],L[z]
        s=L[i][i];L[i]=[x/s for x in L[i]]
        for j in range(n):
            if j!=i and L[j][i]:
                s=L[j][i];L[j]=[x-s*y for x,y in zip(L[j],L[i])]
    Q=[r[n:] for r in L];den=lcm(k+1,*(x.denominator for r in Q for x in r))
    M=[[int(x*den) for x in r] for r in Q]
    assert all(sum(D[i][t]*M[t][j] for t in range(n))==den*(i==j) for i in range(n) for j in range(n))
    assert all(sum(row)==den//(k+1) for row in M)
    G=[[x+1 for x in r] for r in D]
    return den,M,G,blocks

def norm(S,blocks):
    A=set(S);out=[]
    for I in blocks:
        a=len(I);loc=[i for i,x in enumerate(I) if x in A]
        out.append((a,min(sum(1<<((eps*i+t)%a) for i in loc) for eps in (-1,1) for t in range(a))))
    return tuple(sorted(out))

def bank(B,k):
    den,M,G,blocks=matrices(B,k);n=sum(B);goal=den*(k+2)//(k+1)
    # Precompute pair contribution; enumerate all unordered k-subsets exactly.
    diag=[M[i][i] for i in range(n)]
    P=[[M[i][j]*2 for j in range(n)] for i in range(n)]
    C=[S for S in combinations(range(n),k) if sum(diag[x] for x in S)+sum(P[x][y] for x,y in combinations(S,2))==goal]
    return den,M,G,blocks,C

def controls():
    for B,k,A in (((11,),4,(0,1,2,5)),((19,),5,(0,1,2,6,9))):
        den,M,G,blocks,C=bank(B,k);n=sum(B)
        W=[tuple(sorted((x+t)%n for x in A)) for t in range(n)]
        assert all(S in C for S in W)
        assert all(sum(M[x][y] for x in S for y in T)==den//(k+1) for S,T in combinations(W,2))
        assert all(sum(i in S and j in S for S in W)==G[i][j] for i in range(n) for j in range(n))
    return 2

def verify():
    profiles=[((6,6,6,3,3,3,2),[(0,3,6,9,27,28),(0,3,18,21,27,28)]),
              ((3,3,3,3,3,3,3,2,2,2,2),[(0,3,6,9,21,22)])]
    weights=Counter()
    for i,j in product((1,2,4,5,7,8,10,11),range(12,21)):weights[i,j]=-1
    for a in (12,15,18):
        for i,j in combinations(range(a,a+3),2):weights[i,j]=6
    for i,j in product(range(12,21),(21,22)):weights[i,j]=-6
    for i,j in ((23,24),(25,26),(27,28)):weights[i,j]=2
    results=[]
    for pi,(B,reps) in enumerate(profiles):
        den,M,G,blocks,C=bank(B,6);edge=next(I for I in blocks if len(I)==2);E=set(edge)
        keys={norm(S,blocks) for S in C if E.issubset(S)}
        assert len(keys)==len(reps) and keys=={norm(S,blocks) for S in reps}
        assert all(S in C and E.issubset(S) for S in reps)
        assert len(C)==(8604,28574)[pi]
        checks=[]
        for S in reps:
            A=set(S);f=[sum(M[x][y] for x in S) for y in range(29)]
            K=[T for T in C if sum(f[y] for y in T)==den//7]
            pairs=Counter(e for T in K for e in combinations(T,2))
            deficit=[(i,j,G[i][j]-int(i in A and j in A),pairs[i,j]) for i,j in combinations(range(29),2) if pairs[i,j]<G[i][j]-int(i in A and j in A)]
            if deficit:
                checks.append(dict(anchor=S,compatible=len(K),status='excluded_pair_capacity',witness=deficit[0]))
            else:
                mn=min(sum(weights[e] for e in combinations(T,2)) for T in K)
                target=sum(w*(G[i][j]-int(i in A and j in A)) for (i,j),w in weights.items())
                assert mn>=0 and target<0
                checks.append(dict(anchor=S,compatible=len(K),status='excluded_exact_pair_weights',min_slack=mn,target=target))
        results.append(dict(cycles=B,enumerated=comb(29,6),admissible=len(C),anchor_orbits=len(keys),checks=checks))
    return dict(status='passed',controls=controls(),profiles=results,explicit_weights=[[i,j,w] for (i,j),w in sorted(weights.items())],scope='Independent exact replay of two final anchor profiles; mathematical reduction still subject to review.')

if __name__=='__main__':
    r=verify();p=Path(__file__).resolve().parent/'receipts'/'c29_anchor_independent.json';p.parent.mkdir(exist_ok=True)
    t=p.with_suffix('.tmp');t.write_text(json.dumps(r,indent=2));t.replace(p)
    print(json.dumps({k:v for k,v in r.items() if k!='explicit_weights'}),flush=True)
