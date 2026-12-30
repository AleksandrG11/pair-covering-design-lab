# A second search uses the last row, reverse symbol order, and exact
# coordinates in the witness basis. Run after enumerate_latin.py.
from enumerate_latin import L,c,G,N,sol,dot
from fractions import Fraction as F
M=[[F(v) for v in row]+[F(i==j) for j in N] for i,row in enumerate(L)]
for i in N:
 j=next(j for j in range(i,10) if M[j][i])
 M[i],M[j]=M[j],M[i]
 a=M[i][i];M[i]=[v/a for v in M[i]]
 for k in N:
  if k!=i:
   b=M[k][i];M[k]=[x-b*y for x,y in zip(M[k],M[i])]
d=36990043200
W=[[v*d for v in row[10:]] for row in M]
assert all(v.denominator==1 for row in W for v in row)
W=[[int(v) for v in row] for row in W]
assert all(dot(row,col)==d*(i==j) for i,row in enumerate(W) for j,col in enumerate(zip(*L)))
Y=[tuple(dot(r,x) for r in W) for x in c]
assert all(dot(y,y)==d*d for y in Y)
bins=[[i for i,x in enumerate(c) if x[-1]==a] for a in range(10,0,-1)]
def visit(chosen):
 if len(chosen)==10:
  yield tuple(sorted(tuple(c[i]) for i in chosen));return
 for i in bins[len(chosen)]:
  if all(dot(Y[i],Y[j])==0 and all(a!=b for a,b in zip(c[i],c[j])) for j in chosen):
   yield from visit(chosen+[i])
res=list(visit([]))
assert len(res)==24 and set(res)=={tuple(sorted(zip(*t))) for t in sol}
print('Same 24 column sets in reverse last-row search.')
