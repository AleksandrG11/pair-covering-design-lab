"""Check the classification certificate without using the search procedure."""
import json
from pathlib import Path
from itertools import combinations
if not __debug__:raise ValueError("Assertions required")
read=lambda f:json.loads(Path(f+'.json').read_text())
s=read('solutions'); groups=read('isotopies'); L=read('witness')
n=list(range(10)); symbols=list(range(1,11))
def gram(t):return [[sum(i*j for i,j in zip(x,y)) for y in t] for x in t]
def count(t):
 rectangles=0
 for r,u in combinations(n,2):
  for c in n:
   d=t[r].index(t[u][c])
   if t[u][d]==t[r][c]:rectangles+=1
 assert rectangles%2==0
 return rectangles//2
assert len(s)==24 and len({str(t) for t in s})==24
for t in s:
 assert t[0]==symbols and gram(t)==gram(L)
 assert all(sorted(x)==symbols for x in [*t,*zip(*t)])
assert sorted(int(i) for g in groups.values() for i in g)==list(range(24))
assert set(groups)=={'0','1'}
for k,g in groups.items():
 a=s[int(k)]
 for i,(r,c,p) in g.items():
  assert sorted(r)==sorted(c)==n and sorted(p)==symbols
  b=s[int(i)]
  assert all(b[r[x]][c[y]]==p[a[x][y]-1] for x in n for y in n)
  assert count(a)==count(b)
 print('Representative',k,'members',len(g),'intercalates',count(a))
assert count(s[0])==9 and count(s[1])==15
