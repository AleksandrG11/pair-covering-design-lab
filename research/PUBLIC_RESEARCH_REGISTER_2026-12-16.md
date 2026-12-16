# Public research inventory and recognition register — 16 December 2026

Inventory of all 26 immediate research directories in this repository, grouped into 18 editorial research families. An editorial family is not a count of verified discoveries. Related manuscripts, checkpoints and reproducibility packages are consolidated; conditional or negative results remain explicitly labelled. The QEC contribution is separately tracked below. The private lab inventory is outside this snapshot; neither completeness of the private collection nor peer review is claimed. Classification is based on repository documentation, not a full rerun of every experiment.

## Inventory

| Folder (public material) | Family | Claim / subject | Evidence type | Acceptance gate |
|---|---|---|---|---|
| [2026-12-11-coverings](2026-12-11-coverings/) | COV-A | Two explicit 36-block designs, known numerical bounds | Witnesses; compare inequivalence | Independent check of comparison and prior art |
| [2026-12-11-lower-bounds](2026-12-11-lower-bounds/) | COV-B | C(36,7,2)=33; C(49,8,2)≥45, conditional | Finite exclusion manuscript | Independent review of reductions |
| [2026-12-12-bathymetry-benchmark](2026-12-12-bathymetry-benchmark/) | BATH | Bathymetry interpolation | Retrospective aggregate benchmark | Withheld independent surveys |
| [2026-12-12-economic-intervals](2026-12-12-economic-intervals/) | ECON-I | WEO interval calibration | Retrospective benchmark | Prospective test and coverage uncertainty |
| [2026-12-12-ising-disorder](2026-12-12-ising-disorder/) | ISING-N | Finite-cylinder disorder | Numerical benchmark | Independent replay; no phase-transition claim |
| [2026-12-12-latin-quick-check](2026-12-12-latin-quick-check/) | LAT-10 | Exact determinant and CRT witness | Supplementary verifier | Same result as DOI and Hexagon |
| [2026-12-12-q12-final-sector](2026-12-12-q12-final-sector/) | LAT-10 | Eight fixed Gram candidates excluded | Supplementary search checkpoint | Completeness of global census |
| [2026-12-12-qm9-benchmark](2026-12-12-qm9-benchmark/) | QM9 | Relative molecular energy benchmark | Retrospective computed-reference benchmark | Stronger baselines and independent data |
| [2026-12-12-qmugs-budget](2026-12-12-qmugs-budget/) | QMUGS-B | Conformer allocation | Retrospective simulated budget | External validation |
| [2026-12-12-tess-vetting](2026-12-12-tess-vetting/) | TESS | TESS candidate vetting | Negative/diagnostic study | No new object discovery |
| [2026-12-13-covering-analytic-audit](2026-12-13-covering-analytic-audit/) | COV-B | 51-branch analytic replay | Supplementary verification | Same two mathematical claims |
| [2026-12-13-covering-invariants](2026-12-13-covering-invariants/) | COV-A | Twin quotient and pair multiplicity invariants | Supplementary comparison | Numerical covering bounds already known |
| [2026-12-13-ising-winding-analytic](2026-12-13-ising-winding-analytic/) | ISING-A | Winding coefficient inequalities | Analytical manuscript candidate | Proof and literature review |
| [2026-12-13-latin-alternating-cycle-obstruction](2026-12-13-latin-alternating-cycle-obstruction/) | LAT-CYCLE | Unit/weighted cycle and figure-eight obstruction | Analytical manuscript candidate | Review proof and novelty |
| [2026-12-13-latin-cost16-classification](2026-12-13-latin-cost16-classification/) | LAT-C16 | Cost-16 balanced Gram classification | Conditional computational classification | Completeness and external replay |
| [2026-12-13-latin-triangular-certificate](2026-12-13-latin-triangular-certificate/) | LAT-10 | Triangular determinant certificate | Supplementary verifier | Same order-10 witness |
| [2026-12-13-order192-gram-obstruction](2026-12-13-order192-gram-obstruction/) | LAT-C16 | Order-192 rational Gram examples | Focused section of cost-16 submission | Do not count twice for publication |
| [2026-12-13-population-grid-aggregation](2026-12-13-population-grid-aggregation/) | POP | Population-grid aggregation sensitivity | Retrospective descriptive study | Raw pipeline and external replication |
| [2026-12-13-q13-snapshot](2026-12-13-q13-snapshot/) | LAT-10 | 24 fixed candidates excluded | Supplementary search checkpoint | Not a complete sector inventory |
| [2026-12-13-q7-q9-receipt-audit](2026-12-13-q7-q9-receipt-audit/) | LAT-10 | Stored Q7–Q9 receipts | Supplementary integrity check | Not proof of complete enumeration |
| [2026-12-13-qmugs-composition-comparators](2026-12-13-qmugs-composition-comparators/) | QMUGS-C | Composition proxy and direct comparator audit | Mixed retrospective benchmark | No demonstrated superiority over direct regression |
| [2026-12-13-seismic-magnitude-marks](2026-12-13-seismic-magnitude-marks/) | SEISM | Conditional magnitude classification | Retrospective mixed benchmark | No warning or forecasting claim |
| [2026-12-13-weo-revision-decomposition](2026-12-13-weo-revision-decomposition/) | ECON-P | WEO revision decomposition | Negative diagnostic | Outlier/vintage audit |
| [2026-12-13-white-dwarf-pair-vetting](2026-12-13-white-dwarf-pair-vetting/) | WD | White-dwarf pair vetting | Two residual candidates | Crossmatch and independent confirmation |
| [2026-12-15-c55-review](2026-12-15-c55-review/) | COV-55 | C(55,8,2)≥56, conditional | Computational candidate | Structural reductions and priority review |

| [2026-12-16-latin-q0-q2-audit](2026-12-16-latin-q0-q2-audit/) | LAT-10 | q=0–3 exclusion, 4,683,446 checked representatives; tightened upper bound 37,141,975,255 | Supplementary exact verification | Independent human review; does not establish optimality or priority |

## Externally observable dissemination and verification

| Target | Evidence | State |
|---|---|---|
| LAT-10 | [MathWorld, Latin Square](https://mathworld.wolfram.com/LatinSquare.html), Determinants and bibliography; updated 15 Dec 2026 | Encyclopedic citation, not peer review |
| LAT-10 | [Hexagon 2612.01277v1](https://hexagonmath.org/2612.01277v1), [DOI](https://doi.org/10.5281/zenodo.25070622), [Delphi](https://delphi.science/r/hexagon/2612.01277) | Preprint, deposited DOI cited in paper, secondary indexing; live DOI statistics unverified |
| LAT-10 | [Lean proof](https://github.com/AleksandrG11/pair-covering-design-lab/blob/32601c0d815c10f1743f366a1a210fbba91aea25/formal/LatinDet10/LatinDet10.lean), [CI](https://github.com/AleksandrG11/pair-covering-design-lab/actions/runs/49041680912), [Comparator](https://github.com/AleksandrG11/pair-covering-design-lab/actions/runs/49085974097) | Successful machine check of finite witness only; not optimality or priority |
| LAT-10 | [Catalogue #1](https://github.com/icyklop/ai-math-catalogue/issues/1) | Pending external decision |
| COV-B | [Catalogue #2](https://github.com/icyklop/ai-math-catalogue/issues/2) | Pending external decision |
| COV-55 | [Catalogue #4](https://github.com/icyklop/ai-math-catalogue/issues/4) | Pending external decision |
| COV-A | [Hexagon v2](https://hexagonmath.org/2612.01382v2), [aiXiv:2612.04388](https://aixiv.online/abs/2612.04388), [review thread](https://github.com/AleksandrG11/pair-covering-design-lab/issues/1) | Public and indexed; no new block-count record; external comparison review pending |
| QEC (separate repository) | [PR #10944](https://github.com/unitaryfoundation/qldpc-challenge/pull/10944), [repair commit](https://github.com/AleksandrG11/qldpc-challenge/commit/7b7244f85d84f09a99255603b74f53f4b7a4f7da) | Open; four workflows action_required, no jobs listed. Witnessed upper bound 92, original solver lower bound 18, no exact distance claim |

## Next gates, in order

1. QEC maintainer action on official workflow runs. A reply attempt through the connected GitHub integration returned HTTP 403; no reply was posted.
2. LAT-10: standalone [formal repository](https://github.com/AleksandrG11/latin-det10-formal), [Palomar requirements](https://palomar-registry.org/how-to-submit). Root licence and final formalization.yaml are absent; obtain contributor's informed licence selection and complete accurate metadata before submission. No licence grant or registration made.
3. COV-B and COV-55: obtain external proof review and current catalogue comparison; do not repeat open catalogue submissions.
4. LAT-CYCLE and ISING-A: finish proof and prior-art review, package for formal or reproducible submission.
5. Empirical families: release complete data lineage, prespecified splits and baseline code before stronger claims.

Authorship must reflect actual personal contribution and AI assistance, particularly in academic and youth competition submissions. No prize, human peer review, or admission outcome is claimed.

**16 December independent audit update:** The exact q=0–3 replay is public with separate counts, modular arithmetic verification and a positive control. It is part of LAT-10, not a nineteenth family. For MathWorld, the freshly crawled search index still reports the named citation, while direct retrieval in this session returned the older August 10 snapshot; record this source-version discrepancy rather than claiming stable live access. QEC official acceptance remains unverified.
