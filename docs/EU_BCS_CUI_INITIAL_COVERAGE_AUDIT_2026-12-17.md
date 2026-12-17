# Consumer Uncertainty Indicator (Q21/CUI) — initial coverage audit

**Source:** DG ECFIN official package `uncertainty_total_nsa_nace2.zip`  
**Workflow run:** 50005656605, completed successfully  
**Data vintage:** November 2026  
**Unit:** monthly balance (NSA)  
**Status:** initial structural coverage audit from the official CONSUMER sheet; not respondent-level microdata.

## 1. Confirmed series identity

The package contains separate worksheets:
- **CONSUMER:** consumer-specific uncertainty balance, series codes of the form `CONS.{GEO}.TOT.UNC.B.M` (Q21 / Consumer Uncertainty Indicator, CUI).
- **AGGREGATE:** cross-sector uncertainty composite, series codes such as `EU.UNC` and `EA.UNC` (Economic Uncertainty Indicator, EUI).
- **INDUSTRY, SERVICES, RETAIL, BUILDING:** sector-specific uncertainty indicators.

This confirms that Q21/CUI is available in a separate archive and is not present in Eurostat's standard 12-indicator monthly ei_bsco_m cube. CUI and EUI are distinct measures; use the CONSUMER sheet for consumer-specific hypotheses.

## 2. CUI country coverage

All series end in November 2026 except where explicitly noted. “Internal gaps” counts missing monthly periods between the first and last non-missing observations; it is not a count of missing values before the first or after the last observation.

| Geography | Observations | First month | Last month | Internal missing months |
|---|---:|---:|---:|---:|
| EU aggregate | 92 | 2019-04 | 2026-11 | 0 |
| Euro-area aggregate | 92 | 2019-04 | 2026-11 | 0 |
| Albania | 88 | 2019-04 | 2026-11 | 4 |
| Austria | 89 | 2019-06 | 2026-11 | 1 |
| Belgium | 67 | 2021-05 | 2026-11 | 0 |
| Bulgaria | 71 | 2019-05 | 2026-11 | 20 |
| Croatia | 73 | 2019-03 | 2026-11 | 20 |
| Cyprus | 85 | 2019-03 | 2026-11 | 8 |
| Czechia | 69 | 2021-01 | 2026-11 | 2 |
| Denmark | 69 | 2021-03 | 2026-11 | 0 |
| Estonia | 67 | 2021-05 | 2026-11 | 0 |
| Finland | 91 | 2019-05 | 2026-11 | 0 |
| France | 68 | 2021-04 | 2026-11 | 0 |
| Germany | 67 | 2019-06 | 2026-11 | 23 |
| Greece | 70 | 2019-06 | 2026-11 | 20 |
| Hungary | 69 | 2019-06 | 2026-11 | 21 |
| Ireland | 67 | 2021-05 | 2026-11 | 0 |
| Italy | 71 | 2019-04 | 2026-11 | 21 |
| Latvia | 82 | 2019-02 | 2026-11 | 12 |
| Lithuania | 67 | 2021-05 | 2026-11 | 0 |
| Luxembourg | 92 | 2019-04 | 2026-11 | 0 |
| Malta | 73 | 2020-10 | 2026-11 | 1 |
| Montenegro | 72 | 2019-03 | 2026-11 | 21 |
| Netherlands | 70 | 2019-06 | 2026-11 | 20 |
| North Macedonia | 67 | 2021-05 | 2026-11 | 0 |
| Poland | 90 | 2019-05 | 2026-11 | 1 |
| Portugal | 67 | 2021-05 | 2026-11 | 0 |
| Romania | 43 | 2023-05 | 2026-11 | 0 |
| Serbia | 68 | 2019-06 | 2026-11 | 22 |
| Slovakia | 67 | 2021-05 | 2026-11 | 0 |
| Slovenia | 71 | 2021-01 | 2026-11 | 0 |
| Spain | 73 | 2019-03 | 2026-11 | 20 |
| Sweden | 69 | 2019-04 | 2026-11 | 23 |
| Türkiye | 67 | 2021-05 | 2026-11 | 0 |

## 3. What this means for the research design

1. The EU and euro-area CUI aggregates are available from April 2019, but most national CUI series begin in May 2021.
2. Romania begins only in May 2023. The common date envelope across all 32 national entities is therefore May 2023–November 2026. Excluding Romania, the common envelope begins in May 2021.
3. These common date envelopes are not gap-free balanced panels. Several country series contain 20–23 internal missing months, including Spain, Germany, Sweden, Serbia, Italy and the Netherlands.
4. The Spanish CUI series includes a documented provider/mode break and reconstructed missing period; do not treat the full series as directly observed.
5. The standard package is NSA. Keep it separate from any country-specific restored SA series or other vintages.
6. The CUI balance is an aggregate response balance, not an individual probability distribution. It cannot be converted into individual entropy or respondent disagreement.

## 4. Recommended use

- Primary long-run model: ei_bsco_m core series, with its much longer history.
- CUI augmentation: recent-period models using the consumer-specific CUI, with an unbalanced panel or a clearly stated common sample.
- EUI: secondary cross-sector robustness measure only; do not substitute it for CUI.
- Sensitivity: exclude or flag countries with major internal gaps and restored periods; compare country-level and EU/EA aggregate models.
- Preserve NSA status, series code, data vintage and any level-shift/restoration flags.

The complete INFO/INDEX notes from the latest six-package inventory are still being processed. This audit uses the first successful uncertainty-package extraction and must be extended if those notes reveal further revisions or breaks.
