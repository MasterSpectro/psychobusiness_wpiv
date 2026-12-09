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
- Robustness: weighted/unweighted estimates and two-way clustering sensitivity. Weighted IQR/MAD are currently descriptive diagnostics, not substitutes for the confirmatory leave-one-out SD model.

## Important data coverage limitation

The repository currently contains monthly microdata files for 2022–2026, plus 2026 quarterly and background files. The protocol specifies coverage from April 2020. The 2020–2021 monthly files are not currently present in this repository. The pipeline will report the actual available waves; do not describe the study as covering April 2020–September 2026 until the missing years have been obtained from the official ECB CES source and audited.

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
- `secondary_analyses.json`: C6020 t+12 panel estimates, post-wave-32 EMP_STATUS sensitivity, and exploratory B4050/B4100 correlations.
- `run_manifest.json`: software/config hashes and stage statuses.

## Scientific safeguards

The code does not infer undocumented variable mappings, silently reallocate incomplete probability vectors, winsorize the primary sample, pool the old and new probability instruments without harmonisation, or interpret predictive associations as causal effects. The official CES terms prohibit re-identification and external individual linkage; only aggregate research outputs are retained.
