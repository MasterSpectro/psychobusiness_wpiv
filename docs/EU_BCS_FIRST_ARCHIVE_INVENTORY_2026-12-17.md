# European Commission BCS — first official archive inventory

**Retrieval date:** 17 December 2026 (UTC)  
**Workflow run:** 50004468547 — completed successfully  
**Workflow artifact:** european-bcs-inventory-50004468547  
**Status:** source packages downloaded, ZIP integrity checked, workbook structure inspected. This is not yet the final series-level coverage matrix.

## Archive manifest

All five ZIP packages were retrieved from the official DG ECFIN time-series directory and passed `unzip -t`. Total compressed size: **67,112,938 bytes** (about 67.1 MB).

| Package | Compressed bytes | ZIP members | Inspected table/sheet objects | SHA-256 |
|---|---:|---:|---:|---|
| consumer_answer_shares_nsa | 10,773,312 | 4 | 18 | `dc897a42aad2e42b176cc2b1dd3115a3bc51f2ebf35a5c3093f85452457203ba` |
| consumer_categories | 25,828,478 | 4 | 79 | `8f1df76f759352a1f79c6565959e537347992226760364afccf3d9dc8d8be9dd` |
| consumer_inflation | 28,223,655 | 3 | 73 | `7de384a1b07113a7625a25284c45b9aff9d35e9f03ff136c2b7ca2708d6718c1` |
| consumer_total_nsa | 1,138,431 | 1 | 4 | `8db91b223f60a45262c4b5faa818ea6c857a319fe8c234ed3ec2dacd8430c270` |
| consumer_total_sa | 1,149,062 | 1 | 4 | `2c053425af4bc7a5770f585c2a5b1dea88d8f7f692ba629cebb58379f66c1276` |

The hashes identify the exact downloaded ZIP vintages. Raw packages are retained in the GitHub Actions runner during execution and are not committed to the repository.

## Structure discovered

### 1. Total consumer series
- Separate seasonally adjusted (SA) and not-seasonally-adjusted (NSA) workbooks.
- Each workbook has monthly and quarterly consumer sheets.
- Monthly sheets contain the aggregate confidence indicator and component questions, with country and EU/EA series columns.
- Quarterly sheets contain quarterly consumer questions, including the housing-related items.

### 2. Published answer shares
- Consumer monthly workbook has separate sheets for question groups 1–5, 6/7/9/12, 8, and 11.
- Consumer quarterly workbook includes questions 14 and 15.
- The package also contains non-consumer sector shares (industry, services, retail trade and building); these are outside the primary consumer workstream unless a defined cross-sector comparison is approved.
- Answer categories are preserved as separate positive/neutral/negative response shares; they must not be collapsed into a balance without checking the exact question-specific coding.

### 3. Demographic/category series
- Monthly and quarterly category workbooks include multiple consumer sub-sector sheets.
- A separate occupation workbook contains 12 monthly and 12 quarterly occupation sheets.
- The occupation series begin in May 2016 (monthly) and July 2016 (quarterly) in the inspected sheets; this is a substantially shorter history than the total consumer series.
- The broader monthly/quarterly demographic workbooks include income, age, education, gender and other coded category dimensions; the exact category labels must be joined from workbook indexes/official metadata, not guessed from abbreviations.

### 4. Inflation perceptions and expectations
- The inflation package contains qualitative consumer price-perception and price-expectation category workbooks (Q5/Q6).
- A separate quantitative-estimates workbook contains Q51 and Q61 summary statistics (mean, quartiles, median) and demographic breakdowns.
- The EU/EA Q51/Q61 sheets run from 2004-Q1 through 2026-Q3 in the retrieved snapshot.
- These quantitative estimates are aggregate distributions/statistics; they are not respondent-level microdata and must not be interpreted as individual expectation records.

## Inventory limitations and next processing gate

The first inventory report used a structural reconnaissance heuristic and only sampled the first 500 non-missing values in date columns. Since the monthly workbooks contain 503 date rows, the first report did not capture the final three months in its date-range summaries. The inventory script has since been corrected to:
- parse complete date columns;
- identify the time column;
- detect series codes ending in monthly or quarterly frequency;
- compute per-series first/last non-missing observation, number of observations and missing periods;
- support generic quarterly summary columns in the Q51/Q61 inflation-estimates workbook.

The corrected coverage output must pass CI and be inspected before any final country-question coverage claims are made. No models have been estimated and no predictive gains or causal effects are claimed.

## Reproducibility references

- DG ECFIN official BCS time-series page: https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/download-business-and-consumer-survey-data/time-series_en
- Eurostat monthly dataset ei_bsco_m: https://ec.europa.eu/eurostat/databrowser/view/ei_bsco_m/default/table?lang=en
- Eurostat quarterly dataset ei_bsco_q: https://ec.europa.eu/eurostat/databrowser/view/ei_bsco_q/default/table?lang=en

## Follow-up discovery: separate uncertainty archive

After this first five-package inventory, inspection of the official DG ECFIN time-series page identified a separate **Uncertainty indicators — Non-Seasonally Adjusted Data (total sector)** ZIP package:

https://ec.europa.eu/economy_finance/db_indicators/surveys/documents/series/nace2_ecfin_2611/uncertainty_total_nsa_nace2.zip

This archive was not included in workflow run 50004468547 and is therefore absent from the five-package SHA-256 manifest above. It has since been added as a sixth acquisition target. This distinction is necessary because the downloaded Eurostat ei_bsco_m cube contains 12 indicators but does not contain the consumer Q21/CUI uncertainty item. The sixth archive must be inventoried separately before the uncertainty series can be considered available.

### Sixth package — uncertainty indicators

The follow-up acquisition completed successfully in workflow run 50005656605:

| Package | Compressed bytes | ZIP members | Sheets | SHA-256 |
|---|---:|---:|---:|---|
| uncertainty_total_nsa | 126,448 | 1 | 8 | `9ee4673bcba5cbb5550f97b9c5e12e0611d1967ffad9bc3b693226f5f23f00f9` |

The workbook contains INDEX, INFO, AGGREGATE, BUILDING, CONSUMER, INDUSTRY, RETAIL and SERVICES sheets. The CONSUMER sheet contains series codes such as `CONS.EU.TOT.UNC.B.M` and `CONS.FR.TOT.UNC.B.M`, identifying the consumer-specific Q21/CUI balance. The AGGREGATE sheet contains `EU.UNC` and `EA.UNC` cross-sector EUI composites. CUI and EUI must not be conflated.

The CUI sheet contains 34 series (EU and euro-area aggregates plus 32 national entities). EU/EA series run from April 2019 to November 2026. National start dates vary from February 2019 to May 2023; many national series contain internal missing months. The full country table and gap counts are in `docs/EU_BCS_CUI_INITIAL_COVERAGE_AUDIT_2026-12-17.md`.

The combined compressed size of the six official ZIP packages is 67,239,386 bytes. The initial five-package inventory above remains a separate first-run manifest; this follow-up records the sixth package and its independent checksum.
