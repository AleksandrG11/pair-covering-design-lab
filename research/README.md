# Al G. • Research index

The entries below link to reproducible material. The public notes are AI-assisted. External mathematical review is pending.

| Question | Current evidence | What remains open |
|---|---|---|
| [Positive-rate nilpotent lifts have bounded distance; d < 2^1670 for Kasai's main family](2026-12-24-nilpotent-lifts/) | Paper with proof and scripts | Independent review and peer review |
| [C(36,7,2)=33, C(49,8,2)>=45](2026-12-11-lower-bounds/) | Paper, exact certificates and checker (computer-assisted proof) | Independent review and peer review |
| [C(29,6,2)=30, C(41,7,2)=42, C(55,8,2)>=56](2026-12-24-covering-numbers/) | Paper with programs and certificates (computer-assisted proof; upper bounds by others) | Independent review and peer review |
| [Unbounded distance degradation in fixed-degree covers of quantum codes](2026-12-16-strict-ternary-bicycle-covers/) | [Consolidated preprint v0.3](https://doi.org/10.5281/zenodo.25308524): strict ternary theorem, generalized prime-field construction, exact-distance refinements and low-weight exclusion; fourteen finite parameter checks | Independent assessment of the analytic proofs and priority |
| [Are two 36-block designs just relabelings?](2026-12-11-coverings/comparison.md) | Pair counts distinguish both examples from Farahani v1.5.1 | How many inequivalent constructions exist? |
| [How large can a Latin determinant be?](https://doi.org/10.5281/zenodo.25070622) | An explicit order-ten square attains 36,990,043,200. [Eight further candidates ruled out](2026-12-12-q12-final-sector/) | Global maximum and completeness of the search |
| [Can we reconstruct missing seabed elevations?](2026-12-12-bathymetry-benchmark/) | Simulated gaps in gridded data | Validation against withheld independent surveys |
| [Can we predict molecular energy differences?](2026-12-12-qm9-benchmark/) | Aggregate errors against computed reference energies | Independent data and stronger comparison models |

[Open mathematical review thread](https://github.com/AleksandrG11/pair-covering-design-lab/issues/1)

## Further public research notes

| Research question | Evidence and limitations | Public discussion |
|---|---|---|
| Direction-dependent disorder in finite Ising cylinders | [278,528 numerical samples and plotted aggregates](2026-12-12-ising-disorder/); no thermodynamic-limit claim | [X](https://x.com/Aleksandrffi/status/2131783458137805267) |
| Do apparent TESS eclipses pass a stricter model comparison? | [1,728 targets, 80 initial passes, zero narrow-event passes](2026-12-12-tess-vetting/); selected cohort, no object discovery | [X](https://x.com/Aleksandrffi/status/2131785015369646556) |
| Do macroeconomic prediction intervals attain nominal coverage? | [18 historical configurations](2026-12-12-economic-intervals/); no prospective validation | [X](https://x.com/Aleksandrffi/status/2131785379216764946) |

## Additional verification and benchmark updates

- [Latin square: standalone exact verifier and CRT certificate](2026-12-12-latin-quick-check/) — reproducible with Python's standard library, including an invalid-matrix negative control. Not a new numerical bound.
- [QMugs: fixed-budget conformer benchmark](2026-12-12-qmugs-budget/) — 626,403 molecules in the feature dataset, two size-separated test cohorts; mixed improvements versus gap allocation, no independent external validation.

## External review and dissemination

- [Order-10 Latin-square witness: public catalogue suggestion](https://github.com/icyklop/ai-math-catalogue/issues/1), filed 12 December 2026; decision pending. This is not an independent endorsement.
- [Pinned Latin-square discussion on X](https://x.com/Aleksandrffi/status/2131780461806669929).
- [Covering lower-bound discussion on X](https://x.com/Aleksandrffi/status/2131781253099634999).

The two lower-bound targets are distinct mathematical claims within one manuscript. Two non-isomorphism comparisons concern specific previously published constructions, not new numerical covering bounds or proof that all earlier designs are inequivalent. The Q12 checkpoint is part of the Latin-square research, not a separate solved maximum problem. Repositories, DOI records and social posts are dissemination records rather than additional discoveries.

## 13 December 2026 verification update

- [Q13: 24 distinct fixed Gram candidates excluded](2026-12-13-q13-snapshot/), deduplicated from two overlapping snapshots; exact replay complete. Not a complete Q13 inventory or a global upper bound.
- [External catalogue suggestion #2](https://github.com/icyklop/ai-math-catalogue/issues/2) for both covering lower-bound candidates; pending, not endorsement.
- The Latin-square witness is still above the example recorded in OEIS A309985 as checked on 13 December 2026 (Belgrade). The latest Hexagon record and Zenodo deposit remain public. Publication does not establish independent expert validation.

## Supplementary mathematical certificate replays (13 December 2026)

- [Integer triangular determinant certificate](2026-12-13-latin-triangular-certificate/) — exact matrix multiplication and diagonal-product identity; five deliberately corrupted certificates rejected. This checks the same Latin witness, not a new bound.
- [Analytic covering audit](2026-12-13-covering-analytic-audit/) — all 51 exclusion branches replayed using a new Schur-complement formula and orthogonal-coordinate search; 155 certificates, 310 negative controls, 1,632 exact formula comparisons. [External catalogue update](https://github.com/icyklop/ai-math-catalogue/issues/2#issuecomment-7662146746). Independent expert review is still pending.

## Machine-checked Latin-square theorem (13 December 2026, Belgrade)

The theorem `LatinDet10.exists_latin_det` proves that a 10 × 10 integer matrix with entries in 1–10, injective rows and injective columns has determinant 36,990,043,200. [Immutable Lean source](https://github.com/AleksandrG11/pair-covering-design-lab/blob/32601c0d815c10f1743f366a1a210fbba91aea25/formal/LatinDet10/LatinDet10.lean) · [Successful CI build and axiom audit](https://github.com/AleksandrG11/pair-covering-design-lab/actions/runs/49041680912). Lean 4.36.0 and pinned Mathlib; 14 declarations audited, only `propext`, `Classical.choice`, `Quot.sound` allowed. This formally verifies the existing witness, not maximality or publication priority. Independent human review remains pending. Formalization produced with AI assistance.

## Comparator verification (13 December 2026)

The Latin determinant witness passed the separate Challenge/Solution comparison, including the permitted-axiom audit and all three kernels (Lean, NanoDa and con-ron). [Fixed source snapshot](https://github.com/AleksandrG11/pair-covering-design-lab/tree/43aa0af2b97618c7540e2056669a6c1782536a3c/formal/LatinDet10) · [successful Comparator log](https://github.com/AleksandrG11/pair-covering-design-lab/actions/runs/49085974097). The deliberate hole in Challenge is the specification; Solution is fully proved and uses only the three permitted axioms. This is a technical prerequisite for Palomar, not registration or peer review. The repository licence has not been changed.

## Additional machine-checked covering witnesses and Q7–Q9 audit

- [CoveringWitnesses.lean](https://github.com/AleksandrG11/pair-covering-design-lab/blob/ac8148f35f7bcf701368bfba0723ea2d1e40e321/formal/LatinDet10/CoveringWitnesses.lean) proves existence of the two published 36-block constructions on 58 and 63 points, including block size, distinctness within each block, and coverage of every pair. [Successful Lean build and axiom audit](https://github.com/AleksandrG11/pair-covering-design-lab/actions/runs/49086725043): nine declarations audited, only standard axioms. The numerical upper bounds are already known; neither optimality nor non-isomorphism is formalized in these two theorems.
- [Q7–Q9 receipt audit](2026-12-13-q7-q9-receipt-audit/): complete stored inventory of 427,494 classes and 643,688,947 labelled checks; zero remaining candidates and held cases in those sectors. This additional integrity check is not a proof of exhaustive canonical census or the global maximum.
- [Standalone Latin determinant project](https://github.com/AleksandrG11/latin-det10-formal) passed its own [three-kernel verification](https://github.com/AleksandrG11/latin-det10-formal/actions/runs/49086435722). Palomar registration is pending a licence and complete metadata.

## Further structural invariants of the covering examples

[Exact comparison and verifier](2026-12-13-covering-invariants/) against Farahani v1.5.1 (DOI 10.5281/zenodo.24793008). Incidence-twin quotient class counts differ: 40 versus 38 on 58 points, and 44 versus 45 on 63 points. Four block lists verified by two methods, with four relabeling and four malformed-block controls; both normal and optimized Python passed. These are further invariants of the same two comparisons, not additional new bounds. The original design records are CC BY 4.0 (Hossein Farahani), as stated in the archive's LICENSE. A separate Lean formalization of block-family non-isomorphism is under compilation; no formal acceptance is claimed yet.

## Distinct new research results (13 December 2026)

- [Order-192 rational Gram obstruction](2026-12-13-order192-gram-obstruction/): two explicit positive-definite Gram candidates have square integer determinants but Hasse invariant −1 at 23, excluding rational AAᵀ representations. Includes exact replay. The full low-cost classification and general cost bound are not claimed proven. Not another publication of the order-ten witness.
- [Population-grid aggregation sensitivity](2026-12-13-population-grid-aggregation/): 48 configurations across four Germany/Switzerland time cohorts, with exact-baseline-count stratified permutations. New population geography study, separate from bathymetry. Aggregate results only; full external reproduction and novelty review pending.

These two entries are distinct from earlier research questions. Each is a single public record; future evidence should update that record rather than be counted as a new discovery. Neither has received independent peer review.

- [Conditional seismic magnitude classification](2026-12-13-seismic-magnitude-marks/): 188,934 catalogued events, nine configurations, separate temporal tests; small mixed gains over an online regional baseline. New geophysics note, not a warning model or a verified discovery. External reproduction and novelty review pending.

- [General cost-16 balanced Gram classification](2026-12-13-latin-cost16-classification/): two local algorithms agree on 20,757 spectral profiles; 29 conditional determinant upper bounds for other Latin-square orders; exact portable replay tested at cost 8. Distinct general classification, not a new count of the order-ten or order-192 results. External priority and independent review pending.

- [White-dwarf pair catalogue vetting](2026-12-13-white-dwarf-pair-vetting/): 125 selected pairs, 123 matched in published Heyl/El-Badry catalogues, two unmatched robust candidates. All 125 exact IDs and sensitivity scores released with executable crossmatching code. Not a discovery or binding claim; distinct from prior TESS work.

- [Alternating-cycle Gram obstruction at arbitrary cost](2026-12-13-latin-alternating-cycle-obstruction/): general proof excluding nonempty unit-weight degree-two supports for even integral nonsquare Gram mean; 480 exact cycle-partition controls. Distinct structural theorem, not a new finite census.
- [Analytical winding coefficients in correlated-disorder Ising cylinders](2026-12-13-ising-winding-analytic/): strict leading and first-correction inequalities for the specified Markov generator, third-coefficient weak-correlation threshold and 39 exact arithmetic checks. No finite-temperature universality or priority claim.

- [QMugs composition-proxy transfer and direct comparator audit](2026-12-13-qmugs-composition-comparators/): 32,424 and 31,414 test molecules across two retrospective splits; pair correction improves raw ranking but does not establish superiority over direct regression; full aggregate trial evidence.
- [WEO point-forecast revision decomposition](2026-12-13-weo-revision-decomposition/): nine configurations, two scoring references; primary GDP diagnostic worsens MAE, no deployment or universal claim. Distinct from interval calibration.

## Submission readiness

[Deduplicated submission register and pinned manuscript preflight results](SUBMISSION_STATUS_2026-12-13.md). Nine public manuscripts passed the certXiv TCB-3 text/reference audit; eight extracted identifiers resolved. This is not publication, peer review or a successful proof replay by certXiv.

## External indexing and encyclopedic citation — 16 December 2026

- **Wolfram MathWorld:** [Latin Square, Determinants section](https://mathworld.wolfram.com/LatinSquare.html), page version dated 15 December 2026, names Gaifi (2026), reports the order-10 witness and the Gram upper bound, and lists the [Hexagon paper](https://hexagonmath.org/2612.01277v1) in its references. Checked 16 December in the newly indexed full text; an older cached August version lacks the entry. This is an encyclopedic citation, not a journal referee verdict, proof of originality, or award.
- **Delphi Science:** [indexed Latin determinant paper](https://delphi.science/r/hexagon/2612.01277); an indexed copy, not independent validation.
- **aiXiv:** [indexed pair-covering paper, aiXiv:2612.04388](https://aixiv.online/abs/2612.04388), indexed 13 December. Its abstract refers to an archived 37-block benchmark; the project's [comparison](2026-12-11-coverings/comparison.md) documents the earlier 36-block constructions, so no numerical record is claimed.
- **QEC Challenge:** [PR #10944](https://github.com/unitaryfoundation/qldpc-challenge/pull/10944) now points to the certificate repair commit `7b7244f85d84f09a99255603b74f53f4b7a4f7da`. Four Actions workflows on that commit report `action_required`; no jobs were listed. This is an external workflow gate, not a successful or failed mathematical replay. Maintainer action may be needed.

## 20 December 2026 verification update

- [Four cyclic CSS logical-witness fixtures](2026-12-20-cyclic-css-witnesses/) — two 434-qubit and two 730-qubit constructions, each with a verified nontrivial logical witness of weight 18. This establishes an upper bound only; novelty, exact distance, and external review remain open.
