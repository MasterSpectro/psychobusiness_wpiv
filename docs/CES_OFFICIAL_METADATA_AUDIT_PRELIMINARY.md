# CES official metadata audit — preliminary documentary inventory

**Audit date:** 10 December 2026  
**Source of truth:** ECB, *Consumer Expectations Survey — Microdata guide, 2026 (version 10)*, published 23 October 2026, plus the ECB CES Data and methodological information page.  
**Status:** documentary audit started; empirical file-level availability and response distributions remain pending. This is not yet the final variable dictionary or a validation of latent constructs.

## 1. Official structure and availability rules

The CES is a mixed-frequency online survey. It has background, monthly, quarterly and annual topical modules. The ECB metadata package supplies variable names, value labels and observation counts by survey round. Monthly and quarterly microdata are split by year and are refreshed quarterly; the background file is also updated. Topical modules are annual and are supplied separately. Older files can be revised, so the release date and file hashes must be recorded for every audit.

The 2026 release used for this audit is dated 23 October 2026. The initial six countries (BE, DE, ES, FR, IT, NL) have been included since the survey launch in 2020; IE, EL, AT, PT and FI were added in 2022. A0030 is the survey-round identifier, beginning at wave 4 (April 2020); it is not itself a calendar date. Fieldwork dates must be joined from the official wave schedule, not inferred by treating wave numbers as uninterrupted calendar months.

## 2. Documentary inventory of priority variables

| Code | Official ECB label | Module / unit / reference period | Coding and official modalities | Official use period / audit note |
|---|---|---|---|---|
| A0010 | Respondent ID | Background and survey files / individual | String identifier | Since first round. Technical key only; never an explanatory construct. |
| A0020 | Country | Background and survey files / individual | Categorical country code: BE, DE, IE, EL, ES, FR, IT, NL, AT, PT, FI | Since first round; country entry dates differ. |
| A0030 | Survey round | Monthly and other survey modules / individual | Numeric round, starts at 4 (April 2020) | Since first round. Requires official fieldwork-date crosswalk. |
| WGT | Blended weight monthly | Monthly / individual | Numeric survey weight | Use for weighted estimands; record release/version. |
| B7040_QUINTILE | Household disposable income quintiles on monthly weighted distribution by wave | Monthly / household-income context | Five income quintiles | Wave-specific weighted distribution; not a stable individual psychometric scale. |
| C1120 | Expectation for prices in general next 12 months – open-ended | Monthly / individual / current elicitation of next-12-month price expectation | Numeric percentage, valid range −100 to 100; if C1110 indicates exactly unchanged, auto-filled 0 | Since first round. Open-ended point expectation, distinct from probability allocation. |
| C1150_1–8 | Expectation for prices in general next 12 months – probabilistic | Monthly / individual / next 12 months | Eight numeric probability allocations, each 0–100; eight ordered price-change bins | Discontinued after wave 30 (June 2022); replaced by C1152 at wave 31. |
| C1152_1–10 | Expectation for prices in general next 12 months – probabilistic | Monthly / individual / next 12 months | Ten numeric probability allocations, each 0–100; ten ordered price-change bins | In use from wave 31 (July 2022). The ten-bin grid differs from C1150; harmonisation requires a documented, defensible common support. |
| C3010 | Own financial situation – past 12 months | Monthly / household / current assessment relative to 12 months ago | 1 Much worse off; 2 Somewhat worse off; 3 About the same; 4 Somewhat better off; 5 Much better off | Since first round. Ordered categorical, not continuous by default. |
| C3110 | Own financial situation – future 12 months | Monthly / household / next 12 months | Same five ordered categories as C3010 | Since first round. Forward-looking household financial assessment. |
| C3210 | Expectation for net total household income next 12 months – qualitative | Monthly / household / next 12 months | Qualitative ordered response; exact modalities must be taken from metadata value labels | Since first round. |
| C3220 | Expectation for net total household income next 12 months – open-ended | Monthly / household / next 12 months | Numeric percentage, valid range −100 to 100; zero may be auto-filled when C3210 says unchanged | Since first round. |
| C3250_1–8 | Expectation for net total household income next 12 months – probabilistic | Monthly / household / next 12 months | Eight numeric allocations, 0–100 | Discontinued after wave 30; replaced by C3251 at wave 31. |
| C3251_1–10 | Expectation for net total household income next 12 months – probabilistic | Monthly / household / next 12 months | Ten numeric allocations, 0–100 | In use from wave 31. Do not pool with C3250 without an explicit grid crosswalk. |
| C4010 | Expectation for the economy next 12 months – qualitative | Monthly / individual / next 12 months | Categorical; exact modalities must be taken from metadata package | Listed in regular monthly module. |
| C4031 | Expectations about unemployment rate next 12 months – open-ended | Monthly / individual / next 12 months | Numeric percentage | Listed in regular monthly module. |
| C6020 | Past household spending – open-ended | Monthly / household / past 12 months | Numeric percentage, valid range −100 to 100; −999 Don’t know; if C6010 says unchanged, auto-filled 0 | Since first round. Retrospective self-report, not realised expenditure. |
| C6120 | Expectation for household spending next 12 months – open-ended | Monthly / household / next 12 months | Numeric percentage, valid range −100 to 100; −999 Don’t know; if C6110 says unchanged, auto-filled 0 | Since first round. Forward-looking expectation, not realised consumption. |
| B4020 | Planning horizon | Background / household | 1 Moment only; 2 1–3 months; 3 >3 months and <1 year; 4 1–2 years; 5 3–5 years; 6 6–10 years; 7 >10 years; −888 Skipped | Since first round. Household saving/investment planning horizon. |
| B4050 | Risk attitudes | Background / individual | 1–6 correspond to guaranteed €10, €20, €30, €40, €50, €60; 7 always prefer the gamble; −888 Skipped | Since first round. Lottery-choice item (50% chance of €60, otherwise €0), not a generic self-rating. |
| B4100 | Trust attitudes | Background / individual | 0 “You can’t be too careful” through 10 “Most people can be trusted” | Since first round. Generalised interpersonal trust, not institutional trust. |
| B4150 | Perceived inequality | Background / individual | 1 Strongly disagree through 7 Strongly agree | In use from wave 1 (Jan 2020). Statement: income differences in current country are too large. |
| B5010 | Financial knowledge: self-assessment | Background / individual | 1 Not knowledgeable; 2 More or less knowledgeable; 3 Knowledgeable; 4 Very knowledgeable; −888 Skipped | Since first round. Self-assessed financial knowledge, not objective literacy. |
| B5020–B5050 | Financial knowledge items | Background / individual | Objective question-specific categorical response sets; see official guide per item | Since first round. Keep item-level coding; do not collapse before checking correctness and missing codes. |

## 3. Important measurement distinctions

1. **C3010 versus C3110:** retrospective/current assessment versus forward-looking assessment. They may be analysed as separate observed variables; they are not interchangeable indicators without a measurement argument.
2. **C1120 versus C1150/C1152:** point expectation versus a distribution of subjective probabilities. The latter can support uncertainty summaries, but the old and new probability grids are not identical.
3. **C6020 versus C6120:** past-12-month spending change versus expected next-12-month spending change. The first is retrospective self-report; the second is a forecast.
4. **B4050:** the observed choice is tied to a specific lottery and euro stakes. Its interpretation depends on expected utility, wealth and the choice framing; do not label it a pure risk-aversion scale without qualification.
5. **B4100:** a single generalised interpersonal-trust item. It is not a measure of trust in banks, government or the ECB.
6. **B4150:** perceived income inequality, not objective inequality or personal financial hardship.
7. **B7040_QUINTILE:** a wave-specific weighted income rank. Treat as a stratifier/context measure, not a psychological scale.

## 4. Candidate families for multivariate discovery — not yet validated

- Household financial perceptions: C3010, C3110.
- Inflation expectations and subjective uncertainty: C1120, C1150/C1152, and derived U_it only where the probability instrument is valid.
- Income expectations: C3210, C3220, C3250/C3251.
- Economic outlook and labour-market expectations: C4010, C4031 and additional variables to be screened from the official guide/metadata.
- Consumption intentions and retrospective reports: C6010/C6020, C6110/C6120.
- Risk, trust, planning and inequality attitudes: B4020, B4050, B4100, B4150.
- Financial literacy: B5010–B5050.
- Socio-demographic/context variables: gender, age, education, household size, employment, income quintile. These are initially stratifiers or controls, not automatically latent psychological indicators.

These are candidate families for testing, not named dimensions or an assumed factor structure.

## 5. Remaining empirical audit gates

The documentary guide confirms definitions and broad use periods, but it does not replace the version-specific metadata and microdata audit. The following remain open:

- Parse the official ECB metadata ZIP package, including all internal files, to extract exact value labels and per-wave observation counts.
- Verify each candidate code in the actual background/monthly/quarterly/topical files and record country × wave availability.
- Calculate weighted and unweighted valid/missing rates, special-code frequencies, rare-category counts and effective sample sizes.
- Identify item wording changes, recodes, revised files, country entry/exit and survey-wave gaps.
- Check whether background items are stable over repeated releases and confirm the respondent-key linkage and one-to-many structure before joining.
- Distinguish regular monthly items from non-regular one-off items and annual topical modules; do not treat their sporadic presence as a monthly panel.
- Build a final variable dictionary with exact label, modality, module, reference unit, reference period, filter/universe, mode, in-use period, country/wave coverage, missingness, comparability status and proposed analytical role.

**Gate decision:** documentary labels for the priority variables are transcribed from the official 2026 version-10 guide dated 23 October 2026. The final metadata audit is not yet passed. No ACP, ACM, factor extraction, clustering or Psychobusiness index should be run until the archive and actual file-level coverage gates are completed.

## 6. Official sources

- ECB, *Consumer Expectations Survey — Microdata guide, 2026 (version 10)*, 23 October 2026, especially pp. 17–20 (release and data-use information), pp. 22–54 (background variables), pp. 55–118 (monthly variables), and pp. 149–170 (quarterly variables).
- ECB, *Data and methodological information — CES microdata*, release dated 23 October 2026. The page provides the metadata package, the module-specific microdata files and the microdata guide.
- Required citation in resulting research: “ECB Consumer Expectations Survey”; include the ECB-required acknowledgement statement. Respect the ECB scientific-use, confidentiality and no-individual-linkage terms.
