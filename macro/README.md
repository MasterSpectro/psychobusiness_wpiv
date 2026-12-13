# CES macro measurement layer — Psychobusiness

## Purpose and boundary
This directory constructs country-month aggregate indicators from ECB CES monthly microdata. It does **not** estimate macroeconomic predictive value and it does not replace the individual-level WPIV analysis.

## Source inventory verified in the repository
The branch contains monthly CES CSV releases for 2022, 2023, 2024, 2025 and 2026, plus a 2026 quarterly file, a background file and CES metadata archive. The monthly files are large (roughly 62–100 MB each). This inventory check confirms presence in GitHub only; it is not evidence that the rows have been audited or aggregated. The currently inventoried monthly files do not cover 2020–2021.

## Measurement definitions implemented (not yet confirmatory-frozen)
- **Individual uncertainty:** normalized six-category Shannon entropy, using the documented harmonisation of C1150 (waves 4–30) and C1152 (wave 31 onward).
- **Country-month uncertainty, U_ct:** CES-weighted mean of respondent-level entropy among valid probability allocations.
- **Country-month disagreement, D_ct:** CES-weighted population standard deviation of point inflation expectations C1120 among responses within the official valid range [-100, 100].
- **Controls exported for later modeling:** weighted mean C1120, unweighted valid counts, and Kish effective sample sizes.
- **Time:** wave 4 = April 2020, consistent with the ECB CES wave mapping.

## Reproducibility and privacy
Run from repository root:
```bash
# First inspect source-file coverage and produce aggregate-only quality tables.
python macro/audit_ces_inputs.py --raw-dir data/raw

# Then construct the country-month indicator panel.
python macro/build_ces_macro_panel.py --raw-dir data/raw

# Download current Eurostat extracts and their SDMX dataflow structures.
python macro/download_eurostat.py --since 2020-04

# Run the macro measurement unit tests.
pytest -q tests/test_macro_*.py
```
The CES readers select and normalize variable names case-insensitively because source CSV headers may be capitalized. The audit exports only file hashes and country-wave aggregates. Respondent IDs and individual records are never written. Eurostat JSON-stat downloads are archived unchanged, including their observation status information; the manifest records retrieval time, URLs, byte counts, dimensions, and SHA-256 hashes. Requested dimension codes are checked against returned JSON-stat category indexes.

## Important limitations
1. This is a first measurement-construction layer, not a confirmatory analysis.
2. The available monthly CES releases begin in 2022. Do not claim coverage from April 2020 until earlier official releases are obtained and audited.
3. The six-bin harmonisation groups the extreme probability tails; it is an analyst transformation and must be compared with native-category alternatives.
4. Eurostat downloads use latest revised values, not historical publication vintages. Forecast backtests using them must be labelled pseudo-real-time unless vintage data are independently obtained.
5. Eurostat raw extraction and the CES audit have not yet completed successfully in this environment. No CES aggregate panel, joined CES–Eurostat panel, or M0/M1 backtest is currently available.
6. Country-month effective sample sizes, missingness, country coverage, observation flags, and publication lags must be inspected before defining the common estimation sample.
7. The GitHub Actions macro test job was retried, but its job terminated before any test step was reported. A successful CI run or equivalent reproducible local run remains required.

## Confirmatory gate
Do not freeze the macro protocol until (i) all four Eurostat datasets and SDMX structures have been downloaded and validated, (ii) CES input audits and aggregates have been generated, (iii) the joined panel has passed coverage/flag/duplicate checks, (iv) power simulations and model benchmarks have been completed, and (v) the temporal evaluation design is frozen.
