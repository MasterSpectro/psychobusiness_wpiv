# PPM V2 — mathematical feature contract and implementation audit V0.1

**Date:** 2 January 2027  
**Status:** provisional research specification; not locked; no empirical execution authorized.  
**Scope:** mathematical definitions for candidate wave-level C1152 features and audit of the existing descriptive primitives. This document does not change WP_IV confirmatory analyses.

## 1. Notation and admissible input

For one country and one CES monthly wave, let i=1,...,n index eligible respondents and j=1,...,K index the native C1152 probability bins. Let x_{ij} be the respondent's probability points for bin j and w_i the applicable monthly survey weight.

A respondent row is admissible only if:
- all K required values are present, finite numeric values;
- 0 <= x_{ij} <= 100;
- the official vintage-specific rule for the sum of probability points is satisfied (the repository currently uses a provisional tolerance of 0.02 percentage point after scaling; this must be checked against the CES documentation);
- the row passes the official special-value and respondent eligibility rules;
- w_i is finite and strictly positive.

Define p_{ij}=x_{ij}/100. The sum-to-one condition is sum_j p_{ij}=1 within the approved tolerance. Do not silently renormalize invalid rows: preserve an exclusion journal with one mutually exclusive primary reason and raw/valid counts.

The wave-level prediction row is one aggregate observation. Respondents contribute to its features; they are not independent replications of a monthly HICP target.

## 2. Weighting and effective sample size

For admissible rows, W=sum_i w_i and alpha_i=w_i/W. Require W>0 and all weights finite and positive.

The Kish effective sample size is:

n_eff = (sum_i w_i)^2 / sum_i(w_i^2).

Report n, n_eff, W, minimum/maximum weight, coefficient of variation of weights, and the number excluded. n_eff is a weight-concentration diagnostic, not a substitute for design-based variance estimation; it does not account for clustering or stratification.

## 3. Mean probability distribution and scalar expectation

The weighted mean probability vector is:

q_j = sum_i alpha_i p_{ij},  j=1,...,K.

It satisfies q_j>=0 and sum_j q_j=1, subject to floating-point tolerance. This vector is the primary nonparametric summary of the aggregate distribution of assigned probabilities.

A scalar expected-value feature requires bin representatives r_j fixed by a documented measurement rule:

m_i = sum_j p_{ij} r_j
mu = sum_i alpha_i m_i = sum_j q_j r_j.

For closed bins, r_j may be the midpoint only if that convention is justified by the questionnaire's bin definitions. Open-ended lower/upper tail bins do not have a unique midpoint. Their representatives must be pre-specified and sensitivity-tested on development data; no arbitrary finite endpoint may be treated as observed fact. The probability vector q and the scalar mu are distinct representations and must not be conflated.

## 4. Candidate distributional descriptors

All measures below are wave-level features computed from the same valid respondent set and weights. Definitions are provisional candidates, not validated psychological constructs.

### 4.1 Dispersion of individual implied expectations

Given the locked representatives r_j and m_i above:

s_m^2 = sum_i alpha_i (m_i - mu)^2.

This is between-respondent dispersion in scalar implied expectations. It is sensitive to tail representatives and should be accompanied by sensitivity analyses. It is not the same as uncertainty within each respondent's probability distribution.

### 4.2 Mean within-respondent uncertainty

For K>1, normalized Shannon entropy for respondent i is:

h_i = [-sum_j p_{ij} log(p_{ij})] / log(K),

with 0 log(0)=0. Then:

H_within = sum_i alpha_i h_i.

This describes the average diffuseness of individual probability allocations. It does not measure disagreement between respondents.

### 4.3 Entropy of the aggregate probability vector

H_between = [-sum_j q_j log(q_j)] / log(K).

This describes diffuseness of the aggregate mean probability vector. It does not by itself distinguish whether individuals agree or disagree.

### 4.4 Jensen–Shannon disagreement gap

J = H_between - H_within.

For a common bin support and normalized weights, J is the weighted Jensen–Shannon divergence between the individual probability vectors and their mixture, normalized by log(K), and should lie in [0,1] up to numerical tolerance. It measures disagreement/heterogeneity in probability allocations.

**Terminology restriction:** J is not automatically polarization. Polarization requires a separate construct definition involving, for example, separation into opposed clusters or poles, plus a validation argument. Do not use “polarization” as a synonym for high J.

### 4.5 Skewness and other higher moments

Skewness of the distribution of m_i may be considered only after mu and s_m are locked, with a declared weighted central-moment formula and a rule for zero/near-zero variance. It remains sensitive to tail representatives. It is not part of the initial mandatory feature set.

### 4.6 Excluded pending operationalization

“Concentration of influence” cannot be inferred from C1152 probabilities and survey weights alone. It needs a separately observed influence/network/exposure measure and a defensible estimand. Polarization is also excluded until independently defined. Neither should be added as a proxy label.

## 5. Proposed nested feature blocks

For each origin t, and only using information available at that origin:

- X_t: conventional economic predictors with source, release timestamp, vintage and transformation recorded.
- mu_t: the locked scalar expectation feature; q_t may be used as an alternate vector representation only under a separately specified dimension-reduction/regularization plan.
- D_t: initially candidate s_m^2, H_within, H_between and J, subject to collinearity and construct-stability review. Do not assume all four add independent information.

The ablation ladder remains:
- M0: target-history-only features;
- M1: M0 + X_t;
- M2: M1 + mu_t;
- M3: M2 + the pre-approved D_t block.

The central incremental test for distributional information is M3 versus M2 on identical origins and target vintages. Overall model performance must also be compared with the external naïve, statistical and econometric benchmarks. M3 is a feature-block label, not a fully specified estimator and not automatically the final PPM V2.

## 6. Temporal and leakage contract

Every predictor datum must carry at least: source identifier, reference period, publication/release timestamp, vintage identifier/hash, transformation version and availability status. A feature is admissible at origin t only if its release timestamp is no later than the actual origin cutoff and the exact vintage was accessible then.

All transformations, scaling, missing-data handling, feature selection and tuning are fitted within each training window. No revised target or predictor value may be substituted into a real-time backtest unless that analysis is separately labelled retrospective.

The direct HICP t+12 estimand must remain distinct from a recursive forecast. The origin ledger must record the CES release timestamp, A0030-derived reference month, target month, target first-publication timestamp and the vintage used for scoring.

## 7. Audit of existing implementation: wpiv/scientific.py

The current module provides useful descriptive primitives but does not yet enforce the complete contract above.

| Function | Existing behavior | Required hardening before production use |
|---|---|---|
| effective_sample_size | Computes Kish n_eff | Reject non-finite, zero or negative weights; avoid silently returning a misleading value for invalid input. |
| valid_probability_row / filter_probability_rows | Checks numeric conversion, bounds and sum tolerance | Explicitly reject NaN/inf; special-value policy and respondent eligibility must be applied before this function; weight validity is not checked here. |
| normalized_entropy | Normalizes input mass and computes entropy | Reject NaN/inf, negative values and zero mass; decide whether arbitrary positive mass should be normalized or whether probability vectors must already sum to one. |
| weighted_probability_distribution | Computes weighted average vector | Validate finite positive weights and finite probabilities; reuse one shared row validator; require non-empty rows; report denominators and exclusions rather than accepting unchecked rows. |
| weighted_mean_individual_entropy | Computes weighted mean entropy | Apply exactly the same valid-row and weight set as aggregate q; validate finite positive weights and probability vectors. |
| jensen_shannon_gap | Returns H(q)-weighted mean H(p_i) | Preserve its disagreement/heterogeneity interpretation; assert numerical range within tolerance; reject inconsistent row sets and invalid weights. |
| safe_mae / safe_rmse | Computes loss over zip(actual,predicted) | Reject unequal lengths, empty arrays and non-finite values; zip currently truncates silently. |
| fit_ols | Solves normal equations by elimination | Normal equations can be ill-conditioned; add finite/rank/conditioning diagnostics or use a stable QR/SVD implementation before production. |
| predict | Applies coefficients | Validate required fields, finite inputs and coefficient completeness. |

These are code-quality findings from static inspection, not claims that an empirical analysis failed. Existing functions should not be changed in the confirmatory WP_IV path as part of this research-only specification task.

## 8. Required unit and property tests before implementation

1. Probability vectors with exact sum 100 pass; missing, nonnumeric, special, negative, >100, NaN and infinite values fail with explicit reason codes.
2. Zero, negative, NaN and infinite weights fail; multiplying all valid weights by a positive constant leaves q, weighted means and n_eff unchanged.
3. q is non-negative and sums to one; identical respondent vectors produce J=0.
4. A two-group opposed allocation example produces positive J, while a single common diffuse allocation produces J=0; neither result alone is labelled polarization.
5. H_within and H_between lie in [0,1], and J lies in [0,1] within numerical tolerance.
6. Reordering respondents leaves weighted aggregates unchanged.
7. Changing tail representatives changes mu and s_m only as expected; q, H_within, H_between and J remain unchanged.
8. Empty samples, one-bin edge cases, all-zero vectors and inconsistent supports fail explicitly or follow a documented edge-case rule.
9. Forecast feature construction rejects any predictor with release timestamp later than origin.
10. Train/test transformations are fit only on training rows; test rows cannot alter scaling, imputation, feature selection or tuning.
11. Forecast scoring rejects unequal lengths and non-finite actual/predicted values.
12. A common-origin scoring test confirms that every compared model is evaluated on the same origin-target-vintage pairs.

## 9. Lock decisions still outstanding

This document deliberately does not choose:
- the official C1152 special-value and sum rule by vintage;
- the official WGT semantics and applicable guide version;
- the scalar bin representatives and tail sensitivity range;
- the final subset of D_t features;
- any conventional predictor list X_t and release-time contract;
- estimator family, penalty grid, lag structure and minimum training window;
- predictive distribution and interval calibration method;
- practical gain threshold, block length and inferential feasibility;
- final holdout dates.

Those choices require authenticated data documentation and development-only analysis, followed by a versioned lock before final holdout access.

## 10. Non-authorization

No CES/HICP empirical fit, holdout access, predictive superiority claim, respondent-level export, change to confirmatory WP_IV/CES analysis, merge or main-branch modification is authorized by this document.
