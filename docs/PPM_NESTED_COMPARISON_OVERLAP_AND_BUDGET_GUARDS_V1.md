# Durcissement de la comparaison temporelle imbriquée PPM — v1

**Date :** 17 décembre 2026  
**Statut :** amélioration logicielle testable ; aucune validation empirique.  
**Branche de travail :** `research/ppm-comparison-overlap-budget-guards-v1`

## 1. Problème traité

L'évaluateur imbriqué compare le group lasso multi-sorties, Ridge indépendant par cible et une référence moyenne d'entraînement. Les trois estimateurs consomment les mêmes plis externes et les mêmes plis internes temporels. Deux risques restaient néanmoins insuffisamment contrôlés :

1. des blocs de validation qui se chevauchent peuvent compter plusieurs fois les mêmes observations dans les scores agrégés ;
2. les grilles d'hyperparamètres avaient des nombres de candidats différents (sept pour Ridge, cinq pour le group lasso), ce qui rendait le budget de recherche nominal inégal.

## 2. Modifications

- L'évaluateur refuse désormais tout `outer_step < outer_validation_size` et tout `inner_step < inner_validation_size`.
- Les blocs peuvent être espacés, mais les observations de validation ne sont pas répétées.
- La grille Ridge contient maintenant cinq candidats, comme la grille group lasso.
- Le résultat exporté indique le nombre de candidats testés pour chaque famille.
- Les tests couvrent le rejet des chevauchements internes et externes, l'égalité du nombre de candidats et le maintien d'un échantillon de test identique entre estimateurs.
- Le workflow PPM exécute explicitement les tests de comparaison imbriquée et de génération des plis temporels sur cette branche.

## 3. Ce que cette amélioration ne résout pas

L'égalité du nombre de candidats ne signifie pas égalité parfaite de complexité statistique ni équivalence des espaces de recherche. Les paramètres Ridge et group lasso n'ont pas la même géométrie ni nécessairement la même plage d'effets. Une analyse de sensibilité des grilles reste nécessaire.

Le comparateur actuel optimise une perte conjointe normalisée pour les deux estimateurs. Il ne démontre pas la supériorité d'un régime de réglage par cible. Il ne compare pas Lasso indépendant, qui n'est pas implémenté dans ce module.

Il ne reconstruit pas non plus les dates de disponibilité des variables, les millésimes de données, les ruptures structurelles, les poids ou le plan de sondage. Cette architecture temporelle ne doit pas être transposée au test transversal EHCVM PBM-TOGO-001.

## 4. Critère d'acceptation technique

- tests unitaires de l'évaluateur et des plis temporels réussis ;
- mêmes observations de test pour les estimateurs comparés ;
- aucune répétition des observations dans les blocs de validation internes ou externes ;
- budget candidat déclaré et identique en nombre ;
- échecs de convergence signalés, sans substitution silencieuse par une valeur de repli.

## 5. Interprétation scientifique

Cette PR améliore l'intégrité de la comparaison logicielle. Elle ne produit aucun résultat empirique nouveau et n'établit ni la validité du PPM, ni un mécanisme psychologique, ni la valeur scientifique autonome de Psychobusiness. La validation réelle demeure conditionnée à des données appropriées, à la disponibilité historique des variables et à un protocole adapté à l'estimand.
