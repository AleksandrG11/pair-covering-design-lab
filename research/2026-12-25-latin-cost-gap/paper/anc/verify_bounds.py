#!/usr/bin/env python3
"""Exact-integer evaluation of U(n) (outward rounding) and of the AM-GM bound. No dependencies."""
from math import isqrt
from fractions import Fraction
S10 = 10**30

def bound(n, V=36):
    d, mu, best = n - 1, Fraction(n*n*(n+1), 12), 0
    for k in range(1, d):
        a, b = Fraction(V*(d-k), d*k), Fraction(V*k, d*(d-k))
        hi = mu + Fraction(isqrt(a.numerator*a.denominator*S10*S10) + 1, a.denominator*S10)
        lo = mu - Fraction(isqrt(b.numerator*b.denominator*S10*S10), b.denominator*S10)
        assert lo > 0
        best = max(best, hi**k * lo**(d-k))
    return n*(n+1)//2 * isqrt(best.numerator // best.denominator)

def amgm(n):
    mu = n*n*(n+1)//12
    return n*(n+1)//2 * isqrt(mu**(n-1))

if __name__ == "__main__":
    rows = []
    for n in (8, 12, 14, 18, 20, 24):
        u, t = bound(n), amgm(n)
        assert u < t
        print(n, u, "relative gain %.3e" % ((t-u)/t))
        m, e = ("%.2e" % ((t-u)/t)).split("e")
        rows.append(f"{n} & {u:,} & ${m}\\cdot10^{{{int(e)}}}$\\\\".replace(",", "{,}"))
    open("table.tex", "w").write("\\begin{center}\\small\\begin{tabular}{rrl}\\toprule\n$n$ & $U(n)$ & gain over AM--GM\\\\ \\midrule\n"
        + "\n".join(rows) + "\n\\bottomrule\\end{tabular}\\end{center}\n")
    # order 10, V = 36 on the nine non-trivial eigenvalues
    mu = Fraction(275, 3); h = Fraction(isqrt(S10*S10//2), S10)  # h <= sqrt(1/2)
    P = (mu + 8*h) * (mu - h)**8          # increasing in -h, so this bounds from above
    q = isqrt(P.numerator // P.denominator)
    print("order 10 upper bound:", 55*q)
