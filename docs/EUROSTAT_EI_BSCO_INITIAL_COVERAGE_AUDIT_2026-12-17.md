# Eurostat BCS initial observed coverage audit — 17 December 2026

**Data vintage:** Eurostat API extraction from 17 December 2026; dataset last updated 27 November 2026.  
**Workflow run:** 50004999126 (completed successfully).  
**Source files:** ei_bsco_m.json / ei_bsco_m.csv; ei_bsco_q.json / ei_bsco_q.csv.  
**Scope:** aggregate balances only. This is not respondent-level microdata.

## 1. Verified monthly cube

The downloaded monthly cube contains **318,342 non-missing observations**, 35 reporting geographies, 12 indicator positions, two seasonal-adjustment modes (SA and NSA), and 563 monthly time positions from **1980-01 to 2026-11**.

The 35 geographies are 32 national entities plus three aggregates (EU27_2020, EA21 and EA20). The 1980-01 to 2026-11 range is the cube-wide envelope, not a common starting date for every country or indicator.

### Monthly indicator map

| Eurostat code | Questionnaire item | Published label | Observed envelope across geographies |
|---|---:|---|---|
| BS-FS-LY | Q1 | Financial situation over the last 12 months | 1980-01 to 2026-11 |
| BS-FS-NY | Q2 | Financial situation over the next 12 months | 1980-01 to 2026-11 |
| BS-GES-LY | Q3 | General economic situation over the last 12 months | 1980-01 to 2026-11 |
| BS-GES-NY | Q4 | General economic situation over the next 12 months | 1980-01 to 2026-11 |
| BS-PT-LY | Q5 | Price trends over the last 12 months | 1980-01 to 2026-11 |
| BS-PT-NY | Q6 | Price trends over the next 12 months | 1980-01 to 2026-11 |
| BS-UE-NY | Q7 | Unemployment expectations over the next 12 months | 1980-01 to 2026-11 |
| BS-MP-PR | Q8 | Current economic situation adequate to make major purchases | 1980-01 to 2026-11 |
| BS-MP-NY | Q9 | Major purchases over the next 12 months | 1985-01 to 2026-11 |
| — | Q10 | Current moment judged favourable for saving | Not present in the 12 current monthly indicator positions |
| BS-SV-NY | Q11 | Savings over the next 12 months | 1980-01 to 2026-11 |
| BS-SFSH | Q12 | Statement on financial situation of household | 1980-01 to 2026-11 |
| BS-CSMCI | — | Consumer confidence indicator | 1985-01 to 2026-11 |

The cube therefore provides 11 questionnaire items plus the composite consumer confidence indicator. Q10 is not included in the current cube; DG ECFIN lists historical results for suspended consumer Q10 only up to June 2024 in its archive.

**Q21 is also absent from ei_bsco_m.** The consumer uncertainty question/EUI must be obtained from the separate DG ECFIN Uncertainty indicators package. Do not represent ei_bsco_m as containing Q21.

## 2. National country coverage

The table gives (a) the first observed month across any of the 12 monthly indicators and (b) the first month of the common date envelope across all 12 indicators and both SA/NSA modes for that country. It does not certify that every series has zero internal missing months.

| Code | Country | Earliest observed item | Common 12-indicator / SA-NSA date envelope |
|---|---|---:|---:|
| AL | Albania | 2016-05 | 2016-05 |
| AT | Austria | 1995-10 | 1995-10 |
| BE | Belgium | 1985-01 | 1985-01 |
| BG | Bulgaria | 2001-05 | 2001-05 |
| CY | Cyprus | 2001-05 | 2001-05 |
| CZ | Czechia | 1995-01 | 1995-01 |
| DE | Germany | 1985-01 | 1985-01 |
| DK | Denmark | 1985-01 | 1985-01 |
| EE | Estonia | 1992-07 | 1995-10 |
| EL | Greece | 1985-01 | 1985-01 |
| ES | Spain | 1986-06 | 1986-06 |
| FI | Finland | 1987-11 | 1995-10 |
| FR | France | 1985-01 | 1985-01 |
| HR | Croatia | 2005-05 | 2005-05 |
| HU | Hungary | 1992-02 | 1993-02 |
| IE | Ireland | 1985-01 | 1985-01 |
| IT | Italy | 1980-01 | 1985-01 |
| LT | Lithuania | 2001-05 | 2001-05 |
| LU | Luxembourg | 2002-01 | 2002-01 |
| LV | Latvia | 1993-01 | 1993-01 |
| ME | Montenegro | 2012-05 | 2012-05 |
| MK | North Macedonia | 2009-05 | 2012-05 |
| MT | Malta | 2002-11 | 2002-11 |
| NL | Netherlands | 1985-01 | 1985-01 |
| PL | Poland | 2001-05 | 2001-05 |
| PT | Portugal | 1986-06 | 1986-06 |
| RO | Romania | 2001-05 | 2001-05 |
| RS | Serbia | 2013-05 | 2013-05 |
| SE | Sweden | 1995-10 | 1995-10 |
| SI | Slovenia | 1996-03 | 1996-03 |
| SK | Slovakia | 1999-04 | 1999-04 |
| TR | Türkiye | 2007-05 | 2007-05 |

The common date envelope for all 32 national entities begins in May 2016 (Albania). For the 27 EU Member States, the common date envelope begins in May 2005 (Croatia). These are candidate comparison windows only; internal gaps, country weights, national survey methods and structural breaks still require audit.

## 3. Verified quarterly cube

The quarterly cube contains **15,814 non-missing observations**, 35 geographies, two indicators, two seasonal-adjustment modes and 148 quarters from **1990-Q1 to 2026-Q4**:

- BS-PBH-NTY — purchase or build a home within the next 12 months (Q14).
- BS-HI-NY — home improvements over the next 12 months (Q15).

The current quarterly cube does not include Q13 (car purchase likelihood), which is a suspended question.

## 4. Quantitative inflation-estimate workbook

The separately downloaded consumer inflation package includes Q51 and Q61 quantitative summary statistics (mean, first quartile, median and third quartile) from **2004-Q1 to 2026-Q3** for EU and euro-area aggregates, with demographic breakdowns such as income, education and gender. These are aggregate summary statistics, not individual records and not a full country-by-country panel.

## 5. Analytical implications

1. The long-run monthly core can begin as early as 1980 for some indicators and countries, but Q9 and CCI begin in 1985 at the cube-wide level.
2. The full 32-country national overlap begins in 2016-05; the 27-EU-country overlap begins in 2005-05. Neither overlap should be called fully balanced until internal gaps are checked.
3. Q10 and Q21 cannot be extracted from the standard monthly cube. Q10 is historical/suspended; Q21/CUI is a separate uncertainty-data module.
4. The quarterly housing indicators must remain quarterly; no monthly interpolation.
5. Q51/Q61 are EU/EA quantitative summary distributions and should be used as a separate inflation-expectations layer, not treated as respondent-level or country-level panel data.
6. Country-specific start dates and methodological breaks must be preserved in all rolling-origin forecast evaluations.

## 6. Reproducibility and limits

The raw Eurostat JSON-stat payloads and labelled CSVs were generated by the official Statistics API workflow. The source files are not committed to Git; the workflow stores them as a time-limited artifact. This audit is a descriptive coverage calculation, not an econometric result. No explanatory effect, causal effect, forecasting gain or psychological construct validity is claimed.

## 7. Second-pass audit: internal gaps and quarterly overlap

The automated coverage matrix from the full JSON-stat export confirms:
- Monthly cube: **840 series** (35 geographies × 12 indicators × 2 seasonal-adjustment modes), zero duplicate series-time keys, **80 series with internal missing months**, affecting 11 of the 32 national entities. The maximum gap in one monthly series is 22 months.
- Quarterly cube: **140 series** (35 geographies × 2 indicators × 2 seasonal-adjustment modes), zero duplicate series-time keys, **22 series with internal missing quarters**, affecting 11 geographies. The maximum gap in one quarterly series is 15 quarters.

### Countries with internal monthly gaps

| Country | Series with gaps (of 24) | Maximum missing months in one series |
|---|---:|---:|
| Czechia | 7 | 15 |
| Denmark | 1 | 1 |
| Spain | 2 | 1 |
| Hungary | 1 | 1 |
| Italy | 24 | 1 |
| Latvia | 24 | 16 |
| North Macedonia | 12 | 22 |
| Poland | 1 | 1 |
| Portugal | 5 | 7 |
| Sweden | 1 | 1 |
| Slovakia | 2 | 2 |

### Countries with internal quarterly gaps

| Country | Series with gaps (of 4) | Maximum missing quarters in one series |
|---|---:|---:|
| Estonia | 1 | 1 |
| Greece | 2 | 1 |
| Spain | 1 | 1 |
| Hungary | 2 | 15 |
| Ireland | 2 | 6 |
| Italy | 4 | 1 |
| Latvia | 2 | 10 |
| North Macedonia | 2 | 4 |
| Romania | 2 | 1 |
| Sweden | 2 | 1 |
| Slovenia | 2 | 4 |

### Aggregate composition windows

- EU27_2020: 1985-01 to 2026-11, 24 series, no internal gaps.
- EA20: 1985-01 to 2025-12, 24 series, no internal gaps.
- EA21: 1985-01 to 2026-11, 24 series, no internal gaps.

EA20 and EA21 are different euro-area compositions and must not be concatenated as one unchanged historical aggregate. The Eurostat coverage matrix preserves both geo codes separately.

### Quarterly common windows

- All 32 national entities: 2016-Q4 to 2026-Q3 (Ireland determines the start; Italy determines the end).
- EU27 Member States: also 2016-Q4 to 2026-Q3 because Ireland determines the start.
- Excluding Ireland, the EU27 common quarterly envelope begins in 2005-Q3 (Croatia); Italy still determines the 2026-Q3 common end.
- These are date envelopes, not gap-free panels. Eleven geographies have at least one quarterly series with internal gaps.

The full reproducible series and geography matrices are generated as workflow artifacts: ei_bsco_m_series_coverage.csv, ei_bsco_m_geo_overlap.csv, ei_bsco_q_series_coverage.csv and ei_bsco_q_geo_overlap.csv. They are regenerated by the repository scripts rather than manually edited.
