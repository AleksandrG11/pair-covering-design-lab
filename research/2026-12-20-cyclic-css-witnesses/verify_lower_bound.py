"""Exact sparse-check branching for minimum nontrivial CSS support; bounded work."""
import pathlib,sys,time,json,itertools,concurrent.futures as cf,hashlib
P=pathlib.Path(__file__).resolve().parent
from verify import CASES,basis
def emit(p,z):
 p.parent.mkdir(exist_ok=True,parents=True);t=p.with_suffix('.tmp');t.write_text(json.dumps(z,indent=2));t.replace(p)
def run(cid,sector):
 q,k,A,B,_,_=CASES[cid];n=q*2
 def sh(S,t):return sum(1<<((i+t)%q) for i in S)
 if sector=='Z':L,R,bl,br=B,A,A,B
 else:
  rev=lambda T:[(-i)%q for i in T];L,R,bl,br=rev(A),rev(B),rev(B),rev(A)
 col=[sh(L,t) for t in range(q)]+[sh(R,t) for t in range(q)]
 rows=[sh(bl,t)|(sh(br,t)<<q) for t in range(q)]
 def syn(w):
  v=0
  while w:
   b=w&-w;v^=col[b.bit_length()-1];w^=b
  return v
 assert all(syn(r)==0 for r in rows) and all(c.bit_count()==3 for c in col)
 pivots=sorted(basis(rows).items(),reverse=True);assert n-len(basis(col))-len(pivots)==k
 def residual(w):
  for i,b in pivots:
   if w>>i&1:w^=b
  return w
 checks=[0]*q
 for i,c in enumerate(col):
  while c:
   b=c&-c;checks[b.bit_length()-1]|=1<<i;c^=b
 assert all(x.bit_count()==6 for x in checks)
 start=time.monotonic();reports=[];max_nodes=0;deadline=start+45*60
 for bound in (6,8,10,12,14,16):
  nodes=0;witness=0;stage=time.monotonic()
  def dfs(v,s,ban,rem):
   nonlocal nodes
   nodes+=1
   if nodes%8192==0:
    if time.monotonic()>deadline or (P/'STOP').exists():raise TimeoutError()
    if nodes%131072==0:emit(P/'qec_sparse_progress'/f'{cid}_{sector}.json',dict(case=cid,sector=sector,bound=bound,nodes=nodes,elapsed=time.monotonic()-stage,completed=reports))
   if s==0:return v if residual(v) else 0
   if rem==0 or s.bit_count()>3*rem:return 0
   # Every completion must select an additional variable adjacent to each odd check.
   todo=s;best=0;size=10;unavailable=v|ban
   while todo:
    b=todo&-todo;todo^=b;a=checks[b.bit_length()-1]&~unavailable;c=a.bit_count()
    if c==0:return 0
    if c<size:best=a;size=c
    if size==1:break
   # Branch by the first chosen member of this check. Earlier alternatives
   # are forbidden only in later branches; all possible completion sets covered.
   excluded=ban
   while best:
    b=best&-best;best^=b;i=b.bit_length()-1
    z=dfs(v|b,s^col[i],excluded,rem-1)
    if z:return z
    excluded|=b
   return 0
  try:
   # Any minimum-weight nontrivial logical has no proper nonempty zero-syndrome subset:
   # either that subset or its complement would itself be a shorter nontrivial logical.
   # Thus stopping on intermediate boundaries cannot miss a minimum-weight logical.
   for anchor in (0,q):
    witness=dfs(1<<anchor,col[anchor],0,bound-1)
    if witness:break
  except TimeoutError:
   reports.append(dict(bound=bound,status='budget_or_stop',nodes=nodes,elapsed=time.monotonic()-stage));break
  if witness:
   assert syn(witness)==0 and residual(witness) and witness.bit_count()<=bound
   reports.append(dict(bound=bound,status='logical_witness',weight=witness.bit_count(),support=[i for i in range(n) if witness>>i&1],nodes=nodes,elapsed=time.monotonic()-stage));break
  # All columns have odd weight, so any zero-syndrome support is even.
  reports.append(dict(bound=bound,status='excluded',lower_bound=bound+2,nodes=nodes,elapsed=time.monotonic()-stage))
  emit(P/'qec_sparse_progress'/f'{cid}_{sector}.json',dict(case=cid,sector=sector,completed=reports))
 result=dict(case=cid,sector=sector,n=n,k=k,stages=reports,scope='bounded exact enumeration; exclusions require independent mathematical review; no priority claim')
 emit(P/'qec_sparse_receipts'/f'{cid}_{sector}.json',result)
 return result
def main():
 jobs=list(itertools.product(range(4),('X','Z')));emit(P/'qec_sparse_state.json',dict(state='running',total=8,done=0));results=[]
 with cf.ProcessPoolExecutor(max_workers=4) as pool:
  tasks={pool.submit(run,*j):j for j in jobs}
  for t in cf.as_completed(tasks):
   j=tasks[t]
   try:z=t.result()
   except Exception as e:z=dict(case=j[0],sector=j[1],error=repr(e))
   results.append(z);emit(P/'qec_sparse_state.json',dict(state='running',total=8,done=len(results),results=results))
 emit(P/'qec_sparse_state.json',dict(state='finished',total=8,done=len(results),results=results))
 files=sorted((P/'qec_sparse_receipts').glob('*.json'))
if __name__=='__main__':main()
