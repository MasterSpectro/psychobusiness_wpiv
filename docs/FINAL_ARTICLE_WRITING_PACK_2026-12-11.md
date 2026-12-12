# Final article-writing pack and scientific claim audit
**Date:** 11 December 2026  
**Branch:** `research/psychobusiness-multivariate-validation`  
**Purpose:** consolidate the verified evidence, cross-manuscript rules, official variable definitions, citation checks and remaining release gates for the two WPIV/Psychobusiness articles.

## 1. Editorial decision

The two manuscripts are complementary but estimate different objects. They must remain separate papers with separate abstracts, estimands, sample descriptions and conclusions. Do not pool their coefficients, construct a global Psychobusiness score, or describe either paper as causal or as validation of a universal psychological scale.

- **Article 1 — WPIV:** French monthly panel; tests whether individual inflation-allocation uncertainty and income-quintile-by-wave disagreement add information about next-wave household spending expectations.
- **Article 2 — Psychobusiness multivariate:** exploratory eleven-country CES study; describes multivariate structures and cross-block statistical associations between Background responses and Monthly anticipation features. It does not estimate Article 1's spending equation.

## 2. Article 1 — WPIV: verified writing facts

### 2.1 Sample and measurement
- Raw French monthly audit: 231,240 respondent-wave records, 15,110 distinct respondents, waves 4–81 (78 waves; April 2020–September 2026).
- M0–M3 complete-case estimation sample: **140,352 observations, 13,475 respondents, 77 predictor waves (4–80)**. Each outcome is observed at the next consecutive wave.
- Valid probability allocations: 218,540; excluded invalid/incomplete allocations: 12,700.
- (U_{it}): normalized Shannon entropy over six harmonized inflation scenarios; it is not a continuous-distribution variance, risk-aversion measure or general psychological trait.
- (D_{g,-i,t}): leave-one-out WGT-weighted SD of point inflation expectations within France × income-quintile × wave cells. It is not a measure of perceived peer disagreement or social influence.
- Full-cell effective-N threshold: 100; minimum full-cell ESS = 167.43. Minimum ESS recomputed after complete-case restriction = 88.85; these denominators must not be conflated.
- **Official CES definitions corrected in the script, manuscript and descriptive appendix:**
  - C6120: expected household spending over the next 12 months (open-ended). C6120(t+1) is the next-wave expectation, not realized spending.
  - C3010: own household financial situation over the past 12 months.
  - C3110: expected own household financial situation over the next 12 months.
  These are household-finance variables, not a measure of the current national economic situation.

### 2.2 Primary results and defensible wording
- H1, (U_{it}) in M2: β = −0.2549, respondent-clustered SE = 0.1786, p = 0.154.
- H2, (D_{g,-i,t}) in M3: β = +0.00750, SE = 0.02988, p = 0.802.
- (U_{it}) in M3: β = −0.2548, p = 0.153.
- M0–M3 all use the same 140,352-observation sample; within R² rises only from 0.02472 (M0) to 0.02516 (M3).
- Unweighted H1 on the same 140,352-observation panel: β = −0.3483, respondent-clustered SE = 0.1575, 95% Wald CI [−0.6570, −0.0396], p = 0.0270 (run 48654085370, `unweighted_sensitivity.json`). This is a same-panel weighting sensitivity, not independent replication; the primary WGT estimate remains non-significant.
- Two-way respondent × wave clustering: H1 p = 0.149; H2 p = 0.813. The reference conclusion is unchanged.
- Twelve-wave holdout: M0–M3 MAE = 3.3105, 3.3085, 3.3114, 3.3071; RMSE = 7.5733, 7.5803, 7.5813, 7.5808. Do not claim meaningful predictive improvement.
- Alternative leave-one-out dispersion: weighted IQR p = 0.583; weighted MAD p = 0.250. H2 remains unsupported.
- No-lag same-sample sensitivity: U coefficient −0.3242 (p = 0.0849); it is a specification sensitivity, not a Nickell-bias correction.
- Dynamic panel: all four one-lag difference-GMM specifications fail AR(2). The two-lag candidate passes AR(2) (p = 0.515) and Hansen (p = 0.311), but is unweighted, uses N = 82,197, omits the primary age controls and adds a second outcome lag. It is not a like-for-like correction of the WGT-FE estimand.
- **Two different joint tests must be named precisely:** the run-81 joint test of H1 and H2 (U and D) is χ²(2) = 2.096, p = 0.351; the separate incremental test of the two group-level terms (leave-one-out mean and D) conditional on M2 is χ²(2) = 0.081, p = 0.960. They test different term sets and are not contradictory.
- International WPIV estimates remain exploratory: pooled U associations are negative in the six- and eleven-country cohorts, but do not overwrite the French reference benchmark.

### 2.3 Table 1 descriptive values
Same complete-case sample (N = 140,352); values in the manuscript and descriptive appendix agree with verified artifact 16456871787:
- C6120(t+1): unweighted mean 2.390, SD 7.997; WGT mean 2.301, SD 7.933.
- C6120(t): unweighted mean 2.463, SD 8.118; WGT mean 2.369, SD 8.113.
- C1120: unweighted mean 4.056, SD 6.291; WGT mean 3.969, SD 6.238.
- (U_{it}): unweighted mean 0.293, SD 0.283; WGT mean 0.293, SD 0.285.
- (mu_{g,-i,t}): unweighted mean 3.892, SD 1.159; WGT mean 3.867, SD 1.152.
- (D_{g,-i,t}): unweighted mean 6.682, SD 1.957; WGT mean 6.720, SD 1.964.
- C3010: unweighted mean 2.629, SD 0.855; WGT mean 2.655, SD 0.845.
- C3110: unweighted mean 2.687, SD 0.850; WGT mean 2.714, SD 0.848.
- C6120 and C1120 endpoints −100/+100 are retained as recorded; do not silently winsorize them.

### 2.4 Secondary extension
Quarterly Q2302 and Q2352 are subjective three-month job-finding/job-loss probabilities, not observed employment transitions. Q2302 has weak repeated-panel support (711/1,301 complete-case respondents are singletons) and must remain low-support exploratory evidence. Q2352 has better repeated support but is still secondary. Neither changes H1/H2.

## 3. Article 2 — Psychobusiness multivariate: verified writing facts

### 3.1 Scope and sample
- Eleven CES countries: AT, BE, DE, EL, ES, FI, FR, IE, IT, NL, PT.
- Main linked wave-81 data: 20,035 monthly-background matches; 19,272 complete cases for CCA/MFA.
- Background MCA: N = 165,882; total inertia 4.10; first five axes cumulative 18.44%; split-half profile correlations approximately 0.994–1.000.
- Monthly qualitative MCA, wave 81: N = 20,035; total inertia 3.6154; first five axes cumulative 30.77%.
- Block-balanced MFA: first five axes cumulative 19.24%; Background–Monthly score correlation on axis 1 = 0.168 (weighted), modest rather than evidence of a dominant common factor.
- Trust items are available in waves 74, 77 and 80, not wave 81. Alpha ≈ 0.939–0.941 and PC1 ≈ 80.56–80.91% show observed coherence, but do not validate a reflective factor.
- Ordinal one-factor trust CFA is **not accepted**: global robust RMSEA = 0.3216 despite CFI = 0.9867, TLI = 0.9734 and SRMR = 0.0291. Keep the five institutional-trust items separate; do not report a latent trust score or latent mean comparisons.

### 3.2 Cross-block associations
- Wave-81 regularized CCA weighted test-correlation medians across three 70/30 partitions: C1 = 0.258; C2 = 0.175. Unweighted medians: C1 = 0.2825; C2 = 0.1847. Holm-adjusted p = 0.006 for C1/C2 in each partition at the 499-permutation resolution. Describe these as statistically reproducible but modest associations.
- 199-replicate country-stratified bootstrap: the first two component intervals remain positive across waves 73, 76 and 81, in weighted and unweighted regimes. These are structure correlations between variables and canonical scores, not raw canonical coefficient weights.
- Leave-one-country-out CCA, wave 81: weighted median C1 = 0.2445 and C2 = 0.1791. C1 is Holm-significant in 11/11 countries; C2 is positive in 11/11 and significant in 10 or 11 depending on wave. State the distinction between positive sign and statistical significance.
- Background–Monthly weighted R² in wave 81: 3.41%–6.95%. Country-stratified random holdout R²: 2.15%–6.22%. These are modest associations, not high-precision individual prediction.
- Strict temporal holdout wave 73 → 81, new respondents (N = 10,895): test R² spans 1.77%–4.03%; report outcome-specific values and avoid a blanket predictive-success claim.
- Leave-one-country-out prediction: positive incremental weighted R² for five of six outcomes; absolute pooled R² is negative for home-price MAM and income MAM. Transferability is partial and outcome-dependent.
- External NY Fed SCE bridge: 1,551 new respondents in Jan 2025–Jan 2026 and 8,184 in 2020–2024. Negative associations of numeracy/financial literacy with Q9 IQR and variance are external conceptual support only. SCE measures are not CES ERPS equivalents and do not replicate the full CCA.

### 3.3 Interpretation boundaries
- Keep the two statistical bridges as empirical associations: (i) knowledge-response profiles with probabilistic expectation dispersion; (ii) Background attitude/trust/knowledge profiles with contrasts across anticipation domains.
- Do not call the CCA/MFA axes validated psychological factors, national psychological types, or causal mechanisms.
- No global Psychobusiness index, universal typology or single reflective psychological scale is supported by the current evidence.
- ESS Round 11 external validation of institutional vs interpersonal trust remains unexecuted and must remain in future work, not the results.

## 4. Reference and source audit

### 4.1 CES source requirements
The ECB's current CES microdata guidance requires the data source to be identified as “ECB Consumer Expectations Survey”, the exact acknowledgement below, and recommends the title-page keyword “Consumer Expectations Survey” plus citations to ECB (2021), ECB (2024) and Georgarakos & Kenny (2022):
> This paper uses data from the ECB Consumer Expectations Survey.

Article 1 now has the title-page keyword; Article 2 already carries it in its front matter. Both manuscripts contain the exact acknowledgement. Both reference lists include the three recommended CES publications. Before submission, send a copy of the completed research to the CES team and respect the non-redistribution conditions.

### 4.2 Bibliographic checks completed against publisher/official records
- Bańkowska et al. (2021), ECB Occasional Paper No. 287: title, authorship and publication verified.
- Georgarakos & Kenny (2022), *Journal of Monetary Economics*, 129, S1–S14, DOI 10.1016/j.jmoneco.2022.02.007: verified.
- ECB (2024) CES methodological information: official CES page confirms the required source citation and acknowledgement.
- ECB (2026a) CES Microdata Guide: C6120 definition and the WGT blending/calibration description verified in the guide. The guide states that weights blend probability and non-probability samples and are calibrated on age, gender and region.
- Dimou, Dossche, Hütten & Kocharkov (2026), ECB Economic Bulletin, Issue 1/2026: official article and author list verified. It concerns perceived household financial uncertainty, spending and saving; do not describe it as an experiment on inflation uncertainty.
- Kostyshyna & Petersen, NBER Working Paper 32939: 2024 issue date, revised July 2026 and DOI 10.3386/w32939 verified. The relevant finding is lower subsequent durable and non-durable purchases in transaction data, not simply a reduction in planned spending. Article 1 wording has been corrected.
- Krüger & Pavlova (2024), *International Journal of Forecasting*, 40(2), 796–810, DOI 10.1016/j.ijforecast.2023.06.001: verified.
- Zhao (2022), *Journal of Forecasting*, 41(4), 810–828, DOI 10.1002/for.2834: verified.
- Abdi, Williams & Valentin (2013), WIREs Computational Statistics, 5(2), 149–179, DOI 10.1002/wics.1246: verified.
- Tenenhaus & Tenenhaus (2011), *Psychometrika*, 76(2), 257–284, DOI 10.1007/s11336-011-9206-8; Tenenhaus, Tenenhaus & Groenen (2017), *Psychometrika*, 82(3), 737–777, DOI 10.1007/s11336-017-9573-x: verified.
- Wu & Estabrook (2016), *Psychometrika*, 81(4), 1014–1045, DOI 10.1007/s11336-016-9506-0: verified.
- Knekta, Runyon & Eddy (2019), *CBE—Life Sciences Education*, 18(1), rm1, DOI 10.1187/cbe.18-04-0064: verified.

The remaining classical-method references have now also been checked against publisher or institutional records: Arellano–Bond (1991), Nickell (1981), Roodman (2009), Shannon (both 1948 parts), Cronbach (1951), Kuder–Richardson (1937), Holm (1979; no DOI listed in the checked record), Hotelling (1936), Putnick–Bornstein (2016), Stefana et al. (2024), Greenacre (2017, 3rd edition; ISBN rather than DOI) and Le Roux–Rouanet (2010). The recorded journal/volume/pages/DOIs match the sources inspected. An author-level citation-to-bibliography crosswalk has now been run on both manuscripts: each listed author group appears in the text and the corresponding bibliography, and the two previously orphaned WPIV references (D’Acunto–Weber and Dimou et al.) plus the Article 2 measurement-guidance references (Knekta et al. and Stefana et al.) have been connected to relevant claims. The remaining copy-editing control is a year-level citation/style pass against the target journal; no unverified DOI is to be invented.

## 5. Changes made on the research branch on 11 December 2026
1. Article 1 Table 1 now labels C3010 and C3110 using the official household-finance definitions.
2. Article 1 discussion now describes the Kostyshyna–Petersen evidence as subsequent realized durable/non-durable purchases, not merely planned spending.
3. Article 1's weight-method citation now points to the CES Microdata Guide (ECB, 2026a), which actually documents the blended WGT construction; the unrelated aggregate-statistics guide reference was removed from that bibliography.
4. Article 1 front matter now includes the CES title-page keyword.
5. `analysis/wpiv_m3_descriptives.py` now uses the corrected labels for C6120, C3010 and C3110.
6. `docs/wpiv_french_m3_descriptives.md` is corrected and is the authoritative human-readable descriptive appendix pending a fresh JSON artifact.

## 6. Remaining release gates — do not mark complete
- GitHub Actions run 48704819036 ended in failure on attempt 4; its job record reports no completed steps and the logs are not retrievable, so a runner/startup issue is suspected but not independently confirmed. The old workflow artifact 16456871787 still contains stale variable-label metadata. A corrected machine-readable summary, `docs/wpiv_french_m3_descriptives_corrected.json`, and the corrected Markdown appendix/script are committed. The JSON summary carries forward verified numeric values and corrects labels; **it is not a fresh raw-microdata workflow artifact**. A new workflow execution remains required to regenerate the full raw-data output.
- Run a new M3 descriptive workflow when GitHub can allocate a runner; verify the full regenerated JSON labels, wave-support payload and numerical equality against the 140,352-observation reference sample.
- Complete a final table/script/narrative audit after that artifact is available, including a fresh check of all appendix links and reference-list citation matching.
- The repository is private. A public versioned code/reproducibility release or archived package is required before journal submission; CES/SCE microdata must not be redistributed.
- No merge, publication freeze or submission readiness declaration is authorized until every release gate is closed.
