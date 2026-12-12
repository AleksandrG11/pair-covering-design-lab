import json, statistics
from pathlib import Path
P=Path(__file__).resolve().parent
a=json.loads((P/'noaa.json').read_text())['rows']
b=json.loads((P/'gebco.json').read_text())['rows']
assert sum(r[4] for r in a)==6644
assert sum(r[2] for r in b)==2284
assert len({(r[0],r[1]) for r in a})==20
groups={}
for r in a: groups.setdefault((r[0],r[2],r[3]),[]).append(r)
assert len(groups)==12
reductions=[]
for k,rows in sorted(groups.items()):
    h=statistics.mean(r[5] for r in rows); s=statistics.mean(r[6] for r in rows)
    v=100*(1-s/h); reductions.append(v)
    print(k,len(rows),sum(r[4] for r in rows),round(v,3))
assert round(min(reductions),2)==22.31 and round(max(reductions),2)==72.96
print('GEBCO',sum(r[2] for r in b),'NOAA',sum(r[4] for r in a))
