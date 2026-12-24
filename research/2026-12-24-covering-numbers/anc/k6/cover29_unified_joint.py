"""Exact full joint feature enumeration for residual C29 profiles.
Numeric projection proposes separation only; all certificate checks exact.
"""
import pathlib,sys,json,itertools,math
from collections import Counter
import numpy as np
P=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(P/'cover41'))
import verify_k6 as v
OUT=P/'receipts/c29_unified_joint.json'
def types(B):
 C=Counter(B);A=sorted(C);d=math.lcm(7,*(v.inverse_row(a)[0] for a in A));goal=d*8//7
 names=['columns'];target=[29];banks=[]
 for a in A:
  m=C[a];D,T=v.local_patterns(a);T=[(s,q*(d//D),h) for s,q,h in T if q*(d//D)<=goal]
  z=(0,)*(a//2);states={(0,0,z)}
  for _ in range(m):
   states={(s+t,q+w,tuple(x+y for x,y in zip(h,g))) for s,q,h in states for t,w,g in T if s+t<=6 and q+w<=goal}
  # local features in required order, and equal-length cross products.
  bank=[]
  for s,q,h in states:
   f=(s,*h)
   if m>1:f+= (s*(s-1)//2-sum(h),)
   bank.append((s,q,f))
  banks.append(bank)
  names.append(f'selected_{a}');target.append(6*a*m)
  for j in range(1,a//2+1):
   names.append(f'within_{a}_{j}');target.append(m*(a//2 if 2*j==a else a)*(3 if a==2 else 2 if j==1 else 1))
  if m>1:names.append(f'same_length_cross_{a}');target.append(m*(m-1)//2*a*a)
 for a,b in itertools.combinations(A,2):
  names.append(f'different_lengths_{a}_{b}');target.append(a*C[a]*b*C[b])
 # Join only exact required total weight and leverage.
 states={(0,0,(),())}
 for bank in banks:
  states={(s+t,q+w,weights+(t,),f+g) for s,q,weights,f in states for t,w,g in bank if s+t<=7 and q+w<=goal}
 Z=set()
 for s,q,weights,f in states:
  if s==6 and q==goal:Z.add((1,*f,*(weights[i]*weights[j] for i,j in itertools.combinations(range(len(A)),2))))
 assert Z and all(len(z)==len(target) for z in Z)
 return names,target,sorted(Z)
def separate(B):
 names,t,Z=types(B)
 X=np.asarray(Z,dtype=np.int64);T=np.asarray(t,dtype=np.int64)
 # Test exact integer separators first. Column constant adjusted to exact min.
 def check(y):
  y=np.asarray(y,dtype=np.int64);y[0]=0;minimum=int(np.min(X@y));y[0]=-minimum
  if int(T@y)>=0:return None
  r=dict(cycles=list(B),names=names,multipliers=y.tolist(),target=t,status='excluded_exact_farkas')
  cert=v.farkas_min(B,r);assert cert['negative_target']==int(T@y)
  return dict(record=r,check=cert)
 for j in range(1,len(t)):
  for sign in (-1,1):
   y=np.zeros(len(t),dtype=np.int64);y[j]=sign;r=check(y)
   if r:return dict(types=len(Z),**r)
 # Projection to convex hull, exact validation of proposed separating vector.
 Y=X[:,1:].astype(float);u=T[1:]/29.;scale=np.maximum(np.max(abs(Y),axis=0),1);Y/=scale;u/=scale
 z=Y[0].copy()
 for k in range(50000):
  g=z-u;dot=Y@g;i=int(dot.argmin());q=Y[i];gap=float(dot[i]-u@g)
  if gap>1e-10:
   for factor in (10,100,1000,10000,1000000):
    y=np.r_[0,np.rint(factor*g/scale)].astype(np.int64);r=check(y)
    if r:return dict(types=len(Z),iterations=k,**r)
  d=q-z;den=float(d@d)
  if den<1e-22:break
  z+=float(np.clip(-g@d/den,0,1))*d
 return dict(cycles=list(B),types=len(Z),status='unresolved',iterations=k)
def main():
 p=json.loads((P/'receipts/c29_unified_screen.json').read_text());assert p['status']=='complete';rows=[]
 for B in p['remaining']:
  r=separate(tuple(B));rows.append(r);print(r,flush=True)
  f=OUT.with_suffix('.tmp');f.write_text(json.dumps(dict(status='complete' if len(rows)==len(p['remaining']) else 'running',rows=rows,scope='Only explicit exact Farkas certificates can exclude profiles. Solver/projection failure is unresolved.'),indent=2));f.replace(OUT)
if __name__=='__main__':main()