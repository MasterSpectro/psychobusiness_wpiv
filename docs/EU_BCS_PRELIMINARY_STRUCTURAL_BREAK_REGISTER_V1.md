> **Superseded:** this preliminary register is retained as an initial working note. The fuller register based on complete INFO/INDEX extraction is `docs/EU_BCS_STRUCTURAL_BREAK_REGISTER_V2_2026-12-17.md`.

# Preliminary BCS structural-break and restoration register

**Status:** documentary register, not yet exhaustive. It combines explicit notes found in the first official workbook inventory and DG ECFIN's country restoration methodology note. Each event must be linked to the exact affected series and release vintage before modelling.

| Country / scope | Date / period | Documented event | Data treatment / research implication | Evidence |
|---|---|---|---|---|
| Portugal | September 1997 | Change of national institute | Data before September 1997 are explicitly noted as not directly comparable with the rest of the series. Flag the pre-break period; run sensitivity excluding it or allow a level break. | Consumer category workbook INDEX note |
| Spain | October 2024 | Previous consumer survey provider withdrew | Consumer, retail and services releases paused; Spanish consumer survey series unavailable for seven months. EU/EA aggregate assumptions were affected. | DG ECFIN restoration note, Dec 2025 |
| Spain | May 2025 onward | New consumer survey provider, web collection rather than landline/mobile telephone interviews | New data are not directly comparable with the previous provider. DG ECFIN reconstructed monthly Q1–Q12 and Q21 and quarterly Q14–Q15, estimated missing data, compared overlap and level-shifted historic series where warranted. Mark model-estimated, level-shifted and newly collected values separately. | DG ECFIN restoration note, Dec 2025 |
| Spain | October 2024–April 2025 | Seven-month missing period | Values reconstructed using regression-based backcasting; not observed survey responses. Exclude or separately flag this span in robustness tests. | DG ECFIN restoration note, Dec 2025 |
| Poland | May 2026 | New provider for consumer survey | Historical data back to January 2018 replaced by data from the new provider; pre-2018 balances for totals and categories were level-shifted to correct possible provider/method effects. Preserve vintage and break flags. | Consumer workbook INFO note, May 2026 |
| Croatia | May 2026 | Structural change in the way consumer data are collected | Historical data before May 2026 were revised to correct a possible level shift; adjustment carried out at disaggregated series level. Track revision vintage and possible discontinuity. | Consumer workbook INFO note, October 2026 |
| Estonia | May 2026 / November 2026 | Publication of consumer survey results resumed | To ensure consistency, series prior to May 2026 were level-shifted for specified questions including CONS Q11 and Q21. Treat the restored history as adjusted, not a raw uninterrupted sample. | Consumer workbook INFO note, November 2026 |

## Spain restoration details

DG ECFIN's December 2025 note reports:
- previous provider withdrew in October 2024;
- new provider began in May 2025 after seven months without data;
- previous data collection used landline/mobile telephone interviews; new provider used a web platform;
- reconstructed balances covered monthly Q1–Q12 and Q21 and quarterly Q14–Q15;
- the Commission estimated the missing period and compared new and old provider series over the overlap;
- historical levels were shifted where the average difference exceeded one standard predictive error;
- the note explicitly cautions that true observations cannot be generated for missing periods.

The note also states that seasonal adjustment was applied after reconstruction. Thus SA/NSA status must be checked at the individual series level; the separate standard uncertainty ZIP being NSA does not justify assuming all restored CUI series are NSA.

Official methodological note:
https://economy-finance.ec.europa.eu/document/download/89d26b00-ab6c-440a-87dd-879ae120fa3a_en?filename=Restoration+of+consistent+CONS+series+for+ES+2025.pdf

## Mandatory protocol before modelling

1. Extract all INFO and INDEX notes from each workbook, not just the first few rows.
2. Convert each note into a dated event with country, question, frequency, seasonal status, affected period and treatment.
3. Distinguish raw observed values, missing periods, model-estimated values, level-shifted values, revisions and newly collected values.
4. Store the original downloaded vintage and SHA-256; do not overwrite old vintages.
5. Use country-specific break flags and report sensitivity analyses excluding or segmenting affected spans.
6. Do not interpret backcast values as actual respondents' survey answers.
7. Treat this register as preliminary until the complete INFO/INDEX extraction from the latest six-package acquisition has been reviewed.
