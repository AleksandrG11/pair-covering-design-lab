# How many Gaia white-dwarf pair candidates survive catalogue crossmatching?

13 December 2026. Submitting contributor: Al G. (ORCID 0009-0005-1975-9900). AI-assisted exploratory research note, not peer reviewed.

## Abstract

A retrospective kinematic screen of 64,132 quality-filtered Gaia EDR3 white-dwarf candidates yielded 125 unique candidate pairs. Of these, 114 passed a Gaussian astrometric sensitivity criterion in both nominal-covariance and added-error-floor modes. Exact unordered source-identifier comparison with three published Heyl catalogue files matched 118 of 125 pairs, including 108 of the 114 robust pairs. A separate query of the full El-Badry et al. catalogue matched five of the remaining seven. Only two pairs are unmatched in the specific catalogues checked. Neither is established as a new binary or a gravitationally bound system. The result illustrates the importance of external catalogue verification before making novelty claims.

## Selection and sensitivity

Source: [Gentile Fusillo et al. 2021](https://doi.org/10.1093/mnras/stab2672), Gaia EDR3 white dwarf main catalogue (1,280,266 rows). The local uncompressed FITS SHA-256 was fee9caa92f5daac1a766dda5f1de7c4a7898c21d4598b19bbd6e597492be8d34. Select P_WD≥0.9, positive parallax with signal-to-noise≥20, 0<RUWE≤1.2, no duplicated source, hydrogen-atmosphere mass 0.3–1.35 solar masses and positive mass error≤0.2 solar masses, positive proper-motion errors. Search pairs within 120 arcsec. Require 100–10,000 au projected separation, parallax difference ≤2 combined standard errors and ≤15% of the smaller parallax, propagated tangential velocity error proxy ≤0.5 km/s, and projected differential tangential velocity no larger than the escape-speed proxy calculated from the hydrogen mass estimates and projected separation. Keep only pairs with degree one in the candidate-pair graph.

The 24 rotated-catalogue controls yielded no eligible unique pairs; this is not a calibrated false discovery rate. The 125 selected pairs were evaluated with 32,768 Monte Carlo draws per pair per mode, using independent-source Gaussian parallax and proper-motion draws and Gaussian hydrogen mass uncertainties. Three modes: reported within-source covariance; diagonal-only covariance; reported covariance plus 0.02 mas parallax and 0.03 mas/yr proper-motion error floors. Use the projected-separation, relative parallax and escape-proxy tests on each draw; the sensitivity calculation is not a repeat of every nominal quality cut. Robust means at least 95% of draws passed in the reported-covariance and stress-floor modes. This is not a posterior probability of binding.

## External verification

1. [Heyl 2024, White-Dwarf Wide Binaries from Gaia EDR3](https://doi.org/10.5281/zenodo.12803292) — retrieved all three binary FITS files; verified published MD5 checksums. Read exact signed 64-bit source identifiers as integers, not floating point.
2. [El-Badry, Rix & Heintz 2021](https://doi.org/10.1093/mnras/stab323) — queried the full 1,817,594-row binary catalogue via [CDS VizieR J/MNRAS/506/2269/catalog](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J%2FMNRAS%2F506%2F2269%2Fcatalog), 13 December 2026. Both members of all seven remaining pairs were included in the Source1 filter, so either orientation could match.

| Stage | All pairs | Robust pairs |
|---|---:|---:|
| Initial unique candidates | 125 | 114 |
| Matched to three Heyl files (union) | 118 | 108 |
| Remaining after Heyl | 7 | 6 |
| Additional exact matches to El-Badry | 5 | 4 |
| Unmatched in checked catalogues | 2 | 2 |

The Heyl files themselves have overlapping membership; do not add their individual match counts. The El-Badry and Heyl catalogues are related, rather than independent observations. The results do not validate the search completeness or stellar classifications.

## Two residual pairs

These are provisional follow-up candidates only. IDs are Gaia EDR3 source identifiers. Pass fractions are in percent.

| Source A | Source B | Projected sep. (au) | Reported covariance | Diagonal only | Stress floor | Both radial velocities available |
|---|---|---:|---:|---:|---:|---|
| 929001804082135168 | 929001804082135296 | 1028.3 | 99.35 | 99.29 | 99.33 | No |
| 3400665494776030848 | 3400665494776033024 | 947.3 | 97.30 | 95.26 | 97.20 | No |

Neither has radial velocities for both members in the input fields. Unknown line-of-sight separation and velocity, unresolved companions, covariance systematics, source classification uncertainty and incomplete catalogue coverage prevent a binding or novelty claim. Further crossmatches with other wide-binary compilations, current Gaia source mapping, spectroscopic classification and radial velocities are needed.

## Reproduction and data

- [125 candidate pairs and sensitivity outputs](candidates.jsonl): exact decimal-string source identifiers, projected separation and pass fractions.
- [Catalogue crossmatch script](crossmatch.py): Python standard library only. Run `python crossmatch.py candidates.jsonl catalogue_cache --elbadry`. Downloads three Heyl files if absent, checks their MD5, and compares exact unordered pairs; the optional flag also queries the El-Badry catalogue for the unmatched pairs. The query may fail if the public service is unavailable; such a failure is not a negative match.
- The release reproduces the crossmatching step. It does not contain the entire upstream white-dwarf screening and Monte Carlo training pipeline. These local calculations and their assumptions require independent review.

This note is separate from the previous TESS transit vetting work. It reports a negative novelty screen, not the discovery of two new stars. 
