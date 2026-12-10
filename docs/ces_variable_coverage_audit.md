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
- nonblank cells are not necessarily substantive answers: positive response codes can also mean “Skipped” or “Don’t know”; special labels must be read from the official category workbook and interpreted by variable.

## 3. Early findings relevant to multivariate discovery

### Monthly

- `c1150_1` is observed in waves 25–30 and empty in waves 31–81; `c1152_1` shows the reverse pattern. These are different questionnaire versions, not a single stable indicator.
- `c3010`, `c3110`, `c3210`, `c3220`, `c6020`, and `c6120` are 100% nonblank in the released monthly rows. Nonblank is not automatically valid; category semantics, numeric ranges and special responses still require screening.
- `emp_status` has a pooled nonblank rate of 60.55%, but wave-level availability is discontinuous. Its pooled rate must not be interpreted as ordinary item nonresponse.
- Eleven monthly columns have zero nonblank observations: `c7110`, `c7120`, `c8010_1`–`c8010_4`, and `p1410_1`–`p1410_5`. The current data instead contain `c7111`/`c7121` and `c8011_1`–`c8011_5`; the latter trust series is administered on a wave-rotation pattern.

### Background

- `b4020`, `b4050`, `b4100`, `b4150`, and `b5010`–`b5050` are 100% nonblank. The local category workbook mislabels `b5020` code 1 as “Skipped”; the current ECB Microdata Guide says it is “More than €102” (the correct answer to the compound-interest question). Code 4 is “Don’t know” and `-888` is the true skip code. The pipeline now overrides the stale local label.
- `b5030`, `b5040`, and `b5050` also have explicit “Don’t know” categories. Keep these distinct from correct/incorrect answers; a financial-literacy score may treat them differently from ordinary missingness.
- `emp_status_b` is 89.97% nonblank.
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
| `b5020`–`b5050` | Financial knowledge questions (compound interest, real rates, diversification) | Categorical knowledge indicators; use ECB guide labels, not stale local `b5020` code 1 label; keep “Don’t know” and `-888` skip distinct |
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


## 9. Corrected analytic availability inventory (run 48561992662)

The corrected metadata-to-data matching pipeline now reads the official workbook header robustly and completed successfully. It matched **125 metadata variables** in the screened families: 26 Background, 64 Monthly, 33 Quarterly and 2 Topical_Cf metadata entries. Of these, 123 are represented in the seven respondent-data files audited; the two Topical_Cf fields (`b7040_quintile_t`, `wgt_t`) have no corresponding topical respondent CSV in this corpus. The 125 are not 125 psychological indicators: the inventory includes IDs, country, wave, demographic controls, weights, and other technical/economic measures.

The 7 respondent files and weights:
- Background: 169,785 rows; no weight column was observed. Do not borrow a Monthly or Quarterly weight.
- Monthly 2022–2026: 5 files, 1,139,697 file-rows in total; `wgt` is present in each.
- Quarterly 2026: 57,908 file-rows; `wgt_q` is present.
- Topical weight `wgt_t` is documented in metadata but absent from the audited respondent files.

### Version and availability findings

- Monthly probability expectations for prices: `c1150_1`–`c1150_8` and `c1152_1`–`c1152_10` are distinct instrument families. **Wave-level counts show a clean break, not a split sample within each wave:** `c1150_*` is populated in waves 25–30 and empty from wave 31 onward; `c1152_*` is empty in waves 25–30 and populated from wave 31 through wave 81. The 2022 pooled percentages (46.8953% versus 53.1047%) simply reflect the relative number of records in those two wave blocks. Do not treat the families as directly equivalent without the questionnaire and category definitions.
- The same wave break is present for household-income probability expectations: `c3250_*` is populated in waves 25–30 only, while `c3251_*` is populated from wave 31 onward. The same pooled 2022 percentages are a consequence of wave composition, not evidence of within-wave random assignment.
- Trust in institutions: `c8010_1`–`c8010_4` are blank in every monthly file. The `c8011_1`–`c8011_5` family is populated in every wave 25–59, absent in wave 60–61, then administered in a rotating pattern at waves 62, 65, 68, 71, 74, 77 and 80. The apparent 2025–2026 pooled coverage of about 33% is therefore a wave-design pattern, not ordinary item nonresponse. Use only the waves in which the module was fielded; do not impute the other waves.
- Quarterly credit application: `q4010_1`–`q4010_11` are blank in the 2026 Quarterly file; the corresponding `q4011_*` family is nonblank for all 57,908 rows. The code-family difference must be resolved against the questionnaire before any longitudinal or pooled use.
- Quarterly late-payment history (`q4201_1`–`q4201_4`) and late-payment expectations (`q4251_1`–`q4251_4`) are nonblank throughout the quarterly file. Their actual category distributions and skip patterns still need checking.
- Monthly credit-access items `c7111` and `c7121` are present throughout all five monthly files; the earlier zero-column result for `c7110`/`c7120` was a different variable-code spelling and should not be carried forward.

### Weighting and analytic safeguards

The Monthly and Quarterly weights are module-specific and should be used only for the corresponding documented target estimand. The absence of a Background weight in the observed file is unresolved; no weight should be fabricated or borrowed. The current inventory reports nonblank counts, not valid-response counts, and only counts a small documented set of `-888` codes in selected Background variables. It is therefore an availability screen, not a complete special-code cleaning pass.

The next audit must add wave-level availability, country-by-wave coverage, full category-frequency tables and special-code interpretation from the official category workbook. Until those checks are complete, no factor analysis, MCA, clustering, pooled score or index is authorized.


## 10. Wave-level availability audit

The wave-level aggregation completed for the Monthly and Quarterly respondent files. It reports only counts and percentages by survey round; no respondent identifiers or row-level data are exported.

- Monthly: 57 waves (25–81); Quarterly: waves 73, 76 and 79. The Background file has no `a0030` field and remains unassigned to a wave.
- The `c1150_*` to `c1152_*` and `c3250_*` to `c3251_*` changes occur precisely at wave 31. Within each applicable wave, the relevant family is populated across the wave's released rows. This strongly indicates a questionnaire/version boundary at wave 31; formal equivalence remains unproven.
- Trust items `c8011_1`–`c8011_5` are observed for all records in waves 25–59, are absent in waves 60–61, and recur every third wave from 62 through 80. This is a scheduled/rotating-wave pattern to be confirmed against fieldwork documentation, not a reason to fill missing waves.
- `emp_status` is also wave-dependent: some Monthly waves have no values while others are essentially complete. Its pooled 60.55% completion rate must not be interpreted as 39.45% respondent-level item nonresponse. The exact wave and country patterns must be assessed before selecting it as a control.
- Quarterly fields `q4011_*`, `q4201_*` and `q4251_*` are nonblank in all three released Quarterly waves (73, 76, 79); this establishes availability only, not response variability or measurement quality.

The corrected wave report is generated by `scripts/build_ces_analytic_availability.py` and stored as the workflow artifact `psychobusiness-ces-analytic-availability`. The first wave-level run succeeded: [run 48563380698](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48563380698). A vectorized performance version of the same aggregation is being validated in [run 48563638630](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48563638630).

**Correction to the initial pooled interpretation:** the 2022 46.9%/53.1% split for the old/new probability expectation variables is caused by the change between waves 30 and 31. It is not evidence of a random or stratified respondent split inside the same wave.


## 11. Respondent linkage, country coverage and weights

The first linkage/weight audit completed successfully ([run 48564004995](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48564004995)); the enhanced audit added same-wave and cross-module country-consistency checks ([run 48564288172](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48564288172)).

### Respondent and panel keys

- Background contains 169,785 unique respondent IDs; Monthly contains 158,347 unique IDs across waves; Quarterly contains 32,115 unique IDs.
- All 158,347 Monthly IDs and all 32,115 Quarterly IDs occur in Background.
- All 32,115 Quarterly IDs also occur in Monthly.
- Most importantly, all **57,908 Quarterly respondent-wave records** have a matching Monthly respondent-wave key (`a0010 + a0030`).
- No missing respondent IDs and no duplicate respondent-wave keys were found in the seven files audited.
- No respondent was observed in more than one country within Monthly or Quarterly; cross-module country mismatches were zero.

This supports a technically valid one-to-many join of Background to Monthly on respondent ID, and a respondent-wave join of Quarterly to Monthly on respondent ID plus survey round. The merge must still be carried out with explicit row-count assertions and checked for variable-version conflicts. This is evidence of key compatibility, not a license to merge every module indiscriminately.

### Country and wave coverage

The 11 countries represented are AT, BE, DE, EL, ES, FI, FR, IE, IT, NL and PT. Monthly waves 25–27 contain only six countries; AT, EL, FI, IE and PT are absent in those three early waves. From wave 28 onward, all 11 countries are represented in every Monthly wave. All three Quarterly waves (73, 76, 79) contain all 11 countries. Cross-country pooled analyses must account for this unbalanced early coverage.

### Survey weights

- Monthly: `wgt` is nonmissing and strictly positive for all 1,139,697 records.
- Quarterly: `wgt_q` is nonmissing and strictly positive for all 57,908 records.
- Across country-wave cells, the descriptive Kish effective sample size ranges from 100.47 to 2,739.48 for Monthly and 180.66 to 2,659.74 for Quarterly.
- Background: no weight field was present; no weight is assigned.

The Kish values are descriptive weight-concentration diagnostics only. They are not design-based standard errors and do not replace the official sampling design, replicate weights or variance procedures.

### Decision

A respondent-wave panel can now be constructed without guessing the join keys: Background `a0010` -> Monthly `a0010,a0030`; Quarterly `a0010,a0030` -> Monthly `a0010,a0030`. Before using it analytically, the next pipeline must:
1. materialize the merged panel in a temporary runner workspace only, with no row-level artifact uploaded;
2. assert uniqueness and exact row counts before/after each join;
3. report the country-wave sample and weight diagnostics after merge;
4. preserve separate instrument versions and module-specific weights;
5. add official category-label and special-response-code handling before any multivariate model.


## 12. Category-level response-code correction

The local category-label workbook is not fully aligned with the current ECB Microdata Guide. A direct comparison identified a material mismatch in `b5020`:

- Local workbook: code 1 = “Skipped”.
- ECB Microdata Guide v9/v10: code 1 = “More than €102”; code 2 = “Exactly €102”; code 3 = “Less than €102”; code 4 = “Don’t know”; hidden nonresponse code `-888` = “Skipped”.

The current ECB guide therefore takes precedence. The pipeline and country-response audit now override the local `b5020` labels. This changes the interpretation substantially:
- Code 1 (“More than €102”): 134,503 correct responses (79.22% of all Background records).
- Codes 2 and 3: 28,217 incorrect substantive responses (16.62%).
- Code 4: 6,898 explicit “Don’t know” responses (4.06%).
- Code `-888`: 167 genuine skipped/nonresponse records (0.10%).
- Among the 162,720 substantive responses, 82.65% are correct.

The same official answer-key audit gives these pooled unweighted item-level rates:
| Item | Correct | Incorrect | Don’t know | Skipped |
|---|---:|---:|---:|---:|
| `b5020` compound interest (1) | 79.22% | 16.62% | 4.06% | 0.10% |
| `b5030` real rates | 73.18% | 17.53% | 8.87% | 0.41% |
| `b5040` risk diversification | 62.94% | 13.46% | 23.32% | 0.28% |
| `b5050` compound interest (2) | 34.41% | 50.06% | 15.33% | 0.20% |

These are unweighted Background proportions, not population estimates. The four objective items can be tested as an empirical financial-knowledge block, but no composite scale or latent factor is assumed.

For the other financial-knowledge items, the current local labels indicate “Don’t know” at `b5030` code 4 (15,065; 8.87%), `b5040` code 3 (39,600; 23.32%) and `b5050` code 5 (26,029; 15.33%). These categories must remain separate from correct/incorrect responses. Their labels should also be cross-checked against the current guide before any scoring.

The pipeline now distinguishes nonresponse, explicit unknown, structural nonapplicability and substantive response categories. No composite financial-literacy score or latent factor is calculated yet. A correct/incorrect scoring rule must be based on the exact question wording and official answer key, not on the local workbook alone.

The corrected all-variable metadata run is [48569469070](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48569469070); the country response-pattern rerun is [48569525134](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48569525134).
## 13. Reconciliation with the ECB observation-count workbook

The official `CES_microdata_numobs.xlsx` counts were compared with the released respondent CSVs:

- Monthly: every country-by-wave cell in the released files matches the official observation-count workbook exactly for all waves audited (25–81).
- Quarterly: every country-by-wave cell in the released 2026 file (waves 73, 76, 79) matches the official observation-count workbook exactly.
- Background: the released CSV has 169,785 unique respondent IDs, while the official workbook reports 157,951 unique Background observations. The country totals also differ in every country. The CSV exceeds the workbook total by 11,834 records.

The Background discrepancy is unresolved. It may reflect a metadata snapshot that predates the current CSV, but that explanation is not yet verified. Importantly, all 158,347 unique Monthly IDs and all 32,115 Quarterly IDs are present in the 169,785-row Background CSV. Do not silently trim, deduplicate or discard these records to force agreement with the older metadata count. The Background file's release/version provenance must be reconciled with the ECB before treating its count as final.


## 14. Background response distributions by country

The corrected country-level report [48570063803](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48570063803) applies the official ECB answer key and separates hidden negative sentinels from substantive answers. Country ranges for correct responses are:

- `b5020` compound interest (1): 69.64%–84.06%.
- `b5030` real rates: 66.42%–78.07%.
- `b5040` risk diversification: 50.75%–72.35%.
- `b5050` compound interest (2): 27.83%–42.26%.

The old report [48566203186](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48566203186) is superseded because it misclassified `b5020` code 1. Do not use its reported skip rates. The corrected rates are unweighted country proportions because no Background weight is present in the released CSV; they are descriptive, not population estimates.

The corrected script maps standard negative CES sentinels separately: `-888` skipped, `-999` do not know, `-666` prefer not to answer, while `-777` and `-555` remain unresolved unless variable-specific documentation defines them. The official answer key is stored in the aggregate audit artifact.
## 15. Probabilistic expectations: strict ECB validity rules

The ECB's March 2026 *Guide to the computation of aggregate statistics* confirms that respondents allocate 100 percentage points across mutually exclusive bins. The ECB excludes distributions whose total is not exactly 100 and does not estimate distributions when exactly two non-adjacent bins are selected. For eligible responses, it fits a triangular distribution for one or two adjacent bins and a generalised beta distribution for three or more selected bins. See the [ECB aggregate-statistics guide](https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.et.pdf) and the [ECB microdata guide for C1152](https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf).

The strict aggregate-only validation produced:

| Probability family | Complete vectors | Sum exactly 100 | ECB distribution-eligible* |
|---|---:|---:|---:|
| Prices, old 8-bin (`c1150`) | 104,772 | 99,855 (95.31%) | 99,449 (94.92%) |
| Prices, new 10-bin (`c1152`) | 1,034,925 | 1,017,507 (98.32%) | 1,011,524 (97.74%) |
| Home prices, old 8-bin (`c2150`) | 104,772 | 99,195 (94.68%) | 98,786 (94.29%) |
| Home prices, new 10-bin (`c2151`) | 996,342 | 981,714 (98.53%) | 975,871 (97.95%) |
| Income, old 8-bin (`c3250`) | 104,772 | 98,814 (94.31%) | 98,216 (93.74%) |
| Income, new 10-bin (`c3251`) | 1,034,925 | 1,019,597 (98.52%) | 1,011,991 (97.78%) |

*ECB distribution-eligible means complete, all component values within 0–100, exact sum of 100, and not a two-non-adjacent-bin allocation. It does not yet mean that a fitted distribution or derived score has been calculated.

### Zero-vector and country-specific anomalies

Some vectors are fully populated numerically but assign zero to every bin. These are not blank cells and would be missed by a simple completion-rate audit. The zero-vector counts are 4,386 (old price), 5,217 (old home price), 5,643 (old income), 5,902 (new price), 7,543 (new home price) and 8,747 (new income). They are invalid under the ECB's 100-point rule.

The zero-vector issue is concentrated in Germany and France:
- Old 8-bin price vectors: zero-vector rates 10.9% in DE and 10.7% in FR.
- Old 8-bin home-price vectors: 12.9% in DE and 12.4% in FR.
- Old 8-bin income vectors: 14.1% in DE and 13.4% in FR.
- New 10-bin price vectors: 2.1% in DE and 1.3% in FR.
- New 10-bin home-price vectors: 2.7% in DE and 1.7% in FR.
- New 10-bin income vectors: 2.9% in DE and 2.0% in FR.

This country-specific pattern requires investigation against the raw questionnaire/export process. Do not treat zero vectors as valid probability distributions, and do not impute them. The strict audit has not yet estimated subjective means, variances or IQRs.

The old and new bin systems are an official questionnaire break at wave 31 (July 2022); they must remain separate in the raw data. Any harmonisation should be an explicit sensitivity analysis, not a direct concatenation of the probability columns.

The strict probability-vector workflow succeeded: [run 48567696406](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48567696406). Its aggregate artifact is `psychobusiness-ces-probability-vector-audit`.


## 16. Complete regular-module inventory and conditional quarterly universes

The full regular-module audit now maps every released column:

| Module | Raw columns per release | Mapped to official metadata/guide |
|---|---:|---:|
| Background | 26 | 26 |
| Monthly | 147 in each of five annual files | 147 |
| Quarterly | 72 | 72 |
| **Module definitions** | **245** | **245** |

There are 240 distinct variable codes across the three module dictionaries because respondent ID, country and survey-round fields recur across modules. The two Monthly variables absent from the local variables workbook, `c5014` and `c5114`, are mapped using the current ECB Microdata Guide (2026 v10):
- `c5014`: expected interest rate on savings accounts, next 12 months, open-ended.
- `c5114`: expected mortgage interest rate, next 12 months, open-ended.

Both are populated only in wave 81 (20,035 records each, 100% of that wave); they are not repeated monthly indicators in the current release. The local workbook snapshot should be updated or versioned, but all 147 released Monthly columns are now mapped to either the local workbook or the current ECB guide.

### Quarterly conditional universes

The Quarterly variables must not be treated as uniformly missing:
- `q2302` (probability of finding a job) is asked only when employment-status code `q2021` is 5 or 6; its 5.33% pooled coverage is therefore a conditional universe.
- `q2352` (probability of losing a job) is asked only for employed status codes 1–4; its 64.90% coverage is consistent with that universe.
- `q2394` (probability of looking for a job) is asked only for specified employment-status groups that are not actively searching; its 62.55% coverage is conditional. `q2393` is the discontinued predecessor and is empty in the current file.
- `q2274` (job-search intensity) is asked only when `q2254=1`; `q2264_*` reason indicators are asked only for specified respondents who are not actively looking. Their sparse coverage is not ordinary random item nonresponse.
- `q4010_*` is the discontinued credit-application grid; `q4011_*` is its current successor.
- `q5013` is the current numeric stock-market expectation (0–100), replacing earlier `q5010`–`q5012` versions. The ECB guide documents `q5022` as the current conditional stock-market uncertainty question (asked when `q5013` is not “Don’t know”), but the released 2026 Quarterly CSV has zero nonblank observations in `q5022` despite complete `q5013`. This is an unresolved data/fielding discrepancy; exclude `q5022` until reconciled with the ECB.

These universes are confirmed by the [ECB Microdata Guide 2026](https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf), which gives explicit filtering rules for the job-market variables and the stock-market uncertainty item. The full inventory artifact is `psychobusiness-ces-analytic-availability`, generated by [run 48568047851](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48568047851).


### Home-price wave break

The new home-price probability family `c2151` is complete from waves 31–78 and 81, but entirely blank in waves 79 and 80 across countries. This is a separate fielding break from the old/new 8-to-10-bin transition at wave 31. Keep waves 79–80 out of home-price probability analysis unless ECB documentation confirms the reason for the omission.


## 17. Spending brackets: routing validated

The latest routing audit used the ECB's numeric sentinel definition (`-999` = “Don’t know”) rather than string matching, so decimal-formatted numeric cells are handled correctly. The results are fully consistent with the official questionnaire routing:

- Past spending: 989,260 valid numeric `c6020` responses and 150,437 explicit `-999` responses. All 150,437 `c6030` bracket responses coincide with `c6020=-999`; there are zero cases with both a valid numeric answer and a bracket answer.
- Expected spending: 990,897 valid numeric `c6120` responses and 148,800 explicit `-999` responses. All 148,800 `c6130` bracket responses coincide with `c6120=-999`; again, there are zero valid numeric/bracket overlaps.
- No bracket response occurs when the qualitative item indicates “exactly the same” (`c6010=5` or `c6110=5)); this is consistent with the ECB's automatic zero fill for the open-ended field in that case.

The routing is therefore validated. The next step, if these measures enter the analysis, is to implement the ECB conditional-median procedure for bracketed responses and the weighted 2nd/98th-percentile winsorisation for quantitative measures. The audit does **not** yet impute bracket values or calculate a combined spending indicator. See the [ECB aggregate-statistics guide, household-spending method](https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.et.pdf).


The ECB aggregate guide also states that only households completing the Background questionnaire are retained in the panel (filter `survey_status_b`). That status field is not present among the 245 regular-module columns in the released files audited here, so the filter cannot be independently reapplied. However, every Monthly and Quarterly respondent ID is present in the Background CSV. This is consistent with a pre-filtered panel, but it does not replace verification of the release's internal filtering procedure.


The validated bracket-routing audit is reproducible in [GitHub Actions run 48568856397](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48568856397); its artifact contains aggregate country-wave counts only.


## 18. First exploratory multivariate evidence

A nominal MCA pilot on ten Background items (`b4010`, `b4020`, `b4050`, `b4100`, `b4150`, `b5010`–`b5050`) was completed. It uses 165,882 complete cases (97.70%) and is unweighted because the Background release contains no sampling weight.

- The first five axes explain 18.44% of total inertia; there is no dominant one-factor structure.
- The first two axes are mainly driven by objective financial-knowledge items and their “Don’t know” modalities.
- After excluding “Don’t know” responses, the first five axes still explain 18.27%; Dimension 1 remains knowledge-dominated, while Dimension 2 shifts toward trust, perceived inequality and planning horizon.
- A separate four-item objective knowledge diagnostic gives KR-20 = 0.462 and a modest positive Spearman association (0.204) between objective correct-count and self-assessed knowledge. This supports treating perceived knowledge and demonstrated knowledge as related but distinct observed measures.

These findings are preliminary evidence for a multidimensional Background structure, not validation of named Psychobusiness constructs. See [Background MCA pilot report](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/blob/research/psychobusiness-multivariate-validation/docs/background_mca_pilot.md), [MCA baseline/sensitivity run 48571024837](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571024837) and [financial-knowledge diagnostics run 48571219249](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571219249).
