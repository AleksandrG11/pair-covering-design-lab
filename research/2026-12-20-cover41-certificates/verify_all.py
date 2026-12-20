"""Unified all-profile exact verification of C(41,7,2) lower-bound candidate.
No simple-cycle periodicity or Hamiltonian structural lemma is used.
Run python verify_all.py --full (assertions enabled); without --full,
verify the 38 supplied exact Farkas certificates. Standard library only.
"""
import pathlib,sys,itertools,math,sqlite3,zlib,json,hashlib
from collections import Counter
import verify as v
P=pathlib.Path(__file__).resolve().parent
def main():
 certs=json.loads((P/'farkas_certificates_38.json').read_text())
 rows={tuple(sorted(r['cycles'])):r for r in certs};assert len(rows)==len(certs)==38
 checks=[v.farkas_min(B,r) for B,r in sorted(rows.items())]
 assert all(sum(B)==41 and v.gram_square(B) for B in rows)
 out=dict(scope='38 residual exact inequalities; --full required to establish profile completeness',farkas_checks=checks,passed=38)
 if '--full' in sys.argv:
  profiles=list(v.parts(41));p=[0]*42;p[0]=1
  for a in range(2,42):
   for j in range(a,42):p[j]+=p[j-a]
  assert len(set(profiles))==len(profiles)==p[41]==7245
  todo=[B for B in profiles if v.gram_square(B)];assert len(todo)==3624
  lengths=sorted({a for B in todo for a in B});jobs=[(a,s) for a in lengths for s in range(min(a,7)+1)]
  db=sqlite3.connect(P/'unified_bank.sqlite');db.execute('create table if not exists results(a integer,s integer,payload blob,primary key(a,s))')
  old={(a,s):json.loads(zlib.decompress(z)) for a,s,z in db.execute('select a,s,payload from results')}
  bank={}
  for i,j in enumerate(jobs):
   r=old.get(j)
   if r is None:
    r=v.bank_job(j)
    with db:db.execute('insert into results values(?,?,?)',j+(zlib.compress(json.dumps(r).encode()),))
   a,s=j;assert (r['a'],r['s'])==j
   den,T=bank.setdefault(a,(r['den'],{}));assert den==r['den'];T[s]=set(r['values'])
   print(f'bank {i+1}/{len(jobs)}',flush=True)
  db.close();counts=Counter();remaining=[]
  for i,B in enumerate(todo):
   status=v.leverage_check(B,bank);counts[status]+=1
   if status=='not_excluded':remaining.append(B)
   if i%100==0:print('profiles',i+1,len(todo),dict(counts),flush=True)
  assert set(remaining)==set(rows) and counts=={'excluded_no_column':1243,'excluded_component_moments':2343,'not_excluded':38}
  out.update(scope='Unified computational proof replay using determinant, exact column leverage, component moments, all 38 Farkas certificates. Mathematical argument and priority require external review.',all_partitions=len(profiles),determinant_excluded=len(profiles)-len(todo),profile_counts=dict(counts),bank_jobs=len(jobs))
 (P/('unified_full_receipt.json' if '--full' in sys.argv else 'unified_residual_receipt.json')).write_text(json.dumps(out,indent=2))
 print(json.dumps({k:v for k,v in out.items() if k!='farkas_checks'}),flush=True)
if __name__=='__main__':main()
