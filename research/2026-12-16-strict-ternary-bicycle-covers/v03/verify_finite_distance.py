"""Finite GF(3) distance bounds by rooted syndrome search and sparse elimination.
No dependency on the existing rank/witness checker or Laurent lifting proof.
A minimum logical cycle cannot contain a proper nonempty zero-syndrome
subvector with the same coefficients: either that subvector or its complement
would be a shorter logical cycle. Normalize any occupied coordinate to
(block,0,0) by translation and scalar multiplication. At each nonzero
syndrome check, some omitted coordinate incident to it must occur in any
completion. Branch over every such coordinate and both nonzero coefficients.
Stop at zero syndrome. This covers every possible minimum logical cycle
within the cutoff, not necessarily every decomposable cycle.
"""
from collections import Counter
import json

def add(v,w,k):
    for i,c in w.items():
        z=(v.get(i,0)+k*c)%3
        if z:v[i]=z
        else:v.pop(i,None)

def reduce(v,basis):
    v=dict(v)
    while v:
        i=max(v)
        if i not in basis:break
        add(v,basis[i],-v[i])
    return v

def check(M,a,limit):
    terms=(((0,0),(1,1),(0,a+1)),((0,0),(0,a),(1,-1)))
    assert all(len({(x%3,y%M) for x,y in t})==3 for t in terms)
    def neighbors(v):
        b,x,y=v
        return {((x+dx)%3,(y+dy)%M):1 if b==0 else 2 for dx,dy in terms[b]}
    def incident(c):
        x,y=c
        return tuple((b,(x-dx)%3,(y-dy)%M) for b,t in enumerate(terms) for dx,dy in t)
    def syndrome(v):
        s={}
        for i,k in v.items():add(s,neighbors(i),k)
        return s
    basis={}
    for x in range(3):
        for y in range(M):
            row={(b,(x+dx)%3,(y+dy)%M):1 for b in (0,1) for dx,dy in terms[1-b]}
            assert not syndrome(row)
            v=reduce(row,basis)
            if v:
                i=max(v);basis[i]={j:k*v[i]%3 for j,k in v.items()}
    records=[]
    for b in (0,1):
        root=(b,0,0);seen=set();stats=Counter();cycles=Counter();logical=Counter();witness=None
        def dfs(v,s):
            nonlocal witness
            key=tuple(sorted(v.items()))
            if key in seen:return
            seen.add(key);stats[len(v)]+=1
            if not s:
                assert not syndrome(v)
                cycles[len(v)]+=1
                if reduce(v,basis):
                    logical[len(v)]+=1
                    if witness is None or len(key)<len(witness):witness=key
                return
            if len(v)>=limit or len(s)>3*(limit-len(v)):return
            opts=min((tuple(w for w in incident(c) if w not in v) for c in sorted(s)),key=len)
            for w in opts:
                for k in (1,2):
                    t=s.copy();add(t,neighbors(w),k);v[w]=k;dfs(v,t);del v[w]
        dfs({root:1},neighbors(root))
        records.append({'root_block':b,'states_by_weight':dict(sorted(stats.items())),'terminal_zero_cycles':dict(sorted(cycles.items())),'nontrivial_logical_cycles':dict(sorted(logical.items())),'shortest_logical_witness':witness})
    weights=[w for rec in records for w in rec['nontrivial_logical_cycles']]
    return {'period':M,'a':a,'cutoff':limit,'n':6*M,'k':6*M-2*len(basis),'rank_each_check':len(basis),'minimum_distance':min(weights) if weights else None,'distance_lower_bound':min(weights) if weights else limit+1,'roots':records}

def main():
    base=check(343,18,9);cover=check(1029,18,6)
    assert base['k']==2 and cover['k']==4
    assert base['minimum_distance'] is None and base['distance_lower_bound']==10
    assert cover['minimum_distance']==6
    print(json.dumps({'method':'rooted GF(3) syndrome search plus independently implemented sparse row reduction; finite only, not infinite theorem verification','base':base,'cover':cover},indent=2))
if __name__=='__main__':main()
