# Audit de construction de l'indicateur de bien-être EHCVM — PBM-TOGO-001

**Version :** 1.0  
**Date :** 17 décembre 2026  
**Statut :** audit documentaire partiel ; dictionnaire public inspecté, microdonnées non acquises et algorithme exact de construction non encore reproduit.

## 1. Résultat principal

Le dictionnaire officiel EHCVM Togo 2021/22 décrit `pcexp` comme « indicateur de bien-être » dans `ehcvm_welfare_tgo2021`. Le même fichier contient notamment :

- `dali` : consommation annuelle alimentaire du ménage ;
- `dnal` : consommation annuelle non alimentaire du ménage ;
- `dtot` : consommation annuelle totale du ménage ;
- `hhsize`, `eqadu1`, `eqadu2` : taille du ménage et deux mesures d'équivalence adulte ;
- `def_spa`, `def_temp`, `def_temp_prix2021m10`, `def_temp_cpi`, `def_temp_adj`, `monthly_cpi` : ajustements spatiaux/temporels et variantes de déflation ;
- `zref` : seuil national de pauvreté ;
- `dollars` : mesure distincte libellée « welfare in 2017 PPP USD per capita per day (not spatially deflated) ».

Le dictionnaire confirme donc que `pcexp` appartient à une famille d'indicateurs de bien-être construits à partir des agrégats de consommation et de corrections de prix. Il ne suffit toutefois pas à établir la formule exacte de `pcexp`, son unité monétaire, la variante d'équivalence adulte retenue, ni l'ordre précis des déflateurs pour le millésime 2021/22. Ces points restent bloquants pour figer définitivement l'estimand.


### 1.1. Précision issue de la documentation pauvreté de la Banque mondiale

Le Poverty & Equity Brief consacré au Togo décrit la mesure de bien-être utilisée pour l'estimation de la pauvreté comme une **consommation annuelle par tête, déflatée spatialement et temporellement**. Cette source confirme la logique générale de la mesure de bien-être de l'EHCVM 2021/22. Elle ne documente toutefois pas, à elle seule, la formule informatique exacte de la variable `pcexp`, ni l'ordre des opérations ou l'échelle adulte effectivement appliquée dans le fichier public. La prudence du présent audit reste donc nécessaire.

Le dictionnaire version 02 expose par ailleurs les variables de construction et de sensibilité suivantes : `hhsize`, `eqadu1`, `eqadu2`, `dali`, `dnal`, `dtot`, `def_spa`, `def_temp`, `def_temp_prix2021m10`, `def_temp_cpi`, `def_temp_adj`, `timewvm`, `monthly_cpi`, `cpi2017`, `icp2017` et `dollars`. Cette richesse permet de concevoir un audit de reproduction et de sensibilité, mais pas de déduire une formule en l'absence de documentation technique détaillée et de données autorisées.

## 2. Ce qui est confirmé et ce qui ne l'est pas

| Élément | Statut | Décision |
|---|---|---|
| `pcexp` est l'indicateur de bien-être du fichier | Confirmé par dictionnaire | Cible candidate, pas formule auditée |
| `dali`, `dnal`, `dtot` sont des agrégats annuels de consommation | Confirmé par dictionnaire | Variables de construction potentielles, exclues des prédicteurs primaires |
| Présence de `eqadu1` et `eqadu2` | Confirmée | Ne pas choisir une échelle sans documentation technique |
| Présence de déflateurs spatiaux et temporels | Confirmée | Auditer valeurs, base de prix et traitement de la saison |
| `dollars` est en PPA 2017 par tête et par jour, sans déflation spatiale | Libellé confirmé | Cible de robustesse distincte, non substituable sans justification |
| Formule exacte de `pcexp` en 2021/22 | Non confirmée | Bloquer la spécification définitive |
| Unité et base monétaire exacte de `pcexp` | Non confirmées par le dictionnaire | Vérifier rapport technique et microdonnées |
| Correspondance exacte entre `pcexp` et `dtot` / échelle adulte / déflateurs | Non reproduite | Vérifier par calcul sur fichier autorisé |

Le rapport méthodologique INSEED de l'EHCVM 2018/19 décrit la logique générale de l'indicateur : consommation annuelle du ménage intégrant consommation alimentaire, biens non durables et services, valeur d'usage des biens durables et loyer imputé ; puis passage à un indicateur de bien-être via des déflateurs. Il documente aussi la valorisation alimentaire et les différences entre scénarios. Ce rapport est une référence méthodologique utile, mais il ne remplace pas la documentation technique spécifique à l'édition 2021/22.

## 3. Risque scientifique majeur pour PBM-TOGO-001

Les variables subjectives `s20aq02` (niveau de vie compte tenu du revenu), `s20aq03` et `s20aq04` (comparaisons sociales), `s20aq05` (échelle subjective de bien-être) et `s20aq06` (montant minimum mensuel jugé nécessaire) peuvent partager un contenu conceptuel avec un indicateur objectif dérivé de la consommation.

Une amélioration de prédiction de `pcexp` ne prouverait donc pas automatiquement l'existence d'un mécanisme psychologique causal. Elle pourrait refléter :
1. une information subjective réellement complémentaire ;
2. une perception informée par les ressources et dépenses courantes ;
3. un recouvrement conceptuel entre le jugement subjectif et la mesure de bien-être ;
4. des facteurs communs non observés ;
5. une fuite de construction si des variables dérivées de la cible sont utilisées à tort comme prédicteurs.

Le protocole doit donc séparer « apport prédictif incrémental » et « explication psychologique ». Le premier est testable ici ; le second exige des mesures et un dessin d'identification supplémentaires.

## 4. Décision sur les prédicteurs

Pour l'analyse primaire, ne jamais utiliser comme prédicteurs :
- `pcexp` ou une transformation de celui-ci ;
- `dali`, `dnal`, `dtot` ;
- `zref` ou les indicateurs de pauvreté construits à partir de la cible ;
- les déflateurs appliqués directement à la cible, sauf s'ils sont explicitement traités comme variables de plan/ajustement et justifiés avant estimation.

Les variables de taille du ménage et d'équivalence adulte doivent être examinées avec attention : elles peuvent être des contrôles structurels, mais si `pcexp` est déjà divisé par une échelle adulte, les inclure peut introduire une dépendance mécanique. Le modèle primaire devra fixer une seule règle cohérente avec la définition officielle et documenter les sensibilités.

Les variables d'actifs, de logement, d'emploi, de revenus et de chocs peuvent constituer le socle B1 seulement après vérification de leurs périodes de référence et de leur indépendance vis-à-vis du calcul de l'agrégat de consommation.

## 5. Estimand prédictif proposé

Population cible : ménages EHCVM Togo 2021/22 disposant d'une observation valide du module subjectif et de la cible objective, après fusion vérifiée.

Estimand primaire : différence de risque prédictif hors échantillon entre P1/P2 et B1, évaluée sur des grappes/PSU entièrement tenues à l'écart de l'entraînement, avec métrique et pondération définies avant l'estimation.

- Cible primaire provisoire : `log(pcexp)`, uniquement si l'audit des valeurs et de l'unité confirme une variable strictement positive et une interprétation adaptée.
- Métrique primaire candidate : MAE pondérée sur l'échelle logarithmique.
- Métriques secondaires : RMSE pondérée, MAE/RMSE sur l'échelle originale, et erreurs par région/milieu lorsque les effectifs effectifs le permettent.
- Comparaison primaire : P1 contre B1 ; comparaison secondaire : P2 contre P1.
- Incertitude : différences appariées et bootstrap de grappes, en respectant le plan de sondage.
- Importance pratique : seuil minimal de gain à fixer avant consultation des résultats. La significativité statistique seule ne suffit pas.

Si les grappes sont trop peu nombreuses pour une estimation stable de l'incertitude, le résultat sera déclaré exploratoire ou indéterminé, sans assouplir après coup la règle de validation.

## 6. Analyses de robustesse obligatoires

1. Cible `pcexp` selon la définition officielle reproduite.
2. Cible alternative `dollars`, clairement étiquetée comme mesure PPA 2017 par tête et par jour sans déflation spatiale, si son usage est pertinent pour la question.
3. Cible en niveau versus logarithme, après examen de la distribution.
4. Sensibilité à l'échelle adulte, uniquement si les variantes peuvent être reconstruites ou interprétées sans ambiguïté.
5. Résultats par vague/saison, en tenant compte du fait que les deux vagues sont des sous-échantillons différents et non un panel.
6. Comparaison avec et sans items subjectifs potentiellement proches de la définition de la cible.
7. Comparaison des performances pondérées et non pondérées, sans substituer l'une à l'autre après examen des résultats.
8. Contrôle de la fuite d'information dans toutes les transformations et sélections de variables.

## 7. Conditions de levée du blocage documentaire

Avant toute estimation confirmatoire :

1. Obtenir et archiver la documentation technique EHCVM 2021/22 sur la construction du bien-être et le profil de pauvreté du Togo.
2. Confirmer la formule exacte de `pcexp`, l'unité, l'échelle adulte et les déflateurs.
3. Vérifier si `dollars` est calculé à partir de `pcexp` ou d'une branche de calcul distincte.
4. Télécharger les fichiers sous les conditions d'accès officielles, sans accepter les engagements au nom du responsable du projet.
5. Reproduire les agrégats à partir des composantes documentées, comparer aux variables publiées et quantifier les écarts.
6. Vérifier les identifiants, doublons, valeurs manquantes, pondérations, strates et PSU.
7. Figer l'estimand, les plis géographiques, la métrique primaire et le seuil d'importance pratique dans un protocole daté.

## 8. Sources

- [World Bank Microdata Library — EHCVM Togo 2021/22, catalogue et documentation](https://microdata.worldbank.org/catalog/6279).
- [World Bank — Poverty & Equity Brief, Togo, méthodologie de mesure du bien-être](https://documents1.worldbank.org/curated/en/099736501062532167/pdf/IDU-d3c6babf-fc26-42d8-9593-8707377f582f.pdf).
- [Dictionnaire du fichier de bien-être EHCVM 2021/22](https://microdata.worldbank.org/catalog/6279/data-dictionary/F57).
- [Fichier de bien-être EHCVM 2021/22 — dictionnaire alternatif IHSN](https://catalog.ihsn.org/catalog/12271/data-dictionary/F57).
- [INSEED / UEMOA — Profil de pauvreté Togo 2018/19, rapport méthodologique](https://phmecv.uemoa.int/index.php/publications?download=9%3Arapports-techniques-du-togo).
- [UEMOA — EHCVM Togo 2021/22, catalogue national](https://phmecv.uemoa.int/nada/index.php/catalog/66).

## 9. Conclusion de l'audit

PBM-TOGO-001 reste scientifiquement faisable comme test transversal de valeur prédictive incrémentale, mais sa cible primaire n'est pas encore définitivement spécifiée. Le dictionnaire permet d'identifier les composantes et corrections à auditer ; il ne suffit pas à reproduire la mesure. Aucun résultat empirique, causal ou prédictif n'est revendiqué à ce stade.
