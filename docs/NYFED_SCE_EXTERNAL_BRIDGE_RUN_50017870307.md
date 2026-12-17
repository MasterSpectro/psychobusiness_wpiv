# Validation externe partielle NY Fed SCE — résultats bootstrap 999

**Date :** 17 décembre 2026  
**Workflow :** [#50017870307](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/50017870307), succès.  
**Artefact :** nyfed-sce-external-bridge-validation, ID 17099436623.  
**Version de méthode :** 1.2.  
**SHA-256 du JSON agrégé :** `1bc8bfc344435fbdddd2c695dabd497a9d001e8e0c7c89a8abfc0e9fd6c56718`.

## 1. Question et portée

Ce test examine si les connaissances numériques et financières sont associées à une moindre dispersion des anticipations d'inflation dans la Survey of Consumer Expectations (SCE) de la Federal Reserve Bank of New York.

L'indicateur de dispersion est l'intervalle interquartile de la densité subjective d'inflation à un an (Q9_iqr). Il s'agit d'un pont conceptuel vers l'incertitude subjective, pas de l'entropie CES ni d'une réplication exacte du modèle CES Background–Monthly.

Le test est une validation externe partielle d'un sous-mécanisme de Psychobusiness. Il ne valide ni une échelle globale, ni une invariance entre pays, ni une causalité.

## 2. Échantillons et sources

| Archive | Période | Répondants nouveaux avec QNUM complet | N des régressions |
|---|---|---:|---:|
| SCE 2020–2024 | 2020-01 à 2024-12 | 8 184 | 8 083 |
| SCE latest | 2025-01 à 2026-01 | 1 551 | 1 534 |

Les items QNUM sont administrés aux nouveaux répondants. L'analyse conserve une première observation complète par identifiant répondant, reliée à Q9_iqr. Aucun identifiant ni enregistrement individuel n'est exporté.

## 3. Corrélations pondérées et bootstrap

Les intervalles sont des intervalles percentiles à 95 % issus de **999 rééchantillonnages non paramétriques de répondants**, avec conservation du poids WGT dans chaque rééchantillon. Ils sont approximatifs et non fondés sur le plan d'échantillonnage complet de la SCE.

| Période | Score | Corrélation de Spearman pondérée | IC 95 % bootstrap |
|---|---|---:|---:|
| 2020–2024 | Numératie | −0,377 | [−0,403 ; −0,351] |
| 2020–2024 | Littératie financière | −0,307 | [−0,335 ; −0,280] |
| 2020–2024 | Score exploratoire 7 items | −0,406 | [−0,431 ; −0,382] |
| 2025–2026 | Numératie | −0,443 | [−0,489 ; −0,383] |
| 2025–2026 | Littératie financière | −0,341 | [−0,400 ; −0,277] |
| 2025–2026 | Score exploratoire 7 items | −0,471 | [−0,515 ; −0,417] |

Les six intervalles sont entièrement négatifs. Le signe de l'association connaissances–dispersion est donc reproduit dans les deux archives, avec une association plus forte dans l'échantillon 2025–2026.

## 4. Moyennes pondérées des scores et incertitude

| Période | Score | Moyenne pondérée | IC 95 % bootstrap | SE bootstrap |
|---|---|---:|---:|---:|
| 2020–2024 | Numératie | 3,634 | [3,595 ; 3,673] | 0,0198 |
| 2020–2024 | Littératie financière | 1,699 | [1,682 ; 1,718] | 0,0091 |
| 2020–2024 | Score exploratoire 7 items | 5,334 | [5,288 ; 5,379] | 0,0239 |
| 2025–2026 | Numératie | 3,635 | [3,545 ; 3,723] | 0,0451 |
| 2025–2026 | Littératie financière | 1,716 | [1,679 ; 1,749] | 0,0185 |
| 2025–2026 | Score exploratoire 7 items | 5,350 | [5,241 ; 5,455] | 0,0543 |

Ces intervalles décrivent l'incertitude de moyennes pondérées sous un bootstrap de répondants ; ils ne sont pas des variances de sondage SCE pleinement design-based.

## 5. Régressions pondérées contrôlant la médiane d'inflation

Les modèles utilisent Q9_iqr comme résultat, le score de connaissances comme prédicteur et la médiane d'inflation anticipée Q9_cent50 comme contrôle. Les erreurs-types sont HC3.

| Période | Score | Coefficient | SE HC3 | IC 95 % |
|---|---|---:|---:|---:|
| 2020–2024 | Numératie | −1,624 | 0,093 | [−1,806 ; −1,442] |
| 2020–2024 | Littératie financière | −2,580 | 0,220 | [−3,012 ; −2,148] |
| 2020–2024 | Score exploratoire 7 items | −1,443 | 0,075 | [−1,590 ; −1,296] |
| 2025–2026 | Numératie | −1,784 | 0,163 | [−2,104 ; −1,464] |
| 2025–2026 | Littératie financière | −2,605 | 0,466 | [−3,518 ; −1,692] |
| 2025–2026 | Score exploratoire 7 items | −1,555 | 0,144 | [−1,838 ; −1,273] |

Une sensibilité utilisant le logarithme de la variance de la densité donne également des coefficients négatifs dans les deux périodes. Ces modèles restent associatifs et n'identifient aucun effet causal.

## 6. Règles d'interprétation et limites

1. Le résultat soutient une relation négative entre connaissances et dispersion subjective des anticipations d'inflation dans deux archives SCE.
2. La SCE est une enquête américaine ; ce résultat n'établit pas l'invariance interculturelle.
3. Q9_iqr n'est pas la mesure CES d'entropie des anticipations.
4. Les items QNUM étant réservés aux nouveaux répondants, les estimations portent sur une première réponse complète par individu et non sur des transitions longitudinales.
5. Les régressions pondérées avec erreurs HC3 ne reproduisent pas intégralement le plan complexe SCE.
6. Les intervalles bootstrap sont au niveau répondant, avec conservation de WGT, mais ne prennent pas en compte le recrutement du panel, la calibration, la stratification ou les poids de réplication.
7. Le score global à sept items reste exploratoire ; aucune échelle unidimensionnelle n'est revendiquée.

**Conclusion autorisée :** la relation connaissances–dispersion est reproduite sur deux archives SCE indépendantes dans le temps et résiste au contrôle de la médiane d'inflation ainsi qu'à une mesure alternative de dispersion. C'est un appui empirique externe partiel à un mécanisme précis de Psychobusiness, pas une validation générale de la proposition scientifique.

