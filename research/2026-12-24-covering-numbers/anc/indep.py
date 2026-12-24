# Independent re-implementation of the three basic necessary conditions for
# symmetric pair coverings with v=k^2-k-1 (written from the mathematics, not from the project code)
import sys, math, itertools, time
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
k=int(sys.argv[1]); v=k*k-k-1
def parts(n,hi):
    if n==0: yield (); return
    for a in range(min(n,hi),1,-1):
        for r in parts(n-a,a): yield (a,)+r
def det_exact(M):
    M=[r[:] for r in M]; n=len(M); prev=1
    for i in range(n-1):
        for j in range(i+1,n):
            for l in range(i+1,n):
                M[j][l]=(M[j][l]*M[i][i]-M[j][i]*M[i][l])//prev
        prev=M[i][i]
    return M[-1][-1]
def block(a):
    M=[[0]*a for _ in range(a)]
    for i in range(a):
        M[i][i]+=k-1; M[i][(i+1)%a]+=1; M[i][(i-1)%a]+=1
    return M
@lru_cache(None)
def det(a): return det_exact(block(a))
@lru_cache(None)
def invrow(a):
    # solve D x = e0 exactly
    n=a; A=[[F(x) for x in row]+[F(1 if i==0 else 0)] for i,row in enumerate(block(a))]
    for c in range(n):
        p=A[c][c]; A[c]=[x/p if x else x for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]:
                f=A[r][c]; A[r]=[x-f*y if y else x for x,y in zip(A[r],A[c])]
    r=[A[i][n] for i in range(n)]
    d=math.lcm(*(x.denominator for x in r))
    return d,[int(x*d) for x in r]
@lru_cache(None)
def bank(a):
    d,r=invrow(a); goal=d*(k+2)//(k+1)
    out={0:{0}}
    for s in range(1,min(a,k)+1):
        vals=set()
        def walk(S,q,lo):
            if len(S)==s:
                if q<=goal: vals.add(q)
                return
            for x in range(lo,a-(s-len(S))+1):
                nq=q+r[0]+2*sum(r[x-y] for y in S)
                S.append(x); walk(S,nq,x+1); S.pop()
        walk([0],r[0],1)
        out[s]=vals
    return d,out
def combine(comps,den,goal):
    q={0:{0}}
    for b in comps:
        d,B=bank(b); m=den//d; z={}
        for s,X in q.items():
            for t,Y in B.items():
                if s+t>k: continue
                Z=z.setdefault(s+t,set())
                for x in X:
                    for y in Y:
                        w=x+y*m
                        if w<=goal: Z.add(w)
        q=z
    return q
def moment_ok(a,allowed):
    if not allowed: return False
    target=a*k; pair=a*(a+1)//2; full=(1<<(pair+1))-1
    D={0:1}
    for _ in range(v):
        E={}
        for w,b in D.items():
            for s in allowed:
                if w+s<=target:
                    E[w+s]=E.get(w+s,0)|((b<<(s*(s-1)//2))&full)
        D=E
    return bool(D.get(target,0)>>pair&1)
C=Counter(); left=[]; t0=time.time()
P=list(parts(v,v))
for B in P:
    D=1
    for a in B: D*=det(a)
    num=D*k*k
    if num%(k+1) or math.isqrt(num//(k+1))**2!=num//(k+1): C['determinant']+=1; continue
    den=math.lcm(k+1,*(invrow(a)[0] for a in set(B))); goal=den*(k+2)//(k+1)
    bad=None; feasible_any=None
    for a in sorted(set(B),reverse=True):
        rest=list(B); rest.remove(a); rest.sort()
        q=combine(rest,den,goal); d,Ba=bank(a); m=den//d
        allowed=[s for s in range(min(a,k)+1) if any((goal-y*m) in q.get(k-s,()) for y in Ba[s])]
        if not allowed: bad='no_column'; break
        if not moment_ok(a,allowed): bad='moment'; break
    if bad: C[bad]+=1
    else: left.append(B)
print('k',k,'v',v,'partitions',len(P),dict(C),'remaining',len(left),left if len(left)<12 else left[:6],'sec',round(time.time()-t0,1))
