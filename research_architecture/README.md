# Psychobusiness Research Architecture

This directory contains the initial scientific framework, methodological safeguards and agent specifications for the Psychobusiness research programme.

## Contents

- `FOUNDATION_V1.md`: foundational framework, including Annex A (minimum statistical protocol) and Annex B (provisional disciplinary positioning and originality criteria).
- `CRITICAL_REVIEW_BIBLIOGRAPHY_V1.md`: internal critical review, methodological priorities and a starter bibliography.
- `agents/AGENT_ARCHITECTURE_V1.md`: roles, contracts, workflow and governance.
- `agents/registry.json`: machine-readable registry of specialized roles.
- `predictive_mathematics/PPM_PROTOCOL_V1.md`: proposed protocol for leakage-safe forecast comparisons, uncertainty, calibration and drift.
- `predictive_mathematics/synthetic_validation.py`: deterministic synthetic smoke test for temporal splits and alternative data-generating processes.
- `predictive_mathematics/forecast_engine.py`: first standard-library expanding-window M0–M3 forecast engine with a naive persistence benchmark.
- `predictive_mathematics/SYNTHETIC_BENCHMARK_RESULTS_V1.md`: fixed-seed synthetic benchmark results, with explicit limits on interpretation.
- `predictive_mathematics/monte_carlo_benchmark.py`: multi-seed synthetic benchmark with paired incremental MAE/RMSE gains, inter-seed quantiles and explicit improvement/degradation frequencies.
- `predictive_mathematics/MONTE_CARLO_BENCHMARK_V1.md`: 100-seed pilot across two panel sizes and six DGP scenarios; descriptive software stress test only.
- `tests/test_forecast_engine.py`: tests for forward-only splits, common forecast samples, and synthetic null/weak/distributional/nonlinear cases.
- `tests/test_monte_carlo_benchmark.py`: deterministic tests for quantile summaries, gain direction and benchmark reproducibility.

## Current implementation status

These files define a research and software architecture; they do **not** claim that persistent autonomous agents are running. A first CI validation layer now checks task/output contracts, provenance fields, causal-claim identification metadata and allowed status transitions. The registry is declarative and can be used by a future orchestrator. Before enabling model-driven execution, the project must add a controlled runtime, tool permissions, task persistence, logs, retries, budget limits and human approval gates.

## Scientific status

The foundation is a provisional research framework, not an empirically validated discipline. Its distinctive contribution remains to be established against adjacent fields and through preregistered, reproducible comparisons. The methodological annex specifies minimum requirements for units of analysis, model comparisons, uncertainty propagation, out-of-sample validation and causal language. The PPM is a proposed cross-cutting methods programme; it has no empirical performance claim yet.

The bibliographic review distinguishes metadata checks from full-text review. A verified citation record does not imply that every claim in the cited work has been reviewed in full.

## Next implementation backlog

1. Expand the targeted literature review on heterogeneous beliefs, disagreement, subjective expectations, multilevel models and distributional statistics.
2. ~~Convert agent contracts into typed input/output schemas with validation tests.~~ Implemented in V1 with Draft 2020-12 schemas, valid/invalid fixtures and a pinned validator.
3. Implement a task queue and versioned scientific memory store.
4. ~~Add deterministic tests for provenance, status transitions and validation.~~ Initial deterministic tests are implemented; scientific audit gates still require human-reviewed criteria and broader adversarial fixtures.
5. ~~Add a first multi-seed PPM synthetic benchmark.~~ A 100-seed pilot across two panel sizes and six DGP scenarios is implemented; expand effect/noise grids, add a final holdout and use denser origins before interpreting operating characteristics. Continue toward leakage-safe forecast baselines and rolling-origin evaluation on audited real datasets.
6. Define data-source adapters with documented licensing, access and privacy controls.
7. Run a dry-run using synthetic data, including complex-survey replication and uncertainty propagation.
8. Only then consider a narrowly scoped live pilot, with explicit human approval and no modification of existing WPIV/CES analyses.

## Change-control rule

Changes to the scientific foundation must be versioned and reviewed. Empirical results, exploratory findings and theoretical proposals must remain separately labelled. Existing WPIV/CES analyses are maintained in their own workstreams and are not silently rewritten by this architecture.


## PPM V1.1 — sensitivity and holdout

- `predictive_mathematics/sensitivity_benchmark.py`: effect-size × measurement-noise grid, denser rolling origins, naive/M0–M3 incremental gains, and a strict final chronological holdout.
- `tests/test_sensitivity_benchmark.py`: deterministic smoke tests for the grid and holdout.
- `tests/test_forecast_engine.py`: tests for effect/noise controls and chronological separation.
- `tests/test_survey_weighted_ols.py`: tests for unregularized WLS by default and an explicitly requested ridge penalty.
- `predictive_mathematics/PPM_PROTOCOL_V1.md` §10: protocol for the new sensitivity and final-holdout checks.
- `.github/workflows/ppm-sensitivity-benchmark.yml`: dedicated CI run; its definition is also registered on `main` so pushes to this PPM branch can trigger it.

The new sensitivity run is a synthetic software stress test. It does not establish predictive validity on real survey data. Survey-weighted inference remains blocked until the full sample design (weights, strata, PSUs/replicate weights and nonresponse adjustments) is available.

- `predictive_mathematics/PPM_SENSITIVITY_GRID_V1.md`: pre-specified effect/noise grid, origin density, holdout design and interpretation limits.

- `../docs/PPM_REVALIDATION_2026-12-16.md`: MasterSpectro PPM CI provenance, V1.1 work and pending validation status.

**État V1.1 au 16-12-2026 :** CI run `49744160050` terminé avec succès. Grille 144 cellules / 7 200 panels, holdout final 12 cellules / 600 panels. Artifact agrégé `16973553992` (SHA-256 `e9158aa3c062db91d83ce674356245cd073e36aedabb735ad895a7486ac24c14`). Voir le rapport `docs/PPM_REVALIDATION_2026-12-16.md` pour les résultats et les limites.

## PPM V1.2 — poids répliqués

- `survey_design/replicate_variance.py` : covariance générique à partir d'estimations répliquées ; les facteurs et le centrage doivent être fournis explicitement par la documentation du plan.
- `survey_design/tests/test_replicate_variance.py` : tests de formule et d'intégration WLS.
- `docs/PPM_REPLICATE_WEIGHT_DESIGN_V1.md` : contrat, formule et limites.
- `.github/workflows/ppm-survey-design.yml` : CI ciblée run `49745545137`, terminée avec succès le 16-12-2026.

Cette interface ne constitue pas encore une inférence valide sur une enquête réelle : aucune métadonnée de plan ni aucun poids répliqué officiel n'est branché.

## PPM V1.3 — propagation de l'incertitude psychométrique

- `predictive_mathematics/measurement_uncertainty.py` : tirages Monte Carlo conditionnels à des matrices de covariance des indicateurs psychométriques.
- `predictive_mathematics/tests/test_measurement_uncertainty.py` : identité sous covariance nulle, recalcul des variables dérivées, validation PSD, reproductibilité et contrat de sortie.
- `docs/PPM_MEASUREMENT_UNCERTAINTY_V1.md` : méthode, contrat d'entrée, hypothèses et limites.
- `.github/workflows/ppm-measurement-uncertainty.yml` : CI ciblée, run `49764206278` terminé avec succès ; artifact synthétique `16982511640` (30 cellules, 900 tirages).

La méthode accepte des matrices 3×3 par vague pour `psych_mean`, `psych_sd` et `psych_skew`. Les matrices peuvent être estimées à partir de poids répliqués officiels. Les erreurs entre vagues sont supposées indépendantes dans ce prototype ; les panels longitudinaux exigent une covariance intertemporelle conservée par réplications alignées. Aucune donnée réelle n'est branchée.

### V1.4 — covariance psychométrique conjointe

Le module accepte désormais une matrice de covariance 3T×3T pour préserver les dépendances intertemporelles entre les indicateurs moyenne, écart-type et asymétrie. Les facteurs de Cholesky sont pré-calculés une fois par exécution. La voie 3×3 par vague reste disponible avec son hypothèse d'indépendance temporelle explicite. Voir `docs/PPM_JOINT_TEMPORAL_MEASUREMENT_UNCERTAINTY_V1.md`.

La CI de l'extension V1.4 a réussi (run `49765063130`) ; artifact synthétique `16983375465` (30 cellules, 900 tirages).

Nouvelle exécution complète V1.1 : run `49764178491` réussi ; artifact `16982848205` (SHA-256 `646e685fb8852bb90d79afc4ab60b99f9e918833667394fbf5af6302ca1fe6e7`).


## PPM V1.5 — hypotheses alternatives et falsification

- `predictive_mathematics/alternative_hypotheses.py`: DGP séparés pour nul, effet moyen, seuil asymétrique, interaction contexte-psychologie, rupture de régime et état psychologique retardé.
- `predictive_mathematics/tests/test_alternative_hypotheses.py`: reproductibilité, échantillons de prévision communs, contrats de modèles et contrôle nul.
- `../docs/PPM_ALTERNATIVE_HYPOTHESES_V1.md`: hypothèses concurrentes, critères d'abandon, protocole de comparaison et références méthodologiques.
- `.github/workflows/ppm-alternative-hypotheses.yml`: CI dédiée avec tests et benchmark multi-graines.
  
Le banc V1.5 n'est qu'un falsificateur logiciel synthétique. Il ne démontre aucun mécanisme psychologique réel. La prochaine étape est de comparer ces candidats sur un jeu réel horodaté, avec plan d'enquête documenté et validation temporelle/géographique indépendante. Aucun modèle ne doit être retenu si son avantage disparaît face à la persistance ou à M0.

  
**V1.5 validation finale (16-12-2026) :** PR draft #5, run de tests/benchmark `49771210434` et workflow contrats `49771210645` terminés avec succès. Artifact `16985950868`, SHA-256 `ee13dfcee9d33082c6c095acceb648556045ff5c814e6ae83618dc9401c863dd`. Résultats et limites dans `docs/PPM_ALTERNATIVE_HYPOTHESES_V1.md`. Cette validation porte uniquement sur le comportement du logiciel sous DGP synthétiques déclarés ; elle ne valide pas empiriquement la Psychobusiness.

  
## Pilote empirique Togo — préparation des données

- `../docs/PPM_TOGO_EMPIRICAL_PILOT_DESIGN_V1.md`: protocole de transition vers des données réelles, limites temporelles des enquêtes et plan de validation.
- `data_sources/togo_pilot/dataset_registry.json`: registre des trois sources candidates (Afrobarometer Togo R10, EHCVM Togo 2021/22, Global Findex 2025 Togo). Le statut précise que les métadonnées ont été examinées mais que les microdonnées ne sont pas encore téléchargées.
- `data_sources/togo_pilot/variable_mapping_template.csv`: gabarit de dictionnaire de variables et de plan d'enquête.

Aucune microdonnée n'est stockée dans GitHub. L'analyse réelle ne commencera qu'après validation du questionnaire, des codes, des dates, des poids, des strates et des grappes.


## PPM V2 — multivariate predictive core

A separate development branch, `research/ppm-v2-multivariate-core`, introduces:
- `predictive_mathematics/multivariate_engine.py`: chronological ridge forecasting, nested in-window penalty selection, per-outcome metrics, a predeclared normalized joint score, macro and persistence baselines, and single-psychometric-variable ablations.
- `predictive_mathematics/tests/test_multivariate_engine.py`: deterministic tests for predictor/outcome dimensional separation, ablations and DGP contracts.
- `predictive_mathematics/cross_sectional_engine.py`: weighted grouped holdout for single-round surveys; PSU-level splits, stratum-aware assignment, train-only scaling and weighted ridge metrics.
- `predictive_mathematics/tests/test_cross_sectional_engine.py`: tests for PSU isolation, deterministic splits, weights and multi-outcome scoring.
- `predictive_mathematics/survey_data_audit.py`: local CSV audit CLI; returns aggregate diagnostics, file hash and missingness/weight/date checks without exporting respondent rows.
- `predictive_mathematics/tests/test_survey_data_audit.py`: tests for target leakage, cluster/stratum consistency, weights and date diagnostics.
- `data_sources/togo_pilot/variable_mapping_template.csv`: codebook-confirmed candidate items and explicit fields still awaiting raw-file verification.
- `../docs/PPM_V2_MULTIVARIATE_PROGRAMME.md`: mathematical model taxonomy, falsification hypotheses and empirical validation contract.
- `../docs/PPM_AFROBAROMETER_TOGO_R10_AUDIT.md` and `../docs/PPM_TOGO_R10_TARGET_PREREGISTRATION_DRAFT.md`: official Round 10 codebook/questionnaire audit and cross-sectional target design.
- `.github/workflows/ppm-v2-multivariate.yml`: dedicated synthetic CI benchmark.

The initial synthetic suite declares ten mechanisms: null, shared latent signal, independent dimensions, suppressor structure, context interaction, nonlinearity, cross-lag, heterogeneity, correlated outcome innovations and a polarization proxy. It is a software stress test only. The current multi-output ridge has separable per-target losses; it does not yet establish an advantage for genuine multi-task learning. A subsequent stage must compare shared-rank/covariance models against independent target models.

No CES/WPIV confirmatory analysis or microdata are modified or committed.
