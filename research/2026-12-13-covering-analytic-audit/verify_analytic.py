"""Independent projection formula and orthogonal-coordinate residual Gram replay."""
import json,itertools as it,math,time,collections,sys
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
def req(v,msg):
    if not v: raise ValueError(msg)
def C(n): return n*(n-1)//2
def dot(a,b): return sum(x*y for x,y in zip(a,b))
class Projector:
    def __init__(self,v,k,m,L,z):
        self.v,self.k,self.m,self.L,self.z=v,k,m,L,z
        self.d=(v-2)//(k-1)+1;self.u=L-2*z
        d,u=self.d,self.u
        req(d>2 and u>=0,"invalid projector parameters")
        self.s=F(u,d-1)+F(2*z,d)
        self.S=m-d*d*self.s/(1+self.s)
        req(self.S>0,"nonpositive Schur complement")
    def correction(self,c,t,e,w):
        s,d,S=self.s,self.d,self.S
        return -c*e/(1+s)+(t-d*c/(1+s))*(w-d*e/(1+s))/S
    def lowcol(self,a,f,c):
        d=self.d
        x=F(a,d-1)+F(f+2*c,d)
        q=F(a,d-1)+F(f*(d-1),d*(d-2))+F(2*c,d)
        return x,q+self.correction(x,1,x,1)
    def high(self,D,s):
        d,z,u=self.d,self.z,self.u
        x=F(u+s,d-1)+F(2*z,d)
        q=F(u+3*s,d-1)+F(2*z,d)
        return x,D-q-self.correction(x,D,x,D)
    def highpair(self,D,s,E,t):
        d,u,z=self.d,self.u,self.z
        a,_=self.high(D,s);b,_=self.high(E,t)
        return F(u+s+t,d-1)+F(2*z,d)+self.correction(a,D,b,E)
    def types(self,D=None,s=0):
        d,u,z,k,L,v,m=self.d,self.u,self.z,self.k,self.L,self.v,self.m
        target=[m,d*u,2*d*z,2*z,C(u),u*2*z,C(2*z)-z]
        if D is not None:
            target += [d*s,C(s),s*(u-s),s*2*z,D,2*s,u-s,2*z]
            h,delta=self.high(D,s)
            if delta<0:return [],target
        rows=[]
        for c in range(z+1):
          for f in range(z-c+1):
            for a in range(u+1):
                b=f+2*c;l=a+b
                if not 0<=k-l<=v-L:continue
                x,q=self.lowcol(a,f,c)
                if q>1:continue
                row=[1,a,b,c,C(a),a*b,C(b)-c]
                if D is None:rows.append(row);continue
                for t in range(max(0,a-u+s),min(a,s)+1):
                    ph=F(a+t,d-1)+F(b,d)+self.correction(x,1,h,D)
                    for y in (0,1):
                        if not 0<=k-l-y<=v-L-1:continue
                        if (y-ph)**2<=delta*(1-q):
                            rows.append(row+[t,C(t),t*(a-t),t*b,y,y*t,y*(a-t),y*b])
        return rows,target
def valid(rows,target,cert):
    st=cert["status"]
    if st in ("excluded_no_types","excluded_exact_empty"):return not rows
    if st!="excluded_exact_farkas":return False
    y=cert["certificate"]
    return cert["target"]==target and len(y)==len(target) and all(type(t) is int for t in y) and all(dot(y,row)>=0 for row in rows) and dot(y,target)<0
def residual(P,degrees,allowed):
    v,k,m,L,z,d,u=P.v,P.k,P.m,P.L,P.z,P.d,P.u
    rankmax=m-L-1
    opts={D:[s for s in allowed[D] if P.high(D,s)[1]>=0] for D in set(degrees)}
    if any(not s for s in opts.values()):return True,0
    h=sorted(degrees,key=lambda D:(len(opts[D]),D))
    @lru_cache(None)
    def pairs(D,s,E,t):
        if s+t>u:return ()
        a=P.high(D,s)[1];b=P.high(E,t)[1];w=P.highpair(D,s,E,t)
        hi=min(D,E,1+D*(k-1)-(v-1)-s,1+E*(k-1)-(v-1)-t)
        return tuple((F(j)-w,j-1) for j in range(1,hi+1) if (F(j)-w)**2<=a*b)
    steps=0
    end=time.monotonic()+120
    def visit(i,ss,coords,weights,basis,rem,left):
        nonlocal steps
        steps+=1
        if steps%256==0 and time.monotonic()>end:raise TimeoutError("residual search timed out")
        if i==len(h):return left==0 and not any(rem)
        D=h[i]
        for s in opts[D]:
            if s>left or left-s>sum(max(opts[E]) for E in h[i+1:]):continue
            if i and h[i]==h[i-1] and s<ss[-1]:continue
            dd=P.high(D,s)[1];budget=D*(k-1)-(v-1)-s
            pp=[{x:e for x,e in pairs(h[j],t,D,s) if e<=rem[j]} for j,t in enumerate(ss)]
            if any(not a for a in pp):continue
            for values in it.product(*(pp[j] for j in basis)):
                w=[]
                for l,j in enumerate(basis):
                    # Orthogonal basis vector of index l was created by row j.
                    req(coords[j][l]==1,"basis invariant")
                    w.append((values[l]-sum(weights[q]*w[q]*coords[j][q] for q in range(l)))/weights[l])
                extra=dd-sum(wt*x*x for wt,x in zip(weights,w))
                if extra<0 or (extra>0 and len(weights)>=rankmax):continue
                rr=rem[:];cost=0
                for j in range(i):
                    x=sum(a*b*c for a,b,c in zip(weights,w,coords[j]))
                    if x not in pp[j]:break
                    e=pp[j][x];rr[j]-=e;cost+=e
                else:
                    if cost>budget:continue
                    rr.append(budget-cost)
                    if any(rr[j]>sum(min(h[j],E)-1 for E in h[i+1:]) for j in range(i+1)):continue
                    if extra>0:
                        cc=[r+[F(0)] for r in coords]+[w+[F(1)]]
                        ww=weights+[extra];bb=basis+[i]
                    else:cc=coords+[w];ww=weights;bb=basis
                    if visit(i+1,ss+[s],cc,ww,bb,rr,left-s):return True
        return False
    return not visit(0,[],[],[],[],[],u),steps

def profiles(v,k,b):
    d=(v-2)//(k-1)+1
    def parts(n,lo=1):
        if not n:yield []
        for i in range(lo,n+1):
            for p in parts(n-i,i):yield [i]+p
    total=0;out=set()
    for excess in parts(b*k-v*d):
        ds=[d]*(v-len(excess))+[d+x for x in excess]
        total+=1;L=ds.count(d)
        if L>b:continue
        budgets=[(k-1)*D-(v-1) for D in ds]
        upper=0
        for i,D in enumerate(ds):
            dp={0:0}
            for j,E in enumerate(ds):
                if j==i:continue
                cap=min(D-1,E-1,budgets[i],budgets[j]);nxt={}
                for used,val in dp.items():
                    for q in range(min(cap,budgets[i]-used)+1):
                        nxt[used+q]=max(nxt.get(used+q,-1),val+C(q+1))
                dp=nxt
            if budgets[i] not in dp:break
            upper+=dp[budgets[i]]
        else:
            T=C(b);S=sum(C(D) for D in ds)
            for z in range(L//2+1):
                a=(C(d)-1)*L;t=L-z;n=T-a-t;s=S-a-2*t
                if n<0 or not 0<=s<=n*min(k,v-L):continue
                low=t
                if n:
                    q,r=divmod(s,n);low+=(n-r)*C(q)+r*C(q+1)
                if low<=upper//2:out.add((v,k,b,tuple(ds),z))
    return total,out

def main():
    root=Path(sys.argv[1])
    paths=sorted((root/'results/math_family_proof_v2').glob('[0-9]*.json'))
    inventory=set();counts={};checks=0;tampered=0;results=[]
    for f in paths:
        r=json.loads(f.read_text());v,k,m,z,ds=(r[q] for q in ('v','k','m','z','degrees'))
        d=(v-2)//(k-1)+1;L=ds.count(d)
        key=(v,k,m,tuple(ds),z);req(key not in inventory,"duplicate branch");inventory.add(key)
        P=Projector(v,k,m,L,z);status=r["status"];allowed={};steps=0
        def test(rows,target,cert):
            nonlocal checks,tampered
            req(valid(rows,target,cert),"invalid certificate "+f.name);checks+=1
            if cert["status"]=="excluded_exact_farkas":
                for vec in ([0]*len(target),[-x for x in cert["certificate"]]):
                    bad=dict(cert,certificate=vec)
                    req(not valid(rows,target,bad),"accepted corrupted Farkas vector")
                    tampered+=1
        if status=="excluded_exact_column":
            rows,target=P.types();test(rows,target,r["column"])
        else:
            for D in sorted(set(x for x in ds if x>d)):
                allowed[D]=[]
                for s in range(min(P.u,D*(k-1)-(v-1))+1):
                    c=r["marked_certificates"][f"{D}_{s}"]
                    if c["status"].startswith("excluded"):
                        rows,target=P.types(D,s);test(rows,target,c)
                    else:allowed[D].append(s)
            reach={0}
            for D in (D for D in ds if D>d):reach={t+s for t in reach for s in allowed[D] if t+s<=P.u}
            if status=="excluded_exact_marked":req(P.u not in reach,"marked sum possible")
            elif status=="excluded_exact_gram":
                ok,steps=residual(P,[D for D in ds if D>d],allowed)
                req(ok,"residual Gram not excluded")
            else:raise ValueError("unknown status")
        counts[status]=counts.get(status,0)+1
        results.append(dict(file=f.name,status=status,search_nodes=steps));print(f.name,status,steps,flush=True)
    a,A=profiles(36,7,32);b,B=profiles(49,8,44)
    req(a==22 and b==30 and inventory==A|B and len(inventory)==51,"branch inventory mismatch")
    print("PROFILES",a,b,"BRANCHES",len(inventory),"CERTIFICATES",checks,"TAMPERED",tampered,"COUNTS",counts,flush=True)
    out=dict(status="passed",profiles=[a,b],branches=len(inventory),certificate_checks=checks,negative_controls=tampered,counts=counts,rows=results,scope="independent analytic projector and orthogonal-coordinate residual search; not independent human review")
    (Path(__file__).parent/'summary.json').write_text(json.dumps(out,indent=2))
if __name__=="__main__":main()
