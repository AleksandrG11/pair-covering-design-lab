"""Offline exact replay of the finite-geometry root certificates.
Python standard library, no network. Verifies algebraic consequences of the
released coefficient polynomials, not their full upstream physical derivation."""
import math,json
from pathlib import Path
from fractions import Fraction as F
def trim(a):
 a=list(a)
 while a and a[-1]==0:a.pop()
 return a
def add(a,b,sg=1):
 z=[0]*max(len(a),len(b))
 for i,v in enumerate(a):z[i]+=v
 for i,v in enumerate(b):z[i]+=sg*v
 return trim(z)
def mul(a,b):
 if not a or not b:return []
 z=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]+=x*y
 return trim(z)
def exactdiv(a,b):
 a=trim(a);b=trim(b);assert b
 q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  i=len(a)-len(b);v,r=divmod(a[-1],b[-1]);assert r==0
  q[i]=v
  for j,x in enumerate(b):a[i+j]-=v*x
  a=trim(a)
 assert not a
 return trim(q)
def primitive(a):
 a=trim(a)
 if not a:return []
 g=math.gcd(*a);return [v//g for v in a]
def prem(a,b):
 a=primitive(a);b=primitive(b);assert b
 # Positive scaling only: remainder sign unchanged relative to rational division.
 while len(a)>=len(b):
  i=len(a)-len(b);v=a[-1];w=b[-1];g=math.gcd(v,w)
  s=abs(w)//g;t=v*(1 if w>0 else -1)//g
  a=primitive(add([s*x for x in a],[0]*i+[t*x for x in b],-1))
 return a
def deriv(a):return [i*v for i,v in enumerate(a) if i]
def sign_at(a,x):
 # homogeneous integer evaluation, avoid Fraction explosion.
 u,v=x.numerator,x.denominator;z=0;d=1
 for c in reversed(a):z=z*u+c*d;d*=v
 return (z>0)-(z<0)
def root_isolate(a,eps=F(1,10**9)):
 a=primitive(a);assert a
 while a and not a[0]:a=a[1:]
 while sum(a)==0:a=exactdiv(a,[-1,1])
 if len(a)<=1:return []
 s=[a,deriv(a)]
 while True:
  r=prem(s[-2],s[-1])
  if not r:break
  s.append([-x for x in r])
 def var(x):
  z=[v for p in s if (v:=sign_at(p,x))]
  return sum(x!=y for x,y in zip(z,z[1:]))
 out=[];stack=[(F(0),F(1),var(F(0)),var(F(1)))]
 while stack:
  l,r,vl,vr=stack.pop();n=vl-vr;assert n>=0
  if not n:continue
  if n==1 and r-l<eps:out.append((l,r));continue
  m=(l+r)/2
  if not sign_at(a,m):
   for k in range(3,len(a)+5):
    m=l+(r-l)/k
    if sign_at(a,m):break
   else:raise AssertionError('split')
  vm=var(m);assert vl>=vm>=vr
  stack.extend([(l,m,vl,vm),(m,r,vm,vr)])
 return sorted(out)
def determinant(M):
 M=[[v[:] for v in row] for row in M];n=len(M);prev=[1];sg=1
 for k in range(n-1):
  if not M[k][k]:
   i=next((i for i in range(k+1,n) if M[i][k]),None)
   if i is None:return []
   M[i],M[k]=M[k],M[i];sg=-sg
  p=M[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    z=add(mul(p,M[i][j]),mul(M[i][k],M[k][j]),-1)
    M[i][j]=exactdiv(z,prev)
   M[i][k]=[]
  prev=p
 return [sg*x for x in M[-1][-1]]
def resultant(A,B):
 n=len(A)-1;m=len(B)-1
 M=[]
 for i in range(m):M.append([[] for _ in range(i)]+list(reversed(A))+[[] for _ in range(m-1-i)])
 for i in range(n):M.append([[] for _ in range(i)]+list(reversed(B))+[[] for _ in range(n-1-i)])
 assert len(M)==n+m and all(len(r)==n+m for r in M)
 return determinant(M)
def evalpoly(a,r):
 v=F(0)
 for x in reversed(a):v=v*r+x
 return v
def specialize(A,r):
 z=[evalpoly(p,r) for p in A];d=math.lcm(*(x.denominator for x in z))
 return primitive([int(x*d) for x in z])

def main():
 data=json.loads((Path(__file__).resolve().parent/'release_bifurcation.json').read_text(encoding='utf8'))
 assert len(data['rows'])==4
 for row in data['rows']:
  L,H=row['L'],row['H'];A=[[F(x) for x in c] for c in row['coefficients']]
  d=math.lcm(*(v.denominator for p in A for v in p))
  A=[trim([int(v*d) for v in p]) for p in A]
  assert all(not p or p[0]==0 for p in A)
  A=[p[1:] for p in A];Q=[];carry=[]
  for p in A[:-1]:
   carry=add(carry,p);Q.append(carry)
  assert not add(carry,A[-1]);Q=trim(Q)
  assert Q==[[int(x) for x in p] for p in row['Q']]
  D=primitive(resultant(Q,[[i*x for x in p] for i,p in enumerate(Q) if i]))
  assert D==list(map(int,row['resultant']))
  E0=Q[0];E1=[]
  for p in Q:E1=add(E1,p)
  assert E0==list(map(int,row['endpoint0'])) and E1==list(map(int,row['endpoint1']))
  combined=primitive(mul(mul(D,E0),E1))
  rr=root_isolate(combined)
  intervals=[tuple(map(F,r['interval'])) for r in row['critical_intervals']]
  assert rr==intervals
  def count(t):return len(root_isolate(specialize(Q,t)))
  for t in row['cells']:assert count(F(t['rho_sample']))==t['interior_roots']
  for t in row['critical_intervals']:
   l,r=map(F,t['interval'])
   assert count(l)==t['left_roots'] and count(r)==t['right_roots']
  for t in row['old_checks']:assert count(F(t['rho']))==t['count']
  change=[r for r in row['critical_intervals'] if r['change']]
  assert len(change)==1 and change[0]['change']==-2
  l,r=map(F,change[0]['interval'])
  for p in (E0,E1,Q[-1]):
   assert all(y<l or x>r for x,y in root_isolate(p,F(1,10**12)))
  before=specialize(Q,l/2);roots=root_isolate(before);assert len(roots)==2
  assert sign_at(before,F(0))>0 and sign_at(before,F(1))>0
  assert sign_at(before,(roots[0][1]+roots[1][0])/2)<0
  after=specialize(Q,(r+1)/2);assert not root_isolate(after) and sign_at(after,F(1,2))>0
  print('PASS',L,H,str(l),str(r),flush=True)
if __name__=='__main__':main()
