# Cross-manuscript reconciliation — WPIV and Psychobusiness multivariate

**Date:** 10 December 2026  
**Branch reviewed:** `research/psychobusiness-multivariate-validation`  
**Commit reviewed:** `a4ce1f27b29850f843f827d9c8b9489f5e00adaa`  
**Status:** audit in progress; neither manuscript is cleared for submission.

## 1. Workflow status and source hierarchy

The latest full WPIV end-to-end workflow inspected is GitHub Actions run [48654085370](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370), completed successfully on 10 December 2026. All steps passed, including scientific unit tests, official French monthly and quarterly data downloads, data audit, feature construction, same-sample economic-identification diagnostics, international coverage/comparability checks, country-specific and pooled estimation, and aggregate-only report upload. The artifact [16466270823](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370/artifacts/16466270823) was downloaded and its JSON/CSV reports inspected. Its manifest identifies run `20261210T214202Z`, status `COMPLETED_WITH_DOCUMENTED_SECONDARY_LIMITS`, and a frozen estimation specification. It reports 231,240 French respondent-wave rows (waves 4–81), 15,110 respondents, 140,352 M0–M3 complete cases and 13,475 respondents in the estimation sample. Cross-country estimation completed for 25 six-country and 40 eleven-country models, with zero duplicate country × respondent × wave keys. This run supersedes the earlier in-progress references to run 87 and confirms the run-81 estimates to reported precision.

## 2. Article 1 — WPIV: verified baseline and unresolved work

### 2.1 French sample and M0–M3 comparability

The final 10 December artifact reports 231,240 French respondent-wave records, 15,110 distinct respondents, 78 waves (4–81), 218,540 valid probability allocations and 12,700 invalid allocations. There are no duplicate respondent-wave keys. The complete-case model sample is 140,352 observations.

The final aggregate artifact `16466270823` contains `panel_models.json` with both `individual_sample` and `group_sample` model blocks. In the group block, M0–M3 all have N = 140,352; their within-R² values are:

| Model | N | Within R² |
|---|---:|---:|
| M0 | 140,352 | 0.024719 |
| M1 | 140,352 | 0.025095 |
| M2 | 140,352 | 0.025154 |
| M3 | 140,352 | 0.025162 |

Thus the manuscript's same-sample nested comparison is supported by the final 10 December run.

The dedicated M3 descriptive JSON was inspected separately (workflow [48648410464](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648410464), artifact [16456871787](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648410464/artifacts/16456871787)). Every numeric value in Article 1 Table 1 matches that JSON to the displayed precision. The JSON's two C6120 label strings incorrectly said “price change”; the source script labels have now been corrected to “household spending expectations”. A regeneration attempt [48704819036](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48704819036) failed before the job started and produced no artifact, so this is a metadata-label correction only; no numeric results or manuscript values have been changed. The wording that M3 uses a narrower subset should be qualified: in this run, the French audit found zero measurement cells below the effective-N threshold, and M2/M3 have identical N.

H1's stated primary coefficient comes from M2: U_it = −0.254909, respondent-clustered SE = 0.178641, p = 0.153601. In M3, U_it = −0.254794 (p = 0.153343) and D_gt = +0.007496 (SE = 0.02988, p = 0.801935). The manuscript's rounded M2 and M3 values are consistent with the JSON; the text/table should explicitly distinguish the H1 M2 estimate from the corresponding U_it coefficient retained in M3. The final run's French two-way respondent/wave sensitivity gives p = 0.149 for H1 and p = 0.813 for H2; the joint Wald test is χ²(2) = 2.096, p = 0.351.

### 2.2 International cohort composition

The six-country cohort is Belgium, Germany, Spain, France, Italy and the Netherlands. The eleven-country cohort adds Austria, Greece, Finland, Ireland and Portugal. The run-81 report and current manuscript distinguish reference M3 from the stricter effective-N support sensitivity:

| Cohort | Reference M3 N | Strict M3 N | Strict respondents |
|---|---:|---:|---:|
| Six countries | 706,243 | 659,711 | 60,351 |
| Eleven countries | 649,581 | 568,239 | 66,946 |

These international estimates remain exploratory and non-causal. They must not be merged into the French confirmatory result.

### 2.3 Outstanding Article 1 requirements

The remaining Article 1 work is now narrower:
1. complete a cell-by-cell audit of every table and numerical statement against the final reports and corresponding scripts;
2. retain the dynamic-panel limitation explicitly, because the difference-GMM diagnostic is not a like-for-like correction of the weighted FE estimand;
3. complete final reference, terminology and journal-style checks before freezing the manuscript.

The final pipeline's `economic_identification_diagnostics.json` has been retrieved and inspected. Its same-sample nested models, incremental tests, within-person variation, partial U_it/C1120 association, transformed-design diagnostics and cell-cluster sensitivity are integrated into Article 1 Section 5.8. The no-lag FE sensitivity and the two-lag difference-GMM diagnostic have also been run and are reported in Section 5.5.

Two additional aggregate-only workflows were added on the research branch. The first M3 descriptive run [48648063522](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648063522) is **superseded and not admissible**: it omitted the official 2020–2021 monthly downloads and covered only waves 25–80 (N = 113,528; 12,537 respondents). Corrected run [48648410464](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648410464) completed successfully after downloading the official 2020 and 2021 files. Its M3 descriptive sample is N = 140,352, 13,475 respondents and 77 origin waves (4–80), exactly matching the run-81 M0–M3 model sample. Table 1 is now inserted into the WPIV manuscript and the full [M3 descriptive appendix](wpiv_french_m3_descriptives.md) is committed.

The first dynamic-panel run [48647956624](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48647956624) did not upload an artifact because pydynpd rejected the lag syntax. Run [48648317499](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648317499) exposed a NumPy 2.5 incompatibility in pydynpd's use of `np.in1d`; it is superseded. Run [48648561548](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648561548) produced valid same-sample no-lag FE estimates (N = 140,352) but its GMM submodels still failed because of the NumPy API removal. The WGT no-lag M3 estimate is U_it = −0.32425 (SE = 0.18817, p = 0.0849) and D_gt = +0.02140 (SE = 0.03136, p = 0.4950); two-way clustered p-values are 0.0883 and 0.5130. These results are now included in Article 1 Section 5.5 and are explicitly labelled a specification sensitivity, not a Nickell correction.

The final dynamic-panel artifact from run [48654677331](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654677331), artifact [16461111021](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654677331/artifacts/16461111021), was retrieved and inspected. The four one-lag specifications fail AR(2): windows 2–3 (N = 95,281; 91 instruments; Hansen p = 0.050; AR(2) p = 0.005), 2–4 (N = 95,281; 99 instruments; Hansen p < 0.001; AR(2) p = 0.023), 3–5 (N = 94,684; 98 instruments; Hansen p = 0.591; AR(2) p < 0.001), and 3–6 (N = 94,684; 106 instruments; Hansen p = 0.354; AR(2) p < 0.001). The two-lag outcome specification (L1 and L2; outcome instruments 3–5) has N = 82,197, 13,475 groups and 91 instruments; Hansen p = 0.311, AR(1) p = 0.023 and AR(2) p = 0.515. It passes the conventional AR(2)/Hansen checks, with the expected AR(1) rejection in first differences. L1.C6120 has p = 0.280 and L2.C6120 has p = 0.028; U_it and D_g,−i,t remain insignificant (p = 0.772 and 0.771). This is a candidate diagnostic, not a direct correction of the primary WGT-FE estimand: it is unweighted, uses 82,197 rather than 140,352 observations, and adds a second outcome lag. The dynamic-panel limitation therefore remains disclosed. The lag-alignment check is exact for 113,053 consecutive respondent-wave pairs.

The run-81 artifact also resolves several items that the pre-submission note had marked as removed for lack of numerical output. The 12-origin-wave predictive holdout is present in `temporal_holdout.json` (cutoff wave 69; 12,825 test observations; M0–M3 MAE/RMSE values in the manuscript). The weighted/unweighted IQR and MAD alternatives are present in `robust_alternative_models.json` and match the reported coefficients and p-values. The quarterly labour-market extension is present in `quarterly_employment_analysis.json` and matches the reported Q2302/Q2352 sample sizes and M3 estimates. These results can remain as explicitly secondary/exploratory evidence because the outputs now exist and have been checked. The χ²(2) = 2.096, p = 0.351 joint Wald statistic is the full-period group-complete-sample test; the manuscript now labels it as such. It is not presented as a joint test from the 12-wave predictive holdout.

## 3. Article 2 — Psychobusiness multivariate: verifiable results and manuscript gaps

### 3.1 CCA sample, variables and estimation

The wave-81 CCA artifact identifies 19,272 complete linked respondents in eleven countries, from 20,035 linked records. The ten Background variables are `b4010`, `b4020`, `b4050`, `b4100`, `b4150`, `b5010`, `b5020`, `b5030`, `b5040` and `b5050`. The six Monthly features are `price_mam`, `price_erps`, `home_price_mam`, `home_price_erps`, `income_mam` and `income_erps`.

The four objective knowledge items are recoded using the official answer keys; explicit “Don't know” is retained as a separate category. In the CCA implementation, special values `-888`, `-999`, `-666`, `-777` and `-555` are treated distinctly rather than collapsed indiscriminately. MAM is a bin-midpoint approximation; ERPS is an ordinal distributional uncertainty statistic. Neither is interchangeable with WPIV's six-bin normalized Shannon entropy.

The regularization grid is 0.01, 0.03, 0.1, 0.3, 1.0 and 3.0, selected within the training data by an inner country-stratified validation split. In the three wave-81 weighted partitions, the selected ridge penalties were 3.0, 0.01 and 1.0; in the unweighted partitions, 0.3, 0.01 and 0.1. The test uses 499 within-country permutations of Monthly canonical scores. The pre-Holm permutation p-values for weighted components 1/2/3 were (0.002, 0.002, 0.100), (0.002, 0.002, 0.132) and (0.002, 0.002, 0.012); the corresponding Holm-adjusted values were (0.006, 0.006, 0.100), (0.006, 0.006, 0.132) and (0.006, 0.006, 0.012). At the resolution of 499 permutations, 0.002 should be reported as p ≤ 0.002. Component 3 is weak and is not retained substantively.

The wave-81 weighted median test canonical correlations across the three partitions are 0.258, 0.175 and 0.028 for components 1–3. The first two are the retained associations; their modest magnitude must be stated alongside statistical significance.

### 3.2 Canonical structure loadings available for reporting

The 199-replicate country-stratified bootstrap artifact for wave 81 provides bootstrap medians and 95% percentile intervals for variable–canonical-score structure correlations. These are structure correlations, not the raw canonical coefficient weights. Sign orientation is conventional and was aligned before bootstrap summaries.

Selected weighted wave-81 values are:

| Component | Block | Feature | Bootstrap median | 95% interval |
|---|---|---|---:|---:|
| 1 | Background | b5030_correct | +0.662 | [0.532, 0.781] |
| 1 | Background | b5030_incorrect | −0.699 | [−0.782, −0.584] |
| 1 | Background | b5040_incorrect | −0.511 | [−0.602, −0.324] |
| 1 | Background | b5020_correct | +0.386 | [0.244, 0.535] |
| 1 | Monthly | price_erps | −0.880 | [−0.939, −0.716] |
| 1 | Monthly | income_erps | −0.871 | [−0.927, −0.701] |
| 1 | Monthly | home_price_erps | −0.856 | [−0.934, −0.693] |
| 1 | Monthly | price_mam | +0.638 | [0.468, 0.828] |
| 2 | Background | b4150_7 | −0.509 | [−0.614, −0.390] |
| 2 | Background | b4100_0 | −0.418 | [−0.519, −0.321] |
| 2 | Background | b4020_1 | −0.340 | [−0.444, −0.224] |
| 2 | Background | b5040_correct | +0.354 | [0.247, 0.452] |
| 2 | Monthly | price_mam | −0.617 | [−0.786, −0.361] |
| 2 | Monthly | income_mam | +0.415 | [0.231, 0.575] |
| 2 | Monthly | price_erps | −0.414 | [−0.697, −0.168] |
| 2 | Monthly | income_erps | −0.351 | [−0.583, −0.144] |

The full artifact contains the other feature-level summaries. The manuscript should add a concise table of the leading stable structure correlations (and point to a supplement for the full set), while avoiding definitive psychological labels for either component. The final ordinal trust CFA artifact (workflow 48599386585) has also been reviewed: global robust fit CFI = 0.9867, TLI = 0.9734, RMSEA = 0.3216, SRMR = 0.0291; the multi-group country, temporal and split-half fit indices and scaled difference tests are now included in Section 4.3. The one-factor institutional-trust model is explicitly rejected for inadequate absolute fit and exact invariance is not claimed.

### 3.3 Factor-analysis indices and descriptive reporting

Technical reports contain fuller indices than the current article text:
- Background MCA: N = 165,882; total inertia 4.10; first five eigenvalues 0.2249, 0.1620, 0.1331, 0.1255, 0.1105; cumulative inertia 18.44%.
- Monthly qualitative MCA, wave 81: N = 20,035; total inertia 3.61538462; first five eigenvalues 0.36625, 0.23128, 0.19673, 0.17408, 0.14396; cumulative inertia 30.77%.
- Monthly six-feature MAM–ERPS PCA, wave 81: eigenvalues 2.8616, 1.2601, 0.9987, 0.6130, 0.1601; explained variance 47.69%, 21.00%, 16.64%, 10.22%, 2.67%.
- Block-balanced MFA, wave 81: first five eigenvalues 1.1208, 0.9645, 0.6757, 0.5715, 0.5451; explained inertia 5.56%, 4.79%, 3.35%, 2.84%, 2.70%; Background/Monthly variance shares and cross-block covariance are documented in the MFA report.

These spectra and the selected leading CCA structure correlations have now been added to the Article 2 working manuscript. The manuscript also now records the exact CCA variable names, item-specific coding, ridge grid and selected penalties, within-country permutation test and pre-/post-Holm p-values. The full descriptive appendix `docs/psychobusiness_cca_wave81_descriptives.md` was generated by workflow [48646976146](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48646976146) and includes all category frequencies, weighted/unweighted shares, missingness, country counts and six-feature descriptive statistics for the exact N = 19,272 CCA sample. The manuscript links to this appendix.

The SCE external-bridge coefficients and HC3 standard errors were checked against artifact 16431558708 (workflow 48601282449). The displayed 2025–2026 and 2020–2024 coefficients, standard errors and p-values in the manuscript match the JSON to the reported rounding. The log-variance sensitivity coefficients and standard errors also match.

### 3.6 Earlier Article 2 measurement and association checks

The Background MCA report [48571024837](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571024837), artifact [16416298335](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571024837/artifacts/16416298335), confirms N = 165,882, total inertia 4.10, first-five cumulative inertia 18.44%, and the five eigenvalues and percentages in Section 4.1. Its no-“Don't know” sensitivity has N = 109,309 and 18.27% cumulative inertia; the exclusion removes 35.6% of the input cases, consistent with the manuscript's approximate one-third description. The separate split-half stability report [48574138020](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48574138020), artifact [16418454177](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48574138020/artifacts/16418454177), supports the reported high first-five-axis contribution-profile correlations for the two pooled halves.

The Monthly qualitative MCA temporal report [48576751756](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576751756), artifact [16418403949](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576751756/artifacts/16418403949), confirms the five waves (73, 76, 79, 80, 81), 60 categories, wave-81 inertia 3.6154, eigenvalues and 30.77% first-five cumulative inertia reported in Section 4.2. The probability-block and ERPS reports [48579908058](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579908058) and [48580390398](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48580390398) support the wave-81 feature definitions and weighted PCA values in Section 4.4.

The wave-80 institutional-trust rank-PCA report [48578467383](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48578467383), artifact [16418874782](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48578467383/artifacts/16418874782), and temporal replication report [48579097119](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579097119), artifact [16421310884](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579097119/artifacts/16421310884), confirm the reported standardized-alpha range (0.9392–0.9406), first-component rank-variance range (80.56%–80.91%), and the 74/77/80 repeated cross-sectional comparisons. The separate wave-81 trust-block run [48577576157](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48577576157) returned N = 0 because the five items were not fielded in wave 81; Article 2 correctly restricts trust measurement to waves 74, 77 and 80.

The temporal holdout report [48588071969](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588071969), artifact [16426351784](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588071969/artifacts/16426351784), confirms the wave-73 training N = 19,364, wave-81 test N = 19,272, overlap N = 8,377, new-respondent test N = 10,895, and all six new-respondent weighted R² and incremental-R² values in Section 4.9. The temporal cross-block report [48582033857](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48582033857), artifact [16421852690](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48582033857/artifacts/16421852690), confirms the wave-specific sample sizes and the R²/partial-R² ranges stated in Section 4.7.

The country-moderation interaction report [48583003623](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48583003623), artifact [16423755904](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48583003623/artifacts/16423755904), confirms that the estimated country-specific trust-to-price slopes are negative in all eleven countries and the inequality-to-price slopes are positive in all eleven. The three ERPS knowledge slopes are negative in all eleven countries; the country-interaction partial R² values are 0.474% (price), 0.329% (home price) and 0.376% (income), matching Section 4.8. This is a sign pattern in adjusted associations, not a claim that every country-specific slope is statistically significant.

The Background–Monthly association report [48581165966](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581165966), artifact [16422720642](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581165966/artifacts/16422720642), confirms N = 19,272, the six weighted R² values (3.41%–6.95%), the block partial R² values, and the 70/30 holdout R² range (2.15%–6.22%) stated in Sections 4.6–4.7.

### 3.5 Cross-method Article 2 artifact checks

The principal Article 2 numerical results have now been reopened against their workflow artifacts:

- **Primary regularized CCA:** run [48595219038](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219038), artifact [16428471637](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219038/artifacts/16428471637). The three-split test-correlation medians are 0.2579/0.1752 (WGT) and 0.2825/0.1847 (unweighted) for components 1/2; the reported ranges and Holm-adjusted p-values match the manuscript.
- **Country-stratified CCA bootstrap and loadings:** run [48654085525](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085525), wave-81 artifact [16458504067](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085525/artifacts/16458504067), and full-loading export run [48654094989](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654094989), artifact [16459529352](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654094989/artifacts/16459529352). Both weighting regimes completed 199/199 bootstrap replications; the reported wave-81 test correlations, intervals and selected feature structure correlations match.
- **Leave-one-country-out CCA:** run [48596078524](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596078524), wave-81 artifact [16429547246](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596078524/artifacts/16429547246). The weighted median test correlations are 0.2445 and 0.1791 for components 1/2; both are positive and Holm-significant in all eleven held-out countries. This matches the Article 2 interpretation.
- **Block-balanced MFA:** run [48593858030](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593858030), artifact [16428481987](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593858030/artifacts/16428481987). The first five weighted eigenvalues, explained inertias, block shares and Background–Monthly score correlations match Section 4.5.
- **Ordinal trust CFA/invariance:** run [48599386585](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48599386585), artifact [16430507289](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48599386585/artifacts/16430507289). The overall wave-80 robust fit indices, multi-group tables and scaled difference tests match Section 4.3; the high robust RMSEA remains a substantive reason not to accept a unidimensional trust factor.
- **NY Fed SCE external bridge:** run [48601282449](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48601282449), artifact [16431558708](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48601282449/artifacts/16431558708). The sample counts, weighted Spearman estimates, bootstrap intervals, HC3 regressions and log-variance sensitivities match the reported values to rounding.

The separate leave-one-country-out prediction report [48588712241](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588712241), artifact [16425142162](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588712241/artifacts/16425142162), was also retrieved: the six pooled out-of-country weighted R² values and country-level positive-R² counts in Article 2 Section 4.10 match the JSON. The manuscript's five-of-six positive incremental-R² statement is also correct; the home-price MAM outcome is the exception.

These checks support numerical concordance for the selected headline outputs. They do not substitute for the remaining line-by-line copyedit, reference verification and complete table audit.





### 3.6 Earlier Article 2 measurement and association checks

The Background MCA report [48571024837](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571024837), artifact [16416298335](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571024837/artifacts/16416298335), confirms N = 165,882, total inertia 4.10, first-five cumulative inertia 18.44%, and the five eigenvalues and percentages in Section 4.1. Its no-“Don't know” sensitivity has N = 109,309 and 18.27% cumulative inertia; the exclusion removes 35.6% of the input cases, consistent with the manuscript's approximate one-third description. The separate split-half stability report [48574138020](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48574138020), artifact [16418454177](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48574138020/artifacts/16418454177), supports the reported high first-five-axis contribution-profile correlations for the two pooled halves.

The Monthly qualitative MCA temporal report [48576751756](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576751756), artifact [16418403949](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576751756/artifacts/16418403949), confirms the five waves (73, 76, 79, 80, 81), 60 categories, wave-81 inertia 3.6154, eigenvalues and 30.77% first-five cumulative inertia reported in Section 4.2. The probability-block and ERPS reports [48579908058](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579908058) and [48580390398](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48580390398) support the wave-81 feature definitions and weighted PCA values in Section 4.4.

The wave-80 institutional-trust rank-PCA report [48578467383](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48578467383), artifact [16418874782](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48578467383/artifacts/16418874782), and temporal replication report [48579097119](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579097119), artifact [16421310884](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579097119/artifacts/16421310884), confirm the reported standardized-alpha range (0.9392–0.9406), first-component rank-variance range (80.56%–80.91%), and the 74/77/80 repeated cross-sectional comparisons. The separate wave-81 trust-block run [48577576157](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48577576157) returned N = 0 because the five items were not fielded in wave 81; Article 2 correctly restricts trust measurement to waves 74, 77 and 80.

The temporal holdout report [48588071969](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588071969), artifact [16426351784](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588071969/artifacts/16426351784), confirms the wave-73 training N = 19,364, wave-81 test N = 19,272, overlap N = 8,377, new-respondent test N = 10,895, and all six new-respondent weighted R² and incremental-R² values in Section 4.9. The temporal cross-block report [48582033857](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48582033857), artifact [16421852690](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48582033857/artifacts/16421852690), confirms the wave-specific sample sizes and the R²/partial-R² ranges stated in Section 4.7.

The country-moderation interaction report [48583003623](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48583003623), artifact [16423755904](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48583003623/artifacts/16423755904), confirms that the estimated country-specific trust-to-price slopes are negative in all eleven countries and the inequality-to-price slopes are positive in all eleven. The three ERPS knowledge slopes are negative in all eleven countries; the country-interaction partial R² values are 0.474% (price), 0.329% (home price) and 0.376% (income), matching Section 4.8. This is a sign pattern in adjusted associations, not a claim that every country-specific slope is statistically significant.

The Background–Monthly association report [48581165966](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581165966), artifact [16422720642](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581165966/artifacts/16422720642), confirms N = 19,272, the six weighted R² values (3.41%–6.95%), the block partial R² values, and the 70/30 holdout R² range (2.15%–6.22%) stated in Sections 4.6–4.7.

### 3.5 Cross-method Article 2 artifact checks

The principal Article 2 numerical results have now been reopened against their workflow artifacts:

- **Primary regularized CCA:** run [48595219038](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219038), artifact [16428471637](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219038/artifacts/16428471637). The three-split test-correlation medians are 0.2579/0.1752 (WGT) and 0.2825/0.1847 (unweighted) for components 1/2; the reported ranges and Holm-adjusted p-values match the manuscript.
- **Country-stratified CCA bootstrap and loadings:** run [48654085525](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085525), wave-81 artifact [16458504067](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085525/artifacts/16458504067), and full-loading export run [48654094989](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654094989), artifact [16459529352](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654094989/artifacts/16459529352). Both weighting regimes completed 199/199 bootstrap replications; the reported wave-81 test correlations, intervals and selected feature structure correlations match.
- **Leave-one-country-out CCA:** run [48596078524](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596078524), wave-81 artifact [16429547246](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596078524/artifacts/16429547246). The weighted median test correlations are 0.2445 and 0.1791 for components 1/2; both are positive and Holm-significant in all eleven held-out countries. This matches the Article 2 interpretation.
- **Block-balanced MFA:** run [48593858030](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593858030), artifact [16428481987](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593858030/artifacts/16428481987). The first five weighted eigenvalues, explained inertias, block shares and Background–Monthly score correlations match Section 4.5.
- **Ordinal trust CFA/invariance:** run [48599386585](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48599386585), artifact [16430507289](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48599386585/artifacts/16430507289). The overall wave-80 robust fit indices, multi-group tables and scaled difference tests match Section 4.3; the high robust RMSEA remains a substantive reason not to accept a unidimensional trust factor.
- **NY Fed SCE external bridge:** run [48601282449](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48601282449), artifact [16431558708](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48601282449/artifacts/16431558708). The sample counts, weighted Spearman estimates, bootstrap intervals, HC3 regressions and log-variance sensitivities match the reported values to rounding.

The separate leave-one-country-out prediction report [48588712241](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588712241), artifact [16425142162](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588712241/artifacts/16425142162), was also retrieved: the six pooled out-of-country weighted R² values and country-level positive-R² counts in Article 2 Section 4.10 match the JSON. The manuscript's five-of-six positive incremental-R² statement is also correct; the home-price MAM outcome is the exception.

These checks support numerical concordance for the selected headline outputs. They do not substitute for the remaining line-by-line copyedit, reference verification and complete table audit.

### 3.4 Background identifier-count discrepancy

The current Background CSV contains 169,785 distinct non-empty identifiers; the official metadata workbook reports 157,951, a difference of 11,834 (+7.49%). Workflow [48650340434](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48650340434) reconciles the difference by country: all eleven countries have positive differences, which sum exactly to 11,834; there are no duplicate A0010 IDs or missing country codes. The direct official-file comparison [48651034483](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48651034483) confirms that the current ECB Background CSV and metadata workbook, both listed on the ECB page with release date 23 October 2026, reproduce the same counts and hashes as the repository copies. The discrepancy is therefore an inconsistency between two current official files, not a stale local copy. The monthly-ID cross-check [48651531889](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48651531889) finds 158,347 distinct 2022–2026 Monthly respondents, all present in the official Background CSV with no country mismatch. This Monthly subset alone exceeds the metadata workbook total by 396. The ECB Microdata Guide defines Background as cumulative and inclusive of respondents who answered at least one core or quarterly module; the metadata total is therefore internally inconsistent with the current microdata under the documented inclusion rule. The likely possibilities are an undercount in the workbook or an undocumented counting rule; the exact cause requires ECB clarification. File hashes and country counts are preserved in `docs/psychobusiness_background_count_reconciliation.md`. The manuscript reports both counts and does not treat the denominators as interchangeable.

## 4. Cross-paper concordance rules

1. Article 1 is the French WPIV panel study (78 waves, waves 4–81); Article 2 is the exploratory multivariate CES programme using eleven countries and specific wave-level linked samples. Their sample sizes and estimates are not expected to match.
2. WPIV's `U_it` is normalized Shannon entropy over its harmonized six-bin French inflation allocation. Article 2's `price_erps`, `home_price_erps` and `income_erps` are separate ordinal uncertainty features built from ten-bin distributions. They are related concepts but not the same measure; Article 2 is not a direct validation of the WPIV entropy coefficient.
3. Article 1's French reference analysis does not support H1 or H2 at the 5% level in the completed run-81 baseline. Article 2's two CCA bridges remain exploratory statistical associations, not validated reflective psychological factors and not causal effects.
4. Do not create a pooled headline conclusion, global Psychobusiness score or causal narrative by combining the two manuscripts.

### Cross-paper comparison table

| Dimension | Article 1 — WPIV | Article 2 — Psychobusiness multivariate | Required interpretation |
|---|---|---|---|
| Geography and period | France; 78 raw monthly waves (4–81), April 2020–September 2026 | Eleven CES countries; principal linked multivariate analysis at wave 81 | Different populations and designs; sample sizes must not be equated. |
| Main analytical sample | M2/M3: 140,352 respondent-wave observations, 13,475 respondents; M3 predictor waves 4–80 | Wave-81 linked sample: 20,035 records; 19,272 complete cases for the multiblock/CCA analysis | Report each sample definition alongside its table. |
| Individual uncertainty | U_it: normalized Shannon entropy over six harmonized probability bins | price_erps, home_price_erps, income_erps: separate ordinal uncertainty features from ten-bin distributions | Related conceptual family, but not the same variable or scale. Article 2 is not a direct replication of the WPIV entropy coefficient. |
| Group-level measure | D_g,-i,t: leave-one-out SD of point inflation expectations within income-quintile-by-wave cells | CCA/MFA components combine Background and Monthly feature blocks | No direct one-to-one equivalence between D_g,-i,t and a canonical component. |
| Outcome | Next-wave household spending expectation C6120(t+1) | Multivariate association structure; external SCE bridge to expectations | Article 2 does not estimate the WPIV spending equation. |
| Main evidence | H1 from M2 and H2 from M3 are not supported at 5% in the French WGT reference analysis | Two regularized canonical associations are reproducible; MFA indicates weak cross-block commonality; one-factor trust CFA is not supported | These findings are not contradictory and do not validate a single global Psychobusiness factor. |
| External evidence | Quarterly employment-probability extension is secondary/exploratory | SCE external bridge is a separate partial association | Neither is causal validation. |

### WPIV same-sample identification diagnostics

The standalone aggregate-only diagnostic run [48655835620](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48655835620) completed on the frozen French M3 sample (140,352 observations; 13,475 respondents; 77 predictor waves). It confirms M0–M3 use the same complete-case sample. Incremental Wald tests show no detectable gain from U_it conditional on M1 (p = 0.154; Δwithin R² = 0.000059) or from μ_g,−i,t and D_g,−i,t jointly conditional on M2 (p = 0.960; Δwithin R² = 0.000008). Within-person variation is present for U_it in 86.3% of repeated respondents and for D_g,−i,t in 100%. The weighted two-way-FE partial correlation between U_it and C1120 is −0.132; the transformed design is full rank (11/11; condition number 3.55). Two-way clustering by respondent and quintile-wave cell leaves U_it (p = 0.161) and D_g,−i,t (p = 0.785) insignificant. These checks argue against no within-person support or severe collinearity as simple explanations, but do not establish causal identification. The complete-case cell effective-N minimum (88.8) is calculated after outcome/control filtering and is distinct from the full-cell threshold (minimum approximately 167) applied when group statistics are constructed.

### CCA estimand reconciliation

The Article 2 CCA results now distinguish two different inferential objects:
- The primary regularized CCA script [run 48595219038](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219038) uses three 70/30 country-stratified partitions. Article 2 reports the median/range of held-out correlations, partition-specific ridge penalties, and raw/Holm-adjusted permutation p-values for both WGT-weighted and unweighted analyses.
- The 199-replicate bootstrap uses one separate 70/30 reference split (seed 20261233; bootstrap resampling seed 20261210). The three-wave bootstrap table and feature-level structure correlations are conditional on this split; they are not the three-partition medians. The manuscript now states this explicitly, and the complete loading supplement reports the split seed and tuning frequencies.

This separation prevents the bootstrap point estimates from being mistaken for the primary three-partition estimates.

### Bibliographic audit

The previously flagged bibliographic records were checked against publisher or journal issue pages: Hotelling (1936), Holm (1979), Nickell (1981), and both parts of Shannon (1948) have matching titles, issue/volume data and page ranges. The CES overview is attributed to Bańkowska et al. (2021), and Georgarakos and Kenny (2022) is cited in both papers. Unused/incomplete references from the earlier drafts (including Bachmann, Dhaene, Manski and Vinod) are not retained. Bibliographies are alphabetized and in-text citations cross-checked. A final journal-style copyedit and a last publisher-page pass for every remaining citation are still required before submission.

### Script-to-table traceability

| Manuscript material | Reproducible script | Output/report |
|---|---|---|
| Article 1 M0–M3, temporal holdout, IQR/MAD, unweighted and quarterly employment analyses | `scripts/run_wpiv.py` | `panel_models.json`, `temporal_holdout.json`, `robust_alternative_models.json`, `unweighted_sensitivity.json`, `quarterly_employment_analysis.json` |
| Article 1 M3 descriptive table | `analysis/wpiv_m3_descriptives.py` | `wpiv_m3_descriptives.json` |
| Article 1 no-lag FE and dynamic-panel GMM diagnostics | `analysis/wpiv_dynamic_panel_bias.py` | `wpiv_dynamic_panel_bias.json` |
| Article 1 economic identification diagnostics (same French M3 sample) | `scripts/economic_identification_diagnostics.py` | `economic_identification_diagnostics.json`; standalone aggregate-only run [48655835620](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48655835620) |
| Article 2 variable coding, linked sample and descriptive statistics | `analysis/psychobusiness_cca_descriptives.py` | `psychobusiness_cca_descriptives_wave81.json`; human-readable codebook and weighted/unweighted descriptives in `docs/psychobusiness_cca_wave81_descriptives.md` |
| Article 2 Background MCA and no-DK sensitivity | Background MCA workflow/scripts | `psychobusiness_background_mca_pilot.json`; run [48571024837](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571024837), artifact [16416298335](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571024837/artifacts/16416298335) |
| Article 2 Background MCA split-half stability | Background MCA stability workflow | `psychobusiness_background_mca_stability.json`; run [48574138020](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48574138020), artifact [16418454177](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48574138020/artifacts/16418454177) |
| Article 2 Monthly qualitative MCA temporal stability | Monthly MCA stability workflow | `psychobusiness_monthly_mca_temporal_stability.json`; run [48576751756](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576751756), artifact [16418403949](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576751756/artifacts/16418403949) |
| Article 2 Monthly probability PCA and ERPS | Monthly probability/ERPS workflows | `psychobusiness_monthly_wave81_probability_block.json`; `psychobusiness_monthly_wave81_probability_erps.json`; runs [48579908058](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579908058) and [48580390398](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48580390398) |
| Article 2 Background–Monthly block associations and holdout | Background–Monthly association workflow | `psychobusiness_background_monthly_wave81_associations.json`; run [48581165966](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581165966), artifact [16422720642](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581165966/artifacts/16422720642) |
| Article 2 temporal cross-block replication (waves 73/76/81) | `scripts/run_background_monthly_temporal_associations.py` | `psychobusiness_background_monthly_temporal_associations.json`; run [48582033857](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48582033857), artifact [16421852690](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48582033857/artifacts/16421852690) |
| Article 2 strict temporal holdout (wave 73 → 81) | `scripts/run_psychobusiness_temporal_holdout.py` | `psychobusiness_temporal_holdout_wave73_to_81.json`; run [48588071969](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588071969), artifact [16426351784](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588071969/artifacts/16426351784) |
| Article 2 country-moderated slopes and interaction tests | `scripts/run_country_moderation_interactions.py` | `psychobusiness_country_moderation_interactions.json`; run [48583003623](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48583003623), artifact [16423755904](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48583003623/artifacts/16423755904) |
| Article 2 primary regularized CCA (three 70/30 partitions) | `scripts/run_psychobusiness_regularized_cca.py` | `psychobusiness_regularized_cca_wave81.json`; three-split medians/ranges and Holm tests reported separately from bootstrap results |
| Article 2 bootstrap structure correlations (one separate 70/30 reference split, seed 20261233) | `scripts/run_psychobusiness_cca_bootstrap.py`; `analysis/export_cca_full_loadings.py` | `psychobusiness_cca_bootstrap_wave81.json`; full loading supplement in `docs/psychobusiness_cca_wave81_full_loadings.md` |
| Article 2 leave-one-country-out predictive validation (six MAM/ERPS outcomes) | `scripts/run_psychobusiness_leave_one_country_out.py` | `psychobusiness_leave_one_country_out_wave81.json`; run [48588712241](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588712241), artifact [16425142162](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588712241/artifacts/16425142162) |
| Article 2 leave-one-country-out regularized CCA | `scripts/run_psychobusiness_loco_cca.py` | `psychobusiness_loco_cca_wave81.json`; run [48596078524](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596078524) |
| Article 2 block-balanced MFA | `scripts/run_psychobusiness_block_balanced_mfa.py` | `psychobusiness_block_balanced_mfa_wave81.json` |
| Article 2 ordinal trust CFA/invariance | `scripts/run_psychobusiness_ordinal_cfa_invariance.R` | `psychobusiness_ordinal_cfa_invariance_trust.json` |
| Article 2 institutional-trust rank PCA and reliability | Monthly wave-80 trust workflow | `psychobusiness_monthly_wave80_trust_block.json`; run [48578467383](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48578467383), artifact [16418874782](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48578467383/artifacts/16418874782) |
| Article 2 trust temporal replication (waves 74/77/80) | Trust temporal replication workflow | `psychobusiness_monthly_trust_temporal_replication.json`; run [48579097119](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579097119), artifact [16421310884](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579097119/artifacts/16421310884) |
| Article 2 SCE external bridge | `scripts/run_nyfed_sce_external_bridge_validation.py` | `nyfed_sce_external_bridge_validation.json` |
| Article 2 Background/metadata denominator reconciliation | `analysis/compare_ecb_metadata_versions.py` | `psychobusiness_current_metadata_reconciliation.json`; detailed country table in `docs/psychobusiness_background_count_reconciliation.md` |



## 5. Release gate — remaining work

- [x] Retrieve and inspect the final WPIV end-to-end artifact from run [48654085370](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370); all workflow stages passed and the aggregate report contains the French and cross-country outputs.
- [x] Reconcile the final French M0–M3 sample, estimates, within-R², no-lag FE sensitivity and economic-identification diagnostics with Article 1; the reported reference estimates and samples match the final JSON.
- [x] Retrieve and inspect the two-lag dynamic GMM artifact from run [48654677331](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654677331); four one-lag specifications fail AR(2), while the two-lag outcome specification passes AR(2)/Hansen diagnostics but remains an unweighted, smaller-sample sensitivity rather than a direct correction of weighted FE.
- [x] Complete Article 2's variable/coding/descriptive appendix, selected canonical structure-loading table, exact ridge/permutation/Holm reporting, MFA and CFA fit indices, and SCE HC3 standard-error cross-check.
- [x] Reopen the primary CCA, 199-replicate bootstrap/full-loading, LOCO, MFA, ordinal CFA/invariance and NY Fed SCE artifacts; the principal displayed numerical results and stated guardrails match the manuscript.
- [x] Generate and link the complete feature-level wave-81 CCA structure-loading supplement from workflow [48653022687](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48653022687); it contains weighted and unweighted structure correlations, bootstrap intervals and sign stability for both components.
- [x] Reconcile the +11,834 Background count discrepancy against the latest official ECB Background CSV and metadata ZIP; all country differences and file hashes are documented. The 158,347 Monthly-ID subset also exceeds the metadata total by 396 while matching Background, confirming an official metadata inconsistency under the ECB guide's cumulative-file definition. The cause remains unexplained and is explicitly disclosed in Article 2.
- [ ] Complete the remaining cell-by-cell audit of every table and numerical claim in both manuscripts against the final JSON/CSV artifacts and corresponding scripts.
- [x] Article 1 Table 1: all eight continuous-variable rows match the dedicated M3 descriptive JSON to displayed precision; corrected the two C6120 metadata labels in the source script. The regeneration attempt failed before runner allocation, so the existing numeric artifact remains the inspected source.
- [x] First-pass reference/terminology and ECB data-use audit: unsupported 'confirmatory' wording is absent from both manuscripts; bibliographies and in-text citations have been cross-checked; both title pages include the required Consumer Expectations Survey keyword and both manuscripts include the exact ECB acknowledgement. [ ] Repeat the final pass after the latest WPIV/GMM outputs are integrated.
- [ ] Freeze both manuscripts only after the above checks pass; leave the WPIV PR draft/open until the scientific review is complete.

**Decision:** the final 10 December WPIV pipeline and two-lag GMM reports have been retrieved and reconciled with Article 1; the Article 2 primary CCA, bootstrap loadings, descriptive appendix and external SCE results are numerically documented. The main model estimates and cohort sample counts match the inspected JSON artifacts. The manuscripts are not yet submission-ready because the full cell-by-cell table/claim audit, final citation/style review and cross-paper consistency pass remain open. The official Background-metadata discrepancy is numerically and source-reconciled, but its underlying ECB counting rule remains unexplained and is transparently disclosed rather than silently corrected.
