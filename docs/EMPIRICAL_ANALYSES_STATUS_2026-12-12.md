# Empirical analyses status — 12 December 2026

**Branch:** `research/psychobusiness-multivariate-validation`  
**Purpose:** evidence-based status of the five reviewer-objection analyses listed in `PRE_SUBMISSION_AUDIT_PLAN_2026-12-11.md`.  
**Rule:** only a reproducible model output or a documented independent calculation can close an analysis. Existing prose is not treated as a new empirical result.

## Results verified from existing artifacts

### A1.3 — Exact unweighted WPIV H1 estimate

**Status: Verified.**

Source: successful WPIV pipeline run [48654085370](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370), artifact `wpiv-audit-reports`, file `20261210T214202Z/unweighted_sensitivity.json`, individual-sample M2.

- Same complete-case sample as the weighted reference: N = 140,352 observations.
- Unweighted H1 coefficient on normalized entropy: β = −0.348292.
- Respondent-clustered standard error: 0.157518.
- 95% Wald interval (normal approximation): [−0.657027, −0.039558].
- p = 0.027028.
- This is a re-estimation of the same panel without WGT, not an independent replication. The survey-weighted primary estimate remains β = −0.2549, p = 0.154.

The WPIV manuscript, writing pack and pre-submission audit table have been updated with the exact estimate.

### A2.1 — Regularization-penalty grid: partial evidence only

**Status: In progress; not closed.**

Source: successful CCA run [48595219038](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219038), artifact `psychobusiness_regularized_cca_wave81.json`.

The artifact records inner-validation first-component correlations for penalties 0.01, 0.03, 0.1, 0.3, 1.0 and 3.0 across three outer partitions. The best inner-validation penalty varies by split:
- Weighted: 3.0, 0.01, 1.0.
- Unweighted: 0.3, 0.01, 0.1.

Held-out canonical-correlation medians are 0.2579 and 0.1752 for the first two weighted components, and 0.2825 and 0.1847 unweighted. These are the selected-model test summaries, not a full held-out performance comparison for every penalty. A local audit of the three inner-validation splits gives mean first-component correlations across λ = 0.01, 0.03, 0.1, 0.3, 1 and 3 of 0.2125, 0.2127, 0.2134, 0.2144, 0.2145 and 0.2120 weighted; and 0.2462, 0.2462, 0.2462, 0.2457, 0.2421 and 0.2350 unweighted. The selected λ varies across splits (weighted 3, 0.01, 1; unweighted 0.3, 0.01, 0.1), consistent with a relatively flat objective at lower penalties and no single stable optimum. The article now reports this descriptive sensitivity. The artifact does not provide component-wise outer-test correlations for every candidate λ, so the full held-out penalty comparison remains open. A supplementary country-level meta-analysis excluding France was also calculated from stored country estimates, but it is not a substitute for the exact pooled leave-France-out regression (details in `SUPPLEMENTARY_AUDIT_CALCULATIONS_2026-12-12.md`).

## Analyses still requiring new calculations

### A1.1 — International cohorts excluding France

**Status: Open; reproducible implementation added, not executed.** The current six- and eleven-country international estimates include France. A new script, `scripts/run_pending_reviewer_sensitivities.py`, downloads the official 2020–2021 monthly CES files when absent (matching the existing WPIV pipeline's source URLs), refreshes the aggregate comparability audit, and reuses the frozen cross-country loader, country-wave grouping and fixed-effects estimator to estimate both cohorts after excluding France. It reports pooled country-wave FE estimates directly; it does not substitute a meta-analysis of country-specific coefficients.

### A1.2 — Endpoint-excluded / trimmed sensitivity

**Status: Open; reproducible implementation added, not executed.** The same script runs the frozen French WPIV pipeline twice: the baseline and a sensitivity in which C1120 values exactly equal to −100 or +100 are set missing before group means and dispersion are constructed. The panel rows are retained to preserve consecutive-wave outcome linkage. It exports exclusion counts, complete-case sizes and weighted H1/H2 estimates, and includes a check against the frozen H1 baseline (N = 140,352; β = −0.2549088251).

### A2.2 — Standard errors / confidence intervals for the total SCE score

**Status: Open; reproducible implementation added, not executed.** The SCE bridge script now computes 999 respondent-level nonparametric bootstrap replicates for each weighted mean score (numeracy, financial literacy and the seven-item exploratory total). It reports the point estimate, bootstrap standard error and percentile interval. This is explicitly labelled an approximate respondent-bootstrap interval, not a design-based SCE variance estimate; it does not account for panel recruitment, calibration, stratification or replicate-weight variance.

## Execution and manuscript decision

The repository branch contains the large CES monthly CSVs for 2022–2026 and the Background CSV under `data/raw/`; the official 2020–2021 monthly files are downloaded at execution time by the existing workflow and now by the new sensitivity runner when absent. The connector can inspect repository metadata and retrieve existing workflow artifacts, but the multi-hundred-megabyte row-level files are not mounted in the local Python runtime, and the connector has not provided a way to stream them into that runtime for direct estimation. The SCE workbooks are downloaded by the existing analysis script when it is run in its configured environment. No new GitHub Actions workflow was triggered for this audit.

Accordingly, only A1.3 is closed from existing output; A2.1 remains partially evidenced; A1.1, A1.2 and A2.2 remain open until the new scripts are executed and their outputs independently checked. The two manuscripts must remain empirical working drafts and must not be labelled submission-ready until the remaining analyses and other release gates are completed. No uncomputed result has been inserted into either article.


## Update — 17 décembre 2026 : exécution des sensibilités A1.1 et A1.2

Source : workflow réussi [49725222077](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49725222077), artefact `psychobusiness-pending-reviewer-sensitivities` (ID 16968856810). Le JSON a été téléchargé et contrôlé directement. Les fichiers mensuels CES 2020–2026 et le module Background ont été audités ; les résultats ci-dessous proviennent des estimations agrégées de l'artefact.

### A1.1 — Cohortes internationales sans la France

**Statut : exécuté et vérifié.** Il s'agit de réestimations groupées avec effets fixes pays × vague, pondération WGT et erreurs-types clusterisées par répondant ; ce ne sont pas des méta-analyses de coefficients pays.

| Cohorte de référence | Pays conservés | N H1 | β(U_it), M2 | p | β(U_it), M3 | p | β(D_loo), M3 | p |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Cohorte de six pays, France exclue | BE, DE, ES, IT, NL (5 pays) | 571 085 | −0,4037 | 0,000105 | −0,3947 | 0,000155 | −0,00549 | 0,711 |
| Cohorte de onze pays, France exclue | AT, BE, DE, EL, ES, FI, IE, IT, NL, PT (10 pays) | 592 784 | −0,2228 | 0,0435 | −0,2241 | 0,0495 | −0,00594 | 0,667 |

Le coefficient de l'incertitude individuelle reste négatif dans les deux cohortes sans la France ; sa significativité dépend de la composition de la cohorte et de la période disponible. Le coefficient de désaccord collectif reste non significatif dans les deux modèles. Ces résultats soutiennent une association conditionnelle exploratoire pour U_it, pas une causalité ni une généralisation universelle.

### A1.2 — Exclusion des valeurs extrêmes −100/+100 de C1120

**Statut : exécuté et vérifié.** Les valeurs exactement égales à −100 ou +100 sont rendues manquantes avant la construction des statistiques de groupe. Le panel conserve les lignes afin de ne pas casser les liens temporels.

| Spécification | N | β(U_it) | p | β(D_loo) | p |
|---|---:|---:|---:|---:|---:|
| Référence pondérée | 140 352 | −0,25491 | 0,1536 | +0,00750 | 0,8019 |
| −100/+100 exclus | 140 287 | −0,22579 | 0,2025 | +0,01309 | 0,7186 |

Le contrôle de reproduction confirme exactement l'effectif de référence (140 352) et le coefficient H1 de référence (−0,2549088251, tolérance 10⁻⁸). L'exclusion retire 65 observations de l'échantillon complet estimé ; 162 lignes contenant une valeur extrême sont identifiées dans les données de caractéristiques. Les conclusions H1/H2 ne changent pas : aucun coefficient n'est significatif à 5 % dans cette sensibilité.

### État révisé des cinq analyses

- **A1.1 : clôturée** — réestimation groupée hors France réalisée.
- **A1.2 : clôturée** — sensibilité aux bornes réalisée et contrôle de reproduction réussi.
- **A1.3 : clôturée** — estimation non pondérée exacte déjà vérifiée.
- **A2.1 : partielle** — grille de pénalisation CCA documentée, mais comparaison complète hors échantillon pour chaque pénalité toujours absente.
- **A2.2 : ouverte** — erreurs-types et IC du score SCE total par bootstrap répondant (999 réplications prévues) non encore vérifiés dans un artefact.

**Décision éditoriale :** intégrer A1.1 et A1.2 au supplément de robustesse et à la synthèse empirique, sans transformer les manuscrits en articles prêts à soumettre. A2.1, A2.2, l'audit d'identification économique et les conditions de diffusion restent des portes de contrôle.


### Update — 17 décembre 2026 : clôture de A2.2

Source : workflow réussi [49724893316](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49724893316), artefact `nyfed-sce-external-bridge-validation` (ID 16964653748), téléchargé et vérifié directement.

**A2.2 : clôturée pour l'estimation bootstrap répondant prévue.** Les deux extractions SCE (2025–2026, N = 1 551 nouveaux répondants complets ; archive 2020–2024, N = 8 184) comportent 999 réplications bootstrap réussies pour chacun des trois scores pondérés. Le score exploratoire à sept items présente :
- 2025–2026 : moyenne pondérée 5,3502 ; SE bootstrap 0,05434 ; IC95 % [5,2410 ; 5,4551].
- 2020–2024 : moyenne pondérée 5,3337 ; SE bootstrap 0,02391 ; IC95 % [5,2877 ; 5,3792].

Les scores de numératie et de littératie financière sont également documentés avec leurs SE et IC dans `NYFED_SCE_EXTERNAL_BRIDGE_RUN_49724893316.md`. Ces intervalles sont des approximations bootstrap au niveau répondant, non des variances design-based SCE.

**État révisé :** A1.1, A1.2, A1.3 et A2.2 sont clôturées selon leurs protocoles respectifs ; A2.1 demeure partielle, car la comparaison hors échantillon pour chaque pénalité CCA n'est pas encore disponible. Les diagnostics d'identification économique sur l'échantillon M3 commun restent à exécuter et examiner. Les manuscrits restent des drafts empiriques.


### Update — 17 décembre 2026 : diagnostics d'identification économique exécutés

Source : pipeline WPIV réussi [49729106214](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49729106214), artefact `wpiv-audit-reports` (ID 16970198853), fichier `economic_identification_diagnostics.json`, téléchargé et inspecté directement.

**Diagnostic exploratoire : exécuté et vérifié.** M0–M3 ont été réestimés sur le même échantillon français (N = 140 352 ; 13 475 répondants ; 77 vagues). Les gains de R² within sont très faibles : M0→M1 +0,000376 ; M1→M2 +0,0000588 ; M2→M3 +0,00000752. Les tests incrémentaux donnent p = 0,184 pour C1120, p = 0,154 pour U_it et p = 0,960 pour le bloc groupal (μ_loo, D_loo). La covariance répondant × cellule quintile-vague conserve des résultats non significatifs (p = 0,161 pour U_it ; p = 0,785 pour D_loo).

U_it est empiriquement variable (86,3 % des répondants ayant au moins deux observations présentent une variation) et sa corrélation partielle pondérée avec C1120 après contrôles et effets fixes est −0,132. La matrice transformée est de rang complet (11/11), nombre de condition 3,55. Ces diagnostics soutiennent une séparabilité statistique partielle, mais pas une validité psychométrique ni un effet explicatif incrémental démontré.

Précision : l'effectif efficace minimal des cellules analytiques après complete-case est 88,85, alors que le seuil 100 a été appliqué à la construction des statistiques de groupe avant cette restriction. Cette différence est désormais explicitée dans le rapport.

Rapport complet : `WPIV_ECONOMIC_IDENTIFICATION_DIAGNOSTICS_RUN_49729106214.md`.

### État révisé des analyses de contrôle

- A1.1, A1.2, A1.3 : clôturées.
- A2.2 : clôturée pour le bootstrap répondant approximatif prévu ; aucune variance design-based SCE n'est revendiquée.
- A2.1 : partielle ; le tableau complet des performances hors échantillon pour chaque pénalité CCA reste à produire.
- Diagnostics d'identification économique WPIV : exécutés et documentés ; ils ne soutiennent pas H1/H2 dans l'échantillon français.
- Les manuscrits restent des drafts empiriques ; aucune preuve de causalité ou de validation globale de Psychobusiness n'est revendiquée.
