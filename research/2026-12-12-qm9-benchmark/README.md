# QM9-G4MP2 relative-energy benchmark — aggregate evidence

Retrospective computational benchmark, 12 December 2026. Target: G4MP2 computed energies, not experimental energies. Formula-centered sparse ridge correction of CCSD(T)/6-31g(d) energies using molecular graph count features. Alpha selected on a separate validation partition; formula-disjoint and heavy-atom-count-disjoint tests use the same dataset and partially overlapping test populations. Every unordered within-formula pair with reference energy separation >=1 kcal/mol was enumerated. Error is the absolute error of the predicted energy difference; average within each formula, then average equally across eligible formulas.

| Split | Eligible formulas | Pairs | Raw MAE (kcal/mol) | Corrected MAE | Reduction |
|---|---:|---:|---:|---:|---:|
| Formula |112|40747468|2.992832|0.533326|82.179881%|
| Size |221|151066864|2.847155|0.871659|69.384918%|

Run `python verify.py` to reproduce the reported aggregates from formula.json and size.json. The underlying prediction pipeline and reference dataset are not reproduced by this checker. Per-formula MAEs are rounded to 10 decimal places. Delta learning is established (Ramakrishnan et al., https://doi.org/10.1021/acs.jctc.5b00099). Data: https://doi.org/10.6084/m9.figshare.c.4351631.v1. No independent external validation, state-of-the-art claim, or peer review. Project search, code and exposition involved AI assistance; submitting contributor: Aleksandr Gaifi.
