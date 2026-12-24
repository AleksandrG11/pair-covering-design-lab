# Exact integer evaluation of the explicit constants. Standard library only.
from math import comb
L, m, S = 8, 48, 4

def l1ball(dim, radius):
    """number of integer points v in Z^dim with |v|_1 <= radius"""
    return sum(2**k * comb(dim, k) * comb(radius, k) for k in range(min(dim, radius) + 1))

def F(r):
    return L * l1ball(m, 2 * r) * l1ball(m, S * r * (2 * r + 1))

def least_R(num, den):
    """least R with (num/den)^R > F(R); checked for that R exactly"""
    ok = lambda R: num**R > F(R) * den**R
    hi = 1
    while not ok(hi):
        hi *= 2
    lo = hi // 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if ok(mid) else (mid, hi)
    assert ok(hi)
    return hi

for label, num, den in (("distance, eps=6/25", 31, 25), ("canonical pairs, eps=1/16", 17, 16)):
    R = least_R(num, den)
    print(label, "R =", R, "F(R) < 2^%d" % F(R).bit_length())
