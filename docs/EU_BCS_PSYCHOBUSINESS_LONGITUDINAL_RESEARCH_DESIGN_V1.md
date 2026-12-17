# Psychobusiness — European Commission BCS research design (V1)

**Status:** source qualification, aggregate-data acquisition and initial coverage/break audits completed; no respondent-level BCS microdata are available in this workstream, and no confirmatory explanatory or predictive model has yet been estimated.  
**Branch:** `research/eu-bcs-longitudinal-psychology-v1`  
**Parent:** EHCVM documentary work, PR #47 (not merged).

## 1. Source identity: do not confuse the two CES programmes

This workstream concerns the **European Commission Joint Harmonised EU Programme of Business and Consumer Surveys (BCS)**, specifically its consumer survey. It is distinct from the **ECB Consumer Expectations Survey (ECB CES)**.

The BCS programme was launched in 1961; the consumer component was introduced in 1972. The current programme covers 27 EU Member States and five candidate countries (Albania, Montenegro, North Macedonia, Serbia and Türkiye). Five harmonised surveys are conducted monthly, including the consumer survey. The Commission's March 2026 User Guide reports a nominal EU consumer sample of about 32,810 respondents per month. These programme dates do **not** imply that every country-question series is continuously available since 1972. Eurostat metadata states that BCS data are generally disseminated from **1985**, with shorter histories for some countries and surveys. The actual consumer-series start dates, gaps, breaks and category availability must still be audited per country and variable; the analytical period cannot be inferred from the programme's founding dates.

The ECB CES, by contrast, is an individual-level monthly panel launched in 2020. It remains the appropriate source for linked individual expectations and within-person dynamics. The BCS provides the long-run European historical dimension.

## 1A. Verified Eurostat dissemination dataset — primary monthly backbone

Eurostat exposes the Commission's consumer survey results as dataset **ei_bsco_m**, *Consumers confidence indicator and survey results — monthly data*. At the latest metadata snapshot checked on 17 December 2026, the dataset reports:
- overall time coverage **1980-01 to 2026-11**;
- 35 reporting geographies;
- 12 indicator positions;
- 318,342 cells;
- source institution: European Commission, DG ECFIN;
- latest update: 27 November 2026.

This is a stronger concrete starting point for the monthly historical backbone than relying only on the programme launch date or a generic BCS start date. The reported 1980-01 to 2026-11 interval is the dataset-wide envelope, **not** proof that every country × indicator × seasonal-adjustment series has observations over that entire interval. The coverage matrix must be computed at the series key level.

The companion quarterly dataset **ei_bsco_q** reports 1990-Q1 to 2026-Q4 and 15,814 cells at the same metadata snapshot. It is a complementary source for quarterly consumer questions, not a monthly panel and not a reason to interpolate quarterly questions into monthly observations.

Recommended source hierarchy:
1. **Eurostat ei_bsco_m** as the first machine-readable monthly aggregate panel.
2. **Eurostat ei_bsco_q** for quarterly consumer items only.
3. **DG ECFIN ZIP packages** for category breakdowns, quantitative/qualitative inflation detail and answer-share validation.
4. **DG ECFIN new BCS browser / SDMX metadata** for structural metadata and alternative reproducible extractions.

The Eurostat Statistics API exposes dataset data through REST and JSON-stat 2.0; Eurostat's newer SDMX 3.0 API supports full or filtered dataset extraction and TSV/SDMX-CSV/JSON-stat formats. Full-dataset extractions may take several minutes, so acquisition should record the exact query and retrieval timestamp and use asynchronous extraction where appropriate.

Official endpoints:
- Monthly dataset: https://ec.europa.eu/eurostat/databrowser/view/ei_bsco_m/default/table?lang=en
- Quarterly dataset: https://ec.europa.eu/eurostat/databrowser/view/ei_bsco_q/default/table?lang=en
- Statistics API guide: https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-getting-started/api
- SDMX 3.0 guide: https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-getting-started

## 1C. Observed country and indicator coverage from the first Eurostat extraction

The first downloaded and flattened Eurostat extraction contains 318,342 monthly observations. Indicator-level first/last dates across the 35 published geographies are:
- 1980-01 to 2026-11: Q1–Q8, Q11 and Q12 components (exact codes and labels are in the coverage-audit document).
- 1985-01 to 2026-11: Q9 major-purchase intentions and the composite consumer confidence indicator.
- The earliest national series is Italy (1980-01 for several components); the 1980 start is not a general all-country start.
- The first observed month across all indicators varies by country from 1980-01 (Italy) to 2016-05 (Albania).
- The common date envelope for all 27 EU Member States begins in 2005-05; the common envelope for all 32 national entities begins in 2016-05. These are overlap windows, not yet certified gap-free balanced panels.

The exact Eurostat code-to-question mapping is:
- Q1/BS-FS-LY; Q2/BS-FS-NY; Q3/BS-GES-LY; Q4/BS-GES-NY;
- Q5/BS-PT-LY; Q6/BS-PT-NY; Q7/BS-UE-NY;
- Q8/BS-MP-PR; Q9/BS-MP-NY;
- Q11/BS-SV-NY; Q12/BS-SFSH;
- composite CCI/BS-CSMCI.

The current monthly cube has no Q10 indicator position and no Q21/CUI position. Its quarterly companion has only Q14 (home purchase/build intention) and Q15 (home improvements); Q13 is absent from the current cube. See `docs/EUROSTAT_EI_BSCO_INITIAL_COVERAGE_AUDIT_2026-12-17.md` for the country table and observed coverage details.

## 1B. Indicator-level limitation: Q21/CUI is not in the Eurostat ei_bsco_m cube

The downloaded Eurostat monthly cube contains 12 indicator codes: 11 consumer survey items plus the Consumer Confidence Indicator (CCI). Its 11 survey-item codes map to the core domains: household financial situation (past/future), general economic situation (past/future), price trends (past/future), unemployment expectations, purchase climate, major-purchase intentions, saving intentions and current household financial position.

**The consumer uncertainty question Q21/CUI is not one of these 12 indicator codes.** Therefore the Eurostat monthly cube cannot, by itself, supply the Q21 uncertainty predictor. Q21/CUI is available in the separate DG ECFIN **Uncertainty indicators** package, in a dedicated CONSUMER sheet with codes such as `CONS.EU.TOT.UNC.B.M` and `CONS.FR.TOT.UNC.B.M`. The standard package is NSA. The all-sector EUI is in a separate AGGREGATE sheet; keep it distinct from the consumer-specific CUI. The first extraction finds EU/EA CUI from 2019-04, national series from 2019 onward in pilot countries and mostly from May 2021; Romania starts in May 2023. The common national date envelope is May 2023–November 2026 (or May 2021 excluding Romania), but several country series have substantial internal gaps. See `docs/EU_BCS_CUI_INITIAL_COVERAGE_AUDIT_2026-12-17.md`.

The standard Eurostat monthly cube also does not include the suppressed consumer Q10 item in its 12 current indicator positions. Historical Q10 material is separately archived by DG ECFIN through June 2024. It should be treated as a discontinued historical variable, not assumed to be part of the continuous current monthly panel.

This separation creates four distinct data modules:
1. Long-run monthly consumer core from ei_bsco_m.
2. Quarterly housing and home-improvement intentions from ei_bsco_q.
3. Consumer Q21/CUI from the separate DG ECFIN uncertainty package.
4. Quantitative inflation expectation distributions and demographic detail from the consumer inflation ZIP package.

## 2. Access levels and critical limitation

Three data layers must be kept distinct:

1. **Public BCS time series:** country/month/indicator or response-category aggregates, including balances, confidence indicators, uncertainty indicators and demographic breakdowns. This is the default reproducible public-data route.
2. **National/category detail:** some detailed response distributions and breakdowns by income, occupation, working regime, education, age and sex are published. These are still aggregate cells, not respondent-level records.
3. **Respondent-level consumer records:** DG ECFIN states that it receives anonymised individual-level consumer survey results. This statement does not establish that researchers can freely download or reuse those records. The BCS User Guide also says data collected remain the property of national institutes, while the Commission acquires a parallel right of free use. Access conditions must therefore be confirmed with DG ECFIN and/or the relevant national partner institutes before any microdata design is promised.

**Hard rule:** do not label public BCS aggregate series as individual microdata, and do not infer respondent-level transitions or individual psychological traits from country-level balances.

## 3. Candidate psychological/economic constructs in the harmonised consumer questionnaire

The March 2026 User Guide identifies the following harmonised monthly items:

| Item | Construct / question domain | Psychobusiness use | Main caution |
|---|---|---|---|
| Q1 | Retrospective household financial situation, past 12 months | Perceived financial trajectory | Ordinal perception, not actual income |
| Q2 | Expected household financial situation, next 12 months | Household financial expectations / optimism | Expectation, not realised outcome |
| Q3 | Retrospective general economic situation | Macro perception | Aggregate context, not personal welfare |
| Q4 | Expected general economic situation | Macro expectations | May be influenced by common news |
| Q5 / Q51 | Perceived consumer-price change; numeric estimate where routed | Inflation perception and possible perception error | Quantitative perceived/expected price-change questions have been included since 2003; questionnaire routing and units require exact data dictionary |
| Q6 / Q61 | Expected consumer-price development; numeric estimate where routed | Inflation expectations | Quantitative perceived/expected price-change questions have been included since 2003; qualitative and numeric versions are not interchangeable |
| Q7 | Expected unemployment development | Labour-market expectations / insecurity | Country-level labour outcomes needed for validation |
| Q8 | Whether it is a good time for major purchases | Purchase climate / confidence | Normative judgement |
| Q9 | Expected spending on major purchases | Consumption intentions | Intention is not expenditure |
| Q10 | Whether it is a good moment to save | Saving climate | Question marked suppressed since July 2024 |
| Q11 | Likelihood of saving in next 12 months | Saving intention | Intention is not realised saving |
| Q12 | Current household financial position (saving, making ends meet, drawing savings, debt) | Financial strain / buffer position | Ordinal categorical indicator, not a validated latent scale |
| Q21 | Ease/difficulty of predicting future household financial situation | Subjective uncertainty / perceived predictability | Harmonised Q21 introduced in May 2021 (some pilot observations earlier). The question asks whether the household's future financial situation is easy, moderately easy, moderately difficult or difficult to predict (plus don't know). Its balance uses the reverse sign convention: difficult/negative shares minus easy/positive shares; a higher balance means greater perceived uncertainty. The standard DG ECFIN uncertainty package is NSA, but country-specific restored series may have their own SA treatment; verify this per series rather than assuming one global status. The all-sector EUI is a distinct composite across five sectors, with consumers weighted 20%; it is not a consumer-only measure. Neither the CUI balance nor EUI composite is an individual probability distribution or entropy measure |

Quarterly questions include Q13 (car purchase likelihood; suppressed since July 2024), Q14 (home purchase/build intention), and Q15 (home improvement/renovation spending intention). The consumer survey has additional quarterly questions; their frequency must be preserved in the data model and must not be treated as monthly observations.

The questionnaire also includes respondent/household categories: household income quartile, occupation, working regime, education, age bands and sex. Their exact historical consistency and availability must be audited by country and period.

## 3A. Three temporal layers — avoid shortening the entire study to the newest item

The variables do not share one common historical start. The analysis must therefore be organised into nested temporal layers:

- **Layer A — long-run consumer core:** household financial situation, general economic situation, savings and major-purchase intentions. The BCS consumer survey began in 1972, but Eurostat says BCS dissemination generally starts in 1985; each country's observed first month still governs. This layer is the basis for long-horizon historical and cycle analysis.
- **Layer B — inflation perceptions/expectations:** quantitative consumer-price questions have been asked since 2003, alongside qualitative price-perception and price-expectation questions. Analyse this as a shorter historical extension, not as if it existed in the 1980s/1990s.
- **Layer C — subjective uncertainty/predictability:** the harmonised Q21 question became compulsory in May 2021. A pilot phase existed in spring/summer 2019 in some partner countries. The Commission's longer EU/EA EUI history before May 2021 is model-extended from partial pilot-country observations. The consumer-specific Q21/CUI series should be treated as a newer series, with EU/EA aggregate history from April 2019, pilot-country observations from 2019–2020, and most national series from May 2021; actual first observations and internal gaps must be audited country by country. Romania starts only in May 2023. This layer supports recent-period analysis; estimated aggregate pre-history must be separated from observed country-level Q21 responses.

**Design implication:** do not require Q21 to be present in the long-run model sample. Estimate a long-run core benchmark on Layer A, an inflation-augmented benchmark on Layer B, and an uncertainty-augmented benchmark on Layer C. Compare each augmented model with its own same-period baseline using identical forecast origins. Report the change in sample window alongside any gain in predictive performance. This prevents a misleading comparison in which the apparent value of psychology is confounded with the shorter period or different macroeconomic regimes.

## 4. Proposed scientific questions

**RQ1 — Explanatory association.** Do household financial expectations (Q2), macroeconomic expectations (Q4), inflation perceptions/expectations (Q5/Q51/Q6/Q61), unemployment expectations (Q7), saving conditions (Q10–Q12) and subjective uncertainty (Q21) co-move with subsequent changes in household consumption intentions (Q8/Q9) and saving intentions (Q11), conditional on macroeconomic controls?

**RQ2 — Incremental prediction.** Do psychological/perceptual variables improve genuine out-of-sample forecasts of future aggregate consumer balances beyond autoregressive and macroeconomic reference models?

**RQ3 — Heterogeneity.** Are the associations and predictive contributions different across published income, age, education, occupation and sex categories, where those series are available and sufficiently comparable?

**RQ4 — Uncertainty and disagreement.** Does Q21-based aggregate uncertainty provide information beyond the level of optimism/pessimism? Can cross-category dispersion be measured from published category balances? This is between-group/category dispersion, not individual-level disagreement. Individual uncertainty and individual disagreement require microdata.

**RQ5 — Long-run regime sensitivity.** Are relationships stable across inflationary episodes, recessions, policy regimes and major survey/methodology changes? Breaks must be modelled or excluded, not silently bridged.

## 5. Estimands and levels of inference

The public BCS analysis is a **country-month aggregate panel/time-series design**. Its unit is country × month × published category (where applicable), not respondent.

- **Explanatory estimand:** conditional association between lagged/current expectation or uncertainty balances and a future target balance, with country and calendar controls where identified.
- **Predictive estimand:** paired difference in out-of-sample forecast loss between a pre-specified reference model and an augmented Psychobusiness model, evaluated on identical country-month forecast origins.
- **Heterogeneity estimand:** difference in predictive/explanatory patterns across published demographic aggregates; ecological interpretation only.
- **Not identified from aggregates:** individual-level causal mechanisms, individual fixed effects, respondent transitions, individual subjective uncertainty distributions, or the claim that a person's expectation caused their spending.

No causal language is permitted without a separate identification strategy and defensible exogenous variation.

## 6. Baseline and augmented model ladder

For each target series (initial candidates: Q9 purchase-spending intention, Q11 saving likelihood, Q2 household financial expectations):

- **M0 — Naive:** last observation / seasonal naive comparator.
- **M1 — Dynamic baseline:** autoregressive lags of the target, country-specific where the history permits.
- **M2 — Macro baseline:** M1 plus pre-specified objective macro controls (HICP inflation, unemployment, real consumption/retail sales, income or GDP where appropriate and available).
- **M3 — Psychobusiness:** M2 plus harmonised subjective expectations/perceptions and Q21 uncertainty.
- **M4 — Robustness:** parsimonious variants, alternative lags, alternative seasonal treatment and country-specific specifications.

The same forecast origins, target observations, horizons and evaluation metrics must be used across models. Primary metrics: MAE; secondary: RMSE and directional accuracy. Report country-level and pooled results; do not let large countries silently dominate. Pooling weights must be pre-specified (equal country weight as a transparent primary summary; population/sample weights as sensitivity analyses).

### Documented restoration case: Spain (December 2025)

DG ECFIN's methodological note on Spain documents a major comparability episode: the previous Spanish consumer-survey provider withdrew in October 2024; a new provider began collecting data in May 2025 after a seven-month gap. The new provider used a web platform, whereas the previous provider used landline/mobile telephone interviews. DG ECFIN reconstructed consistent balances for monthly Q1–Q12 and Q21 and quarterly Q14–Q15, estimated the missing period, compared new and old provider data over the overlap, and applied level shifts where the difference exceeded one standard predictive error. The note explicitly states that true data cannot be generated for the missing period.

**Protocol consequence:** observations created by backcasting or restoration must carry a separate status flag (observed / model-estimated / level-shifted / newly collected). For Spain, do not treat October 2024–April 2025 as observed survey responses. Evaluate models with and without the affected restored span, and retain the Commission's restored series as a distinct vintage. The same audit must be applied to other countries using their own INFO notes and restoration documents. The preliminary event register is maintained in `docs/EU_BCS_STRUCTURAL_BREAK_REGISTER_V2_2026-12-17.md` and will be expanded after full INFO/INDEX extraction.

## 7. Temporal validation and structural breaks

Random train/test splits are invalid for the principal forecasting exercise. Use expanding-window or rolling-origin evaluation, with a minimum training history established before seeing test results. Forecast horizons should be 1, 3, 6 and 12 months where data support them.

Before estimation:
- audit first/last non-missing month for every country-question-category series;
- enumerate missing months, duplicate keys, revisions and publication vintages where available;
- identify questionnaire wording changes, suppressed questions, country entry/exit, national sampling changes, mode changes, weighting changes and seasonal-adjustment revisions;
- create a break register and country-specific continuity flags;
- distinguish seasonally adjusted (SA) and not seasonally adjusted (NSA) series; never mix them in one model without an explicit transformation;
- preserve original published series and derived transformations separately.

The programme's 1961 start and the consumer survey's 1972 start are historical programme facts, not a guarantee of comparable 1961/1972-to-present data for every variable/country. The quantitative consumer-price questions date from 2003, while the harmonised uncertainty question dates from May 2021. The Commission's EUI extension before May 2021 uses partial pilot-country observations and forward-/backward-looking estimation to create longer aggregate series; the extended portion must be flagged separately from directly observed monthly responses. The standard uncertainty package is NSA. DG ECFIN's Spain restoration note also reports seasonal adjustment after reconstruction; any such SA restored series must be kept separate from the standard NSA archive. The consumer Q21/CUI balance uses the reverse sign convention, with larger values indicating more difficulty predicting the future. The cross-sectoral EUI weights consumers at 20% and is not a household-only uncertainty measure. The actual analysis window is the intersection (or explicitly modelled unbalanced panel) of verified series. For planning purposes, 1985 is a metadata-level general dissemination reference, not a substitute for the observed first date in each downloaded consumer series.

## 8. Country and sample comparability

The Commission harmonises questionnaires and timing, but national partner institutes retain responsibility for sampling frames and fieldwork methods. The User Guide notes that some national consumer surveys use quota sampling; in those cases, population inference is not justified in the same way as for probability samples. Each country requires a metadata audit covering sampling method, sample size, response mode, weighting, population coverage, questionnaire language and changes over time.

Primary cross-country set should be selected only after the metadata and continuity audit. A balanced panel is useful for comparability but may discard substantial history; therefore report both:
- a pre-specified balanced-country robustness panel; and
- the widest defensible unbalanced panel, with explicit country-period coverage.

## 9. Data acquisition and reproducibility plan

Official sources:
- BCS time series and new data browser: https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/download-business-and-consumer-survey-data/time-series_en
- BCS methodology, national questionnaires and partner-institute metadata: https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/methodology-business-and-consumer-surveys_en
- March 2026 User Guide: https://economy-finance.ec.europa.eu/document/download/426aefda-4888-42e7-ac02-1ac85f979b3d_en?filename=bcs_user_guide_Mar_26.pdf
- Eurostat BCS metadata: https://ec.europa.eu/eurostat/cache/metadata/EN/ei_bcs_esms.htm

The new browser advertises XLSX, TSV, SDMX-CSV, structural SDMX metadata and API access; it is described as being in a testing phase while the existing ZIP/Excel dissemination remains operational. The implementation should prefer documented machine-readable downloads and preserve the exact retrieval date, query, metadata version and raw file checksum.

**First acquisition batch:** all-country monthly public consumer time series, both SA and NSA where supplied, with raw answer-category shares/balances and all published category breakdowns for Q1–Q12 and Q21. Do not initially download all business-sector series unless a pre-specified research question requires them.

## 9A. Official composite and demographic category definitions

The DG ECFIN workbook INDEX sheets provide an important measurement key:

- The Consumer Confidence Indicator (CCI / COF) is defined as `(Q1 + Q2 + Q4 + Q9) / 4`. It is a composite of four component balances, not an independent survey question. Do not use CCI and all four components together as if they were independent psychological predictors. A forecast of CCI from its own components is partly mechanical and must not be presented as evidence of incremental psychological prediction.
- Q5 and Q6 qualitative price-perception/expectation items use six answer categories (including “don't know”); the published balance formula is `PP + P/2 - M/2 - MM`. Preserve the category shares and don't-know share separately when available. Do not silently assign “don't know” or the central category to a positive/negative side.
- Q51 and Q61 are separate quantitative inflation-perception/expectation summary statistics (mean, first quartile, median, third quartile) and must not be conflated with Q5/Q6 qualitative balances.

Official demographic/category dimensions in the consumer workbooks:
- `RE1–RE4`: household income quartiles.
- `ED1–ED3`: primary, secondary and further education.
- `AG1–AG4`: age bands 16–29, 30–49, 50–64 and 65+.
- `MAL/FEM`: male/female respondent categories.
- `PR0–PR9`: older occupation breakdown, discontinued in May 2016.
- `WO1–WO10`: replacement occupation groups from the newer occupation workbook, based on ISCO-08; WO1–WO5 are employed occupation groups, WO6 total employed, WO7 unemployed, WO8 retired/disabled/pension-related status, WO9 other occupations and WO10 total unemployed plus other occupations.
- `WR1/WR2`: full-time / part-time work regime.

The occupation categories PR and WO are not a directly interchangeable series. Do not construct a continuous occupation panel across May 2016 without an official crosswalk. The current WO occupation series begin in May 2016 monthly and July 2016 quarterly. These published category series are aggregate subgroup balances, not respondent-level microdata; all subgroup interpretations remain ecological.

## 10. Psychobusiness construct discipline

Do not combine Q1–Q12 and Q21 into one generic “psychological score” by default. They cover distinct constructs:
- subjective financial assessment;
- macroeconomic perception;
- expectations;
- inflation perception/expectations;
- purchase and saving intentions;
- current financial coping position;
- perceived predictability/uncertainty.

A composite latent construct requires a theory of measurement, item-level covariance data, reliability and measurement-invariance evidence. Published balances alone are insufficient for respondent-level factor analysis. At aggregate level, build transparent, separately named indices only where the aggregation is substantively justified and tested against the original components.

## 11. Relationship with ECB CES and Togo workstream

| Workstream | Best use | Unit | Main limitation |
|---|---|---|---|
| European Commission BCS | Long-run European consumer sentiment, expectations, uncertainty and aggregate forecasting | Country-month and category aggregates (public) | Ecological inference; variable start dates and methodological breaks |
| ECB CES | Individual expectations, subjective probability distributions, panel transitions and micro-level heterogeneity | Respondent-wave | Shorter history, launched 2020; access/usage conditions |
| Togo EHCVM / Afrobarometer / Global Findex | External-domain validation and African/Togo applicability, only when data/design are admissible | Survey-specific | Different constructs, waves and sampling designs |

Do not pool these sources into one respondent-level file. Use them for triangulation and external validity, with construct mappings stated explicitly. The Togo workstream remains valuable but is not forced into the European long-run design.

## 11A. Strategic role of Togo: staged transfer and prediction terrain

### Why the Togo workstream has not yet advanced to full empirical prediction

The Togo case has not been set aside for lack of scientific relevance. Its progression has been constrained by practical data conditions: restricted or incomplete access to some authorised microdata; incomplete access to certain sampling-design elements and technical documentation (including fully authenticated strata/variance information); gaps in historical continuity and harmonised repeated observations; and uncertainty around some variable definitions, modalities, identifiers and linkages. In EHCVM, for example, the available public catalogues and dictionaries permit a rigorous documentary design, but they do not by themselves authenticate every microdata join, response code, survey-design field or longitudinal match. The Afrobarometer Round 10 material similarly supports questionnaire and variable mapping, while some design identifiers and survey-design details still require confirmation from the data provider.

These are **data-access and data-readiness constraints**, not evidence that the Togolese case is unsuitable, nor proof that psychological and social variables have no explanatory or predictive value. The correct scientific response is to preserve the Togo protocol, document each unresolved dependency and avoid manufacturing continuity, identifiers, weights or observations.

### Staged empirical strategy

1. **Establish the framework on data-rich reference terrains.** Use the European BCS aggregate time series to test long-run country-level associations and forecasting; use ECB CES respondent-level panel data to test individual expectations, heterogeneity and within-person mechanisms. These are complementary tests at different levels of analysis, not interchangeable datasets.
2. **Demonstrate incremental value under strict benchmarks.** Compare Psychobusiness specifications with transparent economic and autoregressive baselines; evaluate out of sample, across multiple horizons and forecast origins; report calibration, uncertainty, stability, ablations and negative results. A framework is not “established” merely because it fits one dataset or one period.
3. **Freeze a transferable specification.** Document the constructs, measurement rules, required inputs, model parameters, uncertainty estimates, data-quality requirements and known domain limits. Separate general relationships from parameters specific to European institutions, currencies, welfare systems or survey instruments.
4. **Re-enter the Togo case as a transfer and local-adaptation study.** When authorised Togolese data and documentation become available, map local indicators to the validated constructs, assess measurement equivalence where possible, recalibrate parameters, and test whether European relationships transport to Togo. If measurement equivalence fails, redesign or replace the construct rather than forcing a false correspondence.
5. **Build a prospective Togolese prediction system.** Combine validated historical survey information with admissible local macroeconomic, household, labour-market, business and social indicators. Establish a Togo-specific baseline, a calibration period and a genuinely untouched temporal holdout. Only then produce forecasts, with explicit prediction intervals and model-risk warnings.

### What “Togo as a prediction terrain” means

The objective is not to import European coefficients and announce forecasts for Togo. It is to use the scientifically tested Psychobusiness architecture as a starting point for a **country-specific predictive model**. Togo becomes a test of external validity and adaptation, then a prospective forecasting environment. The model must demonstrate local predictive skill against Togo-specific economic baselines and naïve forecasts before it is used operationally.

The first Togolese targets should be chosen according to data quality and policy/business relevance, not convenience. Candidate targets may include household financial stress or perceived living-standard transitions, consumption/saving intentions, business confidence, employment expectations, and selected macroeconomic or welfare outcomes. Each target requires its own temporal frequency, population, observation unit and forecast horizon; they must not be combined into one generic “economic situation” score without a validated measurement model.

### Transferability gates

- **Construct comparability:** equivalent questions or defensible local proxies; translation and response-scale checks.
- **Population and institutional shift:** account for differences in income structure, informality, social protection, market access, monetary context and survey design.
- **Data readiness:** legal access, provenance, coverage, identifiers, weights, strata/PSU and missingness documented.
- **Local recalibration:** parameters and thresholds estimated on Togolese training data, without leakage from the evaluation period.
- **Incremental predictive value:** Psychobusiness beats local naïve and economic benchmarks on a locked temporal holdout, with uncertainty intervals.
- **Stability and usefulness:** robustness to shocks, missingness, structural breaks and plausible changes in measurement; forecast value must be assessed for a stated decision context.

**Strategic principle:** Europe is a reference environment for scientific establishment; Togo is a priority environment for external validation, local adaptation and prospective prediction. The order reflects data readiness, not a hierarchy of scientific importance. Failure to transfer is itself an important result and must be reported rather than concealed.

## 12. Pre-analysis gates

No empirical result may be reported until all gates pass:

1. Official source and licence/access conditions recorded.
2. Raw public files downloaded and checksummed; no invented or manually reconstructed values.
3. Country-question-category coverage matrix produced.
4. Data dictionary and response direction verified.
5. Questionnaire and metadata changes documented.
6. Country-specific sampling/weighting and representativeness caveats recorded.
7. SA/NSA and revision treatment fixed.
8. Outcomes, predictors, lags, horizons, forecast origins and metrics preregistered.
9. Temporal leakage tests and benchmark tests pass.
10. Results include negative/zero predictive gains and uncertainty intervals.

**Current evidence status:** documentary source qualification only. No empirical validation, predictive gain, causal effect or psychological construct validity is claimed.

## 13. Official methodological references

- European Commission, DG ECFIN. *The Joint Harmonised EU Programme of Business and Consumer Surveys — User Guide*, updated March 2026.
- European Commission, DG ECFIN. *Methodological Concepts* (BCS programme, sampling, confidentiality, balances and composite indicators).
- Eurostat. *Business and consumer surveys (ei_bcs)*, metadata and quality documentation.

