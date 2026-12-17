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


## Separate aggregate BCS distributional study

### Data access and admissibility audit (17 December 2026)

The official Commission response-share workbook contains monthly EU and euro-area aggregates for consumer questions 2 and 9. The workbook's INFO sheet explicitly states that the detailed response-share series for these questions are not available at country level. These series therefore cannot be joined to the eleven-country CES panel as if they were country-month psychological measures.

A preliminary inspection of the official workbooks found:
- Q2 (expected household financial situation over the next 12 months) and Q9 (planned major purchases over the next 12 months): EU and EA response shares from January 1985 through November 2026, 503 monthly observations per geography and question in the current extract.
- Six response categories: PP, P, E, M, MM and N ("don't know"). Monthly response shares sum to approximately 100, with small deviations attributable to rounding; the extraction normalises within month after validating a ±1 percentage-point tolerance.
- The series are non-seasonally adjusted and aggregate-level, not respondent microdata.
- The official consumer uncertainty balance (CONS_UNC) is available for EU and EA from April 2019 through November 2026 (92 observations); 2019 observations belong to the testing phase, while the question became a mandatory programme component in May 2021.
- The EU and EA aggregates overlap geographically and are not independent replications.

The Eurostat macro download now retains eleven country geographies and adds the EU27 aggregate `EU27_2020`. Preliminary archived coverage for EU27_2020:
| Series | Coverage | Observations |
|---|---:|---:|
| Retail trade volume, NACE G47, SCA, index 2021=100 | 2000-01 to 2026-10 | 322 |
| HICP annual rate | 2000-12 to 2026-10 | 311 |
| Unemployment rate, seasonally adjusted | 2000-01 to 2026-10 | 322 |
| Consumer confidence indicator | 1995-01 to 2026-11 | 383 |

The common monthly sample for the retail target, HICP, unemployment and confidence indicator is currently 2000-12 to 2026-10 (311 observations), before joining the BCS response-share features. These are latest downloaded/revised values, not archived real-time vintages.

### Measurement and proposed test

The separate EU-aggregate study asks whether the shape of consumer response distributions contains incremental information about future retail trade volume beyond conventional macroeconomic controls and the average balance of responses.

- **Primary geography:** EU aggregate, aligned to Eurostat `EU27_2020`; EA is a sensitivity analysis only.
- **Primary survey questions:** Q2 (expected household financial situation) and Q9 (planned major purchases).
- **Candidate distributional features:** six-category Shannon entropy, entropy excluding "don't know", ordinal-score variance under an explicit equal-spacing assumption, extreme-response share and "don't know" share. No polarization index is currently defined or estimated.
- **Economic target:** monthly retail trade volume, NACE G47, seasonally and calendar adjusted.
- **Conventional controls:** target lags, HICP, unemployment and official confidence/balance measures.
- **Critical benchmark:** the official Consumer Confidence Indicator already includes the balances of Q1, Q2, Q4 and Q9. The test must therefore ask whether distributional measures add information beyond these conventional balance measures, not merely whether Q2/Q9 correlate with retail activity.
- **Secondary uncertainty benchmark:** CONS_UNC, on its shorter 2019-04 onward sample; it is a direct uncertainty balance, not a full response distribution.
- **Seasonality:** the response shares are NSA; month-of-year controls or a pre-specified seasonal treatment are required.
- **Structural breaks:** EU aggregate membership and weights have changed over time; the CCI was redesigned in January 2019; the uncertainty question entered the mandatory programme in May 2021 after a testing phase. Break diagnostics and subperiod sensitivities are required.
- **Interpretation:** aggregate distributional information only. No individual-level psychological mechanism, cross-country effect or causal relationship can be inferred from this design.

The automated extraction utility writes long-form response shares, distributional features and the official uncertainty balance with SHA-256 provenance. It does not fit predictive models.

**Admissibility stop rule (17 December 2026):** the official INFO notes identify several uncorrected or incompletely restored breaks in the detailed response shares: Germany/Finland (May 2019), Sweden (November 2020), Romania (April 2024), Spain (May 2025), Estonia (May 2026), and a potential Poland break in January 2018. COVID-related survey-mode changes and annual aggregate-weight revisions add further comparability concerns. The response-share series is therefore technically complete but not yet sufficiently homogeneous for confirmatory predictive modeling over 2000–2026. A dummy variable alone is not assumed to repair distributional changes.

See `docs/BCS_EU_Q2_Q9_BREAK_REGISTER_2026-12-17.md`. **Do not estimate M0–M2 confirmatorily until original pre-restoration data, overlapping periods, or a documented and validated correction method is obtained.** The Commission states that some original data and overlap periods are available on request from ECFIN-BCS-MAIL@ec.europa.eu. No request has been sent.

