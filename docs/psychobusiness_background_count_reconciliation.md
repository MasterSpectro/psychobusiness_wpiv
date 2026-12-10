# CES Background identifier-count reconciliation

**Workflow:** [48650340434](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48650340434)  
**Script:** `analysis/psychobusiness_cca_descriptives.py`  
**Status:** official-file inconsistency documented; exact reason remains unexplained.

## 1. Official source and release

- Official ECB data/methodological page: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- Displayed release date for the Background data and metadata archive: **23 October 2026**.
- Metadata archive downloaded by the audit: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_metadata.en.zip
- Background CSV downloaded by the audit: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_data_background.en.csv

## 2. File-level counts and fingerprints

| Source | Distinct non-empty A0010 IDs | SHA-256 |
|---|---:|---|
| Repository Background CSV `ecb.CES_data_background.en.csv` | 169,785 | `ea4e9821864cfb763288bab8d0067532b5d4aefb673a6feaf12445652d0e37a3` |
| Latest official ECB Background CSV (downloaded directly from the 23 October 2026 page) | 169,785 | `b71a2c4080af1809b22128f910b499c9585e079b55e522c8baf84409c1b72fbc` |
| Repository `CES_microdata_numobs.xlsx`, “Background file” / “All countries” | 157,951 | `be86ce01b6318afd2838f370444abf4708646d33b6f7dc5034ca4ad1defa66bd` |
| Latest official ECB metadata workbook (downloaded directly from the same page) | 157,951 | `be86ce01b6318afd2838f370444abf4708646d33b6f7dc5034ca4ad1defa66bd` |
| **Difference (official Background CSV − official metadata)** | **+11,834 (+7.49% of metadata count)** | — |

The repository and latest official Background CSVs have identical country counts, although their file hashes differ. The latest official metadata workbook has the same SHA-256 as the repository workbook. Both official files are listed on the ECB data page with the displayed release date 23 October 2026. The Background CSV contains no duplicate A0010 identifiers and no rows with missing country codes.

## 3. Country-level reconciliation

| Country | Current CSV | Published metadata | Difference |
|---|---:|---:|---:|
| Austria (AT) | 10,220 | 9,241 | +979 |
| Belgium (BE) | 11,612 | 10,853 | +759 |
| Germany (DE) | 24,233 | 22,730 | +1,503 |
| Greece (EL) | 13,435 | 12,555 | +880 |
| Spain (ES) | 22,908 | 21,340 | +1,568 |
| Finland (FI) | 10,228 | 9,455 | +773 |
| France (FR) | 24,457 | 22,939 | +1,518 |
| Ireland (IE) | 11,501 | 10,649 | +852 |
| Italy (IT) | 20,445 | 19,034 | +1,411 |
| Netherlands (NL) | 10,669 | 9,926 | +743 |
| Portugal (PT) | 10,077 | 9,229 | +848 |
| **Total** | **169,785** | **157,951** | **+11,834** |

The country-level differences sum exactly to the file-level difference. Every one of the eleven countries has a positive difference. The Greece code is harmonized from GR in the CSV to EL in the metadata workbook before comparison.

## 4. Monthly-module cross-check

The 2022–2026 Monthly files contain **158,347 distinct A0010 identifiers**. All 158,347 are present in the current official Background CSV, with no country mismatch. This Monthly subset alone exceeds the metadata workbook's “All countries” Background count by **396 identifiers**.

The ECB Microdata Guide states that the Background file is cumulative and includes respondents who completed the Background module and replied to at least one core or quarterly module; it also states that Monthly and Quarterly files begin at wave 4. Under that documented definition, a Background total lower than the distinct respondent count in the Monthly files is internally inconsistent. The current official Background CSV itself contains 169,785 IDs and includes all 158,347 Monthly IDs.

## 5. What is established, and what is not

**Established**
- Both source files were hashed independently and the counts are reproducible.
- The difference is not caused by duplicate A0010 values in the current Background CSV.
- It is not caused by missing country codes.
- The discrepancy is distributed across all eleven countries, rather than being concentrated in one country.
- The 2022–2026 Monthly files contain 158,347 distinct respondents; all are present in the current official Background CSV, with no country mismatch. This is 396 more than the metadata workbook's reported total.

**Not established**
- The exact reason why the official metadata workbook reports fewer respondents than both the Background CSV and the Monthly subset.
- Whether the metadata workbook contains a counting error or applies an undocumented eligibility/counting rule. The official page displays the same release date (23 October 2026) for both files, but that alone does not explain the discrepancy.

The official-source comparison rules out a stale local copy as the explanation. The discrepancy is an inconsistency between the current official Background CSV and the current official metadata workbook. More importantly, the metadata total is 396 below the distinct respondent count in the 2022–2026 Monthly files, even though the ECB guide defines Background as cumulative and inclusive of respondents who answered at least one core or quarterly module. The metadata workbook therefore appears to undercount the current documented microdata universe. The remaining explanation requires clarification from the ECB: either the workbook's total is erroneous or it applies a counting rule that is not documented in the guide. The manuscript must report both denominators, state the +11,834 discrepancy, and avoid treating the counts as interchangeable until the ECB release history or an official clarification establishes the reason.
