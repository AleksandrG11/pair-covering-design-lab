# Check of the structural facts on the published instances (P = 192, 384).
# Usage: python3 check_family.py <clone of kasaikenta/apm-pp-distance-extensions at 02401b9>
import json, sys, pathlib
repo = pathlib.Path(sys.argv[1])
rule = json.loads((repo / "data/rules/main.json").read_text())
S = rule["S"]; J, L = rule["J"], rule["L"]
assert (J, L, len(S), max(map(abs, S))) == (3, 8, 48, 4)
for t in range(200):
    P, D = 192 << t, 96 << (t // 2)
    assert D * D % P == 0
print("D^2 = 0 mod P for t < 200; J=3, L=8, 48 maps, max|s|=4")

def rank(rows):
    piv = {}
    for v in rows:
        while v:
            j = v.bit_length() - 1
            if j not in piv:
                piv[j] = v
                break
            v ^= piv[j]
    return len(piv)

for t in (0, 1):
    P, D = 192 << t, 96 << t // 2
    c = json.loads((repo / f"data/codes/apm-P{P}.json").read_text())
    a, b = c["a"], c["b"]
    assert c["P"] == P and a == [(1 + D * s) % P for s in S]
    H = []
    for start in (0, J):
        rows = []
        for j in range(J):
            for u in range(P):
                v = 0
                for l in range(L):
                    k = (start + j) * L + l
                    x = (1 - D * S[k]) * (u - b[k]) % P      # f_k^{-1}(u)
                    v ^= 1 << (L * x + l)
                rows.append(v)
        H.append(rows)
    assert all(bin(x & z).count("1") % 2 == 0 for x in H[0] for z in H[1])
    n = L * P
    k = n - rank(H[0]) - rank(H[1])
    assert k >= n // 4 and k == c["k"]
    print(f"P={P}: n={n}, k={k} >= n/4, H_X H_Z^T = 0")
