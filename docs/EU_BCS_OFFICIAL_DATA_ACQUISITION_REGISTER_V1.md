# European Commission BCS — official acquisition register (V1)

**Status (17 December 2026):** acquisition and structural inventory have been executed in GitHub Actions. The six official DG ECFIN ZIP packages passed ZIP integrity checks and their archive/workbook structures were inspected; the Eurostat monthly and quarterly JSON-stat datasets were downloaded, flattened and summarized. The source payloads remain in time-limited workflow artifacts rather than Git. This is source acquisition and descriptive coverage work, not respondent-level access or econometric validation. See `docs/EU_BCS_FIRST_ARCHIVE_INVENTORY_2026-12-17.md`, `docs/EU_BCS_CUI_INITIAL_COVERAGE_AUDIT_2026-12-17.md`, and `docs/EUROSTAT_EI_BSCO_INITIAL_COVERAGE_AUDIT_2026-12-17.md`.

## Primary machine-readable datasets: Eurostat

**Monthly:** dataset ei_bsco_m, *Consumers confidence indicator and survey results — monthly data*. The metadata snapshot checked 17 December 2026 reports 1980-01 to 2026-11, 35 geographies, 12 indicators and 318,342 cells; source is European Commission DG ECFIN; last update 27 November 2026. This is the primary starting point for the monthly aggregate panel. The overall coverage envelope must not be mistaken for complete coverage of every series key.

API endpoint (JSON-stat 2.0):
https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ei_bsco_m?lang=en

**Quarterly:** dataset ei_bsco_q reports 1990-Q1 to 2026-Q4 and 15,814 cells in the same metadata snapshot. Use only for questions published quarterly; never interpolate these observations into monthly records.

API endpoint:
https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ei_bsco_q?lang=en

The Statistics API returns JSON-stat 2.0. The SDMX 3.0 API also supports full or filtered extraction in TSV, SDMX-CSV and JSON-stat; full-dataset retrieval may take several minutes. Preserve the raw response, metadata, query and retrieval timestamp. The new DG ECFIN browser is still described as being in a testing phase, while the existing ZIP dissemination remains operational.

## Official consumer data packages

| Priority | Official package | Intended use | URL |
|---|---|---|---|
| P0 | Uncertainty indicators, non-seasonally adjusted, total sector | Uncertainty indicators by total sector; inspect series codes to isolate consumer Q21/CUI component; separate from ei_bsco_m | https://ec.europa.eu/economy_finance/db_indicators/surveys/documents/series/nace2_ecfin_2611/uncertainty_total_nsa_nace2.zip |
| P0 | Consumer, seasonally adjusted, total sector | Main monthly aggregate panel | https://ec.europa.eu/economy_finance/db_indicators/surveys/documents/series/nace2_ecfin_2611/consumer_total_sa_nace2.zip |
| P0 | Consumer, not seasonally adjusted, total sector | Seasonal robustness and raw published series | https://ec.europa.eu/economy_finance/db_indicators/surveys/documents/series/nace2_ecfin_2611/consumer_total_nsa_nace2.zip |
| P0 | Consumer categories | Published demographic breakdowns (income, occupation, age, education, sex, working regime, as available) | https://ec.europa.eu/economy_finance/db_indicators/surveys/documents/series/nace2_ecfin_2611/consumer_subsectors_nace2.zip |
| P0 | Consumer inflation perceptions and expectations | Quantitative and qualitative inflation perception/expectation series | https://ec.europa.eu/economy_finance/db_indicators/surveys/documents/series/nace2_ecfin_2611/consumer_inflation_nace2.zip |
| P1 | Detailed data by answer category, totals, NSA monthly | Shares by response option; potential reconstruction/check of balances | https://ec.europa.eu/economy_finance/db_indicators/surveys/documents/series/nace2_ecfin_2611/datashares_nsa_m_nace2.zip |

Official landing page: https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/download-business-and-consumer-survey-data/time-series_en

The landing page also publishes country weights (updated 22 January 2026) and a new BCS data browser supporting XLSX, TSV, SDMX-CSV, SDMX metadata and API retrieval. The new browser is marked as testing/transition-phase; preserve the exact route and extraction timestamp for any API query.

## Question-history caveats established from the official User Guide

- Programme history: BCS launched in 1961; the consumer survey was added in 1972. This is programme history, not the start date of the public series for each question and country.
- Eurostat metadata: BCS data are generally disseminated from 1985, with shorter histories for some countries/surveys. Confirm observed first/last months from the downloaded series.
- Quantitative consumer-price perception and expectation questions: introduced in 2003.
- Consumer uncertainty Q21: the harmonised question became compulsory in May 2021; some institutes piloted it in spring/summer 2019. The Commission extended some EU/EA uncertainty aggregates backwards/forwards using partial-country data and estimation. These extended aggregate observations are not equivalent to direct country observations.
- Q21/CUI is not seasonally adjusted in the cited User Guide because the series does not yet have the necessary length. The balance sign is reversed relative to ordinary balances: negative/difficult-to-predict shares minus positive/easy-to-predict shares. Larger values therefore mean greater perceived uncertainty.
- The all-sector EUI combines five sectors and gives consumers a 20% weight; it is not a consumer-only measure.
- Some consumer questions are quarterly, not monthly. Q10 (current saving environment) and Q13 (car purchase likelihood) are suppressed since July 2024.

These distinctions determine the three nested temporal layers in the research design. Do not let the newer Q21 module shorten the long-run core analysis; compare long-run core, inflation-augmented and uncertainty-augmented models on their respective common samples.

Official User Guide: https://ec.europa.eu/economy_finance/db_indicators/surveys/documents/methodological_guidelines/bcs_user_guide.pdf  
Eurostat metadata: https://ec.europa.eu/eurostat/cache/metadata/en/ei_bcs_esms.htm

## Q21/CUI versus EUI — do not conflate

- **Q21 / Consumer Uncertainty Indicator (CUI):** consumer-specific balance derived from the question about how easy or difficult it is to predict the household's future financial situation.
- **Economic Uncertainty Indicator (EUI):** a cross-sector composite that includes consumer uncertainty but is not a household-only measure; DG ECFIN documentation describes the consumer component as 20% of the composite.
- The official time-series page lists a separate Uncertainty indicators ZIP (NSA total-sector). Inspect its series codes and metadata to isolate the consumer CUI and other sector components; do not assume that the package contains only consumers.
- The Q21 balance has a reversed sign convention: difficult-to-predict responses minus easy-to-predict responses. Larger values indicate greater perceived uncertainty.
- Do not assume one seasonal-adjustment status for every Q21/CUI series. The standard uncertainty package is NSA; DG ECFIN's Spain restoration note shows seasonal adjustment of reconstructed Spanish Q21 balances. Record SA/NSA and observed/restored status at the individual series level.

**Spain restoration reference (December 2025):** https://economy-finance.ec.europa.eu/document/download/89d26b00-ab6c-440a-87dd-879ae120fa3a_en?filename=Restoration+of+consistent+CONS+series+for+ES+2025.pdf  
The note documents a provider/mode change, a seven-month missing period, backcasting and level shifts for Spanish consumer Q1–Q12 and Q21. Estimated months must never be represented as observed survey responses.

## Minimum ingestion protocol

1. Download the official ZIPs without renaming or modifying their contents.
2. Record source URL, retrieval timestamp (UTC), HTTP metadata if available, byte size and SHA-256 checksum.
3. Extract into an immutable raw-data directory; preserve original filenames and directory layout.
4. Inventory every file, sheet, column, series key, country code, question code, unit, seasonal-adjustment flag and date range.
5. Build a country × question × category coverage table from observed data, not assumptions based on programme launch dates.
6. Test duplicate country-question-month keys, missing months, impossible date values, revisions and country code changes.
7. Reconcile selected balance series against the published response shares using the official balance formula and response direction.
8. Preserve raw response shares and published balances separately; never replace the original values with reconstructed balances.
9. Keep SA and NSA in separate tables or with an explicit adjustment dimension.
10. Create a source manifest and checksum report before any analytical transformation.

## Coverage audit fields

Required fields for each observed series:

- `country`, `question_code`, `category_dimension`, `category_value`
- `frequency`, `unit`, `seasonal_adjustment`, `answer_option` (if detailed shares)
- `first_observation`, `last_observation`, `n_observations`, `n_missing_months`
- `source_package`, `source_file`, `source_version_or_retrieval_date`
- `known_questionnaire_breaks`, `known_sampling_or_mode_changes`, `continuity_status`

## Response-share and balance integrity

For a three-option item with positive, neutral and negative shares, the balance is positive share minus negative share. For six-option consumer items, the Commission's documented balance uses half-weighted intermediate positive/negative categories:
`B = (PP + 0.5 P) - (0.5 M + MM)`.

Do not compute this formula until the package's exact answer-option labels and scale ordering have been authenticated. The "don't know" share is not silently assigned to neutral. Reconstructed values are quality-control outputs only and must be compared to, not substituted for, published balances.

## Candidate outcomes and predictors

- Candidate targets: Q9 (expected major-purchase expenditure), Q11 (likelihood of saving), Q2 (expected household financial position).
- Candidate predictors: Q1, Q3, Q4, Q5, Q6, Q7, Q8, Q10, Q12 and Q21.
- Quantitative inflation series must be distinguished from qualitative Q5/Q6 balances.
- Q10 (good moment to save) and Q13 (car purchase likelihood) are noted in the March 2026 User Guide as suppressed since July 2024; their pre-suppression history may still be analytically useful, but must not be treated as continuously observed after suppression.
- Q21 is a perceived predictability/uncertainty item. Its response distribution or balance is not an individual probability distribution and must not be treated as an entropy measure.

## Access and licensing

The official data download page provides public time-series ZIP packages. The Commission's methodological documentation states that it receives anonymised respondent-level consumer results, but that statement does not establish open researcher access. The collected data remain the property of national partner institutes, while the Commission has a parallel right of free use. Any request for respondent-level records must first establish legal access, permitted purposes, disclosure controls and the relevant institute's terms.

## Gate before empirical modelling

This register is not evidence that the packages have been downloaded, that all variables exist in every country, or that the series are comparable over the full period. The modelling gate remains closed until raw files, checksums, metadata, observed coverage and break audits are committed and independently reproducible.
