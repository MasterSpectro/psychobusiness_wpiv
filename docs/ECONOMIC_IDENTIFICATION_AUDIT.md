# WPIV — economic identification audit (design-level, run 81)

**Status:** diagnostic audit; does not amend the frozen confirmatory protocol or estimate new coefficients.  
**Branch:** `automation/wpiv-reproducible-pipeline`  
**Scope:** inspect the implemented M0–M3 design, feature construction, fixed effects, sample restrictions and already validated run-81 results.

## 1. Exact estimands implemented

The monthly outcome is next-consecutive-wave `C6120` (`c6120_next`), a household spending expectation, not realised expenditure. The model is weighted least squares using `WGT`, with respondent and wave fixed effects and respondent-clustered inference (plus a two-way respondent/wave covariance sensitivity).

- **M0:** current `C6120`, `C3010`, `C3110`, income quintile and age-category indicators.
- **M1:** M0 + point inflation expectation `C1120`.
- **M2:** M1 + individual normalized six-bin entropy `U_it`.
- **M3:** M2 + respondent-specific leave-one-out cell mean `mu_loo` and leave-one-out weighted SD `d_loo`.

M0–M2 use the individual complete-case panel. M3 is estimated on a narrower sample that additionally has valid income-quintile × wave statistics and cell effective N ≥ 100. Therefore, M2-to-M3 coefficient changes mix a specification change with a sample change unless M2 is re-estimated on the exact M3 sample. The current code reports M2 in the individual sample and M3 in the group-complete sample; direct coefficient comparisons across those two reported samples are not a clean nested-model comparison.

## 2. What the fixed effects do — and do not do

Respondent fixed effects remove stable respondent-specific levels (including stable background characteristics); wave fixed effects remove shocks common to all respondents in a wave. The model therefore uses within-respondent changes over time, conditional on the included time-varying covariates.

They do **not** remove:
- respondent-specific time-varying shocks that affect both inflation expectations and spending expectations;
- reverse causality or simultaneous updating of inflation and spending expectations;
- time-varying income, liquidity, household composition, credit constraints or policy exposure when not adequately measured;
- selective panel attrition and measurement error in subjective probability allocations;
- unobserved income-quintile × wave shocks that differ across quintiles.

The outcome is itself an expectation, and both regressors and outcome are contemporaneous/forward-looking survey beliefs. This makes a causal interpretation especially demanding. The one-wave-ahead outcome timing does not by itself make the regressors exogenous.

## 3. Does M3 isolate a contextual group effect?

Not fully. The group is France × wave × household-income quintile. `mu_loo` and `d_loo` are calculated from other respondents in the same cell, excluding respondent i. This avoids including respondent i's own `C1120` mechanically in their peer statistic, but the regressors remain constructed from the same survey item and the same cell population.

Important implications:

1. `d_loo` is a cell-level dispersion concept operationalized as a respondent-specific leave-one-out statistic. It is not a directly measured perception of disagreement, social-network exposure or a treatment assigned independently of the respondent.
2. Wave fixed effects absorb the common wave component, but do not absorb all quintile × wave variation. The coefficient on `d_loo` is consequently identified from the remaining within-respondent temporal variation in this constructed cell statistic, including changes across income-quintile cells over time.
3. Since the leave-one-out mean and SD are recomputed for each respondent, they can vary slightly within a cell as the excluded respondent changes. They are not exactly identical for all respondents in a cell.
4. A quintile × wave fixed-effects model would absorb a purely cell-constant `D_gt`; it would therefore not identify a separate coefficient for a cell-constant group statistic. A useful sensitivity is instead to show explicitly how much identifying variation remains in `d_loo` after respondent and wave demeaning, and to compare with a design that clusters at the quintile × wave measurement-cell level (subject to the number of cells and valid small-cluster inference).

The effective-N threshold of 100 improves the stability of the measurement cells but does not establish exogeneity or independent treatment assignment.

## 4. U_it versus C1120: distinct constructs, not yet demonstrated independent information

`U_it` is normalized Shannon entropy of the harmonized six-bin subjective inflation-probability distribution; `C1120` is the point inflation expectation. They are conceptually distinct: a respondent can have the same mean expectation but different dispersion across scenarios. However, the current code does not report the empirical within-respondent correlation, partial correlation, residual variance, condition number or variance-inflation diagnostics for `U_it` conditional on `C1120` and the fixed effects.

Thus the conceptual distinction is defensible, but the degree of empirical separability in the estimation sample remains unverified. A significant coefficient would establish incremental conditional association only; it would not prove a distinct causal channel. Conversely, the non-significant French estimate does not prove that individual uncertainty has no effect.

## 5. What run 81 already says

French confirmatory sample (N = 140,352):
- M2 `U_it`: β = −0.25491; respondent-clustered p = 0.154; two-way respondent/wave p = 0.149.
- M3 `d_loo`: β = +0.00750; respondent-clustered p = 0.802; two-way p = 0.813.
- Joint H1/H2 Wald test: χ²(2) = 2.096, p = 0.351.

These estimates do not support H1 or H2 at 5%. They are not evidence of a zero effect. International pooled M3 shows a negative, statistically significant conditional association for `U_it` in the six- and eleven-country samples, while `d_loo` is not significant; those analyses remain exploratory and do not resolve the French identification problem. The quarterly extension reports weak within-person support for Q2302 and no significant WPIV predictor for Q2302 or Q2352.

## 6. Implementation gaps to close before stronger interpretation

The current monthly model exporter reports coefficients, standard errors, p-values and within/overall R², but does not yet export the following identification diagnostics:

- same-M3-sample nested comparison of M0–M3, with incremental within-R² and partial Wald tests for `C1120`, `U_it`, and (`mu_loo`, `d_loo`);
- respondent-level within-person SD / nonzero-change share / number of distinct values for `C1120`, `U_it`, `mu_loo`, and `d_loo`;
- within- and between-respondent correlations, plus two-way-demeaned and partial correlations of `U_it` with `C1120`;
- residual variance of `U_it` after projecting on `C1120`, controls, respondent FE and wave FE; condition number/rank diagnostics for the transformed design;
- distribution of the number of distinct quintile × wave measurement cells, effective N, and number of cells contributing identifying variation;
- inference sensitivity that recognizes the quintile × wave level at which `d_loo` is measured, with an explicit few-cluster warning if cell counts are limited;
- exact M2 re-estimation on the M3 complete-case sample to separate sample-composition effects from the addition of group regressors.

These should be added as a **separate exploratory diagnostic stage**, not silently inserted into the frozen primary specification. Do not promote new coefficients or change hypotheses until the diagnostics are run on the same frozen data snapshot and reviewed.

## 7. Decision

**Current conclusion:** M0–M3 distinguish the constructs at the level of their definitions and estimate incremental conditional associations, but the existing run-81 evidence does not demonstrate that `U_it` and `D_gt` are empirically orthogonal, independently varying causal exposures. Respondent and wave fixed effects are useful controls, not a complete identification strategy. Retain the non-causal language in the manuscript. The French primary evidence currently does not support H1/H2 at 5%; international U_it associations are exploratory.

**Next technical action:** implement the diagnostic outputs listed in §6 in a separate script/report, run them on the exact French M3 sample, and publish only aggregate diagnostics. Preserve the frozen model formulas and PR #1 draft status.


## 8. Exploratory diagnostic implementation added

A separate script, `scripts/economic_identification_diagnostics.py`, is now wired into the GitHub Actions workflow after the French monthly pipeline. It reconstructs the frozen French M3 complete-case sample and re-estimates M0–M3 on that **same sample**, then exports aggregate-only diagnostics:

- nested incremental Wald tests and within-R² changes for C1120, U_it, and the joint group terms;
- respondent-level repeated-observation support, within-person change shares and within-person standard deviations;
- weighted partial correlation between U_it and C1120 after common controls and respondent/wave effects, plus residual SDs when each is conditioned on the other;
- within-cell and between-cell support for the leave-one-out dispersion measure;
- weighted SVD rank/conditioning diagnostics for the individually two-way-FE-residualized regressor matrix;
- a two-way respondent × income-quintile-wave-cell clustered covariance sensitivity, with explicit cluster counts and failure reporting.

The workflow artifact includes `economic_identification_diagnostics.json`. No respondent identifiers, microdata, or row-level residuals are exported. The frozen primary pipeline, model formulas, sample gates and confirmatory estimates are not altered. This is a separate exploratory diagnostic stage; its outputs must be reviewed before any manuscript interpretation is changed.
