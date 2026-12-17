"""Colab/HP worker for explicit version-pinned scientific job types."""
import argparse,base64,concurrent.futures,hashlib,json,os,sys,time,traceback,subprocess,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def enc(z):return json.dumps(z,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def digest(z):return hashlib.sha256(enc(z)).hexdigest()
def write(p,z):
 p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix('.tmp');t.write_bytes(enc(z));t.replace(p)
def resources():
 try:n=len(os.sched_getaffinity(0))
 except AttributeError:n=os.cpu_count() or 1
 if Path('/sys/fs/cgroup/cpu.max').exists():
  a,b=Path('/sys/fs/cgroup/cpu.max').read_text().split()
  if a!='max':n=min(n,max(1,int(a)//int(b)))
 mem=None
 if Path('/sys/fs/cgroup/memory.max').exists():
  x=Path('/sys/fs/cgroup/memory.max').read_text().strip()
  if x!='max':mem=int(x)
 if mem is None:
  try:mem=os.sysconf('SC_PHYS_PAGES')*os.sysconf('SC_PAGE_SIZE')
  except:pass
 return dict(cpu=n,memory=mem)
def formal(j):
 from formal_quotient_search import case
 a=j['spec']['args'];r=case(int(a['radius']),int(a['seed']),int(a['cap']));return ('complete' if r['status']=='complete' else 'partial'),r
def gpu(j):
 # Batched syndrome engine: real affine CSS matrices; random linear combinations
 # of stabilizers (positive controls) and random errors. Exact integer parity.
 # This validates candidate generation throughput, not a distance lower bound.
 import numpy as np
 from verify import construct
 a=j['spec']['args'];side=int(a['side']);t=int(a['t']);b=int(a['batch']);steps=int(a['steps'])
 z=construct(json.loads((ROOT/'main.json').read_text()),192*2**t)
 H=z['hz'] if side==0 else z['hx'];S=z['hx'] if side==0 else z['hz'];n=8*192*2**t
 H=np.asarray(H,dtype=np.int32);S=np.asarray(S,dtype=np.int32)
 rng=np.random.default_rng(int(a['seed']))
 # Use dense batched binary error vectors; gather eight columns per check.
 if j['spec']['requires']=='TPU':
  import jax
  import jax.numpy as jnp
  if not any(d.platform=='tpu' for d in jax.devices()):return 'unavailable',dict(reason='TPU not available')
  x=np.zeros((b,n),dtype=np.uint8);x[:b//2,S[0]]=1
  for i in range(b//2,b):x[i,rng.integers(0,n,size=16)]^=1
  expected=np.bitwise_xor.reduce(x[:,H],axis=-1);Ht=jnp.asarray(H);Xt=jnp.asarray(x)
  @jax.jit
  def eval(X):return (jnp.sum(X[:,Ht],axis=-1,dtype=jnp.int32)&1).astype(jnp.uint8)
  Y=eval(Xt);Y.block_until_ready();assert np.array_equal(np.array(Y),expected) and not expected[:b//2].any()
  start=time.perf_counter()
  for i in range(steps):Y=eval(Xt);Y.block_until_ready()
  elapsed=time.perf_counter()-start
  start=time.perf_counter()
  for i in range(steps):Z=np.bitwise_xor.reduce(x[:,H],axis=-1)
  cpu=time.perf_counter()-start
  assert np.array_equal(np.array(Y),Z)
  return 'complete',dict(device=str(jax.devices()[0]),n=n,batch=b,steps=steps,exact_matches=b*len(H),accelerator_seconds=elapsed,cpu_seconds=cpu,candidates_per_second=b*steps/elapsed,scope='syndrome verification benchmark, not discovery')
 import torch
 if not torch.cuda.is_available():return 'unavailable',dict(reason='CUDA not available')
 device='cuda';Ht=torch.as_tensor(H,device=device,dtype=torch.long)
 x=np.zeros((b,n),dtype=np.uint8);x[:b//2,S[0]]=1
 for i in range(b//2,b):x[i,rng.integers(0,n,size=16)]^=1
 Xt=torch.as_tensor(x,device=device)
 expected=np.bitwise_xor.reduce(x[:,H],axis=-1)
 def eval(X):return (X[:,Ht].sum(dim=-1)&1).to(torch.uint8)
 got=eval(Xt).cpu().numpy();assert np.array_equal(got,expected)
 assert not got[:b//2].any()
 start=time.perf_counter()
 for i in range(steps):Y=eval(Xt)
 torch.cuda.synchronize();elapsed=time.perf_counter()-start
 start=time.perf_counter()
 for i in range(steps):Z=np.bitwise_xor.reduce(x[:,H],axis=-1)
 cpu=time.perf_counter()-start
 assert np.array_equal(Y.cpu().numpy(),Z)
 return 'complete',dict(device=torch.cuda.get_device_name(0),n=n,batch=b,steps=steps,exact_matches=b*len(H),gpu_seconds=elapsed,cpu_seconds=cpu,candidates_per_second=b*steps/elapsed,scope='syndrome verification benchmark, not discovery')
def ai(j):
 from google.colab import ai
 a=j['spec']['args'];r=ai.generate_text(a['prompt'],model_name=a['model']);s=str(r)
 return ('complete' if s.strip() else 'error'),dict(model=a['model'],text=s)
def execute(j):
 assert digest(j['spec'])==j['id']
 t=time.time()
 try:
  kind=j['spec']['kind'];status,res={'formal_patch':formal,'gpu_screen':gpu,'ai_review':ai}[kind](j)
 except Exception as e:status='error';res=dict(error=type(e).__name__,message=str(e)[:500])
 r=dict(id=j['id'],attempt=j['attempt'],slot=j['slot'],spec=j['spec'],status=status,result=dict(data=res,seconds=round(time.time()-t,3)));r['sha']=digest(r);return r
def main():
 p=argparse.ArgumentParser();p.add_argument('--assignment',required=True);p.add_argument('--out',required=True);p.add_argument('--workers',type=int,default=0);a=p.parse_args()
 jobs=json.loads(Path(a.assignment).read_text());out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
 r=resources();print('LAB_RESOURCES',json.dumps(r),flush=True);todo=[]
 for j in jobs:
  file=out/(j['id']+'_'+str(j['attempt'])+'.json')
  if file.exists():
   z=json.loads(file.read_text());assert digest({k:v for k,v in z.items() if k!='sha'})==z['sha'];print('LAB_RECEIPT '+enc(z).decode(),flush=True)
  else:todo.append(j)
 # Formal patch radius 4 is memory intensive; run at most one per 4 GiB.
 k=min(len(todo) or 1,a.workers or r['cpu'],max(1,(r['memory'] or 4*2**30)//(4*2**30)))
 if any(j['spec']['requires']!='CPU' for j in todo):k=1
 print('LAB_WORKERS',k,'jobs',len(todo),flush=True)
 def save(z):
  write(out/(z['id']+'_'+str(z['attempt'])+'.json'),z);print('LAB_RECEIPT '+enc(z).decode(),flush=True)
 if k==1:
  for j in todo:save(execute(j))
 else:
  with concurrent.futures.ProcessPoolExecutor(max_workers=k) as pool:
   for f in concurrent.futures.as_completed([pool.submit(execute,j) for j in todo]):save(f.result())
 print('LAB_FINAL',len(jobs),flush=True)
if __name__=='__main__':main()
