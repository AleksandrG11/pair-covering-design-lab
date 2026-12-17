"""Replay gauge reduction on pinned square-zero APM rule, exact affine arithmetic."""
import json,math,itertools,collections
from pathlib import Path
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
C=[c for v,c in R if any(c)]
def det(A):
 n=len(A);total=0
 for p in itertools.permutations(range(n)):
  sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
  total+=sign*math.prod(A[i][p[i]] for i in range(n))
 return total
# Independent certificate of the rank-four lattice index. Two independent
# annihilating forms below show rank <=4; gcd of maximal minors gives index.
minor_gcd=0
for a in itertools.combinations(range(len(C)),4):
 for b in itertools.combinations(range(6),4):
  minor_gcd=math.gcd(minor_gcd,det([[C[i][j] for j in b] for i in a]))
assert minor_gcd==2
d=[1,1,1,2,0,0] # independently established by gauge_verify.py
l=[2,1,-1,1,0,0];assert all(sum(a*b for a,b in zip(c,l))==sum(a*b for a,b in zip(c,sg))==0 for c in C)
# Step words, composed right-to-left. Their slope and translation coefficients.
steps=[red(wi(W[f*8+b+1])+W[f*8+a+1]) for f in range(6) for a in range(8) for b in range(8) if a!=b]
N=[norm(w) for w in steps]
vmax=max(sum(map(abs,v)) for v,c in N);cmax=max(sum(map(abs,c)) for v,c in N);smax=max(abs(sum(a*b for a,b in zip(v,sg))) for v,c in N);lmax=max(abs(sum(a*b for a,b in zip(v,l))) for v,c in N);clmax=max(abs(sum(a*b for a,b in zip(c,l))) for v,c in N)
print('REDUCTION',json.dumps(dict(steps=len(z['steps']),gens=G,slopes=sg,smith=d,central_relations=C,vmax=vmax,cmax=cmax,smax=smax,lmax=lmax,clmax=clmax)),flush=True)

assert len(z["steps"])==29
assert vmax==8 and cmax==19 and smax==4 and lmax==3 and clmax==6
def F(r):
 return 16*sum(2**j*math.comb(6,j)*math.comb(8*r,j) for j in range(7))*(12*r*r+1)
for p,q,r,exponent in [(5,4,270,87),(17,16,1187,104)]:
 f=F(r);assert p**r>q**r*f and f<2**exponent
 print("EXACT_BOUND",p,q,r,f,exponent)
print("CERTIFICATE_PASS")
