# Empirical analyses status — 12 December 2026

**Branch:** `research/psychobusiness-multivariate-validation`  
**Purpose:** evidence-based status of the five reviewer-objection analyses listed in `PRE_SUBMISSION_AUDIT_PLAN_2026-12-11.md`.  
**Rule:** only a reproducible model output or a documented independent calculation can close an analysis. Existing prose is not treated as a new empirical result.

## Results verified from existing artifacts

### A1.3 — Exact unweighted WPIV H1 estimate

**Status: Verified.**

Source: successful WPIV pipeline run [48654085370](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370), artifact `wpiv-audit-reports`, file `20261210T214202Z/unweighted_sensitivity.json`, individual-sample M2.

- Same complete-case sample as the weighted reference: N = 140,352 observations.
- Unweighted H1 coefficient on normalized entropy: β = −0.348292.
- Respondent-clustered standard error: 0.157518.
- 95% Wald interval (normal approximation): [−0.657027, −0.039558].
- p = 0.027028.
- This is a re-estimation of the same panel without WGT, not an independent replication. The survey-weighted primary estimate remains β = −0.2549, p = 0.154.

The WPIV manuscript, writing pack and pre-submission audit table have been updated with the exact estimate.

### A2.1 — Regularization-penalty grid: partial evidence only

**Status: In progress; not closed.**

Source: successful CCA run [48595219038](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219038), artifact `psychobusiness_regularized_cca_wave81.json`.

The artifact records inner-validation first-component correlations for penalties 0.01, 0.03, 0.1, 0.3, 1.0 and 3.0 across three outer partitions. The best inner-validation penalty varies by split:
- Weighted: 3.0, 0.01, 1.0.
- Unweighted: 0.3, 0.01, 0.1.

Held-out canonical-correlation medians are 0.2579 and 0.1752 for the first two weighted components, and 0.2825 and 0.1847 unweighted. These are the selected-model test summaries, not a full held-out performance comparison for every penalty. A local audit of the three inner-validation splits gives mean first-component correlations across λ = 0.01, 0.03, 0.1, 0.3, 1 and 3 of 0.2125, 0.2127, 0.2134, 0.2144, 0.2145 and 0.2120 weighted; and 0.2462, 0.2462, 0.2462, 0.2457, 0.2421 and 0.2350 unweighted. The selected λ varies across splits (weighted 3, 0.01, 1; unweighted 0.3, 0.01, 0.1), consistent with a relatively flat objective at lower penalties and no single stable optimum. The article now reports this descriptive sensitivity. The artifact does not provide component-wise outer-test correlations for every candidate λ, so the full held-out penalty comparison remains open. A supplementary country-level meta-analysis excluding France was also calculated from stored country estimates, but it is not a substitute for the exact pooled leave-France-out regression (details in `SUPPLEMENTARY_AUDIT_CALCULATIONS_2026-12-12.md`).

## Analyses still requiring new calculations

### A1.1 — International cohorts excluding France

**Status: Open.** The current six- and eleven-country international estimates include France. No artifact verifies a pooled re-estimation excluding France under the same outcome, controls, sample rules, weights and covariance estimator. Country-specific estimates cannot simply be averaged and represented as the same pooled fixed-effects estimand.

### A1.2 — Endpoint-excluded / trimmed sensitivity

**Status: Open.** The primary WPIV specification retains the recorded −100/+100 endpoints. No separately labelled re-estimation excluding or trimming those endpoints, with exclusion counts and a comparable sample, is present in the inspected artifacts.

### A2.2 — Standard errors / confidence intervals for the total SCE score

**Status: Open.** The SCE artifact reports weighted score means and bootstrap intervals for score–Q9 dispersion correlations. Those intervals are not uncertainty intervals for the score means themselves. A respondent/design-aware interval for the precisely defined total-score estimand has not been calculated in the available outputs.

## Execution and manuscript decision

The GitHub repository contains the private CES microdata files, including monthly files of tens of megabytes each. The available GitHub connector in this session can inspect repository content and download existing workflow artifacts, but it does not provide a local execution environment for running arbitrary Python/R scripts against those private raw files. No new GitHub Actions workflow was triggered for this audit.

Accordingly, only A1.3 is closed from existing output; A2.1 is partially evidenced; A1.1, A1.2 and A2.2 remain open. The two manuscripts must remain empirical working drafts and must not be labelled submission-ready until the remaining analyses and the other release gates are completed. No uncomputed result has been inserted into either article.
