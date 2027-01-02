# Crosswalk — Psychobusiness predictive-comparison components

Date: 2 January 2027  
Scope: metadata and code-history audit across existing research branches.

## Why this crosswalk exists

The repository already contains several predictive-comparison prototypes. The CES preregistration branch must reuse these deliberately and must not imply that they are already integrated, empirically validated or interchangeable.

## Component inventory

### 1. Naïve baselines

Branch: `research/ppm-naive-baselines-v1-2027-01-01`  
File: `docs/PPM_NAIVE_BASELINES_AUDIT_V1.md`

The prior work documents persistence (last observed value), expanding training mean and linear-trend drift. It states that these are one-step synthetic/software baselines and that ARIMA/ETS are not implemented in that module. Reuse these as candidate baselines after porting and target-specific adaptation.

### 2. Strict paired forecast scoring

Branch: `research/paired-forecast-comparison-v1-2027-01-01`  
File: `research_architecture/predictive_mathematics/forecast_comparison.py`

The comparator requires exact agreement on target, horizon, forecast-origin set, valid time and observed actual values. It calculates MAE, RMSE, signed error and paired gains. It does not fit models, certify real-time predictor availability or calculate inferential uncertainty.

### 3. Diebold–Mariano inference

Branch: `research/diebold-mariano-validation-v1-2027-01-02`  
File: `research_architecture/predictive_mathematics/diebold_mariano.py`

The module uses baseline-loss minus candidate-loss, Bartlett Newey–West long-run variance, optional Harvey–Leybourne–Newbold correction, and optional Holm adjustment. It must remain secondary to effect sizes and confidence intervals, with HAC lags and comparison family justified before analysis.

### 4. Nested temporal estimator comparison

Branch: `research/ppm-v2-temporal-nested-folds-v1`  
Files: `temporal_nested_cv.py`, `nested_temporal_comparison.py`

The split generator ensures training prefixes precede validation/test blocks and confines inner folds to each outer training prefix. The estimator comparison covers group lasso, independent ridge and training-mean null; its own documentation explicitly says independent lasso is not yet implemented. It does not audit historical release times, survey weights/design or empirical validity.

### 5. Fair estimator comparison

Branch: `research/ppm-v2-fair-comparison-protocol-v1`  
File: `docs/PPM_V2_FAIR_ESTIMATOR_COMPARISON_PREREGISTRATION.md`

This is a distinct estimator-selection protocol: predictive performance and support recovery are separate questions; group lasso, independent lasso, ridge and null are compared under common folds and estimator-specific tuning. Synthetic DGP results cannot establish real-world PPM predictive superiority.

### 6. General forecasting framework

Branch: `research/forecast-horizon-framework-v1`  
File: `docs/PSYCHOBUSINESS_FORECASTING_FRAMEWORK.md`

This framework separates measurability, association/explanation and predictive gain, and requires temporal validation, availability-at-origin checks, benchmarks and uncertainty.

## Integration decision

1. Preserve the existing WPIV/CES confirmatory analyses; do not modify their estimator definitions or results as part of this protocol.
2. Port/review the paired scoring and DM modules before using them in this branch; preserve their strict common-origin contracts.
3. Reuse the temporal nested split logic only after verifying that its row/time assumptions fit the selected target and forecast horizon.
4. Keep estimator-level synthetic comparisons separate from real-target forecasting comparisons.
5. Add ARIMA, ETS and ARIMAX only as separately tested forecast runners. Their inclusion in the preregistration does not mean they exist today.
6. Lock the exact PPM V2 forecasting implementation, target, features, training protocol and output interface before opening a final holdout.
7. No empirical forecast run is authorized by this crosswalk. Data and measurement gates remain false.

## Current implementation truth

- Existing prior-branch components: documented and tested in their own branches.
- Integrated into the CES preregistration branch: only the metadata contract and validator.
- Real CES vintage authenticated: no.
- Target-specific PPM V2 forecast implementation locked: no.
- ARIMA/ETS/ARIMAX runners integrated: no.
- Real-data comparative forecast results: none.
