# Official data-source registry — Togo / UEMOA

**Prepared:** 2026-12-17  
**Project:** Psychobusiness  
**Status:** source discovery and access audit; no new microdata files have yet been downloaded into this repository.

## 1. EHCVM Togo 2021–2022 — World Bank Microdata Library

- Catalogue: https://microdata.worldbank.org/catalog/6279
- Baseline cohort catalogue (EHCVM 2018–2019, Version 03): https://microdata.worldbank.org/catalog/4298
- Baseline DDI JSON: https://microdata.worldbank.org/metadata/export/4298/json
The baseline DDI distinguishes `ehcvm_ponderations_tgo2018` (540 clusters, cluster-level `hhweight`) from `ehcvm_welfare_tgo2018` (6,171 households, household-level `hhweight`). These are different weight roles; the cluster weight must not be broadcast to household rows.
- UEMOA/PHMECV EHCVM2 questionnaire resources (Wave 1 and Wave 2): https://phmecv.uemoa.int/nada/index.php/catalog/66/related-materials
  - Official catalogue page identifies the study as *Enquête harmonisée sur les conditions de vie des ménages (EHCVM) Edition 2 au Togo, 2021/2022*, produced by INSEED and UEMOA; created and last modified 20 November 2023.
  - Wave 1 file title: `TGO-EHCVM2-QNR-MEN-EXCEL-VAGUE1`, XLSM, 480.71 KB; direct download: https://phmecv.uemoa.int/nada/index.php/catalog/66/download/431.
  - Wave 2 file title: `TGO-EHCVM2-QNR-MEN-EXCEL-VAGUE2`, XLSM, 534.53 KB; direct download: https://phmecv.uemoa.int/nada/index.php/catalog/66/download/432.
  - The catalogue page confirms the documentation entries and download URLs, but the binary XLSM files were not retrievable through the current web fetch route. Their contents and response-code mappings have therefore not yet been inspected.
- Wave 1 questionnaire download: https://phmecv.uemoa.int/nada/index.php/catalog/66/download/431
- Wave 2 questionnaire download: https://phmecv.uemoa.int/nada/index.php/catalog/66/download/432
- IHSN mirror also lists both household questionnaires and the Basic Information Document: https://datacatalog.ihsn.org/catalog/12271/related-materials
- DDI JSON: https://microdata.worldbank.org/metadata/export/6279/json
- Survey reference: `TGO_2021_EHCVM-2_v02_M`
- Producer / primary investigator: INSEED, Government of Togo.
- Metadata version: Version 02, produced 2026-11-19; edited and anonymized data for public distribution.
- Coverage: national; household, individual and community units.
- Abstract reports approximately 6,100 households. However, the sampling section and the cover-file metadata report 6,462 households (3,236 in wave 1 and 3,226 in wave 2); this internal discrepancy must be reconciled against the actual downloadable file inventory before fixing the analytic sample size.
- Collection: wave 1, October 2021–January 2022; wave 2, April–July 2022.
- Topics include demographics, education, health, employment, non-employment income, savings and credit, consumption, food security, non-agricultural enterprises, housing/assets, transfers, shocks/coping, safety nets, agriculture, livestock, fishing, equipment and subjective poverty.
- Access gate: the Microdata Library requires a logged-in account (free registration is offered) before data access. The user must accept the confidentiality terms.
- Required handling: do not attempt re-identification; restrict copies to those authorized by the depositor; cite INSEED, survey title, reference ID, source and download date.
- Contact listed in metadata: inseed@inseed.tg.

### Scientific implications

EHCVM is the priority microdata source for household-level economic conditions and subjective poverty in Togo. Before analysis, inspect all section-level dictionaries and determine the correct household/person/community identifiers, survey weights, strata, primary sampling units, wave structure, and merge cardinalities. The two seasonal waves within each edition were split to account for consumption seasonality; they must not be treated as repeat interviews of the same household merely because there are two waves. Separately, the Version 02 cover file `s00_me_tgo2021` contains `PanelHH` (4,377 panel / 2,085 non-panel cases in the DDI), `s00q07d` (whether the household was interviewed in 2018/19), and retrospective baseline identifiers `s00q07f1` (2018/19 cluster) and `s00q07f2` (2018/19 household). The INSEED official multidimensional-poverty report describes the two editions as a cohort panel. This supports a potentially longitudinal 2018/19-to-2021/22 analysis for the panel subset, subject to actual key matching, codebook verification, attrition analysis, harmonization and panel-weight review. The baseline EHCVM 2018/19 Version 03 catalogue (reference `TGO_2018_EHCVM_v03_M`) must be acquired and audited as a separate release before this linkage can be executed. The DDI also documents `grappe` (cluster), `menage` (household), `vague` (seasonal wave) and the household sampling weight `poids` in `ehcvm_ponderations_tgo2021`. Confirm the exact file and unit for each field and verify stratification/variance specifications before design-based estimation. The metadata's sampling description itself should be checked against the current EHCVM-2 design, as parts of the wording refer to the 2018/2019 sampling frame.
Official EHCVM2 household questionnaires for both seasonal waves are listed by the UEMOA/PHMECV catalogue: `https://phmecv.uemoa.int/nada/index.php/catalog/66/related-materials` (Wave 1 download 431; Wave 2 download 432). The IHSN mirror also lists the two questionnaires and the Basic Information Document. The DDI variable page for `s00q07d` confirms only numeric range 1–2, not category labels; the yes/no code mapping remains unverified until the official questionnaire/codebook is downloaded and inspected. The cohort validator therefore requires the caller to supply the yes/no codes explicitly.


No empirical result is authorized merely by the existence of this metadata record. Download, file integrity checks, variable audit and design reconstruction are required first. In particular, do not hard-code a 6,100 or 6,462 sample count until the released files and their unit-level record counts have been reconciled.

### Source disambiguation — supplied catalogue 6521 URL

The previously supplied URL `https://microdata.worldbank.org/catalog/6521/get-microdata` is **not** the EHCVM catalogue. Catalogue 6521 identifies the *World Bank Group Country Survey 2024* for Togo (reference `TGO_2024_WBCS_v01_M`, producer: Public Opinion Research Group). It must not be treated as EHCVM data or used to populate EHCVM contracts.

The correct current EHCVM Togo 2021–2022 Version 02 record is catalogue 6279, reference `TGO_2021_EHCVM-2_v02_M`, with DDI JSON at `https://microdata.worldbank.org/metadata/export/6279/json`. Keep the catalogue-6521 record only if a separate World Bank Country Survey research question is explicitly added; otherwise exclude it from the EHCVM acquisition pipeline.

## 2. INSEED — EHCVM resources and official reports

- EHCVM download category: https://inseed.tg/?dlm_download_category=ehcvm
- EHCVM category archive: https://inseed.tg/category/ehcvm/
- Analysis reports: https://inseed.tg/rapports-danalyse/
- Official poverty report resource: https://inseed.tg/download/6613/

The supplied download-category page currently renders a generic publications listing in the available page extraction; it does not expose identifiable EHCVM raw microdata download links in that view. The INSEED reports page lists official poverty analyses based on EHCVM 2018–2019 and 2021–2022. Treat these reports as contextual/benchmark documentation, not as substitutes for microdata. The report is useful to establish the official indicator definitions and published benchmarks, but do not use its published aggregate values as if they were household-level observations.

### Verified INSEED benchmark — multidimensional poverty

The INSEED analysis page lists the official report *Pauvreté multidimensionnelle au Togo 2018-2019 et 2021-2022* (direct PDF: https://inseed.tg/download/6613/). The report publishes national MPI (IPM) values of 0.168 in 2018–2019 and 0.127 in 2021–2022; multidimensional-poverty incidence H of 37.1% and 28.9%, respectively; and intensity A of 45.3% and 43.8%. These are official aggregate benchmarks computed from EHCVM, useful for external plausibility checks and reproducing the published MPI methodology. They are not microdata and must never be appended as household-level rows or treated as independent validation data. The INSEED reports page also lists the 2018–2019 poverty-synthesis note and the 2021–2022 EHCVM-2 results context: https://inseed.tg/rapports-danalyse/.

## 3. Global Findex 2025 — Togo 2024

- Individual-level catalogue: https://microdata.worldbank.org/catalog/7986
- DDI / dictionary: https://microdata.worldbank.org/catalog/7986/data-dictionary
- Country-level download page: https://www.worldbank.org/en/publication/globalfindex/download-data
- Country-level CSV (all published country indicators): https://thedocs.worldbank.org/en/doc/be6615202d1f08a25855c8ac2d615122-0050012025/related/GlobalFindexDatabase2025.csv
- Survey reference: `TGO_2024_FINDEX_v02_M`; DOI: https://doi.org/10.48529/qqrt-tv52.
- Individual-level Togo file: `Findex_Microdata_2025_updateTogo`, 1,000 cases and 199 variables.
- Data collection period listed for the global edition: 2024; the Togo-specific metadata and country report must be used for exact Togo fieldwork dates and sampling details.
- The individual microdata are provided through the World Bank Microdata Library. Do not assume access or terms acceptance; use the authorized retrieval flow and record the exact release/version.
- The country-level indicator file is separately available as CSV/XLSX/Stata from the World Bank download page; it is an aggregate dataset and must not be confused with the Togo respondent-level file.

### Scientific use and limitations

Global Findex can provide external measures of account ownership, mobile money, saving, borrowing, digital payments, financial resilience and connectivity. Its repeated rounds (2011, 2014, 2017, 2021, 2024) are repeated cross-sections, not a longitudinal panel of the same respondents. The Togo public dictionary exposes the final weight `wgt`; the public 199-variable dictionary reviewed for this project does not list PSU/EA or stratum identifiers. Therefore, do not claim full design-based standard errors or PSU-grouped validation from the public file unless supplementary design documentation is obtained. Preserve the distinction between observed behaviors (e.g. saving/borrowing/account ownership) and subjective financial worry/resilience items.

## 3. BCEAO — Economic and Financial Database (EDEN)

- Information page: https://www.bceao.int/fr/content/la-base-des-donnees-economiques-et-financieres
- Database portal: https://edenpub.bceao.int/index.php/fr
- Variable dictionary: https://edenpub.bceao.int/EDEN_DICTIONNAIRE_VARIABLES.pdf
- User guide: https://edenpub.bceao.int/GUIDEUTILISATEUR.pdf

The BCEAO information page describes approximately 15,300 economic and financial series. The EDEN dictionary describes approximately 15,000 series and groups them into six blocks: real sector, monetary and financial sector, public finance, external sector, monetary issuance and social sector. Treat these totals as approximate and version-dependent. The portal permits selection by country (including Togo), sector, sub-sector, frequency and period. Results can be displayed in HTML and exported to Excel; the user guide also documents CSV/Excel export.

### Priority series identified in the official dictionary

The dictionary search already exposes examples of Togo annual national-account indicators:
- `TTTSR1042A0BP` — investment rate (percentage; ratio FBCF/PIB × 100).
- `TTTSR1043A0BP` — domestic savings rate (percentage; ratio domestic savings/PIB × 100).
- `TTTSR1022A0BQ` — change in inventories at constant prices (FCFA, billions).
- `TTTSR1023A0BP` — exports of non-factor goods and services (FCFA, billions).
- `TTTSR1023A0BQ` — exports of non-factor goods and services at constant prices (FCFA, billions).
- `TTTSR1024A0BP` — imports of non-factor goods and services (FCFA, billions).

These are candidate indicators, not yet downloaded observations. Confirm code, definition, unit, frequency, coverage and availability in the live EDEN portal before inclusion.

### Acquisition protocol

Create a series inventory for Togo first, then selected UEMOA comparators. For every extracted series, preserve the exact series label/code, unit, frequency, seasonal adjustment status (if available), geography, reference period, publication/update date, extraction date and original export. Do not silently interpolate, splice definitions or mix nominal and real measures. Record missingness and revisions. Prefer a coherent set of annual and/or quarterly series with consistent coverage over a larger but incompatible collection.

## 5. Data governance and repository policy

1. Keep original downloaded files immutable under a controlled raw-data area; never commit credentials, access tokens, personal data, or data whose terms prohibit repository redistribution.
2. Prefer storing public documentation, metadata snapshots, checksums, acquisition manifests and reproducible scripts in Git.
3. For restricted or account-gated microdata, keep the data outside the repository unless the depositor's terms explicitly authorize repository storage and sharing.
4. Record file name, format, size, SHA-256, source URL, reference/version, download timestamp, license/access terms and responsible analyst in a manifest.
5. Separate source facts, derived variables, exploratory analyses and confirmatory tests.
6. No simulated data may be described as observed data. No association or predictive gain may be described as causal evidence.
7. Do not claim empirical validation of Psychobusiness until raw data have been lawfully acquired, design variables reconstructed, quality checks passed and analyses independently reproduced.

## 6. Immediate next actions

1. Obtain an authenticated World Bank Microdata Library session and download the EHCVM Version 02 public-use files and full documentation.
2. Verify the downloadable inventory against the DDI JSON; inspect dictionaries and survey design variables before merging sections.
3. Extract a prioritized Togo macroeconomic series set from BCEAO EDEN and preserve the original CSV/Excel exports plus a machine-readable manifest.
4. Retrieve INSEED poverty reports and relevant EHCVM documentation as independent contextual references.
5. Add Afrobarometer Togo R10 after confirming the exact data release, questionnaire/codebook version, access conditions, weights and sample design.
6. Only then prepare the Psychobusiness variable crosswalk and a pre-specified analysis plan linking household microdata to macroeconomic context.

## 7. Audit status

| Source | Official metadata/page verified | Raw data downloaded in this task | Access condition / next step |
|---|---:|---:|---|
| EHCVM Togo 2021–2022 | Yes | No | Free account login and agreement required |
| INSEED EHCVM category/reports | Yes | No | Retrieve specific official report/document links |
| BCEAO EDEN | Yes | No | Use official dictionary and guide; interactive series selection and CSV/Excel export |
| Afrobarometer Togo R10 | Prior source identified; re-verification pending | No | Confirm release and retrieve authorized microdata |


## 4. Afrobarometer — Togo Round 10 (2024)

**Prior questionnaire/design audit recorded in project discussions; re-check the exact downloadable release and metadata before treating this as a finalized source contract.**

- Country: Togo.
- Round: Round 10.
- Questionnaire/codebook sample size recorded in the prior audit: 1,200 respondents.
- Fieldwork dates recorded: 14–30 November 2024.
- Response rate recorded: 56.34%.
- Sampling description recorded: stratification by region and urban/rural residence; PSU selection with probability proportional to population size; eight households selected per PSU.
- Source materials previously supplied for continuation: Afrobarometer survey resources filtered for Togo, plus the Togo Round 10 French questionnaire. The questionnaire alone does not replace the technical sampling report, codebook or public-use data dictionary.

### Variables and scientific role

Afrobarometer is a candidate source for national economic perceptions, subjective evaluations, trust, expectations, attitudes and social context. It is a repeated cross-sectional survey series unless a specific respondent panel design is documented; do not infer individual trajectories from separate rounds.

### Critical design limitation from the prior file audit

The CSV/SAV files previously inspected were reported not to expose an operational PSU/EA identifier or usable stratum field for the planned grouped validation and design-based variance estimation. The public files also did not establish a complete variance-estimation specification or replicate weights in that audit. Therefore:

1. Do not claim PSU-clustered validation or fully design-based standard errors until the relevant identifiers and technical documentation are obtained and reconciled.
2. Do not substitute region or urban/rural labels for the PSU identifier.
3. Preserve survey weights for the estimands they support, but do not assume weights alone recover all design effects.
4. If design variables remain unavailable, report the limitation and restrict inferential claims accordingly.
5. Confirm that the questionnaire wording, response categories, weights and population coverage are comparable across rounds before constructing trends.

The prior audit is a documented research note, not a substitute for a new checksum-backed audit of the exact current data release. No new Afrobarometer microdata download or re-analysis is claimed by this documentation update.

