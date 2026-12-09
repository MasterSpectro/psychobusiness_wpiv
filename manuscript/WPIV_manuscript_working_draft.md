# From Aggregate Sentiment to the Distribution of Beliefs

## Individual Inflation Expectations, Subjective Uncertainty and Household Spending Expectations: Evidence from the ECB Consumer Expectations Survey

**Tété Etonam Kondo**  
Independent Researcher, Togo  
Psychobusiness Research Programme

**Working manuscript — version 0.2 (9 December 2026)**  
**Status:** empirical working draft; the French monthly pipeline, joint test, leave-one-out dispersion alternatives and specified secondary analyses have passed the recorded end-to-end validation. The quarterly employment-probability extension has preliminary estimates, but its current implementation and new panel-support diagnostics still require a fresh GitHub Actions run. International replication remains open.

---

## Abstract

This paper examines whether the distribution of household inflation expectations contains information about subsequent household spending expectations beyond point inflation expectations and observed economic characteristics. Using the French monthly microdata of the ECB Consumer Expectations Survey (CES), the analysis distinguishes individual subjective uncertainty from disagreement across respondents. Individual uncertainty is measured as normalized Shannon entropy over six harmonized probability categories. Group disagreement is measured as the survey-weighted standard deviation of point inflation expectations within income-quintile-by-wave cells, with leave-one-out statistics used to avoid mechanical self-inclusion. The primary outcome is the respondent's household spending expectation at the next monthly wave.

The automated audit currently covers 78 monthly waves, from April 2020 to September 2026, and identifies 231,240 French respondent-wave records and 15,110 distinct respondents. The complete-case panel estimation sample contains 140,352 observations. In the survey-weighted fixed-effects specification, the coefficient on individual uncertainty is negative but not statistically significant (β = −0.255, p = 0.154). The coefficient on group disagreement is also not statistically significant (β = 0.0075, p = 0.802). The unweighted sensitivity produces a statistically significant coefficient for individual uncertainty (p = 0.027), indicating sensitivity to weighting. The joint asymptotic Wald test of U_it and D_gt is not significant (χ²(2) = 2.096, p = 0.351). A twelve-wave temporal holdout shows no material improvement in predictive performance from adding the distributional measures. These findings provide no robust confirmatory support for H1 or H2 in the current French specification. They do not constitute a test of the broader Psychobusiness framework.

**Keywords:** Consumer Expectations Survey; inflation expectations; subjective uncertainty; disagreement; household spending expectations; panel data; entropy.

---

## 1. Introduction

Household expectations are often summarized through point forecasts, means, medians or net balances. Such aggregates are useful, but they can conceal two distinct features of beliefs. First, an individual respondent may distribute probability diffusely across several possible inflation outcomes. Second, respondents may disagree with one another about the point value of future inflation. These phenomena operate at different levels: subjective uncertainty is intra-individual, whereas disagreement is inter-individual.

This paper tests whether these distributional characteristics provide incremental information about subsequent household spending expectations. The empirical design is deliberately narrow. It does not attempt to measure a general psychological state, infer risk aversion from probability allocations, or validate the entire Psychobusiness framework. It tests two observable propositions using the CES.

The first hypothesis concerns individual subjective uncertainty. The second concerns disagreement among respondents in income groups. Both are evaluated conditional on prior spending expectations, point inflation expectations and economic controls.

## 2. Data and sample

### 2.1. ECB Consumer Expectations Survey

The CES is an online survey of adult consumers covering inflation, consumption, income, housing, labour-market conditions and other economic topics. The monthly microdata include respondent identifiers and wave identifiers that permit panel linkage. The official guide identifies A0010 as the respondent identifier, A0020 as country, A0030 as wave, and WGT as the monthly weight.

The main analysis is restricted to France. The automated pipeline downloads the official monthly files for 2020 and 2021 at execution time and combines them with the 2022–2026 monthly files already held in the project repository. The current audited coverage runs from wave 4 (April 2020) through wave 81 (September 2026), covering 78 waves.

The audit identifies 231,240 French respondent-wave records and 15,110 distinct respondents. The background file contains 24,457 French respondents and matches 100% of the monthly records on A0010/A0020. A total of 162,387 consecutive-wave links are available for the primary t-to-t+1 outcome construction. The complete-case panel sample used in the initial M0–M3 run contains 140,352 observations.

### 2.2. Survey weights and sample limitations

The main specifications use WGT as analytical weights and cluster standard errors by respondent. The CES weights combine probabilistic and non-probabilistic panel components and are calibrated on observed demographic characteristics. They should not be interpreted as eliminating all selection bias. The weighted least-squares implementation is not a full design-based estimator incorporating all possible survey design features.

The main time-varying control set uses C3010, C3110, B7040_QUINTILE and the four-category A1010_AGE_PREC variable (1 = 18–34, 2 = 35–49, 3 = 50–70, 4 = 71+). The background module is linked on A0010 and A0020 to obtain gender, household size, education, risk attitudes and trust. Gender, education and household size are time-invariant in this file and are absorbed by respondent fixed effects. B4050 and B4100 are reserved for exploratory respondent-level associations. EMP_STATUS is not included in the full-period main specification because the harmonized monthly recode begins at wave 32; it is reserved for post-wave-32 sensitivity analysis.

### 2.3. Questionnaire break in probability allocations

The CES uses C1150 through wave 30 and C1152 from wave 31 onward. The two instruments contain different numbers of response categories. Their raw entropies are therefore not directly comparable. The pre-specified harmonization maps both instruments into six common scenarios:

| Common scenario | C1150 (waves ≤ 30) | C1152 (waves ≥ 31) |
|---|---|---|
| Strong decline (≤ −4%) | 7 + 8 | 8 + 9 + 10 |
| Decline (−4% to −2%) | 6 | 7 |
| Slight decline (−2% to 0%) | 5 | 6 |
| Slight increase (0% to +2%) | 4 | 5 |
| Increase (+2% to +4%) | 3 | 4 |
| Strong increase (≥ +4%) | 1 + 2 | 1 + 2 + 3 |

The pipeline verifies that the original allocation is complete, non-negative, bounded between 0 and 100, and sums to 100 within a tolerance of one percentage point. Incomplete or invalid allocations are excluded rather than silently redistributed. Accepted vectors within the tolerance are normalized to sum to one before entropy is calculated.

## 3. Measurement

### 3.1. Individual subjective uncertainty

Let q_ikt denote the probability assigned by respondent i at wave t to harmonized inflation scenario k, where k = 1,…,6. Individual subjective uncertainty is defined as normalized Shannon entropy:

\[
U_{it}=-\frac{\sum_{k=1}^{6}q_{ikt}\ln(q_{ikt})}{\ln(6)}.
\]

The measure lies between zero and one. A value near zero indicates concentration on one scenario; a value near one indicates a more diffuse allocation. The convention 0 ln(0) = 0 is applied. This measure captures uncertainty expressed in the respondent's probability allocation; it is not an objective measure of inflation uncertainty, a general psychological trait, or a measure of risk aversion.

The audit finds 218,540 valid probability allocations and 12,700 excluded allocations across the French monthly records in the current run.

### 3.2. Point expectations and group disagreement

C1120 is used as the respondent's point inflation expectation. The analysis does not reconstruct point expectations from category midpoints because the extreme probability categories are open-ended.

For group g, defined as a France-by-income-quintile-by-wave cell, the weighted mean point expectation is:

\[
\mu_{gt}=\frac{\sum_{i\in g,t}w_{it}C1120_{it}}{\sum_{i\in g,t}w_{it}}.
\]

Group disagreement is the WGT-weighted standard deviation of C1120 within that cell:

\[
D_{gt}=\sqrt{\frac{\sum_{i\in g,t}w_{it}(C1120_{it}-\mu_{gt})^2}{\sum_{i\in g,t}w_{it}}}.
\]

For each respondent-level model observation, the group mean and standard deviation are recomputed leave-one-out, excluding respondent i from the cell. This prevents the respondent's own point expectation from contributing mechanically to the contextual regressor. Group-wave cells with effective sample size below 100 are excluded from confirmatory H2 estimation. In the audited data, all five income-quintile cells per wave exceed this threshold; the minimum effective cell size is approximately 167.

Two alternative dispersion proxies are estimated in separate M3 specifications on the same complete-case sample. The leave-one-out weighted IQR is the difference between the 75th and 25th weighted inverse-empirical-CDF quantiles after excluding respondent i. The leave-one-out weighted MAD is the weighted median of absolute deviations after excluding respondent i from the deviation distribution; the common center is the full-cell weighted median. This fixed-center convention is stated explicitly because recomputing a separate center for every respondent would define a different estimator. Neither alternative replaces the confirmatory leave-one-out weighted standard deviation.

## 4. Hypotheses and empirical strategy

### 4.1. Primary outcome

The primary dependent variable is C6120 observed at the next consecutive monthly wave, t+1. It records the respondent's expected percentage change in total household spending over the next twelve months. It is an expectation, not realized consumption or observed transactions.

C6020 at t+12, which records retrospective household spending perceptions over the previous twelve months, is a secondary outcome and is not substituted for C6120.

### 4.2. Confirmatory hypotheses

**H1 — Individual subjective uncertainty.** U_it provides incremental information about C6120_i,t+1 conditional on C1120_i,t, C6120_i,t and observed economic controls.

**H2 — Group disagreement.** D_gt provides incremental information about C6120_i,t+1 conditional on the leave-one-out group mean of C1120, U_it and observed economic controls.

The hypotheses are tested separately and jointly. No universal coefficient sign is imposed: uncertainty may delay, reduce or redirect spending depending on liquidity constraints, income expectations and the economic environment.

### 4.3. Nested panel models

The nested specifications are:

- **M0:** C6120_i,t, controls, respondent fixed effects and wave fixed effects.
- **M1:** M0 + C1120_i,t.
- **M2:** M1 + U_it.
- **M3:** M2 + leave-one-out group mean C1120 + leave-one-out D_gt.

The control set includes C3010, C3110, B7040_QUINTILE and age-group indicators. The primary estimator is weighted least squares with respondent and wave fixed effects. Standard errors are clustered by respondent. Two-way clustering by respondent and wave is reported as a sensitivity check.

H1 is evaluated in the complete-case individual panel sample. H2 and M3 are evaluated in the subset with valid leave-one-out group statistics and effective group sample size of at least 100. The current run contains 140,352 observations in each estimation sample.

### 4.4. Temporal holdout

The final twelve available predictive-origin waves are reserved for temporal evaluation. No random train/test split is used. The forecasting specification uses respondent effects, a deterministic time trend and calendar-month seasonality; future wave fixed effects are not estimated from the training period. Performance is compared using MAE, RMSE and signed prediction error.

## 5. Results

### 5.1. Main weighted fixed-effects estimates

The first complete end-to-end estimation run produced the following confirmatory coefficients:

| Hypothesis / variable | Coefficient | Clustered SE | p-value |
|---|---:|---:|---:|
| H1: U_it in M2 | −0.2549 | 0.1786 | 0.154 |
| H2: D_gt in M3 | +0.00750 | 0.02988 | 0.802 |

The H1 coefficient is negative but not statistically distinguishable from zero at conventional levels. The H2 coefficient is small and statistically insignificant. The group mean of C1120 is also insignificant in M3 (p = 0.985).

The nested model sequence is summarized below.

| Model | N | Within R² | C1120 coefficient (p) | U_it coefficient (p) | Group mean coefficient (p) | D_gt coefficient (p) |
|---|---:|---:|---:|---:|---:|---:|
| M0 | 140,352 | 0.02472 | — | — | — | — |
| M1 | 140,352 | 0.02510 | +0.0217 (0.184) | — | — | — |
| M2 | 140,352 | 0.02515 | +0.0205 (0.215) | −0.2549 (0.154) | — | — |
| M3 | 140,352 | 0.02516 | +0.0205 (0.214) | −0.2548 (0.153) | −0.00205 (0.985) | +0.00750 (0.802) |

The within R-squared rises from 0.02472 in M0 to 0.02516 in M3. The increase is small and should not be interpreted as evidence of meaningful predictive improvement.

### 5.2. Weighting sensitivity

The unweighted sensitivity produces a negative H1 coefficient with p = 0.027, whereas the weighted primary estimate has p = 0.154. The statistical support for H1 is therefore sensitive to the weighting choice. This is not sufficient to claim robust support for H1. H2 remains statistically insignificant in the unweighted specification (p = 0.520).

Two-way respondent-and-wave clustered standard errors leave the main inference unchanged: the p-value for U_it is approximately 0.149 and that for D_gt approximately 0.813.

### 5.3. Out-of-period predictive performance

The first twelve-wave holdout contains 12,825 test observations. The results are:

| Model | MAE | RMSE |
|---|---:|---:|
| M0 | 3.3105 | 7.5733 |
| M1 | 3.3085 | 7.5803 |
| M2 | 3.3114 | 7.5813 |
| M3 | 3.3071 | 7.5808 |

M3 has a marginally lower MAE than M0 but a slightly higher RMSE. The differences are very small. The current holdout therefore provides no persuasive evidence that the distributional measures materially improve out-of-period prediction.

### 5.4. Alternative leave-one-out dispersion measures

The robustness pipeline replaces the leave-one-out weighted standard deviation with two alternative group-dispersion measures, one at a time. Both specifications use the same 140,352 observations and 13,475 respondents as the main complete-case estimation sample.

| Alternative M3 regressor | Weighted coefficient | Weighted p-value | Unweighted coefficient | Unweighted p-value |
|---|---:|---:|---:|---:|
| Leave-one-out weighted IQR | +0.0225 | 0.583 | +0.0150 | 0.664 |
| Leave-one-out weighted MAD | +0.0982 | 0.250 | +0.1280 | 0.086 |

Neither alternative dispersion coefficient is statistically significant in the weighted primary specification. The unweighted MAD estimate is also not significant at the 5% level. The uncertainty coefficient remains negative and statistically insignificant in both weighted alternative specifications (p = 0.152 for IQR and p = 0.150 for MAD). These results do not provide robust support for H2 under alternative dispersion definitions. Coefficient magnitudes across standard deviation, IQR and MAD specifications are not directly comparable because the measures have different scales.

### 5.5. Preliminary interpretation

The weighted primary specification does not support H1 or H2. H1 is sensitive to weighting; H2 is consistently unsupported in the tested specifications. The holdout does not show a meaningful improvement in predictive performance. These findings are limited to the French CES sample, the operational definitions and the model set tested here. They do not refute the broader Psychobusiness framework.

## 6. Secondary analyses and robustness status

The automated linkage identifies 57,449 potential respondent-wave links for C6020 at t+12, covering 5,745 respondents. After complete-case restrictions, the secondary fixed-effects panel contains 48,006 observations and 5,547 respondents. In M2, the coefficient on U_it is −0.550 (p = 0.146); in M3, it is −0.554 (p = 0.143). The M3 coefficient on D_gt is −0.0679 (p = 0.264). These secondary estimates do not provide statistically significant evidence for either distributional measure. The outcome is retrospective spending perception and should not be interpreted as observed transactions.

The automated robustness package includes weighted versus unweighted estimates, two-way clustered standard errors, and separate M3 specifications using leave-one-out weighted IQR and leave-one-out weighted MAD. The post-wave-32 EMP_STATUS sensitivity contains 67,977 observations and 11,192 respondents. In M2, the coefficient on U_it has p = 0.325; in M3, U_it has p = 0.320 and D_gt has p = 0.437. Neither distributional measure is significant after adding employment status. Exploratory respondent-level Spearman correlations show near-zero associations between mean U_it and B4050 risk attitude (ρ = −0.0115, p = 0.161) and between mean U_it and B4100 trust (ρ = 0.0093, p = 0.257). Mean D_gt has small negative correlations with risk attitude (ρ = −0.0621, p < 0.001) and trust (ρ = −0.1095, p < 0.001). These are descriptive correlations in a large sample, not causal effects; the magnitudes are small. The quarterly employment-probability extension is reported separately below as preliminary secondary evidence and is not yet included in the last verified CI artifact. Cross-country replication is deliberately deferred until the French measurement and model results are validated.

The joint asymptotic Wald test of H1 and H2 is not significant (χ²(2) = 2.096, p = 0.351), providing no joint evidence that the two distributional measures add conditional information.

## 7. Cross-country replication: first estimation stage

The international extension uses the ECB CES monthly microdata for two pre-specified cohorts. The six-country cohort comprises Belgium, Germany, Spain, France, Italy and the Netherlands; the eleven-country cohort adds Austria, Greece, Finland, Ireland and Portugal and begins at wave 28 to provide a common period. The model outcome is C6120 at the next consecutive monthly wave. Country-specific models are estimated first with respondent and wave fixed effects, WGT weights and respondent-clustered standard errors. Pooled models include respondent fixed effects and country-by-wave time effects. Group disagreement is calculated within country × wave × B7040_QUINTILE cells, with leave-one-out statistics.

The first complete cross-country run passed the scientific tests, data audit, comparability gate and model-estimation step. The six-country cohort contributes 905,118 respondent-wave rows before model complete-case restrictions, 878,488 valid probability allocations, 711,437 individual complete cases and 706,243 group complete cases. The eleven-country cohort contributes 861,343 rows, 849,023 valid probability allocations, 700,884 individual complete cases and 649,581 group complete cases. There are zero duplicate country × respondent × wave keys. The six-country estimation window is waves 4–80 and the eleven-country window is waves 28–80: wave 81 supplies the final next-wave outcome for observations whose predictor wave is 80.

In pooled weighted fixed-effects models, individual uncertainty is negatively associated with next-wave spending expectations in both cohorts: for the six-country cohort, β(U_it) = −0.372 (SE = 0.091, p < 0.001); for the eleven-country cohort, β(U_it) = −0.238 (SE = 0.099, p = 0.0166). These coefficients are conditional associations, not causal effects. The estimates are not directly comparable as a treatment contrast because the cohorts cover different country compositions and time windows. Country-specific H1 coefficients are not uniform in statistical significance. Cochran Q heterogeneity diagnostics do not reject equality of country coefficients in either cohort (six countries: Q(5) = 4.37, p = 0.498; eleven countries: Q(10) = 12.13, p = 0.276).

The group-disagreement hypothesis is not supported. In the pooled M3 specification, the leave-one-out D_gt coefficient is −0.00399 (SE = 0.0133, p = 0.764) in the six-country cohort and −0.00334 (SE = 0.0126, p = 0.792) in the eleven-country cohort. Country-specific D_gt estimates are also statistically insignificant, and the heterogeneity tests do not indicate detectable cross-country dispersion (six countries: Q(5) = 1.67, p = 0.892; eleven countries: Q(10) = 6.67, p = 0.756). Thus the first international run offers some pooled evidence of a negative conditional association for U_it, but no corresponding evidence for D_gt.

An important support qualification remains. Although D_gt is only assigned where its measurement cell has effective N ≥ 100, the effective sample size of the stricter M3 next-wave complete-case cells falls below 100 in 311 of 2,287 cells in the six-country cohort and 638 of 2,520 cells in the eleven-country cohort. These cells remain in the reported M3 estimation sample because the frozen threshold currently applies to the D_gt measurement population, not to the subsequent next-wave complete-case subset. A sensitivity that additionally excludes low-effective-N M3 complete-case cells is required before the international H2 result can be considered fully robust. Greece and Portugal also have notably smaller group complete-case samples than individual samples. International results are therefore exploratory and should not replace or be pooled into the French confirmatory benchmark.

## 8. Limitations

Several limitations constrain interpretation. First, the CES is an online panel combining probabilistic and non-probabilistic components. Survey weights address observed calibration dimensions but cannot guarantee the absence of unobserved selection. Second, all key measures are self-reported and may be affected by measurement error, rounding and response behaviour. Third, U_it is entropy over six harmonized categorical scenarios, not the variance of a continuous subjective inflation distribution. Fourth, C6120 is an expectation and not realized spending. Fifth, D_gt measures dispersion in point expectations within an income group and wave; it is not a polarization index or a causal social-influence measure. Sixth, the fixed-effects model estimates conditional within-person associations and does not establish causality.

The primary time-varying controls are restricted to monthly variables with verified mappings. Gender, education and household size are linked from the CES background file and are time-invariant, so their main effects are absorbed by respondent fixed effects. EMP_STATUS is a post-wave-32 sensitivity, while B4050 and B4100 are exploratory secondary measures. The alternative weighted-IQR/MAD leave-one-out model specifications, stricter cross-country M3 complete-case support sensitivity and international substantive review remain necessary before the manuscript is submission-ready.

## 9. Conclusion

This paper operationalizes two distinct dimensions of household beliefs: individual uncertainty over inflation scenarios and disagreement in point inflation expectations across income groups. In the current French CES analysis, neither measure shows robust incremental information about next-wave household spending expectations in the survey-weighted primary specification. The sensitivity of H1 to weighting and the negligible out-of-period performance differences argue for a cautious interpretation.

The results are informative because they identify the limits of the tested distributional measures under a demanding panel design. Further work should complete the secondary outcome analysis, evaluate alternative leave-one-out disagreement measures, and replicate the frozen protocol in other CES countries only after measurement comparability is established.

## Data source, acknowledgement and research ethics

The data source must be cited as **ECB Consumer Expectations Survey**.

The paper must include the following acknowledgement:

> This paper uses data from the ECB Consumer Expectations Survey.

The analysis uses public-use CES microdata for scientific research only. Respondent identifiers and row-level microdata are not published or exported. No attempt is made to identify respondents or link them to external individual-level databases. A copy of the completed research should be sent to the CES team in accordance with the ECB's microdata terms.

## References

- European Central Bank. (2021). *ECB Consumer Expectations Survey: An Overview and First Evaluation*. Occasional Paper Series No. 287.
- European Central Bank. (2024). *ECB Consumer Expectations Survey: Methodological information on the survey*. February 2024.
- European Central Bank. (2026). *ECB Consumer Expectations Survey — Microdata Guide*, version 10.
- European Central Bank. (2026). *Consumer Expectations Survey: Data and Methodological Information*.
- Georgarakos, D., & Kenny, G. (2022). Household Spending and Fiscal Support During the COVID-19 Pandemic: Insights from a New Consumer Survey. *Journal of Monetary Economics*, 129, 1–14.


## 10. Quarterly labour-market expectations: secondary extension

The quarterly CES module provides two subjective labour-market probabilities with a three-month horizon. Q2302 records the perceived probability (0–100) of finding an acceptable job among respondents classified as unemployed; Q2352 records the perceived probability (0–100) of losing the current job among respondents classified as employed. These are expectations, not observed employment transitions. The two outcomes are estimated separately and are not combined into a single labour-market index.

The quarterly audit covers 75,227 French respondent-wave records from 26 quarterly waves (waves 4–79). It links 75,197 records to the monthly panel using exact respondent and wave identifiers (99.96% match); no nearest-wave matching, interpolation or forward filling is used. Before complete-case restrictions, the eligible samples contain 3,230 observations (1,335 respondents) for Q2302 and 43,055 observations (10,878 respondents) for Q2352. The final complete-case samples contain 3,001 observations from 1,301 respondents for Q2302 and 41,167 observations from 10,717 respondents for Q2352. All M0–M3 specifications were estimated for both outcomes under the four combinations of weighted/unweighted estimation and respondent-/two-way-clustered standard errors. No quarterly model fit failed in run 46.

In weighted M3 for job-finding expectations, the coefficients on individual uncertainty (U_it; β = −1.880, p = 0.660), leave-one-out group mean (β = −0.099, p = 0.975) and leave-one-out disagreement (D_gt; β = −0.455, p = 0.700) are not statistically significant. With two-way clustered standard errors, their p-values are 0.606, 0.967 and 0.633, respectively. In the unweighted respondent-clustered specification, the corresponding p-values are 0.903, 0.524 and 0.888. For job-loss expectations, the weighted respondent-clustered estimates are U_it β = 0.046 (p = 0.955), group mean β = 0.380 (p = 0.383) and D_gt β = 0.0069 (p = 0.956); under two-way clustering, the p-values are 0.953, 0.435 and 0.954. The unweighted respondent-clustered p-values are 0.755, 0.727 and 0.931. The substantive conclusion is unchanged across these inference and weighting checks: the WPIV distributional measures are not statistically associated with either quarterly labour-market expectation in these specifications.

Panel-support diagnostics reveal an important limitation for Q2302. Of its 1,301 complete-case respondents, 590 contribute at least two waves and 711 are singletons; the median is one observation per respondent. Within-person variation is observed for the outcome for 513 respondents, for U_it for 439, and for D_gt for 590. Q2352 has stronger repeated-measures support: 6,871 of 10,717 respondents contribute at least two waves, while 3,846 are singletons; the median is three observations per respondent. Within-person variation is observed for the outcome for 4,613 respondents, for U_it for 5,305, and for D_gt for 6,871. Consequently, Q2302 should be treated as a low-support exploratory fixed-effects analysis, despite successful numerical estimation; its results should not carry confirmatory weight. Q2352 has materially better panel support but likewise provides no evidence for the WPIV predictors. Both outcomes are subjective probabilities conditional on current employment status, not realised transitions, and are not directly comparable across the two populations. The exact-key linkage is highly complete but does not establish causal ordering beyond survey-wave timing. These secondary findings do not alter the confirmatory interpretation of H1 and H2.
