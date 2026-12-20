"""Positive logical-support controls; independent full subset enumeration versus sparse branching."""
import pathlib,sys,itertools,random,json
P=pathlib.Path(__file__).resolve().parent
from verify import basis
rng=random.Random(20261220);results=[]
for q in (6,9,12):
 for trial in range(10):
  A=sorted(rng.choice(list(range(r,q,3))) for r in range(3));B=sorted(rng.choice(list(range(r,q,3))) for r in range(3))
  for sector in ('X','Z'):
   def sh(S,t):return sum(1<<((i+t)%q) for i in S)
   rev=lambda S:[(-i)%q for i in S]
   L,R,bl,br=(B,A,A,B) if sector=='Z' else (rev(A),rev(B),rev(B),rev(A))
   col=[sh(L,t) for t in range(q)]+[sh(R,t) for t in range(q)]
   rows=[sh(bl,t)|(sh(br,t)<<q) for t in range(q)]
   piv=sorted(basis(rows).items(),reverse=True);k=2*q-len(basis(col))-len(piv);assert k>0
   def res(v):
    for i,b in piv:
     if v>>i&1:v^=b
    return v
   checks=[sum(1<<j for j,c in enumerate(col) if c>>i&1) for i in range(q)]
   brute=None
   for weight in (2,4,6,8):
    for ids in itertools.combinations(range(2*q),weight):
     s=0;v=0
     for i in ids:s^=col[i];v|=1<<i
     if s==0 and res(v):brute=weight;break
    if brute:break
   def branch(v,s,ban,rem):
    if s==0:return v.bit_count() if res(v) else None
    if rem==0 or s.bit_count()>3*rem:return None
    b=min((checks[i]&~(v|ban) for i in range(q) if s>>i&1),key=int.bit_count)
    while b:
     z=b&-b;b^=z;r=branch(v|z,s^col[z.bit_length()-1],ban,rem-1)
     if r:return r
     ban|=z
   found=None
   for lim in (2,4,6,8):
    found=branch(1,col[0],0,lim-1) or branch(1<<q,col[q],0,lim-1)
    if found:break
   assert found==brute,(q,sector,A,B,found,brute)
   results.append(dict(q=q,k=k,A=A,B=B,sector=sector,brute=brute,branch=found))
(P/'positive_controls.json').write_text(json.dumps(results,indent=2))
print('sector controls',len(results),'positive witnesses',sum(r['brute'] is not None for r in results))
