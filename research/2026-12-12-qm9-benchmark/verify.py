import json, statistics, math
from pathlib import Path
P=Path(__file__).resolve().parent
for name, n, pairs, raw0, corr0 in [('formula',112,40747468,2.992831915790989,.5333262075657672),('size',221,151066864,2.8471545362067894,.8716587077657477)]:
    r=json.loads((P/(name+'.json')).read_text())['rows']
    assert len(r)==n and len({tuple(x[0]) for x in r})==n
    assert sum(x[2] for x in r)==pairs
    assert all(0<x[2]<=x[1]*(x[1]-1)//2 for x in r)
    raw=statistics.mean(x[3] for x in r); corr=statistics.mean(x[4] for x in r)
    assert math.isclose(raw,raw0,abs_tol=1e-9) and math.isclose(corr,corr0,abs_tol=1e-9)
    print(name, n, pairs, raw, corr, 100*(1-corr/raw))
