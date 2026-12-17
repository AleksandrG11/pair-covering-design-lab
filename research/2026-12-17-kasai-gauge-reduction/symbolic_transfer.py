"""Exact symbolic support-transfer test across the public affine family."""
from pathlib import Path
import collections,json,math,itertools,time
from verify import construct,shifts,basis,remainder
def comp(f,g,P):return f[0]*g[0]%P,(f[0]*g[1]+f[1])%P
def inv(f,P):
 a=pow(f[0],-1,P);return a,-a*f[1]%P
def ev(w,G,P):
 f=(1,0)
 for i in w:f=comp(G[i-1] if i>0 else inv(G[-i-1],P),f,P)
 return f
def val(f,u,P):return (f[0]*u+f[1])%P
def compile_support(P,side,w,G):
 # Each occupied opposing check is even. Pair its occupied variables.
 inc=collections.defaultdict(list);start=24 if side=='X' else 0
 for i,q in enumerate(w):
  u,l=divmod(q,8)
  for row in range(3):
   e=start+row*8+l
   inc[row,val(G[e],u,P)].append((i,e+1))
 adj=[[] for _ in w]
 for vs in inc.values():
  assert len(vs)%2==0
  for (i,e),(j,f) in zip(vs[::2],vs[1::2]):
   adj[i].append((j,[e,-f]));adj[j].append((i,[f,-e]))
 seen=set();res=[]
 for root in range(len(w)):
  if root in seen:continue
  paths={root:[]};todo=[root];seen.add(root)
  for i in todo:
   for j,g in adj[i]:
    if j not in paths:paths[j]=paths[i]+g;seen.add(j);todo.append(j)
  u0=w[root]//8
  assert all(val(ev(paths[i],G,P),u0,P)==w[i]//8 for i in todo)
  eq=[(paths[i]+g,paths[j]) for i in todo for j,g in adj[i]]
  res.append(dict(coords=[(w[i]%8,paths[i]) for i in todo],constraints=eq,seed_root=u0))
 return res
def merge(x,m,y,n):
 g=math.gcd(m,n)
 if (y-x)%g:return None
 q=n//g;v=0 if q==1 else ((y-x)//g*pow(m//g,-1,q))%q
 M=m*q;return (x+m*v)%M,M
def roots(C,G,P):
 x,m=0,1
 for p,q in C['constraints']:
  a,b=ev(p,G,P);c,d=ev(q,G,P);A=(a-c)%P;B=(d-b)%P;g=math.gcd(A,P)
  if B%g:return None
  h=P//g;y=0 if h==1 else (B//g*pow(A//g,-1,h))%h
  z=merge(x,m,y,h)
  if z is None:return None
  x,m=z
 return x,m
def support(C,G,P,u):
 W=set()
 for l,w in C['coords']:W.symmetric_difference_update([8*val(ev(w,G,P),u,P)+l])
 return sorted(W)
def main():
 rule=json.loads(Path('main.json').read_text());seeds=json.loads(Path('published_witnesses.json').read_text());cert=[]
 for P0,z in seeds.items():
  P0=int(P0);G=list(zip(z['a'],z['b']))
  for side,w in z['witnesses'].items():
   for C in compile_support(P0,side,w['support'],G):
    rt=roots(C,G,P0);assert rt is not None and (C['seed_root']-rt[0])%rt[1]==0
    cert.append(dict(seed=P0,side=side,**C))
 print('SYMBOLIC_COMPONENTS',len(cert),[len(c['coords']) for c in cert],flush=True)
 out=[]
 for t in range(13):
  P=192*2**t;D=96*2**(t//2);a=[(1+D*s)%P for s in rule['S']]
  b=shifts(P,a,rule['M'],rule['theta'],3,8);G=list(zip(a,b))
  hits=[];H=None
  for C in cert:
   rt=roots(C,G,P)
   if rt is None:continue
   x,m=rt;side=C['side'];start=24 if side=='X' else 0
   if P<=3072 and H is None:
    z=construct(rule,P);H=[basis(sum(1<<q for q in row) for row in z[k]) for k in ('hx','hz')]
   for u in list(range(x,P,m))[:8]:
    w=support(C,G,P,u)
    sy=set()
    for q in w:
     g,l=divmod(q,8)
     for j in range(3):
      sy.symmetric_difference_update([(j,val(G[start+j*8+l],g,P))])
    assert not sy
    aug=0
    for q in w:aug^=1<<(q%8)
    verified=bool(aug not in (0,255))
    if H is not None:verified=bool(remainder(sum(1<<q for q in w),H[0 if side=='X' else 1]))
    hits.append(dict(seed=C['seed'],side=side,root=u,weight=len(w),root_period=m,nontrivial_verified=verified,witness=w))
  out.append(dict(t=t,P=P,matches=len(hits),verified=sum(x['nontrivial_verified'] for x in hits),hits=hits))
  Path('symbolic_transfer_results.json').write_text(json.dumps(out,indent=2))
  print('SYMBOLIC_TRANSFER',t,P,'matches',len(hits),'nontrivial',sum(x['nontrivial_verified'] for x in hits),'upper',min((x['weight'] for x in hits if x['nontrivial_verified']),default=None),flush=True)
 print('SYMBOLIC_TRANSFER_FINAL',len(out),flush=True)
if __name__=='__main__':main()
