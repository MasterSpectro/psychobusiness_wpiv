# Cross-manuscript reconciliation — WPIV and Psychobusiness multivariate

**Date:** 10 December 2026  
**Branch reviewed:** `research/psychobusiness-multivariate-validation`  
**Commit reviewed:** `7461ee10a723e341ae64511b7057e115d3aa5220`  
**Status:** audit in progress; neither manuscript is cleared for submission.

## 1. Workflow status and source hierarchy

The latest WPIV end-to-end workflow is GitHub Actions run [48642938791](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48642938791), run number 87. At the last status check (10 December 2026, 20:59 UTC), it was still `in_progress` and had uploaded no artifact. The following stages had completed successfully: scientific unit tests; French CES audit, feature construction and descriptives; exploratory economic-identification diagnostics; and cross-country coverage/comparability audit. The country-specific and pooled international estimation stage was still running. The aggregate report upload had not yet run. Therefore run 87 is not a final report and must not yet be cited as a completed validation.

The latest completed end-to-end WPIV baseline inspected here is run [48499901363](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48499901363), run 81, artifact [16386520906](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48499901363/artifacts/16386520906). Its ZIP was downloaded and the JSON/CSV outputs inspected. Run 87 must supersede or confirm this baseline before the WPIV manuscript is frozen.

## 2. Article 1 — WPIV: verified baseline and unresolved work

### 2.1 French sample and M0–M3 comparability

Run 81 reports 231,240 French respondent-wave records, 15,110 distinct respondents, 78 waves (4–81), 218,540 valid probability allocations and 12,700 invalid allocations. There are no duplicate respondent-wave keys. The complete-case model sample is 140,352 observations.

The run-81 `panel_models.json` contains both `individual_sample` and `group_sample` model blocks. In the group block, M0–M3 all have N = 140,352; their within-R² values are:

| Model | N | Within R² |
|---|---:|---:|
| M0 | 140,352 | 0.024719 |
| M1 | 140,352 | 0.025095 |
| M2 | 140,352 | 0.025154 |
| M3 | 140,352 | 0.025162 |

Thus the manuscript's same-sample nested comparison is supported by run 81. The wording that M3 uses a narrower subset should be qualified: in this run, the French audit found zero measurement cells below the effective-N threshold, and M2/M3 have identical N.

H1's stated primary coefficient comes from M2: U_it = −0.254909, respondent-clustered SE = 0.178641, p = 0.153601. In M3, U_it = −0.254794 (p = 0.153343) and D_gt = +0.007496 (SE = 0.02988, p = 0.801935). The manuscript's rounded M2 and M3 values are consistent with the JSON; the text/table should explicitly distinguish the H1 M2 estimate from the corresponding U_it coefficient retained in M3. Run 81's French two-way respondent/wave sensitivity gives p = 0.149 for H1 and p = 0.813 for H2; the joint Wald test is χ²(2) = 2.096, p = 0.351.

### 2.2 International cohort composition

The six-country cohort is Belgium, Germany, Spain, France, Italy and the Netherlands. The eleven-country cohort adds Austria, Greece, Finland, Ireland and Portugal. The run-81 report and current manuscript distinguish reference M3 from the stricter effective-N support sensitivity:

| Cohort | Reference M3 N | Strict M3 N | Strict respondents |
|---|---:|---:|---:|
| Six countries | 706,243 | 659,711 | 60,351 |
| Eleven countries | 649,581 | 568,239 | 66,946 |

These international estimates remain exploratory and non-causal. They must not be merged into the French confirmatory result.

### 2.3 Outstanding Article 1 requirements

The manuscript still needs:
1. a descriptive-statistics table sourced from the final run-87 report (the current prose sample counts do not replace a variable-level table);
2. a model excluding the lagged outcome control C6120_t;
3. an explicit dynamic-panel bias assessment/correction for the respondent fixed-effects model containing the lagged dependent variable (Nickell-bias issue);
4. a final confirmation of the exact M3 sample and coefficients from run 87.

The new `economic_identification_diagnostics.py` step completed successfully in run 87, but its JSON has not yet been uploaded. Its same-M3-sample nested models, incremental tests, within-person variation, partial U_it/C1120 association, transformed-design diagnostics and cell-cluster sensitivity must be inspected before writing its numerical findings. It does not, by itself, replace the no-lag and Nickell-bias work above.

Two additional aggregate-only workflows were added on the research branch. The first M3 descriptive run [48648063522](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648063522) is **superseded and not admissible**: it omitted the official 2020–2021 monthly downloads and covered only waves 25–80 (N = 113,528; 12,537 respondents). Corrected run [48648410464](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648410464) completed successfully after downloading the official 2020 and 2021 files. Its M3 descriptive sample is N = 140,352, 13,475 respondents and 77 origin waves (4–80), exactly matching the run-81 M0–M3 model sample. Table 1 is now inserted into the WPIV manuscript and the full [M3 descriptive appendix](wpiv_french_m3_descriptives.md) is committed.

The first dynamic-panel run [48647956624](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48647956624) did not upload an artifact because pydynpd rejected the lag syntax. Run [48648317499](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648317499) exposed a NumPy 2.5 incompatibility in pydynpd's use of `np.in1d`; it is superseded. Run [48648561548](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648561548) produced valid same-sample no-lag FE estimates (N = 140,352) but its GMM submodels still failed because of the NumPy API removal. The WGT no-lag M3 estimate is U_it = −0.32425 (SE = 0.18817, p = 0.0849) and D_gt = +0.02140 (SE = 0.03136, p = 0.4950); two-way clustered p-values are 0.0883 and 0.5130. These results are now included in Article 1 Section 5.5 and are explicitly labelled a specification sensitivity, not a Nickell correction.

The corrected GMM run [48648959662](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648959662) used NumPy 1.26.4 and completed, but neither standard specification passes serial-correlation diagnostics: lag window 2–3 has N = 95,281, 13,475 groups, 91 instruments, Hansen p = 0.050 and AR(2) p = 0.005; lag window 2–4 has 99 instruments, Hansen p < 0.001 and AR(2) p = 0.023. The deeper-lag run [48651640569](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48651640569) also fails AR(2): lag 3–5 has N = 94,684, 98 instruments, Hansen p = 0.591, AR(2) p < 0.001; lag 3–6 has 106 instruments, Hansen p = 0.354, AR(2) p < 0.001. Instrument counts are below the 13,475 groups in all four specifications, so instrument proliferation is not the immediate issue; AR(2) rejects in every case. The GMM estimates, including the isolated significant D coefficient in the invalid 3–5 model, are not admissible and are not interpreted as substantive evidence or a Nickell-bias correction. The lag-alignment check is exact for 113,053 consecutive pairs. A final diagnostic specification adds a second lag of the dependent variable to address possible omitted second-order dynamics; it is running in [48654677331](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654677331). The estimator remains unweighted and is not a replacement for WGT-weighted FE.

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
| Article 2 primary regularized CCA (three 70/30 partitions) | `scripts/run_psychobusiness_regularized_cca.py` | `psychobusiness_regularized_cca_wave81.json`; three-split medians/ranges and Holm tests reported separately from bootstrap results |
| Article 2 bootstrap structure correlations (one separate 70/30 reference split, seed 20261233) | `scripts/run_psychobusiness_cca_bootstrap.py`; `analysis/export_cca_full_loadings.py` | `psychobusiness_cca_bootstrap_wave81.json`; full loading supplement in `docs/psychobusiness_cca_wave81_full_loadings.md` |
| Article 2 leave-one-country-out CCA | `scripts/run_psychobusiness_loco_cca.py` | `psychobusiness_loco_cca_wave81.json` |
| Article 2 block-balanced MFA | `scripts/run_psychobusiness_block_balanced_mfa.py` | `psychobusiness_block_balanced_mfa_wave81.json` |
| Article 2 ordinal trust CFA/invariance | `scripts/run_psychobusiness_ordinal_cfa_invariance.R` | `psychobusiness_ordinal_cfa_invariance_trust.json` |
| Article 2 SCE external bridge | `scripts/run_nyfed_sce_external_bridge_validation.py` | `nyfed_sce_external_bridge_validation.json` |
| Article 2 Background/metadata denominator reconciliation | `analysis/compare_ecb_metadata_versions.py` | `psychobusiness_current_metadata_reconciliation.json`; detailed country table in `docs/psychobusiness_background_count_reconciliation.md` |



## 5. Release gate — remaining work

- [ ] Retrieve the latest full WPIV pipeline artifact from run [48649474019](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48649474019); the earlier run 48642938791 is superseded. Run 48649474019 remains in progress.
- [ ] Reconcile the final run-88 M0–M3 table and economic-identification diagnostics with Article 1; the descriptive table now matches the completed run-81 baseline sample exactly.
- [ ] Review the two-lag dynamic GMM diagnostic from run [48654677331](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654677331); all four one-lag difference-GMM windows (2–3, 2–4, 3–5, 3–6) failed AR(2), so none is a valid Nickell-bias correction.
- [x] Complete Article 2's variable/coding/descriptive appendix, selected canonical structure-loading table, exact ridge/permutation/Holm reporting, MFA and CFA fit indices, and SCE HC3 standard-error cross-check.
- [x] Generate and link the complete feature-level wave-81 CCA structure-loading supplement from workflow [48653022687](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48653022687); it contains weighted and unweighted structure correlations, bootstrap intervals and sign stability for both components.
- [x] Reconcile the +11,834 Background count discrepancy against the latest official ECB Background CSV and metadata ZIP; all country differences and file hashes are documented. The 158,347 Monthly-ID subset also exceeds the metadata total by 396 while matching Background, confirming an official metadata inconsistency under the ECB guide's cumulative-file definition. The cause remains unexplained and is explicitly disclosed in Article 2.
- [ ] Check every table cell and numerical claim in both manuscripts against the final JSON/CSV artifacts and corresponding scripts.
- [x] First-pass reference/terminology and ECB data-use audit: unsupported 'confirmatory' wording is absent from both manuscripts; bibliographies and in-text citations have been cross-checked; both title pages include the required Consumer Expectations Survey keyword and both manuscripts include the exact ECB acknowledgement. [ ] Repeat the final pass after the latest WPIV/GMM outputs are integrated.
- [ ] Freeze both manuscripts only after the above checks pass; leave the WPIV PR draft/open until the scientific review is complete.

**Decision:** the run-81 baseline and M3 descriptive table are reproducible; the Article 2 multivariate and SCE results are numerically documented and cross-checked. The manuscripts are not yet submission-ready. The latest full WPIV run, the two-lag GMM diagnostic and the final reference/table audit remain release blockers. The independent economic-identification report is complete and its same-sample findings have been integrated into Article 1. The economic-identification step itself has completed in run [48649474019](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48649474019); a standalone aggregate-only workflow [48655835620](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48655835620) was launched to retrieve and inspect that report independently of the long cross-country estimation stage. The official Background-metadata discrepancy is numerically and source-reconciled, but its underlying ECB counting rule remains unexplained and is transparently disclosed rather than silently corrected.
