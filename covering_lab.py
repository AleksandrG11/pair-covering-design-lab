"""Small reproducible lab for pair-covering designs; no solver or record claims."""
from itertools import combinations
from math import comb
import argparse
import json

def validate_parameters(v, k):
    if not isinstance(v, int) or not isinstance(k, int) or not 2 <= k <= v:
        raise ValueError("require integers 2 <= k <= v")

def verify(v, k, blocks):
    validate_parameters(v, k)
    remaining = set(combinations(range(1, v + 1), 2))
    seen = set()
    for block in blocks:
        b = tuple(block)
        if len(b) != k or any(type(x) is not int or not 1 <= x <= v for x in b) or len(set(b)) != k:
            raise ValueError("each block must contain k distinct integers in 1..v")
        b = tuple(sorted(b))
        if b in seen:
            raise ValueError("duplicate block")
        seen.add(b)
        remaining.difference_update(combinations(b, 2))
    return {"v": v, "k": k, "blocks": len(seen), "total_pairs": comb(v, 2),
            "uncovered_pairs": [list(p) for p in sorted(remaining)], "complete": not remaining}

def ceildiv(a, b):
    return (a + b - 1) // b

def lower_bound(v, k):
    validate_parameters(v, k)
    return max(ceildiv(comb(v, 2), comb(k, 2)), ceildiv(v * ceildiv(v - 1, k - 1), k))

def greedy(v, k, max_candidates=100000):
    validate_parameters(v, k)
    if comb(v, k) > max_candidates:
        raise ValueError("candidate limit exceeded; this exhaustive baseline is for small instances")
    missing = set(combinations(range(1, v + 1), 2))
    candidates = [(b, frozenset(combinations(b, 2))) for b in combinations(range(1, v + 1), k)]
    result = []
    while missing:
        b, pairs = max(candidates, key=lambda item: len(item[1] & missing))
        if not (pairs & missing):
            raise RuntimeError("internal coverage failure")
        result.append(list(b))
        missing.difference_update(pairs)
    report = verify(v, k, result)
    if not report["complete"]:
        raise RuntimeError("verification failed")
    return {"lower_bound": lower_bound(v, k), "design": result, **report}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="mode", required=True)
    for mode in ("greedy", "verify"):
        s = sub.add_parser(mode)
        s.add_argument("v", type=int)
        s.add_argument("k", type=int)
        if mode == "verify":
            s.add_argument("file", help="JSON array of blocks")
    a = p.parse_args()
    try:
        if a.mode == "greedy":
            report = greedy(a.v, a.k)
        else:
            with open(a.file, encoding="utf-8") as f:
                report = verify(a.v, a.k, json.load(f))
        print(json.dumps(report, indent=2))
        return 0 if report["complete"] else 1
    except (ValueError, TypeError, OSError) as exc:
        p.error(str(exc))

if __name__ == "__main__":
    raise SystemExit(main())
