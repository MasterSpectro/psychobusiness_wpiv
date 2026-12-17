# Publication-readiness gate — WPIV and Psychobusiness

**Audit date:** 17 December 2026  
**Research branch:** `research/psychobusiness-multivariate-validation`  
**Rule:** a manuscript is submission-ready only when its claims, tables, bibliography, code, data provenance and declarations are mutually consistent. A successful workflow is necessary but not sufficient.

## Article 1 — WPIV

**Working title:** *Individual Inflation Expectations, Subjective Uncertainty and Household Spending Expectations: Evidence from the ECB Consumer Expectations Survey*.

### Evidence already available
- French confirmatory CES panel, 78 waves (April 2020–September 2026), 15,110 respondents and 231,240 respondent-wave records.
- Frozen weighted benchmark: H1 entropy coefficient −0.2549 (respondent-clustered p = 0.154); H2 disagreement coefficient +0.00750 (p = 0.802); joint Wald p = 0.351.
- Two-way respondent/wave clustering leaves both conclusions unchanged.
- Weighting sensitivity, leave-one-out IQR/MAD alternatives, twelve-wave temporal holdout, C6020 t+12 and quarterly labour-market expectations are reported with their limitations.
- International six- and eleven-country extensions are explicitly exploratory and are not pooled into the French confirmatory claim.
- Bibliography has been standardized and a code/data availability declaration has been added.

### Current closure gate
- [x] Review the existing successful diagnostic artifacts; no new workflow was triggered for this audit.
- [x] Review `economic_identification_diagnostics.json`: same-M3-sample M0–M3 estimates, incremental Wald tests, within-R² changes, within-person support, U_it/C1120 separability, D_gt identifying variation, design conditioning and cell-level covariance. The common diagnostic sample is N = 140,352 respondent-wave observations, 13,475 respondents and 77 waves (waves 4–80); H1 incremental p = 0.1536 and the joint M3 test for the two group-level terms p = 0.9604. These are null incremental tests, not evidence of causal effects.
- [ ] Confirm the reported main-model sample sizes and coefficients against the new same-sample output; correct the manuscript if the diagnostic results show any mismatch.
- [ ] Complete a final independent temporal-holdout specification audit and reconcile the test-window/sample wording with the frozen manifest.
- [ ] Reconcile the official CES guide/version, release dates, file hashes, country/wave coverage and variable labels used in the analysis.
- [ ] Finalize the manuscript's table/figure numbering, JEL codes, declarations, author contribution statement and target-journal formatting.
- [ ] Release code/configuration and aggregate outputs publicly or deposit a versioned archive before submission; do not publish respondent-level microdata.

## Article 2 — Psychobusiness multivariate

**Working title:** *Psychobusiness : structures multidimensionnelles des attitudes et anticipations économiques des ménages — une étude exploratoire sur la Consumer Expectations Survey de la BCE*.

### Evidence already available
- Background MCA: 165,882 complete cases; split-half contribution-profile correlations 0.994–1.000; objective knowledge KR-20 = 0.462, so no unidimensional knowledge scale is claimed.
- Monthly qualitative MCA repeated over waves 73, 76, 79, 80 and 81; five-axis cumulative inertia 30.37–31.23%.
- Institutional trust CFA is not accepted; the five items remain separate observed variables.
- Background–Monthly CCA: two modest held-out bridges repeated across waves 73, 76 and 81; 199 respondent-bootstrap replications per wave and weighting regime; LOCO analyses cover eleven countries.
- MFA does not support a dominant general factor. The manuscript explicitly rejects a universal latent score, typology or global Psychobusiness index.
- NY Fed SCE external bridge: 2020–2024 and 2025–2026; the negative knowledge–dispersion association survives controls for the inflation median and an alternative log-variance outcome.
- The manuscript now contains expanded multivariate methods, verified methodological references, an external-validation update, and CES/SCE data attribution and reproducibility statements.

### Current closure gate
- [ ] Verify exact official CES labels, modalities, module universes, country/wave availability and the release/version used for every variable in the paper.
- [ ] Add a compact appendix mapping all active Background and Monthly variables to official labels and operational coding.
- [ ] Reconcile all reported N, missingness, weights and complete-case filters against the archived aggregate reports.
- [x] CCA ridge-grid sensitivity evaluated for all six predeclared penalties on the same three untouched outer-test partitions; no penalty was selected from test scores. The two leading components remain positive and modest across the grid. See `CCA_RIDGE_GRID_OUTER_TEST_SENSITIVITY_2026-12-17.md`. Category-rarity sensitivity remains open.
- [ ] Ensure CCA bootstrap uncertainty is described as conditional on the eleven observed countries and the fixed outer split; do not imply country-level resampling.
- [x] Execute SCE weighted-correlation and score-mean respondent bootstrap (999 replications) and document that intervals are approximate, not design-based; see `NYFED_SCE_EXTERNAL_BRIDGE_RUN_50017870307.md`.
- [ ] Keep ESS11 trust validation labelled as an unexecuted extension; do not present it as a result.
- [ ] Release scripts, configurations and aggregate-only outputs publicly or deposit a versioned archive before submission.
- [ ] Finalize declarations, author contribution statement, figures/tables, abstract length and target-journal formatting.

## Shared submission conditions

1. Freeze the final data release, source-file hashes, code commit and configuration before regenerating final tables.
2. Regenerate every manuscript number from machine-readable aggregate outputs; do not hand-edit coefficients.
3. Include negative and null results, sample restrictions, measurement non-equivalence and failed validation gates.
4. Provide a reproducibility package containing scripts, environment lock/version information, configuration, aggregate reports and a README; exclude individual-level CES/SCE data and identifiers.
5. Confirm the target journal's scope, word limit, reference style, ethics/data policy and any article-processing charges before submission.

## Supplementary audit on 17 December 2026

- WPIV: the exact unweighted H1 sensitivity estimate was inserted into the working manuscript and writing pack (β = −0.3483, respondent-clustered SE = 0.1575, 95% Wald CI [−0.6570, −0.0396], p = 0.0270, N = 140,352). It is explicitly labelled a same-panel weighting sensitivity; the weighted primary estimate remains non-significant.
- Psychobusiness: descriptive means of the CCA ridge-grid inner-validation scores were calculated across the three stored splits and the corresponding limitation was added to the manuscript. A supplementary country-level meta-analysis excluding France was calculated from the existing country estimates; it is explicitly not treated as the pooled leave-France-out regression.
- Exact pooled leave-France-out re-estimation and French endpoint sensitivity are now running through the dedicated CES reviewer-sensitivity workflow. The SCE score-mean and correlation bootstrap has completed with an explicit 999-replicate respondent-bootstrap protocol; it is not design-based. The complete held-out ridge-grid comparison is closed and reported; final metadata/release gates and category-rarity sensitivity remain open. The five-analysis status and calculations are documented in `EMPIRICAL_ANALYSES_STATUS_2026-12-12.md` and `SUPPLEMENTARY_AUDIT_CALCULATIONS_2026-12-12.md`.

## Present decision

Both manuscripts remain advanced empirical drafts, **not yet submission-ready**. The remaining blockers are empirical rather than cosmetic: exact pooled leave-France-out estimation, French endpoint sensitivity, category-rarity sensitivity, final metadata/release reconciliation and target-journal requirements. The CES monthly CSVs for 2022–2026 and the Background CSV are present in the repository branch; the official 2020–2021 monthly files are downloaded at execution time. The multi-hundred-megabyte row-level files are not mounted in the local runtime for direct execution. The SCE analysis script retrieves its public workbooks when run in its configured environment. Dedicated GitHub Actions workflows have been triggered for the pending reviewer sensitivities and SCE bootstrap. Their results are not yet incorporated into the manuscript; no missing result has been imputed. No manuscript should be labelled “ready for publication” until the remaining gates are closed and the final frozen outputs reproduce its tables.


## Working-paper versions

- `working_papers/WPIV_Working_Paper_v1.1_2026-12-12.md` — WPIV manuscript snapshot, retained as the 12 December archive.
- `working_papers/Psychobusiness_Working_Paper_v1.1_2026-12-12.md` — Psychobusiness manuscript v1.1, retained unchanged as the 12 December archive.
- `working_papers/Psychobusiness_Working_Paper_v1.2_2026-12-17.md` — current exploratory Psychobusiness manuscript; adds the complete outer-test CCA ridge-grid sensitivity and updates reproducibility status.

These are working-paper versions, not final journal-submission files. They preserve verified results and do not claim that pending analyses have been executed.
