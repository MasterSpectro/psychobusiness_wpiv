# Official data-source registry — Togo / UEMOA

**Prepared:** 2026-12-17  
**Project:** Psychobusiness  
**Status:** source discovery and access audit; no new microdata files have yet been downloaded into this repository.

## 1. EHCVM Togo 2021–2022 — World Bank Microdata Library

- Catalogue: https://microdata.worldbank.org/catalog/6279
- DDI JSON: https://microdata.worldbank.org/metadata/export/6279/json
- Survey reference: `TGO_2021_EHCVM-2_v02_M`
- Producer / primary investigator: INSEED, Government of Togo.
- Metadata version: Version 02, produced 2026-11-19; edited and anonymized data for public distribution.
- Coverage: national; household, individual and community units.
- Approximate sample: 6,100 households.
- Collection: wave 1, October 2021–January 2022; wave 2, April–July 2022.
- Topics include demographics, education, health, employment, non-employment income, savings and credit, consumption, food security, non-agricultural enterprises, housing/assets, transfers, shocks/coping, safety nets, agriculture, livestock, fishing, equipment and subjective poverty.
- Access gate: the Microdata Library requires a logged-in account (free registration is offered) before data access. The user must accept the confidentiality terms.
- Required handling: do not attempt re-identification; restrict copies to those authorized by the depositor; cite INSEED, survey title, reference ID, source and download date.
- Contact listed in metadata: inseed@inseed.tg.

### Scientific implications

EHCVM is the priority microdata source for household-level economic conditions and subjective poverty in Togo. Before analysis, inspect all section-level dictionaries and determine the correct household/person/community identifiers, survey weights, strata, primary sampling units, wave structure, and merge cardinalities. The two waves were split to account for consumption seasonality; they must not automatically be treated as a conventional respondent panel or pooled without checking the design.

No empirical result is authorized merely by the existence of this metadata record. Download, file integrity checks, variable audit and design reconstruction are required first.

## 2. INSEED — EHCVM resources and official reports

- EHCVM download category: https://inseed.tg/?dlm_download_category=ehcvm
- EHCVM category archive: https://inseed.tg/category/ehcvm/
- Analysis reports: https://inseed.tg/rapports-danalyse/
- Official poverty report resource: https://inseed.tg/download/6613/

The supplied download-category page currently renders a generic publications listing in the available page extraction; it does not expose identifiable EHCVM raw microdata download links in that view. The INSEED reports page lists official poverty analyses based on EHCVM 2018–2019 and 2021–2022. Treat these reports as contextual/benchmark documentation, not as substitutes for microdata.

## 3. BCEAO — Economic and Financial Database

- Information page: https://www.bceao.int/fr/content/la-base-des-donnees-economiques-et-financieres
- Database portal: https://edenpub.bceao.int/

The BCEAO describes the database as containing approximately 15,300 economic and financial series across the real, monetary and financial, public finance, external and social sectors. Users can select country, frequency and period; results can be viewed as HTML or exported to Excel.

### Acquisition protocol

Create a series inventory for Togo first, then selected UEMOA comparators. For every extracted series, preserve the exact series label/code, unit, frequency, seasonal adjustment status (if available), geography, reference period, publication/update date, extraction date and original export. Do not silently interpolate, splice definitions or mix nominal and real measures. Record missingness and revisions.

## 4. Data governance and repository policy

1. Keep original downloaded files immutable under a controlled raw-data area; never commit credentials, access tokens, personal data, or data whose terms prohibit repository redistribution.
2. Prefer storing public documentation, metadata snapshots, checksums, acquisition manifests and reproducible scripts in Git.
3. For restricted or account-gated microdata, keep the data outside the repository unless the depositor's terms explicitly authorize repository storage and sharing.
4. Record file name, format, size, SHA-256, source URL, reference/version, download timestamp, license/access terms and responsible analyst in a manifest.
5. Separate source facts, derived variables, exploratory analyses and confirmatory tests.
6. No simulated data may be described as observed data. No association or predictive gain may be described as causal evidence.
7. Do not claim empirical validation of Psychobusiness until raw data have been lawfully acquired, design variables reconstructed, quality checks passed and analyses independently reproduced.

## 5. Immediate next actions

1. Obtain an authenticated World Bank Microdata Library session and download the EHCVM Version 02 public-use files and full documentation.
2. Verify the downloadable inventory against the DDI JSON; inspect dictionaries and survey design variables before merging sections.
3. Extract a prioritized Togo macroeconomic series set from BCEAO and preserve the original Excel exports plus a machine-readable manifest.
4. Retrieve INSEED poverty reports and relevant EHCVM documentation as independent contextual references.
5. Add Afrobarometer Togo R10 after confirming the exact data release, questionnaire/codebook version, access conditions, weights and sample design.
6. Only then prepare the Psychobusiness variable crosswalk and a pre-specified analysis plan linking household microdata to macroeconomic context.

## 6. Audit status

| Source | Official metadata/page verified | Raw data downloaded in this task | Access condition / next step |
|---|---:|---:|---|
| EHCVM Togo 2021–2022 | Yes | No | Free account login and agreement required |
| INSEED EHCVM category/reports | Yes | No | Identify and retrieve specific report/document links |
| BCEAO database | Yes | No | Interactive series selection and Excel export |
| Afrobarometer Togo R10 | Prior source identified; re-verification pending | No | Confirm release and retrieve authorized microdata |

