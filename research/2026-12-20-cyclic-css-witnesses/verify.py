"""Four cyclic CSS logical-witness verification fixtures (20 Dec 2026).

AI-assisted computational research note. This verifies constructed dimensions
and upper bounds d <= 18 for four parameter instances; it does NOT prove
d = 18, establish priority, imply a quantum hardware run, or claim a record.
The constructions use the standard bicycle chain over GF(2)[x]/(x^q-1).
No third-party data or dependencies. Run: python verify.py
"""
CASES = [
 (217,16,[0,1,12],[0,8,96],[0,8,16,71,96,112,121,145,192,200],[120,129,130,131,141,143,144,155]),
 (217,16,[0,1,12],[0,10,149],[0,10,11,68,79,100,136],[20,78,89,100,110,111,122,134,135,147,148]),
 (365,18,[0,1,9],[0,2,310],[0,2,4,6,55,63,127,200,255,257,310,314],[55,56,63,127,128,136]),
 (365,18,[0,1,9],[0,18,75],[0,18,36,54,75,111,150,168,225,289,290,362],[6,289,298,299,362,363]),
]

def basis(rows):
    pivots = {}
    for value in rows:
        while value:
            p = value.bit_length()-1
            if p in pivots:
                value ^= pivots[p]
            else:
                pivots[p] = value
                break
    return pivots

def verify(case):
    q,k,A,B,U,V = case
    def shift(S,t):
        return sum(1 << ((j+t)%q) for j in S)
    for S in (A,B,U,V):
        assert len(S)==len(set(S)) and all(0<=j<q for j in S)
    boundary = [shift(A,t) | (shift(B,t)<<q) for t in range(q)]
    def syndrome(v):
        result = 0
        for t in range(q):
            if v>>t&1:
                result ^= shift(B,t)
            if v>>(q+t)&1:
                result ^= shift(A,t)
        return result
    assert all(syndrome(v)==0 for v in boundary)
    b = basis(boundary)
    r1 = len(basis([shift(B,t) for t in range(q)] +
                   [shift(A,t) for t in range(q)]))
    assert 2*q-r1-len(b)==k
    w = shift(U,0) | (shift(V,0)<<q)
    assert syndrome(w)==0 and w.bit_count()==18
    remainder=w
    for pivot in sorted(b,reverse=True):
        if remainder>>pivot&1:
            remainder ^= b[pivot]
    assert remainder != 0
    # Single-bit corruption must break syndrome consistency (nonzero column).
    assert syndrome(w^1) != 0
    return 2*q,k,w.bit_count()

if __name__ == "__main__":
    for case in CASES:
        n,k,upper=verify(case)
        print(f"n={n} k={k} logical_weight={upper}; upper witness only")
