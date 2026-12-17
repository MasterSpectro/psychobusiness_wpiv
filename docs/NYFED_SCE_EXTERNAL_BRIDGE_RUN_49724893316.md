# NY Fed SCE — audit de la validation externe partielle

**Run :** [49724893316](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49724893316)  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Date d'exécution :** 16 décembre 2026  
**Conclusion CI :** success  
**Artefact :** `nyfed-sce-external-bridge-validation`, ID 16964653748.

## 1. Question

Le test examine si les connaissances objectives en numératie et en littératie financière sont associées à l'incertitude subjective sur l'inflation dans la Survey of Consumer Expectations (SCE) de la Federal Reserve Bank of New York. Il s'agit d'une validation externe partielle d'une relation entre deux familles de variables, et non d'une réplication exacte des analyses CES ou d'une validation globale de Psychobusiness.

La mesure d'incertitude SCE est l'intervalle interquartile de la distribution probabiliste d'inflation à un an (`Q9_iqr`). Elle n'est pas la même formule que l'entropie CES `U_it` ni que la mesure ERPS.

## 2. Sources et échantillons

Deux classeurs publics SCE ont été téléchargés et hachés :

| Source | Période des dates | Lignes du classeur | Répondants nouveaux avec QNUM complet | N de régression complète |
|---|---|---:|---:|---:|
| Dernier fichier | 2025-01 à 2026-01 | 13 726 | 1 551 | 1 534 |
| Archive | 2020-01 à 2024-12 | 71 976 | 8 184 | 8 083 |

Les questions QNUM étant administrées aux nouveaux répondants, le script conserve une première réponse complète par personne. Les régressions contrôlent la médiane de l'anticipation d'inflation `Q9_cent50` ainsi que les catégories d'âge, d'éducation, de revenu et de région.

## 3. Associations pondérées

### 3.1 Corrélations de rang pondérées

| Période | Score | Spearman pondéré avec Q9_iqr | IC bootstrap 95 % |
|---|---|---:|---:|
| 2025–2026 | Numératie (5 items) | −0,443 | [−0,489 ; −0,383] |
| 2025–2026 | Littératie financière (2 items) | −0,341 | [−0,400 ; −0,277] |
| 2025–2026 | Score exploratoire 7 items | −0,471 | [−0,515 ; −0,417] |
| 2020–2024 | Numératie (5 items) | −0,377 | [−0,403 ; −0,351] |
| 2020–2024 | Littératie financière (2 items) | −0,307 | [−0,335 ; −0,280] |
| 2020–2024 | Score exploratoire 7 items | −0,406 | [−0,431 ; −0,382] |

Les 999 réplications bootstrap par période ont convergé pour les trois scores. Les intervalles sont des intervalles percentiles bootstrap au niveau répondant ; ils ne constituent pas des variances fondées sur le plan d'enquête SCE.

### 3.2 Régressions pondérées ajustées

Dans l'archive 2020–2024 (N = 8 083), les coefficients associés aux scores sont :
- Numératie : β = −1,624 ; SE HC3 = 0,093 ; IC95 % [−1,806 ; −1,442] ; p = 1,86×10⁻⁶⁸.
- Littératie financière : β = −2,580 ; SE HC3 = 0,220 ; IC95 % [−3,012 ; −2,148] ; p = 1,11×10⁻³¹.
- Score exploratoire sept items : β = −1,443 ; SE HC3 = 0,075 ; IC95 % [−1,590 ; −1,296] ; p = 3,04×10⁻⁸².

Dans le fichier le plus récent (N = 1 534), les coefficients restent négatifs :
- Numératie : β = −1,784 ; SE HC3 = 0,163 ; p = 7,95×10⁻²⁸.
- Littératie financière : β = −2,605 ; SE HC3 = 0,466 ; p = 2,22×10⁻⁸.
- Score exploratoire sept items : β = −1,555 ; SE HC3 = 0,144 ; p = 3,57×10⁻²⁷.

Les sensibilités utilisant `log1p(Q9_var)` donnent également des coefficients négatifs. Les résultats sont cohérents en signe entre les deux extractions SCE.

## 4. Interprétation autorisée

Les résultats soutiennent une relation externe partielle : dans les échantillons SCE étudiés, les répondants ayant de meilleurs scores objectifs de numératie et de littératie financière déclarent en moyenne une distribution d'anticipations d'inflation moins dispersée, même après contrôle de la médiane de leur prévision et de caractéristiques démographiques disponibles.

Cette relation est compatible avec l'idée que les capacités de traitement de l'information financière sont liées à l'incertitude subjective. Elle ne permet pas d'affirmer que la littératie cause une baisse de l'incertitude : les facteurs non observés, la sélection des nouveaux répondants et les limites des instruments peuvent contribuer à l'association.

## 5. Limites essentielles

1. La SCE est une enquête américaine ; le résultat ne démontre pas l'invariance entre pays ni la transportabilité à l'Afrique de l'Ouest.
2. `Q9_iqr` est un analogue conceptuel de dispersion, pas l'entropie CES ni la mesure ERPS.
3. Les questions QNUM sont posées aux nouveaux répondants ; l'analyse conserve une première réponse complète par personne.
4. Le score total à sept items reste exploratoire ; aucune échelle unidimensionnelle de littératie financière n'est validée par cette analyse.
5. Les régressions pondérées utilisent des erreurs-types HC3 ; elles ne reproduisent pas toute la variance du plan SCE.
6. Les intervalles bootstrap ne tiennent pas compte du recrutement du panel, de la calibration, de la stratification ni de poids répliqués.
7. Il ne s'agit pas d'une réplication exacte de l'ACM/CCA CES ni de la relation WPIV H1/H2.
8. Aucune causalité n'est identifiée.

## 6. Décision

**Preuve externe partielle obtenue.**

Le pont NY Fed SCE constitue un élément indépendant et utile pour la dimension « connaissances financières ↔ incertitude subjective ». Il renforce la plausibilité empirique d'un sous-mécanisme du programme Psychobusiness, mais ne valide ni une théorie globale, ni un indice composite, ni une relation causale.

L'étape suivante est une réplication indépendante avec un score de connaissance préspécifié, une mesure d'incertitude définie à l'avance, une inférence tenant compte du plan d'enquête et, si possible, des comportements économiques ultérieurs.


## 7. Bootstrap des moyennes pondérées des scores — vérification de l'artefact

Le contrôle direct de l'artefact `nyfed_sce_external_bridge_validation.json` confirme 999 réplications répondant réussies pour chaque score et chaque période. Les IC sont des intervalles percentiles à 95 %.

| Période | Score | Moyenne pondérée | Erreur-type bootstrap | IC bootstrap 95 % |
|---|---|---:|---:|---:|
| 2025–2026 | Numératie (5 items) | 3,6346 | 0,04509 | [3,5448 ; 3,7230] |
| 2025–2026 | Littératie financière (2 items) | 1,7156 | 0,01852 | [1,6791 ; 1,7486] |
| 2025–2026 | Total exploratoire (7 items) | 5,3502 | 0,05434 | [5,2410 ; 5,4551] |
| 2020–2024 | Numératie (5 items) | 3,6342 | 0,01981 | [3,5947 ; 3,6727] |
| 2020–2024 | Littératie financière (2 items) | 1,6995 | 0,00906 | [1,6824 ; 1,7177] |
| 2020–2024 | Total exploratoire (7 items) | 5,3337 | 0,02391 | [5,2877 ; 5,3792] |

L'estimand est la moyenne pondérée parmi les premiers enregistrements QNUM complets liés à `Q9_iqr`. À chaque réplication, les répondants sont rééchantillonnés avec remise et le poids WGT est conservé. Ces erreurs-types et intervalles quantifient la variabilité de ce bootstrap répondant ; ils ne sont pas des estimations de variance fondées sur le plan complexe SCE. Le score total reste exploratoire et n'est pas présenté comme une échelle unidimensionnelle validée.

**Décision A2.2 : clôturée au niveau de l'estimation bootstrap approximative prévue.** Une estimation design-based resterait une extension méthodologique distincte et ne doit pas être confondue avec ce résultat.
