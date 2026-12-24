"""Portable proof replay: run python verify.py --quick or python verify.py --workers 4."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMBA_NUM_THREADS'):os.environ[k]='1'
import json,hashlib,math,argparse,time
from pathlib import Path
from collections import Counter,defaultdict
from concurrent.futures import ThreadPoolExecutor
import core as c
import structural as s
D=Path(__file__).resolve().parent
def read(n):return json.loads((D/n).read_text(encoding='utf8'))
def verify(quick,workers):
 st=time.monotonic()
 for n,h in read('SHA256.json').items():assert hashlib.sha256((D/n).read_bytes()).hexdigest()==h,n
 z=read('rest.json');z['ledger']=read('ledger_1.json')+read('ledger_2.json');rows=z['ledger'];assert len(rows)==len({tuple(r['cycles']) for r in rows})==65121
 assert {tuple(r['cycles']) for r in rows}=={tuple(reversed(b)) for b in c.parts(55)}
 rem,spectral=c.spectral_replay(rows);assert len(rem)==1860
 print('Exact determinant and local form replay:',sum(spectral['counts'].values()),flush=True)
 C=Counter();rest=[];J=[]
 for r in rem:
  B=r['cycles'];d=r['disposition']
  if d=='excluded_prior_simple_screen':
   q=c.simple(B);assert q is not None,B;C[q]+=1
  elif d in ('excluded_leverage','excluded_targeted_leverage'):rest.append(r)
  elif d=='excluded_joint_integer_certificate':J.append(B)
  else:assert d=='unresolved' and B in [[5]*11,[5,25,25]]
 assert sum(C.values())==577 and len(rest)==1273 and len(J)==8
 print('Simple-cycle replay:',sum(C.values()),flush=True)
 a=s.bad_anchor();T,n,N=s.tournaments();rank=[s.tournament_ranks(M) for M in T];b=s.quotient_long()
 assert len(rank)==5 and b['telescoping_contradiction']
 print('Both structural residuals replayed.',flush=True)
 js={tuple(sorted(x['cycles'])):x for x in z['joint_certificates']};assert set(js)=={tuple(x) for x in J}
 for B in J:c.farkas(B,js[tuple(B)])
 print('Eight integer certificates replayed.',flush=True)
 if quick:
  print('QUICK_REPLAY_PASSED; 1273 leverage profiles not checked in quick mode.',flush=True);return
 control=c.controls();assert control['status']=='passed'
 L={tuple(r['cycles']):r['failed_length'] for r in z['failed_lengths']};assert set(L)=={tuple(r['cycles']) for r in rest}
 lengths=set(b for r in rest for b in r['cycles'] if b<=32)
 jobs=[(a,s0) for a in sorted(lengths) for s0 in range(min(c.K,a)+1)]
 bank={}
 with ThreadPoolExecutor(max_workers=workers) as pool:
  for r in pool.map(c.make_bank,jobs):
   a,s0,d=r['a'],r['s'],r['den'];e,T0=bank.setdefault(a,(d,{}));assert d==e
   assert r['count']==(1 if s0==0 else math.comb(a-1,s0-1));T0[s0]=set(r['values'])
 print('Exact local banks complete.',flush=True)
 long=[];targets=defaultdict(set);verified=0
 for r in rest:
  B=r['cycles'];a=L[tuple(B)];required=c.required(B,a,bank)
  if a<=32:
   allowed=[s0 for s0,U in required.items() if bank[a][1][s0].intersection(U)]
   assert not c.moment(a,allowed),B;verified+=1
  else:
   long.append((B,a,required))
   for s0,U in required.items():targets[a,s0].update(U)
 J=[]
 for (a,s0),U in sorted(targets.items()):
  if not U:continue
  prefs=[[]] if s0==0 else [[0]]
  while s0 and max(math.comb(a-q[-1]-1,s0-len(q)) for q in prefs)>500000:
   prefs=[q+[x] for q in prefs for x in range(q[-1]+1,a-s0+len(q)+1)]
  T0=sorted(U)
  J.extend((a,s0,p,T0) for p in prefs)
 H=defaultdict(set);counts=Counter()
 def task(x):return c.targeted(x[:3],x[3])
 with ThreadPoolExecutor(max_workers=workers) as pool:
  for i,(x,r) in enumerate(zip(J,pool.map(task,J)),1):
   a,s0,p,U=x;counts[a,s0]+=r['count'];H[a,s0].update(r['hits'])
   if i%1000==0:print('Long-cycle batches',i,'/',len(J),flush=True)
 for (a,s0),U in targets.items():
  if U:assert counts[a,s0]==(1 if s0==0 else math.comb(a-1,s0-1))
 for B,a,r in long:
  allowed=[s0 for s0,U in r.items() if H[a,s0].intersection(U)]
  assert not c.moment(a,allowed),B;verified+=1
 assert verified==1273
 total=sum(spectral['counts'].values())+sum(C.values())+8+2+verified
 assert total==65121
 print('FULL_REPLAY_PASSED',total,'profiles;',sum(counts.values()),'long subsets; seconds',time.monotonic()-st,flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--quick',action='store_true');p.add_argument('--workers',type=int,default=4)
 a=p.parse_args();assert 1<=a.workers<=64;verify(a.quick,a.workers)
