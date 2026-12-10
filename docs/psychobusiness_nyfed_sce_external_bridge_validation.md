# Validation externe partielle — NY Fed SCE

**Workflow :** [48600387689](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48600387689)  
**Source :** Federal Reserve Bank of New York, Survey of Consumer Expectations (SCE).

| Fichier | Période | Nouveaux répondants complets | Régression |
|---|---|---:|---:|
| Récent | 2025-01–2026-01 | 1 551 | 1 534 |
| Archive | 2020-01–2024-12 | 8 184 | 8 083 |

Les items QNUM ne sont posés qu'aux nouveaux entrants ; une première observation complète par répondant est conservée.

## Mesures

- Numératie : QNUM1, QNUM2, QNUM3, QNUM5, QNUM6 (0–5).
- Littératie financière : QNUM8, QNUM9 (0–2).
- Score total 7 items : exploratoire uniquement, sans hypothèse d'unidimensionnalité.
- Incertitude : Q9_iqr, IQR de la densité subjective d'inflation à un an. C'est un analogue conceptuel de dispersion, pas la formule CES ERPS.

## Corrélations pondérées et IC bootstrap 95 %

| Période | Score | Spearman | IC 95 % |
|---|---|---:|---:|
| 2025–26 | Numératie | −0,443 | [−0,489 ; −0,383] |
| 2025–26 | Littératie | −0,341 | [−0,398 ; −0,282] |
| 2025–26 | Total exploratoire | −0,471 | [−0,516 ; −0,422] |
| 2020–24 | Numératie | −0,377 | [−0,403 ; −0,351] |
| 2020–24 | Littératie | −0,307 | [−0,335 ; −0,281] |
| 2020–24 | Total exploratoire | −0,406 | [−0,431 ; −0,380] |

Les six intervalles sont entièrement négatifs.

## Régressions pondérées avec contrôles

Les modèles contrôlent âge, éducation, revenu et région. Coefficients sur Q9_iqr :

| Période | Score | Coefficient | SE HC3 | p-value | R² |
|---|---|---:|---:|---:|---:|
| 2025–26 | Numératie | −1,769 | 0,160 | 2,6e−28 | 0,290 |
| 2025–26 | Littératie | −2,577 | 0,459 | 1,9e−8 | 0,229 |
| 2025–26 | Total exploratoire | −1,540 | 0,141 | 9,1e−28 | 0,302 |
| 2020–24 | Numératie | −1,608 | 0,093 | 2,0e−66 | 0,222 |
| 2020–24 | Littératie | −2,489 | 0,218 | 3,1e−30 | 0,187 |
| 2020–24 | Total exploratoire | −1,417 | 0,076 | 7,6e−78 | 0,236 |

## Décision

La relation « connaissances objectives ↔ incertitude anticipative » reçoit un **soutien externe partiel indépendant** : dans deux périodes SCE, des scores plus élevés de numératie et de littératie financière sont associés à un IQR d'inflation plus faible.

Ce résultat ne valide ni la CCA CES exacte, ni un facteur psychologique général, ni une causalité. Le SCE est américain ; Q9_iqr n'est pas le ERPS CES ; le bootstrap ne reproduit pas le plan de sondage complet. Les variables Q24_iqr et C1_iqr sont réservées aux répondants récurrents, alors que les QNUM sont posées aux nouveaux entrants.

**Attribution obligatoire :** Source: Survey of Consumer Expectations, © 2013–2026 Federal Reserve Bank of New York. Les données sont accessibles gratuitement selon les conditions de licence SCE ; FRBNY décline toute responsabilité quant à cette analyse.
