"""Standalone exact structural completion of the last two profiles."""
import itertools as it,math
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter,defaultdict


def check(condition, *info):
    if not condition:
        raise AssertionError(info)

def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))

def rank(A, p, n):
    M = [list((x % p for x in r)) for r in A]
    r = 0
    for j in range(n):
        z = next((i for i in range(r, len(M)) if M[i][j]), None)
        if z is None:
            continue
        M[r], M[z] = (M[z], M[r])
        u = pow(M[r][j], -1, p)
        M[r] = [u * x % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][j]:
                u = M[i][j]
                M[i] = [(a - u * b) % p for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r

def ranks_independent(A, p, n):
    piv = {}
    for row in A:
        a = [x % p for x in row]
        while any(a):
            i = max((j for j, x in enumerate(a) if x))
            if i not in piv:
                v = pow(a[i], -1, p)
                piv[i] = [v * x % p for x in a]
                break
            u = a[i]
            a = [(x - u * y) % p for x, y in zip(a, piv[i])]
    return len(piv)

def cycle_inverse(a, k):
    M = [[F((k - 1) * int(i == j) + int((i - j) % a == 1) + int((j - i) % a == 1)) for j in range(a)] + [F(int(i == 0))] for i in range(a)]
    for j in range(a):
        i = next((i for i in range(j, a) if M[i][j]))
        M[j], M[i] = (M[i], M[j])
        v = M[j][j]
        M[j] = [x / v for x in M[j]]
        for i in range(a):
            if i != j:
                v = M[i][j]
                M[i] = [x - v * y for x, y in zip(M[i], M[j])]
    x = tuple((r[-1] for r in M))
    check(all(((k - 1) * x[i] + x[(i - 1) % a] + x[(i + 1) % a] == int(i == 0) for i in range(a))))
    d = math.lcm(*(x.denominator for x in x))
    return (d, tuple((int(y * d) for y in x)))

def aut(a):
    return sorted(set((tuple(((e * i + j) % a for i in range(a))) for e in (1, -1) for j in range(a))))

def mask(q):
    return sum((1 << x for x in q))

def bits(q, a=5):
    return tuple((x for x in range(a) if q >> x & 1))

def local(a=5, k=8):
    d, r = cycle_inverse(a, k)
    T = aut(a)
    out = []
    for m in range(1 << a):
        q = bits(m, a)
        z = len(q) * r[0] + 2 * sum((r[(x - y) % a] for x, y in it.combinations(q, 2)))
        orbit = min((mask((t[x] for x in q)) for t in T))
        out.append((m, len(q), z, orbit))
    return (d, r, out)

def bank(A=None):
    d, r, L = local()
    goal = F(d * 10, 9)
    check(goal.denominator == 1)
    goal = int(goal)
    compat = d // 9
    check(d % 9 == 0)
    M = [0] * 11
    if A is not None:
        for x in A:
            M[x // 5] |= 1 << x % 5
    G = defaultdict(list)
    for i, m in enumerate(M):
        G[m].append(i)
    slots = []
    for m, ids in sorted(G.items()):
        S = bits(m)
        T = [t for t in aut(5) if mask((t[x] for x in S)) == m]
        Z = []
        for u, s, q, _ in L:
            U = bits(u)
            if u != min((mask((t[x] for x in U)) for t in T)):
                continue
            v = sum((r[(x - y) % 5] for x in S for y in U))
            Z.append((u, s, q, v))
        slots.extend(((m, i, Z) for i in ids))
    wanted = (8, goal, compat if A is not None else 0)
    suf = [set() for _ in range(12)]
    suf[-1] = {(0, 0, 0)}
    for j in range(10, -1, -1):
        for _, s, q, c in slots[j][2]:
            for u, v, w in suf[j + 1]:
                if s + u <= 8 and q + v <= goal:
                    suf[j].add((s + u, q + v, c + w))
    out = []
    chosen = []

    def rec(i, z, last):
        if i == 11:
            check(z == (0, 0, 0))
            out.append(tuple(sorted((5 * slots[j][1] + x for j, m in enumerate(chosen) for x in bits(m)))))
            return
        m, idx, T = slots[i]
        start = last if i and slots[i - 1][0] == m else 0
        for j in range(start, len(T)):
            u, *q = T[j]
            v = tuple((a - b for a, b in zip(z, q)))
            if v in suf[i + 1]:
                chosen.append(u)
                rec(i + 1, v, j)
                chosen.pop()
    if wanted in suf[0]:
        rec(0, wanted, 0)
    check(len(out) == len(set(out)))
    return out

def weight(S):
    return sorted(Counter((x // 5 for x in S)).values())

def pair_orbits(A):
    m = [mask((x % 5 for x in A if x // 5 == i)) for i in range(11)]
    G = []
    E = list(it.combinations(range(55), 2))
    idx = {e: i for i, e in enumerate(E)}
    p = list(range(len(E)))

    def root(i):
        while p[i] != i:
            p[i] = p[p[i]]
            i = p[i]
        return i

    def merge(g):
        for i, (x, y) in enumerate(E):
            p[root(i)] = root(idx[tuple(sorted((g[x], g[y])))])
    for i, s in enumerate(m):
        for t in aut(5):
            if mask((t[x] for x in bits(s))) == s:
                g = list(range(55))
                g[5 * i:5 * i + 5] = [5 * i + x for x in t]
                merge(g)
    for i, j in it.combinations(range(11), 2):
        if m[i] != m[j]:
            continue
        g = list(range(55))
        g[5 * i:5 * i + 5] = range(5 * j, 5 * j + 5)
        g[5 * j:5 * j + 5] = range(5 * i, 5 * i + 5)
        merge(g)
    return (E, [root(i) for i in range(len(E))])

def bad_anchor():
    P = bank()
    check(len(P) == 2)
    check(sorted((weight(x) for x in P)) == [[1, 1, 1, 1, 1, 3], [1, 1, 2, 2, 2]])
    A = next((x for x in P if weight(x) == [1, 1, 2, 2, 2]))
    C = bank(A)
    check(len(C) == 39)
    edges, orbit = pair_orbits(A)
    E = dict(zip(edges, orbit))
    seen = {E[x] for S in C for x in it.combinations(S, 2)}
    missing = []
    for q in sorted(set(orbit) - seen):
        pairs = [x for x in edges if E[x] == q]
        need = sum((1 + int(x // 5 == y // 5 and (x - y) % 5 in (1, 4)) - int(x in A and y in A) for x, y in pairs))
        if need > 0:
            missing.append(dict(pairs=[list(x) for x in pairs], required=need))
    check(missing)
    return dict(anchor=A, all_column_orbits=P, compatible_orbits=len(C), missing_pair_orbits=missing)

def cyclic5():
    C = [[int((j - i) % 5 in (1, 2)) for j in range(5)] for i in range(5)]
    E = list(it.combinations(range(5), 2))
    reps = set()
    for z in it.product((0, 1), repeat=10):
        deg = [0] * 5
        for (i, j), s in zip(E, z):
            deg[i if s else j] += 1
        if deg == [2] * 5:
            reps.add(z)
    rel = {tuple((C[p[i]][p[j]] for i, j in E)) for p in it.permutations(range(5))}
    check(reps == rel and len(reps) == 24)
    return (C, len(reps))

def tournaments():
    C, num = cyclic5()
    rows = list(it.combinations(range(5), 3))
    T = []
    n = 0
    for a in it.product(rows, repeat=5):
        n += 1
        if Counter(it.chain.from_iterable(a)) != dict.fromkeys(range(5), 3):
            continue
        M = [[0] * 11 for _ in range(11)]
        for i in range(5):
            M[0][1 + i] = 1
            M[6 + i][0] = 1
            for j in range(5):
                M[1 + i][1 + j] = C[i][j]
                M[6 + i][6 + j] = C[i][j]
                M[1 + i][6 + j] = int(j in a[i])
                M[6 + j][1 + i] = 1 - M[1 + i][6 + j]
        if all((dot(M[i], M[j]) == (5 if i == j else 2) for i in range(11) for j in range(11))):
            T.append(M)
    check(n == 100000 and len(T) == 5)
    return (T, num, n)

def tournament_ranks(M):
    arcs = [(i, j) for i in range(11) for j in range(11) if M[i][j]]
    ix = {x: i for i, x in enumerate(arcs)}
    check(len(arcs) == 55)

    def row(terms):
        a = [0] * 55
        for i, j, c in terms:
            a[ix[i, j]] += c
        return a
    star = [row([(i, j, 1)]) for i, j in arcs if i == 0 or j == 0]
    check(len(star) == 10)
    signs = star.copy()
    phases = star.copy()
    for i, j in arcs:
        out = [l for l in range(11) if M[i][l] and M[j][l]]
        check(len(out) == 2)
        for l in out:
            signs.append(row([(i, j, 1), (i, l, 1), (j, l, 1)]))
        phases.append(row([(i, j, -2)] + [(u, v, c) for l in out for u, v, c in ((i, l, 1), (j, l, -1))]))
    a = rank(signs, 2, 55)
    b = rank(phases, 5, 55)
    check(a == ranks_independent(signs, 2, 55) == 55 and b == ranks_independent(phases, 5, 55) == 55)
    return dict(gf2_rank=a, gf5_rank=b, arc_variables=55, sign_equations=len(signs), phase_equations=len(phases), tournament=M)

def quotient_long():
    sizes = (5, 25, 25)
    opts = []
    for a in sizes:
        rs = []
        for x in it.product(range(9), repeat=3):
            if sum(x) != 8 or any((a * q % b for b, q in zip(sizes, x))):
                continue
            if sum((F(q * q, b) for b, q in zip(sizes, x))) != 1 + F(9, a):
                continue
            rs.append(x)
        opts.append(rs)
    Q = []
    for M in it.product(*opts):
        if any((sum((a * M[i][j] for i, a in enumerate(sizes))) != 8 * b for j, b in enumerate(sizes))):
            continue
        if all((sum((F(M[i][c] * M[j][c], sizes[c]) for c in range(3))) == 1 for i, j in it.combinations(range(3), 2))):
            Q.append(M)
    check(Q)
    for M in Q:
        x = M[0]
        check(x[0] == 3 and sorted(x[1:]) == [0, 5])
        i = next((i for i in (1, 2) if M[i][0] == 1))
        j = 1 + x[2] // 5
        check(M[i][j] == 2 and M[i][3 - j] == 5)

    def ac(S):
        return tuple((sum(((a - b) % 25 == d for a in S for b in S)) for d in range(25)))
    g = [1 + int(d in (1, 24)) - int(d % 5 == 0) + 7 * int(d == 0) for d in range(25)]
    sets = [S for S in it.combinations(range(25), 5) if S[0] == 0 and len({x % 5 for x in S}) == 5]
    check(len(sets) == 625)
    bank0 = {ac(S) for S in sets}
    for d in range(1, 13):
        a = ac((0, d))
        check(tuple((x - y for x, y in zip(g, a))) not in bank0)
    for r in (2, 3):
        check(sum(range(r, 25, 5)) % 25 == 5 * r % 25 != 0)
    return dict(quotient_matrices=len(Q), length5_anchored_subsets=len(sets), length2_distances=12, literal_autocorrelation_comparisons=12 * len(sets), telescoping_contradiction=True)
