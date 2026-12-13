# From Aggregate Sentiment to the Distribution of Beliefs

## Individual Inflation Expectations, Subjective Uncertainty and Household Spending Expectations: Evidence from the ECB Consumer Expectations Survey

**Tété Etonam Kondo**  
Independent Researcher, Togo  
Psychobusiness Research Programme  
**Title-page keyword:** Consumer Expectations Survey

**Working paper — version 1.2 (13 December 2026)**  
**Status:** complete revised research draft, not yet submission-ready. This version incorporates the verified temporal-interaction and cutoff-sensitivity evidence from the last successful full WPIV artifact (GitHub Actions run [48654085370](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370)). The six-country cohort shows a positive late-minus-early U_it slope difference at cutoffs 40 and 46, but not 55 or 65; the eleven-country cohort shows no statistically significant difference at any tested cutoff. The exact pooled leave-France-out regression and French endpoint-exclusion sensitivity remain unexecuted. No missing estimate is imputed.

---

> **Version and reproducibility note (13 December 2026).** The French weighted reference results and international aggregate estimates are preserved from the successful run 48654085370. The temporal interaction is interpreted as a conditional slope comparison: the pooled interaction allows only the U_it slope to vary while constraining the other covariate slopes to be common across periods. Separate-period regressions re-estimate all slopes and therefore do not estimate exactly the same parameterization. The cutoff sensitivity is reported in full and prevents a claim of a general or uniquely dated structural break. The prepared reviewer sensitivities (exact pooled international cohorts excluding France; French C1120 endpoint exclusion) have not been executed against row-level data. A later push-triggered workflow run [48984282875](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48984282875) failed before any job step ran and produced no analytic artifact; it is not treated as a completed analysis. No new workflow was triggered for this revision. See the [analysis status](../docs/EMPIRICAL_ANALYSES_STATUS_2026-12-12.md) and [publication-readiness audit](../docs/PUBLICATION_READINESS_TWO_ARTICLES.md).

---

## Abstract

This paper examines whether the distribution of household inflation expectations contains information about subsequent household spending expectations beyond point inflation expectations and observed economic characteristics. Using the French monthly microdata of the ECB Consumer Expectations Survey (CES), the analysis distinguishes individual subjective uncertainty from disagreement across respondents. Individual uncertainty is measured as normalized Shannon entropy over six harmonized probability categories. Group disagreement is measured as the survey-weighted standard deviation of point inflation expectations within income-quintile-by-wave cells, with leave-one-out statistics used to avoid mechanical self-inclusion. The primary outcome is the respondent's household spending expectation at the next monthly wave.

The automated audit currently covers 78 monthly waves (waves 4–81), from April 2020 to September 2026, and identifies 231,240 French respondent-wave records and 15,110 distinct respondents. The complete-case panel estimation sample contains 140,352 observations. In the survey-weighted fixed-effects specification, the H1 estimate from M2 is negative but not statistically significant (β = −0.2549, p = 0.154); the coefficient on individual uncertainty remains virtually unchanged in M3 (β = −0.2548, p = 0.153). The H2 coefficient from M3, for group disagreement, is also not statistically significant (β = 0.0075, p = 0.802). The unweighted sensitivity on the same 140,352-observation panel produces an H1 coefficient of β = −0.3483 (respondent-clustered SE = 0.1575; 95% Wald CI [−0.6570, −0.0396]; p = 0.027). This indicates sensitivity to weighting, not independent replication; the survey-weighted primary estimate remains statistically non-significant. Two-way clustering by respondent and wave yields p = 0.149 for H1 and p = 0.813 for H2, leaving both hypotheses unsupported. The joint asymptotic Wald test on the full-period group-complete sample is not significant (χ²(2) = 2.096, p = 0.351). A twelve-wave temporal holdout shows no material improvement in predictive performance from adding the distributional measures. These findings provide no robust support for H1 or H2 in the French reference specification. The estimates should be read as imprecise conditional associations rather than proof that the underlying effects are exactly zero. They do not constitute a test of the broader Psychobusiness framework.

**Keywords:** Consumer Expectations Survey; inflation expectations; subjective uncertainty; disagreement; household spending expectations; panel data; entropy.

---

## 1. Introduction

Household expectations are often summarized through point forecasts, means, medians or net balances. Such aggregates are useful, but they can conceal two distinct features of beliefs. Survey-based subjective expectations are nevertheless informative about heterogeneous consumption, saving, investment and policy responses (D'Acunto & Weber, 2024). First, an individual respondent may distribute probability diffusely across several possible inflation outcomes. Second, respondents may disagree with one another about the point value of future inflation. These phenomena operate at different levels: subjective uncertainty is intra-individual, whereas disagreement is inter-individual.

This paper tests whether these distributional characteristics provide incremental information about subsequent household spending expectations. The empirical design is deliberately narrow. It does not attempt to measure a general psychological state, infer risk aversion from probability allocations, or validate the entire Psychobusiness framework. It tests two observable propositions using the CES.

The first hypothesis concerns individual subjective uncertainty. The second concerns disagreement among respondents in income groups. Both are evaluated conditional on prior spending expectations, point inflation expectations and economic controls.

### 1.1. Conceptual framework: uncertainty within beliefs and disagreement across households

The distinction between individual uncertainty and cross-sectional disagreement is substantive rather than merely statistical. Individual uncertainty describes the dispersion of probability mass within one respondent's own forecast distribution. In this paper, normalized entropy measures how concentrated or diffuse that respondent's six-category allocation is. Disagreement, by contrast, describes dispersion across respondents' point expectations within a defined income-quintile-by-wave cell. A population can therefore exhibit high individual uncertainty but low disagreement (many respondents are each unsure in similar ways), or low individual uncertainty but high disagreement (respondents hold precise but different forecasts). The two measures should not be treated as interchangeable proxies. Evidence from household surveys shows that uncertainty and disagreement can co-move, but can also diverge during major episodes (Zhao, 2022).

The expected link between subjective inflation uncertainty and spending is theoretically ambiguous. If households fear that future inflation will erode real purchasing power or make real income harder to anticipate, they may postpone discretionary purchases and increase precautionary saving. Recent CES evidence documents that households reporting greater financial uncertainty are more likely to plan spending reductions or delayed purchases, and report lower realised spending alongside higher saving (Dimou et al., 2026); related experimental evidence from a Canadian household survey linked to transaction data finds that higher inflation uncertainty reduces subsequent durable and non-durable purchases (Kostyshyna & Petersen, 2024; revised July 2026). However, inflation uncertainty also makes the future real return on nominal saving less predictable and may change the timing of purchases in ways that depend on liquidity, indebtedness, expected income growth and the durability of goods. A universal negative coefficient is therefore not imposed.

The theoretical channel for group disagreement is more indirect. Dispersion in other households' point expectations may proxy a fragmented information environment, heterogeneous interpretations of common price signals, or differences in exposure to inflation. Such dispersion could matter for an individual's spending expectations if information is transmitted socially or if disagreement signals uncertainty about the macroeconomic outlook. But the present measure is a cell-level statistical property, not a respondent's own perception of disagreement, social network exposure, or observed peer interaction. Its coefficient is consequently interpreted as a contextual conditional association, not a social-influence effect. Prior work also cautions that cross-sectional disagreement need not be a clean proxy for individual uncertainty (Zhao, 2022).

This framework motivates two separate incremental-information tests. H1 asks whether a respondent's own probability-allocation uncertainty adds information beyond their point inflation expectation and prior spending expectation. H2 asks whether the leave-one-out dispersion of point expectations among same-quintile respondents adds information beyond the individual's uncertainty and the leave-one-out group mean. Neither test, by itself, identifies a behavioural mechanism or a causal response. The paper's contribution is therefore deliberately bounded: it evaluates whether two conceptually distinct distributional moments improve the explanation and prediction of next-wave spending expectations in a high-frequency household panel, while explicitly testing their sensitivity to weights, alternative dispersion measures, temporal validation and cross-country covariance assumptions.

## 2. Data and sample

### 2.1. ECB Consumer Expectations Survey

The CES is an online survey of adult consumers covering inflation, consumption, income, housing, labour-market conditions and other economic topics (Bańkowska et al., 2021; Georgarakos & Kenny, 2022; European Central Bank, 2024). The monthly microdata include respondent identifiers and wave identifiers that permit panel linkage (European Central Bank, 2026a). The official guide identifies A0010 as the respondent identifier, A0020 as country, A0030 as wave, and WGT as the monthly weight.

The main analysis is restricted to France. The automated pipeline downloads the official monthly files for 2020 and 2021 at execution time and combines them with the 2022–2026 monthly files already held in the project repository. The current audited coverage runs from wave 4 (April 2020) through wave 81 (September 2026), covering 78 waves.

The audit identifies 231,240 French respondent-wave records and 15,110 distinct respondents. The background file contains 24,457 French respondents and matches 100% of the monthly records on A0010/A0020. A total of 162,387 consecutive-wave links are available for the primary t-to-t+1 outcome construction. The complete-case panel sample used in the final 10 December M0–M3 rerun (which reproduces the run-81 baseline) contains 140,352 observations from 13,475 respondents. It spans 77 predictor waves (4–80), because each observation requires a valid outcome at the next consecutive wave; the raw monthly coverage is 78 waves (4–81).

**Table 1. Descriptive statistics of the French M3 complete-case sample (N = 140,352)**

| Variable | Unweighted mean (SD) | Unweighted median [Q1; Q3] | WGT mean (SD) | WGT median [Q1; Q3] |
|---|---:|---:|---:|---:|
| C6120(t+1), expected household spending change | 2.390 (7.997) | 0.000 [0.000; 4.300] | 2.301 (7.933) | 0.000 [0.000; 4.000] |
| C6120(t), lagged outcome control | 2.463 (8.118) | 0.000 [0.000; 5.000] | 2.369 (8.113) | 0.000 [0.000; 4.500] |
| C1120(t), point inflation expectation | 4.056 (6.291) | 2.500 [1.000; 5.000] | 3.969 (6.238) | 2.500 [1.000; 5.000] |
| U_it, normalized six-bin Shannon entropy | 0.293 (0.283) | 0.279 [0.000; 0.510] | 0.293 (0.285) | 0.279 [0.000; 0.516] |
| μ_g,−i,t, leave-one-out group mean | 3.892 (1.159) | 3.667 [3.016; 4.584] | 3.867 (1.152) | 3.652 [3.007; 4.577] |
| D_g,−i,t, leave-one-out group SD | 6.682 (1.957) | 6.348 [5.265; 7.820] | 6.720 (1.964) | 6.393 [5.285; 7.867] |
| C3010, own household financial situation over the past 12 months | 2.629 (0.855) | 3.000 [2.000; 3.000] | 2.655 (0.845) | 3.000 [2.000; 3.000] |
| C3110, expected own household financial situation over the next 12 months | 2.687 (0.850) | 3.000 [2.000; 3.000] | 2.714 (0.848) | 3.000 [2.000; 3.000] |

*Notes:* WGT-weighted SDs are weighted population standard deviations; weighted quartiles are empirical weighted quantiles. These are descriptive summaries, not design-based standard errors. C6120 and C1120 retain the recorded −100/+100 endpoints. The panel is unbalanced (mean 10.42, median 8 observations per respondent; range 1–43). Income-quintile and age-group shares are provided in the reproducible [M3 descriptive appendix](../docs/wpiv_french_m3_descriptives.md).

### 2.2. Survey weights and sample limitations

The main specifications use WGT as analytical weights and cluster standard errors by respondent. The CES weights combine probability and non-probability samples and are calibrated to age, gender and region (European Central Bank, 2026a). They should not be interpreted as eliminating all selection bias. The weighted least-squares implementation is not a full design-based estimator incorporating all possible survey design features.

The main time-varying control set uses C3010, C3110, B7040_QUINTILE and the four-category A1010_AGE_PREC variable (1 = 18–34, 2 = 35–49, 3 = 50–70, 4 = 71+). The background module is linked on A0010 and A0020 to obtain gender, household size, education, risk attitudes and trust. Gender, education and household size are time-invariant in this file and are absorbed by respondent fixed effects. B4050 and B4100 are reserved for exploratory respondent-level associations. EMP_STATUS is not included in the full-period main specification because the harmonized monthly recode begins at wave 32; it is reserved for post-wave-32 sensitivity analysis.

### 2.3. Questionnaire break in probability allocations

The available French microdata begin at wave 4: C1150 is observed in waves 4–30 and C1152 from wave 31 onward (European Central Bank, 2026a). The two instruments contain different numbers of response categories. Their raw entropies are therefore not directly comparable. The pre-specified harmonization maps both instruments into six common scenarios:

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

Let q_ikt denote the probability assigned by respondent i at wave t to harmonized inflation scenario k, where k = 1,…,6. Individual subjective uncertainty is defined as normalized Shannon entropy (Shannon, 1948):

\[
U_{it}=-\frac{\sum_{k=1}^{6}q_{ikt}\ln(q_{ikt})}{\ln(6)}.
\]

The measure lies between zero and one. A value near zero indicates concentration on one scenario; a value near one indicates a more diffuse allocation. The convention 0 ln(0) = 0 is applied. This measure captures uncertainty expressed in the respondent's probability allocation; it is not an objective measure of inflation uncertainty, a general psychological trait, or a measure of risk aversion. Alternative measures of uncertainty in probabilistic survey expectations have been proposed (Krüger & Pavlova, 2024); this study retains normalized Shannon entropy to match the six-bin allocation and the frozen WPIV specification.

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

For each respondent-level model observation, the group mean and standard deviation are recomputed leave-one-out, excluding respondent i from the cell. This prevents the respondent's own point expectation from contributing mechanically to the contextual regressor. Group-wave cells with effective sample size below 100 are excluded from primary H2 estimation. In the audited data, all five income-quintile cells per wave exceed this threshold; the minimum full-cell effective sample size is 167.43 (from `wave_descriptives.csv`). The threshold is applied to the full WGT-valid C1120 cell before the respondent-level outcome/control complete-case restriction. After that restriction, the effective sample size calculated within the analytic subset can be lower (minimum 88.8 across the 385 observed quintile-wave cells); this does not change the fact that the leave-one-out group statistic was constructed from a cell that passed the pre-specified full-cell threshold.

Two alternative dispersion proxies are estimated in separate M3 specifications on the same complete-case sample. The leave-one-out weighted IQR is the difference between the 75th and 25th weighted inverse-empirical-CDF quantiles after excluding respondent i. The leave-one-out weighted MAD is the weighted median of absolute deviations after excluding respondent i from the deviation distribution; the common center is the full-cell weighted median. This fixed-center convention is stated explicitly because recomputing a separate center for every respondent would define a different estimator. Neither alternative replaces the primary leave-one-out weighted standard deviation.

## 4. Hypotheses and empirical strategy

### 4.1. Primary outcome

The primary dependent variable is C6120 observed at the next consecutive monthly wave, t+1. It records the respondent's expected percentage change in total household spending over the next twelve months. It is an expectation, not realized consumption or observed transactions (European Central Bank, 2026a).

C6020 at t+12, which records retrospective household spending perceptions over the previous twelve months, is a secondary outcome and is not substituted for C6120 (European Central Bank, 2026a).

### 4.2. Primary hypotheses

**H1 — Individual subjective uncertainty.** U_it provides incremental information about C6120_i,t+1 conditional on C1120_i,t, C6120_i,t and observed economic controls.

**H2 — Group disagreement.** D_{g,-i,t} provides incremental information about C6120_i,t+1 conditional on the leave-one-out group mean of C1120, U_it and observed economic controls.

The hypotheses are tested separately and jointly. No universal coefficient sign is imposed: uncertainty may delay, reduce or redirect spending depending on liquidity constraints, income expectations and the economic environment.

### 4.3. Nested panel models

The nested specifications are:

- **M0:** C6120_i,t, controls, respondent fixed effects and wave fixed effects.
- **M1:** M0 + C1120_i,t.
- **M2:** M1 + U_it.
- **M3:** M2 + leave-one-out group mean C1120 + leave-one-out D_{g,-i,t}.

The control set includes C3010, C3110, B7040_QUINTILE and age-group indicators. The primary estimator is weighted least squares with respondent and wave fixed effects. Standard errors are clustered by respondent. Two-way clustering by respondent and wave is reported as a sensitivity check.

The primary H1 coefficient is taken from M2, which adds U_it to M1. The H2 coefficient is taken from M3, which adds the leave-one-out group mean and D_{g,-i,t}. H1 is therefore not defined by the M3 coefficient, although the U_it estimate is also reported in M3 to show how it changes when group disagreement is included. M3 requires valid leave-one-out group statistics and effective group sample size of at least 100. In the completed run-81 baseline, confirmed by the final 10 December rerun, both M2 and M3 use the same 140,352 observations (13,475 respondents); the M3 sample spans 77 predictor waves, 4–80.

### 4.4. Temporal holdout

The final twelve available predictive-origin waves are reserved for temporal evaluation. No random train/test split is used. The forecasting specification uses respondent effects, a deterministic time trend and calendar-month seasonality; future wave fixed effects are not estimated from the training period. Performance is compared using MAE, RMSE and signed prediction error.

## 5. Results

### 5.1. Main weighted fixed-effects estimates

The final 10 December pipeline rerun reproduces the run-81 baseline and produces the following primary coefficients:

| Hypothesis / variable | Coefficient | Clustered SE | p-value |
|---|---:|---:|---:|
| H1: U_it in M2 | −0.2549 | 0.1786 | 0.154 |
| H2: D_{g,-i,t} in M3 | +0.00750 | 0.02988 | 0.802 |

The H1 coefficient is negative but not statistically distinguishable from zero at conventional levels. The H2 coefficient is small and statistically insignificant. The group mean of C1120 is also insignificant in M3 (p = 0.985).

The nested model sequence is summarized below.

| Model | N | Within R² | C1120 coefficient (p) | U_it coefficient (p) | Group mean coefficient (p) | D_{g,-i,t} coefficient (p) |
|---|---:|---:|---:|---:|---:|---:|
| M0 | 140,352 | 0.02472 | — | — | — | — |
| M1 | 140,352 | 0.02510 | +0.0217 (0.184) | — | — | — |
| M2 | 140,352 | 0.02515 | +0.0205 (0.215) | −0.2549 (0.154) | — | — |
| M3 | 140,352 | 0.02516 | +0.0205 (0.214) | −0.2548 (0.153) | −0.00205 (0.985) | +0.00750 (0.802) |

The within R-squared rises from 0.02472 in M0 to 0.02516 in M3. The increase is small and should not be interpreted as evidence of meaningful predictive improvement.

### 5.2. Weighting sensitivity

The unweighted sensitivity produces a negative H1 coefficient with p = 0.027, whereas the weighted primary estimate has p = 0.154. The statistical support for H1 is therefore sensitive to the weighting choice. This is not sufficient to claim robust support for H1. H2 remains statistically insignificant in the unweighted specification (p = 0.520).

The run-81 two-way respondent-and-wave clustered estimates are U_it β = −0.2549 (SE = 0.1767, p = 0.149) in M2 and D_{g,-i,t} β = +0.00750 (SE = 0.03168, p = 0.813) in M3. Relative to respondent-only clustering (SE = 0.1786 and 0.02988, respectively), the U_it standard error is slightly smaller and the D_{g,-i,t} standard error slightly larger. Neither inference changes at the 5% level. The coefficients and estimation sample (N = 140,352) are identical across covariance estimators.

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

### 5.5. Sensitivity to removing the lagged outcome control

The dynamic M3 specification includes C6120_i,t as a control for C6120_i,t+1. To assess dependence on this dynamic control, the model was re-estimated without C6120_i,t on the identical M3 complete-case sample (N = 140,352; 13,475 respondents; 77 predictor waves). The estimates are:

| Specification | U_it coefficient (SE) | p-value | D_{g,-i,t} coefficient (SE) | p-value | Within R² |
|---|---:|---:|---:|---:|---:|
| Dynamic M3, WGT, respondent-clustered | −0.2548 (0.1784) | 0.1533 | +0.00750 (0.02988) | 0.8019 | 0.02516 |
| M3 without C6120_i,t, WGT, respondent-clustered | −0.3242 (0.1882) | 0.0849 | +0.02140 (0.03136) | 0.4950 | 0.00112 |
| M3 without C6120_i,t, WGT, two-way clustered | −0.3242 (0.1902) | 0.0883 | +0.02140 (0.03271) | 0.5130 | 0.00112 |

Removing the lagged outcome makes the U_it coefficient more negative and raises its p-value toward, but not below, the 5% threshold; the two-way clustered result is similar. D_{g,-i,t} remains statistically insignificant. The within R² falls sharply, as expected when the highly predictive lagged outcome is removed. The point-expectation coefficient C1120 increases from +0.0205 (p = 0.214) in dynamic M3 to +0.0446 (p = 0.012) in the no-lag model, illustrating that the conditional interpretation of U_it depends on the dynamic control.

This is a same-sample specification sensitivity, not a correction for Nickell bias (Nickell, 1981). It does not establish that the dynamic fixed-effects estimator is unbiased. An Arellano–Bond difference-GMM assessment was conducted as a diagnostic for the Nickell-bias concern (Arellano & Bond, 1991; Nickell, 1981; Roodman, 2009). Four one-lag specifications fail the AR(2) diagnostic. A fifth specification adds a second lag of the dependent variable and uses a deeper instrument window for that outcome; it passes the conventional serial-correlation and overidentification diagnostics. The two-lag specification is therefore a diagnostically admissible candidate under its moment restrictions, but it is not a direct correction of the primary weighted FE estimate: it is unweighted, uses a smaller lag-available sample, omits the age-category controls in the primary FE specification, and adds a second outcome lag. Its results are reported as a sensitivity analysis, not as the new primary estimate.

| GMM specification | Observations | Groups | Instruments | Hansen p | AR(1) p | AR(2) p | Diagnostic decision |
|---|---:|---:|---:|---:|---:|---:|---|
| Outcome lag 1; instruments 2–3 | 95,281 | 13,475 | 91 | 0.050 | <0.001 | 0.005 | Reject: AR(2) |
| Outcome lag 1; instruments 2–4 | 95,281 | 13,475 | 99 | <0.001 | <0.001 | 0.023 | Reject: Hansen and AR(2) |
| Outcome lag 1; instruments 3–5 | 94,684 | 13,475 | 98 | 0.591 | <0.001 | <0.001 | Reject: AR(2) |
| Outcome lag 1; instruments 3–6 | 94,684 | 13,475 | 106 | 0.354 | <0.001 | <0.001 | Reject: AR(2) |
| Outcome lags 1–2; outcome instruments 3–5 | 82,197 | 13,475 | 91 | 0.311 | 0.023 | 0.515 | Passes AR(2)/Hansen diagnostics |

In the two-lag model, the first lag coefficient is 0.3251 (p = 0.280), while the second lag coefficient is 0.0656 (p = 0.028). The coefficients on C1120, U_it, μ_g,−i,t and D_g,−i,t are not statistically significant (respective p-values 0.613, 0.772, 0.886 and 0.771). The expected AR(1) rejection in first differences is observed; AR(2) is not rejected, and the Hansen test does not reject the instrument restrictions. The instrument-to-group ratio is 0.0068. The other four specifications have ratios below 0.008 but fail AR(2), so low instrument counts alone do not establish validity.

The lag-alignment audit confirms that the GMM lagged dependent variable equals observed C6120_t in all 113,053 consecutive respondent-wave pairs. The two-lag model uses 82,197 observations, compared with 140,352 in the weighted FE reference model, and does not use CES WGT weights. Its diagnostics support retaining it as a sensitivity specification, but they do not establish equivalence to the weighted FE estimand or prove that the primary FE coefficient is free of Nickell bias. The dynamic-panel limitation therefore remains disclosed.

### 5.6. Magnitude, uncertainty and interpretation

Statistical insignificance should not be translated into a claim that the effects are zero. Using normal-approximation 95% Wald intervals based on respondent-clustered standard errors, the French H1 estimate is β = −0.2549 with an interval of approximately [−0.605, +0.095]. The H2 estimate is β = +0.00750 with an interval of approximately [−0.051, +0.066]. The corresponding two-way-clustered intervals are approximately [−0.601, +0.091] for H1 and [−0.055, +0.070] for H2. All intervals include zero. These intervals are descriptive approximations; they do not account for uncertainty from specification search or measurement construction.

The H1 coefficient is expressed in C6120 outcome units for a full one-unit increase in normalized entropy, whose scale runs from zero to one. A 0.10 increase in U_it corresponds mechanically to a fitted difference of about −0.0255 C6120 units, conditional on the model. The interval is wide enough to include both a modest negative association and a small positive one. This is not a precise estimate of a practically important spending response. For H2, the coefficient is expressed per one-unit increase in the weighted within-cell standard deviation of C1120; its interpretation depends on the scale and units of the point-expectation variable. The estimate is close to zero relative to its standard error, but the confidence interval should not be treated as an equivalence test or as proof of a negligible effect.

The weighted and unweighted H1 results also require care. The unweighted p-value of 0.027 is not an independent replication: it is a re-estimation on the same underlying survey panel under a different weighting choice. The weighted specification remains primary because it follows the frozen protocol and the CES weighting design. The difference in significance is evidence that inference is sensitive to weighting, not a licence to select the more favourable estimate. Likewise, the international negative U_it associations are useful external consistency checks, but they are exploratory and cannot retroactively convert the French H1 reference estimate into a supported result.

The predictive holdout provides a second, distinct assessment. The tiny MAE differences and the absence of a consistent RMSE improvement indicate that adding U_it and D_{g,-i,t} has not demonstrated meaningful out-of-period predictive value in this design. This does not mean that household expectations are behaviourally irrelevant. It means that these particular measures, controls, sample restrictions and forecasting procedure do not establish a material predictive gain for next-wave C6120.

The most defensible interpretation is therefore asymmetric. For the French reference sample, the evidence is insufficient to conclude that either distributional measure adds robust incremental information. For the international exploratory samples, U_it is negatively associated with next-wave spending expectations under several sample and covariance checks, whereas D_{g,-i,t} remains unsupported. This contrast motivates further work on the mechanisms and measurement of individual uncertainty; it does not warrant pooling the reference and exploratory evidence into a single headline claim.

### 5.7. Preliminary interpretation

The weighted primary specification does not provide sufficient evidence to support H1 or H2. H1 is sensitive to weighting; H2 is consistently unsupported across the tested standard-deviation, IQR and MAD specifications. The holdout does not show a meaningful improvement in predictive performance. These findings are limited to the French CES sample, the operational definitions and the model set tested here. They are not evidence that the true effects are exactly zero, and they do not refute the broader Psychobusiness framework.

### 5.8. Exploratory within-person support and identification diagnostics

A separate diagnostic audit was conducted on the same frozen French M3 complete-case sample (N = 140,352; 13,475 respondents; 77 predictor waves). It re-estimated M0–M3 on one identical sample and examined incremental fit, within-person variation, transformed-design conditioning and inference clustered at both respondent and quintile-wave-cell levels. These are exploratory diagnostics, not additional causal-identification tests.

| Diagnostic | Result | Interpretation |
|---|---:|---|
| Incremental contribution of C1120 given M0 | Wald χ²(1) = 1.766, p = 0.184; Δwithin R² = 0.000376 | Small incremental fit |
| Incremental contribution of U_it given M1 | Wald χ²(1) = 2.036, p = 0.154; Δwithin R² = 0.000059 | No statistically detectable incremental fit |
| Joint contribution of μ_g,−i,t and D_g,−i,t given M2 | Wald χ²(2) = 0.081, p = 0.960; Δwithin R² = 0.000008 | No joint incremental fit |
| Respondents with within-person change in U_it | 9,586 / 11,111 repeated respondents (86.3%) | U_it is not constant for most repeated respondents |
| Respondents with within-person change in D_g,−i,t | 11,111 / 11,111 repeated respondents (100%) | Group disagreement varies within respondents over time |
| Weighted partial correlation of U_it and C1120 after controls and respondent/time effects | −0.132 | Related, but not redundant |
| Transformed design matrix | Rank 11/11; condition number 3.55 | No evidence of severe linear dependence in this diagnostic |
| Two-way respondent × quintile-wave-cell clustered p-values | U_it: 0.161; D_g,−i,t: 0.785; μ_g,−i,t: 0.984 | The null conclusions are unchanged under cell-level clustering |

The diagnostic sample covers 385 quintile-wave cells. Every cell has within-cell variation in D_g,−i,t. The minimum effective sample size recalculated within the complete-case analytic subset is 88.8; this is distinct from the full-cell effective-N threshold (minimum approximately 167) used before constructing the leave-one-out group statistics, as explained in Section 3.2. The diagnostics therefore do not support attributing the null H1/H2 results simply to absent within-person variation or severe collinearity. They do not, however, resolve the dynamic-panel bias concern described in Section 5.5 or establish causal identification.

## 6. Secondary analyses and robustness status

The automated linkage identifies 57,449 potential respondent-wave links for C6020 at t+12, covering 5,745 respondents. After complete-case restrictions, the secondary fixed-effects panel contains 48,006 observations and 5,547 respondents. In M2, the coefficient on U_it is −0.550 (p = 0.146); in M3, it is −0.554 (p = 0.143). The M3 coefficient on D_{g,-i,t} is −0.0679 (p = 0.264). These secondary estimates do not provide statistically significant evidence for either distributional measure. The outcome is retrospective spending perception and should not be interpreted as observed transactions.

The automated robustness package includes weighted versus unweighted estimates, two-way clustered standard errors, and separate M3 specifications using leave-one-out weighted IQR and leave-one-out weighted MAD. The post-wave-32 EMP_STATUS sensitivity contains 67,977 observations and 11,192 respondents. In M2, the coefficient on U_it has p = 0.325; in M3, U_it has p = 0.320 and D_{g,-i,t} has p = 0.437. Neither distributional measure is significant after adding employment status. Exploratory respondent-level Spearman correlations show near-zero associations between mean U_it and B4050 risk attitude (ρ = −0.0115, p = 0.161) and between mean U_it and B4100 trust (ρ = 0.0093, p = 0.257). Mean D_{g,-i,t} has small negative correlations with risk attitude (ρ = −0.0621, p < 0.001) and trust (ρ = −0.1095, p < 0.001). These are descriptive correlations in a large sample, not causal effects; the magnitudes are small. The quarterly employment-probability extension is reported separately below as preliminary secondary evidence. The international CES replication is reported separately in Section 7 and remains exploratory; it does not alter the French reference benchmark.

The joint asymptotic Wald test on the full-period group-complete sample is not significant (χ²(2) = 2.096, p = 0.351), providing no joint evidence that the two distributional measures add conditional information.

## 7. Cross-country replication and strict M3 support sensitivity

The international extension uses the ECB CES monthly microdata for two pre-specified cohorts. The six-country cohort comprises Belgium, Germany, Spain, France, Italy and the Netherlands; the eleven-country cohort adds Austria, Greece, Finland, Ireland and Portugal and begins at wave 28 to provide a common period. The outcome is C6120 at the next consecutive monthly wave. Country-specific models are estimated before pooled models, using WGT weights, respondent fixed effects and wave fixed effects. Pooled models use respondent fixed effects and country-by-wave time effects. Group disagreement is calculated within country × wave × B7040_QUINTILE cells, with respondent-specific leave-one-out statistics. The six-country estimation window is waves 4–80 and the eleven-country window is waves 28–80; wave 81 supplies the next-wave outcome for predictor wave 80.

The initial cross-country estimation was produced in GitHub Actions run 66. The strict complete-case support sensitivity was subsequently implemented and executed successfully in run 70. The run-70 reference M3 estimates reproduce the run-66 estimates to numerical precision. Both runs passed the scientific unit tests, cross-country audit and comparability gate; run 70 also completed the strict sensitivity and uploaded aggregate-only outputs. There are zero duplicate country × respondent × wave keys.

### 7.1. Reference estimates and sample restriction

The six-country cohort contributes 905,118 respondent-wave rows before model restrictions, 878,488 valid probability allocations, 711,437 individual complete cases and 706,243 reference M3 complete cases (62,079 respondents). The eleven-country cohort contributes 861,343 rows, 849,023 valid probability allocations, 700,884 individual complete cases and 649,581 reference M3 complete cases (72,772 respondents). The six-country cohort comprises Belgium, Germany, Spain, France, Italy and the Netherlands (BE, DE, ES, FR, IT, NL), over predictor waves 4–80. The eleven-country cohort comprises Austria, Belgium, Germany, Greece, Spain, Finland, France, Ireland, Italy, the Netherlands and Portugal (AT, BE, DE, EL, ES, FI, FR, IE, IT, NL, PT), over predictor waves 28–80. The eleven-country set is the same country set used for the wave-81 multivariate analysis in Article 2.

In the individual-sample pooled M2 models, U_it is negatively associated with next-wave spending expectations: β = −0.3719 (SE = 0.0908, p < 0.001) in the six-country cohort and β = −0.2376 (SE = 0.0992, p = 0.0166) in the eleven-country cohort. These are conditional associations, not causal effects. Country-coefficient heterogeneity is not detected by the inverse-variance Cochran Q diagnostic (six countries: Q(5) = 4.37, p = 0.498; eleven countries: Q(10) = 12.13, p = 0.276).

In reference pooled M3, the U_it coefficients on the group complete-case samples are −0.3642 (SE = 0.0909, p < 0.001) for six countries and −0.2404 (SE = 0.1019, p = 0.0183) for eleven countries. The corresponding leave-one-out disagreement coefficients are −0.00399 (SE = 0.01328, p = 0.764) and −0.00334 (SE = 0.01265, p = 0.792). Thus, the reference M3 estimates provide no pooled evidence for H2.

### 7.2. Strict effective-sample-size sensitivity

The strict sensitivity recalculates the WGT effective sample size within the exact country × wave × income-quintile cells represented in the M3 next-wave complete-case sample. It retains only cells with effective N ≥ 100. This is a stricter requirement than applying the threshold to the D_{g,-i,t} measurement population alone.

| Cohort | Reference M3 N | Strict M3 N | Respondents, strict | Cells excluded | Rows excluded |
|---|---:|---:|---:|---:|---:|
| Six countries | 706,243 | 659,711 | 60,351 | 311 / 2,287 | 46,532 |
| Eleven countries | 649,581 | 568,239 | 66,946 | 638 / 2,520 | 81,342 |

The minimum effective N among retained cells is 100.013 in the six-country cohort and 100.036 in the eleven-country cohort. The strict restriction therefore removes approximately 6.6% and 12.5% of the respective reference M3 observations.

| Cohort and M3 sample | U_it β (SE) | U_it p | D_{g,-i,t} β (SE) | D_{g,-i,t} p |
|---|---:|---:|---:|---:|
| Six countries — reference | −0.3642 (0.0909) | <0.001 | −0.00399 (0.01328) | 0.764 |
| Six countries — strict | −0.3678 (0.0931) | <0.001 | −0.00715 (0.01376) | 0.604 |
| Eleven countries — reference | −0.2404 (0.1019) | 0.018 | −0.00334 (0.01265) | 0.792 |
| Eleven countries — strict | −0.2285 (0.1086) | 0.035 | −0.01184 (0.01451) | 0.414 |

The negative pooled U_it coefficient remains statistically significant in both cohorts after the stricter sample restriction, with similar magnitude to the reference M3 estimates. This supports the stability of the pooled conditional association to this particular support restriction; it does not establish causality or remove other sources of model and survey uncertainty.

The pooled D_{g,-i,t} coefficient remains statistically insignificant in both strict specifications. Strict-sample Cochran Q tests do not reject equality of country-specific D_{g,-i,t} coefficients (six countries: Q(5) = 7.31, p = 0.199; eleven countries: Q(10) = 10.81, p = 0.372). At the country level, the six-country strict estimates include a nominally significant negative D_{g,-i,t} coefficient for Belgium (β = −0.0700, p = 0.046) and a borderline estimate for Italy (β = −0.0818, p = 0.060); the other four country estimates are not significant. No country-specific D_{g,-i,t} estimate is significant at the 5% level in the eleven-country cohort. These isolated country-level results are exploratory, involve multiple country comparisons and do not overturn the pooled null result.

The strict country-specific estimates for Greece and Portugal are especially imprecise (strict M3 N = 2,595 and 2,788, respectively); their D_{g,-i,t} point estimates are extreme and accompanied by very large standard errors. They should not be substantively interpreted. This reinforces the need to distinguish successful numerical estimation from adequate country-level support.

### 7.3. Interpretation

The international evidence is now more complete: the pooled negative association for individual uncertainty is stable under the strict M3 support rule, while the pooled disagreement measure remains unsupported. The strict sensitivity addresses the previously identified low-effective-N complete-case cells, but does not convert the international extension into primary evidence. Differences in cohort composition, country-level precision, survey design and measurement remain relevant. These estimates must remain separate from the French reference benchmark and must not be interpreted causally.
 
### 7.4. Additional robustness audit: weighting and temporal stability

The additional audit was executed successfully in GitHub Actions [run 73](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48396135277), on the strict M3 complete-case samples. All scientific unit tests, the cross-country comparability gate, estimation stages and aggregate-only artifact upload passed. The analysis compares weighted and unweighted pooled M3 on identical strict samples and re-estimates weighted M3 in early and late periods split at the median predictor wave. These are sensitivity analyses; the weighted full-period model remains primary.

| Cohort | Strict weighted U_it β (SE), p | Strict unweighted U_it β (SE), p | Strict weighted D_{g,-i,t} β (SE), p | Strict unweighted D_{g,-i,t} β (SE), p |
|---|---:|---:|---:|---:|
| Six countries (N = 659,711) | −0.3678 (0.0931), p < 0.001 | −0.3529 (0.0778), p < 0.001 | −0.00715 (0.01376), p = 0.604 | −0.01165 (0.01101), p = 0.290 |
| Eleven countries (N = 568,239) | −0.2285 (0.1086), p = 0.035 | −0.2093 (0.0891), p = 0.019 | −0.01184 (0.01451), p = 0.414 | −0.01396 (0.01093), p = 0.201 |

The negative pooled U_it association is therefore not an artefact of applying WGT in these two strict samples: its sign and conventional statistical significance persist in the unweighted estimates. This does not establish causal identification, and unweighted estimates are not a substitute for the survey-weighted primary specification. Pooled D_{g,-i,t} remains statistically insignificant with or without weights. Country-coefficient heterogeneity diagnostics likewise do not reject equality for U_it or D_{g,-i,t} in the weighted or unweighted strict analyses (all Cochran Q p-values exceed 0.05).

Temporal estimates are less stable. In the six-country cohort, the median split is predictor wave 46: the early period (waves 4–46; N = 330,793) gives U_it β = −0.5399 (SE = 0.1266, p < 0.001), while the late period (waves 47–80; N = 328,918) gives β = −0.1866 (SE = 0.1382, p = 0.177). In the eleven-country cohort, the split is wave 55: the early period (waves 28–55; N = 290,406) gives β = −0.2696 (SE = 0.1522, p = 0.076), and the late period (waves 56–80; N = 277,833) gives β = −0.2091 (SE = 0.1506, p = 0.165). D_{g,-i,t} is statistically insignificant in all four period-specific models. Because these are separate period estimates and no formal cross-period coefficient-equality test is reported, the pattern is descriptive evidence of temporal variation, not proof of a structural break.

A formal pooled interaction test of equality of the early- and late-period U_it slopes was estimated successfully in GitHub Actions [run 74](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48401636269). For each cohort, the model uses the same strict M3 sample as the full-period sensitivity, WGT weights, respondent and country × wave fixed effects, and respondent-clustered standard errors. The coefficient on U_it × late-period is the directly estimated late-minus-early slope difference. In the six-country cohort (split at wave 46; N = 659,711; 60,351 respondents), the difference is +0.5504 (SE = 0.1402, p = 0.000087). The baseline early-period U_it coefficient is −0.5904; the implied late-period slope is approximately −0.0400 (= −0.5904 + 0.5504). This is evidence that the conditional U_it association is substantially weaker in the later period within this six-country pooled sample. In the eleven-country cohort (split at wave 55; N = 568,239; 66,946 respondents), the slope difference is −0.0397 (SE = 0.1463, p = 0.786); the early-period coefficient is −0.2105 and the implied late-period slope is approximately −0.2502. There is no evidence of a period difference in the eleven-country cohort. The contrast between cohorts means that temporal heterogeneity is not a general result across the two international samples. The split points are cohort-specific median predictor waves, so the two interaction estimates are not a common-date comparison. These are exploratory stability diagnostics, not tests of a causal structural break; they do not alter the weighted full-period primary estimates or the French reference benchmark.

Taken together, the robustness audit strengthens the evidence that the pooled negative U_it association is insensitive to the weighting choice within the strict international samples, but it qualifies any claim of temporal stability. The pooled D_{g,-i,t} result remains unsupported. International estimates remain exploratory and separate from the French reference benchmark; all coefficients are conditional associations, not causal effects.
### 7.5. Temporal-cutoff and leave-one-country-out sensitivity (run 77)

GitHub Actions [run 77](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48410824397) completed the common-cutoff and LOCO analyses on the strict M3 complete-case samples. The cutoff rule uses common absolute predictor-wave cutoffs (40, 46, 55 and 65) and requires at least eight distinct waves in each period. The tested cutoffs are sensitivity choices, not data-selected break dates.

**Comparabilité des deux estimations temporelles.** Les coefficients issus des régressions séparées (−0,5399 en première période ; −0,1866 en seconde) ne sont pas les mêmes objets estimés que les pentes implicites du modèle groupé avec interaction (−0,5904 ; −0,0400). Dans les régressions séparées, tous les coefficients des variables de contrôle sont réestimés dans chaque sous-échantillon. Dans le modèle groupé, seule la pente de U_it est autorisée à varier via l'interaction U_it × période tardive ; les autres pentes des covariables sont contraintes communes aux deux périodes. L'interaction teste donc une différence de pente de U_it sous cette restriction de paramètres communs, et non une égalité globale de toutes les relations entre périodes. La différence entre les estimations des deux approches ne constitue pas une contradiction ; elle reflète aussi des contraintes de spécification distinctes.

| Cohort | Cutoff wave | Early / late waves | Early / late N | Late-minus-early U_it slope difference (SE) | p-value |
|---|---:|---:|---:|---:|---:|
| Six countries | 40 | 37 / 40 | 279,146 / 380,565 | +0.6499 (0.1517) | <0.001 |
| Six countries | 46 | 43 / 34 | 330,793 / 328,918 | +0.5504 (0.1402) | <0.001 |
| Six countries | 55 | 52 / 25 | 418,076 / 241,635 | +0.1906 (0.1356) | 0.160 |
| Six countries | 65 | 62 / 15 | 523,836 / 135,875 | +0.0574 (0.1616) | 0.722 |
| Eleven countries | 40 | 13 / 40 | 132,816 / 435,423 | +0.2739 (0.1626) | 0.092 |
| Eleven countries | 46 | 19 / 34 | 195,544 / 372,695 | +0.2292 (0.1586) | 0.148 |
| Eleven countries | 55 | 28 / 25 | 290,406 / 277,833 | −0.0397 (0.1463) | 0.786 |
| Eleven countries | 65 | 38 / 15 | 413,647 / 154,592 | −0.1309 (0.1692) | 0.439 |

The six-country results show a significant positive late-minus-early slope difference for cutoffs 40 and 46, but not for 55 or 65. Thus, the evidence of attenuation depends on where the temporal split is placed. In the eleven-country cohort, none of the four differences is statistically significant. The 13-wave early period at cutoff 40 also makes that comparison less balanced than the six-country cutoff-40 split. These results do not identify a unique structural-break date.

The LOCO exercise re-estimates the interaction at each cohort's median cutoff (wave 46 for six countries; wave 55 for eleven countries), excluding one country at a time:

| Six-country cohort: country excluded | Late-minus-early difference | p-value |
|---|---:|---:|
| Belgium | +0.5345 | <0.001 |
| Germany | +0.3359 | 0.050 |
| Spain | +0.5840 | <0.001 |
| France | +0.5825 | <0.001 |
| Italy | +0.6738 | <0.001 |
| Netherlands | +0.5730 | <0.001 |

| Eleven-country cohort: country excluded | Late-minus-early difference | p-value |
|---|---:|---:|
| Austria | −0.0621 | 0.674 |
| Belgium | −0.0449 | 0.762 |
| Germany | −0.0840 | 0.640 |
| Greece | −0.0376 | 0.797 |
| Spain | −0.0037 | 0.982 |
| Finland | −0.0472 | 0.749 |
| France | −0.0769 | 0.621 |
| Ireland | −0.0470 | 0.749 |
| Italy | +0.0871 | 0.587 |
| Netherlands | −0.0671 | 0.659 |
| Portugal | −0.0426 | 0.771 |

In the six-country cohort, the interaction remains positive and statistically significant after each single-country exclusion (Germany is borderline at p = 0.0496 before rounding). This indicates that the result at the median split is not driven by one country. In the eleven-country cohort, no LOCO interaction is statistically significant. The LOCO evidence therefore reinforces the cohort-specific nature of the temporal result; it does not establish that the result generalizes to a broader set of countries.

Overall, run 77 qualifies the earlier median-split finding: temporal attenuation is robust to single-country deletion in the six-country sample, but its significance is not robust to all tested cutoff dates, and it is not detected in the eleven-country sample. These are exploratory stability diagnostics based on the strict M3 sample, not causal tests or proof of a structural break. The weighted full-period pooled estimates, the null pooled D_{g,-i,t} result, and the French reference benchmark remain unchanged.

### 7.6. End-to-end reproducibility confirmation (run 78)

GitHub Actions [run 78](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48478722580) completed successfully on commit `aa1338f6d60d0cbf921c15ac5e7ccb002fe4f9d1`. The run re-executed the scientific unit tests, French monthly and quarterly CES pipeline, cross-country coverage and comparability audit, country-specific and pooled estimations, and aggregate-only artifact upload. Every workflow step completed successfully; the cross-country estimation report has status `estimated`, and the audit reports zero duplicate country × respondent × wave keys. The [aggregate-only artifact](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48478722580/artifacts/16371837054) contains the fresh `cross_country_estimation.json`, `cross_country_comparability.json` and French analysis reports.

The run-78 strict M3 results reproduce the previously reported estimates and support counts: six-country strict M3 N = 659,711 (60,351 respondents), with U_it β = −0.3678 (SE = 0.0931, p < 0.001) and D_{g,-i,t} β = −0.00715 (SE = 0.01376, p = 0.604); eleven-country strict M3 N = 568,239 (66,946 respondents), with U_it β = −0.2285 (SE = 0.1086, p = 0.035) and D_{g,-i,t} β = −0.01184 (SE = 0.01451, p = 0.414). The reference M3 samples remain 706,243 and 649,581 observations, respectively; the strict rule excludes 46,532 rows across 311 cells in the six-country cohort and 81,342 rows across 638 cells in the eleven-country cohort. The rerun therefore confirms, rather than changes, the strict-support results: the pooled negative U_it association persists in both cohorts, while pooled D_{g,-i,t} remains statistically insignificant.

The French reference benchmark is also reproduced: weighted H1 U_it β = −0.2549 (p = 0.154) and H2 D_{g,-i,t} β = +0.00750 (p = 0.802). No change to the reference interpretation is warranted. Run 78 is a reproducibility and integration check, not a new independent sample or a new hypothesis test. International findings remain exploratory, all reported coefficients are conditional associations rather than causal effects, and the French benchmark remains the primary reference.

### 7.7. End-to-end replication and two-way clustered inference (run 81)

GitHub Actions [run 81](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48499901363) completed successfully on commit `1cc7ded734eb15283c6b92ca3b53266efb591448`. The run passed the scientific unit tests, French monthly and quarterly analyses, cross-country comparability audit, country-specific and pooled estimations, and aggregate-only artifact upload. The [run-81 aggregate artifact](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48499901363/artifacts/16386520906) contains `cross_country_estimation.json` and the full two-way covariance results. The workflow timeout was extended to 120 minutes to permit the complete international estimation stage.

For the French reference sample, respondent-only and respondent-plus-wave covariance estimators produce identical point estimates and N, with only the standard errors changing:

| French hypothesis | β | Respondent-clustered SE | p | Two-way SE (respondent + wave) | p |
|---|---:|---:|---:|---:|---:|
| H1: U_it, M2 | −0.25491 | 0.17864 | 0.154 | 0.17666 | 0.149 |
| H2: D_{g,-i,t}, M3 | +0.00750 | 0.02988 | 0.802 | 0.03168 | 0.813 |

Both p-values remain above 0.05. The joint respondent-clustered Wald test on the full-period group-complete sample remains χ²(2) = 2.096, p = 0.351. The covariance sensitivity therefore does not alter the French reference conclusion.

The run also estimates two-way clustered covariance by respondent and country × wave for the pooled international models. The table compares conventional respondent-clustered and two-way clustered standard errors on the same reference and strict M3 samples; point estimates and sample sizes are unchanged.

| Cohort / sample | N | U_it β (respondent SE; p) | U_it two-way SE; p | D_{g,-i,t} β (respondent SE; p) | D_{g,-i,t} two-way SE; p |
|---|---:|---:|---:|---:|---:|
| Six countries — reference | 706,243 | −0.36417 (0.09093; <0.001) | 0.08782; <0.001 | −0.00399 (0.01328; 0.764) | 0.01404; 0.776 |
| Six countries — strict | 659,711 | −0.36778 (0.09312; <0.001) | 0.09296; <0.001 | −0.00715 (0.01376; 0.604) | 0.01441; 0.620 |
| Eleven countries — reference | 649,581 | −0.24043 (0.10190; 0.018) | 0.09973; 0.016 | −0.00334 (0.01265; 0.792) | 0.01317; 0.800 |
| Eleven countries — strict | 568,239 | −0.22848 (0.10858; 0.035) | 0.10613; 0.031 | −0.01184 (0.01451; 0.414) | 0.01505; 0.431 |

The negative pooled U_it association remains statistically significant at 5% under both covariance estimators in both cohorts and both support samples. The pooled D_{g,-i,t} estimates remain statistically insignificant. Two-way clustering modestly changes the standard errors and p-values but does not change the substantive international interpretation. These international results remain exploratory conditional associations, not causal effects.

Run 81 also reproduces the temporal-cutoff and leave-one-country-out diagnostics. For the six-country cohort, the late-minus-early U_it slope difference is +0.6499 (SE = 0.1517, p < 0.001) at cutoff 40 and +0.5504 (SE = 0.1402, p < 0.001) at cutoff 46, but is not significant at cutoffs 55 (+0.1906, p = 0.160) or 65 (+0.0574, p = 0.722). For the eleven-country cohort, none of the four cutoffs is significant (differences +0.2739, +0.2292, −0.0397 and −0.1309; p = 0.092, 0.148, 0.786 and 0.439). At the cohort-median split, the six-country interaction remains positive after every single-country deletion (+0.3359 to +0.6738; p = 0.000005–0.050), while no eleven-country leave-one-country-out interaction is significant (p = 0.587–0.982). The result is therefore cohort-specific and cutoff-sensitive, not evidence of a general cross-country structural break.

The French audit and international estimation are fully reproduced in run 81. The international covariance comparison and the temporal/LOCO checks are sensitivity analyses; they do not replace the pre-specified weighted full-period estimates or alter the French reference status.

### 7.8. Final end-to-end pipeline rerun (10 December 2026)

The latest full WPIV workflow, GitHub Actions [run 48654085370](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370), completed successfully. All steps passed: scientific unit tests; official 2020–2021 monthly and 2020–2025 quarterly CES downloads; French data audit and construction of U_it and D_{g,-i,t}; same-sample economic-identification diagnostics; cross-country coverage and measurement-comparability checks; country-specific and pooled estimation; and aggregate-only report upload. The final manifest records 231,240 French respondent-wave rows, 15,110 respondents, 218,540 valid probability allocations, 12,700 excluded allocations, and a frozen M0–M3 specification. The French M0–M3 complete-case sample remains N = 140,352 and 13,475 respondents. All reference coefficients, sample sizes and cross-country estimates reproduce the previously reported run-81 values to the displayed precision. The run estimates 25 country-specific/pooled models for the six-country cohort and 40 for the eleven-country cohort; no duplicate country × respondent × wave keys are detected. The aggregate-only artifact is [16466270823](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370/artifacts/16466270823). This is an end-to-end reproducibility confirmation, not a new independent sample or hypothesis test.

## 8. Quarterly labour-market expectations: secondary extension

The quarterly CES module provides two subjective labour-market probabilities with a three-month horizon. Q2302 records the perceived probability (0–100) of finding an acceptable job among respondents classified as unemployed; Q2352 records the perceived probability (0–100) of losing the current job among respondents classified as employed. These are expectations, not observed employment transitions. The two outcomes are estimated separately and are not combined into a single labour-market index.

The quarterly audit covers 75,227 French respondent-wave records from 26 quarterly waves (waves 4–79). It links 75,197 records to the monthly panel using exact respondent and wave identifiers (99.96% match); no nearest-wave matching, interpolation or forward filling is used. Before complete-case restrictions, the eligible samples contain 3,230 observations (1,335 respondents) for Q2302 and 43,055 observations (10,878 respondents) for Q2352. The final complete-case samples contain 3,001 observations from 1,301 respondents for Q2302 and 41,167 observations from 10,717 respondents for Q2352. All M0–M3 specifications were estimated for both outcomes under the four combinations of weighted/unweighted estimation and respondent-/two-way-clustered standard errors. No quarterly model fit failed in the completed run-81 baseline.

In weighted M3 for job-finding expectations, the coefficients on individual uncertainty (U_it; β = −1.880, p = 0.660), leave-one-out group mean (β = −0.099, p = 0.975) and leave-one-out disagreement (D_{g,-i,t}; β = −0.455, p = 0.700) are not statistically significant. With two-way clustered standard errors, their p-values are 0.606, 0.967 and 0.633, respectively. In the unweighted respondent-clustered specification, the corresponding p-values are 0.903, 0.524 and 0.888. For job-loss expectations, the weighted respondent-clustered estimates are U_it β = 0.046 (p = 0.955), group mean β = 0.380 (p = 0.383) and D_{g,-i,t} β = 0.0069 (p = 0.956); under two-way clustering, the p-values are 0.953, 0.435 and 0.954. The unweighted respondent-clustered p-values are 0.755, 0.727 and 0.931. The substantive conclusion is unchanged across these inference and weighting checks: the WPIV distributional measures are not statistically associated with either quarterly labour-market expectation in these specifications.

Panel-support diagnostics reveal an important limitation for Q2302. Of its 1,301 complete-case respondents, 590 contribute at least two waves and 711 are singletons; the median is one observation per respondent. Within-person variation is observed for the outcome for 513 respondents, for U_it for 439, and for D_{g,-i,t} for 590. Q2352 has stronger repeated-measures support: 6,871 of 10,717 respondents contribute at least two waves, while 3,846 are singletons; the median is three observations per respondent. Within-person variation is observed for the outcome for 4,613 respondents, for U_it for 5,305, and for D_{g,-i,t} for 6,871. Consequently, Q2302 should be treated as a low-support exploratory fixed-effects analysis, despite successful numerical estimation; its results should not carry primary evidential weight. Q2352 has materially better panel support but likewise provides no evidence for the WPIV predictors. Both outcomes are subjective probabilities conditional on current employment status, not realised transitions, and are not directly comparable across the two populations. The exact-key linkage is highly complete but does not establish causal ordering beyond survey-wave timing. These secondary findings do not alter the reference interpretation of H1 and H2.

## 9. Limitations

Several limitations constrain interpretation. First, the CES is an online panel combining probabilistic and non-probabilistic components. Survey weights address observed calibration dimensions but cannot guarantee the absence of unobserved selection. Second, all key measures are self-reported and may be affected by measurement error, rounding and response behaviour. Third, U_it is entropy over six harmonized categorical scenarios, not the variance of a continuous subjective inflation distribution. Fourth, C6120 is an expectation and not realized spending. Fifth, D_{g,-i,t} measures dispersion in point expectations within an income group and wave; it is not a polarization index, a respondent's perceived peer disagreement, a social-network measure or a causal social-influence measure. Sixth, the entropy index is calculated from six harmonized probability bins and can conceal differences in the location and shape of probability allocations that share the same entropy. Seventh, the fixed-effects model estimates conditional within-person associations and does not establish causality. The dynamic specification includes a lagged dependent variable and may therefore be affected by finite-T dynamic-panel bias. The two-lag difference-GMM sensitivity passes the AR(2) and Hansen diagnostics, but it is unweighted, uses a smaller lag-available sample, omits the age-category controls in the primary FE specification and adds a second outcome lag; it is not a like-for-like correction of the primary WGT-weighted FE estimand. The primary dynamic FE results should consequently be interpreted with this remaining limitation. 

The primary time-varying controls are restricted to monthly variables with verified mappings. Gender, education and household size are linked from the CES background file and are time-invariant, so their main effects are absorbed by respondent fixed effects. EMP_STATUS is a post-wave-32 sensitivity, while B4050 and B4100 are exploratory secondary measures. The alternative weighted-IQR/MAD leave-one-out model specifications and international substantive review have been completed as robustness analyses; further work should now focus on mechanism validation, scale-sensitive interpretation and independent replication. The strict cross-country M3 complete-case support sensitivity and run-81 two-way covariance comparison have been completed, but country-level imprecision in Greece and Portugal remains a limitation.

## 10. Conclusion

This paper operationalizes two distinct dimensions of household beliefs: individual uncertainty over inflation scenarios and disagreement in point inflation expectations across income groups. In the French CES reference analysis, neither measure provides robust evidence of incremental information about next-wave household spending expectations in the survey-weighted primary specification. This is an inference of insufficient evidence, not proof of a zero effect: the approximate confidence intervals remain compatible with a range of negative and positive conditional associations. H1 is sensitive to weighting, H2 remains unsupported across alternative dispersion definitions, and the temporal holdout shows no material predictive improvement.

The results contribute by separating two dimensions of belief distributions that are often conflated: uncertainty within an individual's probability allocation and disagreement across individuals' point expectations. In the French reference sample, neither dimension shows robust incremental explanatory or predictive value under the frozen design. In the international exploratory samples, individual uncertainty is negatively associated with next-wave spending expectations under alternative sample restrictions and two-way clustering, while group disagreement remains unsupported. This cross-country pattern is a useful research lead, not causal confirmation. Future research should test the proposed precautionary-saving and information-fragmentation channels using realised consumption, household liquidity and income-risk measures, or exogenous information variation. It should also examine whether more behaviourally proximate peer groups outperform income-quintile cells. The current results therefore narrow the empirical claim: distributional features of inflation beliefs are not interchangeable, and their incremental relevance depends on the level of measurement, sample and design.

## Data source, acknowledgement and research ethics

**Data source:** ECB Consumer Expectations Survey.

Acknowledgement:

> This paper uses data from the ECB Consumer Expectations Survey.

The analysis uses public-use CES microdata for scientific research only. Respondent identifiers and row-level microdata are not published or exported. No attempt is made to identify respondents or link them to external individual-level databases. A copy of the completed research should be sent to the CES team in accordance with the ECB's microdata terms.

**Code and data availability.** The analysis scripts, configuration files and aggregate-only outputs are versioned in the research repository. The repository is currently private; a public, versioned release or an archived reproducibility package must be made available before journal submission. The CES microdata are not redistributed and must be obtained from the ECB under its own access and use conditions. No respondent-level data or identifiers are included in the public research outputs.

## References

- Arellano, M., & Bond, S. (1991). Some tests of specification for panel data: Monte Carlo evidence and an application to employment equations. *The Review of Economic Studies*, 58(2), 277–297. https://doi.org/10.2307/2297968
- Bańkowska, K., Borlescu, A. M., Charalambakis, E., Dias Da Silva, A., Di Laurea, D., Dossche, M., Georgarakos, D., Honkkila, J., Kennedy, N., Kenny, G., Kolndrekaj, A., Meyer, J., Rusinova, D., Teppa, F., & Törmälehto, V. (2021). *ECB Consumer Expectations Survey: An Overview and First Evaluation*. ECB Occasional Paper Series No. 287. https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op287~ea7eebc23f.en.pdf
- D'Acunto, F., & Weber, M. (2024). Why Survey-Based Subjective Expectations Are Meaningful and Important. *Annual Review of Economics*, 16, 329–357. https://doi.org/10.1146/annurev-economics-091523-043659
- Dimou, M., Dossche, M., Hütten, T., & Kocharkov, G. (2026). Consumption and saving amid uncertainty: Recent insights from the CES. *ECB Economic Bulletin*, Issue 1/2026. https://www.ecb.europa.eu/press/economic-bulletin/focus/2026/html/ecb.ebbox202601_03~e3719ab7bf.en.html
- European Central Bank. (2024). *Consumer Expectations Survey: Methodological Information on the Survey*. February 2024.
- European Central Bank. (2026a). *ECB Consumer Expectations Survey — Microdata Guide*, version 10 (23 October 2026). https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
- Georgarakos, D., & Kenny, G. (2022). Household spending and fiscal support during the COVID-19 pandemic: Insights from a new consumer survey. *Journal of Monetary Economics*, 129, S1–S14. https://doi.org/10.1016/j.jmoneco.2022.02.007
- Kostyshyna, O., & Petersen, L. (2024; revised July 2026). *The Effect of Inflation Uncertainty on Household Expectations and Spending*. NBER Working Paper No. 32939. https://doi.org/10.3386/w32939
- Krüger, F., & Pavlova, L. (2024). Quantifying subjective uncertainty in survey expectations. *International Journal of Forecasting*, 40(2), 796–810. https://doi.org/10.1016/j.ijforecast.2023.06.001
- Nickell, S. (1981). Biases in dynamic models with fixed effects. *Econometrica*, 49(6), 1417–1426. https://doi.org/10.2307/1911408
- Roodman, D. (2009). How to do xtabond2: An introduction to difference and system GMM in Stata. *The Stata Journal*, 9(1), 86–136. https://doi.org/10.1177/1536867X0900900106
- Shannon, C. E. (1948). A mathematical theory of communication. *The Bell System Technical Journal*, 27(3), 379–423. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x; 27(4), 623–656. https://doi.org/10.1002/j.1538-7305.1948.tb00917.x
- Zhao, Y. (2022). Uncertainty and disagreement of inflation expectations: Evidence from household-level qualitative survey responses. *Journal of Forecasting*, 41(4), 810–828. https://doi.org/10.1002/for.2834
