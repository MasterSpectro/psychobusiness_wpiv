# BCS inventory automation — execution protocol

This workflow downloads five official DG ECFIN consumer ZIP packages, verifies ZIP integrity, computes SHA-256 hashes and inventories archive members and spreadsheet/CSV structures. It uploads the JSON inventory as a GitHub Actions artifact; raw archives are not committed to Git.

## Trigger
- Manual: GitHub Actions → European Commission BCS source inventory → Run workflow.
- Scheduled refresh: monthly on day 2 at 05:30 UTC.

## Outputs
The bcs_inventory.json report records retrieval timestamp, archive name, byte size and SHA-256, every archive member, workbook sheets, inspected dimensions, column labels, sample rows, heuristic date candidates and parsing errors.

The script does not infer a verified coverage interval from arbitrary date-like columns. A human-reviewed country × question × category coverage matrix and break register must follow.

## Important controls
- Do not infer full coverage since the programme's historical start.
- Eurostat metadata states BCS data are generally disseminated from 1985, with shorter histories for some countries and surveys. Reconcile this against actual consumer files.
- DG ECFIN notes that NACE Rev. 2 back-casting was validated for aggregate business-survey series; this is not a blanket assurance for every consumer question or demographic category.
- Keep SA and NSA archives separate.
- Treat published balances and answer shares as separate variables.
- No model fitting or predictive claim is made by this workflow.

Official page: https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/download-business-and-consumer-survey-data/time-series_en
