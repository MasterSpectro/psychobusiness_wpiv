# CES official metadata inputs

This directory contains the official ECB Consumer Expectations Survey (CES) metadata snapshots used for the Psychobusiness exploratory data audit:

- `CES_microdata_variables.xlsx`: variable inventory and labels by module.
- `CES_microdata_categories_labels.xlsx`: category and response labels.
- `CES_microdata_numobs.xlsx`: published observation counts.
- `ecb.CES_metadata.en.zip`: packaged CES metadata archive.

These are metadata sources, not respondent microdata. They are used to map variable codes to labels and response modalities, inspect official observation counts, and identify module-specific measurement information. They do not by themselves establish questionnaire universes, equivalence across waves, or construct validity.

The respondent-level CSV files remain in `data/raw/` and are audited separately using aggregate-only routines. No respondent identifiers or row-level records should be included in metadata-audit artifacts.
