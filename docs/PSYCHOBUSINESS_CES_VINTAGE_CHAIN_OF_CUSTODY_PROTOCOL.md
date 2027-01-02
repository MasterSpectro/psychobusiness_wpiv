# CES vintage chain-of-custody protocol

**Status:** protocol prepared; no historical ECB microdata vintage has been authenticated.
**Scope:** metadata and validation procedure only. Do not place CES microdata in this repository.

## 1. Evidence required before a vintage is accepted

For every file used to certify a forecast origin, preserve the following in the controlled research environment:

1. Original file name, exact download URL or archive identifier, retrieval timestamp (UTC), and retrieval method.
2. The ECB publication notice or contemporaneous archive record that establishes the first-publication date.
3. The file's SHA-256 checksum, byte size, and media type, calculated immediately after retrieval.
4. The file family and reference period (monthly, quarterly, background, or other module), plus the version/revision label if supplied.
5. The wave identifier and the exact official variable names for wave, country, C1152, respondent/panel identifier, and survey weight.
6. A record of any later ECB corrections or replacements, kept separate from the first-publication snapshot.
7. A reviewer sign-off confirming that the evidence refers to the same file bytes being inspected.

A current ECB download is not a historical vintage merely because its filename refers to an earlier year. A press release that announces publication is evidence of a release event, but does not by itself authenticate the file bytes or prove that a particular wave and variable were present.

## 2. Structural validation

Run the validator against a copy of the file in the authorised local research environment:

```bash
python scripts/ces_vintage_file_validator.py \
  --file /secure/path/to/ces_monthly_vintage.csv \
  --wave 34 \
  --wave-column A0030 \
  --country-column country \
  --country-value France \
  --c1152-column C1152_1-10 \
  --respondent-id-column respondent_id \
  --weight-column weight \
  --output /secure/path/to/wave34_validation.json
```

The example column names for country, respondent identifier, and weight are placeholders. Replace them only after checking the matching vintage's official metadata/background file. Do not silently substitute similarly named variables.

The validator:
- calculates SHA-256 from the exact file bytes;
- checks the supplied checksum, if one is provided;
- detects common CSV delimiters;
- checks required columns and whether the requested wave and France records exist;
- counts non-empty C1152, respondent-ID, and weight fields among France records for the requested wave;
- emits a JSON report and returns a non-zero exit code on failed structural checks.

A passing report is a structural result only. It does **not** establish first-publication status, sampling representativeness, correct survey design, or predictive validity.

## 3. Origin certification gate

An origin may move from provisional to certified only after all of the following are true:

- first-publication date is supported by contemporaneous evidence;
- exact first-release file bytes are authenticated and their checksum is recorded;
- the relevant wave is present in that first-release vintage;
- the required predictor C1152 is present and non-empty for eligible French observations;
- respondent/panel identifiers and the correct weights are confirmed against the official metadata;
- later corrections and panel-ID changes are documented without overwriting the first-release snapshot;
- an independent reviewer signs off the evidence package.

Until every condition is met, keep `estimation_allowed=false`. Never infer a missing release date from the usual quarterly publication cadence.

## 4. Data protection and repository policy

- Do not commit CES microdata, row-level extracts, respondent identifiers, or derived files that could disclose records.
- Keep original files and detailed validation outputs in an access-controlled research environment consistent with ECB terms.
- Commit only code, schemas, metadata-only audit records, and non-disclosive aggregate test results.
- The ECB's commercial-use restriction remains a separate legal gate; technical validation does not grant commercial rights.

## 5. Current project status

As of 2 January 2027:
- two ECB quarterly release events are documented;
- six monthly waves remain candidate origins based on those release notices;
- zero first-release file vintages have been authenticated;
- zero forecast origins are certified;
- estimation remains blocked.

No request has been sent to the ECB. This protocol does not authorise external contact.

## 6. Aggregate sample-quality diagnostics (after vintage authentication)

Once a historical file is authenticated and its exact column names have been checked against the matching official background metadata, the aggregate-only diagnostic may be run locally:

```bash
python scripts/ces_sample_quality_audit.py \
  --file /secure/path/to/ces_monthly_vintage.csv \
  --wave-column A0030 \
  --country-column [official_country_column] \
  --country France \
  --respondent-id-column [official_panel_identifier] \
  --weight-column [official_weight_column] \
  --measure-columns C1152_1 C1152_2 \
  --output /secure/path/to/ces_quality_report.json
```

The example measure columns are illustrative only. Supply the exact C1152 item names and official variable definitions confirmed for that vintage; do not assume that one field represents the full probabilistic response.

The report contains aggregate, per-wave diagnostics:
- row counts, identifier completeness, unique respondent count, and duplicate identifier excess;
- missingness for each declared measure, plus numeric parse counts and descriptive means only where values are numeric;
- weight completeness, zero/negative counts, positive-weight count, and Kish effective sample size;
- respondent retention, non-observation and new/returning identifier counts between numerically adjacent waves only.

Identifiers are held in memory solely to calculate aggregate uniqueness and transitions; they are never written to the report. The report does not include row-level values or identifier lists.

Interpretation safeguards:
- Missingness must be interpreted using official skip patterns and questionnaire routing; blank is not automatically non-response.
- The Kish effective sample size is only a weight-dispersion diagnostic. It does not account for clustering, stratification, calibration, or replicate-weight variance.
- A panel identifier's disappearance may reflect attrition, rotation, nonresponse, or a file design change; it is not automatically attrition.
- Do not calculate retention across a missing wave number.
- Compare distributions and weighted/unweighted summaries only after checking coding, units, top-coding, imputation, and revisions in the relevant vintage.
- These diagnostics do not authorise estimation and do not certify representativeness or forecast-origin eligibility.


## 7. Temporal comparability and questionnaire-change register

The metadata-only register is `config/ces_temporal_comparability_register.json`. It is a structured review queue, not a completed documentary audit. All eight initial dimensions are marked `needs_review`; no undocumented item is silently treated as stable or comparable.

The register separates:
- instrument wording, order, reference period, units, response options and instructions;
- variable construction, labels, special codes, imputation and questionnaire routing;
- population/country coverage and panel refresh;
- respondent/panel identifier definitions and continuity;
- cross-sectional and longitudinal weights and any available design variables;
- collection, reference-period, first-release, retrieval and revision dates;
- within-France temporal comparability from between-country comparability.

Each record must include an evidence status, exact source and locator, a short evidence excerpt, an impact hypothesis, severity, decision and an explicit questionnaire version. Use only exact variable names verified in the matching vintage's official metadata. The scaffold intentionally does not populate undocumented variable names or questionnaire versions.

### C1150 to C1152

The project has a reported measurement transition from C1150 to C1152 beginning at wave 31. This is recorded as a provisional measurement break requiring source-level verification and a bridge/overlap analysis. The register validator rejects a `comparable` decision for this pair unless a documented `bridge_evidence_id` is supplied. No equivalence is asserted here.

### Date semantics

A collection date is not a first-publication date. Record the event type explicitly. A first-release origin requires contemporaneous release evidence and the authenticated original file bytes described in sections 1–3. A current or revised file cannot be backdated to the collection period.

### Validation

Run:

```bash
python -m unittest discover -s tests -p "test_ces_temporal_comparability_validator.py" -v
python scripts/ces_temporal_comparability_validator.py --file config/ces_temporal_comparability_register.json
```

A valid register means its documentation and decision rules are internally consistent. It does not mean the underlying CES questionnaire history has been fully reviewed or that any wave is approved for estimation.


## 8. Construct-to-indicator stability and validity audit

The metadata-only scaffold is `config/ces_construct_indicator_stability_register.json`. It intentionally starts with an empty `constructs` array: no construct is assumed to exist in the CES instrument until the questionnaire and matching vintage metadata have been reviewed. The eight audit dimensions are review prompts, not completed findings.

For each candidate construct, the register requires:
- an explicit definition, scope and theoretical role;
- a documented operationalization linking the construct to one or more observed indicators;
- exact variable names verified against the authenticated vintage's official metadata, with source, locator and vintage identifier;
- response scale, units, reference period, routing, missingness and imputation details;
- temporal stability and, where meaningful, cross-wave measurement-invariance evidence;
- a scoring rule before any composite index is accepted;
- criterion/predictive-validity evidence before forecast eligibility is considered.

### Three separate gates

1. **Documentary stability:** the question, variable definition, scale, coding and routing are documented for each relevant vintage.
2. **Measurement stability:** evidence supports that the indicator continues to represent the same construct over time. Use an appropriate method for the measurement level and design; longitudinal CFA/invariance is one possible method, not a universal requirement.
3. **Predictive validity:** the construct adds out-of-sample predictive value beyond defensible benchmarks, with uncertainty and calibration assessed.

Passing one gate does not imply passing the others. A variable may be documented but not measurement-invariant; it may be stable but not predictive. A construct may be useful descriptively while remaining ineligible for forecasting.

### Forecast eligibility

The validator rejects `forecast_eligible=true` unless the vintage is authenticated, the construct is documented and fully operationalized, temporal stability is supported, invariance is established or explicitly not applicable, predictive validity is supported, and every indicator is verified against the authenticated vintage metadata. Composite scores additionally require a declared scoring rule.

The validator's synthetic passing example exists only to test the software contract. It is not evidence about the CES.

### Validation

```bash
python -m unittest discover -s tests -p "test_ces_construct_indicator_stability_validator.py" -v
python scripts/ces_construct_indicator_stability_validator.py --file config/ces_construct_indicator_stability_register.json
```

A successful run validates the register structure and decision safeguards only. It does not complete the empirical measurement audit or authorize CES estimation.


## 9. Comparative predictive validation

The full pre-analysis plan and machine-validated contract are maintained in `docs/PSYCHOBUSINESS_PREDICTIVE_COMPARISON_PROTOCOL_V1.md` and `config/predictive_benchmark_protocol.json`. The benchmark set includes PPM V2, last-value, seasonal-naive, drift, ARIMA, ETS and econometric ARIMAX. Evaluation is rolling-origin and strictly chronological, with a contiguous final holdout, real-time feature cutoffs, common forecast origins, point and interval metrics, and paired uncertainty. HICP t+12 and CES next-wave behavioral outcomes remain separate tracks. All authorization gates are false; this protocol is not an execution command.
