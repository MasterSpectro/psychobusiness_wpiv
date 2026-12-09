# WPIV operations

    python -m pip install -r requirements.txt
    python -m unittest discover -s tests -v
    python scripts/run_wpiv.py --config config/study.yml --model-config config/model_spec.yml

GitHub Actions runs the tests and pipeline on relevant pushes or manual dispatch. Aggregate outputs are saved under outputs/<UTC-run-id> and uploaded as a workflow artifact. The pipeline never uploads raw CES microdata or row-level panel data.

The primary model specification is frozen from the v0.2 protocol. The CES background module is linked internally by A0010/A0020 to audit gender, household size, education, B4050 risk attitudes and B4100 trust. Time-invariant demographics are absorbed by respondent fixed effects; risk/trust are used only in exploratory respondent-level correlations. EMP_STATUS is used only in a post-wave-32 sensitivity because the monthly recode begins at wave 32. No external individual-level linkage is performed.
