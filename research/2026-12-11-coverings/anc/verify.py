from pathlib import Path
from collections import Counter
import json,hashlib,math
p=Path(__file__).parent
for r in json.loads((p/'checks.json').read_text()):
 f=p/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 a=json.loads(f.read_text());v,k,m=a['v'],a['k'],a['b'];B=a['blocks']
 assert len(B)==m and len({tuple(sorted(x)) for x in B})==m
 assert all(len(x)==k and len(set(x))==k and all(1<=i<=v for i in x) for x in B)
 masks=[sum(1<<j for j,b in enumerate(B) if i in b) for i in range(1,v+1)]
 c=Counter((masks[i]&masks[j]).bit_count() for i in range(v) for j in range(i+1,v))
 assert c.get(0,0)==0 and sum(c.values())==math.comb(v,2)
 assert dict(c)=={int(k):v for k,v in r['pair_multiplicities'].items()}
 assert dict(Counter(x.bit_count() for x in masks))=={int(k):v for k,v in r['point_degrees'].items()}
 print(f'C({v},{k},2) <= {m}: all {math.comb(v,2)} pairs covered; multiplicities {dict(sorted(c.items()))}')
