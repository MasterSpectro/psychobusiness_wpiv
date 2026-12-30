# Engine V0.1 input and run contract

## Dataset input

The first adapter accepts UTF-8 CSV with one record per strictly ordered time point.

| Field | Type | Meaning |
|---|---|---|
| `time` | integer | Strictly increasing time index; not inferred from row number |
| `x` | finite number | Baseline predictor |
| `psych_mean` | finite number | Declared psychological summary mean |
| `psych_sd` | finite non-negative number | Declared dispersion summary |
| `psych_skew` | finite number | Declared distributional asymmetry summary |
| `target_current` | finite number | Target known at the forecast origin |
| `target_next` | finite number | Target at the next period |

The adapter rejects missing columns, invalid values, non-finite values, negative dispersion, duplicate/non-increasing time keys and panels shorter than 90 rows. It does not reorder rows, impute missing values, infer a time index, or invent survey design metadata.

## Derived features

- `psych_mean_lag`: previous observed `psych_mean`; first row initialized to 0.0.
- `psych_sd_change`: current minus previous `psych_sd`; first row compared with 1.0.
- `psych_sd_sq`: `(psych_sd - 0.9)^2`.

These are transparent computational features, not validated psychological scales or universal indicators.

## Model adapter

The current adapter calls `research_architecture/predictive_mathematics/forecast_engine.py`. It compares naive persistence and M0–M3 using the same expanding-window one-step forecast origins. The Engine layer records the sample identity and outputs MAE/RMSE; it does not claim PPM superiority.

## Provenance output

Each run writes:
- `run_report.json`: machine-readable dataset fingerprint, evaluation settings, metrics, evidence label and limitations;
- `run_report.md`: human-readable summary.

The dataset SHA-256 is computed from the exact source bytes. The default evidence label is `synthetic_software_test`. A manually selected `exploratory` or `empirical` label is not independently verified by the software.

## Current exclusions

No complex-survey inference, causal identification, geographic validation, prediction intervals, calibration, licensing verification, automated harmonization or GUI is included in this V0.1 slice.
