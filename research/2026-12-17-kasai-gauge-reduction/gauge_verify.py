"""Replay gauge reduction on pinned square-zero APM rule, exact affine arithmetic."""
import json,math,itertools,collections
from pathlib import Path
from verify import shifts
from zsnf import smith
from symbolic_transfer import comp,inv
rule=json.loads(Path('main.json').read_text());z=json.loads(Path('gauge_presentation.json').read_text());G=z['gens'];W={int(k):v for k,v in z['words'].items()};r,c=z['rr'],z['cc'];S=rule['S'];sg=[S[r*8+c]-S[((g-1)//8)*8+c]+S[g-1]-S[r*8+(g-1)%8] for g in G]
assert G==[4,16,38,42,44,46] and sg==[1,0,3,0,3,2]
def red(w):
 a=[]
 for x in w:
  if a and a[-1]==-x:a.pop()
  else:a.append(x)
 return a
def wi(w):return [-x for x in w[::-1]]
def cyc(w):
 w=red(w)
 while len(w)>1 and w[0]==-w[-1]:w=w[1:-1]
 return w
def sub(w,g,v):return red(x for y in w for x in (v if y==g else wi(v) if y==-g else [y]))
# Replay all elimination steps from the original 36 matching relations.
init={k:[] if (k-1)//8==r or (k-1)%8==c else [k] for k in range(1,49)}
rels=[cyc(init[24+j*8+u+1]+wi(init[i*8+u+1])+init[i*8+v+1]+wi(init[24+j*8+v+1])) for i in range(3) for j in range(3) for u,v in rule['M'][i][j]]
rels=[w for w in rels if w];W0=init.copy();remaining={g for g,w in W0.items() if w}
for g,w,v in z['steps']:
 assert g in remaining and w in rels and sum(abs(x)==g for x in w)==1
 i=next(i for i,x in enumerate(w) if abs(x)==g);tail=w[i+1:]+w[:i];assert v==(wi(tail) if w[i]>0 else tail)
 remaining.remove(g);rels.remove(w);rels=[cyc(sub(w,g,v)) for w in rels];rels=[w for w in rels if w];W0={k:sub(w,g,v) for k,w in W0.items()}
assert sorted(remaining)==G and W0==W and rels==z['rels']
def norm(w):
 v=[0]*6;c=[0]*6;s=0
 for x in w:
  i=G.index(abs(x));e=1 if x>0 else -1;v[i]+=e;c[i]+=e*s+(sg[i] if e==-1 else 0);s+=e*sg[i]
 assert 2*sum(a*b for a,b in zip(c,sg))==s*s-sum(a*b*b for a,b in zip(v,sg))
 return v,c
R=[norm(w) for w in rels];assert all(not any(v) for v,c in R)
C=[c for v,c in R if any(c)];d,Q=smith(C);assert [abs(x) for x in d if x]==[1,1,1,2]
l=[2,1,-1,1,0,0];assert all(sum(a*b for a,b in zip(c,l))==sum(a*b for a,b in zip(c,sg))==0 for c in C)
# Step words, composed right-to-left. Their slope and translation coefficients.
steps=[red(wi(W[f*8+b+1])+W[f*8+a+1]) for f in range(6) for a in range(8) for b in range(8) if a!=b]
N=[norm(w) for w in steps]
vmax=max(sum(map(abs,v)) for v,c in N);cmax=max(sum(map(abs,c)) for v,c in N);smax=max(abs(sum(a*b for a,b in zip(v,sg))) for v,c in N);lmax=max(abs(sum(a*b for a,b in zip(v,l))) for v,c in N);clmax=max(abs(sum(a*b for a,b in zip(c,l))) for v,c in N)
print('REDUCTION',json.dumps(dict(steps=len(z['steps']),gens=G,slopes=sg,smith=d,central_relations=C,vmax=vmax,cmax=cmax,smax=smax,lmax=lmax,clmax=clmax)),flush=True)
def evaluate(w,A,P):
 v=(1,0)
 for g in w:v=comp(v,A[g] if g>0 else inv(A[-g],P),P)
 return v
out=[]
for t in range(21):
 P=192*2**t;D=96*2**(t//2);a=[(1+D*s)%P for s in S];b=shifts(P,a,rule['M'],rule['theta'],3,8)
 F={i+1:(a[i],b[i]) for i in range(48)}
 # New qubit coordinate f_(r,j)(u); new check coordinate f_(r,c) f_(i,c)^(-1)(v).
 A={}
 for i in range(6):
  for j in range(8):
   A[i*8+j+1]=comp(comp(comp(F[r*8+c+1],inv(F[i*8+c+1],P),P),F[i*8+j+1],P),inv(F[r*8+j+1],P),P)
 assert all(A[i]==(1,0) for i,w in init.items() if not w)
 assert all(A[g][0]==(1+D*s)%P for g,s in zip(G,sg))
 assert all(evaluate(w,A,P)==A[k] for k,w in W.items())
 assert all(evaluate(w,A,P)==(1,0) for w in rels)
 assert all(sum(ci*D*A[g][1] for ci,g in zip(cr,G))%P==0 for cr in C)
 # Every reduced transition word is exactly the actual transition.
 for i in range(6):
  for j in range(8):
   for k in range(8):
    assert evaluate(red(wi(W[i*8+k+1])+W[i*8+j+1]),A,P)==comp(inv(A[i*8+k+1],P),A[i*8+j+1],P)
 out.append(dict(t=t,P=P,gauge_edges=48,transition_checks=384,relators=len(rels)))
 print('GAUGE_CONTROL',t,P,flush=True)
Path('gauge_verified.json').write_text(json.dumps(dict(gens=G,slopes=sg,central_relations=C,smith=d,vmax=vmax,cmax=cmax,smax=smax,lmax=lmax,clmax=clmax,controls=out),indent=2))
print('GAUGE_FINAL',len(out),flush=True)
