# CES historical vintage recovery — documentary audit

**Audit date:** 2 January 2027  
**Project:** Psychobusiness  
**Status:** documentary work advanced; original historical microdata vintages not recovered; empirical execution remains blocked.

## 1. Purpose

This audit asks whether the original CES public-use files, as first released, can be recovered or authenticated for the six candidate forecast origins (monthly A0030 waves 34–36 and 46–48). It does not treat the currently downloadable files as historical vintages.

## 2. Official ECB page inspected

The current ECB page is:

https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html

The page states that regular CES microdata publication began in November 2022 and follows a quarterly release schedule. It exposes separate files for background, monthly and quarterly modules, with monthly/quarterly files split by year. The current page shows 23 October 2026 alongside the listed files.

Current file URLs exposed by that page include:

- Background: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_data_background.en.csv
- Monthly 2022: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_data_2022_monthly.en.csv
- Quarterly 2022: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_data_2022_quarterly.en.csv
- Monthly 2023: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_data_2023_monthly.en.csv
- Quarterly 2023: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_data_2023_quarterly.en.csv

These are current download endpoints, not evidence of the bytes or contents served in 2023 or 2024. The ECB FAQ Q9 says files are updated quarterly; the background file is always updated, and larger variable extensions can cause past-year files to be replaced. The current page therefore cannot by itself establish the historical release vintage.

## 3. Two publication events directly documented

### 7 February 2023 — Q4 2022

The ECB press release “ECB Consumer Expectations Survey results – December 2022” is dated 7 February 2023. It explicitly states that the monthly and quarterly microdata underlying the fourth-quarter 2022 results had just been published with that month's results.

Source: https://www.ecb.europa.eu/press/pr/date/2023/html/ecb.pr230207~c1d632f643.en.html

This is direct evidence of a publication event on 7 February 2023. It is not a copy of the original files and does not provide their checksums or a complete file manifest.

### 6 February 2024 — Q4 2023

The ECB press release “ECB Consumer Expectations Survey results – December 2023” is dated 6 February 2024. It explicitly states that the monthly and quarterly microdata underlying Q4 2023 had just been published.

Source: https://www.ecb.europa.eu/press/pr/date/2024/html/ecb.pr240206~3fecc82626.en.html

The same release records that CES coverage expanded from six to eleven countries and that earlier aggregate comparisons were recalculated using the expanded composition from April 2022. It also says the next January results were scheduled for 23 February 2024 and that subsequent results would be released with a shorter lag. These changes are relevant to temporal and sample-composition auditing; the France-only microdata subset still needs direct inspection.

## 4. Documented changes to data structure and revisions

The current ECB data page documents the following milestones:

- November 2022: regular public microdata publication begins.
- 2024 Q2 release: personal panel IDs are updated.
- November 2024: additional non-regular monthly-module variables become available.
- April 2025: two additional annual topical modules (labour market and central banking) are added.
- July 2026: a complementary quarterly non-regular-variable dataset is added.

The current microdata guide also lists retrospective corrections:

- 30 January 2026: correction to response-option scripting in the annual housing module.
- 28 April 2026: correction to Netherlands weights for January–May 2023 in monthly 2023, quarterly 2023 and annual housing/labour-market files; weighted household-income quintiles are also affected.

Guide section 2.4: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf

Important distinction: the November 2024 addition of non-regular monthly variables is not evidence that the regular C1152_1-10 variable was first released then. The guide describes C1152 as replacing C1150 from monthly wave 31 (July 2022). Its presence in the original public-use vintage for each candidate wave must still be checked in the original file or confirmed by the ECB.

## 5. Historical archive recovery outcome

No authenticated original CES vintage, archived release snapshot, version identifier, release-specific checksum or revision log has been recovered in this audit.

The Wayback CDX index could not be retrieved through the available research interface. This is a failed retrieval attempt, not proof that no web archive or ECB internal release archive exists.

The correct next step is a direct written request to ECB-CES@ecb.europa.eu for:
1. original public-use files as first released for Q4 2022 and Q4 2023;
2. file names, exact publication timestamps and release manifests;
3. historical versions of monthly, quarterly and background files;
4. release-time metadata showing wave counts and variable coverage;
5. the first public-use release containing C1152_1-10;
6. historical panel-ID and weighting definitions;
7. hashes or other identifiers for each release vintage.

No email has been sent.

## 6. Certification status

| Candidate waves | Documented publication event | Original file vintage | C1152 in original vintage | Status |
|---|---|---|---|---|
| 34–36 | 7 Feb 2023, Q4 2022 | Not recovered | Not verified | Provisional |
| 46–48 | 6 Feb 2024, Q4 2023 | Not recovered | Not verified | Provisional |

The two press releases document the publication events for their respective quarterly data releases. They do not prove that the exact file version, every candidate wave, French observations, C1152 values, respondent IDs and weights have been preserved exactly as first disseminated.

**Certified origins: 0. Estimation permitted: 0.**

## 7. Fail-closed rule

No empirical estimation or forecast evaluation may begin until the following are established for each origin:

- first-publication date and time;
- authenticated historical file vintage;
- candidate wave present in that vintage;
- C1152_1-10 present and interpretable;
- French observations present;
- valid respondent identifiers and weights;
- file checksums and a reproducible extraction manifest;
- all predictors available strictly before the forecast cut-off.

If the original vintage cannot be recovered, the relevant exercise must be labelled pseudo-out-of-sample, not a real-time backtest.

## 8. Official references

- ECB data and methodological information: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- ECB CES FAQ: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/ecb.cesfaq.en.html
- ECB Q4 2022 publication: https://www.ecb.europa.eu/press/pr/date/2023/html/ecb.pr230207~c1d632f643.en.html
- ECB Q4 2023 publication: https://www.ecb.europa.eu/press/pr/date/2024/html/ecb.pr240206~3fecc82626.en.html
- ECB microdata guide: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
