# Registre d'admissibilité des variables et des sources — V1

**Date :** 17 décembre 2026  
**Statut :** registre de travail. Il ne certifie ni accès aux microdonnées ni présence effective des variables candidates.  
**Périmètre :** Togo et France ; coupes transversales, transitions de panel et séries temporelles agrégées.

## 1. Règle d'admissibilité

Aucune variable ne devient utilisable parce que son concept paraît plausible. Chaque champ doit être documenté depuis le questionnaire, le dictionnaire, le fichier de données et la documentation de plan de sondage correspondants. Tant que l'identifiant exact, le libellé et la période de référence ne sont pas vérifiés, le candidat conserve le statut `UNVERIFIED`.

Une variable destinée à un modèle temporel doit en plus posséder :
- une date de terrain ou de mesure ;
- une période de référence de la valeur mesurée ;
- une date de première disponibilité publique ou opérationnelle ;
- un millésime/version de la donnée réellement disponible à chaque origine ;
- une trace des révisions, imputations et transformations ;
- une preuve que l'information était disponible à l'origine de prévision.

**Date de terrain ≠ date de diffusion ≠ date de révision.** Une variable collectée avant une origine mais publiée après celle-ci est inadmissible à cette origine, sauf preuve d'un canal d'accès antérieur.

## 2. Constat documentaire confirmé

### 2.1 France — CAMME

La documentation Insee décrit CAMME comme une enquête mensuelle auprès des ménages, avec collecte téléphonique au cours des trois premières semaines du mois. Le plan est un panel rotatif de trois mois : les nouveaux ménages entrent chaque mois et les unités sont réinterrogées sur trois mois consécutifs. Les résultats agrégés sont calculés en soldes d'opinion et corrigés des variations saisonnières ; les coefficients saisonniers sont recalculés en fin de mois, ce qui peut réviser légèrement les valeurs historiques. Voir la [documentation méthodologique Insee](https://www.insee.fr/fr/metadonnees/source/serie/s1208/documentation-methodologique) et la [documentation statistique détaillée](https://www.insee.fr/fr/metadonnees/source/serie/s1208).

Conséquences :
1. CAMME est une candidate série temporelle agrégée mensuelle, sous réserve d'obtenir les séries historiques et de reconstituer les dates de publication/millésimes.
2. Le panel de trois mois ne constitue pas un panel individuel pluriannuel.
3. Les séries corrigées des variations saisonnières doivent être versionnées ; l'emploi de la dernière série révisée dans toutes les origines historiques créerait une fuite d'information.
4. Insee indique que les microdonnées complètes sont mises à disposition des chercheurs au cours de l'année N+1 via Progedo. Le calendrier et les conditions exactes d'accès doivent être vérifiés pour chaque millésime ; cela rend particulièrement important le décalage entre date de terrain et disponibilité effective des réponses individuelles.
5. Les agrégats publics mensuels et les microdonnées individuelles sont deux produits distincts et doivent avoir deux identifiants de source.

Les documents disponibles décrivent environ 1 700 à 2 000 réponses mensuelles selon les millésimes méthodologiques consultés. Le nombre exact doit être repris de la documentation attachée à chaque vague, et non figé comme constante.

### 2.2 France — SRCV / EU-SILC

L'Insee décrit SRCV comme une enquête annuelle fournissant des données transversales et longitudinales. Depuis la refonte de 2020, la durée du panel est de quatre ans. Les vagues historiques pré-2020 utilisaient un suivi pouvant atteindre neuf années. La refonte de 2020 a modifié questionnaires et chaîne de traitement ; les périodes pré- et post-2020 doivent donc rester séparées jusqu'à l'achèvement d'un audit de comparabilité.

Le questionnaire SRCV 2025 est publié dans la documentation de l'opération et l'échantillon 2025 est décrit comme environ 17 000 ménages répondants et 37 800 personnes de plus de 16 ans. Ces chiffres décrivent le millésime 2025, pas nécessairement les autres années. Références : [présentation SRCV 2025](https://www.insee.fr/fr/metadonnees/source/operation/s2277/presentation), [traitement statistique SRCV 2025](https://www.insee.fr/fr/metadonnees/source/operation/s2277/processus-statistique), [questionnaire et documents de collecte](https://www.insee.fr/fr/metadonnees/source/operation/s2277/processus-statistique).

Conséquences :
- Une transition individuelle ne peut être calculée qu'après vérification des identifiants longitudinaux, du statut de suivi, des poids longitudinaux, de l'attrition et des périodes de référence.
- Les quatre ans du panel récent ne démontrent pas une prévision individuelle à cinq ans.
- Les variables de revenu issues d'appariements administratifs doivent être distinguées des réponses déclaratives ; leur date de référence et leur disponibilité ne sont pas interchangeables.
- La présence d'un questionnaire annuel ne garantit pas la présence d'un item identique chaque année.

### 2.3 Togo — EHCVM, Afrobarometer, Global Findex

Le registre source Togo–France identifie les domaines candidats, mais les identifiants de variables restent volontairement non renseignés jusqu'à inspection des questionnaires et dictionnaires exacts. EHCVM 2021/22 comporte deux passages saisonniers et un sous-ensemble réinterrogé ; il faut distinguer les identifiants des ménages, les passages saisonniers et les réinterviews d'une vague à l'autre. Aucun panel complet ne doit être présumé.

Afrobarometer Togo R10 est traité comme une coupe transversale. La date de diffusion publique (27 février 2026) est postérieure à la collecte de novembre 2024 : cette vague ne peut pas servir de prédicteur historiquement disponible à la date de terrain 2024 dans une simulation de prévision en temps réel.

Global Findex doit être géré vague par vague comme coupes répétées irrégulières ; l'harmonisation des questions, de la population et des pondérations est une tâche empirique et non une présomption.

## 3. Schéma obligatoire du registre

Le fichier CSV associé fournit une ligne par couple source-version/famille de variables. Les colonnes obligatoires sont :
- identification : `source_id`, `source_version`, `country`, `wave_or_period` ;
- structure : `structure`, `unit_of_analysis` ;
- mesure : `concept_family`, `candidate_variable_id`, `question_or_measure`, `reference_period` ;
- calendrier : `fieldwork_start`, `fieldwork_end`, `public_release_date`, `revision_or_vintage_date` ;
- plan : `weight_variable`, `strata_variable`, `cluster_variable` ;
- conformité : `license_or_access_terms`, `harmonization_status`, `admissibility_status`, `blocking_issue`.

Les valeurs `TO_VERIFY`, `UNVERIFIED` et `not_started` sont des valeurs d'état explicites, jamais des valeurs imputées.

## 4. Statuts autorisés

| Statut | Signification |
|---|---|
| `UNVERIFIED` | Identifiant ou mesure non confirmé dans le questionnaire/dictionnaire |
| `DOCUMENTED` | Question, code et période de référence confirmés |
| `ACCESS_PENDING` | Variable documentée mais données non encore accessibles |
| `ADMISSIBLE_CROSS_SECTION` | Admissible uniquement pour coupe transversale |
| `ADMISSIBLE_PANEL_TRANSITION` | Identifiants, suivi, attrition et poids longitudinaux vérifiés |
| `ADMISSIBLE_TEMPORAL_ORIGIN` | Disponibilité à l'origine et millésime vérifiés pour une prévision |
| `REJECTED` | Fuite temporelle, mesure incompatible, droits non conformes ou défaut bloquant |

Le statut doit être attaché à une version précise de la source, pas à un concept abstrait.

## 5. Prochaines opérations, ordre strict

1. Obtenir les questionnaires, dictionnaires, fichiers de métadonnées et rapports de pondération des millésimes retenus.
2. Extraire automatiquement les noms de variables et libellés, puis faire une vérification humaine item par item.
3. Ajouter identifiants exacts, modalités, codes manquants, unités, poids, strates, grappes et dates.
4. Contrôler les identifiants de panel et les poids longitudinaux SRCV ; séparer 2004–2019 et 2020+.
5. Contrôler les identifiants de suivi EHCVM entre éditions et les éventuelles pondérations de panel.
6. Pour CAMME, acquérir les agrégats historiques et rechercher des archives de millésimes ; à défaut, fixer une politique de délai conservatrice et déclarer que les prévisions pseudo-réelles ne reconstituent pas les vintages.
7. Produire des jeux d'analyse admissibles sans publier ni committer les microdonnées.

## 6. Critère de sortie

Aucune analyse confirmatoire ne commence tant que chaque variable utilisée n'a pas un identifiant vérifié, une mesure et période de référence établies, une version et des droits documentés, un plan de sondage traité et une date de disponibilité compatible avec le dessin empirique. Les inconnues restent visibles dans le registre ; elles ne sont pas comblées par supposition.

## Sources officielles consultées

- Insee, CAMME — [description de la source](https://www.insee.fr/fr/metadonnees/source/serie/s1208).
- Insee, CAMME — [documentation méthodologique](https://www.insee.fr/fr/metadonnees/source/serie/s1208/documentation-methodologique).
- Insee, SRCV 2025 — [présentation statistique](https://www.insee.fr/fr/metadonnees/source/operation/s2277/presentation).
- Insee, SRCV 2025 — [traitement statistique et documents de collecte](https://www.insee.fr/fr/metadonnees/source/operation/s2277/processus-statistique).
