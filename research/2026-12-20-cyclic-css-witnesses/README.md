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

## Follow-up: completed computational distance exclusion

On HP, all eight X/Z-sector runs completed through weight 16. The sparse-check branch search found no nontrivial logical support of weight at most 16. Every column has weight three, so zero-syndrome supports have even weight; this excludes weight 17 as well. Together with the explicit weight-18 witnesses in verify.py, the internal computation supports distance 18 for all four fixtures, subject to independent review of the search argument and implementation.

| Fixture | n | k | X final nodes | Z final nodes |
|---:|---:|---:|---:|---:|
| 0 | 434 | 16 | 175655328 | 185884859 |
| 1 | 434 | 16 | 156852780 | 167012779 |
| 2 | 730 | 18 | 154138218 | 152889050 |
| 3 | 730 | 18 | 164555844 | 168594441 |

Final-stage total: 1,325,583,299 visited search nodes (not distinct codes). The algorithm anchors a nonempty minimum logical support by cyclic translation, branches on an outstanding odd check, partitions completions by their first selected available neighbor, and tests row-space membership at zero syndrome. If a proper nonempty subset of a minimum nontrivial logical has zero syndrome, either that subset or its complement would be a smaller nontrivial logical. Thus the early termination on a boundary is justified for a minimum-weight search. The search is time-bounded; only a completed exclusion is counted.

Reproduce with `python verify.py` followed by `python verify_lower_bound.py`. [Lower-bound verifier](verify_lower_bound.py), [recorded run](lower_bound_run.json). This is an AI-assisted computational result, not an externally certified record or a novelty claim; independent validation, comparison with existing constructions, and grant eligibility assessment remain necessary.

## Additional positive controls

The sparse branching method was checked against direct subset enumeration on 60 deliberately nontrivial X/Z-sector fixtures (cyclic lengths 6, 9, and 12; all have positive logical dimension). Every control yielded a short logical witness, and the two methods agreed in every case. This supplements, rather than replaces, review of the full-size exclusions. Run `python validate_positive_controls.py`; [recorded outputs](positive_controls.json). These are synthetic correctness controls, not 60 new codes or an independent peer review.
