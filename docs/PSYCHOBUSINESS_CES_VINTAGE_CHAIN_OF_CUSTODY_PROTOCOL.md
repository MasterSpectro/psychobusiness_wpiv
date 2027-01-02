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
