# Audit transversal des preuves et de la maturité scientifique — 16 décembre 2026

**Branche :** `research/psychobusiness-evidence-audit-v1`  
**Périmètre :** registre des preuves, manuscrit consolidé, cadrage scientifique, programme PPM V2 et exécutions GitHub Actions consultées.  
**Statut :** audit documentaire et de traçabilité ; ne constitue ni une revue scientifique indépendante, ni une réplication des analyses.

## 1. Conclusion de l'audit

Le dépôt contient un programme de recherche déjà substantiel : résultats WPIV/CES documentés, tests logiciels et simulations reproductibles, manuscrit structuré en six parties, hypothèses réfutables et limites explicites. Plusieurs résultats empiriques internes à la CES sont prometteurs, notamment des ponts statistiques interblocs et des gains prédictifs pour certaines issues.

Cependant, les éléments actuellement vérifiés ne permettent pas de conclure que Psychobusiness est une discipline autonome validée, qu'un construit latent global existe, que les relations sont causales, ni que les gains se transportent à des données indépendantes. La conclusion scientifique défendable reste : **programme interdisciplinaire de recherche en construction, avec résultats empiriques partiels et hétérogènes**.

Aucun critère de clôture global n'est déclaré satisfait dans cet audit.

## 2. Contrôles effectués

### 2.1 Traçabilité des workflows

Les runs suivants ont été relus via leurs résumés de jobs et d'étapes :

| Run | Workflow | Résultat vérifié | Portée réelle |
|---|---|---|---|
| 49808018522 | PPM V2 multivariate falsification | Succès ; tests unitaires, holdout transversal pondéré, audit CSV local et suite DGP exécutés | Comportement logiciel sous scénarios déclarés |
| 49808018311 | Psychobusiness contract tests | Succès ; schémas, gates, scénarios synthétiques, moteur M0–M3 et Monte-Carlo exécutés | Contrats et reproductibilité technique |
| 49791228387 | PPM alternative hypotheses and falsification | Succès ; tests, régression et benchmark multi-seeds exécutés | Falsification synthétique des candidats |
| 49791228487 | Psychobusiness contract tests | Succès ; mêmes contrôles contractuels exécutés | Contrats et tests logiciels |

Ces exécutions ne démontrent pas la validité empirique des hypothèses. Elles ne remplacent ni un test sur données réelles indépendantes, ni une revue méthodologique externe.

### 2.2 Manuscrit

L'artefact `book/BOOK_AUDIT_REPORT.json` rapporte un audit structurel réussi : six parties, 30 chapitres, deux annexes, 18 147 mots, bibliographie présente et zéro placeholder éditorial. Le manuscrit consolidé est donc structurellement assemblé.

L'audit structurel ne vérifie pas automatiquement :
- la fidélité de chaque chiffre aux rapports sources ;
- la justesse de chaque interprétation statistique ;
- l'exhaustivité et la précision des références ;
- les droits de publication et de commercialisation des résultats dérivés de microdonnées ;
- la qualité de la relecture scientifique et éditoriale.

Le manuscrit reste un brouillon de recherche, non un ouvrage prêt à publier.

## 3. État des preuves par niveau

| Niveau | Éléments documentés | Statut prudent |
|---|---|---|
| Fondements conceptuels | Définition opérationnelle, frontières avec les disciplines voisines, hypothèses réfutables | En construction ; originalité non établie par revue systématique exhaustive |
| Formalisation mathématique | Entropie normalisée, dispersion pondérée, gain prédictif, formulations de modèles | Définitions et objectifs formalisés ; les propositions ne constituent pas toutes des théorèmes démontrés |
| Logiciel | Tests unitaires, contrats, audits de données, pipelines reproductibles | Plusieurs suites CI vérifiées avec succès |
| Simulation | DGP nuls et alternatifs, multi-seeds, comparateurs et tests synthétiques | Falsification logicielle utile ; aucune preuve de validité réelle |
| Mesure psychométrique | Diagnostics de connaissance financière et CFA ordinale de confiance consignés dans le registre | Limites explicites : KR-20 faible pour les quatre items de connaissance ; invariance complète et facteur réflexif unique non établis pour la confiance |
| Résultats WPIV confirmatoires France | H1 et H2 non soutenues dans la spécification pondérée gelée ; test conjoint non significatif | Résultats nuls à conserver ; ne pas les requalifier |
| Résultats WPIV internationaux | Association négative rapportée pour l'incertitude individuelle dans deux cohortes ; dispersion collective non significative | Associations exploratoires, non causales, à répliquer |
| Prédiction WPIV | Holdout temporel sans amélioration matérielle de M3 sur M0 | Valeur prédictive incrémentale non démontrée dans ce test |
| CES multivariée | Deux ponts canoniques interblocs reproduits sur trois vagues ; résultats LOCO positifs sur certaines issues | Structures associatives internes à la CES ; pas de facteur latent global ni de réplication indépendante |
| CES prédictive | Gains de certaines variables Background sur Monthly et LOCO favorables pour quatre issues sur six, négatifs sur deux | Prometteur mais interne à la même enquête ; incertitude des différences à compléter |
| NY Fed SCE | Pont partiel entre connaissances objectives et dispersion des anticipations d'inflation | Validation externe partielle d'un sous-mécanisme, pas une réplication exacte de WPIV/CES ni une preuve causale |
| Afrobarometer Togo R10 | Questionnaire, codebook et fichiers audités ; absence d'identifiants PSU/strates authentifiés dans les fichiers examinés | Pilote exploratoire ; inférence design-based bloquée |
| Causalité | Pas de stratégie causale générale validée | Non démontrée |
| Réplication indépendante | Source externe partielle NY Fed ; pas encore de réplication indépendante complète de l'architecture et des hypothèses centrales | Porte G5 non franchie |
| Revue externe | Aucune évaluation indépendante formelle documentée dans les artefacts examinés | À réaliser |

## 4. Incohérences éditoriales à réconcilier

Le fichier `book/REGISTRE_DES_PREUVES.md` contient des états historiques successifs qui ne sont pas tous marqués comme remplacés :

1. La section 10 indique que les lots 5 et 6 sont en attente, alors que la section 15 indique que les six lots sont rédigés en version de travail et consolidés.
2. La section 5 décrit encore les lots 1 et 2 comme en cours, alors que les mises à jour ultérieures indiquent les six lots rédigés.
3. La section 10 indique un manuscrit d'environ 17 900 mots, alors que l'artefact structurel actuel donne 18 147 mots.
4. Le registre historique mélange des statuts « en cours au dernier contrôle » avec des mises à jour postérieures qui terminent plusieurs analyses.

**Correction éditoriale recommandée :** conserver l'historique, mais ajouter un tableau de statut courant daté en tête du registre et annoter explicitement les sections anciennes comme historiques/supersédées. Ne pas effacer les états antérieurs qui expliquent la chronologie.

## 5. Portes de validation — décision au 16 décembre 2026

| Porte | Décision d'audit | Motif |
|---|---|---|
| G0 — Gouvernance | Partiellement satisfaite, contrôle continu | Branches et PR séparées ; revue et fusion restent humaines |
| G1 — Fondements | Partielle | Cadrage comparatif et hypothèses présents ; revue de littérature exhaustive et expertise externe manquantes |
| G2 — Mathématiques | Partielle | Notations et définitions présentes ; preuves, contre-exemples et conditions d'identification à systématiser |
| G3 — Logiciel | Avancée | Plusieurs suites CI vérifiées ; audit de bout en bout de tous les workflows et environnements encore nécessaire |
| G4 — Simulations | Avancée | Benchmarks multi-seeds et DGP présents ; validité des DGP et couverture des cas adversariaux à évaluer indépendamment |
| G5 — Empirique indépendant | Non satisfaite | NY Fed SCE constitue un pont partiel ; réplication indépendante des hypothèses centrales et validation réelle prospective non achevées |
| G6 — Afrobarometer design-based | Bloquée | Métadonnées officielles de PSU, strates et variance absentes des fichiers examinés |
| G7 — Synthèse et revue externe | Non satisfaite | Manuscrit non relu par un comité indépendant ; droits, bibliographie et édition non clos |

## 6. Priorités de travail qui ne nécessitent pas d'intervention immédiate

1. Mettre à jour le registre des preuves avec un tableau de bord courant, sans supprimer l'historique.
2. Auditer mathématiquement chaque proposition formelle : hypothèses, domaine de validité, démonstration ou contre-exemple, et interprétation interdite.
3. Compléter les intervalles d'incertitude des gains prédictifs CES et les comparaisons avec références simples, sans réutiliser le holdout pour sélectionner les modèles.
4. Préparer un protocole indépendant préenregistré sur une source réelle admissible, distincte des échantillons ayant servi au développement.
5. Maintenir le pilote Afrobarometer en descriptif/exploratoire jusqu'à réception des identifiants et métadonnées officiels.
6. Réconcilier les statuts éditoriaux et vérifier les références une par une.
7. Obtenir les validations humaines nécessaires : revue par économètre, psychométricien, spécialiste des enquêtes et chercheur en psychologie économique.

## 7. Règle de communication scientifique

Toute communication publique doit distinguer :
- **résultat logiciel** : le code fonctionne sur les tests annoncés ;
- **résultat simulé** : le modèle récupère ou échoue à récupérer un mécanisme générateur déclaré ;
- **résultat empirique exploratoire** : association observée dans un échantillon réel ;
- **résultat confirmatoire** : test d'une hypothèse préspécifiée dans le dispositif prévu ;
- **validation externe** : reproduction sur une source indépendante comparable ;
- **causalité** : effet identifié par un design et des hypothèses défendables.

Aucun de ces niveaux ne doit être présenté comme équivalent à un autre.

## 8. Références internes auditées

- `book/REGISTRE_DES_PREUVES.md` — registre des preuves et mises à jour historiques.
- `book/BOOK_AUDIT_REPORT.json` — contrôle structurel du manuscrit.
- `book/FINAL_PUBLICATION_CHECKLIST.md` — critères scientifiques, bibliographiques, droits et édition.
- `docs/PSYCHOBUSINESS_AUTONOMOUS_EXECUTION_PLAN_2026-12-16.md` — invariants et portes G0–G7.
- `docs/PSYCHOBUSINESS_POSITIONING_AND_TESTABLE_CORE_V1.md` — définition, frontières et hypothèses.
- `docs/PPM_V2_MULTIVARIATE_PROGRAMME.md` — architecture mathématique et limites du PPM V2.

**Décision finale de cet audit :** poursuivre les travaux ; ne pas déclarer Psychobusiness scientifiquement achevé, validé comme discipline autonome, prêt à publication ou causalement démontré.


---

## Addendum — 17 December 2026

This addendum records new source and software evidence after the 16 December audit. It does not change the audit's central conclusion: Psychobusiness is a research programme in construction, not yet a validated autonomous discipline.

### 1. EHCVM longitudinal source discovery

The current EHCVM Togo 2021/22 Version 02 DDI and the INSEED multidimensional-poverty report provide additional evidence not captured in the previous audit:

- The EHCVM2 cover file documents `PanelHH`: 4,377 panel households and 2,085 non-panel households among 6,462 records in the catalogue dictionary.
- Retrospective identifiers `s00q07f1` and `s00q07f2` identify the 2018/19 cluster and household; `s00q07d` asks whether the household was interviewed in 2018/19.
- The INSEED report describes the two editions as a cohort panel.
- The two seasonal waves within each edition remain sample halves used to account for seasonality; they must not be mistaken for repeated interviews of the same household.

The DDI also clarifies that the 2018/19 baseline has two distinct weight roles: `ehcvm_ponderations_tgo2018` provides a cluster-level `hhweight` for 540 clusters, while `ehcvm_welfare_tgo2018` contains household-level `hhweight` for 6,171 households. In 2021/22, `ehcvm_ponderations_tgo2021` contains household-level `poids` for 6,462 records and a `panel` field. The cluster weight must never be broadcast to household rows; panel-specific weight adjustment remains unverified. This makes a cross-edition household panel analysis potentially admissible. It does **not** establish that the released files have been matched correctly. Actual linkage, duplicate/unmatched keys, attrition, replacements, wave effects, harmonization and panel-weight adjustments remain to be tested on authorized microdata.

The 2018/19 baseline is the World Bank catalogue 4298, Version 03 (`TGO_2018_EHCVM_v03_M`); the 2021/22 follow-up is catalogue 6279, Version 02 (`TGO_2021_EHCVM-2_v02_M`). The previously supplied catalogue 6521 URL is a different study (World Bank Group Country Survey 2024), not EHCVM, and is excluded from the EHCVM pipeline.

### 2. Software corrections and CI

- EHCVM weight contract now requires the official `poids` field from the household-weight file; `hhweight` alone cannot substitute for it.
- Conflicting weight aliases are explicitly counted and block the analysis contract.
- A cohort-linkage validator and synthetic contract tests were added. The validator does not read raw files, publish identifiers or claim an actual panel match.
- The cohort validator now requires explicit caller-supplied category codes for both `PanelHH` (panel/non-panel) and `s00q07d` (interviewed/not interviewed); no code mapping is inferred from DDI ranges.
- GitHub Actions run 49942550414 completed successfully with the full contract suite, explicit-code cohort tests, synthetic smoke tests, PPM engine and Monte-Carlo benchmark.
- GitHub Actions run 49941294289 completed successfully, including the full contract suite, EHCVM cohort-linkage tests, synthetic smoke tests and PPM engine.
- GitHub Actions run 49941042049 completed successfully, including EHCVM and Global Findex fixtures, PPM selection-stability benchmark (30 seeds), Monte-Carlo benchmark (100 seeds) and aggregate artefact upload.

These are software and simulation results only. They do not establish empirical validity of the psychological constructs or predictive performance on the Togolese population.

### 2.1. Lecture détaillée du nouvel artefact Monte-Carlo

Le ZIP `ppm-simulation-results` du run 49941042049 a été téléchargé et ses deux JSON agrégés inspectés. Le rapport dédié `docs/PPM_V2_MONTE_CARLO_AUDIT_2026-12-17.md` conserve les tableaux complets.

- Sous DGP nul, la sélection psychologique group-lasso est de 0,956 / 0,789 / 0,067 aux pénalités 0,03 / 0,10 / 0,30. Le Jaccard moyen correspondant est 0,967 / 0,864 / 0,720. La réduction des faux positifs s'accompagne donc d'une baisse de stabilité de sélection.
- Sous DGP nul, M3 vs M0 présente un gain MAE moyen de −0,009 (n=200) et −0,002 (n=350), avec une fréquence de gains positifs de 0,49 et 0,50 ; les gains RMSE moyens sont −0,015 et −0,004.
- Sous mesure bruitée, M3 vs M0 dégrade également en moyenne MAE (−0,013 / −0,006) et RMSE (−0,014 / −0,007).
- Sous dispersion, M3 vs M0 montre des gains MAE moyens +0,184 / +0,155 et RMSE +0,198 / +0,185 (n=200 / 350), dans les DGP synthétiques définis.

**Interprétation autorisée :** les mécanismes et les pénalités simulés déterminent fortement les résultats. Les fréquences sur graines ne sont pas des p-values, les DGP ne sont pas des observations de populations réelles et les variables synthétiques ne sont pas des mesures EHCVM ou Afrobarometer. Le résultat le plus utile est la démonstration que les variables mal mesurées peuvent dégrader la prévision et que la sélection group-lasso est sensible à la pénalité.

### 2.2. Afrobarometer R10 — exploratory out-of-region result

A separate reproducible benchmark was run on the user-supplied Togo R10 CSV. The official LPI was reconstructed from Q7A–Q7E (1,192 complete cases). A six-fold Leave-One-Region-Out Ridge benchmark compared M0 demographics, M1 national economic perceptions, M2 institutional trust and M3 pre-specified interactions; both `withinwt_ea` and `withinwt_hh` were used as separate sensitivity weights, with alpha 0.1/1/10/100.

At alpha 10, M1 yielded only a very small gain over M0 under `withinwt_ea` (MAE gain 0.0029; RMSE gain 0.0050) and degraded performance under `withinwt_hh`. M2 and M3 degraded the primary errors under both weights. The apparent M1 gain was heterogeneous across the six held-out regions and sensitive to weighting and penalty. Q4B/Q5B personal living-condition assessments improved fit but were excluded from primary models because they overlap conceptually with the LPI target.

Report and script:
- `docs/AFROBAROMETER_TOGO_R10_REGION_HELDOUT_EXPLORATORY_2026-12-17.md`
- `analysis/afrobarometer_togo_r10_region_holdout.py`
- GitHub Actions run 49943584467 passed 90 global tests (including the six new Afrobarometer target/predictor tests), EHCVM fixtures, PPM smoke tests and the 100-seed simulation.

**Interpretation:** negative/mixed exploratory evidence. No robust incremental predictive gain from national economic perceptions is demonstrated in this test. The analysis is a single cross-section and region-held-out check, not PSU-held-out or design-based validation; it is not a forecast of future economic outcomes and does not establish causality. It must remain visible as a falsifying result.

### 3. Current evidence status after addendum

| Gate | Updated status | Evidence boundary |
|---|---|---|
| G0 — Governance | In place, continuous audit | Branches and draft PRs retained; no automatic merges |
| G1 — Foundations | In progress | Comparative literature and construct boundaries still require independent review |
| G2 — Mathematics | In progress | Definitions and simulation tests expanded; not every proposition is a proved theorem |
| G3 — Software | Advanced; cited CI runs green | Test success establishes implementation contracts, not scientific truth |
| G4 — Simulations | Advanced, not closed | Multi-seed DGP benchmarks pass; external review of DGP coverage still needed |
| G5 — Independent empirical validation | Not satisfied | Afrobarometer is a cross-sectional exploratory pilot; EHCVM and Global Findex microdata not acquired/analysed |
| G6 — Afrobarometer design-based inference | Blocked | Authenticated PSU/strata/variance metadata remain unavailable in the audited exports |
| G7 — Synthesis and external review | Not satisfied | No independent full replication or formal external scientific review |

### 4. Revised next empirical sequence

1. Obtain authorized EHCVM 2018/19 Version 03 and 2021/22 Version 02 files.
2. Validate the retrospective household links and quantify the matched panel, attrition, replacement and missingness patterns without exporting identifiers.
3. Verify the code mapping for `s00q07d`, wave definitions, weights, deflators and subjective-outcome harmonization before pre-registering a longitudinal test.
4. Obtain Global Findex respondent-level data only through the authorized catalogue flow; use public country aggregates separately.
5. Extract BCEAO EDEN series with units, frequency, vintage and extraction metadata.
6. Keep CES France, Afrobarometer Togo, EHCVM Togo and Global Findex analyses separate until comparability and transportability are tested.

**Audit decision unchanged:** G5, G6 and G7 remain open. No claim that Psychobusiness has been empirically proven is authorized by the new documentation or CI runs.
