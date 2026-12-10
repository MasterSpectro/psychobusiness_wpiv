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

Les modèles contrôlent âge, éducation, revenu, région **et la médiane de l'anticipation d'inflation (Q9_cent50)**. Coefficients sur Q9_iqr :

| Période | Score | Coefficient | SE HC3 | p-value | R² |
|---|---|---:|---:|---:|---:|
| 2025–26 | Numératie | −1,784 | 0,163 | 8,0e−28 | 0,294 |
| 2025–26 | Littératie | −2,605 | 0,466 | 2,2e−8 | 0,232 |
| 2025–26 | Total exploratoire | −1,555 | 0,144 | 3,6e−27 | 0,307 |
| 2020–24 | Numératie | −1,624 | 0,093 | 1,9e−68 | 0,227 |
| 2020–24 | Littératie | −2,580 | 0,220 | 1,1e−31 | 0,193 |
| 2020–24 | Total exploratoire | −1,443 | 0,075 | 3,0e−82 | 0,242 |

## Décision

La relation « connaissances objectives ↔ incertitude anticipative » reçoit un **soutien externe partiel indépendant** : dans deux périodes SCE, des scores plus élevés de numératie et de littératie financière sont associés à un IQR d'inflation plus faible.

Ce résultat ne valide ni la CCA CES exacte, ni un facteur psychologique général, ni une causalité. Le SCE est américain ; Q9_iqr n'est pas le ERPS CES ; le bootstrap ne reproduit pas le plan de sondage complet. Les variables Q24_iqr et C1_iqr sont réservées aux répondants récurrents, alors que les QNUM sont posées aux nouveaux entrants.

**Attribution obligatoire :** Source: Survey of Consumer Expectations, © 2013–2026 Federal Reserve Bank of New York. Les données sont accessibles gratuitement selon les conditions de licence SCE ; FRBNY décline toute responsabilité quant à cette analyse.


## Provenance des fichiers

| Fichier | Lignes effectivement lues | SHA-256 |
|---|---:|---|
| SCE récent | 13 726 | `91ed17a541aea463158a38dee9f3f2a5613a432dd5d5b458962b31224ba05d65` |
| SCE archive 2020–2024 | 71 976 | `1b57ffb75c2170d767f46a001002db8c40c228fe5691f6dd19e39777ffe469c6` |

Les dimensions brutes du classeur indiquées par le lecteur Excel incluaient des lignes vides ; les nombres ci-dessus correspondent aux lignes effectivement importées par pandas. Les fichiers complets ne sont pas copiés dans le dépôt : seul le rapport agrégé est archivé.

## Sensibilités complémentaires exécutées — run 48601282449

Le run [48601282449](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48601282449) a terminé avec succès. Les régressions ci-dessus ajoutent désormais le contrôle de la médiane anticipée d'inflation Q9_cent50. Le signe négatif et la précision statistique des associations sont conservés dans les deux périodes.

### Résultat alternatif : variance de la densité d'inflation

Les modèles pondérés utilisent le logarithme de Q9_var comme résultat, avec les mêmes contrôles sociodémographiques et Q9_cent50.

| Période | Score | Coefficient log-variance | SE HC3 | p-value | R² |
|---|---|---:|---:|---:|---:|
| 2025–26 | Numératie | −0,410 | 0,036 | 1,3e−29 | 0,297 |
| 2025–26 | Littératie | −0,643 | 0,091 | 1,9e−12 | 0,246 |
| 2025–26 | Total exploratoire | −0,363 | 0,031 | 1,0e−31 | 0,312 |
| 2020–24 | Numératie | −0,355 | 0,018 | 2,6e−83 | 0,225 |
| 2020–24 | Littératie | −0,598 | 0,041 | 3,9e−47 | 0,200 |
| 2020–24 | Total exploratoire | −0,320 | 0,015 | 2,6e−106 | 0,242 |

Les six coefficients sont négatifs et leurs IC 95 % excluent zéro. Cette convergence entre IQR et variance renforce la robustesse du lien connaissances–dispersion anticipative, sans établir de causalité ni valider une échelle globale de connaissances.

Le run a réussi son étape d'analyse et a exporté uniquement des résultats agrégés. L'artefact contient les résultats, sans identifiants ni données individuelles. Le bootstrap des corrélations est de 499 réplications réussies par score et période.

