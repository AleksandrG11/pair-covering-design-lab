"""Upper bound d_h <= 2p: g=(N, yN), N=1+x+...+x^(p-1), is a nontrivial logical of weight 2p in the cover."""
import math, numpy as np
exec(open('check_qudit_dimensions.py').read().split('for p, ell')[0])
for p, ell, j, r in [(3,7,1,1),(3,7,1,2),(5,7,1,1),(7,11,1,1),(3,7,2,1),(11,13,1,1)]:
    m = ell**j; a = math.isqrt(m-1)
    if (2*a+1) % p == 0: a -= 1
    A = [(1,0,0),(-2,0,a),(1,1,-1)]; B = [(1,0,0),(1,1,1),(-2,0,a+1)]
    H = p**r*m; N = p*H
    def mul(P):
        M = np.zeros((N, N), np.int64)
        for u in range(p):
            for v in range(H):
                for c, i, j_ in P: M[((u+i)%p)*H+(v+j_)%H, u*H+v] += c
        return M % p
    MA, MB = mul(A), mul(B)
    g = np.zeros(2*N, np.int64)
    for u in range(p): g[u*H] = 1; g[N+u*H+1] = 1
    assert not ((MB @ g[:N] - MA @ g[N:]) % p).any(), "not a cycle"
    S = np.vstack([MA, MB])
    nontrivial = rank(np.column_stack([S, g]), p) == rank(S.copy(), p) + 1
    print(f"p={p} m={m} h={p**r}: weight {int((g!=0).sum())} = 2p, cycle True, not a stabilizer {nontrivial}")
