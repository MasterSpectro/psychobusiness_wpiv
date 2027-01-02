# PPM V2 — target-specific specification and lock register V0.1

**Date:** 2 January 2027  
**Status:** audit dossier / provisional specification — **NOT LOCKED**  
**Purpose:** prepare a reproducible PPM V2 forecast implementation without inventing undocumented model choices or authorizing empirical CES/HICP estimation.

## 1. Decision summary

The current CES preregistration branch does not contain a target-specific PPM V2 forecasting implementation. Its machine-readable registry explicitly marks PPM V2 as `prototype_exists_not_locked_for_target`, with a null locked-specification reference. The crosswalk identifies a nested temporal estimator prototype on a separate research branch, but that prototype is not itself an HICP forecast system and does not establish historical predictor availability.

Consequently, this document records what is supported by the repository, proposes a transparent target-specific architecture for review, and lists the decisions that must be resolved before implementation is called PPM V2 or any final holdout is opened. **No empirical forecast is authorized by this document.**

## 2. Scientific estimand and claim boundary

The existing research specification states:

`H_P2: I(Y_{t+h};D_t\mid X_t,M_t,\mu_t)>0`

The CES empirical protocol operationalizes part of this hypothesis as an incremental out-of-sample prediction question: do pre-specified distributional characteristics add predictive information beyond conventional economic covariates and the mean expectation measure?

This is not, by itself, a non-parametric estimate of conditional mutual information. A lower forecast loss is evidence of predictive increment only for the specified target, population, origins, horizon, information set and model family. It does not establish psychological causality, universal laws, or individual-level prediction.

For the primary HICP track, the prediction unit is one France-monthly-CES-wave aggregate. Individual respondents are inputs to the wave-level feature construction; they are not independent replications of the aggregate HICP outcome.

## 3. Evidence currently present in the repository

### 3.1 Confirmed configuration facts

- Country: France (`FR`); monthly CES analysis.
- The primary empirical protocol uses post-wave-31 observations and native C1152_1–C1152_10 only.
- C1152 components are respondent-assigned probability points on a 0–100 scale. Valid rows must be checked against the official sum-to-100 rule and special-value policy.
- The monthly survey weight is named `WGT` in `config/variables.yml`; the applicable guide/version and exact weight semantics must still be verified for every vintage.
- The repository research specification lists mean, dispersion, asymmetry, entropy, polarization and concentration of influence as candidate distributional characteristics, each subject to its own measurement/support conditions.
- The study configuration lists M0 outcome-only, M1 conventional economic covariates, M2 mean psychological measure, and M3 mean plus distributional characteristics. It sets `primary_model: M3`.
- The empirical protocol identifies France HICP annual inflation at t+12 as the primary candidate outcome.
- The protocol's gates for vintages, release history, target alignment, predictor availability, construct stability, temporal comparability and signed freeze remain false.

### 3.2 Existing analytical definitions that must not be silently expanded

The existing `wpiv/scientific.py` contains functions for weighted probability distributions, normalized entropy, weighted mean individual entropy, a Jensen–Shannon gap, effective sample size, OLS and MAE/RMSE. These are descriptive/calculation primitives, not a complete PPM V2 forecaster. They do not implement an audited end-to-end training, tuning, temporal validation, uncertainty or forecast-production pipeline.

The Jensen–Shannon gap currently implemented is:

`H(weighted mean distribution) - weighted mean individual entropy`

It may be reported as a distributional disagreement/heterogeneity statistic under its assumptions. It must **not** be relabelled polarization without a separately justified polarization construct.

## 4. Target and variable inconsistencies requiring resolution

There is a material inconsistency across current configuration documents:

- `config/predictive_benchmark_protocol.json` and the predictive comparison protocol identify the secondary behavioral track as **CES C6120 household spending expectations at the next eligible wave**.
- `config/outcome.yml` instead identifies **C1120 individual open-ended price expectations at the next wave**.

These are not interchangeable constructs. No secondary CES behavioral forecast may be implemented until the project owner selects the intended variable, verifies its exact questionnaire wording, scale, wave availability, coding, vintage and temporal comparability, and updates the conflicting documents consistently.

The primary HICP track is not affected by that naming discrepancy, but its first-release target-vintage and origin-availability gates remain blocking.

## 5. Proposed primary-track data architecture

For each eligible forecast origin (t):

1. Freeze the information set to records demonstrably available by the CES release date at origin (t).
2. Validate the C1152 instrument and respondent eligibility using the matching metadata version.
3. Apply the documented monthly survey weight; preserve raw counts, valid counts, exclusion reasons, weight totals and effective sample size.
4. Aggregate respondent-level probability vectors into one wave-level feature row. Never duplicate the same HICP target across respondent rows and then treat those rows as independent time observations.
5. Join the wave-level feature row to the HICP target at the pre-registered month (t+12), using the approved first-release policy and the documented A0030 month mapping.
6. Retain an explicit origin ledger with the release timestamp, target month, target first-publication timestamp, vintage hashes and the availability status of every predictor.

No missing wave, missing target or unavailable predictor may be silently interpolated or backfilled.

## 6. Candidate predictor blocks — provisional, not a final feature lock

The following notation is a proposed organization consistent with the existing research specification. Exact operational variables, transformations and exclusions remain to be approved.

- (X_t): conventional economic predictors, only where a source, release timestamp, vintage and origin-availability rule are documented.
- (mu_t): mean expectation information derived from the valid C1152 probability vectors. The exact scalar summary or summaries must be specified; a probability-vector mean and a scalar expected-value transform are not automatically equivalent.
- (D_t): distributional information beyond the mean. Candidate descriptors include dispersion, asymmetry and entropy-related measures. Each requires a precise formula, support definition, missingness rule and stability assessment.
- Additional constructs such as polarization or concentration of influence are excluded from the primary feature set until a defensible operational definition and validation plan exist.

For the C1152 probability bins, any scalar expectation calculation must define bin representatives, including the open-ended tail bins. Different tail assumptions can materially alter the result; they must be sensitivity-tested and frozen before final testing. The native probability vector can be retained as a vector-valued representation, but dimensionality reduction or regularization then becomes a model choice that must be tuned inside training windows only.

## 7. Candidate model ladder and relationship to PPM V2

The existing M0–M3 ladder is a useful nested scientific comparison, but it is not yet a complete algorithmic definition of PPM V2:

| Model | Existing conceptual role | Required interpretation |
|---|---|---|
| M0 | Outcome-only baseline | Historical target dynamics only; exact forecast equation still to be specified |
| M1 | Conventional economic covariates | M0 plus pre-approved (X_t) |
| M2 | Mean psychological measure | M1 plus the locked (mu_t) representation |
| M3 | Mean plus distributional characteristics | M2 plus the locked (D_t) block |

The incremental distributional question is primarily M3 versus M2, while the overall PPM comparison must also be made against the naïve, statistical and econometric forecast benchmarks in the predictive comparison protocol.

**Provisional recommendation for implementation design:** retain M0–M3 as nested ablation tracks, and designate the final PPM V2 candidate as the best fully pre-specified distribution-aware model selected using development origins only. Do not use the term “PPM V2” for an arbitrary model that happens to include many features.

## 8. Estimator, tuning and uncertainty decisions still open

The current repository does not lock the following target-specific choices:

1. Forecast equation and link/scale for the HICP annual inflation rate.
2. Whether predictors enter contemporaneously, with lags, or as pre-specified changes; lag selection must be training-only.
3. Whether the forecast is a direct (h=12) model or a recursive multi-step model. The protocol currently defines a direct 12-calendar-month target; the implementation should preserve that estimand unless a new protocol is approved.
4. Candidate estimator family: low-dimensional regularized regression, group lasso, ridge, or another justified estimator. The nested prototype's synthetic estimator comparison does not decide this.
5. Penalty grid, feature scaling, feature selection and hyperparameter search space.
6. Minimum training window and minimum effective number of temporal origins.
7. Predictive distribution construction and interval calibration method.
8. Handling of structural breaks, outliers, missing predictors and failed fits.
9. Practical gain threshold and block-bootstrap length, fixed on development data before final holdout access.

All preprocessing, imputation, scaling, feature selection and hyperparameter tuning must be fitted inside each training window. The final holdout cannot be used to choose among estimators or feature definitions.

## 9. Forecast interface required for the future engine

Every model runner should implement the same conceptual interface:

- **Input:** target identifier, forecast origin, training-only history, origin-available predictor snapshot, target horizon, and frozen model configuration.
- **Output:** model/version identifier, origin, target period, point forecast, predictive quantiles or intervals, training-window bounds, feature manifest, preprocessing/tuning record, convergence status and reproducibility metadata.
- **Audit:** prove that no input has a release timestamp after the forecast origin; reject a forecast if required origin-time fields are absent.
- **Scoring:** join forecasts to observed targets only after the target-vintage policy is applied; score only common target/origin pairs across models.

The output should be aggregate-only. No respondent-level records, identifiers or sensitive microdata may be written to public artifacts.

## 10. Mandatory lock checklist

The following items must be resolved and reviewed before the PPM V2 specification can be labelled locked:

- [ ] Resolve C6120 versus C1120 in the secondary outcome configuration.
- [ ] Freeze the HICP first-release target definition and vintage policy.
- [ ] Verify C1152 wording, coding, valid-response rules and weight semantics against the exact guide version for each included vintage.
- [ ] Define (mu_t) exactly, including any bin-representative and tail assumptions.
- [ ] Define every included (D_t) statistic mathematically and justify why it is not a relabelled proxy for another construct.
- [ ] Freeze (X_t) source variables and release-time availability at every origin.
- [ ] Specify M0–M3 equations and the exact distinction between M3 and the final PPM V2 candidate.
- [ ] Select estimator family, regularization, tuning grid and nested temporal procedure.
- [ ] Define predictive distribution, interval calibration and failure handling.
- [ ] Determine training-window and effective-origin requirements from authenticated coverage.
- [ ] Freeze the practical-gain threshold and uncertainty procedure using development data only.
- [ ] Link the locked specification to versioned code and tests before opening the final holdout.

## 11. Explicit non-authorization

This dossier does not pass any data or measurement gate. It does not authorize opening or scoring the final holdout, fitting PPM V2 on CES/HICP, claiming an empirical predictive gain, modifying confirmatory WP_IV/CES analyses, or publishing respondent-level data.

A later lock must be a separately reviewed, versioned decision. Any post-lock change to the target, predictors, feature definitions, estimator, tuning or holdout procedure creates a new specification version and requires a genuinely untouched evaluation set.
