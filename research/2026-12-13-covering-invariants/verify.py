"""Exact comparison of two explicit designs against Farahani v1.5.1.
Usage: python verify.py /path/to/covering-designs-v1.5.1.zip
The historical designs are not bundled here; get them from DOI 10.5281/zenodo.24793008.
"""
import collections
import hashlib
import itertools
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARCHIVE_SHA = "20e017f2a2c54f578c04729388bc2e29e962c13a4e0a62e24184912ca2a30493"

def require(ok, message):
    if not ok:
        raise ValueError(message)

def hist(xs):
    return {str(k): v for k, v in sorted(collections.Counter(xs).items())}

def profile(blocks, v, k):
    require(len(blocks) == 36, "wrong number of blocks")
    blocks = [tuple(sorted(b)) for b in blocks]
    require(len(set(blocks)) == 36, "duplicate block")
    require(all(len(b) == len(set(b)) == k and
                all(type(x) is int and 1 <= x <= v for x in b)
                for b in blocks), "invalid block")
    masks = [0] * v
    for j, b in enumerate(blocks):
        for x in b:
            masks[x - 1] |= 1 << j
    pairs = [(i, j) for i in range(v) for j in range(i+1, v)]
    counts = [(masks[i] & masks[j]).bit_count() for i, j in pairs]
    # Independent direct block-membership calculation.
    direct = collections.Counter(
        p for b in blocks for p in itertools.combinations(b, 2))
    require(all(n > 0 for n in counts), "uncovered pair")
    require(all(n == direct[i+1,j+1] for (i,j),n in zip(pairs,counts)),
            "pair counter disagreement")
    degrees = [m.bit_count() for m in masks]
    intersections = [len(set(a) & set(b))
                     for a,b in itertools.combinations(blocks,2)]
    sizes = list(collections.Counter(masks).values())
    require(sum(degrees) == 36*k and sum(sizes) == v, "degree/class sum")
    require(sum(counts) == 36*k*(k-1)//2, "pair multiplicity sum")
    require(sum(intersections) == sum(d*(d-1)//2 for d in degrees),
            "dual incidence sum")
    return dict(point_degrees=hist(degrees), pair_multiplicities=hist(counts),
                block_intersections=hist(intersections),
                incidence_twin_classes=hist(sizes),
                quotient_classes=len(sizes))

def check_archive(archive):
    require(hashlib.sha256(archive.read_bytes()).hexdigest() == ARCHIVE_SHA,
            "wrong archive or changed source")
    result = []
    with zipfile.ZipFile(archive) as z:
        for v,k in [(58,11),(63,12)]:
            names = [n for n in z.namelist()
                     if n.endswith(f"/records/C{v}_{k}_2_36blocks.txt")]
            require(len(names) == 1, "missing/ambiguous original record")
            prior = [list(map(int,line.split())) for line in
                     z.read(names[0]).splitlines() if line.strip()]
            ours = json.loads((ROOT/f"cover_{v}_{k}_36.json").read_text())["blocks"]
            a,b = profile(ours,v,k),profile(prior,v,k)
            require(a["quotient_classes"] != b["quotient_classes"],
                    "quotient invariant inconclusive")
            # A nontrivial relabeling and reverse block order preserve invariants.
            for original,expected in [(ours,a),(prior,b)]:
                relabeled = [[v+1-x for x in row] for row in original[::-1]]
                require(profile(relabeled,v,k) == expected,
                        "isomorphism positive control failed")
                malformed = [row[:] for row in original]
                malformed[0][0] = malformed[0][1]
                try:
                    profile(malformed,v,k)
                except ValueError:
                    pass
                else:
                    raise ValueError("invalid block accepted")
            result.append(dict(v=v,k=k,ours=a,prior=b))
    return result

if __name__ == "__main__":
    result = check_archive(Path(sys.argv[1]))
    expected = json.loads((ROOT/"results.json").read_text())["comparisons"]
    require(result == expected, "published report mismatch")
    print(json.dumps(result,indent=2))
    print("PASS: four coverings, two arithmetic methods, four relabeling controls, four malformed-block controls.")
