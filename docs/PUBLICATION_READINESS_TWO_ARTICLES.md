# Publication-readiness gate — WPIV and Psychobusiness

**Audit date:** 10 December 2026  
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
- [ ] Complete workflow run 48642938791 on this research branch.
- [ ] Review `economic_identification_diagnostics.json`: same-M3-sample M0–M3 estimates, incremental Wald tests, within-R² changes, within-person support, U_it/C1120 separability, D_gt identifying variation, design conditioning and cell-level covariance.
- [ ] Confirm the reported main-model sample sizes and coefficients against the new same-sample output; correct the manuscript if the diagnostic results show any mismatch.
- [ ] Review the temporal holdout specification and ensure the manuscript reports the correct test window, sample and forecast comparison.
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
- [ ] Complete the CCA penalty-grid/category-rarity sensitivity or explicitly freeze it as a limitation if it does not change the scientific conclusion.
- [ ] Ensure bootstrap uncertainty is described as conditional on the eleven observed countries and the fixed outer split; do not imply country-level resampling.
- [ ] Keep ESS11 trust validation labelled as an unexecuted extension; do not present it as a result.
- [ ] Release scripts, configurations and aggregate-only outputs publicly or deposit a versioned archive before submission.
- [ ] Finalize declarations, author contribution statement, figures/tables, abstract length and target-journal formatting.

## Shared submission conditions

1. Freeze the final data release, source-file hashes, code commit and configuration before regenerating final tables.
2. Regenerate every manuscript number from machine-readable aggregate outputs; do not hand-edit coefficients.
3. Include negative and null results, sample restrictions, measurement non-equivalence and failed validation gates.
4. Provide a reproducibility package containing scripts, environment lock/version information, configuration, aggregate reports and a README; exclude individual-level CES/SCE data and identifiers.
5. Confirm the target journal's scope, word limit, reference style, ethics/data policy and any article-processing charges before submission.

## Present decision

Both manuscripts are advanced empirical drafts, **not yet submission-ready**. The WPIV closure depends first on the running same-sample identification diagnostic and cross-country pipeline. The Psychobusiness closure depends mainly on the final metadata/variable appendix, complete-case reconciliation, robustness freeze and public reproducibility package. No manuscript should be labelled “ready for publication” until all applicable gates above are checked and the final frozen outputs reproduce its tables.
