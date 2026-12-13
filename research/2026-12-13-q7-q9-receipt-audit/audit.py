"""Audit stored replay receipts, not the original matrix enumeration."""
from pathlib import Path
import json,sqlite3,hashlib,collections,time,zlib,sys
expected={7:(11430,86096078),8:(62700,175669508),9:(353364,381923361)}
def req(v,msg):
 if not v:raise ValueError(msg)
def audit(path):
 db=sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True)
 n=collections.Counter();tot=collections.Counter();hs={q:hashlib.sha256() for q in expected};st=time.monotonic()
 try:
  for q,i,raw,blob,m,s,h in db.execute('select q,id,payload,codes,matrices,survivors,held from results order by q,id'):
   key=f'{q}:{i}'
   req(q in expected and i==n[q], 'inventory mismatch '+key)
   a=json.loads(raw)
   req(a['q']==q and a['id']==i and a['status']=='complete' and a['planned']==a['verified']==a['prior_count']==m and not a['survivors'] and s==h==0,'receipt mismatch '+key)
   if m==0:
    req(blob==b'' and not any(k in a for k in ('code_sha','matrix_sha','fallback')), 'unexpected zero receipt '+key)
    codes=b''
   else:
    codes=zlib.decompress(blob)
    req(hashlib.sha256(codes).hexdigest()==a['code_sha'],'uncompressed code hash mismatch '+key)
    req(len(codes)==m and codes.count(0)==a['fallback'],'code length/fallback mismatch '+key)
   inp=json.dumps(dict(q=q,idx=i,edges=a['edges']),sort_keys=True,separators=(',',':')).encode()
   req(hashlib.sha256(inp).hexdigest()==a['input_sha'],'input digest mismatch '+key)
   e=a['edges']
   req(all(type(u) is type(v) is type(w) is int and 0<=u<v<10 and w in (-3,-2,-1,2,3,4) for u,v,w in e) and len({(u,v) for u,v,w in e})==len(e) and sum(w*(w-1)//2 for u,v,w in e)==q,'edge cost mismatch '+key)
   hs[q].update(hashlib.sha256(raw.encode()).digest());hs[q].update(hashlib.sha256(codes).digest())
   n[q]+=1;tot[q]+=m
 finally:db.close()
 req(all((n[q],tot[q])==expected[q] for q in expected),'aggregate mismatch')
 return dict(status='passed',classes=sum(n.values()),matrices=sum(tot.values()),levels=[dict(q=q,classes=n[q],matrices=tot[q],ordered_receipt_digest=hs[q].hexdigest()) for q in expected],scope='receipt inventory, uncompressed code SHA256 and aggregates; does not re-enumerate Gram matrices or establish canonical census completeness',seconds=time.monotonic()-st)
if __name__=='__main__':
 a=audit(Path(sys.argv[1]))
 print(json.dumps(a,indent=2),flush=True)
