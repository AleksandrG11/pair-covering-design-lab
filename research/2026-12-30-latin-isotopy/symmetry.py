import json
from pathlib import Path
L=json.loads(Path('witness.json').read_text())
G=[[sum(x*y for x,y in zip(a,b)) for a in L] for b in L]
sol=json.loads(Path('solutions.json').read_text())
N=range(10); aut=[]
def extend(p):
 i=len(p)
 if i==10:aut.append(p);return
 for j in N:
  if j not in p and sorted(G[i])==sorted(G[j]) and all(G[i][k]==G[j][b] for k,b in enumerate(p)):extend(p+[j])
extend([])
def key(t,p,flip):
 return tuple(sorted(tuple(11-r[i] if flip else r[i] for i in p) for r in zip(*t)))
keys={key(t,N,False):i for i,t in enumerate(sol)}
assert len(keys)==len(sol)
for flips in [(False,),(False,True)]:
 orbits=set()
 for t in sol:
  orbits.add(tuple(sorted({keys[key(t,p,f)] for p in aut for f in flips})))
 print(len(aut),len(orbits),list(map(len,orbits)))
print('complement pairs',sum(key(t,N,True)!=key(t,N,False) for t in sol)//2)
