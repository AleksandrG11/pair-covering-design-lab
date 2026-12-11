from pathlib import Path
from itertools import combinations
import json
p=Path(__file__).parent
for a in json.loads((p/'weighted_quotient.json').read_text()):
 G=a['groups'];Q=a['quotient_blocks'];v,k=a['v'],a['k']
 assert sorted(x for g in G for x in g)==list(range(1,v+1))
 assert all(sum(len(G[g]) for g in q)==k and len(set(q))==len(q) for q in Q)
 assert len(Q)==36 and {t for q in Q for t in combinations(sorted(q),2)}==set(combinations(range(len(G)),2))
 assert all(any(i in q for q in Q) for i,g in enumerate(G) if len(g)>1)
 B=json.loads((p/f'cover_{v}_{k}_36.json').read_text())['blocks']
 assert [sorted(x for g in q for x in G[g]) for q in Q]==list(map(sorted,B))
 print(v, 'weighted quotient verified',len(G))
