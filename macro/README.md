# CES macro measurement layer — Psychobusiness

## Purpose and boundary
This directory constructs country-month aggregate indicators from ECB CES monthly microdata. It does **not** estimate macroeconomic predictive value and it does not replace the individual-level WPIV analysis.

## Measurement definitions implemented (not yet confirmatory-frozen)
- **Individual uncertainty:** normalized six-category Shannon entropy, using the documented harmonisation of C1150 (waves 4–30) and C1152 (wave 31 onward).
- **Country-month uncertainty, U_ct:** CES-weighted mean of respondent-level entropy among valid probability allocations.
- **Country-month disagreement, D_ct:** CES-weighted population standard deviation of point inflation expectations C1120 among responses within the official valid range [-100, 100].
- **Controls exported for later modeling:** weighted mean C1120, unweighted valid counts, and Kish effective sample sizes.
- **Time:** wave 4 = April 2020, consistent with the existing WPIV wave-to-month mapping.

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
The CES output contains only country-wave aggregates. Respondent IDs and individual records are never written. Eurostat JSON-stat downloads are archived unchanged, including their observation status information; the manifest records retrieval time, URLs, byte counts, and SHA-256 hashes.

## Important limitations
1. This implementation is a first measurement-construction layer. It must be run in an environment with the repository's CES data files and dependencies.
2. The currently inventoried raw monthly releases cover 2022 onward. Do not claim April 2020 onward until earlier official CES releases are obtained and audited.
3. CES wave-to-month mapping and instrument harmonisation must be checked against the official metadata release before a confirmatory freeze.
4. Eurostat candidate dimensions are documented in `config/macro_series_candidates.yml` and `macro/reports/EUROSTAT_SERIES_AUDIT_2026-12-13.md`. The download script preserves raw responses; it does not yet validate each observation, decode flags, or merge series.
5. Eurostat serves the latest revised values. These downloads are not historical vintages. A forecast backtest using them must be labelled pseudo-real-time unless publication vintages are independently obtained.
6. No joined CES-Eurostat panel or M0/M1 backtest exists yet.
7. Country-month effective sample sizes and valid-response counts must be inspected before setting a common-sample threshold.

## Tests
The tests are written but have not yet been successfully executed in the current working environment. A green CI run is required before relying on them.
