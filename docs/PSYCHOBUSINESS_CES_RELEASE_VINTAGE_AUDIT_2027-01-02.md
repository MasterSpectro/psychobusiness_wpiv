# CES release and HICP first-release vintage audit

**Audit date:** 2 January 2027  
**Status:** monthly A0030 calendar and HICP target alignment verified; six provisional release-date candidates documented; historical CES file contents remain unverified.

## 1. CES monthly wave identifiers verified

The ECB *Consumer Expectations Survey – Microdata guide, 2026 (version 10)* defines A0030 as a **monthly** survey-round identifier. The official table lists the exact fieldwork date ranges for waves 31–81 on pages 58–60. The calendar in `config/ces_wave_calendar.json` uses those dates; it is not based on an extrapolated weekday rule.

The guide also states that C1152_1-10, the probabilistic 12-month general price expectation variable, replaced C1150 in wave 31 (July 2022). A0030 is a running monthly identifier starting at 4 for April 2020; therefore the wave reference month is derived as April 2020 + (A0030 - 4) months. The HICP target month is the A0030 reference month + 12 calendar months. Fieldwork dates remain relevant for release auditing, but they do not redefine the reference month when fieldwork crosses a month boundary.

Official source: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf

## 2. What can and cannot be established about CES release dates

The ECB data page states that microdata publication began in November 2022 and follows a quarterly release schedule. The FAQ says updates usually occur in January, April, July and October. The guide explains that monthly and quarterly data are delivered in annual files; the latest files are replaced at each release until the yearly file is complete, and older files can also be replaced after revisions.

The currently exposed ECB page lists the downloadable yearly files and gives the page/file update date 23 October 2026. It does not expose a wave-by-wave historical publication timestamp or an archive of the original quarterly files. The ECB distinguishes the monthly publication of aggregate statistics (in the last 10 days of each month) from the quarterly publication of respondent-level microdata. The monthly aggregate press-release date must therefore not be used as a proxy for the microdata availability date. The current page lists the annual microdata files from 2020 onward, all with the current page update date 23 October 2026; this is not the original publication timestamp for each historical quarterly vintage.

Therefore the following facts are established:
- the first public microdata release began in November 2022;
- updates are quarterly, usually January, April, July and October;
- annual monthly files are updated as new data arrive;
- historical files may be revised.



### 2.1 Monthly A0030 is confirmed; quarterly A0030 is a separate coding

The calendar in this study uses the **monthly module** A0030 definition on guide pages 58–60. That page explicitly labels the variable type “Monthly” and gives the consecutive wave IDs 31–81. The primary predictor C1152_1-10 is also a monthly variable and the guide states that it replaced C1150 in monthly wave 31 (July 2022). The quarterly module has a separate A0030 definition on page 162, where the identifiers advance in three-month steps (31, 34, 37, etc.). Those quarterly identifiers must not be substituted into the monthly predictor calendar.

This confirms that the 51-wave calendar already built is the correct monthly calendar; no wave renumbering is required. The target mapping has now been corrected to use the A0030 reference month rather than the fieldwork end month. Official guide: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf

The following are **not** established from the available public evidence:
- the exact first-publication date for each wave 31–81;
- the exact file contents of each historical quarterly release;
- whether a given wave was available in the first, second or later release after fieldwork;
- whether the original release files can be reconstructed from a public archive.

Do not assign a specific ECB release date to a wave based only on the usual quarterly cadence. The forecast origin remains unverified until dated historical files, archived web snapshots, or written confirmation from the ECB CES team are obtained.

Official sources:
- https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/ecb.cesfaq.en.html

## 2.2 Six origins with explicit public release-date evidence

Although the full quarterly archive is unavailable, ECB press releases document two actual microdata publication events:
- **7 February 2023:** the monthly and quarterly microdata underlying Q4 2022 CES results were published. By A0030 reference month, this is consistent with candidate monthly waves 34, 35 and 36; the exact file contents have not been inspected.
- **6 February 2024:** the monthly and quarterly microdata underlying Q4 2023 CES results were published. By A0030 reference month, this is consistent with candidate monthly waves 46, 47 and 48; the exact file contents have not been inspected.

The matching Eurostat first-full-HICP publication dates are explicitly documented under the corrected A0030 target rule:
- wave 34, target October 2023: 17 November 2023;
- wave 35, target November 2023: 19 December 2023;
- wave 36, target December 2023: 17 January 2024;
- wave 46, target October 2024: 19 November 2024;
- wave 47, target November 2024: 18 December 2024;
- wave 48, target December 2024: 17 January 2025.

Thus six monthly CES candidate origins have a documented strict temporal ordering: the public Q4 CES microdata release date precedes the first full HICP target release date. Their mapping to the corresponding Q4 monthly waves is consistent with the A0030 month labels, but the historical file contents have not been opened to confirm that each wave and C1152 field is present. The evidence and mapping are stored in `config/ces_known_release_origins.json`. A contract test verifies the A0030 reference-month-plus-12 target rule and the exact information lead days.

**Current count: 6 documented candidate origins passing the date-ordering check out of 51 calendared waves.** The interval from CES microdata publication to the first full HICP target publication is 283–346 calendar days across these six origins. This is the information lead available to a forecaster after the relevant quarterly CES file became public. This is a minimum evidence count, not the final sample size. Exact microdata release dates and vintage contents remain unverified for the other 45 waves; the file-level presence of C1152 in the six candidate waves is also not yet verified. No date is imputed from the usual quarterly cadence.

Official evidence:
- ECB Q4 2022 release: https://www.ecb.europa.eu/press/pr/date/2023/html/ecb.pr230207~c1d632f643.en.html
- ECB Q4 2023 release: https://www.ecb.europa.eu/press/pr/date/2024/html/ecb.pr240206~3fecc82626.en.html
- Eurostat October 2023 target release: https://ec.europa.eu/eurostat/documents/2995521/17766951/2-31102023-AP-EN.pdf
- Eurostat November 2023 target release: https://ec.europa.eu/eurostat/documents/2995521/18005473/2-30112023-AP-EN.pdf
- Eurostat December 2023 target release: https://ec.europa.eu/eurostat/documents/2995521/18261481/2-05012024-AP-EN.pdf
- Eurostat October 2024 target release: https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-31102024-ap
- Eurostat November 2024 target release: https://ec.europa.eu/eurostat/en/web/products-euro-indicators/w/2-29112024-ap
- Eurostat December 2024 target release: https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-07012025-ap

## 3. HICP target values: use first-released data, not only the current revised series

The existing extraction uses `prc_hicp_minr`, the current HICP series. It is suitable for a latest-vintage descriptive series, but it does not by itself recreate the value available at the first publication date.

Eurostat documents a dedicated first-released dataset:
- `prc_hicp_fpd`: ECOICOP version 2 first-released data, including the annual rate of change;
- `prc_hicp_fp`: legacy ECOICOP version 1 first-published data, now frozen/replaced.

The official metadata says first-released data preserve the observations as released on the official publication dates. It also notes the ECOICOP version 2 coverage starts in January 2024, while the older classification has first-published coverage back to 1996. Thus, for the current target calendar:
- target months July–December 2023 (waves 31–36) require the legacy first-published series;
- target months January 2024–November 2026 (waves 37–71) can use `prc_hicp_fpd` with ECOICOP v2 filters;
- the two classification versions must not be silently concatenated without a documented harmonisation/bridge decision.

The new script `scripts/fetch_eurostat_hicp_first_release.py` extracts France all-items annual HICP rates from `prc_hicp_fpd` for January 2024–November 2026, explicitly selecting `release=FIN` (the full/final monthly publication, not the euro-area flash estimate), preserving Eurostat status flags and writing a SHA-256 provenance manifest. Filters: `freq=M`, `unit=RCH_A`, `coicop18=TOTAL`, `release=FIN`, `geo=FR`. It is deliberately separate from the current-vintage extractor.

A documented technical caveat: Eurostat reports that the first-released January 2026 data published on 25 February 2026 were technically corrected on 3 March 2026. This exception must be retained in the provenance record; “first released” does not guarantee that the stored first-release dataset was never technically corrected.

### 3.1 Legacy series and classification overlap check

The legacy extractor `scripts/fetch_eurostat_hicp_legacy_first_release.py` retrieved the ECOICOP1 first-published France all-items annual rates for 2023-07 through 2025-12 (30/30 non-missing values), using `prc_hicp_fp` and `release=FIN`.

A reproducible comparison script, `scripts/compare_hicp_first_release_versions.py`, compared the 24-month overlap (2024-01 through 2025-12) between ECOICOP1 and ECOICOP2 first-release series:
- 24 overlapping months;
- 24 exact matches at the published one-decimal precision;
- mean absolute difference: 0.0 percentage point;
- maximum absolute difference: 0.0 percentage point.

This is strong evidence that the two first-release series align over the overlap at the published precision. It is not, by itself, proof that every aspect of the classifications or methods is equivalent. The six 2023 target months (2023-07 to 2023-12) can therefore be retained as a separate legacy segment, with the overlap diagnostic documented.

The corrected A0030-aligned first-release target coverage is 41 months: six ECOICOP1 months (2023-07 to 2023-12) and 35 ECOICOP2 months (2024-01 to 2026-11). The 24-month overlap (2024-01 to 2025-12) remains exactly equal at published precision.

A unified target file is generated by `scripts/build_ces_hicp_first_release_targets.py`. It validates the complete 41-month sequence and fails closed if any overlapping ECOICOP1/ECOICOP2 observation differs. The corrected workflow (run 53313197901) succeeded; its artifact includes the two source extracts, the bridge diagnostic, and `ces_hicp_first_release_targets.csv`. The unified CSV contains exactly 41 rows (6 ECOICOP1 + 35 ECOICOP2), from 2023-07 through 2026-11. SHA-256: `ffa378fbf7bb42ecaaf508c48eaf632867563ea0668df1918df8ea19283c663a`. Artifact: https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/53313197901/artifacts/18472490928. This supersedes the earlier 40-month extract that used fieldwork-end-plus-12 alignment.

**Extraction réalisée le 2 janvier 2027 :** l'extracteur a récupéré 35 observations mensuelles de 2024-01 à 2026-11, toutes non manquantes et sans drapeau d'observation dans le résultat. Le filtre `release=FIN` sélectionne la publication mensuelle complète/finale et exclut le flash estimate (`FLS`). SHA-256 du CSV : `a7ffd2b0ebab1ba95703b544e72c5112957fe483bc6142fb9cb02daff9e59cc9`. L'artefact GitHub Actions (30 jours) est disponible ici : https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/53311707634/artifacts/18471566626. Cette extraction est vérifiée techniquement ; elle ne fournit pas, à elle seule, la date de publication historique de chaque mois.

Official sources:
- https://ec.europa.eu/eurostat/databrowser/product/page/prc_hicp_fpd
- https://ec.europa.eu/eurostat/cache/metadata/en/prc_hicp_esms.htm
- https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_fp

## 4. HICP publication timing

Eurostat's HICP metadata states that full HICP data for the previous reference month are generally published around the middle of the following month, typically 15–18 days after the reference month. Exact publication dates are scheduled in the Euro indicators release calendar. The calendar is available online and can be filtered by month; the official calendar also specifies Europe/Luxembourg time.

For an exact historical forecast-origin audit, use the actual calendar/news-release date for each target month, not a generic “15th of next month” approximation. The first-released dataset supplies the first-released value, while the calendar/news release supplies the date it became public.

Eurostat's separate vintage database currently covers unemployment, industrial production and GDP; it does not list HICP among its three vintage series. The dedicated first-released HICP dataset is therefore the relevant source for the target values, with the noted technical correction caveat.

Official sources:
- https://ec.europa.eu/eurostat/cache/metadata/en/prc_hicp_esms.htm
- https://ec.europa.eu/eurostat/en/news/euro-indicators/release-calendar
- https://ec.europa.eu/eurostat/web/euro-indicators/information-data

## 5. Consequence for the Psychobusiness protocol

The primary target-month convention is the monthly A0030 reference month + 12 calendar months. The wave/date mapping is verified against the ECB's monthly A0030 table; fieldwork end dates are used for release-timing documentation, not for target-month assignment.

However, no genuine real-time CES–HICP origin count is claimed yet. A wave is admissible only if:
1. the CES predictor file containing that wave was publicly accessible by the forecast origin;
2. the HICP target's first-release date is strictly after that origin;
3. the target value is taken from the appropriate first-released HICP dataset;
4. the chosen classification and any 2026 methodological break are handled consistently.

The empirical execution status remains blocked until the ECB historical release date/content evidence is obtained and the first-release HICP extract is inspected. No CES microdata were downloaded, opened or processed for this audit. No confirmatory WPIV/CES analysis or configuration was changed.
