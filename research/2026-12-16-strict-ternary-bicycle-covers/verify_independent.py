"""Independent finite rank/witness check, 16 Dec 2026. Python 3 standard library.
Does not compute exact distances or certify the infinite proof.
"""
import json
from collections import deque

P=3

def add(v,w):
    a,b=v; c,d=w
    z=~(a|b); h=~(c|d)
    return ((a&h)|(z&c)|(b&d),(b&h)|(z&d)|(a&c))

def pack(indices):
    out=(0,0)
    for i in indices: out=add(out,(1<<i,0))
    return out

def reduce(v,pivots):
    while v[0]|v[1]:
        i=(v[0]|v[1]).bit_length()-1
        if i not in pivots: break
        p=pivots[i]
        v=add(v,p[::-1] if (v[0]>>i)&1 else p)
    return v

def basis(M,A,B):
    p={}; n=3*M
    for x in range(3):
        for y in range(M):
            v=pack([((x+dx)%3)*M+(y+dy)%M for dx,dy in A]+[n+((x+dx)%3)*M+(y+dy)%M for dx,dy in B])
            v=reduce(v,p)
            if v[0]|v[1]:
                i=(v[0]|v[1]).bit_length()-1
                p[i]=v if (v[0]>>i)&1 else v[::-1]
    return p

def mul(M,support,terms):
    r={}
    for x,y in support:
        for dx,dy in terms:
            k=((x+dx)%3,(y+dy)%M); r[k]=(r.get(k,0)+1)%3
    return {k:v for k,v in r.items() if v}

def connected(M,A,B):
    diffs=[(a[0]-b[0],a[1]-b[1]) for terms in (A,B) for a in terms for b in terms]
    visited={(0,0)}; q=deque(visited)
    while q:
        x,y=q.popleft()
        for dx,dy in diffs:
            k=((x+dx)%3,(y+dy)%M)
            if k not in visited: visited.add(k);q.append(k)
    return len(visited)==3*M

def check(m,a):
    A=[(0,0),(0,a),(1,-1)]; B=[(0,0),(1,1),(0,a+1)]
    r={"m":m,"a":a,"theorem_domain":m>=343 and a>=18 and a*a<m and a%3!=1}
    for name,M in [('base',m),('cover',3*m)]:
        n=3*M
        assert len({(x%3,y%M) for x,y in A})==len({(x%3,y%M) for x,y in B})==3
        assert connected(M,A,B)
        p=basis(M,A,B)
        k=2*n-2*len(p)
        expect=2 if name=='base' else (6 if a%3==1 else 4)
        assert k==expect,(m,a,name,k,expect)
        u=[(x,0) for x in range(3)];v=[(x,1) for x in range(3)]
        assert mul(M,u,B)==mul(M,v,A)
        assert mul(M,u[:-1],B)!=mul(M,v,A)
        g=pack([x*M+y for x,y in u]+[n+x*M+y for x,y in v])
        nontrivial=reduce(g,p)!=(0,0)
        assert nontrivial==(name=='cover')
        r[name]={'n':2*n,'rank_each_check':len(p),'k':k,'connected':True,'weight_six_cycle':True,'cycle_nontrivial':nontrivial,'corrupted_cycle_rejected':True}
    # Each term projects bijectively in both polynomial blocks; inverse offsets likewise.
    for terms in (A,B):
        assert len({(x%3,y%m) for x,y in terms})==len({(x%3,y%(3*m)) for x,y in terms})==3
    r['cover_degree']=3
    return r

def main():
    cases=[(7,2),(49,6),(343,18),(343,17),(343,16)]
    results=[check(*case) for case in cases]
    print(json.dumps({'method':'independent finite GF(3) ranks and cycle/stabilizer checks; not exact distance or proof certification','cases':results},indent=2))
if __name__=='__main__':main()
