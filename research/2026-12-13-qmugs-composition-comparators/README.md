# QMugs conformer ranking: composition-disjoint proxy tests and stronger comparator audit

13 December 2026. Al G. (ORCID 0009-0005-1975-9900). AI-assisted retrospective research note. No peer review or historical priority established.

## Objective

This study tests transfer of relative conformer energy corrections, with new grouping restrictions and stronger comparators. It is related to, but addresses a different question than, the previous fixed-budget allocation study. Does a pairwise antisymmetric residual model outperform raw GFN2 energies and a direct residual model on larger held-out molecules? Does the observed improvement survive composition-proxy grouping? The results are mixed and do not establish superiority over direct regression.

## Data and methods

Source: [QMugs](https://doi.org/10.1038/s41597-022-01390-7), public [summary-table mirror](https://huggingface.co/datasets/JuIm/QMugs_Summary). Frozen source SHA-256 b6d7b54fa4d290ceace81c644f20b2ddfd68c21ecb1f4b5c00e8913cd608bcfd; derived feature bank SHA-256 f1c91da130c98f78ccd0da0871a411a606aeadea6fc368dc779456a946125a0d. The mirror has not been independently matched byte-for-byte to the original ETH distribution. Retain complete three-conformer groups with finite features and consistent molecule metadata, excluding rows marked with significant negative wavenumbers or nonunique SMILES. Energy differences and regrets are in kcal/mol (627.5094740631 kcal/mol per hartree).

Composition-metadata grouping uses the six integer metadata values (heavy atoms, heteroatoms, rotatable bonds, rings, hydrogen-bond acceptors and donors), hash group into train/validation/test, and impose training size ≤30 heavy atoms, validation 21–34, test ≥35. Identical SMILES do not cross partitions. The comparator audit reused the earlier fixed split: 37,568 fitted molecules, 80,185 validation, 32,424 test. It exactly reproduced the earlier raw and pairwise results. Direct regression selected among 48 combinations of linear/nonlinear/interaction bases, ridge penalty, shrinkage by validation mean regret only. Pair model predicts antisymmetric residual differences and projects the three pair predictions to zero-sum conformer energies. Direct model predicts centered residual energies instead. Features are GFN2-only, scaled and clipped on training data; computational DFT energies are labels.

The second split groups by atom counts, heavy-atom counts, molecular mass rounded to 0.01 and GFN2 atomic reference energy rounded to 0.001. This is an atomic-composition proxy, not a decoded molecular formula or scaffold. Hash partitioning by SHA-256 last byte modulo 10 and the same size restrictions gives 211,470 eligible training, 78,412 validation, 31,414 test molecules; 42,268/15,949/14,521 disjoint proxy groups. Both training-domain candidates use equal sample size 39,467. All 24 model/shrinkage trials are selected by validation regret. The chosen model is broad-domain interaction ridge with alpha=10000 and shrinkage=1.

Mean regret is the DFT energy of the predicted best conformer minus the minimum DFT energy among its three candidates. Ranking accuracy considers only true pair differences of magnitude ≥1 kcal/mol.

## Main results

| Split | Method | Test molecules | Pair MAE | Ranking accuracy | Mean regret | Regret >1 kcal/mol |
|---|---|---:|---:|---:|---:|---:|
| Composition metadata split | Raw GFN2 | 32424 | 2.435853 | 89.481% | 0.414896 | 12.472% |
| Composition metadata split | Pairwise correction | 32424 | 2.126142 | 90.416% | 0.366374 | 11.374% |
| Composition metadata split | Direct residual regression | 32424 | 2.122858 | 90.500% | 0.366567 | 11.356% |
| Atomic-energy proxy split | Raw GFN2 | 31414 | 2.426938 | 89.344% | 0.420327 | 12.755% |
| Atomic-energy proxy split | Pairwise correction | 31414 | 2.117765 | 90.282% | 0.373801 | 11.692% |

On the first split, pairwise improvement over raw mean regret is 11.69%. The direct model has nearly identical mean regret, and slightly lower pair MAE. The paired group-bootstrap difference (direct minus pair regret) is 0.000192 kcal/mol, nominal 95% interval [-0.007089, 0.007413]. The interval includes zero. This is evidence against claiming a meaningful pairwise advantage over direct regression on this cohort, not proof of equivalence.

On the atomic-reference proxy split, improvement over raw mean regret is 11.07%, absolute 0.046526 kcal/mol, descriptive proxy-group bootstrap interval [0.036204, 0.056707]. The same dataset and previously explored model family are used, so this is an additional retrospective split rather than independent prospective replication.

## Physical-feature ablation

In a separate validation-selected direct-model ablation on the first cohort:

| Feature configuration | Mean regret | Reduction from raw |
|---|---:|---:|
| energy_only | 0.414896 | 0.000% |
| all | 0.376925 | 9.152% |
| without_thermal | 0.384128 | 7.416% |
| without_geometry_dipole | 0.383092 | 7.665% |
| without_orbital | 0.395914 | 4.575% |
| without_dispersion_polarizability | 0.372084 | 10.319% |
| energy_plus_thermal | 0.398657 | 3.914% |
| energy_plus_geometry_dipole | 0.402777 | 2.921% |
| energy_plus_orbital | 0.398097 | 4.049% |
| energy_plus_dispersion_polarizability | 0.420868 | -1.439% |

Removing orbital features increases regret by 0.018989, with a nominal group-bootstrap interval [0.012129, 0.026095]. Other removal contrasts include zero. Multiple exploratory contrasts, no multiplicity adjustment, no claim of a causal mechanism.

## Data availability and limitations

The companion aggregate JSON contains all stored validation trials, selected models, test scores and ablation contrasts from the three completed runs. Aggregate arithmetic checks do not reproduce model fitting. Raw feature bank and end-to-end training code are not included in this public release; full external reproduction is pending. Computational DFT labels are not experimental measurements. No scaffold-disjoint guarantee, measured DFT time savings, or broad chemical generalization is established. The prior fixed-budget study remains a separate linked record; this note does not count multiple model comparisons as separate discoveries.
