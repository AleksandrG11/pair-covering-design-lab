"""Durable batch queue for research workers. No remote shell or arbitrary code jobs.
Assign stable content IDs, distinct slots, atomic receipts, SQLite backup.
"""
import argparse,hashlib,json,sqlite3,time,base64,os,sys,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DB=ROOT/'queue.sqlite'
def canonical(z):return json.dumps(z,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def digest(z):return hashlib.sha256(canonical(z)).hexdigest()
def atomic(p,z):
 p.parent.mkdir(parents=True,exist_ok=True);t=p.with_name(p.name+'.tmp');t.write_bytes(canonical(z));t.replace(p)
def connect(path=DB):
 c=sqlite3.connect(path,timeout=20);c.execute('pragma journal_mode=WAL');c.execute('pragma synchronous=FULL')
 c.executescript("""create table if not exists jobs(id text primary key,spec text not null,priority int not null,status text not null,slot text,attempt int not null default 0,lease_until real,result text);create table if not exists events(ts real,event text,id text,detail text);create table if not exists receipts(id text,attempt int,sha text,body text,primary key(id,attempt,sha));""");c.commit();return c
def validate_spec(z):
 assert set(z)=={'kind','args','source','requires'}
 assert z['kind'] in ('formal_patch','gpu_screen','ai_review')
 assert z['requires'] in ('CPU','GPU','TPU','AI')
 assert isinstance(z['args'],dict) and len(canonical(z))<32768 and len(z['source'])==40
def add(c,z,p):
 validate_spec(z);i=digest(z)
 with c:c.execute('insert or ignore into jobs(id,spec,priority,status) values(?,?,?,?)',(i,canonical(z).decode(),p,'pending'))
 return i
def lease(c,slot,requires,limit,seconds):
 assert 1<=limit<=128 and 1<=seconds<=86400
 now=time.time();out=[]
 c.execute('begin immediate')
 try:
  c.execute("update jobs set status=case when attempt>=3 then 'blocked' else 'pending' end,slot=null,lease_until=null where status='leased' and lease_until<?",(now,))
  rows=c.execute("select id,spec,attempt from jobs where status='pending' and json_extract(spec,'$.requires')=? order by priority desc,id limit ?",(requires,limit)).fetchall()
  for i,s,a in rows:
   c.execute("update jobs set status='leased',slot=?,attempt=?,lease_until=? where id=?",(slot,a+1,now+seconds,i))
   out.append(dict(id=i,spec=json.loads(s),attempt=a+1,slot=slot))
   c.execute('insert into events values(?,?,?,?)',(now,'lease',i,slot))
  c.commit()
 except: c.rollback();raise
 return out
def ingest(c,r):
 assert set(r)=={'id','attempt','slot','spec','status','result','sha'}
 sha=r['sha'];body={k:v for k,v in r.items() if k!='sha'}
 assert digest(body)==sha and digest(r['spec'])==r['id'];validate_spec(r['spec'])
 assert r['status'] in ('complete','partial','error','unavailable')
 i=r['id'];row=c.execute('select spec,status,slot,attempt,result from jobs where id=?',(i,)).fetchone()
 assert row is not None and json.loads(row[0])==r['spec']
 with c:
  c.execute('insert or ignore into receipts values(?,?,?,?)',(i,r['attempt'],sha,canonical(r).decode()))
  if row[1]=='leased' and row[2]==r['slot'] and row[3]==r['attempt']:
   # Completion is execution, not a proof; scientific validation is a separate stage.
   state='review' if r['status']=='complete' else ('pending' if r['attempt']<3 else 'blocked')
   c.execute('update jobs set status=?,result=?,slot=null,lease_until=null where id=?',(state,canonical(r).decode(),i))
   c.execute('insert into events values(?,?,?,?)',(time.time(),'ingest',i,state))
   return state
 return 'duplicate_or_stale_saved'
def backup(c):
 dest=ROOT/'backups'/'queue.sqlite';dest.parent.mkdir(exist_ok=True);tmp=dest.with_suffix('.tmp')
 with sqlite3.connect(tmp) as b:c.backup(b);assert b.execute('pragma quick_check').fetchone()[0]=='ok'
 tmp.replace(dest);return dest
def main():
 p=argparse.ArgumentParser();sub=p.add_subparsers(dest='cmd',required=True)
 a=sub.add_parser('add');a.add_argument('file');a=sub.add_parser('lease');a.add_argument('slot');a.add_argument('requires');a.add_argument('--limit',type=int,default=8);a.add_argument('--seconds',type=int,default=14400)
 a=sub.add_parser('ingest');a.add_argument('file');sub.add_parser('status');sub.add_parser('backup')
 a=p.parse_args();c=connect()
 if a.cmd=='add':
  for j in json.loads(Path(a.file).read_text()):print(add(c,j['spec'],j['priority']))
 elif a.cmd=='lease':
  v=lease(c,a.slot,a.requires,a.limit,a.seconds);atomic(ROOT/'assignments'/(a.slot+'.json'),v);print(json.dumps(v))
 elif a.cmd=='ingest':
  for l in Path(a.file).read_text().splitlines():
   if l.startswith('LAB_RECEIPT '):
    try:
     r=json.loads(l[12:]);print(r['id'],ingest(c,r));atomic(ROOT/'receipts'/(r['id']+'_'+str(r['attempt'])+'_'+r['sha'][:12]+'.json'),r)
    except Exception as e:print('REJECT',type(e).__name__,str(e)[:200])
 elif a.cmd=='backup':print(backup(c))
 else:print(json.dumps(dict(counts=c.execute('select status,count(*) from jobs group by 1').fetchall(),integrity=c.execute('pragma quick_check').fetchone()[0])))
 c.close()
if __name__=='__main__':main()
