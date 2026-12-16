from itertools import combinations
from functools import lru_cache
from fractions import Fraction
from math import isqrt

def counts(special):
    d=[3]*10; blocked=set(); touched={0}
    for i,j,w in special:
        d[i]-=w;d[j]-=w;blocked.add((i,j));touched.update((i,j))
    fixed=[j for j in range(1,10) if j in touched and (0,j) not in blocked]
    free=[j for j in range(1,10) if j not in touched]
    @lru_cache(None)
    def ways(i, ds):
        if any(x<0 for x in ds): return 0
        if i==10: return int(not any(ds))
        cand=[j for j in range(i+1,10) if ds[j]>0 and (i,j) not in blocked]
        total=0
        for S in combinations(cand,ds[i]):
            b=list(ds); b[i]=0
            for j in S:b[j]-=1
            total+=ways(i+1,tuple(b))
        return total
    total=0
    for k in range(len(fixed)+1):
        t=d[0]-k
        if not 0<=t<=len(free):continue
        for f in combinations(fixed,k):
            b=d.copy();b[0]=0
            for j in (*f,*free[:t]):b[j]-=1
            total+=ways(1,tuple(b))
    return total
cases=[[],[(0,1,-1)],[(0,1,2)]]
for shared in (0,1):
    for w,z in ((-1,-1),(-1,2),(2,2)):
        cases.append([(0,1,w),(0,2,z) if shared else (2,3,z)])
expected=[133105,83022,76335,227070,12524,11135,51005,47100,0]
actual=[counts(s) for s in cases]
if actual!=expected:raise RuntimeError((actual,expected))
print('Independent memoized count:',actual,'total',sum(actual))
# h = sqrt((20+4q)/72). A rational lower bound h0 gives a safe upper bound.
for q in (0,3,4,10):
    scale=10**20; h=Fraction(isqrt((20+4*q)*scale**2//72),scale)
    mu=Fraction(275,3)
    bound=(mu+8*h)*(mu-h)**8
    # det(A) is a multiple of 55; det(A)^2 <= 55^2 * bound.
    upper=55*isqrt(bound.numerator//bound.denominator)
    print('q >=',q,'upper bound',upper)
