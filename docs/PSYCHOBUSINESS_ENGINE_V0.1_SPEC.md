# Psychobusiness Engine V0.1 — Scientific and Technical Specification

**Date:** 2026-12-30  
**Status:** architecture baseline; implementation not yet certified  
**Repository:** `MasterSpectro/psychobusiness_wpiv`  
**Work branch:** `engine/psychobusiness-engine-v0.1-integration-2026-12-30`

## 1. Mission and separation of concerns

Psychobusiness is the research framework for studying psychological, social, historical and institutional mechanisms associated with collective economic behaviour.

Psychobusiness Engine is the software instrument for documenting datasets, defining study populations, constructing indicators, estimating and comparing models, generating conditional forecasts and auditing results.

The engine is not itself scientific evidence. A computational result supports a scientific claim only when its data, estimand, assumptions, method, validation protocol and limitations are documented.

Keep three layers distinct:

1. **Theory:** propositions and mechanisms, including H1–H6.
2. **Models:** mathematical/statistical representations and estimators.
3. **Engine:** reproducible software that applies methods to documented data.

## 2. Scientific hypotheses (open, not established laws)

| ID | Proposition | Empirical question |
|---|---|---|
| H1 | Collective regularities may exist despite imperfect individual predictability. | Are selected aggregate properties more stable or predictable than individual trajectories? |
| H2 | Heterogeneity matters. | Do distributions and group composition add information beyond aggregate means? |
| H3 | Historical and cultural inheritance matters. | Do past experiences, institutions and context contribute to observed behaviour? |
| H4 | Collective behaviour adapts. | Do patterns change after economic, institutional, social or technological transformations? |
| H5 | Rare events and influential actors may alter trajectories. | Are there identifiable structural breaks or influence effects beyond ordinary variation? |
| H6 | Predictions can be reflexive. | Does communicating a forecast change the behaviour it seeks to anticipate? |

Every hypothesis must be operationalized before testing: construct, unit, target population, observable variables, estimand, comparison, confounders, identification strategy, robustness checks and known limitations. A software module does not validate its corresponding hypothesis.

## 3. Functional architecture

| Engine | Responsibility | Minimum output |
|---|---|---|
| Data Engine | Import, schema checks, missingness, versioning, provenance | Immutable source reference, quality report |
| Profile Engine | System, population, geography, period, unit and sampling frame | Study profile |
| Indicator Engine | Transparent transformations and aggregates | Versioned indicator table |
| Scoring Engine | Optional domain-specific scores and sensitivity analysis | Score specification and diagnostics |
| Model Engine | Baselines, estimation, temporal validation, forecasts | Model run and prediction artefacts |
| Scenario Engine | Explicit conditional simulations | Scenario assumptions and simulated outputs |
| Geo Engine | Spatial aggregation where admissible | Geographic outputs with disclosure controls |
| Validation Engine | Leakage checks, uncertainty, calibration, robustness and audit | Validation report |

A Research & Decision Studio may expose these services through a user interface. The interface must not hide uncertainty or turn exploratory results into confirmatory conclusions.

## 4. Model comparison protocol

Initial comparison family:

- **M0:** suitable naïve baseline.
- **M1:** conventional economic/statistical covariates.
- **M2:** psychological mean or aggregate measure.
- **M3:** PPM V2 / distributional and Psychobusiness candidate.
- **M4:** non-linear or complex models, deferred until justified by evidence.

PPM V2 is a candidate, not a presumed winner. Compare models on the same target, sample, information set, forecast origins and horizons. Use chronological splits for primary forecasting claims. Fit preprocessing only on training data. Record exclusions and prevent future information from entering predictors.

Choose metrics for the target: MAE/RMSE and a naïve-relative measure for continuous outcomes; Brier/log-loss and calibration for probabilities; interval coverage and width for predictive distributions. Report effect sizes and uncertainty, not p-values alone. R-squared is never sufficient evidence of predictive value.

For stochastic methods, repeat across declared seeds and report the distribution of results. For time series, use rolling-origin evaluation where feasible. Report performance by horizon. Distinguish sampling, parameter, model, measurement and scenario uncertainty.

## 5. Indicators and scoring

Do not create a universal Psychobusiness score by default. Candidate domains (only when measured adequately) include expectations, disagreement, uncertainty, trust, socioeconomic pressure, adaptation and reflexivity.

Every indicator/score specification must record:
- identifier and semantic version;
- operational definition and formula;
- source variables, units and population;
- time window, frequency and aggregation rule;
- missing-data handling;
- weights and their justification;
- normalization and direction;
- comparability limits;
- validity and sensitivity evidence.

Dispersion is not automatically polarization. Entropy is not automatically disagreement. Influence concentration requires a defensible influence measure. Avoid naming a construct more strongly than the data permit.

## 6. Data governance and admissibility

The CES is a candidate initial demonstration dataset for repeated expectations data. It does not establish transferability to Togo. EHCVM, Afrobarometer and Global Findex require separate admissibility audits before inferential use.

For every source, document provenance, licence, codebook, sampling design, weights, strata, clusters, unit of observation, time coverage, frequency, missingness, harmonization and access restrictions. Preserve survey-design metadata. Never fabricate PSU/strata or longitudinal respondent links. Do not convert cross-sectional data into an artificial time series.

A source may be admissible for exploration but not for representative inference or forecasting. Record the admissibility decision and rationale. Keep microdata private where required; publish only permitted aggregates.

## 7. Common data and run contracts

Minimum entities: Study, System, Population, Dataset, Observation, Variable, Indicator, Score, Model, Forecast, Scenario, Validation and Evidence.

Every run must retain:
- dataset identifier, version and cryptographic fingerprint;
- source and licence metadata;
- population, unit, dates and sampling design;
- transformation and exclusion journal;
- code version, dependency versions and configuration;
- seed and execution environment where relevant;
- model specification and fitted parameters;
- forecast origin, horizon, target and interval method;
- metrics, warnings and limitations.

A result without provenance is not a publishable engine result.

## 8. Initial software interfaces (provisional)

- `create_study(config)`
- `register_dataset(file, metadata)`
- `validate_dataset(dataset_id, study_profile)`
- `define_population(study_id, population_spec)`
- `define_indicator(study_id, indicator_spec)`
- `compute_indicators(dataset_id, indicator_set, protocol_version)`
- `fit_model(dataset_id, model_spec, split_spec, seed)`
- `compare_models(run_ids, comparison_protocol)`
- `forecast(run_id, horizon, origin)`
- `run_scenario(run_id, assumptions)`
- `validate_run(run_id, validation_protocol)`
- `export_report(study_id, run_ids, format)`

These are conceptual contracts, not claims that the repository already implements these APIs.

## 9. Acceptance criteria for V0.1

V0.1 may be called usable only when:
1. Installation and execution are documented.
2. A lawful, documented sample dataset is supplied.
3. Import-to-report workflow completes.
4. Automated unit and integration tests pass.
5. A naïve baseline and model comparisons are reproducible.
6. Temporal leakage tests pass for forecasting workflows.
7. Uncertainty and limitations are visible in reports.
8. Every result can be traced to data, configuration and code.
9. Data restrictions and disclosure controls are enforced.
10. Existing confirmatory WPIV-CES work remains unchanged.

## 10. Repository governance

- Do not commit directly to `main`.
- Do not merge automatically.
- Keep confirmatory WPIV-CES analyses untouched.
- Work on a dedicated branch and provide a diff and test report before proposing a merge.
- Reuse existing code only after interface and scientific-contract review.
- Do not add a duplicate implementation of functionality already present.

## 11. Initial repository audit (2026-12-30)

The default branch currently contains a focused WP IV CES pipeline, not a complete Psychobusiness Engine. The root includes `wpiv/`, `config/`, `tests/`, `scripts/`, `.github/workflows/`, CES metadata and raw CES data. The README documents the WP IV protocol, configuration confirmations, execution command and output manifest.

The existing `wpiv/scientific.py` includes effective sample size, probability-vector validation, normalized entropy, weighted probability distributions, a Jensen–Shannon-type gap, MAE/RMSE and a small normal-equation OLS implementation. The current tests cover entropy, effective sample size, weighted distribution/JSD and exclusion journaling. The CLI audits CSV files and writes a manifest/status; it is not yet a full import-to-model-to-report engine.

The current configuration is WP IV-specific: France, CES, C1150/C1152 probability modules, a next-wave target and a post-wave-31 C1152 mode. The README and data audit explicitly warn against unvalidated C1150/C1152 harmonization and against interpreting prediction as causal proof.

The current `.github/workflows/ppm-sensitivity-benchmark.yml` references `research_architecture/...` paths and a branch filter that are not present in the default-branch tree inspected in this audit. This workflow/path consistency must be checked against its intended branch before relying on it.

### Audit limitations

This was a remote source inspection of selected files and the default-branch tree. No local execution of the repository test suite, no full review of all research branches, no review of every workflow, and no independent verification of the CES raw data were performed in this pass. Therefore this is a scoped architecture audit, not a complete code or scientific audit.

## 12. Next implementation sequence

1. Inventory research branches and their latest commits.
2. Map existing PPM, Monte-Carlo, multi-horizon and collective-aggregation work to this architecture.
3. Identify protected confirmatory paths and branch-specific workflow dependencies.
4. Define interfaces and contracts before coding.
5. Implement the smallest end-to-end vertical slice on this branch: sample data → schema/quality audit → indicator calculation → baseline comparison → report.
6. Add tests for leakage, reproducibility, uncertainty and provenance.
7. Publish a branch diff and test report. No merge without explicit approval.
