# Do recent local seismicity features improve conditional magnitude classification?

13 December 2026. Submitting contributor: Aleksandr Gaifi (ORCID 0009-0005-1975-9900). AI-assisted retrospective research note. Not peer-reviewed.

## Question and data

Can previous-day local earthquake history improve estimates of the probability that an already catalogued earthquake exceeds a magnitude threshold, conditional on its location and occurrence? This is a new geophysics question in this research collection, not a claim of predicting individual earthquakes, their location or timing. It does not establish a new physical law.

Source: USGS [ComCat](https://earthquake.usgs.gov/fdsnws/event/1/). The local run used 188,934 deduplicated catalogued earthquakes with M≥4.5 from 2000-01-01 to 2026-12-01 (exclusive), including 7,334 events from January–November 2026. The latter CSV snapshot SHA-256 is `d8e3c413c2b560309e023d66a4e0758659c967c1b4254adda270e8dfb85e900b`. Catalogue revisions mean a fresh download may differ.

## Method

Divide the globe into three equal-area latitude/longitude grids (uniform in sine of latitude): 12×24, 24×48 and 36×72. Binary targets are M≥5, 5.5 and 6. Train on 2000–2014, select model and comparator on 2015–2018, and evaluate separately on 2019–2025 and January–November 2026. The 2026 period is a retrospective temporal test, not a prospective registered forecast.

Compare pooled training frequency, a static cell rate smoothed with 20 pooled pseudo-observations, and an online cell rate with the same smoothing. The selected comparator is online regional for all nine configurations. Logistic features: log(1+ exponentially decayed event counts), smoothed decayed above-threshold fractions (two pooled pseudo-observations), for decay scales 7, 30 and 365 days; log(1+cumulative cell count), smoothed cumulative above-threshold fraction, and absolute latitude/90. Histories are updated only after scoring the entire day; smoothing uses the pooled training rate. Standardize on training data with scale floor 10^-6, clip to ±8, fit intercept plus L2-penalized logistic model with alpha in {0.0001,0.001,0.01,0.1}, minimize mean binary log loss plus alpha/2 times squared non-intercept coefficients. Clip probabilities to [10^-6,1−10^-6]. Both model and comparator are selected by validation log loss. No test-year labels are used for parameter selection; past-day observed labels update online features.

## Results: all nine configurations

Gain is comparator log loss minus selected model log loss, so positive is better.

| Grid | Magnitude threshold | Selected alpha | Validation gain | 2019–2025 gain | 2026 gain |
|---|---:|---:|---:|---:|---:|
| 12 × 24 | 5.0 | 0.01 | 0.004269 | 0.000182 | 0.001062 |
| 12 × 24 | 5.5 | 0.0001 | 0.001653 | 0.000309 | 0.000296 |
| 12 × 24 | 6.0 | 0.0001 | 0.000157 | -0.000071 | -0.000598 |
| 24 × 48 | 5.0 | 0.1 | 0.003195 | -0.000444 | 0.001021 |
| 24 × 48 | 5.5 | 0.0001 | 0.001540 | 0.000142 | 0.000393 |
| 24 × 48 | 6.0 | 0.0001 | 0.000335 | -0.000116 | -0.000660 |
| 36 × 72 | 5.0 | 0.1 | 0.002049 | -0.000631 | -0.000606 |
| 36 × 72 | 5.5 | 0.0001 | 0.001324 | 0.000174 | 0.000544 |
| 36 × 72 | 6.0 | 0.0001 | 0.000146 | 0.000027 | 0.000005 |

Positive gains: 9/9 on validation, 5/9 on 2019–2025, 6/9 on 2026. All three M≥5.5 configurations have small positive gain in both tests; two of three M≥6 configurations have negative gain in both. The gains are small and dependent across grid resolutions, thresholds and overlapping data. These descriptive results do not establish statistically significant forecast skill or an advantage over established seismicity models.

## Detailed score table

| Grid | Threshold | Period | Events | Above threshold | Baseline log loss | Model log loss | Baseline Brier | Model Brier |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| 12 × 24 | 5.0 | validation | 28471 | 6611 | 0.54307463 | 0.53880517 | 0.17884443 | 0.17719629 |
| 12 × 24 | 5.0 | 2019_25 | 53044 | 12463 | 0.54269435 | 0.54251221 | 0.17885867 | 0.17881841 |
| 12 × 24 | 5.0 | 2026 | 7334 | 1887 | 0.56733449 | 0.56627237 | 0.18992478 | 0.18948301 |
| 12 × 24 | 5.5 | validation | 28471 | 1796 | 0.23449721 | 0.23284427 | 0.05896434 | 0.05873684 |
| 12 × 24 | 5.5 | 2019_25 | 53044 | 3234 | 0.22710985 | 0.22680072 | 0.05691249 | 0.05685326 |
| 12 × 24 | 5.5 | 2026 | 7334 | 444 | 0.22566051 | 0.22536423 | 0.05648889 | 0.05643572 |
| 12 × 24 | 6.0 | validation | 28471 | 537 | 0.09324304 | 0.09308630 | 0.01850882 | 0.01849048 |
| 12 × 24 | 6.0 | 2019_25 | 53044 | 941 | 0.08849474 | 0.08856588 | 0.01741146 | 0.01740263 |
| 12 × 24 | 6.0 | 2026 | 7334 | 136 | 0.09105569 | 0.09165370 | 0.01816307 | 0.01817311 |
| 24 × 48 | 5.0 | validation | 28471 | 6611 | 0.54237289 | 0.53917835 | 0.17858186 | 0.17730744 |
| 24 × 48 | 5.0 | 2019_25 | 53044 | 12463 | 0.54127838 | 0.54172280 | 0.17834636 | 0.17849557 |
| 24 × 48 | 5.0 | 2026 | 7334 | 1887 | 0.56647285 | 0.56545201 | 0.18960143 | 0.18919179 |
| 24 × 48 | 5.5 | validation | 28471 | 1796 | 0.23413377 | 0.23259390 | 0.05891393 | 0.05868280 |
| 24 × 48 | 5.5 | 2019_25 | 53044 | 3234 | 0.22626318 | 0.22612075 | 0.05678620 | 0.05674473 |
| 24 × 48 | 5.5 | 2026 | 7334 | 444 | 0.22556846 | 0.22517573 | 0.05653581 | 0.05645255 |
| 24 × 48 | 6.0 | validation | 28471 | 537 | 0.09334081 | 0.09300588 | 0.01851946 | 0.01848719 |
| 24 × 48 | 6.0 | 2019_25 | 53044 | 941 | 0.08821790 | 0.08833355 | 0.01741091 | 0.01739337 |
| 24 × 48 | 6.0 | 2026 | 7334 | 136 | 0.09085213 | 0.09151261 | 0.01818318 | 0.01817760 |
| 36 × 72 | 5.0 | validation | 28471 | 6611 | 0.54113579 | 0.53908698 | 0.17817192 | 0.17727676 |
| 36 × 72 | 5.0 | 2019_25 | 53044 | 12463 | 0.54034956 | 0.54098067 | 0.17800677 | 0.17821036 |
| 36 × 72 | 5.0 | 2026 | 7334 | 1887 | 0.56532887 | 0.56593459 | 0.18919615 | 0.18942143 |
| 36 × 72 | 5.5 | validation | 28471 | 1796 | 0.23327870 | 0.23195468 | 0.05877292 | 0.05856113 |
| 36 × 72 | 5.5 | 2019_25 | 53044 | 3234 | 0.22617755 | 0.22600317 | 0.05678165 | 0.05671531 |
| 36 × 72 | 5.5 | 2026 | 7334 | 444 | 0.22617746 | 0.22563330 | 0.05661335 | 0.05649345 |
| 36 × 72 | 6.0 | validation | 28471 | 537 | 0.09303925 | 0.09289356 | 0.01851187 | 0.01848541 |
| 36 × 72 | 6.0 | 2019_25 | 53044 | 941 | 0.08836539 | 0.08833822 | 0.01740270 | 0.01738188 |
| 36 × 72 | 6.0 | 2026 | 7334 | 136 | 0.09121797 | 0.09121310 | 0.01816953 | 0.01815095 |

## Limitations and decision

No individual event warning, magnitude forecast before an event occurs, operational model, or causal interpretation is warranted. No comparison with an operational ETAS or other established magnitude model was performed. The model is conditional on observed event location; the historical catalogue is revised, the tests are dependent, and no uncertainty intervals were computed. Catalogue completeness, changing magnitude estimates, and differences in regional detection are potential confounders. The historical source snapshots and executable training pipeline have not been released in this note. All nine stored configuration records were checked for unique settings and exact agreement of reported gains with the component scores. Independent reproduction and historical novelty are not established.

The mixed outcome argues against presenting the model as a breakthrough. A further test would require frozen parameters, a future catalogue snapshot and a stronger comparator with block-based uncertainty assessment.

Background: [USGS ComCat query service](https://earthquake.usgs.gov/fdsnws/event/1/), [Earthquake Forecasting in Diverse Tectonic Zones of the Globe](https://doi.org/10.1007/s00024-010-0074-4).
