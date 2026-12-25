#!/usr/bin/env python3
"""Square-class test of every cost<=16 triple against every even n<=100000 with integral mu. Needs numpy."""
import numpy as np
from math import isqrt
rows = [[int(x) for x in l.strip().split(",")] for l in open("profiles_cost16.csv")]
N = len(rows); deg = max(len(r)-3 for r in rows)
assert N == 20757
act = np.array([r[1] for r in rows])
C = np.zeros((N, deg+1), dtype=np.int64)
for i, r in enumerate(rows): c = r[2:]; C[i, deg+1-len(c):] = c
even_deg = np.array([(len(r)-3) % 2 == 0 for r in rows])
primes = [p for p in range(101, 600, 2) if all(p % d for d in range(3, isqrt(p)+1, 2))][:56]
tables = []
for p in primes:
    sq = np.zeros(p, bool); sq[[i*i % p for i in range(p)]] = True
    r = np.arange(p, dtype=np.int64)[:, None]; q = np.zeros((p, N), np.int64); Cp = C % p
    for k in range(deg+1): q = (q*r + Cp[:, k]) % p
    q[:, even_deg] = q[:, even_deg]*r % p
    tables.append([int.from_bytes(np.packbits(row, bitorder="little").tobytes(), "little") for row in sq[q]])
orders = ideal = 0; out = []
for n in range(6, 100001, 2):
    if n*n*(n+1) % 12: continue
    orders += 1; mu = n*n*(n+1)//12
    if isqrt(mu)**2 == mu: ideal += 1; continue
    mask = (1 << N) - 1
    for p, t in zip(primes, tables):
        mask &= t[mu % p]
        if not mask: break
    while mask:
        i = (mask & -mask).bit_length() - 1; mask &= mask - 1
        if act[i] > n: continue
        cost, v, *c = rows[i]; d = len(c)-1
        val = 0
        for a in c: val = val*mu + a
        D = val * mu**(n-1-d) if n < 1000 else val * (mu if (n-1-d) % 2 else 1)
        if D > 0 and isqrt(D)**2 == D: out.append((n, cost, v))
print("orders", orders, "ideal", ideal, "survivors", out)
assert (orders, ideal) == (33332, 90)
assert out == [(6,12,4), (6,12,6), (192,12,4), (192,12,6), (192,16,8)]
print("PASS")
