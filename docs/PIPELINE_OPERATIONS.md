# WPIV operations

    python -m pip install -r requirements.txt
    python -m unittest discover -s tests -v
    python scripts/run_wpiv.py --config config/study.yml --model-config config/model_spec.yml

GitHub Actions runs the tests and pipeline on relevant pushes or manual dispatch. Aggregate outputs are saved under outputs/<UTC-run-id> and uploaded as a workflow artifact. The pipeline never uploads raw CES microdata or row-level panel data.

The primary model specification is frozen from the v0.2 protocol. Employment status is reserved for a post-wave-32 sensitivity because the monthly recode begins at wave 32. Sex, education and household size are not silently inferred from background fields; they require verified codebook mapping before inclusion.
