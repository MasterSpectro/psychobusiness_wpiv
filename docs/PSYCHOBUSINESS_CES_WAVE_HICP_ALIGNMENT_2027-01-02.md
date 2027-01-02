# CES–HICP calendar alignment audit (waves 31–81)

**Audit date:** 2 January 2027  
**Status:** calendar mapping completed; operational forecast origins remain unverified.

## 1. Source and coverage

The wave dates below are transcribed from the ECB *Consumer Expectations Survey – Microdata guide, 2026 (version 10)*, monthly variable A0030, pages 58–60. The guide defines the start and end dates of each survey round. This is metadata-only work: no respondent-level CES file was downloaded, opened, or processed.

Official source: [ECB CES microdata guide](https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf).

The calendar contains all 51 monthly waves from 31 through 81. The source says each wave opens on the first Thursday of the month and fieldwork generally closes on the Tuesday before the next wave opens, with possible exceptions. The table's actual date ranges, rather than a reconstructed weekday rule, are used as authoritative inputs.

## 2. Frozen target-month convention

To make the protocol operational and reproducible, this audit defines the HICP target month as:

> the calendar month containing the documented fieldwork end date, plus 12 calendar months.

This is a convention that must be frozen before examining model scores. It deliberately differs from simply adding 12 months to the wave's opening month. For example, wave 31 ran from 7 July to 3 August 2022; its target month under this rule is August 2023.

The target is the French all-items HICP annual rate of change from Eurostat `prc_hicp_minr`, with filters `freq=M`, `unit=RCH_A`, `coicop18=TOTAL`, `geo=FR`.

## 3. Coverage result

The currently extracted HICP series covers 1996-01 through 2026-11. Applying the convention above:

- 51 CES waves are calendared (waves 31–81).
- 40 corresponding target months fall within the extracted HICP coverage, from 2023-08 through 2026-11 (waves 31–70).
- 11 target months fall after the current HICP extract ends (waves 71–81), from 2026-12 through 2027-09.

**These 40 are target-months covered by the current extract, not 40 confirmed usable forecasts.** The count does not establish that the CES predictors were available before the target HICP observation, that the target vintage was available at the time, or that each wave contains sufficient valid French C1152 responses.

## 4. Critical availability limitation

The ECB states that CES microdata have been released quarterly since November 2022 and are typically updated in January, April, July and October. It also notes that the latest files and the cumulative background file can be amended, and older files can be replaced during larger revisions.

Sources:
- [ECB CES data and methodological information](https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html)
- [ECB CES FAQ, questions 8–9](https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/ecb.cesfaq.en.html)

The exact public release date of the specific microdata vintage containing each wave has not been reconstructed. Nor have archived historical CES microdata vintages been verified. Consequently:
- the actual forecast-origin date for each wave remains **UNVERIFIED**;
- the number of genuine real-time out-of-sample forecasts is **not yet calculable**;
- a backtest using the latest revised files must be described as **pseudo-out-of-sample**, not as a real-time historical forecasting exercise;
- no model estimate or performance result may be inferred from this calendar.

A genuine operational test requires archived release files or reliable dated release records showing that the predictors were accessible before the target observation became available. The Eurostat HICP vintage/revision history must also be assessed. A current revised HICP series paired with current revised CES files cannot recreate the information set that a forecaster actually possessed at each historical origin.

## 5. Next audit gates

Before any empirical run:
1. obtain the exact quarterly ECB release dates and file-version histories relevant to waves 31–81;
2. establish which waves were present in each released vintage, without moving individual CES files into public Git;
3. obtain authorised CES files only in a controlled research environment and audit valid C1152 responses, weights and exclusions;
4. determine first-publication HICP availability and revisions for each target month;
5. count origins for which all predictors were available strictly before the HICP target was published;
6. if historical vintages cannot be obtained, explicitly preregister the study as pseudo-out-of-sample and avoid claims of real-time forecasting.

No existing confirmatory WPIV/CES analysis or configuration is changed by this audit.
