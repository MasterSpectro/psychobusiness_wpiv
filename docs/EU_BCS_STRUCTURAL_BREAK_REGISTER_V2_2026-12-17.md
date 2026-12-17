# European Commission BCS — structural-break register V2

**Source vintage:** six official DG ECFIN ZIP packages downloaded 17 December 2026; full INFO/INDEX sheet extraction from workflow run 50006356402.  
**Status:** documentary register based on official release notes; series-level mapping and sensitivity flags remain to be implemented.  
**Principle:** distinguish revisions to total balances, revisions to disaggregated category balances, revisions to answer shares, backcasts, level shifts, model-estimated gaps and raw observations. They are not interchangeable.

## 1. High-priority events affecting consumer totals, CUI and demographic detail

| Date | Country / scope | Officially documented event | Which data are affected | Required treatment |
|---|---|---|---|---|
| Nov 2026 | Estonia | Survey results resumed after temporary suspension. Historical series before May 2026 were level-shifted for consumer Q11 and Q21/CUI. | Total consumer balances and CUI; consumer category/subsector and detailed answer-share series were not consistently restored and may break in May 2026. | Flag adjusted total/Q21 series; exclude or separately model disaggregated Estonian series across May 2026. Preserve original vintage where obtainable. |
| Oct 2026 | Croatia | Structural change in consumer data collection in May 2026; historical values before May 2026 revised to correct possible level shift. | Adjustments carried out at the disaggregated answer-share level underlying total balances; EU/EA aggregates also affected. | Record revision vintage and break date; compare old/new vintages if obtainable. |
| May 2026 | Poland | New consumer survey provider. Data back to Jan 2018 replaced by new-provider data. Balances before 2018 level-shifted; underlying answer shares were not shifted. | Total and consumer-category balances; answer shares may break in Jan 2018. Original Jan 2018–Apr 2026 data available on request. | Treat balances and answer shares differently; do not reconstruct a continuous share history without a break flag. |
| Dec 2025 | Spain | Consumer survey resumed with new data from May 2025; seven missing months (Oct 2024–Apr 2025) reconstructed econometrically. All monthly and quarterly balances restored. All Spanish series except Q3 and Q7 level-shifted before May 2025. | Total monthly/quarterly balances and Q21/CUI; consumer categories and detailed answer shares were not consistently restored and show a break in May 2025. | Flag observed / estimated / level-shifted values separately. Do not treat Oct 2024–Apr 2025 as observed. Exclude or separately test disaggregated Spain after Sep 2024. |
| Apr 2024 | Romania | Consumer survey results resumed; total monthly and quarterly balances restored using new data from May 2023 and econometric techniques. This corrected a malfunctioning level correction in place since Apr/May 2020; EU confidence indicator rose by about 1.5 points from May 2020. | Total consumer balances restored; disaggregated categories and answer shares were not consistently restored. | Flag reconstructed total balances; do not assume category/answer-share continuity. Romania's CUI series begins May 2023. |
| Mar 2024 | Croatia | Inverted responses corrected for income quartiles RE1–RE4. | CUI/income-quartile disaggregation. | Verify sign orientation and preserve corrected vintage; do not mix pre-correction and post-correction values. |
| Jul 2024 | All consumer surveys | Monthly Q10 and quarterly Q10/Q13 withdrawn from dissemination. | Q10 (good moment to save) and Q13 (car purchase likelihood) discontinued. | Treat as historical-only items; do not impute them into the current monthly/quarterly cube. |
| Jun 2013 | Italy | ISTAT introduced methodological improvements in sampling and survey techniques that may affect comparability with earlier months. | Italian consumer survey series. | Flag a potential break; test sensitivity around the implementation date and seek overlap documentation. |\n| Mar 2021 | Slovenia | Collection method changed in Jan 2016; series most affected (Q6, Q9, Q11) backcast through Dec 2015. | Total balances. | Distinguish backcast values from direct observations; test sensitivity excluding the backcast period. |
| Jan 2021 | Italy | Consumer survey weighting scheme revised; all historical Italian consumer series recalculated; EU/EA weights updated. | All historical Italian consumer series and aggregates. | Preserve vintage and include a revision flag; compare model results across vintages if possible. |
| Nov 2020 | Sweden | Structural change in consumer data collection. Historical total consumer balances were revised for level shift; disaggregated categories and answer shares were not revised and may break. | Total consumer balances versus disaggregated data. | Use separate continuity flags for total and category/share series; do not infer that corrected totals imply corrected subgroups. |
| Apr 2020 | Multiple countries | COVID-19 restrictions changed survey collection modes: CATI in Croatia, Latvia, Slovakia and Türkiye; CAWI in Hungary and Poland; mixed CAWI/CATI in Bulgaria and Lithuania. Romania's consumer survey temporarily stopped. | Consumer response mode and missingness. | Add mode-change indicators; test sensitivity around Apr 2020; model Romania interruption separately. |
| May 2019 | Germany and Finland | Structural change in collection. Historical total consumer balances revised for level shift; disaggregated categories and answer shares were not revised and may break. Austria also changed partner institute. | Total balances, subgroups and EU/EA aggregates. | Flag total and disaggregated series separately; request overlap data if available. |
| Jan 2019 | All aggregates | Consumer Confidence Indicator composition revised. | CCI only; component question balances remain distinct series. | Do not splice old/new CCI definitions without a definition-vintage flag. |
| Aug 2017 | Netherlands | Consumer survey design revised; historical series backcast to limit structural break. | Historical Dutch consumer series. | Flag backcast period; sensitivity excluding pre-revision period. |
| May 2016 | Consumer occupation categories | Respondent-occupation breakdown revised; categories PR0–PR9 discontinued until further notice. | Consumer demographic series by occupation. | Treat PR0–PR9 as a discontinued category system; do not map them to later occupation codes without an official crosswalk. |
| Nov 2015 | Portugal | New consumer sample; old and new samples overlapped Nov 2014–Oct 2015 and historical series were backcast. | Portuguese consumer totals and categories. | Flag the overlap/backcast; test break sensitivity around Nov 2015. |
| May 2015 | Türkiye and Serbia | Partner institutes changed; potential break in survey series. | Country-level survey series and possibly aggregate ESI. | Flag provider change; inspect country-specific continuity and overlap. |
| May 2011 | Spain | Partner institute changed for consumers (and services/retail). | Spanish consumer series and EU/EA aggregates. | Flag a possible break; check series-specific documentation and overlap. |
| May 2008 | Greece, Spain and Cyprus | Partner institutes changed; Ireland's survey temporarily discontinued. | Country consumer series and missingness. | Flag provider changes and Ireland's discontinuation. |
| Sep 1997 | Portugal | Change of institute; consumer data before Sep 1997 are explicitly stated as not directly comparable with later series. | Portuguese consumer history. | Treat pre-Sep-1997 as a separate regime or exclude from primary continuous-series models. |

## 2. Additional historical revisions and aggregate-composition changes

- **Dec 2005 — Italy Q12:** responses for question 12 over 1985–2005 were found inverted (plus/minus) and corrected; EU/EA aggregates were recomputed. Verify direction and use corrected vintage only.
- **May 2008 — Portugal panel:** Portuguese consumer data from Sep 1997 to May 2009 were revised to account for a panel change in May 2008.
- **Jun 2009 — Q7:** official notes state that results for question 7 are not seasonally adjusted. Confirm this at the series level; do not infer SA status from adjacent questions.
- **Apr 2022 — seasonal adjustment:** change in seasonal-adjustment method; all seasonally adjusted survey results were revised. SA series require a vintage/method flag; NSA is a distinct series, not a fallback.
- **Annual revisions:** every January from 2007, the weighting scheme used for composite indicators and long-term averages is revised, which can cause small revisions to historical values.
- **Jan 2026:** Bulgaria included in the euro-area aggregate for the first time; historical values and country weights revised.\n- **Jul 2013:** Croatia included in the EU aggregate; historical aggregate values and country weights revised.\n- **Jan 2006:** Malta country series became available.\n- **Sep 2006 / Sep 2005:** EU/euro-area country weights were updated and aggregate historical series recomputed.\n- **May 2005:** Luxembourg series became available in seasonally adjusted form.\n- **Jan 2005:** published series precision was changed to one decimal (not displayed in the workbook).\n- **Sep 2004:** seasonal adjustment became available for Cyprus, Latvia, Lithuania, Poland, Slovakia, Bulgaria and Romania.
- **Jan 2023:** Croatia included in the euro-area aggregate; historical values and weights revised.
- **Jan 2019:** Ireland included in the EU aggregates; historical values and weights revised.
- **Jan 2015 / Jan 2014:** Lithuania / Latvia entered the euro-area aggregate; membership and weights changed.
- **Jan 2009 / Jan 2008 / Jan 2007:** Slovakia, Cyprus/Malta, and Bulgaria/Romania/Slovenia respectively entered the relevant euro-area/EU aggregates; historical aggregate values were revised.
- **May 2004:** EU aggregate composition changed with new Member States.

These aggregate-composition changes matter for EU/EA historical balances and CCI. A country panel should use national series; aggregate series should be treated as official historical aggregates with their own changing composition and weights.

## 3. CUI-specific cautions

The separate uncertainty package contains:
- consumer-specific Q21/CUI in the CONSUMER sheet (e.g. `CONS.EU.TOT.UNC.B.M`);
- cross-sector EUI composites in the AGGREGATE sheet (e.g. `EU.UNC`, `EA.UNC`);
- sector-specific uncertainty indicators for industry, services, retail and building.

CUI and EUI are not interchangeable. The CUI series are NSA in the standard uncertainty package. The CUI country coverage audit records first/last observations and internal missing months. The Spanish CUI has substantial internal gaps and a documented restoration episode; the Estonian CUI was level-shifted before May 2026; Croatian income-quartile CUI values were corrected in March 2024.

## 4. Consequences for Psychobusiness estimation

1. Maintain separate data-status fields: `observed`, `backcast`, `imputed`, `level_shifted`, `revised_vintage`, `mode_changed`, `not_restored_disaggregation`.
2. Maintain separate break flags for total balances, CUI, demographic category balances and answer shares.
3. Do not assume that a corrected total series implies corrected subgroup or response-share series.
4. For country-level panel models, prefer the longest common observed window only after internal gaps and break flags are checked.
5. For EU/EA aggregate models, explicitly record the aggregate composition, weight vintage and CCI definition.
6. Use primary estimates on the most defensible continuity window; run sensitivity analyses excluding or segmenting each major break/restoration span.
7. Do not use backcast or imputed months as if they were directly observed survey responses.
8. Preserve original vintages and checksums; a new release may revise historical observations.

## 5. Sources

- Official DG ECFIN BCS ZIP package INFO/INDEX sheets, six-package inventory run 50006356402 (17 December 2026).
- DG ECFIN, *Restoration of consistent CONS series for ES 2025* (Spain provider/mode change and missing-period reconstruction): https://economy-finance.ec.europa.eu/document/download/89d26b00-ab6c-440a-87dd-879ae120fa3a_en?filename=Restoration+of+consistent+CONS+series+for+ES+2025.pdf
- DG ECFIN BCS time-series download and methodological page: https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/download-business-and-consumer-survey-data/time-series_en
