# How much local population decline survives spatial aggregation? A conditional-null sensitivity study

13 December 2026. Submitting contributor: Aleksandr Gaifi. AI-assisted exploratory computational note, not peer-reviewed.

## Research question

Population losses and gains cancel when cells are aggregated. Is the observed retention of gross local decline different from that expected if changes were shuffled within spatial strata and exactly matching baseline counts? This note concerns census population grids, not the previously released bathymetry experiments.

## Method

Use matched 100 m cells with observed population in both years and counts at least 20 or 50 in both years. For change d_i=Q_i−P_i, fine gross loss is sum(max(−d_i,0)). At 1 km aggregation, calculate sum(max(−sum(d_i within block),0)) divided by fine gross loss. Use two aggregation origins (0,0) and (5,5) 100 m cells. For each 5, 10 or 20 km stratum, permute changes only among cells with identical initial population count; this preserves the admitted final counts, total change and gross loss. Run 64 permutations for each threshold and stratum, using seed 20261213+j+region*1000+threshold*10000+start_year, where region is in 100 m cells and j=0,…,63. Excess = observed retention − median null retention. Upper-tail empirical probability = (1+number of null retentions ≥ observed)/65. The two offsets share permutations, and settings and periods are correlated.

## Results

| Country | Period | Positive excess | Excess range (percentage points) | Smallest possible upper-tail value (1/65) |
|---|---|---:|---:|---:|
| DE | 2011–2022 | 12/12 | 1.926 to 5.520 | 12/12 |
| CH | 2011–2022 | 12/12 | 0.075 to 0.821 | 2/12 |
| CH | 2010–2017 | 3/12 | -0.492 to 0.393 | 0/12 |
| CH | 2018–2025 | 0/12 | -1.467 to -0.200 | 0/12 |

Germany's matched-cell cohort shows consistently positive excess across all 12 sensitivity settings; Switzerland's results vary by period, including uniformly negative excess for 2018–2025. This is descriptive evidence of sensitivity to spatial organization in the admitted cells. It is not a claim about national population loss, migration, causal mechanisms or statistical significance after multiple comparisons.

## All 48 configurations

### DE 2011–2022

Source-file SHA-256 values: `a18c13463ca35c482730b60b13314fa465109ac38e89b3edb1c28e7218351288`, `1a8428d31eab264c8717bfdcbf40fbd66c217edb2e2a98d0e67741bd8a1a941a`.

| Minimum count | Stratum km | Offset (100m cells) | Cells | Fine gross loss | Observed retention | Null median | Excess (pp) | Tail |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 20 | 5 | 0,0 | 1135736 | 5101113 | 0.338773 | 0.319514 | 1.926 | 0.015385 |
| 20 | 5 | 5,5 | 1135736 | 5101113 | 0.338378 | 0.316581 | 2.180 | 0.015385 |
| 20 | 10 | 0,0 | 1135736 | 5101113 | 0.338773 | 0.310229 | 2.854 | 0.015385 |
| 20 | 10 | 5,5 | 1135736 | 5101113 | 0.338378 | 0.308513 | 2.987 | 0.015385 |
| 20 | 20 | 0,0 | 1135736 | 5101113 | 0.338773 | 0.301607 | 3.717 | 0.015385 |
| 20 | 20 | 5,5 | 1135736 | 5101113 | 0.338378 | 0.300722 | 3.766 | 0.015385 |
| 50 | 5 | 0,0 | 345022 | 2322085 | 0.379027 | 0.354503 | 2.452 | 0.015385 |
| 50 | 5 | 5,5 | 345022 | 2322085 | 0.378438 | 0.351319 | 2.712 | 0.015385 |
| 50 | 10 | 0,0 | 345022 | 2322085 | 0.379027 | 0.338433 | 4.059 | 0.015385 |
| 50 | 10 | 5,5 | 345022 | 2322085 | 0.378438 | 0.336274 | 4.216 | 0.015385 |
| 50 | 20 | 0,0 | 345022 | 2322085 | 0.379027 | 0.324583 | 5.444 | 0.015385 |
| 50 | 20 | 5,5 | 345022 | 2322085 | 0.378438 | 0.323240 | 5.520 | 0.015385 |

### CH 2011–2022

Source-file SHA-256 values: `6383dc771e168785c216788889b64a3183268d448d9dcfcaa7482fb5183db92d`, `f13c057cba16e89d9575f9d0f1f6b87ccc7ac9cd2497641d2e7318e0e9570414`.

| Minimum count | Stratum km | Offset (100m cells) | Cells | Fine gross loss | Observed retention | Null median | Excess (pp) | Tail |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 20 | 5 | 0,0 | 104409 | 449227 | 0.152444 | 0.150527 | 0.192 | 0.169231 |
| 20 | 5 | 5,5 | 104409 | 449227 | 0.153795 | 0.148009 | 0.579 | 0.015385 |
| 20 | 10 | 0,0 | 104409 | 449227 | 0.152444 | 0.150179 | 0.227 | 0.138462 |
| 20 | 10 | 5,5 | 104409 | 449227 | 0.153795 | 0.148175 | 0.562 | 0.015385 |
| 20 | 20 | 0,0 | 104409 | 449227 | 0.152444 | 0.149410 | 0.303 | 0.153846 |
| 20 | 20 | 5,5 | 104409 | 449227 | 0.153795 | 0.148364 | 0.543 | 0.061538 |
| 50 | 5 | 0,0 | 37668 | 239447 | 0.230360 | 0.229608 | 0.075 | 0.446154 |
| 50 | 5 | 5,5 | 37668 | 239447 | 0.234933 | 0.232104 | 0.283 | 0.200000 |
| 50 | 10 | 0,0 | 37668 | 239447 | 0.230360 | 0.227900 | 0.246 | 0.369231 |
| 50 | 10 | 5,5 | 37668 | 239447 | 0.234933 | 0.227865 | 0.707 | 0.046154 |
| 50 | 20 | 0,0 | 37668 | 239447 | 0.230360 | 0.225839 | 0.452 | 0.138462 |
| 50 | 20 | 5,5 | 37668 | 239447 | 0.234933 | 0.226720 | 0.821 | 0.030769 |

### CH 2010–2017

Source-file SHA-256 values: `928749032fe45d701e3bd26999017c516c6e1143f416b8978ccb73268ad2de35`, `cc52aebe837e4ba07b5610cc5f21189296fef693e203b92a93e62c6148fa9ae9`.

| Minimum count | Stratum km | Offset (100m cells) | Cells | Fine gross loss | Observed retention | Null median | Excess (pp) | Tail |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 20 | 5 | 0,0 | 104339 | 367032 | 0.136928 | 0.140183 | -0.325 | 0.938462 |
| 20 | 5 | 5,5 | 104339 | 367032 | 0.135574 | 0.139027 | -0.345 | 0.907692 |
| 20 | 10 | 0,0 | 104339 | 367032 | 0.136928 | 0.140386 | -0.346 | 0.938462 |
| 20 | 10 | 5,5 | 104339 | 367032 | 0.135574 | 0.139549 | -0.398 | 0.953846 |
| 20 | 20 | 0,0 | 104339 | 367032 | 0.136928 | 0.140721 | -0.379 | 0.953846 |
| 20 | 20 | 5,5 | 104339 | 367032 | 0.135574 | 0.140497 | -0.492 | 0.984615 |
| 50 | 5 | 0,0 | 37579 | 189785 | 0.209938 | 0.209961 | -0.002 | 0.507692 |
| 50 | 5 | 5,5 | 37579 | 189785 | 0.204948 | 0.203617 | 0.133 | 0.369231 |
| 50 | 10 | 0,0 | 37579 | 189785 | 0.209938 | 0.206004 | 0.393 | 0.200000 |
| 50 | 10 | 5,5 | 37579 | 189785 | 0.204948 | 0.206391 | -0.144 | 0.615385 |
| 50 | 20 | 0,0 | 37579 | 189785 | 0.209938 | 0.208615 | 0.132 | 0.384615 |
| 50 | 20 | 5,5 | 37579 | 189785 | 0.204948 | 0.205630 | -0.068 | 0.584615 |

### CH 2018–2025

Source-file SHA-256 values: `93b06c4f043ac23dbddabe66fbde6070ef5664577e2e7166d224eb850d6235a2`, `f8da1e70d954ce174551ce0efc1a942cca634293d3ad9fb2077875580a91b95d`.

| Minimum count | Stratum km | Offset (100m cells) | Cells | Fine gross loss | Observed retention | Null median | Excess (pp) | Tail |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 20 | 5 | 0,0 | 114423 | 403632 | 0.126095 | 0.131804 | -0.571 | 0.984615 |
| 20 | 5 | 5,5 | 114423 | 403632 | 0.126202 | 0.131941 | -0.574 | 1.000000 |
| 20 | 10 | 0,0 | 114423 | 403632 | 0.126095 | 0.135460 | -0.936 | 1.000000 |
| 20 | 10 | 5,5 | 114423 | 403632 | 0.126202 | 0.134434 | -0.823 | 1.000000 |
| 20 | 20 | 0,0 | 114423 | 403632 | 0.126095 | 0.136654 | -1.056 | 1.000000 |
| 20 | 20 | 5,5 | 114423 | 403632 | 0.126202 | 0.136705 | -1.050 | 1.000000 |
| 50 | 5 | 0,0 | 43093 | 221255 | 0.179558 | 0.181555 | -0.200 | 0.846154 |
| 50 | 5 | 5,5 | 43093 | 221255 | 0.173935 | 0.183652 | -0.972 | 1.000000 |
| 50 | 10 | 0,0 | 43093 | 221255 | 0.179558 | 0.187013 | -0.746 | 0.969231 |
| 50 | 10 | 5,5 | 43093 | 221255 | 0.173935 | 0.187720 | -1.378 | 1.000000 |
| 50 | 20 | 0,0 | 43093 | 221255 | 0.179558 | 0.188258 | -0.870 | 0.984615 |
| 50 | 20 | 5,5 | 43093 | 221255 | 0.173935 | 0.188601 | -1.467 | 1.000000 |

## Reproduction status and limitations

The local run completed all four cohorts and 48 configurations. This public note includes aggregate outcomes and source-file hashes; raw census input files, country-specific harmonization code and permutation implementation are not included here. Full external reproduction has not been established. The reported tails are exploratory, not adjusted for multiple comparisons. Conditioning on both years' counts excludes low-count or unmatched cells. Differences in census methods and time windows preclude a direct national causal comparison. No suppressed counts are reconstructed. A genuinely independent region or source and a frozen analysis plan are required for stronger inference.

Related literature: [modifiable areal unit problem](https://doi.org/10.1002/9781118526729.ch3); [review of gridded population data](https://doi.org/10.5194/essd-11-1385-2019). The general aggregation problem is well known; novelty of this specific empirical comparison is not asserted.
