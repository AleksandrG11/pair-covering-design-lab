# A retrospective test of common and country-specific IMF forecast revisions

13 December 2026. Al G. (ORCID 0009-0005-1975-9900). AI-assisted diagnostic; independent peer review and priority not established.

## Question and negative result

Does separating a WEO forecast revision into a common cross-country component and a country-specific residual improve out-of-sample point forecasts? The primary analysis is one-year-ahead real GDP growth. Unlike the earlier interval calibration study, this experiment compares point-forecast corrections. The decomposition worsens the primary mean absolute error against both matured WEO and revised World Bank reference values, relative to simpler country-bias and revision models. This is a negative result for this fixed model, not a general impossibility theorem.

## Data and model

Sources: [IMF World Economic Outlook](https://data.imf.org/datasets/WEO), [World Bank indicators](https://data.worldbank.org/). Frozen local WEO workbook SHA-256 6b15feaec5d77201a496b44bce59138586e3c9fd32531bcdd60d273879691b84. The primary variable is ngdp_rpch (GDP growth); exploratory variables are pcpi_pch (inflation) and bca_gdp_bp6 (current-account balance relative to GDP). For target year t and horizon h, issue year is t−h. Use spring and fall forecasts of the same issue year, with revision fall minus spring. Primary historical scoring uses the fall t+2 WEO value; the revised World Bank series is a separate retrospective scoring reference, not a contemporaneous input. Rows require both forecast vintages and matured WEO value. Results scored for issue years ≥2017; each row records its actual issue-year range in the data archive.

At each issue date, train only on outcomes whose maturity date t+2 is at or before the issue date, with strictly earlier issue years. Country-bias correction is the median historical error shrunk towards the pooled median with weight 12 pseudo-observations. For the decomposed model, compute the leave-one-country-out cross-country median revision and subtract it from the individual revision. Compare raw fall forecast, country bias, country bias plus one revision feature, and country bias plus the common and idiosyncratic features. Clip training/test features to the training 1st and 99th percentiles; standardize with training-only scale floor 0.1. Fit ridge regression (penalty 30, intercept 10^-6) on residuals after bias correction, then five robust reweighting iterations using MAD-based scale and Huber-type weights. No tuning on the scored outcomes. Evaluate MAE in the units of each variable; bootstrap 1,000 times over issue-year and country clusters, with weights formed by the product of cluster multiplicities. The bootstrap is descriptive because the number of issue years is small and outcomes overlap.

## All nine configurations, two scoring references

| Variable | Horizon | Scoring reference | Cases | Countries | Raw MAE | Country MAE | Revision MAE | Decomposed MAE |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| ngdp_rpch | 1 | matured_WEO | 1336 | 195 | 3.265687 | 3.243893 | 3.246207 | 3.791475 |
| ngdp_rpch | 1 | revised_WB | 1302 | 190 | 3.348168 | 3.328777 | 3.333126 | 3.892329 |
| ngdp_rpch | 2 | matured_WEO | 953 | 195 | 4.052979 | 4.003580 | 3.987491 | 3.988003 |
| ngdp_rpch | 2 | revised_WB | 928 | 189 | 4.078217 | 4.003247 | 3.992767 | 3.993273 |
| ngdp_rpch | 3 | matured_WEO | 762 | 194 | 4.677873 | 4.706253 | 4.728744 | 4.728739 |
| ngdp_rpch | 3 | revised_WB | 743 | 188 | 4.703959 | 4.717997 | 4.738203 | 4.738199 |
| pcpi_pch | 1 | matured_WEO | 1331 | 195 | 7929.551991 | 7929.642151 | 7929.673042 | 7929.831887 |
| pcpi_pch | 1 | revised_WB | 1224 | 180 | 4.073435 | 4.160676 | 4.160096 | 4.318367 |
| pcpi_pch | 2 | matured_WEO | 949 | 195 | 11084.160116 | 11084.054349 | 11084.092986 | 11084.115327 |
| pcpi_pch | 2 | revised_WB | 874 | 180 | 5.063546 | 5.024679 | 5.070592 | 5.085857 |
| pcpi_pch | 3 | matured_WEO | 758 | 193 | 13200.158887 | 13199.878387 | 13199.885592 | 13199.885592 |
| pcpi_pch | 3 | revised_WB | 701 | 178 | 6.346825 | 6.039091 | 6.050044 | 6.050044 |
| bca_gdp_bp6 | 1 | matured_WEO | 1326 | 194 | 4.826163 | 4.862421 | 4.841642 | 4.844423 |
| bca_gdp_bp6 | 1 | revised_WB | 1207 | 180 | 5.207090 | 5.212214 | 5.191809 | 5.194984 |
| bca_gdp_bp6 | 2 | matured_WEO | 945 | 194 | 5.172028 | 5.315788 | 5.268608 | 5.260417 |
| bca_gdp_bp6 | 2 | revised_WB | 858 | 180 | 5.432147 | 5.590133 | 5.539478 | 5.534811 |
| bca_gdp_bp6 | 3 | matured_WEO | 754 | 193 | 5.694463 | 6.002871 | 6.016842 | 6.022460 |
| bca_gdp_bp6 | 3 | revised_WB | 682 | 178 | 5.948495 | 6.159189 | 6.181531 | 6.189622 |

Primary GDP h=1: matured WEO, 1336 observations / 195 countries; decomposition MAE 3.791475 versus country-bias MAE 3.243893. Revised World Bank, 1302 observations / 190 countries; decomposition MAE 3.892329 versus country-bias MAE 3.328777. The large adverse differences concentrate in the 2020 and 2022 issue cohorts. The exact issue-level values are in the aggregate file.

Gain = comparator MAE minus decomposition MAE; positive favours decomposition.

| Variable | Horizon | Scoring reference | Gain vs country | Nominal 95% interval | Gain vs revision | Nominal 95% interval |
|---|---:|---|---:|---|---:|---|
| ngdp_rpch | 1 | matured_WEO | -0.547582 | -1.197147 to -0.003111 | -0.545268 | -1.171336 to -0.008414 |
| ngdp_rpch | 1 | revised_WB | -0.563552 | -1.321478 to 0.005601 | -0.559203 | -1.307501 to -0.004238 |
| ngdp_rpch | 2 | matured_WEO | 0.015577 | -0.038055 to 0.065951 | -0.000512 | -0.002458 to 0.001076 |
| ngdp_rpch | 2 | revised_WB | 0.009974 | -0.043795 to 0.067564 | -0.000506 | -0.002310 to 0.001238 |
| ngdp_rpch | 3 | matured_WEO | -0.022486 | -0.075506 to 0.036591 | 0.000005 | -0.000004 to 0.000015 |
| ngdp_rpch | 3 | revised_WB | -0.020202 | -0.075015 to 0.035090 | 0.000004 | -0.000004 to 0.000012 |
| pcpi_pch | 1 | matured_WEO | -0.189736 | -0.343301 to -0.033480 | -0.158845 | -0.325948 to -0.025628 |
| pcpi_pch | 1 | revised_WB | -0.157691 | -0.313089 to -0.009677 | -0.158270 | -0.332807 to -0.023924 |
| pcpi_pch | 2 | matured_WEO | -0.060978 | -0.162962 to 0.051930 | -0.022340 | -0.045273 to 0.009692 |
| pcpi_pch | 2 | revised_WB | -0.061177 | -0.180345 to 0.051960 | -0.015264 | -0.045786 to 0.028986 |
| pcpi_pch | 3 | matured_WEO | -0.007205 | -0.112738 to 0.098438 | -0.000000 | -0.000000 to 0.000000 |
| pcpi_pch | 3 | revised_WB | -0.010954 | -0.121240 to 0.095722 | -0.000000 | -0.000000 to 0.000000 |
| bca_gdp_bp6 | 1 | matured_WEO | 0.017999 | -0.048639 to 0.081817 | -0.002781 | -0.008719 to 0.002077 |
| bca_gdp_bp6 | 1 | revised_WB | 0.017230 | -0.045914 to 0.075537 | -0.003175 | -0.010289 to 0.002666 |
| bca_gdp_bp6 | 2 | matured_WEO | 0.055371 | -0.056037 to 0.163829 | 0.008190 | -0.006635 to 0.024702 |
| bca_gdp_bp6 | 2 | revised_WB | 0.055321 | -0.045053 to 0.144095 | 0.004667 | -0.008820 to 0.019214 |
| bca_gdp_bp6 | 3 | matured_WEO | -0.019589 | -0.143646 to 0.119609 | -0.005618 | -0.021118 to 0.010635 |
| bca_gdp_bp6 | 3 | revised_WB | -0.030433 | -0.180650 to 0.121194 | -0.008091 | -0.027775 to 0.008808 |

## Limitations and stopping decision

The large matured-WEO inflation MAEs require an outlier/vintage audit; do not pool them with GDP or compare their absolute sizes to other units. A revised data reference differs from real-time realized data. Country coverage, missing vintages, forecast horizon, time-period dependence and changing data definitions restrict inference. This is not a prospective independent test, and the primary diagnostic argues against deploying the decomposition model without further work. No causal or investment recommendation is made. The companion JSON reports complete stored results, coefficients and year-level summaries, but is not a full reproduction of the raw workbook pipeline. All gain arithmetic was checked against the MAEs before release. Related prior work: [historical interval calibration](../2026-12-12-economic-intervals/).
