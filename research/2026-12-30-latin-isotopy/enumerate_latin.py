import json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import tempfile,subprocess,os
if not __debug__:raise ValueError('Assertions required')
N=range(10)
L=json.loads(Path('witness.json').read_text())
G=[[sum(x*y for x,y in zip(a,b)) for a in L] for b in L]
A=[[F(v) for v in r]+[F(i==j) for j in N] for i,r in enumerate(G)]
for k in N:
 p=A[k][k];A[k]=[v/p for v in A[k]]
 for i in N:
  if i!=k:A[i]=[u-A[i][k]*v for u,v in zip(A[i],A[k])]
D=36990043200**2
B=[[x*D for x in r[10:]] for r in A]
assert all(v.denominator==1 for r in B for v in r)
B=[[int(v) for v in r] for r in B]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
assert all(dot(G[i],B[j])==D*(i==j) for i in N for j in N)
assert max(D,100*sum(map(abs,sum(B,[]))))<2**126
with tempfile.TemporaryDirectory() as temp:
 exe=str(Path(temp)/'scan')
 subprocess.run([os.getenv('CXX','c++'),'-O3','-std=c++17','scan.cpp','-o',exe],check=True)
 rows=subprocess.check_output([exe],input=' '.join(map(str,[D]+sum(B,[]))),text=True)
c=[list(map(int,r.split())) for r in rows.splitlines()]
assert len(c)==len(set(map(tuple,c)))==1712
assert all(sorted(x)==list(range(1,11)) for x in c)
nbr=[0]*len(c);groups=[0]*10
for i,x in enumerate(c):
 groups[x[0]-1]|=1<<i
 y=[dot(x,r) for r in B];assert dot(x,y)==D
 for j in range(i):
  z=c[j]
  if not any(a==b for a,b in zip(x,z)) and dot(y,z)==0:
   nbr[i]|=1<<j;nbr[j]|=1<<i
sol=[];visits=Counter()
def search(prefix,available):
 k=len(prefix);visits[k]+=1
 if k==10:
  T=list(map(list,zip(*(c[i] for i in prefix))))
  assert all(sorted(r)==list(range(1,11)) for r in T)
  assert [[dot(r,s) for s in T] for r in T]==G
  sol.append(T);return
 mask=available&groups[k]
 while mask:
  bit=mask&-mask;mask-=bit;i=bit.bit_length()-1
  search(prefix+[i],available&nbr[i])
search([], (1<<len(c))-1)
assert list(map(list,zip(*sorted(zip(*L))))) in sol
print('edges',sum(bin(x).count('1') for x in nbr)//2,'visits',sorted(visits.items()),'solutions',len(sol),'used',len({x for t in sol for x in zip(*t)}))
assert len(sol)==24 and sol==json.loads(Path('solutions.json').read_text())
