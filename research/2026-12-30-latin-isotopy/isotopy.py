"""Classify the 24 labelled-Gram solutions under unrestricted Latin isotopy."""
from itertools import combinations
from pathlib import Path
import json
S=json.loads(Path('solutions.json').read_text())
N=range(10)
def inter(t):
 return sum(a[i]==b[j] and a[j]==b[i] for a,b in combinations(t,2) for i,j in combinations(N,2))
def loop(t,r,c):
 # Relabel rows by the symbol at column c, columns by the symbol at row r.
 rows=[next(i for i in N if t[i][c]==s+1) for s in N]
 cols=[t[r].index(s+1) for s in N]
 return [[t[i][j]-1 for j in cols] for i in rows],rows,cols
def maps(A,B,p):
 p=p.copy()
 while True:
  n=len(p)
  for i,x in list(p.items()):
   for j,y in list(p.items()):
    u,v=A[i][j],B[x][y]
    if u in p:
     if p[u]!=v:return
    elif v in p.values():return
    else:p[u]=v
  if n==len(p):break
 if len(p)==10:
  yield p;return
 i=next(i for i in N if i not in p)
 for x in N:
  if x not in p.values():yield from maps(A,B,{**p,i:x})
def witnesses(a,b):
 A,R,C=loop(a,0,0)
 for r in N:
  for c in N:
   B,U,V=loop(b,r,c)
   for p in maps(A,B,{a[0][0]-1:b[r][c]-1}):
    rows=[U[p[R.index(i)]] for i in N]
    cols=[V[p[C.index(j)]] for j in N]
    sym=[p[i]+1 for i in N]
    assert all(sym[a[i][j]-1]==b[rows[i]][cols[j]] for i in N for j in N)
    yield [rows,cols,sym]
if __name__=='__main__':
 if not __debug__:raise ValueError('Enable assertions')
 groups={}
 for i,b in enumerate(S):
  for j,g in groups.items():
   if inter(S[j])!=inter(b):continue
   w=next(witnesses(S[j],b),None)
   if w:
    g[i]=w;break
  else:groups[i]={i:[list(N),list(N),list(range(1,11))]}
 for j,g in groups.items():
  print(j,inter(S[j]),list(g),sum(1 for _ in witnesses(S[j],S[j])))
 Path('isotopies.json').write_text(json.dumps(groups))
