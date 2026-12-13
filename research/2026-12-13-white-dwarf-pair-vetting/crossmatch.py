import urllib.request,hashlib,pathlib,json,gzip,re,struct
import sys
ROOT=pathlib.Path(__file__).resolve().parent
source=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'candidates.jsonl'
p=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else ROOT/'catalogue_cache'
p.mkdir(parents=True,exist_ok=True)
files={'HAtmoBinary.fits.gz':'c24df2f990cc53e23abe0daf21bcecfa','HeAtmoBinary.fits.gz':'8a60560435d706fd7cb8b7202077ce85','MWDDB-binary.fits.gz':'269338ea29806244de176d4775dca257'}
def header(f):
 h={}
 while True:
  block=f.read(2880)
  if len(block)!=2880: raise ValueError('truncated header')
  for i in range(0,2880,80):
   s=block[i:i+80].decode('ascii')
   if s[:8].strip()=='END':return h
   if s[8:10]=='= ': h[s[:8].strip()]=s[10:].split('/')[0].strip().strip("'").strip()
for name,md in files.items():
 f=p/name
 if not f.exists():
  with urllib.request.urlopen('https://zenodo.org/records/12803292/files/'+name,timeout=35) as r:raw=r.read()
  assert hashlib.md5(raw).hexdigest()==md
  f.write_bytes(raw)
 assert hashlib.md5(f.read_bytes()).hexdigest()==md
 with gzip.open(f,'rb') as z:
  h=header(z)
  assert h['NAXIS']=='0',h
  h=header(z)
  assert h['XTENSION']=='BINTABLE'
  cols=[(h['TTYPE'+str(i)],h['TFORM'+str(i)]) for i in range(1,int(h['TFIELDS'])+1)]
  print(name,h['NAXIS2'],[(a,b) for a,b in cols if 'source' in a.lower() or 'gaia' in a.lower()],flush=True)

def width(fmt):
 m=re.fullmatch(r'(\d*)([LXBIJKAEDCMPQ])(?:\([^)]*\))?',fmt)
 if not m: raise ValueError(fmt)
 n=int(m[1] or 1); t=m[2]
 return (n+7)//8 if t=='X' else n*{'L':1,'B':1,'I':2,'J':4,'K':8,'A':1,'E':4,'D':8,'C':8,'M':16,'P':8,'Q':16}[t]
rows=[json.loads(l) for l in source.read_text(encoding='utf-8-sig').splitlines() if l.strip()]
candidates={tuple(sorted(map(int,r['ids']))) for r in rows}
robust={tuple(sorted(map(int,r['ids']))) for r in rows if r['robust']}
assert len(candidates)==125 and len(robust)==114 and robust<=candidates
out=[]
for name,md in files.items():
 f=p/name
 with gzip.open(f,'rb') as z:
  assert header(z)['NAXIS']=='0'
  h=header(z); assert h['XTENSION']=='BINTABLE'
  cols=[(h['TTYPE'+str(i)],h['TFORM'+str(i)]) for i in range(1,int(h['TFIELDS'])+1)]
  off=0; offsets={}
  for c,fmt in cols:
   if c in ('source_id1','source_id2'):
    assert fmt=='K';offsets[c]=off
   off+=width(fmt)
  assert off==int(h['NAXIS1']) and len(offsets)==2,(off,h['NAXIS1'],offsets)
  pairs=set()
  for i in range(int(h['NAXIS2'])):
   row=z.read(off);assert len(row)==off
   ids=tuple(sorted(struct.unpack_from('>q',row,offsets[c])[0] for c in ('source_id1','source_id2')))
   if min(ids)>0:pairs.add(ids)
  out.append(dict(file=name,rows=int(h['NAXIS2']),distinct_pairs=len(pairs),candidate_matches=[list(map(str,x)) for x in sorted(pairs&candidates)],robust_matches=[list(map(str,x)) for x in sorted(pairs&robust)],md5=md))
result=dict(candidate_pairs=len(candidates),robust_pairs=len(robust),catalogue='https://doi.org/10.5281/zenodo.12803292',files=out,unique_matches=len({tuple(x) for r in out for x in r['candidate_matches']}),unique_robust_matches=len({tuple(x) for r in out for x in r['robust_matches']}),scope='Exact unordered EDR3 source ID pairs; not complete El-Badry catalogue and not a novelty test by itself.')
dest=ROOT/'heyl_crossmatch.json'
dest.write_text(json.dumps(result,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in result.items() if k!='files'}),flush=True)
print([(r['file'],r['distinct_pairs'],len(r['candidate_matches']),len(r['robust_matches'])) for r in out],flush=True)

# Optional exact match to El-Badry et al. CDS catalog, both source orientations.
if '--elbadry' in sys.argv:
 import urllib.parse
 known={tuple(sorted(map(int,x))) for r in out for x in r['candidate_matches']}
 residual=candidates-known
 ids=sorted({x for pair in residual for x in pair})
 params=urllib.parse.urlencode({'-source':'J/MNRAS/506/2269/catalog','-out':'Source1,Source2','Source1':','.join(map(str,ids)),'-out.max':'1000'})
 with urllib.request.urlopen('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+params,timeout=35) as stream:
  raw=stream.read().decode()
 assert 'J/MNRAS/506/2269/catalog' in raw and 'Source1\tSource2' in raw
 lines=[l.strip().split('\t') for l in raw.splitlines() if l and not l.startswith('#')]
 pairs={tuple(sorted(map(int,l))) for l in lines if len(l)==2 and all(x.strip().isdigit() for x in l)}
 assert len(pairs)<1000
 matches=pairs&residual
 remaining=residual-matches
 print(json.dumps(dict(heyl_unmatched=len(residual),elbadry_matches=[list(map(str,x)) for x in sorted(matches)],unmatched_both=[list(map(str,x)) for x in sorted(remaining)]),indent=2))
