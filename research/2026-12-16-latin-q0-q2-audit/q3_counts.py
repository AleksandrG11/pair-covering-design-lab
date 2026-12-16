from itertools import combinations,product,permutations
from functools import lru_cache
# q=3: one exceptional edge of weight -2 or 3, or three of weight -1 or 2.
shapes=[((0,1),(2,3),(4,5)),((0,1),(0,2),(3,4)),((0,1),(1,2),(2,3)),((0,1),(0,2),(0,3)),((0,1),(1,2),(0,2))]
cases=[((0,1,-2),),((0,1,3),)]
for edges in shapes:
    v=max(max(x) for x in edges)+1
    aut=[]
    for p in permutations(range(v)):
        e=tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in edges))
        if e==tuple(sorted(edges)):aut.append(p)
    seen=set()
    for weights in product((-1,2),repeat=3):
        es=tuple(sorted((*e,w) for e,w in zip(edges,weights)))
        canonical=min(tuple(sorted((*sorted((p[i],p[j])),w) for i,j,w in es)) for p in aut)
        if canonical not in seen:seen.add(canonical);cases.append(canonical)
# count independently using memoized degrees, no feasibility prune
from pathlib import Path
s=Path(__file__).resolve().with_name('count_check.py').read_text().split('cases=[[]')[0]
exec(s)
for e in cases:
    # relabel maximum exceptional positive incidence vertex as anchor to reduce possibilities
    deg=[0]*10
    for i,j,w in e:deg[i]+=w;deg[j]+=w
    a=max(range(10),key=lambda i:deg[i]);p=list(range(10));p[0],p[a]=p[a],p[0];e=tuple(sorted((*sorted((p[i],p[j])),w) for i,j,w in e))
    c=counts(e);print(c,' '.join(f'{i},{j},{w}' for i,j,w in e))
