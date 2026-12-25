"""Finite sanity check of the dimension claims k=2 (base) and k=4 (cover). Python 3 + NumPy."""
import math, numpy as np
def rank(M, p):
    M = M % p; r = 0
    for c in range(M.shape[1]):
        nz = np.nonzero(M[r:, c])[0]
        if not len(nz): continue
        i = r + nz[0]; M[[r, i]] = M[[i, r]]; M[r] = M[r] * pow(int(M[r, c]), -1, p) % p
        rows = r + 1 + np.nonzero(M[r+1:, c])[0]
        M[rows] = (M[rows] - M[rows, c:c+1] * M[r]) % p; r += 1
        if r == M.shape[0]: break
    return r
def params(p, m_cover, A, B):
    N = p * m_cover
    def mat(P, star=False):
        M = np.zeros((N, N), np.int64)
        for u in range(p):
            for v in range(m_cover):
                for c, (i, j) in P:
                    s = -1 if star else 1
                    M[u*m_cover+v, ((u+s*i) % p)*m_cover + (v+s*j) % m_cover] += c
        return M % p
    HX = np.hstack([mat(A), mat(B)]); HZ = np.hstack([mat(B, True), -mat(A, True)]) % p
    assert not (HX @ HZ.T % p).any()
    return 2*N, 2*N - rank(HX.copy(), p) - rank(HZ.copy(), p)
for p, ell, j, r in [(3,7,1,1), (3,7,1,2), (5,7,1,1), (7,11,1,1), (3,7,2,1), (11,13,1,1)]:
    m = ell**j; a = math.isqrt(m-1)
    if (2*a+1) % p == 0: a -= 1
    A = [(1,(0,0)), (-2,(0,a)), (1,(1,-1))]; B = [(1,(0,0)), (1,(1,1)), (-2,(0,a+1))]
    base = params(p, m, A, B); cover = params(p, p**r*m, A, B)
    print(f"p={p} m={m} h={p**r} a={a}: base [[n={base[0]}, k={base[1]}]]  cover [[n={cover[0]}, k={cover[1]}]]")
