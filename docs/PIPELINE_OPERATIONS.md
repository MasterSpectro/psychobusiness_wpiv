# WPIV pipeline operations

Install and run locally:

    python -m pip install -r requirements.txt
    python -m unittest discover -s tests -v
    python scripts/run_wpiv.py --config config/study.yml --model-config config/model_spec.yml

GitHub Actions runs on relevant pushes and supports manual execution. It uploads aggregate reports only, not CES microdata.

Outputs under outputs/<UTC-run-id>/:
- data_audit.json: source hashes, coverage and exclusion audit.
- wave_features.csv: wave-level U_it and D_t^g plus weighted probability shares and effective N.
- wave_features_with_hicp.csv: features aligned to HICP at t and t+12.
- descriptive_statistics.json: descriptive summaries.
- run_manifest.json: config hashes, stage statuses and estimation gate.

A green workflow means audit, feature engineering, descriptive calculations and tests passed. It does not mean M0-M3 were estimated.
