# Static code and workflow audit — 11 December 2026

**Branch:** `research/psychobusiness-multivariate-validation`  
**Scope:** inspection of tracked source files and the latest M3 GitHub Actions run.  
**Important limitation:** this is a source/workflow audit only. No new statistical analysis was executed and no numerical result was generated in this session.

## 1. Execution status

The latest visible run of `WPIV French M3 descriptive statistics` is GitHub Actions run **48707898373** (11 December 2026, 03:43 UTC), on commit `d8a04757c2978b819f98c812c149dd0db45e4024`. Its job `m3-descriptives` (job ID `149723585509`) completed with **failure**. The run exposes **no artifact**. An attempt to retrieve the job log returned GitHub's `BlobNotFound` response at 11:16 UTC; therefore the exact failure cause is not established by the available evidence.

The workflow definition downloads the official ECB 2020 and 2021 monthly CSVs, installs dependencies, executes `analysis/wpiv_m3_descriptives.py`, and requires `outputs/wpiv_m3_descriptives.json` to be uploaded. The failed run cannot support a fresh descriptive result. The previously corrected JSON remains a metadata-corrected carry-forward, not a fresh recalculation.

## 2. Five requested empirical analyses — code readiness findings

### A1.1 — International cohorts excluding France

The current cross-country code imports `ELEVEN_COUNTRY`, whose country dictionary explicitly includes France (`FR`). The cohort estimator filters to the supplied country set and does not expose a documented France-excluded cohort as a separate analysis. **Status: not implemented/verified.** A new, explicitly named France-excluded cohort must be estimated with the same outcome, controls, sample rules, weighting and covariance estimator, and reported alongside the original cohort.

### A1.2 — Endpoint sensitivity for −100/+100

The existing cross-country group-statistics code uses inclusive bounds (`between(-100, 100)`) for C1120. This retains both endpoints; it does not implement a separately labelled endpoint-excluded or trimmed sensitivity. The WPIV manuscript likewise states that the descriptive summaries retain −100/+100. **Status: not implemented/verified.** The sensitivity must pre-specify whether endpoints are excluded for C1120 only or for all affected variables, report exclusions and resulting samples, and preserve the untrimmed primary estimate.

### A1.3 — Exact unweighted individual-uncertainty estimate

The cross-country estimation code already fits an unweighted pooled M3 on the strict complete-case sample and serializes the model result under `strict_M3_complete_case_effective_n_sensitivity.robustness.unweighted_pooled_M3_same_strict_sample`. The manuscript currently reports the unweighted H1 p-value (0.027), but not the exact coefficient and full uncertainty information in the cited paragraph. **Status: source code appears to produce the needed model object; exact result is not verified here.** Retrieve the matching run output and report coefficient, standard error, 95% CI, p-value, N, weighting, sample and covariance specification. Do not infer the coefficient from the p-value.

### A2.1 — Ridge-penalty sensitivity of canonical components

The current regularized CCA script defines the grid 0.01, 0.03, 0.1, 0.3, 1 and 3. It tunes the penalty on an inner validation split by the first canonical correlation, then fits the selected penalty and reports train/test canonical correlations and structure correlations. It does **not** produce a full outer-test comparison of component correlations and structure/loadings for every grid value. **Status: partial implementation; requested sensitivity not yet demonstrated.** Add a penalty-grid diagnostic inside each outer training partition; keep the outer test untouched, align component signs/order, and report correlations and structure stability without selecting the penalty on test data.

### A2.2 — Uncertainty for the total SCE score

The current NY Fed SCE script computes weighted means for numeracy, financial-literacy and seven-item exploratory scores. Its respondent bootstrap computes percentile intervals for the **weighted Spearman association with Q9_iqr**, not for the score mean itself. Its HC3 intervals concern regression coefficients. Thus these are not, by themselves, standard errors or confidence intervals for the total score. **Status: requested score uncertainty not established.** Clarify the estimand (score mean, score distribution, or score–Q9 association), then implement and label an appropriate respondent/design-aware uncertainty method for that estimand. Keep the total seven-item score exploratory; do not imply unidimensionality.

## 3. Annex and submission implications

The repository tree contains `docs/psychobusiness_cca_wave81_descriptives.md` and `docs/psychobusiness_cca_wave81_full_loadings.md`, among other analysis reports. The Article 2 manuscript explicitly cites these two descriptive/loading resources. The requested complete structural-correlation supplement and identifier crosswalk still require a dedicated inventory and explicit manuscript cross-reference check. No separate `annexes/` directory was present in the inspected tree.

The repository is private according to the repository metadata returned with the latest Actions run. Public code availability or a citable public archive remains a submission prerequisite, subject to the author's decision and licence/data-use checks.

## 4. Evidence references

- Branch head at audit time: `aba1d447bc8b5b5d13e6a5bf280a9a2ea4f5f752`.
- Failed M3 run: `48707898373`; job: `149723585509`; artifacts: none.
- Workflow: `.github/workflows/wpiv-m3-descriptives.yml`.
- M3 script: `analysis/wpiv_m3_descriptives.py`.
- Cross-country code: `scripts/audit_cross_country.py`, `scripts/run_cross_country.py`.
- Regularized CCA code: `scripts/run_psychobusiness_regularized_cca.py`.
- SCE bridge code: `scripts/run_nyfed_sce_external_bridge_validation.py`.
- Manuscripts: `manuscript/WPIV_manuscript_working_draft.md`, `manuscript/PSYCHOBUSINESS_CES_MULTIVARIATE.md`.

## 5. Decision

Neither manuscript is cleared for scientific freeze or submission. The five analyses remain open until fresh reproducible outputs exist and the numerical claims are reconciled against those outputs. This note records source-level findings only; it does not replace the pre-submission audit plan or any empirical result.
