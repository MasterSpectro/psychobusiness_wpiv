# Rapport de revalidation MasterSpectro — 16 décembre 2026

## Objet et périmètre

Ce rapport consigne les contrôles relancés directement dans `MasterSpectro/psychobusiness_wpiv` après comparaison avec `Spectro-Etonam01/psychobusiness_wpiv`.

Les travaux confirmatoires WPIV, les validations multivariées Background–Monthly et les ponts externes sont des axes distincts. Les résultats exploratoires ne modifient pas les hypothèses confirmatoires gelées.

## 1. Réconciliation des dépôts

Les branches de recherche source pertinentes sont présentes dans le dépôt MasterSpectro. Les SHA de fichiers comparés sont identiques entre la branche source `research/psychobusiness-multivariate-validation` et la branche destination `research/psychobusiness-science-book-v1` pour :

- `scripts/run_psychobusiness_leave_one_country_out.py` — `b1ff3ac1313ceeaa54944b9c7a2ba638797738a8`
- `scripts/run_psychobusiness_temporal_holdout.py` — `bafe133253256a63af82ded68673f880015a7180`
- `scripts/run_psychobusiness_loco_cca.py` — `87e68d05df858b4e30b7298bb9f4190969a9688a`
- `scripts/run_psychobusiness_cca_bootstrap.py` — `7ed7b6d688151c861cf9d45e34abb0746d4f226f`
- `scripts/run_pending_reviewer_sensitivities.py` — `fda2ec7cbbbf000df6c84462dee93032edf429fe`
- `docs/PUBLICATION_READINESS_TWO_ARTICLES.md` — `e62f41af7453fa96f2cfb53de4f0ecd7a888e3e0`
- `docs/PSYCHOBUSINESS_RESEARCH_STATUS_2026-12-10.md` — `3d2e814211207761d9e208d8727e2e15b201e280`

La destination possède davantage de branches que la source. Aucune synchronisation miroir destructive n'a été effectuée. Les nouveaux journaux et résultats sont ajoutés dans les branches de travail MasterSpectro.

## 2. Exécutions terminées dans MasterSpectro

### 2.1 CCA leave-one-country-out — vagues 73, 76 et 81

- Workflow : run `49740902582` — terminé avec succès.
- 11 pays, 11 plis par vague ; 499 permutations par pays et correction de Holm sur les trois composantes.
- Échantillons complets : vague 73 = 19 364 ; vague 76 = 19 422 ; vague 81 = 19 272.

Médianes des corrélations canoniques de test pondérées :

| Vague | C1 | C2 | C3 | Plis significatifs après Holm C1/C2/C3 |
|---|---:|---:|---:|---:|
| 73 | 0,2284 | 0,1839 | 0,0665 | 11 / 10 / 6 |
| 76 | 0,2306 | 0,1775 | 0,0552 | 11 / 10 / 5 |
| 81 | 0,2445 | 0,1791 | 0,0330 | 11 / 11 / 3 |

Interprétation : les deux premières associations interblocs se transportent généralement vers les pays laissés de côté ; la troisième est moins stable. Une CCA décrit des associations optimisées entre blocs hétérogènes ; elle ne valide pas un facteur réflexif latent.

Artifacts agrégés :
- vague 73 : ID `16971224462`, SHA-256 `6e8b088656df2c3b2e7f3163404345634690f9bd776fb2bbb5cac66266dafd34`
- vague 76 : ID `16972014426`, SHA-256 `ebf15ae8acda4f8cc1966f5859f44587c88407a927296c0a0f2a33f9706242b5`
- vague 81 : ID `16971982797`, SHA-256 `b4752fed90a8e60e89d49193616753d5c3d2ff3327ecd468848b2a51821e5e86`

### 2.2 Bootstrap CCA stratifié par pays

- Workflow : run `49740909488` — terminé avec succès.
- 199 réplications demandées et 199 réussies, sans échec, pour chacune des vagues 73, 76 et 81.
- Les intervalles bootstrap à 95 % des deux premières corrélations canoniques de test pondérées sont positifs dans les trois vagues.

| Vague | C1 : corrélation test | IC bootstrap 95 % C1 | C2 : corrélation test | IC bootstrap 95 % C2 |
|---|---:|---:|---:|---:|
| 73 | 0,2918 | [0,2084 ; 0,3592] | 0,2340 | [0,1482 ; 0,2821] |
| 76 | 0,2381 | [0,1923 ; 0,2754] | 0,1476 | [0,0983 ; 0,1733] |
| 81 | 0,2636 | [0,2105 ; 0,2932] | 0,1766 | [0,1384 ; 0,2030] |

La fréquence de corrélations bootstrap positives est de 100 % pour ces deux composantes. Les choix de pénalité varient entre réplications : l'incertitude de sélection de la régularisation doit donc rester visible. Ces intervalles décrivent la stabilité par rééchantillonnage des répondants ; ils ne remplacent pas une variance complète tenant compte du plan de sondage.

Artifacts agrégés :
- vague 73 : ID `16972372329`
- vague 76 : ID `16972436631`
- vague 81 : ID `16972348545`

### 2.3 Validation temporelle stricte — entraînement vague 73, test vague 81

- Workflow : run `49741050072` — terminé avec succès.
- Entraînement : 19 364 cas complets.
- Test : 19 272 cas complets, dont 10 895 répondants non observés à la vague 73.

Gain de R² pondéré du modèle Background + pays par rapport au modèle pays seul :

| Outcome | Tous les répondants test | Nouveaux répondants |
|---|---:|---:|
| Anticipation des prix (MAM) | +3,66 points | +4,09 points |
| Incertitude des prix (ERPS) | +3,54 points | +4,72 points |
| Anticipation des prix immobiliers (MAM) | +0,27 point | +0,37 point |
| Incertitude des prix immobiliers (ERPS) | +2,41 points | +2,78 points |
| Anticipation des revenus (MAM) | +0,40 point | +0,01 point |
| Incertitude des revenus (ERPS) | +2,95 points | +3,46 points |

La transportabilité temporelle est donc hétérogène selon le domaine. L'apport est presque nul pour l'anticipation des revenus chez les nouveaux répondants. Ce test reste une validation temporelle interne à la CES, pas une validation externe indépendante.

Artifact agrégé : ID `16971853276`, SHA-256 `a5b6849e149813fa392bff58f6c3045708a84761874e5b69780efca4f4e413b8`.

### 2.4 Validation leave-one-country-out prédictive — vague 81

- Workflow : run `49741401654` — terminé avec succès.
- Échantillon complet : 19 272 répondants ; 11 pays.
- Chaque pays est prédit à partir des dix autres.

R² pondéré du modèle Background dans le pays laissé de côté :

| Outcome | R² pondéré |
|---|---:|
| Anticipation des prix (MAM) | +2,43 % |
| Incertitude des prix (ERPS) | +3,24 % |
| Anticipation des prix immobiliers (MAM) | −1,94 % |
| Incertitude des prix immobiliers (ERPS) | +2,26 % |
| Anticipation des revenus (MAM) | −0,34 % |
| Incertitude des revenus (ERPS) | +2,28 % |

La transférabilité est partielle : quatre outcomes sur six sont positifs, deux sont négatifs. Le modèle n'est donc pas universellement transportable entre pays.

Artifact agrégé : ID `16972461869`, SHA-256 `0fd6d6c73b5c26dd3906693a9f539f4900e3a9a0370318ca3f3beab1fc1ae7e3`.

### 2.5 Pont externe NY Fed Survey of Consumer Expectations

- Job `nyfed-sce-external-validation` du workflow run `49740851175` — terminé avec succès.
- Période récente : 1 551 répondants complets liés à la mesure Q9.
- Archive 2020–2024 : 8 184 répondants complets liés à la mesure Q9.
- Les associations pondérées entre les scores de numératie/littératie et la dispersion de la densité d'anticipation d'inflation sont négatives dans les deux périodes.

Moyennes pondérées et IC bootstrap répondant à 95 % (999 réplications) :

| Score | Période récente | Archive 2020–2024 |
|---|---:|---:|
| Numératie | 3,635 [3,545 ; 3,723] | 3,634 [3,595 ; 3,673] |
| Littératie financière | 1,716 [1,679 ; 1,749] | 1,699 [1,682 ; 1,718] |
| Connaissances, score 7 items | 5,350 [5,241 ; 5,455] | 5,334 [5,288 ; 5,379] |

Les associations ajustées restent négatives après contrôle de la médiane anticipée d'inflation ; une sensibilité fondée sur la variance de la densité donne également des coefficients négatifs. Il s'agit d'un pont conceptuel externe, non d'une réplication exacte de la CCA CES. Les intervalles sont des intervalles bootstrap répondant approximatifs, non des intervalles fondés sur l'ensemble du plan de sondage SCE. Le score de sept items reste exploratoire et ne doit pas être présenté comme une échelle psychométrique validée.

Artifact agrégé : ID `16972456538`, SHA-256 `4c639e77320ab4852f5c1703804444bfa80022cdf3396fc942cb7c82b05f1e41`.

## 3. Exécutions encore en cours au moment de cette version

- WPIV pipeline destination : run `49740519240`. Téléchargements, installation, tests scientifiques, audit français, construction des mesures et diagnostics économiques terminés ; l'estimation internationale est encore en cours.
- Sensibilités reviewer A1.1/A1.2 : job `pending-reviewer-sensitivities` du run `49740851175` encore en cours. Le job SCE du même workflow est terminé avec succès.
- CCA LOCO et bootstrap : les trois vagues sont terminées avec succès.
- Validation temporelle et prédiction LOCO : terminées avec succès.

Les résultats de WPIV et des sensibilités seront ajoutés après la fin des jobs ; aucune conclusion n'est anticipée.

## 4. Blocage externe identifié

Le pipeline ESS11 n'a pas été lancé : le fichier officiel `data/external/ESS11e04_2.csv` est absent du dépôt. Le workflow exige également le secret Actions `ESS_API_USER_ID`, à configurer après authentification sur le portail ESS. Aucun fichier synthétique ou substitut ne sera utilisé.

## 5. Conservation, confidentialité et limites

- Les artifacts de ces workflows ne contiennent que des rapports agrégés ; les microdonnées et identifiants de répondants ne sont pas exportés.
- Les artifacts CCA, bootstrap, temporel et LOCO ont une rétention courte (expiration annoncée le 23 décembre 2026). L'artifact SCE expire le 15 janvier 2027.
- Les associations canoniques, les performances prédictives et les corrélations externes ne constituent pas des effets causaux.
- Les résultats WPIV confirmatoires français restent séparés de ces validations exploratoires.
