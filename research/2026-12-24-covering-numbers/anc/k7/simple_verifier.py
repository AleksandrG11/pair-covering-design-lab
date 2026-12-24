"""Standalone integer verification of simple-excess nonexistence for (29,6,1)
and (41,7,1). Python standard library only. See proof note for structural lemmas.
No claim about arbitrary excess or scientific priority. Run: python script.py.
Optional output path argument writes JSON evidence.
"""
import itertools, math, json, sys, hashlib
from functools import lru_cache
from collections import Counter
from pathlib import Path

def partitions(n, hi):
    if n == 0:
        yield ()
        return
    for a in range(min(n, hi), 2, -1):
        for tail in partitions(n-a, a):
            yield (a,)+tail

def bareiss(A):
    B=[r[:] for r in A]; n=len(B); d=1; sign=1
    for k in range(n-1):
        if B[k][k]==0:
            j=next((j for j in range(k+1,n) if B[j][k]),None)
            if j is None:return 0
            B[k],B[j]=B[j],B[k];sign=-sign
        p=B[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                x=B[i][j]*p-B[i][k]*B[k][j]
                assert x%d==0
                B[i][j]=x//d
            B[i][k]=0
        d=p
    return sign*B[-1][-1]

@lru_cache(None)
def cycle_det(a,k):
    assert a>=3
    M=[[0]*a for _ in range(a)]
    for i in range(a):
        M[i][i]=k-1;M[i][(i+1)%a]=M[i][(i-1)%a]=1
    return bareiss(M)

def gram_det(B,k):
    v=sum(B)
    A=math.prod(cycle_det(a,k) for a in B)
    assert (A*k*k)%(k+1)==0
    return A*k*k//(k+1)

def row_options(a,b,k):
    # Periodicity plus pairwise intersection bounds; no floating arithmetic.
    return [r for r in range(min(k,b)+1)
            if (a*r)%b==0 and a*r//b<=k
            and (a%b==0 or b%a==0 or r==0)
            and (a<=b or r<=1)
            and (b<=a or a*r//b<=1)]

def moments(B,k,a):
    state={(0,0)}
    target=(k,k+a+1)
    for b in B:
        nxt=set()
        for s,t in state:
            for r in row_options(a,b,k):
                x,y=s+r,t+r*(a*r//b)
                if x<=target[0] and y<=target[1]:nxt.add((x,y))
        state=nxt
    return target in state

def cyclic(k):
    # v prime for all four tested controls/targets, so one repeated distance
    # normalizes to 1; disjoint repeated edges would duplicate a second distance.
    v=k*(k-1)-1
    assert all(v%p for p in range(2,math.isqrt(v)+1))
    seed=(0,1,2)
    used={1,2};nodes=0;found=None
    def d(x,y):
        s=abs(x-y);return min(s,v-s)
    def dfs(S,available,U):
        nonlocal nodes,found
        nodes+=1
        if len(S)==k:
            h=Counter(d(x,y) for x,y in itertools.combinations(S,2))
            assert h==Counter({j:1+(j==1) for j in range(1,v//2+1)})
            found=list(S);return True
        need=k-len(S)
        if len(available)<need:return False
        for i,x in enumerate(available[:len(available)-need+1]):
            new=[d(x,y) for y in S]
            if len(set(new))!=len(new) or U.intersection(new):continue
            # Independent plain-set search; no Numba, no incremental candidate pruning.
            if dfs(S+(x,),available[i+1:],U.union(new)):return True
        return False
    dfs(seed,list(range(3,v)),used)
    return dict(nodes=nodes,witness=found)

def evaluate(k):
    v=k*(k-1)-1; seen=set();counts=Counter();rows=[]
    C=cyclic(k)
    for B in partitions(v,v):
        assert sum(B)==v and B not in seen
        seen.add(B)
        d=gram_det(B,k);assert d>0
        if math.isqrt(d)**2!=d:
            reason='nonsquare_gram_determinant'
        elif len(B)==1:
            reason='hamilton_no_cyclic_base' if C['witness'] is None else 'positive_hamilton'
        else:
            bad=next((a for a in sorted(set(B)) if not moments(B,k,a)),None)
            if bad is not None:reason='row_moment_impossible'
            else:
                pair=next(((a,b) for a,b in itertools.combinations(set(B),2)
                           if not any((a%c==0 or c%a==0) and (b%c==0 or c%b==0) for c in B)),None)
                reason='no_common_compatible_component' if pair else 'unresolved'
        counts[reason]+=1
        rows.append(dict(cycles=B,gram_det=str(d),reason=reason))
    # Independent coefficient of product_(i>=3) (1-x^i)^(-1).
    p=[0]*(v+1);p[0]=1
    for i in range(3,v+1):
        for j in range(i,v+1):p[j]+=p[j-i]
    assert p[v]==len(seen)
    return dict(k=k,v=v,partitions=len(seen),counts=dict(counts),cyclic=C,rows=rows)

def main():
    result=[evaluate(k) for k in (4,5,6,7)]
    for r in result[:2]:
        assert r['cyclic']['witness'] is not None
        assert r['counts'].get('positive_hamilton')==1
    for r in result[2:]:
        assert r['cyclic']['witness'] is None
        assert r['counts'].get('unresolved',0)==0 and r['counts'].get('hamilton_no_cyclic_base')==1
    out=dict(status='passed',script_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),results=result,scope='All simple 2-regular excesses ruled out for the two targets. Nonsimple excesses not excluded. Correctness relies on stated periodicity and Hamiltonian lemmas; no external novelty claim.')
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2))
    print(json.dumps([{k:r[k] for k in ('k','v','partitions','counts','cyclic')} for r in result],indent=2))

if __name__=='__main__':main()
