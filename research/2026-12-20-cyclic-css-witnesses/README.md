# Cyclic CSS logical-witness verification (2026-12-20)

This note records four computationally verified constructions from an AI-assisted research workflow. The accompanying standalone Python script checks CSS commutation, binary ranks, nonzero logical classes and a deliberately corrupted witness.

| Physical qubits | Logical qubits | Verified logical witness weight | Number of fixtures |
|---:|---:|---:|---:|
| 434 | 16 | 18 | 2 |
| 730 | 18 | 18 | 2 |

Each fixture supplies explicit cyclic supports and an explicit witness. The results establish **an upper bound of 18** on distance, not a lower bound or an exact distance. The script was replayed on the research workstation on 2026-12-20 and produced all four expected lines. The same checker is available in [verify.py](verify.py).

## Reproduce

```sh
python verify.py
```

No third-party Python packages are needed.

## Scientific scope

These are transparent computational fixtures, not a claim of first discovery, priority, a record, competitive eligibility, peer review, or a new exact-distance quantum code. A separate lower-distance certificate and a comparison with existing code tables and literature are needed before making stronger claims. The four fixtures are not four independent breakthroughs.