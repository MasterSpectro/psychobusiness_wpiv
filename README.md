# PSYCHOBUSINESS — WP IV

This repository implements the empirical protocol in `WP_IV_Protocole_Empirique_CES_v0_2.docx`.

## Research design

- Main population: CES respondents in France.
- Monthly microdata; C1150 through wave 30 and C1152 from wave 31.
- Harmonize both instruments to six common inflation scenarios before calculating entropy.
- Individual subjective uncertainty: normalized six-bin Shannon entropy, U_it.
- Group disagreement: WGT-weighted standard deviation of C1120 within income quintile x wave, D_g_t.
- Group mean and disagreement are calculated leave-one-out for each respondent.
- Primary outcome: C6120 at t+1 (household spending expectation, not realized consumption).
- Secondary outcome: C6020 at t+12 if panel continuity permits.
- Models M0–M3 with respondent and wave fixed effects; respondent-clustered standard errors. H1 uses the individual complete-case sample; H2/M3 uses the subset with eligible quintile-wave cells (effective N ≥ 100).
- Temporal holdout: last 12 waves; no random train/test split.
- Robustness: weighted/unweighted estimates, two-way clustering sensitivity, and separate leave-one-out weighted IQR/MAD M3 alternatives.
- Quarterly labour-market extension: Q2302 (job-finding probability among respondents classified unemployed) and Q2352 (job-loss probability among respondents classified employed), each referring to the next three months. These outcomes are estimated separately and never interpreted as realised transitions.

## Important data coverage limitation

The workflow retrieves the official ECB monthly 2020–2021 and quarterly 2020–2025 files at run time; the quarterly 2026 file is versioned in the repository. Quarterly job-probability models require exact respondent-and-wave matching to monthly U_it/D_g_t measures. The analysis records match rates and will remain blocked or report insufficient data if the quarterly panel is not adequate. Do not interpret Q2302/Q2352 as observed job transitions or as official unemployment measures.

## Run

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/run_wpiv.py --config config/study.yml --model-config config/model_spec.yml
```

GitHub Actions executes the tests and pipeline on relevant pushes and manual dispatch. Outputs are written to `outputs/<UTC-run-id>/` and contain aggregate results only. No respondent-level panel data or identifiers are exported.

## Outputs

- `data_audit.json`: file hashes, coverage, missing columns, probability validity and exclusions.
- `wave_descriptives.csv`: wave-level sample and descriptive summaries, with calendar month mapping.
- `panel_models.json`: M0–M3 coefficients, uncertainty and H1/H2 tests.
- `two_way_cluster_sensitivity.json`: respondent and wave clustered standard errors.
- `unweighted_sensitivity.json`: unweighted model sensitivity.
- `temporal_holdout.json`: final 12-wave temporal evaluation.
- `secondary_analyses.json`: C6020 t+12 panel estimates, post-wave-32 monthly EMP_STATUS sensitivity, and exploratory B4050/B4100 correlations.
- `quarterly_employment_analysis.json`: separate Q2302/Q2352 models, exact-key match audit, eligible-to-complete-case attrition, quarterly wave coverage, repeated-respondent/singleton counts, within-person variation diagnostics, and aggregate-only estimates.
- `cross_country_comparability.json`: aggregate-only coverage and measurement audit for the six-country 2020 cohort and eleven-country wave-28+ cohort. It reports D_gt measurement support separately from joint-core support, country-wave coverage, native probability-grid validity and duplicate country × respondent × wave checks.
- `cross_country_estimation.json`: country-specific and pooled M0–M3 estimates after the comparability gate, including next-consecutive-wave C6120 outcomes, respondent and country-wave fixed effects, respondent-clustered standard errors, country-coefficient heterogeneity diagnostics, and the strict M3 complete-case effective-N sensitivity. The strict sensitivity recomputes WGT effective N in each exact M3 country × wave × income-quintile cell and retains cells with effective N ≥ 100. Runs 70 and 73 passed; aggregate-only reports are published as GitHub Actions artifacts. International estimates remain exploratory and separate from the French confirmatory benchmark.
- Run 74 passed end-to-end, including scientific unit tests, CES audits, comparability gate, cross-country estimation and aggregate-only artifact upload. It adds a pooled weighted strict-sample interaction test of equality of early/late U_it slopes, with respondent and country × wave fixed effects and respondent-clustered standard errors. The late-minus-early slope difference is +0.5504 (SE = 0.1402, p = 0.000087) in the six-country cohort (split at wave 46), but −0.0397 (SE = 0.1463, p = 0.786) in the eleven-country cohort (split at wave 55). Thus, evidence of temporal slope heterogeneity is cohort-dependent, not a general cross-country result. The unweighted strict-sample M3 estimates remain negative and significant for U_it (six countries: β = −0.3529, p < 0.001; eleven countries: β = −0.2093, p = 0.019), while D_gt remains insignificant (p = 0.290 and 0.201). These are exploratory sensitivity analyses, not causal tests; see manuscript §7.4.
- `run_manifest.json`: software/config hashes and stage statuses.

## Scientific safeguards

The code does not infer undocumented variable mappings, silently reallocate incomplete probability vectors, winsorize the primary sample, pool the old and new probability instruments without harmonisation, or interpret predictive associations as causal effects. The official CES terms prohibit re-identification and external individual linkage; only aggregate research outputs are retained.
