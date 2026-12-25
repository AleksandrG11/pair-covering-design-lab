#!/usr/bin/env python3
"""Every balanced matrix in n192_matrices.csv (cost, v, v*v entries) is excluded at n=192 by a Hasse invariant.
G = AA^T with A rational would give G+<n*mu> = 1^n+<n*mu>; we compare both forms at odd primes. No dependencies."""
from fractions import Fraction
from math import isqrt
n = 192; mu = n*n*(n+1)//12
primes = [p for p in range(3, 20000, 2) if all(p % d for d in range(3, isqrt(p)+1, 2))]

def split(a, p):
    k = 0
    while a % p == 0: a //= p; k += 1
    return k, a % p

def leg(u, p): return 1 if pow(u, (p-1)//2, p) == 1 else -1

def hilbert(a, b, p):
    (i, u), (j, w) = split(a, p), split(b, p)
    s = -1 if (i*j*((p-1)//2)) % 2 else 1
    return s * (leg(u, p) if j % 2 else 1) * (leg(w, p) if i % 2 else 1)

def hasse(diag, p):                      # diag: {entry: multiplicity}
    items, h = list(diag.items()), 1
    for x, (a, m) in enumerate(items):
        if (m*(m-1)//2) % 2: h *= hilbert(a, a, p)
        for b, l in items[x+1:]:
            if (m*l) % 2: h *= hilbert(a, b, p)
    return h

def pivots(M):
    M = [[Fraction(x) for x in row] for row in M]; out = []
    for i in range(len(M)):
        d = M[i][i]; assert d != 0; out.append(d.numerator*d.denominator)
        for r in range(i+1, len(M)):
            f = M[r][i]/d
            for c in range(i, len(M)): M[r][c] -= f*M[i][c]
    return out

count, seen = 0, {}
for line in open("n192_matrices.csv"):
    cost, v, *e = map(int, line.split(","))
    E = [e[i*v:(i+1)*v] for i in range(v)]
    assert all(E[i][i] == 0 and sum(E[i]) == 0 and E[i] == [E[j][i] for j in range(v)] for i in range(v))
    assert sum(x*x for r in E for x in r) == 2*cost
    F = {}
    piv = pivots([[E[i][j] + (mu if i == j else 0) for j in range(v)] for i in range(v)])
    for a in piv + [mu]*(n-v) + [n]: F[a] = F.get(a, 0) + 1
    H = {1: n}; H[n*mu] = H.get(n*mu, 0) + 1
    det = n * mu**(n-v)
    for a in piv: det *= a
    det *= n*mu
    assert det > 0 and isqrt(det)**2 == det          # discriminants agree: only the Hasse invariant can separate
    bad = next((p for p in primes if hasse(F, p) != hasse(H, p)), None)
    assert bad is not None, ("not excluded", cost, v, e)
    count += 1; seen[(cost, v, bad)] = seen.get((cost, v, bad), 0) + 1
for k in sorted(seen): print("cost %d, size %d: excluded at p=%d (%d matrices)" % (k[0], k[1], k[2], seen[k]))
print("PASS:", count, "matrices excluded")
