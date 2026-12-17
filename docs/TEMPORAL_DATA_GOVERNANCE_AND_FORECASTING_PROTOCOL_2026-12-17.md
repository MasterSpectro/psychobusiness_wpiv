# Temporal data governance and forecasting protocol

**Project:** Psychobusiness (Togo)  
**Prepared:** 2026-12-17  
**Status:** normative protocol; implementation and empirical validation pending  
**Applies to:** every source, feature, target, benchmark, model, report and forecast.

## 1. Purpose and non-negotiable rule

Every observation must carry its substantive reference period and its information-availability history. The date a survey was conducted, the period it describes, the date a file was released, the date it was downloaded, and the date a statistic was revised are distinct concepts.

For a forecast origin \(o\), a feature is admissible only if the value and the relevant version of that value would have been available to the forecasting system by \(o\). A value describing a period before \(o\) but published after \(o\) is not admissible for a real-time backtest at \(o\). No future information may enter feature construction, imputation, normalization, feature selection, model fitting, threshold selection or evaluation.

This protocol is a governance requirement, not evidence that any Psychobusiness model is already predictive.

## 2. Canonical temporal metadata

Each source file, series, survey wave, record and derived feature must retain as many of these fields as apply:

| Field | Meaning |
|---|---|
| `reference_period_start`, `reference_period_end` | Period the observation substantively describes |
| `event_date` | Exact date of an event, if applicable |
| `interview_date` | Date the respondent was interviewed |
| `collection_start`, `collection_end` | Fieldwork window |
| `publication_date` | First public release date |
| `availability_date` | Earliest date this exact value/version was accessible to the forecasting user |
| `revision_date` / `vintage_date` | Date a revised value or vintage became available |
| `downloaded_at` | Timestamp of acquisition; never a substitute for publication or reference date |
| `source_release` / `source_version` | Exact release, edition or version |
| `survey_round`, `wave`, `season` | Survey round and within-edition collection wave where relevant |
| `frequency` | Daily, monthly, quarterly, annual, irregular or cross-sectional |
| `geography` / `population` | Geographic and population scope |
| `unit`, `currency`, `price_basis` | Measurement units and nominal/real basis |
| `temporal_precision` | Day, month, quarter, year, interval or unknown |
| `date_quality` | Exact, source-reported interval, inferred, or unknown |
| `source_url`, `file_sha256` | Provenance and integrity |

Unknown dates must remain null/unknown with a reason. Never invent a day or month from an annual label. Inferred dates must be marked as inferred and must not be silently treated as exact.

## 3. Forecast-time admissibility

For every prediction origin \(o\), build an as-of dataset using only records with `availability_date <= o` and the source vintage actually available at that time. Where availability cannot be reconstructed, label the analysis **non-real-time / retrospective** and do not present it as a genuine historical forecast.

A reference period ending before \(o\) does not make a record admissible if it was published after \(o\). Conversely, a current value for a period overlapping or following \(o\) is not admissible unless it was genuinely known at \(o\).

All transformations must be fitted on the training window only. This includes imputation, scaling, winsorization, encoding, dimensionality reduction, feature selection, target encoding, hyperparameter tuning and decision thresholds. Any rolling feature must be computed strictly backward from the origin.

## 4. Evaluation design

1. Define the target, target reference period and forecast horizon before modeling.
2. Use chronological splits, never random row splits as the primary forecasting evaluation.
3. Use expanding-window or rolling-origin evaluation. For each fold, fit only on observations available before that fold's origin.
4. Preserve a final untouched temporal holdout. Do not use it for model selection or threshold tuning.
5. Apply an embargo/gap where target windows, overlapping survey periods, delayed publication or serial dependence could leak information across splits.
6. Compare against simple, relevant baselines (last observation, seasonal-naive, historical mean, linear/trend and domain-specific benchmark as appropriate).
7. Report performance by horizon, origin, geography and relevant subgroup, with uncertainty intervals and sample counts.
8. Report MAE/RMSE for continuous outcomes, calibration and proper scoring rules for probabilistic forecasts, and suitable classification metrics for categorical outcomes. Avoid accuracy alone for imbalanced outcomes.
9. Preserve all fold boundaries, cutoff dates, data vintages, random seeds, model parameters and evaluation outputs.
10. A model is not externally validated merely because it performs well on random cross-validation, synthetic data, an in-sample fit or one historical split.

If only one or two cross-sectional survey rounds exist, do not manufacture a dense time series by interpolation. Such data may support repeated-cross-section comparisons or carefully delimited panel analysis, but not automatically annual/monthly forecasting.

## 5. Source-specific temporal cautions

### EHCVM Togo 2018/19 and 2021/22

- Record edition, seasonal wave, fieldwork interval, household/person reference periods, interview date if available, release/version and public availability date separately.
- For EHCVM2, the documented fieldwork windows are Wave 1: October 2021–January 2022; Wave 2: April–July 2022. Preserve the actual wave and interview dates at record level where available.
- The two seasonal waves are split samples for seasonal coverage; do not treat them as repeated observations of the same household solely because they are called waves.
- A 2018/19-to-2021/22 household panel claim requires verified retrospective identifiers, one-to-one or otherwise justified key matching, attrition analysis, harmonized concepts and appropriate panel weights. The panel subset is not automatically representative of the full cross-section.
- Annual welfare aggregates must retain their underlying reference period and construction method. A report publication date is not the welfare reference date.
- Do not assign exact fieldwork or availability dates not supported by official documentation.

### Afrobarometer

- Keep survey round, country, fieldwork start/end, interview date, questionnaire version, release/version and public release/availability date.
- Cross-sectional rounds are repeated cross-sections unless respondent-level recontact is explicitly documented; do not call them a panel by default.
- For a historical forecast, the questionnaire response may be used only after the interview and after the data release was available. A retrospective model using a later released file must be labeled accordingly.
- Confirm exact Togo fieldwork and release dates from the official round documentation before temporal backtesting.

### Global Findex

- Keep each edition distinct (2011, 2014, 2017, 2021, 2024 survey rounds) and preserve Togo-specific fieldwork dates, release dates and version metadata.
- These rounds are repeated cross-sections, not a panel of the same individuals.
- Do not interpolate between rounds and present interpolated values as observed annual respondent data.
- The 2024 Togo microdata release must retain its exact source version and availability date. Verify Togo-specific fieldwork dates from its documentation.

### BCEAO EDEN and other macro/administrative series

- Store observation period, frequency, publication/update date, extraction timestamp, revision vintage, unit, geography and seasonal-adjustment status for every series.
- Prefer vintage or archived releases for real-time backtests. If historical vintages are unavailable, explicitly state that revisions may cause look-ahead bias and classify the exercise as revised-data retrospective analysis.
- Do not mix nominal and constant-price series, frequencies, definitions or geographic scopes without documented transformations.
- Do not use linear interpolation across future observations. Any permitted interpolation must be causal (past-only), documented and sensitivity-tested.

### INSEED reports and aggregate benchmarks

- Preserve the indicator's reference edition/period, definition, methodology and report publication date separately.
- Published aggregate values are benchmarks, not household-level observations and not independent microdata validation.
- A benchmark released after a historical forecast origin cannot be used as an input at that origin.

## 6. Temporal joins and aggregation

- Join sources by compatible reference periods and geographic/population definitions, not by download date or nearest calendar year alone.
- For monthly/quarterly series joined to annual surveys, define and justify the aggregation window (e.g. calendar-year mean, survey fieldwork-window mean, end-of-period value). Store the rule and source observations.
- Do not attach a full-year value to a survey interview conducted before the year ended.
- Avoid forward-filling values before their publication/availability date. Carry-forward after publication may be used only when substantively defensible and with an explicit staleness/age feature.
- For overlapping periods, record overlap and avoid pretending the observation has point-in-time precision.
- Keep raw dates and derived normalized dates side by side.

## 7. Required automated tests

The temporal validation layer must fail closed when any of the following is detected:

- Missing or malformed required reference-period metadata.
- `availability_date` later than the forecast origin for any input feature.
- Feature or transformation fit using validation/test observations.
- Random split used as the sole evidence for a forecasting claim.
- Target window overlaps feature window in a way that leaks target information.
- Future-dependent imputation, interpolation, scaling or rolling statistics.
- Untracked revisions or mixed vintages in a claimed real-time backtest.
- A survey wave or edition is misrepresented as a respondent panel.
- A record has a later reference period than the prediction origin.
- A derived feature lacks lineage to its source observations and transformation rule.

Tests must include positive controls (a valid past-only feature passes) and negative controls (deliberately future-dated features fail). The audit report must identify offending rows/features, not only return a generic failure.

## 8. Required outputs for each forecast experiment

Every experiment must emit:
- data-source and file manifest with hashes and source versions;
- temporal coverage table by source and variable;
- missing/unknown date report;
- vintage/availability audit;
- forecast origins, horizons and chronological split boundaries;
- temporal leakage test report;
- transformation and feature lineage;
- baseline and model metrics by horizon/fold;
- uncertainty/calibration diagnostics as appropriate;
- limitations and explicit classification: exploratory, retrospective, pseudo-real-time, or real-time backtest.

## 9. Current known temporal coverage and unresolved fields

| Source | Known reference/fieldwork information | Still to verify before temporal forecasting |
|---|---|---|
| EHCVM 2018/19 | Edition 2018/19; exact file-level and interview dates to be checked | Exact fieldwork intervals by wave, variable reference periods, release availability/vintages, panel-compatible IDs and weights |
| EHCVM 2021/22 | Wave 1 Oct 2021–Jan 2022; Wave 2 Apr–Jul 2022 | Actual interview dates, variable-specific reference periods, exact release availability, file-level wave structure |
| Afrobarometer Togo R10 | Round identified; do not infer exact dates from round label | Official Togo fieldwork and release dates, respondent-level date availability |
| Global Findex Togo 2024 | 2024 survey edition identified | Exact Togo fieldwork and release/availability dates, vintage |
| BCEAO EDEN | Mixed frequencies and historical series available through portal | Per-series observation calendars, release/update timestamps and archived vintages |
| INSEED MPI report | EHCVM editions 2018/19 and 2021/22 | Exact report publication date and indicator-specific reference construction |

## 10. Release gate

No Psychobusiness forecasting claim may pass the scientific release gate until:
- temporal metadata coverage is measured and reported;
- all feature availability dates are checked against every forecast origin;
- chronological backtesting and leakage tests pass;
- baseline comparisons and uncertainty are reported;
- limitations due to unavailable historical vintages are disclosed;
- an independent reproduction can regenerate the results from the same manifests and cutoffs.

**Current status:** this protocol has been specified. Its software enforcement, source-level date population and empirical forecast validation remain pending. No scientific validation is implied by this document.


## 11. Operational forecast horizons and prospective use

The following horizon bands are Psychobusiness operational conventions, not universal scientific standards. They must be selected in relation to the target's observation frequency, data coverage, release delay, forecast origin and empirically demonstrated predictability.

| Horizon | Operational interval | Typical use |
|---|---|---|
| Very short term | Up to 3 months | High-frequency signals and near-term indicators |
| Short term | More than 3 to 12 months | Immediate economic and behavioural developments |
| Medium term | More than 1 to 3 years | Intermediate economic and behavioural trends |
| Long term | More than 3 to 10 years | Structural change and socioeconomic trajectories |
| Very long term | More than 10 years | Demographic, social, institutional and economic transformations |

The boundaries are conventions and may be adapted for a specific target, but any change must be versioned and justified. The strategic foresight process is cross-cutting: it may explore 5-, 10-, 20-, 30-year or longer futures. It is not simply another forecast horizon.

Keep four output types distinct:
- **Forecast:** an estimate of a future outcome conditional on information available at a specified origin, with performance assessable against later observations.
- **Conditional projection:** a trajectory calculated under explicit assumptions.
- **Prospective scenario:** a coherent possible future among several alternatives; it is not assigned empirical certainty by its construction.
- **Simulation:** a computational consequence of specified inputs, parameters and transition rules.

As the horizon expands, structural uncertainty, regime changes and assumption sensitivity generally become more important. Long- and very-long-term outputs should therefore emphasize conditional scenarios, ranges and sensitivity analysis rather than unsupported point precision.

The observation frequency constrains forecast frequency. A small number of cross-sectional survey rounds cannot be converted into a credible monthly behavioural series by interpolation. Horizon selection must not manufacture temporal information that the source data do not contain.

Every forecast experiment must record its target, origin, horizon, data frequency, source vintages, baseline, uncertainty method and evaluation design. Results must be reported separately by horizon; a model's short-term performance must not be extrapolated as evidence of long-term performance.

**Status:** these horizon bands are a methodological specification. Their empirical usefulness and model-specific forecastability remain to be assessed for each Togo target and source.
