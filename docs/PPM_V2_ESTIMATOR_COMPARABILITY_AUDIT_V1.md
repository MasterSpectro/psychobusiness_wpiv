# Audit de comparabilité des estimateurs PPM V2 — version 1

**Date :** 17 décembre 2026  
**Statut :** audit du code et protocole de remédiation ; aucune comparaison empirique réelle validée.  
**Périmètre :** `research_architecture/predictive_mathematics/multivariate_engine.py`, branche `test/ppm-group-lasso-input-guards-v1`.

## 1. Question

Le group lasso multi-sorties peut-il être comparé de manière équitable aux modèles Ridge indépendants par cible dans l'évaluation PPM V2 ? L'objectif est d'éviter d'attribuer au partage de sélection un gain qui proviendrait plutôt d'une règle de réglage, d'une fonction de perte ou d'un budget de recherche différent.

## 2. Ce que fait actuellement le code

L'évaluation utilise des origines chronologiques expansives : à chaque origine, les modèles sont ajustés sur les observations antérieures et évalués sur l'observation suivante. Les modèles Ridge ajustent séparément chaque cible avec `_choose_penalty`. Le group lasso ajuste conjointement les cibles avec `_choose_multitask_penalty`.

Dans les deux cas, lorsque la taille d'entraînement le permet, la sélection de pénalité repose sur une seule coupure chronologique interne (environ 75 % train / 25 % validation), et non sur une validation imbriquée à plusieurs plis. En dessous des seuils de taille, les fonctions retournent des valeurs de repli fixes (Ridge : 1.0 ; multi-task : 0.1).

Les objectifs de sélection ne sont pas identiques :
- Ridge : erreur quadratique moyenne sur une seule cible, pénalité choisie séparément pour chaque cible.
- Multi-task : moyenne des RMSE des cibles, normalisées par leurs écarts-types calculés sur le train interne, avec un seul ratio commun.

Le score final rapporte également des mesures par cible et un RMSE conjoint normalisé. Les origines externes sont communes aux modèles, ce qui est un point favorable.

## 3. Diagnostic de comparabilité

| Dimension | État observé | Conséquence |
|---|---|---|
| Origines externes | Communes | Comparaison appariée possible |
| Horizon de test | Observation suivante | Estimand de prévision séquentielle à un pas |
| Prétraitement | Réestimé sur le train | Pas de fuite de standardisation évidente dans ce module |
| Budget de recherche | Grilles de 5 valeurs pour chaque famille | Budget nominal proche, mais pas preuve d'équivalence de complexité |
| Validation interne | Une coupure chronologique | Réglage potentiellement instable ; ce n'est pas une CV imbriquée répétée |
| Objectif de réglage | Cible unique vs score conjoint normalisé | Choix différents, potentiellement substantifs |
| Nombre de pénalités | Une par cible vs une commune | Les modèles n'ont pas le même degré de liberté de réglage |
| Petits échantillons | Valeurs de repli fixes différentes | Comparaison moins robuste lorsque le train est court |
| Résultats par cible | Conservés séparément | Permet de détecter le transfert négatif |

**Verdict :** l'implémentation est une comparaison de modèles sous des règles de réglage explicites, mais elle ne doit pas être décrite comme une comparaison parfaitement équivalente ou définitive. En particulier, la pénalité multi-task optimisée sur une perte conjointe peut favoriser une cible et détériorer l'autre. La moyenne des scores peut masquer ce transfert négatif.

## 4. Protocole de comparaison à retenir pour les analyses confirmatoires

1. Définir avant l'analyse l'estimand : prévision du prochain point temporel, généralisation à de nouveaux groupes, ou généralisation à une autre enquête/pays. Ne pas mélanger ces estimands.
2. Construire une seule liste de plis externes, identique pour tous les estimateurs, respectant l'ordre temporel et, si nécessaire, les groupes/PSU.
3. Dans chaque pli externe, effectuer le réglage exclusivement sur le train externe, avec les mêmes plis internes admissibles et les mêmes règles d'arrêt.
4. Comparer deux régimes complémentaires :
   - **régime par cible :** chaque estimateur choisit ses hyperparamètres selon une perte propre à la cible ; les résultats sont évalués séparément par cible ;
   - **régime conjoint :** tous les estimateurs optimisent la même perte agrégée préspécifiée, avec normalisation calculée uniquement sur le train.
5. Inclure au minimum Ridge indépendant par cible, group lasso multi-sorties, et références simples (moyenne du train, persistance si série temporelle admissible). Ajouter Lasso indépendant si pertinent.
6. Rapporter le nombre de candidats évalués, les échecs de convergence, les valeurs de repli, les hyperparamètres retenus et la stabilité de sélection.
7. Rapporter MAE, RMSE, calibration et erreurs par cible ; publier la distribution des différences appariées entre modèles et les cas de transfert négatif. Ne jamais se limiter à un score agrégé.
8. Pour des données dépendantes, utiliser une incertitude adaptée aux unités indépendantes pertinentes (clusters ou séries), et non un bootstrap naïf des lignes.
9. Geler le protocole et les seuils d'utilité pratique avant d'ouvrir le holdout final.

## 5. Décisions de recherche

- Conserver l'évaluation rolling-origin actuelle comme **prototype de test logiciel / exploration synthétique**, avec sa règle de réglage documentée.
- Ne pas utiliser ses scores comme preuve d'une supériorité du PPM ou d'une valeur universelle des variables psychologiques.
- Avant toute conclusion confirmatoire, développer un évaluateur commun de plis et de budgets, et tester explicitement les deux régimes de réglage (par cible et conjoint).
- Pour PBM-TOGO-001, ne pas importer cette architecture temporelle : le test EHCVM 2021/22 est transversal et doit utiliser validation groupée par PSU/grappe, sous réserve de la documentation du plan de sondage.
- Toute comparaison réelle devra utiliser des données légalement accessibles, des variables harmonisées et un protocole préenregistré.

## 6. Conclusion

Le code possède des garde-fous utiles (prétraitement train-only, origines externes partagées, scores par cible), mais son réglage interne actuel est une coupure unique et les objectifs d'optimisation diffèrent entre modèles. La prochaine amélioration n'est donc pas de proclamer un vainqueur : c'est de rendre l'évaluation comparable, réplicable et alignée sur l'estimand. Ce diagnostic porte sur le protocole logiciel ; il ne constitue ni validation empirique du PPM ni preuve scientifique de Psychobusiness.
