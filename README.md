# PSYCHOBUSINESS — WP IV

This repository implements the empirical protocol in `WP_IV_Protocole_Empirique_CES_v0_2.docx`.

## Research design

- Main population: CES respondents in France.
- Monthly microdata; C1150 through wave 30 and C1152 from wave 31.
- Harmonize both instruments to six common inflation scenarios before calculating entropy.
- Individual subjective uncertainty: normalized six-bin Shannon entropy, U_it.
- Group disagreement: WGT-weighted standard deviation of C1120 within income quintile x wave, D_g_t.
- Group mean and disagreement are calculated leave-one-out for each respondent.
- Primary outcome: C6120 at t+1 (household spending expectation, not realized consumption).
- Secondary outcome: C6020 at t+12 if panel continuity permits.
- Models M0–M3 with respondent and wave fixed effects; respondent-clustered standard errors. H1 uses the individual complete-case sample; H2/M3 uses the subset with eligible quintile-wave cells (effective N ≥ 100).
- Temporal holdout: last 12 waves; no random train/test split.
- Robustness: weighted/unweighted estimates, two-way clustering sensitivity, and separate leave-one-out weighted IQR/MAD M3 alternatives.
- Quarterly labour-market extension: Q2302 (job-finding probability among respondents classified unemployed) and Q2352 (job-loss probability among respondents classified employed), each referring to the next three months. These outcomes are estimated separately and never interpreted as realised transitions.

## Important data coverage limitation

The workflow retrieves the official ECB monthly 2020–2021 and quarterly 2020–2025 files at run time; the quarterly 2026 file is versioned in the repository. Quarterly job-probability models require exact respondent-and-wave matching to monthly U_it/D_g_t measures. The analysis records match rates and will remain blocked or report insufficient data if the quarterly panel is not adequate. Do not interpret Q2302/Q2352 as observed job transitions or as official unemployment measures.

## Run

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/run_wpiv.py --config config/study.yml --model-config config/model_spec.yml
```

GitHub Actions executes the tests and pipeline on relevant pushes and manual dispatch. Outputs are written to `outputs/<UTC-run-id>/` and contain aggregate results only. No respondent-level panel data or identifiers are exported.

## Outputs

- `data_audit.json`: file hashes, coverage, missing columns, probability validity and exclusions.
- `wave_descriptives.csv`: wave-level sample and descriptive summaries, with calendar month mapping.
- `panel_models.json`: M0–M3 coefficients, uncertainty and H1/H2 tests.
- `two_way_cluster_sensitivity.json`: respondent and wave clustered standard errors.
- `unweighted_sensitivity.json`: unweighted model sensitivity.
- `temporal_holdout.json`: final 12-wave temporal evaluation.
- `secondary_analyses.json`: C6020 t+12 panel estimates, post-wave-32 monthly EMP_STATUS sensitivity, and exploratory B4050/B4100 correlations.
- `quarterly_employment_analysis.json`: separate Q2302/Q2352 models, exact-key match audit, eligible-to-complete-case attrition, quarterly wave coverage, repeated-respondent/singleton counts, within-person variation diagnostics, and aggregate-only estimates.
- `cross_country_comparability.json`: aggregate-only coverage and measurement audit for the six-country 2020 cohort and eleven-country wave-28+ cohort. It reports D_gt measurement support separately from joint-core support, country-wave coverage, native probability-grid validity and duplicate country × respondent × wave checks.
- `cross_country_estimation.json`: country-specific and pooled M0–M3 estimates after the comparability gate, including next-consecutive-wave C6120 outcomes, respondent and country-wave fixed effects, respondent-clustered and respondent/country-wave two-way clustered standard errors, country-coefficient heterogeneity diagnostics, and the strict M3 complete-case effective-N sensitivity. The strict sensitivity recomputes WGT effective N in each exact M3 country × wave × income-quintile cell and retains cells with effective N ≥ 100. Runs 70, 73, 78 and 81 passed; aggregate-only reports are published as GitHub Actions artifacts. International estimates remain exploratory and separate from the French confirmatory benchmark.
- Run 74 passed end-to-end, including scientific unit tests, CES audits, comparability gate, cross-country estimation and aggregate-only artifact upload. It adds a pooled weighted strict-sample interaction test of equality of early/late U_it slopes, with respondent and country × wave fixed effects and respondent-clustered standard errors. The late-minus-early slope difference is +0.5504 (SE = 0.1402, p = 0.000087) in the six-country cohort (split at wave 46), but −0.0397 (SE = 0.1463, p = 0.786) in the eleven-country cohort (split at wave 55). Thus, evidence of temporal slope heterogeneity is cohort-dependent, not a general cross-country result. The unweighted strict-sample M3 estimates remain negative and significant for U_it (six countries: β = −0.3529, p < 0.001; eleven countries: β = −0.2093, p = 0.019), while D_gt remains insignificant (p = 0.290 and 0.201). These are exploratory sensitivity analyses, not causal tests; see manuscript §7.4.
- Run 77 passed end-to-end (commit `42c5d3052a0cd268ff48df38e1d666dc39cc1a11`; [workflow run 77](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48410824397)). It adds pre-specified temporal-cutoff sensitivity (common predictor-wave cutoffs 40, 46, 55 and 65; at least eight waves per period) and leave-one-country-out (LOCO) re-estimation of the strict-sample early/late interaction. In the six-country cohort, the late-minus-early U_it slope difference is positive and significant at cutoffs 40 (+0.6499, p < 0.001) and 46 (+0.5504, p < 0.001), but not at 55 (+0.1906, p = 0.160) or 65 (+0.0574, p = 0.722). In the eleven-country cohort, none of the four cutoff tests is significant (differences +0.2739, +0.2292, −0.0397 and −0.1309; p = 0.092, 0.148, 0.786 and 0.439). At the cohort-median split, six-country LOCO interaction estimates remain positive and significant after each single-country exclusion (late-minus-early differences +0.3359 to +0.6738; all p ≤ 0.050), whereas none of the eleven-country LOCO estimates is significant (p = 0.587–0.982). This supports a cohort-specific temporal attenuation pattern in the six-country sample, not a common cross-country temporal effect. Cutoff and LOCO analyses are exploratory stability diagnostics, not causal break tests; they do not change the weighted full-period primary estimates or French confirmatory benchmark.
- Run 78 passed end-to-end on commit `aa1338f6d60d0cbf921c15ac5e7ccb002fe4f9d1` ([workflow](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48478722580); [aggregate-only artifact](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48478722580/artifacts/16371837054)). All scientific tests, French monthly/quarterly analyses, cross-country comparability checks, country-specific and pooled estimations, and artifact upload passed. The run-78 strict M3 estimates reproduce the earlier results: six-country U_it β = −0.3678 (SE = 0.0931, p < 0.001), D_gt β = −0.00715 (SE = 0.01376, p = 0.604), N = 659,711; eleven-country U_it β = −0.2285 (SE = 0.1086, p = 0.035), D_gt β = −0.01184 (SE = 0.01451, p = 0.414), N = 568,239. The French confirmatory estimates are also unchanged (H1 U_it β = −0.2549, p = 0.154; H2 D_gt β = +0.00750, p = 0.802). This is an end-to-end reproducibility confirmation, not a new independent sample or causal test.
- Run 81 passed end-to-end on commit `1cc7ded734eb15283c6b92ca3b53266efb591448` ([workflow](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48499901363); [aggregate-only artifact](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48499901363/artifacts/16386520906)). The workflow timeout is now 120 minutes. It validates the full French monthly/quarterly pipeline, international comparability audit, country-specific and pooled estimation, and aggregate-only upload.
- French confirmatory two-way clustering (respondent + wave) leaves the conclusions unchanged: H1 U_it β = −0.25491, respondent-clustered SE = 0.17864, p = 0.154; two-way SE = 0.17666, p = 0.149. H2 D_gt β = +0.00750, respondent-clustered SE = 0.02988, p = 0.802; two-way SE = 0.03168, p = 0.813. N = 140,352; neither hypothesis is supported at 5%. The joint Wald test is χ²(2) = 2.096, p = 0.351.
- International reference and strict M3 estimates were compared under respondent-only and respondent/country × wave two-way covariance. Six-country U_it remains negative and significant (reference β = −0.36417, two-way SE = 0.08782, p < 0.001; strict β = −0.36778, two-way SE = 0.09296, p < 0.001). Eleven-country U_it also remains negative and significant (reference β = −0.24043, two-way SE = 0.09973, p = 0.016; strict β = −0.22848, two-way SE = 0.10613, p = 0.031). Pooled D_gt remains insignificant in all four cohort/sample combinations (two-way p = 0.776, 0.620, 0.800 and 0.431). These are exploratory conditional associations, not causal effects.
- Run 81 reproduces the temporal-cutoff and LOCO checks. In the six-country strict sample, late-minus-early U_it differences are significant at cutoffs 40 (+0.6499, p < 0.001) and 46 (+0.5504, p < 0.001), but not 55 (+0.1906, p = 0.160) or 65 (+0.0574, p = 0.722). No eleven-country cutoff test is significant (p = 0.092–0.786). At the median split, six-country LOCO estimates remain positive and significant after each country exclusion (+0.3359 to +0.6738; p = 0.000005–0.050); none of the eleven-country LOCO estimates is significant (p = 0.587–0.982). This is cohort-specific and cutoff-sensitive, not a general structural-break result.
- The run-81 quarterly extension is validated: 75,227 French quarterly records across 26 waves, with 99.960% exact A0010 × A0030 matching to monthly measures. Q2302 has N = 3,001 / 1,301 respondents and weak within-person support (711 singletons); Q2352 has N = 41,167 / 10,717 respondents. Weighted M3 WPIV predictors are not significant under respondent-only or two-way clustering for either outcome. Both remain secondary/non-confirmatory subjective probabilities, not realised job transitions.
- `run_manifest.json`: software/config hashes and stage statuses.

## Economic identification audit

`docs/ECONOMIC_IDENTIFICATION_AUDIT.md` documents the implemented M0–M3 estimands, what respondent and wave fixed effects do and do not identify, the leave-one-out quintile × wave construction, the current run-81 interpretation, and the additional aggregate diagnostics required before making stronger claims. This is a design-level audit only: it does not change the frozen confirmatory specification or convert conditional associations into causal effects. The next step is a separate exploratory diagnostic stage on the exact French M3 sample.

## Exploratory economic identification diagnostics

The separate `scripts/economic_identification_diagnostics.py` stage is run by CI on the frozen French M3 complete-case sample. It compares M0–M3 on the identical sample, reports incremental tests and within-R² changes, respondent-level within-person support, partial U_it/C1120 correlation after controls and two-way fixed effects, leave-one-out cell support, transformed-design rank/conditioning, and respondent × income-quintile-wave cell clustered inference sensitivity. The JSON report is aggregate-only: no respondent identifiers or row-level residuals are exported. These diagnostics do not change the frozen confirmatory protocol and are not causal estimates. See [the economic identification audit](docs/ECONOMIC_IDENTIFICATION_AUDIT.md).

## Scientific safeguards

The code does not infer undocumented variable mappings, silently reallocate incomplete probability vectors, winsorize the primary sample, pool the old and new probability instruments without harmonisation, or interpret predictive associations as causal effects. The official CES terms prohibit re-identification and external individual linkage; only aggregate research outputs are retained.


## Psychobusiness multivariate validation

A separate exploratory research programme is documented in [the multivariate validation protocol](docs/PSYCHOBUSINESS_MULTIVARIATE_VALIDATION.md). Its first reproducible deliverable is an aggregate-only inventory of official CES metadata, generated by `scripts/audit_multivariate_metadata.py`. It is deliberately separated from the frozen confirmatory WPIV pipeline; no respondent-level data are exported.

A preliminary documentary inventory of official variable labels, response modalities and broad use periods is recorded in [the preliminary CES metadata audit](docs/CES_OFFICIAL_METADATA_AUDIT_PRELIMINARY.md). The metadata audit script searches both `data/metadata/` and `data/raw/`, and inspects CSV/XLSX tables inside ZIP archives rather than recording archive member names only. The final audit gate remains open until the official metadata archive and released module files are reconciled for country × wave availability, missingness and effective support.


## Psychobusiness — résultats empiriques multivariés (10 décembre 2026)

Le programme exploratoire a désormais dépassé l'inventaire initial : les rapports agrégés couvrent l'ACM Background, les anticipations qualitatives Monthly, les distributions probabilistes, la confiance institutionnelle, les associations Background–Monthly, leur réplication temporelle et leur hétérogénéité entre pays. La synthèse des résultats, de leurs limites et des travaux restant à valider est disponible dans [la synthèse empirique Psychobusiness](docs/PSYCHOBUSINESS_EMPIRICAL_SYNTHESIS.md).

Résultats centraux :
- ACM Background : N = 165 882 ; reproductibilité split-half des profils de contributions r = 0,994–1,000 sur les cinq premiers axes ; KR-20 des quatre items objectifs de connaissance = 0,462 (échelle non validée).
- ACM Monthly qualitative : cinq vagues 73, 76, 79, 80 et 81 ; inertie cumulée des cinq axes = 30,37–31,23 % ; profils temporels r = 0,914–0,998.
- Confiance institutionnelle : cinq items observés disponibles aux vagues 74, 77 et 80 ; alpha élevé et PCA descriptive ne suffisent pas à valider une échelle réflexive. La CFA unidimensionnelle est non acceptée après audit d'ajustement robuste.
- Vague 81 Background–Monthly : 19 272 cas complets, onze pays ; R² pondérés = 3,41–6,95 % ; holdout interne pondéré = 2,15–6,22 %.
- Réplication inter-blocs sur les vagues 73, 76 et 81 : partial R² des blocs de connaissance pour l'incertitude ERPS = 2,01–3,03 % ; partial R² confiance/inégalité pour l'anticipation des prix = 2,24–2,70 %.
- Modération pays vague 81 : directions ajustées communes sur les onze pays pour les associations principales, avec un gain explicatif des interactions pays limité (partial R² = 0,33–0,47 %).

Un test temporel strict a été exécuté avec succès : entraînement sur la vague 73, test sur la vague 81, avec résultats séparés pour les répondants récurrents et les nouveaux répondants. Run [48588071969](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588071969), script `scripts/run_psychobusiness_temporal_holdout.py`, workflow [.github/workflows/psychobusiness-temporal-holdout.yml](.github/workflows/psychobusiness-temporal-holdout.yml). L'entraînement compte 19 364 cas ; le test, 19 272 cas, dont 10 895 nouveaux répondants par rapport à la vague 73. Pour ces nouveaux répondants, les R² pondérés du modèle Background + pays sont positifs sur les six issues (1,77–4,03 %). Le gain de R² face au modèle pays seul est de +4,09 points (anticipation des prix), +4,72 (incertitude prix), +0,37 (anticipation immobilière), +2,78 (incertitude immobilière), +0,01 (anticipation revenus) et +3,46 (incertitude revenus). Le gain est donc substantiel pour certains outcomes, mais presque nul pour l'anticipation des revenus. Ce test est un transport temporel interne à la CES, pas une validation externe indépendante.

**Limite centrale :** les résultats soutiennent des structures descriptives reproductibles et des associations inter-blocs modestes ; ils ne valident pas encore une échelle psychologique générale, une typologie de ménages, un indice global, une prédiction individuelle opérationnelle ou une causalité. Le protocole WPIV confirmatoire demeure séparé et gelé.


Validation hors pays : le workflow [leave-one-country-out vague 81](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588712241) a également réussi. Chaque pays est prédit à partir des dix autres. Les R² pondérés agrégés sont positifs pour l'anticipation des prix (2,43 %), l'incertitude des prix (3,24 %), l'incertitude immobilière (2,26 %) et l'incertitude des revenus (2,28 %), mais négatifs pour l'anticipation des prix immobiliers (−1,94 %) et l'anticipation des revenus (−0,34 %). La transférabilité entre pays est donc partielle et dépend de l'issue.

Livrables rédigés :
- [Synthèse empirique Psychobusiness](docs/PSYCHOBUSINESS_EMPIRICAL_SYNTHESIS.md).
- [Manuscrit exploratoire CES multivarié](manuscript/PSYCHOBUSINESS_CES_MULTIVARIATE.md).
- [Protocole de validation multivariée mis à jour](docs/PSYCHOBUSINESS_MULTIVARIATE_VALIDATION.md).


Audit final : la CFA ordinale WLSMV à un facteur de confiance institutionnelle n'est pas acceptée (RMSEA robuste élevé dans l'ensemble, les pays, les vagues et split-half). Les cinq items restent des variables observées distinctes, sans score latent ni comparaison de moyennes nationales. Voir le [rapport CFA final](docs/monthly_wave80_trust_cfa_invariance.md).

- [Architecture gate et protocole de recherche des dimensions communes entre blocs](docs/PSYCHOBUSINESS_ARCHITECTURE_GATE.md) : hypothèses B1–B4, MFA équilibrée par bloc, validation hors échantillon et règles d'acceptation/refus.

- [Rapport MFA équilibrée Background–Monthly vague 81](docs/psychobusiness_block_balanced_mfa_wave81.md) : N = 19 272 ; première recherche de dimensions communes, sans facteur global partagé fort identifié.
- CCA régularisée hors échantillon et permutations intra-pays : résultats terminés sur les vagues 73, 76 et 81 ; les corrélations de test, intervalles bootstrap et diagnostics leave-one-country-out sont documentés dans [la synthèse CCA bootstrap](docs/psychobusiness_cca_bootstrap_validation.md), [la synthèse temporelle](docs/psychobusiness_regularized_cca_temporal.md) et [les résultats LOCO](docs/psychobusiness_loco_cca_temporal.md).

- [Stabilité temporelle des ponts CCA Background–Monthly (vagues 73/76/81)](docs/psychobusiness_regularized_cca_temporal.md) : deux associations interblocs répliquées, sous-espace stable, sans facteur latent global validé.
- [CFA ordinale de la confiance institutionnelle](docs/monthly_wave80_trust_cfa_invariance.md) : modèle réflexif unidimensionnel non validé ; cinq items conservés séparément.

- Validation leave-one-country-out de la CCA régularisée (vague 81) : [script](scripts/run_psychobusiness_loco_cca.py) et [workflow](.github/workflows/psychobusiness-loco-cca.yml), terminée ; voir également les rapports de stabilité temporelle et LOCO.

- [Résultats leave-one-country-out CCA (11 pays)](docs/psychobusiness_loco_cca_wave81.md) : deux ponts interblocs positifs et significatifs dans les onze pays, avec centrage intra-pays.
- [Architecture scientifique modulaire — synthèse des validations](docs/PSYCHOBUSINESS_ARCHITECTURE_GATE.md) et [synthèse empirique](docs/PSYCHOBUSINESS_EMPIRICAL_SYNTHESIS.md).

- [LOCO CCA sur les vagues 73/76/81](docs/psychobusiness_loco_cca_temporal.md) : transportabilité des deux premiers ponts interblocs dans les onze pays sur trois vagues.

- [Validité externe de la confiance institutionnelle](docs/monthly_wave80_trust_external_anchor_validity.md) : association modérée avec la confiance généralisée, faible avec l'inégalité perçue.

- [État scientifique consolidé de Psychobusiness au 10 décembre 2026](docs/PSYCHOBUSINESS_RESEARCH_STATUS_2026-12-10.md) : décisions par bloc, deux ponts interblocs, preuves et portes restantes.

- [Plan de validation externe ESS Round 11](docs/PSYCHOBUSINESS_EXTERNAL_VALIDATION_ESS11_PLAN.md) : source indépendante identifiée, correspondance exacte partielle des items et limites de réplication.

- [Pipeline bootstrap CCA](scripts/run_psychobusiness_cca_bootstrap.py) et [workflow multi-vagues](.github/workflows/psychobusiness-cca-bootstrap.yml) : incertitude des corrélations test et stabilité des structures sur les vagues 73/76/81.
- [Pipeline CFA ordinale corrigée](scripts/run_psychobusiness_ordinal_cfa_invariance.R) : identification catégorielle Wu–Estabrook et diagnostics des corrélations résiduelles.
- [Pipeline ESS11](scripts/run_ess11_external_trust_validation.R) : prêt à exécuter lorsque le fichier ESS Round 11 authentique est ajouté dans `data/external/`.

- [Validation bootstrap CCA — vagues 73/76/81](docs/psychobusiness_cca_bootstrap_validation.md) : 199 réplications par vague et pondération, intervalles positifs pour les deux premières composantes, troisième composante non retenue.

- [Plan de validation externe NY Fed SCE](docs/PSYCHOBUSINESS_EXTERNAL_VALIDATION_NYFED_SCE_PLAN.md) et [audit de schéma](scripts/audit_nyfed_sce_microdata.py) : microdonnées probabilistes indépendantes pour l'inflation, les revenus et les prix immobiliers.

- [Validation externe NY Fed SCE — QNUM et incertitude d'inflation](scripts/run_nyfed_sce_external_bridge_validation.py) : test indépendant partiel sur les nouveaux entrants du panel, avec score de numératie/littératie et Q9_iqr.

- [Validation externe NY Fed SCE — résultats agrégés](docs/psychobusiness_nyfed_sce_external_bridge_validation.md) : réplication partielle indépendante du lien numératie/littératie–incertitude d'inflation, avec sensibilité Q9_cent50 et variance Q9_var terminée (run [48601282449](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48601282449)).


### ESS Round 11 — acquisition API

Le pipeline ESS11 peut être lancé manuellement via GitHub Actions. Après connexion au portail ESS, enregistrer l'identifiant utilisateur du portail dans le secret de dépôt `ESS_API_USER_ID`, puis lancer le workflow `Psychobusiness ESS11 independent external trust validation`. L'API ESS bêta accepte le DOI `10.21338/ess11e04_2` et les formats CSV/Parquet/SPSS/Stata ; le paramètre `userId` sert au suivi statistique, pas à l'authentification. Certains fichiers volumineux peuvent ne pas être servis par l'API : en cas d'échec, télécharger le fichier depuis le portail et utiliser le pipeline local décrit dans [le plan ESS11](docs/PSYCHOBUSINESS_EXTERNAL_VALIDATION_ESS11_PLAN.md). Les microdonnées ne sont jamais committées ni exportées comme artefact ; seuls le rapport agrégé et le manifeste SHA-256 le sont.


## Manuscrits et clôture éditoriale

- [Manuscrit WPIV](manuscript/WPIV_manuscript_working_draft.md) — article confirmatoire français avec extensions internationales exploratoires.
- [Manuscrit Psychobusiness multivarié](manuscript/PSYCHOBUSINESS_CES_MULTIVARIATE.md) — architecture empirique modulaire, deux ponts interblocs et validation externe partielle NY Fed SCE.
- [Audit de préparation à la publication des deux articles](docs/PUBLICATION_READINESS_TWO_ARTICLES.md) — critères de fermeture scientifique, reproductibilité, données et soumission. Les manuscrits restent des versions de travail tant que les portes indiquées ne sont pas toutes franchies.


---

## Scientific status — 16 December 2026

Psychobusiness is being developed as a **modular, falsifiable empirical research programme**, not as a validated universal psychological scale or a causal theory.

### Evidence currently supported

- **Two cross-block CCA bridges:** country-stratified bootstrap (199 replicates per wave) supports two canonical associations across CES waves 73, 76 and 81. Leave-one-country-out CCA keeps both directions positive in all 11 countries across the three waves.
- **Partial predictive value of Background variables:** temporal holdout and leave-one-country-out tests show that some Background characteristics improve prediction of selected Monthly expectation outcomes beyond simple baselines.
- **Partial external bridge:** NY Fed Survey of Consumer Expectations data show a relationship between financial knowledge/numeracy and subjective inflation uncertainty, using measures different from the CES WPIV variables.

### Results that remain unsupported

- French confirmatory WPIV H1 and H2 are not supported in the frozen weighted specification.
- The WPIV M0–M3 temporal holdout shows no material predictive gain.
- Dynamic-panel sensitivity does not reverse the French null result.
- The financial-knowledge four-item score has low internal consistency (KR-20 = 0.462).
- Institutional-trust CFA/invariance diagnostics are mixed; a universal latent trust score is not established.
- No causal effect, universal latent Psychobusiness construct, global index or universal typology is validated.

### Current research documents

- [Evidence dashboard](docs/PSYCHOBUSINESS_EVIDENCE_DASHBOARD_2026-12-16.md)
- [Empirical synthesis](docs/PSYCHOBUSINESS_EMPIRICAL_SYNTHESIS.md)
- [Research status and validation history](docs/PSYCHOBUSINESS_RESEARCH_STATUS_2026-12-10.md)
- [Book plan and manuscript](book/README_PLAN.md)
- [Consolidated scientific manuscript](https://github.com/MasterSpectro/psychobusiness_wpiv/blob/research/psychobusiness-science-book-v1/book/PSYCHOBUSINESS_MANUSCRIPT_DRAFT.md)

**Interpretation rule:** reproducible code, statistically significant associations and predictive gains are distinct forms of evidence. None alone establishes causality or validates the entire Psychobusiness framework.
