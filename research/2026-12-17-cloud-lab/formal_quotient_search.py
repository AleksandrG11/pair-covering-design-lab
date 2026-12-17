"""Exact local quotient dimension in the formal group; no distance inference from incomplete patches."""
import argparse,json,time
from pathlib import Path
from formal_group_search import A,I,mul,inv,patch,dependencies,bits,verify
def add(B,v):
 while v:
  j=v.bit_length()-1
  if j not in B:B[j]=v;return True
  v^=B[j]
 return False
def red(B,v):
 while v and (j:=v.bit_length()-1) in B:v^=B[j]
 return v
def stabilizers(U,side):
 index={x:i for i,x in enumerate(U)};checks=set();start=0 if side==0 else 3
 for u,g in U:
  for r in range(start,start+3):checks.add((r,mul(A[r][u],g)))
 B={};count=0
 for r,h in sorted(checks):
  row=[index.get((u,mul(inv(A[r][u]),h))) for u in range(8)]
  if None in row:continue
  v=sum(1<<j for j in row);assert v.bit_count()==8;add(B,v);count+=1
 return B,count
def case(r,seed,cap):
 t=time.monotonic();U=patch(seed,r,cap)
 if U is None:return dict(radius=r,seed=seed,status='patch_cap')
 print('QUOTIENT_PATCH',r,seed,len(U),flush=True);out=[];Qs=[]
 for side in (0,1):
  B,count=stabilizers(U,side);stabrank=len(B)
  z,D=dependencies(U,side,range(len(U)));rank=z['rank']
  Q=[]
  for v in D:
   x=red(B,v)
   if x:
    Q.append(x);assert add(B,x)
  # Every retained representative is a true opposing-kernel vector,
  # modulo the span of locally supported stabilizers.
  rec=dict(side=side,checks=z['checks'],kernel_dependencies=len(D),local_stabilizer_rows=count,local_stabilizer_rank=stabrank,quotient_dimension=len(Q),augmentation_hit=z.get('aug'))
  if z.get('witness'):rec['augmentation_witness']=z['witness']
  Qs.append(Q);out.append(rec)
  print('QUOTIENT_SECTOR',json.dumps({k:v for k,v in rec.items() if k!='augmentation_witness'}),flush=True)
 pair=None
 for x in Qs[0]:
  for y in Qs[1]:
   if (x&y).bit_count()%2:
    X=[U[i] for i in bits(x)];Z=[U[i] for i in bits(y)]
    verify(X,0);verify(Z,1);pair=dict(X=X,Z=Z,weights=[len(X),len(Z)]);break
  if pair:break
 return dict(radius=r,seed=seed,status='complete',n=len(U),sectors=out,formal_pair=pair,seconds=round(time.monotonic()-t,3))
def main():
 p=argparse.ArgumentParser();p.add_argument('--radii',default='1,2,3');p.add_argument('--seeds',default='0');p.add_argument('--cap',type=int,default=75000);p.add_argument('--out',required=True);a=p.parse_args();out=Path(a.out);out.mkdir(exist_ok=True,parents=True);res=[]
 for r in map(int,a.radii.split(',')):
  for seed in map(int,a.seeds.split(',')):
   z=case(r,seed,a.cap);res.append(z);(out/'results.json').write_text(json.dumps(res,indent=2));print('QUOTIENT_RESULT',json.dumps({k:v for k,v in z.items() if k not in ('sectors','formal_pair')}),flush=True)
   if z.get('formal_pair'):print('QUOTIENT_PAIR',json.dumps(z['formal_pair']),flush=True)
 print('QUOTIENT_FINAL',len(res),flush=True)
if __name__=='__main__':main()
