# BCS inventory automation — execution protocol

This workflow downloads the Eurostat monthly (ei_bsco_m) and quarterly (ei_bsco_q) datasets through the official Statistics API, converts their JSON-stat 2.0 payloads into labelled long CSVs, then downloads six official DG ECFIN consumer/uncertainty ZIP packages, verifies ZIP integrity, computes SHA-256 hashes and inventories archive members and spreadsheet/CSV structures. It uploads the Eurostat raw/API exports and JSON inventory as a GitHub Actions artifact; source ZIP archives are not committed to Git.

## Trigger
- Heavy acquisition: manual via GitHub Actions → European Commission BCS source inventory → Run workflow, and scheduled monthly on day 2 at 05:30 UTC.
- Lightweight code checks: separate European BCS code checks workflow runs compilation and unit tests when parser/test code changes; it does not download the large source datasets.

## Outputs
The Eurostat exports include raw JSON-stat, long CSV and dimension metadata JSON. The sixth DG ECFIN ZIP is the non-seasonally-adjusted uncertainty-indicators package, required because Q21/EUI is not part of the 12-indicator ei_bsco_m dataset. The BCS bcs_inventory.json report records retrieval timestamp, archive name, byte size and SHA-256, every archive member, workbook sheets, inspected dimensions, column labels, sample rows, heuristic date candidates and parsing errors. The JSON-stat converter is unit-tested for dense and sparse observations.

The script does not infer a verified coverage interval from arbitrary date-like columns. A human-reviewed country × question × category coverage matrix and break register must follow.

## Important controls
- Do not infer full coverage since the programme's historical start.
- Eurostat metadata states BCS data are generally disseminated from 1985, with shorter histories for some countries and surveys. Reconcile this against actual consumer files.
- DG ECFIN notes that NACE Rev. 2 back-casting was validated for aggregate business-survey series; this is not a blanket assurance for every consumer question or demographic category.
- Keep SA and NSA archives separate.
- Treat published balances and answer shares as separate variables.
- No model fitting or predictive claim is made by this workflow.

Official page: https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/download-business-and-consumer-survey-data/time-series_en
