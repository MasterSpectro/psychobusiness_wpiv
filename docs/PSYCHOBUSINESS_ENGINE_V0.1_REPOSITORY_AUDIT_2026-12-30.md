# Psychobusiness Engine V0.1 — repository audit and integration decisions

**Date:** 2026-12-30  
**Target branch:** `engine/psychobusiness-engine-v0.1-integration-2026-12-30`  
**Audited research branch:** `research/collective-aggregation-monte-carlo-2026-12-29`  
**Status:** source-level audit; no claim of a fresh local test run.

## 1. Executive finding

The repository already contains meaningful scientific research prototypes. It does not yet contain a complete, integrated, user-facing Psychobusiness Engine workflow.

The implementation strategy is therefore **integration before reinvention**: preserve the research modules, wrap them in explicit data/run contracts, and add the smallest safe vertical slice. Do not duplicate the forecasting or aggregation algorithms in a second codebase.

## 2. Components confirmed by source inspection

### 2.1 Forecasting and PPM

- `research_architecture/predictive_mathematics/forecast_engine.py`: standard-library expanding-window one-step forecast comparison; naive persistence plus M0–M3; OLS by default; explicit optional ridge penalty; final chronological holdout helper.
- `multivariate_engine.py`: PPM V2 prototype with separate predictor/outcome dimensions, train-only standardization, chronological inner penalty selection, macro baseline, psychological/distributional feature blocks, ablations and multi-task group-lasso option.
- `collective_aggregation_simulation.py`: individual, group and population shocks; heterogeneous fixed factor loadings; common-shock variance break; seed-level Monte-Carlo output.
- `survey_weighted_ols.py`, `survey_data_audit.py`, measurement uncertainty, alternative hypotheses and sensitivity modules are present in the research architecture.

### 2.2 Tests found

The predictive mathematics test directory includes tests for:
- alternative hypotheses;
- collective aggregation simulation;
- cross-sectional engine;
- forecast engine;
- measurement uncertainty;
- multivariate engine;
- Monte-Carlo and sensitivity benchmarks (additional files are present in the directory listing).

The collective aggregation test file explicitly checks reproducibility, analytical variance identities, common and cluster shocks, heterogeneous loadings, regime breaks, multi-seed retention and invalid inputs. The multivariate test file checks dimensions, ablations, reproducibility, DGP suite contracts and invalid panels.

The collective aggregation research note reports 9/9 local unit tests passed for that module. This is a historical report in the branch, not a fresh execution in this audit. It is a software stress test on synthetic data, not empirical validation.

## 3. Important boundaries and gaps

1. **No integrated application workflow confirmed.** Source inspection did not establish an import → dataset validation → study profile → indicator computation → model comparison → report path exposed through one stable interface.
2. **No user-facing runtime confirmed.** The `runtime/` directory contains an embedded Windows Python distribution and binary runtime files. It must not be mistaken for the Engine application or treated as the canonical cross-platform runtime.
3. **Data contracts need a shared implementation.** Research scripts use module-specific structures. A versioned dataset manifest, study profile, run manifest, provenance journal and result schema must connect them without changing their scientific algorithms.
4. **Validation remains incomplete for real data.** The PPM status document explicitly leaves complex-survey design inference, real-data benchmarking, predictive intervals/calibration, geographical validation and some uncertainty propagation as outstanding or conditional.
5. **Synthetic evidence must stay labelled.** Synthetic DGP recovery, Monte-Carlo tests and unit tests validate declared software behaviour only. They do not establish the truth of H1–H6 or real-world predictive superiority.
6. **WPIV/CES is a protected workstream.** Engine integration must not rewrite confirmatory WPIV/CES analyses, frozen specifications, data or outputs.
7. **Workflow status not freshly certified.** Workflow definitions and historical run references exist, but this audit did not launch a new Actions run or inspect a fresh completed run for the integration branch.

## 4. Integration decisions

- Reuse the existing forecasting, multivariate, survey-audit, uncertainty and aggregation modules through thin adapters.
- Keep the current research modules as the scientific implementation layer; avoid copying their equations into a new Engine module.
- Introduce a small Engine package with versioned schemas and orchestration only:
  1. study configuration and profile;
  2. dataset registration and fingerprint;
  3. schema/quality/admissibility report;
  4. explicit indicator registry and transformation journal;
  5. model adapter and common evaluation sample;
  6. run manifest and machine-readable report.
- Make the first vertical slice synthetic and self-contained, with an openly documented toy dataset. It must never use protected CES microdata or silently read WPIV/CES outputs.
- Fail closed when required metadata are absent. Do not invent survey weights, strata, PSUs, respondent links, time indexes or geographical identifiers.
- Label outputs as `synthetic_software_test`, `exploratory`, `empirical` or `confirmatory`; the Engine must never upgrade evidence status automatically.
- Keep all work on the dedicated Engine integration branch. No direct push to `main`; no automatic merge.

## 5. Recommended first vertical slice

**Input:** a small synthetic CSV with an explicit schema and time variable.  
**Stage A — Register:** record file hash, source label, licence/status, schema version, unit, period and target.  
**Stage B — Validate:** check required columns, types, duplicate keys, missingness, finite values, ordering and temporal coverage. Emit errors and warnings without silently repairing the source.  
**Stage C — Profile:** record population, observational unit, geography, sampling design status and admissibility.  
**Stage D — Indicators:** compute only predeclared transparent indicators; store formula, inputs, version and missing-data rule.  
**Stage E — Model:** call the existing naive/M0–M3 forecast implementation through an adapter on a common chronological sample. Keep the multivariate PPM V2 adapter as a separate optional model family until its interface and test coverage are reconciled.  
**Stage F — Report:** produce JSON plus a concise Markdown report with dataset fingerprint, code version, run configuration, exclusions, metrics, limitations and evidence status.

Acceptance tests for this slice:
- deterministic result for fixed input and seed;
- rejection of missing required columns, duplicate time keys and non-finite values;
- no random train/test split;
- identical forecast origins and target observations across compared models;
- no preprocessing fitted on future observations;
- reproducible manifest and SHA-256;
- synthetic evidence label always retained;
- tests do not import or mutate WPIV/CES confirmatory pipeline code.

## 6. Next implementation sequence

1. Add versioned JSON Schemas for Study, DatasetManifest, IndicatorSpec, ModelRun and ValidationReport.
2. Implement dataset registration, validation and provenance without modifying research algorithms.
3. Implement a thin adapter for `forecast_engine.py` and a small deterministic synthetic fixture.
4. Add end-to-end tests for the vertical slice.
5. Add report generation and a documented local CLI.
6. Add a dedicated CI workflow scoped to Engine package/tests only.
7. After the slice passes, integrate PPM V2 and the collective aggregation module as separate registered capabilities.

## 7. Scope of this audit

Inspected source files and directory listings on the named research branch, plus the Engine specification and autonomous execution plan on the integration branch. This was not a complete review of every repository file, dependency, workflow, branch or dataset. No local code execution was performed in this audit. The findings above must not be presented as a complete security audit, scientific validation or release certification.


## 8. Engine V0.1 vertical-slice implementation and CI update

After the source audit, a first orchestration slice was added under `psychobusiness_engine/`:

- CSV loader with strict schema, numeric, finite-value, non-negative dispersion and chronological-key checks;
- transparent derivation of three declared lag/dispersion features;
- adapter to the existing naive persistence/M0–M3 forecast engine;
- common-forecast-sample assertion and dataset SHA-256 provenance;
- JSON and Markdown run reports;
- CLI instructions, input/run contract and a dedicated scoped GitHub Actions workflow.

The first CI attempts exposed two test-fixture issues: a singular synthetic design matrix and then a non-finite-value fixture that did not actually insert a NaN after the fixture values changed. The singularity was addressed by using a non-collinear deterministic fixture; the NaN test was rewritten to edit the CSV field by header name. A prior run (#5, commit `3b392eae8fedd7d04d7d6976f45849a10b99635e`) completed successfully with **4/4 tests passed**. The subsequent run (#6, commit `3a67093f4c634c4da655fc0ee35ea0cbc049b8ae`) correctly caught the ineffective NaN fixture. The corrected test is committed as `e9bd82fde7e27edc70aeb7dff4551f42f8fb34d4`; its workflow run #7 (commit `e9bd82fde7e27edc70aeb7dff4551f42f8fb34d4`) subsequently completed successfully: **4/4 tests passed**.

This is a narrow software prototype only. It does not constitute a complete Engine release, does not integrate PPM V2 yet, and does not validate Psychobusiness hypotheses on real data.
