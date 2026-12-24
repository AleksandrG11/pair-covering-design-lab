"""Reproducible exact computation core; extracted from completed independent audit."""
import math,itertools
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter,defaultdict
import numpy as np
from numba import njit
K=8
V=55
P=(1<<61)-1
PRIMES=[p for p in range(2,200) if all(p%d for d in range(2,math.isqrt(p)+1))]


def parts(n, hi=55):
    if n == 0:
        yield ()
        return
    for a in range(min(n, hi), 1, -1):
        for b in parts(n - a, a):
            yield ((a,) + b)

@lru_cache(None)
def dets(a):
    u = [1, 7]
    for j in range(2, a + 1):
        u.append(7 * u[-1] - u[-2])
    u[-1] = 45 if a == 2 else u[a] - u[a - 2] + 2 * (-1) ** (a - 1)
    return u

def vp(x, p):
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return (n, x)

def hil(x, y, p):
    a, b = (vp(x.numerator, p), vp(x.denominator, p))
    c, d = (vp(y.numerator, p), vp(y.denominator, p))
    i = a[0] - b[0]
    j = c[0] - d[0]
    mod = 8 if p == 2 else p
    u = a[1] * pow(b[1], -1, mod) % mod
    v = c[1] * pow(d[1], -1, mod) % mod
    if p == 2:
        return ((u - 1) // 2 * ((v - 1) // 2) + i * ((v * v - 1) // 8) + j * ((u * u - 1) // 8)) % 2
    return (i * j * ((p - 1) // 2) + j * int(pow(u, (p - 1) // 2, p) == p - 1) + i * int(pow(v, (p - 1) // 2, p) == p - 1)) % 2

def form(a, p):
    D = dets(a)
    q = [F(D[i], D[i - 1]) for i in range(1, a + 1)]
    x = F(1)
    z = 0
    for y in q:
        z ^= hil(x, y, p)
        x *= y
    assert x == D[-1]
    return z

def gram_diag(B):
    M = [[F(1) for _ in range(sum(B))] for _ in range(sum(B))]
    j = 0
    for a in B:
        for i in range(a):
            M[j + i][j + i] += 7
            M[j + i][j + (i - 1) % a] += 1
            M[j + i][j + (i + 1) % a] += 1
        j += a
    out = []
    for i in range(len(M)):
        z = M[i][i]
        assert z > 0
        out.append(z)
        for j in range(i + 1, len(M)):
            for l in range(i + 1, len(M)):
                M[j][l] -= M[j][i] * M[i][l] / z
    return out

def spectral_replay(rows):
    H = {a: sum((form(a, p) << i for i, p in enumerate(PRIMES))) for a in range(2, V + 1)}
    pair = sum((hil(F(5), F(5), p) << i for i, p in enumerate(PRIMES)))
    for a in H:
        z = dets(a)[-1]
        d = 5 if a % 2 == 0 else 1
        assert z % d == 0 and math.isqrt(z // d) ** 2 == z // d
    checks = 0
    for B in ((55,), (5,) * 11, (5, 25, 25), (2, 2, 51), (3, 4, 5, 43), (2, 3, 5, 10, 10, 10, 15)):
        d = gram_diag(B)
        for i, p in enumerate(PRIMES):
            x = F(1)
            z = 0
            for y in d:
                z ^= hil(x, y, p)
                x *= y
            e = sum((a % 2 == 0 for a in B))
            q = pair if math.comb(e, 2) % 2 else 0
            for a in B:
                q ^= H[a]
            assert q >> i & 1 == z
            checks += 1
    C = Counter()
    remaining = []
    for r in rows:
        B = r['cycles']
        e = sum((a % 2 == 0 for a in B))
        D = math.prod((dets(a)[-1] for a in B)) * 64
        assert D % 9 == 0
        D //= 9
        if math.isqrt(D) ** 2 != D:
            status = 'excluded_determinant'
        else:
            q = pair if math.comb(e, 2) % 2 else 0
            for a in B:
                q ^= H[a]
            status = 'excluded_local_form_p' + str(PRIMES[(q & -q).bit_length() - 1]) if q else None
        if status is not None:
            assert r['disposition'] == status, (B, status, r['disposition'])
            C[status] += 1
        else:
            assert not r['disposition'].startswith(('excluded_determinant', 'excluded_local'))
            remaining.append(r)
    return (remaining, dict(status='passed', counts=dict(C), remaining=len(remaining), direct_full_gram_hilbert_comparisons=checks))

def opts(a, b):
    g = math.gcd(a, b)
    if a % g or b % g:
        raise AssertionError
    if a != g and b != g:
        return [0]
    hi = min(K, b, K * b // a)
    if a > b:
        hi = min(hi, 1)
    if b > a:
        hi = min(hi, b // a)
    return list(range(0, hi + 1, b // g))

def simple(B):
    assert min(B) >= 3
    for a, b in itertools.combinations(set(B), 2):
        if all((not (any(opts(a, c)) and any(opts(b, c))) for c in B)):
            return 'no_common_component'
    for a in set(B):
        q = {(0, 0)}
        for b in B:
            q = {(s + r, t + a * r * r // b) for s, t in q for r in opts(a, b) if s + r <= K and t + a * r * r // b <= K + a + 1}
        if (K, K + a + 1) not in q:
            return 'row_moment'
    if len(B) <= 5:
        rr = []
        for a in B:
            rr.append([x for x in itertools.product(*(opts(a, b) for b in B)) if sum(x) == K and sum((a * r * r // b for r, b in zip(x, B))) == K + a + 1])

        def rec(i, C):
            if i == len(B):
                return all((sum((B[l] * C[l][j] for l in range(len(B)))) == K * b for j, b in enumerate(B)))
            for r in rr[i]:
                if any((sum((F(x * y, b) for x, y, b in zip(r, q, B))) != 1 for q in C)):
                    continue
                if any((sum((B[l] * C[l][j] for l in range(i))) + B[i] * r[j] > K * b for j, b in enumerate(B))):
                    continue
                if rec(i + 1, C + [r]):
                    return True
            return False
        if not rec(0, []):
            return 'full_quotient'
    return None

@lru_cache(None)
def inverse(a):
    A = [1, 0]
    B = [0, 1]
    for j in range(1, a):
        A.append(-7 * A[j] - A[j - 1])
        B.append(-7 * B[j] - B[j - 1])
    u, v = (A[a] - 1, B[a])
    w, z = (7 + A[a - 1], 1 + B[a - 1])
    d = u * z - v * w
    x, y = (F(-v, d), F(u, d))
    q = [x * A[j] + y * B[j] for j in range(a)]
    assert all((7 * q[j] + q[(j - 1) % a] + q[(j + 1) % a] == int(j == 0) for j in range(a)))
    d = math.lcm(*(z.denominator for z in q))
    r = tuple((int(x * d) for x in q))
    assert sum(r) * 9 == d
    return (d, r)

@njit(nogil=True, cache=False)
def bank_walk(a, s, n, lo, S, q, r, goal, out, ix):
    if n == s:
        ix[0] += 1
        if q <= goal:
            out[ix[1]] = q
            ix[1] += 1
        return
    for x in range(lo, a - (s - n) + 1):
        v = q
        for j in range(n):
            v += r[x - S[j]]
        S[n] = x
        bank_walk(a, s, n + 1, x + 1, S, v, r, goal, out, ix)

def make_bank(j):
    a, s = j
    d, r = inverse(a)
    assert d * K * 4 < 2 ** 62
    if s == 0:
        return dict(a=a, s=s, den=d, count=1, values=[0])
    n = math.comb(a - 1, s - 1)
    out = np.empty(n, np.int64)
    S = np.zeros(s, np.int64)
    ix = np.zeros(2, np.int64)
    r2 = np.array([2 * x for x in r], np.int64)
    bank_walk(a, s, 1, 1, S, s * r[0], r2, d * 10 // 9, out, ix)
    assert ix[0] == n
    return dict(a=a, s=s, den=d, count=n, values=np.unique(out[:ix[1]]).tolist())

@njit(nogil=True, cache=False)
def target_walk(a, s, n, lo, S, q, r, T, out, ix, mask0):
    if n == s:
        ix[0] += 1
        j = np.searchsorted(T, q)
        if j < len(T) and T[j] == q:
            out[ix[1]] = mask0
            ix[1] += 1
        return
    for x in range(lo, a - (s - n) + 1):
        v = q
        for j in range(n):
            v = (v + r[x - S[j]]) % P
        S[n] = x
        target_walk(a, s, n + 1, x + 1, S, v, r, T, out, ix, mask0 | np.uint64(1) << np.uint64(x))

def targeted(j, T):
    a, s, prefix = j
    d, r = inverse(a)
    z = set(T)
    if s == 0:
        return dict(count=1, hits=[0] if 0 in z else [])
    S = np.zeros(s, np.int64)
    S[:len(prefix)] = prefix
    N = math.comb(a - prefix[-1] - 1, s - len(prefix))
    out = np.empty(N, np.uint64)
    ix = np.zeros(2, np.int64)
    q = (s * r[0] + 2 * sum((r[x - y] for x, y in itertools.combinations(prefix, 2)))) % P
    target_walk(a, s, len(prefix), prefix[-1] + 1, S, q, np.array([2 * x % P for x in r], np.int64), np.array(sorted({x % P for x in T}), np.int64), out, ix, np.uint64(sum((1 << x for x in prefix))))
    assert ix[0] == N
    hits = set()
    for m in out[:ix[1]]:
        S = [i for i in range(a) if int(m) >> i & 1]
        assert len(S) == s
        q = s * r[0] + 2 * sum((r[x - y] for x, y in itertools.combinations(S, 2)))
        if q in z:
            hits.add(q)
    return dict(count=N, hits=sorted(hits))

def controls():
    n = 0
    for a in range(2, 11):
        d, r = inverse(a)
        for s in range(min(a, K) + 1):
            v = {s * r[0] + 2 * sum((r[x - y] for x, y in itertools.combinations(S, 2))) for S in itertools.combinations(range(a), s)}
            z = make_bank((a, s))
            assert set(z['values']) == {x for x in v if x * 9 <= 10 * d}
            T = sorted(v | {x + 1 for x in v})
            w = targeted((a, s, [] if s == 0 else [0]), T)
            assert set(w['hits']) == v
            n += 1
    return dict(status='passed', literal_subset_comparisons=n)

def required(B, a, bank):
    d = inverse(a)[0]
    den = math.lcm(9, d, *(bank[b][0] for b in B if b != a))
    goal = den * 10 // 9
    rest = list(B)
    rest.remove(a)
    q = {0: {0}}
    for b in sorted(rest, key=lambda b: sum(map(len, bank[b][1].values()))):
        e, T = bank[b]
        z = defaultdict(set)
        for s, X in q.items():
            for t, Y in T.items():
                if s + t > K:
                    continue
                if len(X) * len(Y) > 20000000:
                    raise OverflowError('complement product')
                z[s + t].update((x + y * (den // e) for x in X for y in Y if x + y * (den // e) <= goal))
                if sum(map(len, z.values())) > 2000000:
                    raise OverflowError('complement states')
        q = z
    return {s: sorted({(goal - x) // (den // d) for x in q.get(K - s, ()) if (goal - x) % (den // d) == 0}) for s in range(min(a, K) + 1)}

def moment(a, S):
    if not S:
        return False
    target = a * K
    pair = a * (a + 1) // 2
    mask = (1 << pair + 1) - 1
    D = {0: 1}
    for _ in range(V):
        E = defaultdict(int)
        for w, b in D.items():
            for s in S:
                if w + s <= target:
                    E[w + s] |= b << s * (s - 1) // 2 & mask
        D = E
    return bool(D.get(target, 0) >> pair & 1)

def farkas(B, z):
    C = Counter(B)
    A = sorted(C)
    Y = dict(zip(z['names'], z['multipliers']))
    den = math.lcm(9, *(inverse(a)[0] for a in A))
    goal = den * 10 // 9
    target = {'columns': V}
    bank = {}
    for a in A:
        d, r = inverse(a)
        m = C[a]
        same = Y.get('same_length_cross_%d' % a, 0)
        local = {}
        for s in range(min(a, K) + 1):
            for U in itertools.combinations(range(a), s):
                h = [0] * (a // 2)
                q = s * r[0]
                for x, y in itertools.combinations(U, 2):
                    i = abs(x - y)
                    h[min(i, a - i) - 1] += 1
                    q += 2 * r[i]
                cost = sum(((Y['within_%d_%d' % (a, i + 1)] - same) * v for i, v in enumerate(h)))
                key = (s, q * (den // d))
                local[key] = min(local.get(key, cost), cost)
        D = {(0, 0): 0}
        for _ in range(m):
            N = {}
            for (s, q), c in D.items():
                for (t, w), e in local.items():
                    if s + t > K or q + w > goal:
                        continue
                    key = (s + t, q + w)
                    v = c + e
                    N[key] = min(N.get(key, v), v)
            D = N
        bank[a] = {(s, q): c + Y['selected_%d' % a] * s + same * s * (s - 1) // 2 for (s, q), c in D.items()}
        target['selected_%d' % a] = a * m * K
        for i in range(1, a // 2 + 1):
            target['within_%d_%d' % (a, i)] = m * (a // 2 if i * 2 == a else a) * (3 if a == 2 else 2 if i == 1 else 1)
        if m > 1:
            target['same_length_cross_%d' % a] = math.comb(m, 2) * a * a
    for a, b in itertools.combinations(A, 2):
        target['different_lengths_%d_%d' % (a, b)] = C[a] * a * C[b] * b
    assert set(target) == set(Y) and [target[x] for x in z['names']] == z['target']
    D = {(0, 0, ()): Y['columns']}
    for i, a in enumerate(A):
        N = {}
        for (s, q, W), c in D.items():
            for (t, w), e in bank[a].items():
                if s + t > K or q + w > goal:
                    continue
                v = c + e + sum((Y['different_lengths_%d_%d' % (b, a)] * u * t for b, u in zip(A[:i], W)))
                key = (s + t, q + w, W + (t,))
                N[key] = min(N.get(key, v), v)
        D = N
    lo = min((v for (s, q, _), v in D.items() if s == K and q == goal))
    dot = sum((Y[k] * v for k, v in target.items()))
    assert lo >= 0 and dot < 0
    return dict(cycles=B, min_slack=lo, negative_target=dot)
