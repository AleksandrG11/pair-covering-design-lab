"""Finite GF(p) rank and explicit witness replay for the generalized 2+4 family.
Independent of the strict GF(3) bit-packed checker. Not a minimum-distance search."""
from collections import deque
import json

def add(dst,src,c,p):
    for i,x in src.items():
        z=(dst.get(i,0)+c*x)%p
        if z: dst[i]=z
        else: dst.pop(i,None)

def reduce(v,basis,p):
    v=dict(v)
    while v:
        j=max(v)
        if j not in basis: break
        add(v,basis[j],-v[j],p)
    return v

def basis(p,L,M,A,B):
    b={}
    for x in range(L):
        for y in range(M):
            v={}
            for off,terms in [(0,A),(L*M,B)]:
                for dx,dy,c in terms:
                    i=off+((x+dx)%L)*M+(y+dy)%M
                    add(v,{i:c},1,p)
            v=reduce(v,b,p)
            if v:
                j=max(v)
                inv=pow(v[j],-1,p)
                b[j]={i:c*inv%p for i,c in v.items()}
    return b

def conv(p,L,M,u,terms):
    v={}
    for (x,y),c in u.items():
        for dx,dy,k in terms:
            i=((x+dx)%L,(y+dy)%M)
            add(v,{i:c*k},1,p)
    return v

def connected(L,M,A,B):
    diffs=[(x-u,y-v) for terms in (A,B) for x,y,_ in terms for u,v,_ in terms]
    seen={(0,0)};queue=deque(seen)
    while queue:
        x,y=queue.popleft()
        for dx,dy in diffs:
            z=((x+dx)%L,(y+dy)%M)
            if z not in seen:
                seen.add(z);queue.append(z)
    return len(seen)==L*M

def check(p,s):
    q=s*s;M=p*q
    A=[(0,0,1),(0,1,-1)]
    result={'p':p,'s':s,'q':q,'M':M}
    for name,L in [('base',1),('cover',p)]:
        x=0 if L==1 else 1
        B=[(0,0,1),(0,q,-1),(x,s,-1),(x,q+s,1)]
        assert len({(dx%L,dy%M) for dx,dy,c in B})==4
        assert connected(L,M,A,B)
        b=basis(p,L,M,A,B)
        assert len(b)==L*(M-1)
        if L==1:
            if p==2 or (p==3 and s%3==0):
                u={(0,j*q+i*s):j for j in range(1,p) for i in range(s)}
                v={}
            else:
                u={(0,0):1}
                v={(0,i):1 for i in range(s)}
                v.update({(0,q+i):p-1 for i in range(s)})
        else:
            u={(0,j*q):1 for j in range(p)}
            v={}
        assert conv(p,L,M,u,B)==conv(p,L,M,v,A)
        packed={xx*M+yy:c for (xx,yy),c in u.items()}
        packed.update({L*M+xx*M+yy:c for (xx,yy),c in v.items()})
        assert reduce(packed,b,p)
        broken=dict(u);broken.pop(next(iter(broken)))
        assert conv(p,L,M,broken,B)!=conv(p,L,M,v,A)
        result[name]={'n':2*L*M,'k':2*L,'rank_each_check':len(b),'connected':True,'logical_witness_weight':len(u)+len(v),'corrupted_witness_rejected':True}
    return result

if __name__=='__main__':
    cases=[(2,2),(2,3),(3,2),(3,3),(3,6),(5,2),(5,5),(7,2),(7,7)]
    print(json.dumps({'scope':'Finite ranks, connectivity and explicit logical witnesses. No exhaustive distance calculation.', 'cases':[check(p,s) for p,s in cases]},indent=2))
