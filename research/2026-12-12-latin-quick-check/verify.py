"""Exact finite witness check; Python 3.8+, no third-party dependencies."""
from fractions import Fraction
from math import prod

L = [
 [5,6,4,3,8,9,1,2,7,10], [8,4,9,1,7,3,6,5,10,2],
 [9,2,5,10,3,8,7,1,6,4], [10,9,3,6,2,1,4,7,5,8],
 [1,10,2,7,6,5,8,4,9,3], [3,5,8,2,1,7,10,6,4,9],
 [6,8,7,5,4,10,2,9,3,1], [2,1,6,9,5,4,3,10,8,7],
 [7,3,1,4,10,6,9,8,2,5], [4,7,10,8,9,2,5,3,1,6],
]
OLD = 36860608125
CLAIM = 36990043200

def check_latin(a):
    n = len(a)
    return n == 10 and all(len(r)==n and sorted(r)==list(range(1,n+1)) for r in a) and all(sorted(c)==list(range(1,n+1)) for c in zip(*a))

def det(a):
    b = [list(map(Fraction,r)) for r in a]
    d = Fraction(1)
    for i in range(len(b)):
        k = next((j for j in range(i,len(b)) if b[j][i]), None)
        if k is None: return 0
        if k != i: b[i],b[k]=b[k],b[i]; d=-d
        v=b[i][i]; d*=v
        for j in range(i+1,len(b)):
            q=b[j][i]/v
            for t in range(i,len(b)): b[j][t]-=q*b[i][t]
    return d

def det_mod(a,p):
    b=[[x%p for x in r] for r in a]; d=1
    for i in range(len(b)):
        k=next((j for j in range(i,len(b)) if b[j][i]),None)
        if k is None:return 0
        if k!=i:b[i],b[k]=b[k],b[i];d=-d
        v=b[i][i];d=d*v%p
        for j in range(i+1,len(b)):
            q=b[j][i]*pow(v,-1,p)%p
            for t in range(i,len(b)):b[j][t]=(b[j][t]-q*b[i][t])%p
    return d%p

def check(a):
    if not check_latin(a):raise ValueError('Not a Latin square')
    d=det(a)
    if abs(d)!=CLAIM:raise ValueError('Determinant mismatch')
    primes=(100003,100019,100043)
    if not all(all(p%k for k in range(2,int(p**0.5)+1)) for p in primes):raise ValueError('Nonprime modulus')
    modulus=prod(primes)
    if modulus<=2*385**5:raise ValueError('Insufficient modulus')
    residues=[det_mod(a,p) for p in primes]
    value=sum(r*(modulus//p)*pow(modulus//p,-1,p) for p,r in zip(primes,residues))%modulus
    if value>modulus//2:value-=modulus
    if value!=d:raise ValueError('CRT disagrees')
    return int(d),list(zip(primes,residues)),modulus

if __name__=='__main__':
    d,res,m=check(L)
    print('Latin property: PASS')
    print('Signed determinant:',d)
    print('Modular residues:',res)
    print('CRT modulus:',m,'Hadamard bound:',385**5)
    print('Increase over August 2026 example:',abs(d)-OLD)
    print('Percent:',100*(abs(d)-OLD)/OLD)
    bad=[r[:] for r in L];bad[0][0]=bad[0][1]
    try:check(bad)
    except ValueError:print('Invalid-matrix negative control: PASS')
    else:raise RuntimeError('Negative control accepted')
