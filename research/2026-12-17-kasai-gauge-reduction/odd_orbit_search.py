"""Search constant-weight logical operators by matching an even subset of block types.
Use odd lift multiplicity 3, guaranteed nontrivial base augmentation.
Complete for the specified single-copy matching patterns on Z/(P/3).
"""
import json,math,itertools,collections,time
from pathlib import Path
from verify import shifts
from symbolic_transfer import comp,inv,merge,val
def matchings(xs):
 if not xs:
  yield ();return
 a=xs[0]
 for b in xs[1:]:
  for m in matchings(tuple(x for x in xs if x!=a and x!=b)):
   yield ((a,b),)+m
def components(S,edges):
 adj={q:[] for q in S}
 for i,j in edges:adj[i].append(j);adj[j].append(i)
 seen=set();out=[]
 for q in S:
  if q in seen:continue
  a=[q];seen.add(q)
  for i in a:
   for j in adj[i]:
    if j not in seen:a.append(j);seen.add(j)
  out.append(a)
 return out
PAT=[(S,list(matchings(S))) for n in (2,4,6) for S in itertools.combinations(range(8),n)]
def try_pattern(S,mm,tab,Q,D):
 root=S[0];A={root:(1,0)};todo=[root];adj={q:[] for q in S}
 for r,m in enumerate(mm):
  for u,v in m:adj[u].append((v,tab[r,u,v]));adj[v].append((u,tab[r,v,u]))
 eq=[]
 # First screen the translation component modulo D, which is a homomorphism.
 for u in todo:
  for v,h in adj[u]:
   q=comp(h,A[u],Q)
   if v not in A:A[v]=q;todo.append(v)
   else:
    if (q[1]-A[v][1])%D:return None
    eq.append(((q[0]-A[v][0])%Q,(A[v][1]-q[1])%Q))
 if len(A)!=len(S):return None
 x,m=0,1
 for a,b in eq:
  g=math.gcd(a,Q)
  if b%g:return None
  p=Q//g;y=0 if p==1 else b//g*pow(a//g,-1,p)%p
  z=merge(x,m,y,p)
  if z is None:return None
  x,m=z
 return {u:val(f,x,Q) for u,f in A.items()}
def run(rule,t,side):
 P=192*2**t;D0=96*2**(t//2);a=[(1+D0*s)%P for s in rule['S']];b=shifts(P,a,rule['M'],rule['theta'],3,8)
 Q=P//3;D=math.gcd(Q,D0);base=24 if side==0 else 0
 G=[(a[base+i]%Q,b[base+i]%Q) for i in range(24)];tab={(r,u,v):comp(inv(G[r*8+v],Q),G[r*8+u],Q) for r in range(3) for u in range(8) for v in range(8)}
 count=0;screened=0
 for S,ms in PAT:
  for ma in ms:
   for mb in ms:
    # Necessary compatibility on each alternating cycle of the first two rows modulo D.
    ok=True;adj={q:[] for q in S}
    for r,m in ((0,ma),(1,mb)):
     for u,v in m:adj[u].append((v,tab[r,u,v][1]%D));adj[v].append((u,tab[r,v,u][1]%D))
    pot={}
    for q in S:
     if q in pot:continue
     todo=[q];pot[q]=0
     for u in todo:
      for v,delta in adj[u]:
       z=(pot[u]+delta)%D
       if v not in pot:pot[v]=z;todo.append(v)
       elif pot[v]!=z:ok=False;break
      if not ok:break
     if not ok:break
    count+=len(ms)
    if not ok:continue
    for mc in ms:
     screened+=1
     pos=try_pattern(S,(ma,mb,mc),tab,Q,D)
     if pos is None:continue
     W=sorted(8*(x+j*Q)+u for u,x in pos.items() for j in range(3))
     syn=set()
     for q in W:
      x,u=divmod(q,8)
      for r in range(3):syn.symmetric_difference_update([(r,(a[base+r*8+u]*x+b[base+r*8+u])%P)])
     assert not syn and len(W)==3*len(S) and 0<len(S)<8
     return dict(t=t,P=P,side=side,weight=len(W),support=W,types=S,patterns=count,screened=screened)
 return dict(t=t,P=P,side=side,weight=None,patterns=count,screened=screened)
if __name__=='__main__':
 rule=json.loads(Path('main.json').read_text());out=[]
 for t in range(21):
  for side in (0,1):
   start=time.monotonic();z=run(rule,t,side);z['seconds']=round(time.monotonic()-start,2);out.append(z);Path('odd_orbit_results.json').write_text(json.dumps(out,indent=2));print('ODD_ORBIT',json.dumps(z),flush=True)
 print('ODD_ORBIT_FINAL',len(out),flush=True)
