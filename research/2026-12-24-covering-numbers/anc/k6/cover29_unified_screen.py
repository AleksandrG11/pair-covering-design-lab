"""Exact all-profile leverage screen for C(29,6,2) lower-bound candidate.
Generalizes the C41 method; no separate structural lemma claims.
"""
import pathlib,sys,json,sqlite3,zlib,math
from collections import Counter
P=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(P/'cover41'))
import verify_k6 as v
OUT=P/'receipts/c29_unified_screen.json'
def main():
 profiles=list(v.parts(29));assert len(profiles)==847
 todo=[B for B in profiles if v.gram_square(B)];lengths=sorted({a for b in todo for a in b})
 jobs=[(a,s) for a in lengths for s in range(min(a,6)+1)]
 db=sqlite3.connect(P/'cover41/c29_unified_bank.sqlite');db.execute('create table if not exists results(a integer,s integer,payload blob,primary key(a,s))')
 old={(a,s):json.loads(zlib.decompress(z)) for a,s,z in db.execute('select a,s,payload from results')};bank={}
 for i,j in enumerate(jobs):
  r=old.get(j)
  if r is None:
   r=v.bank_job(j)
   with db:db.execute('insert into results values(?,?,?)',j+(zlib.compress(json.dumps(r).encode()),))
  a,s=j;d,T=bank.setdefault(a,(r['den'],{}));assert d==r['den'];T[s]=set(r['values'])
  if i%10==0:print('bank',i+1,len(jobs),flush=True)
 counts=Counter();remaining=[]
 for i,B in enumerate(todo):
  s=v.leverage_check(B,bank);counts[s]+=1
  if s=='not_excluded':remaining.append(B)
  if i%25==0:print('profiles',i+1,len(todo),dict(counts),flush=True)
 OUT.write_text(json.dumps(dict(status='complete',population=len(profiles),determinant_excluded=len(profiles)-len(todo),counts=counts,remaining=remaining,scope='Exact weak screen only. All surviving profiles require further certified contradiction.'),indent=2));print(dict(counts),flush=True)
if __name__=='__main__':main()