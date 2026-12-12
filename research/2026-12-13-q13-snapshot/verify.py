"""Exact necessary-column test for the 24 saved Gram candidates.
Requires NumPy; modular filters are necessary conditions and surviving
columns are checked with unbounded integer arithmetic.
This checks the 24 matrices only, not completeness of enumeration.
"""
from pathlib import Path
from fractions import Fraction as F
import itertools, json, math
import numpy as np
def invdet(G):
 n=len(G);a=[[F(x) for x in r]+[F(i==j) for j in range(n)] for i,r in enumerate(G)];d=F(1)
 for i in range(n):
  j=next(j for j in range(i,n) if a[j][i])
  if i!=j:a[i],a[j]=a[j],a[i];d=-d
  p=a[i][i];d*=p;a[i]=[x/p for x in a[i]]
  for j in range(n):
   if j!=i:
    p=a[j][i];a[j]=[x-p*y for x,y in zip(a[j],a[i])]
 assert d.denominator==1
 I=[r[n:] for r in a];D=math.lcm(*(v.denominator for r in I for v in r));K=[[int(v*D) for v in r] for r in I]
 assert all(sum(G[i][k]*K[k][j] for k in range(n))==D*int(i==j) for i in range(n) for j in range(n))
 return int(d),D,K
def count(G,bank):
 det,D,K=invdet(G);cols=[]
 for p in (999983,999979):assert p<10**6
 residues=[(p,np.array([[v%p for v in r] for r in K],dtype=np.int64),D%p) for p in (999983,999979)]
 for i in range(0,len(bank),65536):
  x=bank[i:i+65536].astype(np.int64);ok=np.ones(len(x),bool)
  for p,k,t in residues:
   # Each quadratic form is < 10^10: safe in int64.
   ok &= np.sum((x@k)*x,axis=1)%p==t
  for v in x[ok]:
   z=list(map(int,v))
   if sum(z[i]*K[i][j]*z[j] for i in range(10) for j in range(10))==D:cols.append(z)
 return det,cols
def main():
 data=json.loads((Path(__file__).resolve().parent/'candidates.json').read_text())
 bank=np.fromiter((x for p in itertools.permutations(range(1,11)) for x in p),dtype=np.uint8,count=36288000).reshape(-1,10)
 assert len(bank)==math.factorial(10)
 # Known nonsingular Latin witness; all ten of its columns must pass.
 L=[[5,6,4,3,8,9,1,2,7,10],[8,4,9,1,7,3,6,5,10,2],[9,2,5,10,3,8,7,1,6,4],[10,9,3,6,2,1,4,7,5,8],[1,10,2,7,6,5,8,4,9,3],[3,5,8,2,1,7,10,6,4,9],[6,8,7,5,4,10,2,9,3,1],[2,1,6,9,5,4,3,10,8,7],[7,3,1,4,10,6,9,8,2,5],[4,7,10,8,9,2,5,3,1,6]]
 assert all(sorted(r)==list(range(1,11)) for r in L) and all(sorted(r)==list(range(1,11)) for r in zip(*L))
 G=[[sum(a*b for a,b in zip(r,s)) for s in L] for r in L]
 d,cols=count(G,np.array(list(zip(*L)),dtype=np.uint8));assert d==36990043200**2 and len(cols)==10
 assert len(data)==24
 for r in data:
  G=[[v+293 for v in row] for row in r['matrix']]
  d,cols=count(G,bank);assert d==r['determinant']**2 and len(cols)==r['columns']<10
  print(r['matrix_sha256'][:12],r['determinant'],len(cols),flush=True)
 print('ALL 24 EXCLUDED; fixed-matrix verification only.',flush=True)
if __name__=='__main__':main()
