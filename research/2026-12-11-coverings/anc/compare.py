"""Run python3 anc/compare.py /path/to/covering-designs-v1.5.1.zip"""
import hashlib, itertools, json, sys, zipfile
from collections import Counter
from pathlib import Path

def histogram(blocks, v, k):
    points = set(range(1, v+1))
    if len(blocks) != 36 or len(set(map(frozenset, blocks))) != 36:
        raise ValueError("Expected 36 distinct blocks")
    counts = Counter()
    for block in blocks:
        if len(block) != k or len(set(block)) != k or not set(block) <= points:
            raise ValueError("Invalid block")
        counts.update(itertools.combinations(sorted(block), 2))
    if len(counts) != v*(v-1)//2:
        raise ValueError("Uncovered pair")
    return Counter(counts.values())

if __name__ == "__main__":
    archive = Path(sys.argv[1])
    if hashlib.sha256(archive.read_bytes()).hexdigest() != "20e017f2a2c54f578c04729388bc2e29e962c13a4e0a62e24184912ca2a30493":
        raise ValueError("Use the v1.5.1 ZIP from Zenodo record 24793008")
    with zipfile.ZipFile(archive) as z:
        for v,k in [(58,11),(63,12)]:
            file, = [p for p in z.namelist() if p.endswith(f"/records/C{v}_{k}_2_36blocks.txt")]
            prior = [list(map(int,line.split())) for line in z.read(file).splitlines() if line.strip()]
            here = json.loads(Path(__file__).with_name(f"cover_{v}_{k}_36.json").read_text())["blocks"]
            a,b = histogram(here,v,k), histogram(prior,v,k)
            print(v, "this note", sorted(a.items()), "Farahani", sorted(b.items()))
            print("Non-isomorphic" if a != b else "Inconclusive")
