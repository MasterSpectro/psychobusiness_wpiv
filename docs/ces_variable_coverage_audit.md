# CES variable coverage audit — corrected run

**Audit date:** 2026-12-10  
**Branch:** `research/psychobusiness-multivariate-validation`  
**Workflow run:** [48555704846](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48555704846) — successful  
**Artifact:** `psychobusiness-ces-variable-coverage` (aggregate-only JSON)

## 1. Scope and inventory

The corrected audit scans only `ecb.CES_data_*.csv` files. The unrelated HICP file is excluded. It exports aggregate counts and rates only; no respondent-level records or identifiers are exported.

| CES module | Files | Rows in released files | Distinct columns |
|---|---:|---:|---:|
| Background | 1 | 169,785 | 26 |
| Monthly | 5 (2022–2026) | 1,139,697 | 147 |
| Quarterly | 1 (2026) | 57,908 | 72 |
| **Total distinct module variables** | **7** | **1,367,390 file-rows** | **245** |

The row total is a count of records in released files, **not a count of unique respondents**. Releases may overlap and must not be added as unique people.

Monthly files cover waves 25–81 (57 waves): 2022 = 25–36; 2023 = 37–48; 2024 = 49–60; 2025 = 61–72; 2026 = 73–81. The 2026 quarterly file covers waves 73, 76 and 79. The background file has no `A0030` wave field; it is deliberately not assigned a synthetic wave.

## 2. Important interpretation of coverage

A column can exist in a file while having no observations in a particular wave. In the monthly files, all 147 columns are structurally present in each wave, but only 57–90 variables have at least one nonblank observation in a given wave. In the quarterly module, 72 columns are present, while 40 have observations in each of the three released waves.

Therefore:
- column presence is not equivalent to respondent-level availability;
- blankness can reflect questionnaire routing, sample splits, module applicability, or release design; the codebook and questionnaire must identify which;
- a pooled completion rate can hide a hard break between questionnaire versions;
- the audit's special-code list (`-888`, `-999`, `-777`, `-666`, `-555`) is counted separately from valid answers, but the substantive meaning of each code still requires documentation.

## 3. Early findings relevant to multivariate discovery

### Monthly

- `c1150_1` is observed in waves 25–30 and empty in waves 31–81 (pooled valid rate 9.19%).
- `c1152_1` shows the reverse pattern: empty in waves 25–30 and observed in waves 31–81 (pooled valid rate 90.81%). These must **not** be treated as a single stable indicator until questionnaire/codebook equivalence is verified.
- `c3010`, `c3110`, `c3210`, `c3220`, `c6020`, and `c6120` have 100% nonblank and valid cells in the released monthly rows. This is a data-quality observation, not proof that they are suitable psychological indicators; response variation, coding, routing, and meaning still need review.
- `emp_status` has a pooled valid rate of 60.55%. Its wave-level availability is discontinuous (some waves are entirely blank), so it cannot be treated as a uniformly measured control without investigating the questionnaire design.
- Eleven monthly columns have zero nonblank observations in the pooled files: `c7110`, `c7120`, `c8010_1`–`c8010_4`, and `p1410_1`–`p1410_5`. They are excluded from any candidate matrix unless a later release or documentation resolves this.

### Background

- `b4020`, `b4050`, `b4100`, `b4150`, `b5010`–`b5050` are highly complete (valid rates approximately 98.64%–100%).
- `emp_status_b` is 89.97% valid.
- Several background fields are sparse: `b2031_prec` 10.95%, `b2032_prec` 72.61%, `b2050` 6.51%, `b2051` 4.70%, `b2052` 6.52%, `b2053_prec` 53.67%, `b2054_prec` 8.38%. Sparse does not automatically mean unusable; applicability and skip patterns must be checked.

### Quarterly

- The three quarterly waves each contain observations in 40 of the 72 columns.
- Thirty-two quarterly columns are completely blank in the released quarterly file; several other fields are sparse. These fields should not enter an exploratory factor analysis simply because their column headers exist.

## 4. Decision for the Psychobusiness empirical strategy

The multivariate approach remains valid as a **discovery strategy**, but the audit does not yet justify running ACP/ACM or clustering on all 245 variables. A defensible candidate matrix must be built after the following checks:

1. Retrieve the official CES questionnaire, variable dictionary, response modalities, universe/routing and special-code definitions for each module and release.
2. Classify each variable as continuous/ordinal/nominal/binary/multiple-response/weight/identifier/technical field; do not factor-analyse identifiers, weights, wave labels or administrative fields as psychological indicators.
3. Map version changes and wave-specific blanks. In particular, resolve the `c1150_*` to `c1152_*` transition and discontinuous employment-status availability.
4. Calculate valid-response counts and category frequencies within each wave and country, not just pooled completion rates. Check rare modalities, constant variables, top/bottom coding and skip patterns.
5. Test temporal and cross-country comparability before pooling. Where comparability is not established, analyse stable wave blocks separately.
6. Build separate candidate matrices by measurement type: MCA for categorical indicators; PCA/FA only for suitably coded quantitative or ordinal measures, with appropriate correlation choices. Do not mix these blindly.
7. Run exploratory dimensions only after the above screening; retain dimensions based on empirical structure, stability, interpretability and robustness, not on a pre-imposed psychological taxonomy.

**No psychological construct or factor has been validated by this audit.** The present result establishes the data inventory and identifies coverage hazards. It does not establish construct validity, questionnaire-universe equivalence, measurement invariance, or causal relationships.

## 5. Reproducibility

- Audit script: `scripts/audit_ces_variable_coverage.py`
- Workflow: `.github/workflows/psychobusiness-variable-coverage.yml`
- Machine-readable report: workflow artifact `psychobusiness-ces-variable-coverage`
- The workflow is aggregate-only and should be rerun whenever the raw CES releases or audit logic change.

## 6. WPIV boundary

This exploratory CES audit does not modify WPIV hypotheses, estimators, validation thresholds, or confirmatory protocol. WPIV remains an independent workstream.


## 7. Official variable labels: first candidate map

The official ECB variable inventory and category-label workbook were inspected in the metadata audit. They allow a first semantic map, but not a final measurement decision.

| Variable(s) | Official label / meaning | Initial treatment |
|---|---|---|
| `a0010` | Respondent id | Technical identifier; never a psychological feature |
| `a0020` | Country | Grouping variable; not a psychological feature |
| `a0030` | Survey round | Time index; use for stratification/alignment, not as a psychological feature |
| `b4010` | Financial decisions | Categorical background indicator; inspect category distribution |
| `b4020` | Planning horizon | Ordinal candidate; account for `-888 = Skipped` |
| `b4050` | Risk attitudes | Categorical/ordinal candidate; account for `-888 = Skipped` |
| `b4100` | Trust attitudes | Ordered 0–10 scale candidate |
| `b4150` | Perceived inequality | Ordered agreement-scale candidate |
| `b5010` | Financial knowledge: self-assessment | Ordinal candidate; account for `-888 = Skipped` |
| `b5020`–`b5050` | Financial knowledge questions (compound interest, real rates, diversification) | Categorical knowledge indicators; inspect official codes, including the distinct `b5020` code 1 labelled “Skipped” |
| `emp_status_b` | Employment situation (recoded) | Categorical control; 89.97% valid in Background |
| `c1120` | Expectation for prices in general next 12 months — open-ended | Numeric/continuous candidate after parsing, range and outlier checks |
| `c1150_*`, `c1152_*` | Probabilistic expectations for future price increases | Separate questionnaire-version families until equivalence is documented |
| `c3010` | Own financial situation — past 12 months | Ordered response candidate |
| `c3110` | Own financial situation — future 12 months | Ordered response candidate |
| `c3210` | Expectation for net total household income next 12 months — qualitative | Ordered/categorical candidate |
| `c3220` | Expectation for net total household income next 12 months — open-ended | Numeric/continuous candidate after validation |
| `c6020` | Past household spending — open-ended | Numeric/continuous economic outcome/context candidate |
| `c6120` | Expectation for household spending next 12 months — open-ended | Numeric/continuous expectation candidate |

This first map points to several *observable candidate domains* in the instrument—subjective economic expectations, perceived household financial situation, risk/trust/planning responses, and financial-knowledge items. These are descriptive groupings based on the official question labels, **not a pre-validated Psychobusiness taxonomy**. Whether they form latent dimensions must be discovered and tested empirically.

The audit's 245-column count includes technical fields, identifiers, country/time fields, weights, and fields with no usable observations. It must not be described as 245 psychological indicators. The analytic feature set will be a smaller, screened subset.

## 8. Metadata audit artifacts

The official metadata audit completed successfully in GitHub Actions:

- Workflow run: [48561654754](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48561654754)
- Artifact: `psychobusiness-ces-metadata-audit`
- Sources: `CES_microdata_variables.xlsx`, `CES_microdata_categories_labels.xlsx`, `CES_microdata_numobs.xlsx`, and the packaged `ecb.CES_metadata.en.zip`.

The metadata inventory covers regular and non-regular monthly/quarterly modules and topical modules. However, the seven respondent-data files audited in this phase include Background, Monthly and Quarterly only. Topical module metadata must not be confused with topical microdata availability.
