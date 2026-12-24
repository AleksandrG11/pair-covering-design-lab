"""Exact reproducibility companion for C(41,7,2) candidate certificate.
Uses only standard library. No priority claim. Run python verify.py.
--full recomputes all cycle banks and screens profiles; expensive.
"""
import itertools, math, json, sys, time, sqlite3, zlib, hashlib
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter,defaultdict
import simple_verifier as simple
K=7;V=41
def parts(n,lo=2):
 if n<lo:return
 yield (n,)
 for a in range(lo,n//2+1):
  for b in parts(n-a,a):yield (a,)+b
@lru_cache(None)
def inverse_row(a,k=K):
 # Independent exact recurrence x[j+1]=-(k-1)x[j]-x[j-1].
 A=[1,0];B=[0,1]
 for j in range(1,a):
  A.append(-(k-1)*A[j]-A[j-1]);B.append(-(k-1)*B[j]-B[j-1])
 u,v=A[a]-1,B[a];w,z=k-1+A[a-1],1+B[a-1];det=u*z-v*w
 x,y=F(-v,det),F(u,det);q=[A[j]*x+B[j]*y for j in range(a)]
 d=math.lcm(*(x.denominator for x in q));r=tuple(int(x*d) for x in q)
 assert all((k-1)*r[j]+r[(j-1)%a]+r[(j+1)%a]==(d if j==0 else 0) for j in range(a))
 return d,r
@lru_cache(None)
def determinant(a):
 # Independent exact tridiagonal-cycle determinant (Bareiss).
 M=[[0]*a for _ in range(a)]
 for i in range(a):M[i][i]=K-1;M[i][(i-1)%a]+=1;M[i][(i+1)%a]+=1
 return simple.bareiss(M)
def gram_square(B):
 d=math.prod(determinant(a) for a in B);assert d*K*K%(K+1)==0
 d=d*K*K//(K+1);return math.isqrt(d)**2==d
def bank_job(j):
 a,s=j
 d,r=inverse_row(a);z=set();n=0
 if s==0:z.add(0);n=1
 else:
  for S in itertools.combinations(range(1,a),s-1):
   # Include anchor 0. Unordered positive difference symmetry is exact.
   q=s*r[0]+2*(sum(r[x] for x in S)+sum(r[x-y] for i,x in enumerate(S) for y in S[:i]))
   assert q>=0
   if q*(K+1)<=d*(K+2):z.add(q)
   n+=1
 assert n==(1 if s==0 else math.comb(a-1,s-1))
 return dict(a=a,s=s,den=d,values=sorted(z),count=n)
def merge(A,B,k,goal):
 out=defaultdict(set)
 for s,X in A.items():
  for t,Y in B.items():
   if s+t<=k:
    out[s+t].update(x+y for x in X for y in Y if x+y<=goal)
 return dict(out)
def leverage_check(B,bank):
 # Distinct cycle types, remove one component at a time. Exact sets; no
 # state truncation on this known resolved k=7 family.
 d=math.lcm(K+1,*(bank[a][0] for a in B));goal=d*(K+2)//(K+1)
 Z={a:{s:{v*(d//bank[a][0]) for v in q} for s,q in bank[a][1].items()} for a in set(B)}
 for a in sorted(set(B)):
  rest=list(B);rest.remove(a);rest.sort()
  X={0:{0}}
  for b in rest:X=merge(X,Z[b],K,goal)
  allowed=[s for s,Y in Z[a].items() if any(goal-y in X.get(K-s,()) for y in Y)]
  if not allowed:return 'excluded_no_column'
  # Independent moment check: transform to pair counts choose(s,2).
  count=a*K;pairs=a*(a+1)//2
  # Sum_s^2=a*(a+K+1); therefore sum choose(s,2)=a*(a+1)/2.
  # Sparse bitset of attainable pair totals for each selected count.
  states={0:1};mask=(1<<(pairs+1))-1
  for _ in range(V):
   nxt=defaultdict(int)
   for s,bits in states.items():
    for t in allowed:
     if s+t<=count:nxt[s+t]|=(bits<<(t*(t-1)//2))&mask
   states=dict(nxt)
  if not (states.get(count,0)>>pairs)&1:return 'excluded_component_moments'
 return 'not_excluded'
def local_patterns(a):
 d,r=inverse_row(a);out=set()
 for s in range(min(a,K)+1):
  # No rotational anchoring in this independent Farkas verifier. All
  # surviving lengths <=12, so literal complete subset enumeration is cheap.
  for Q in itertools.combinations(range(a),s):
   h=[0]*(a//2);q=s*r[0]
   for i,x in enumerate(Q):
    for y in Q[:i]:
     diff=x-y;h[min(diff,a-diff)-1]+=1;q+=2*r[diff]
   out.add((s,q,tuple(h)))
 return d,out
def farkas_min(B,record):
 Y=dict(zip(record['names'],map(int,record['multipliers'])));C=Counter(B);A=sorted(C)
 d=math.lcm(K+1,*(inverse_row(a)[0] for a in A));goal=d*(K+2)//(K+1);target={'columns':V}
 bank={}
 for a in A:
  m=C[a];D,T=local_patterns(a);same=Y.get('same_length_cross_%d'%a,0)
  local={}
  for s,q,h in T:
   cost=sum((Y['within_%d_%d'%(a,i+1)]-same)*z for i,z in enumerate(h))
   key=(s,q*(d//D));local[key]=min(local.get(key,cost),cost)
  states={(0,0):0}
  for _ in range(m):
   new={}
   for (s,q),c in states.items():
    for (t,w),e in local.items():
     if s+t>K or q+w>goal:continue
     k=(s+t,q+w);val=c+e;new[k]=min(new.get(k,val),val)
   states=new
  bank[a]={(s,q):c+Y['selected_%d'%a]*s+same*s*(s-1)//2 for (s,q),c in states.items()}
  target['selected_%d'%a]=a*m*K
  for i in range(1,a//2+1):target['within_%d_%d'%(a,i)]=m*(a//2 if 2*i==a else a)*(3 if a==2 else 2 if i==1 else 1)
  if m>1:target['same_length_cross_%d'%a]=m*(m-1)//2*a*a
 for a,b in itertools.combinations(A,2):target['different_lengths_%d_%d'%(a,b)]=a*C[a]*b*C[b]
 assert set(target)==set(Y) and [target[x] for x in record['names']]==record['target']
 # Min cost over exact total leverage and k selected vertices. Cross-group
 # products depend on selected counts, so keep those as state coordinates.
 states={(0,0,()):Y['columns']}
 for i,a in enumerate(A):
  new={}
  for (s,q,weights),c in states.items():
   for (t,w),e in bank[a].items():
    if s+t>K or q+w>goal:continue
    cross=sum(Y['different_lengths_%d_%d'%(b,a)]*u*t for b,u in zip(A[:i],weights))
    key=(s+t,q+w,weights+(t,));val=c+e+cross;new[key]=min(new.get(key,val),val)
  states=new
 values=[c for (s,q,_),c in states.items() if s==K and q==goal];assert values
 minimum=min(values);dot=sum(Y[k]*v for k,v in target.items());assert minimum>=0 and dot<0,(B,minimum,dot)
 return dict(cycles=B,minimum_over_all_actual_columns=minimum,negative_target=dot)

def main():
 p=Path(__file__).parent
 rows=json.loads((p/'farkas_certificates.json').read_text())
 assert len(rows)==35 and len({tuple(sorted(r['cycles'])) for r in rows})==35
 checks=[farkas_min(tuple(sorted(r['cycles'])),r) for r in rows]
 assert all(sum(r['cycles'])==41 and 2 in r['cycles'] and gram_square(r['cycles']) for r in rows)
 out=dict(scope='all 35 supplied residual Farkas certificates; does not alone establish completeness',checks=checks,passed=len(checks))
 if '--full' in sys.argv:
  sr=simple.evaluate(K)
  P=list(parts(V)); assert len(P)==7245
  assert sr['partitions']==2075 and sr['counts'].get('unresolved',0)==0
  todo=[B for B in P if 2 in B and gram_square(B)];assert len(todo)==2583
  lengths=sorted({a for B in todo for a in B})
  jobs=[(a,s) for a in lengths for s in range(min(a,K)+1)]
  db=sqlite3.connect(p/'recomputed_bank.sqlite')
  db.execute('create table if not exists results(a integer,s integer,payload blob,primary key(a,s))')
  cache={(a,s):json.loads(zlib.decompress(z)) for a,s,z in db.execute('select a,s,payload from results')}
  for i,j in enumerate(jobs):
   if j not in cache:
    r=bank_job(j); cache[j]=r
    with db:db.execute('insert into results values(?,?,?)',j+(zlib.compress(json.dumps(r).encode()),))
   print(f'bank {i+1}/{len(jobs)}',flush=True)
  db.close()
  bank={}
  for (a,s),r in cache.items():
   if (a,s) not in jobs:continue
   d,T=bank.setdefault(a,(r['den'],{}));assert d==r['den'];T[s]=set(r['values'])
  counts=Counter(); remaining=[]
  for i,B in enumerate(todo):
   status=leverage_check(B,bank);counts[status]+=1
   if status=='not_excluded':remaining.append(B)
   if i%100==0:print(f'profiles {i+1}/{len(todo)}',flush=True)
  assert set(remaining)=={tuple(sorted(r['cycles'])) for r in rows}
  assert counts=={'excluded_no_column':787,'excluded_component_moments':1761,'not_excluded':35}
  out.update(scope='full computational replay; mathematical lemmas and priority require independent review',simple=sr['counts'],profiles=dict(counts),all_partitions=len(P))
 (p/('full_receipt.json' if '--full' in sys.argv else 'residual_receipt.json')).write_text(json.dumps(out,indent=2))
 print(json.dumps({k:v for k,v in out.items() if k!='checks'}),flush=True)
if __name__=='__main__':main()
