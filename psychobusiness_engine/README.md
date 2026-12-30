# Psychobusiness Engine V0.1 — first vertical slice

This is a minimal command-line orchestration layer over the existing research forecast prototype. It is not yet a desktop/mobile application or a general-purpose data platform.

## Input CSV

One row per strictly increasing time point. Required columns:

- `time`: unique integer time index;
- `x`: baseline predictor;
- `psych_mean`, `psych_sd`, `psych_skew`: declared psychological/distributional summary variables;
- `target_current`, `target_next`: current and next-period target values.

The loader rejects missing columns, invalid/non-finite values, negative `psych_sd`, duplicate or unsorted time and insufficient rows. It does not reorder, impute, harmonize or infer sampling metadata.

## Run

From the repository root, with Python 3.11+:

```bash
python -m psychobusiness_engine.cli path/to/panel.csv --output engine_output --min-train 80 --step 1
```

Outputs: `run_report.json` and `run_report.md`. The current adapter calls the existing expanding-window persistence/M0–M3 forecast engine. Model comparisons share the same forecast sample.

## Evidence and limitations

The default evidence label is `synthetic_software_test`. The user may explicitly set `exploratory` or `empirical`, but that label is metadata supplied by the operator and is not a certification. No survey design inference, causal identification, prediction intervals, calibration, geographic validation or data-source licensing check is implemented in this first slice. Never use protected WPIV/CES microdata in the synthetic CI fixture.
