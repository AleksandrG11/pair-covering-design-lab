"""Exact, standard-library-only triangular certificate verifier."""
import json, math
from pathlib import Path
def require(ok, msg):
    if not ok:
        raise ValueError(msg)
def verify(c):
    A,E,U=(c[n] for n in ("A","E","U"))
    n=10
    for M in (A,E,U):
        require(len(M)==n and all(len(r)==n and all(type(x) is int for x in r) for r in M), "matrix shape/type")
    symbols=list(range(1,n+1))
    require(all(sorted(r)==symbols for r in A) and all(sorted(r)==symbols for r in zip(*A)), "not Latin")
    require(all(E[i][j]==0 for i in range(n) for j in range(i+1,n)), "E not lower triangular")
    require(all(U[i][j]==0 for i in range(n) for j in range(i)), "U not upper triangular")
    require(all(sum(E[i][k]*A[k][j] for k in range(n))==U[i][j] for i in range(n) for j in range(n)), "E*A != U")
    e,u=(math.prod(M[i][i] for i in range(n)) for M in (E,U))
    require(e!=0 and u%e==0, "singular or inexact certificate")
    d=u//e
    require(e==int(c["det_E"]) and u==int(c["det_U"]) and d==int(c["determinant"])==36990043200,"determinant mismatch")
    return d
if __name__=="__main__":
    from copy import deepcopy
    c=json.loads((Path(__file__).parent/"certificate.json").read_text())
    print("Determinant:",verify(c))
    tests=[("A",0,0,6),("E",0,1,1),("U",1,0,1),("U",0,0,6),("E",0,0,0)]
    for name,i,j,v in tests:
        bad=deepcopy(c);bad[name][i][j]=v
        try:verify(bad)
        except ValueError:print("Tampered certificate rejected:",name,i,j)
        else:raise RuntimeError("Invalid certificate accepted")
    print("All checks passed.")
