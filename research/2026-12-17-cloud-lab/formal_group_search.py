"""Finite support computations in the formal six-generator square-zero group.
A nonzero/nonconstant block augmentation certifies nontriviality in every finite image.
An unsuccessful finite patch is not a distance bound.
"""
import argparse,collections,itertools,json,math,random,time
from pathlib import Path
root=Path(__file__).resolve().parent
P=json.loads((root/'gauge_presentation.json').read_text());G=P['gens'];W={int(k):v for k,v in P['words'].items()}
C=json.loads((root/'gauge_verified.json').read_text())['central_relations']
s=(1,0,3,0,3,2);l=(2,1,-1,1,0,0)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
q=next(x for x in itertools.product((0,1),repeat=6) if all(dot(x,c)%2==0 for c in C) and x not in {tuple((a*b+d*e)%2 for b,e in zip(s,l)) for a,d in itertools.product((0,1),repeat=2)})
I=(0,)*8
def mul(a,b):
 t=dot(s,a[:6]);return tuple(a[i]+b[i] for i in range(6))+(a[6]+b[6]+t*dot(l,b[:6]),(a[7]+b[7]+t*dot(q,b[:6]))%2)
def inv(a):
 v=tuple(-x for x in a[:6]);t=dot(s,a[:6]);return v+(-a[6]-t*dot(l,v),(-a[7]-t*dot(q,v))%2)
gens={g:tuple(int(i==j) for j in range(6))+(0,0) for i,g in enumerate(G)}
def ev(w):
 a=I
 for i in w:a=mul(a,gens[i] if i>0 else inv(gens[-i]))
 return a
A=[[ev(W[8*r+j+1]) for j in range(8)] for r in range(6)]
for w in P['rels']:assert ev(w)==I
rule=json.loads((root/'main.json').read_text())
for i in range(3):
 for j in range(3):
  for u,v in rule['M'][i][j]:
   assert mul(A[3+j][u],inv(A[i][u]))==mul(A[3+j][v],inv(A[i][v]))
steps=[[set(mul(inv(A[r][v]),A[r][u]) for r in range(6)) for v in range(8)] for u in range(8)]
def bits(x):
 while x:
  a=x&-x;yield a.bit_length()-1;x^=a
def patch(seed,r,cap):
 nodes={(seed,I)};front=set(nodes)
 for j in range(r):
  new=set()
  for u,g in front:
   for v in range(8):
    for h in steps[u][v]:
     a=(v,mul(h,g))
     if a not in nodes:new.add(a)
  if len(nodes)+len(new)>cap:return None
  nodes|=new;front=new
 return sorted(nodes)
def dependencies(U,side,order):
 index={};rows=[];aug=[];base=3 if side==0 else 0
 for i in order:
  u,g=U[i];x=0
  for r in range(base,base+3):
   key=(r,mul(A[r][u],g))
   if key not in index:index[key]=len(index)
   x^=1<<index[key]
  rows.append((x,1<<i,1<<u))
 piv={};out=[];augs=set();first=None
 for x,v,a in rows:
  while x:
   j=x.bit_length()-1
   if j not in piv:piv[j]=(x,v,a);break
   y,w,b=piv[j];x^=y;v^=w;a^=b
  if not x:
   out.append(v);augs.add(a)
   if a not in (0,255) and first is None:
    first=dict(aug=a,witness=[U[i] for i in bits(v)],weight=v.bit_count())
 return dict(rank=len(piv),checks=len(index),dependencies=len(out),aug_values=sorted(augs),**(first or dict(aug=None))),out
def verify(W,side):
 sy=set();aug=0
 for u,g in W:
  aug^=1<<u
  for r in range(3 if side==0 else 0,6 if side==0 else 3):
   sy.symmetric_difference_update([(r,mul(A[r][u],tuple(g)))])
 assert not sy
 return aug
def run(radius,seed,cap,out):
 start=time.monotonic();U=patch(seed,radius,cap)
 if U is None:return dict(radius=radius,seed=seed,status='patch_cap')
 n=len(U);print('FORMAL_PATCH',radius,seed,n,flush=True)
 order=list(range(n));R=[];deps=[]
 for side in (0,1):
  z,D=dependencies(U,side,order);deps.append(D)
  if z.get('witness'):assert verify(z['witness'],side)==z['aug'] and z['aug'] not in (0,255)
  R.append(z)
  print('FORMAL_SECTOR',side,json.dumps({k:v for k,v in z.items() if k!='witness'}),flush=True)
 # Check for an anticommuting X/Z pair in the formal group.
 pair=None
 for x in deps[0]:
  for z in deps[1]:
   if (x&z).bit_count()&1:
    X=[U[i] for i in bits(x)];Z=[U[i] for i in bits(z)];verify(X,0);verify(Z,1)
    pair=dict(X=X,Z=Z,weights=[len(X),len(Z)]);break
  if pair:break
 return dict(radius=radius,seed=seed,status='complete',qubits=n,sectors=R,formal_pair=pair,seconds=round(time.monotonic()-start,3))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--radii',default='1,2,3');ap.add_argument('--seeds',default='0');ap.add_argument('--cap',type=int,default=20000);ap.add_argument('--out',required=True);a=ap.parse_args();out=Path(a.out);out.mkdir(exist_ok=True,parents=True);res=[]
 print('FORMAL_GROUP_CONTROL',q,flush=True)
 for r in map(int,a.radii.split(',')):
  for seed in map(int,a.seeds.split(',')):
   z=run(r,seed,a.cap,out);res.append(z);(out/'results.json').write_text(json.dumps(res,indent=2));print('FORMAL_RESULT',json.dumps({k:v for k,v in z.items() if k not in ('sectors','formal_pair')}),flush=True)
   if z.get('formal_pair') or any(s.get('witness') for s in z.get('sectors',[])):print('FORMAL_HIT',json.dumps(z),flush=True)
 print('FORMAL_FINAL',len(res),flush=True)
if __name__=='__main__':main()
