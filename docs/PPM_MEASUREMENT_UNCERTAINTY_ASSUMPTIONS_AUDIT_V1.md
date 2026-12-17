# Audit des hypothèses de propagation de l'incertitude de mesure PPM

**Date :** 17 décembre 2026  
**Statut :** audit de méthode et de logiciel ; aucune estimation sur données réelles.  
**Composants :** `measurement_uncertainty.py`, `measurement_uncertainty_benchmark.py`.

## 1. Objet

Le module propage une incertitude supposée sur trois indicateurs (`psych_mean`, `psych_sd`, `psych_skew`) dans les scores prédictifs. Il propose deux contrats de covariance :

- une matrice 3×3 par période, avec indépendance des erreurs entre périodes ;
- une matrice jointe 3T×3T, qui peut représenter des dépendances entre périodes.

Il s'agit d'une analyse Monte-Carlo conditionnelle aux matrices de covariance fournies. Elle ne produit pas des intervalles de confiance tenant compte automatiquement du plan de sondage, ni une validation d'un modèle latent.

## 2. Hypothèses explicites du code

1. Les trois champs psychométriques sont représentés par un vecteur observé et une covariance connue/fournie par l'appelant.
2. Les tirages suivent une approximation gaussienne obtenue par factorisation de Cholesky d'une matrice positive semi-définie.
3. Dans le contrat par période, les erreurs de mesure sont indépendantes entre périodes ; cette hypothèse peut être inadaptée en cas de biais de méthode, de répondant stable ou d'erreurs persistantes.
4. Dans le contrat joint, la dépendance temporelle est possible, mais la dimension et l'ordre des variables doivent correspondre exactement aux lignes fournies.
5. Les écarts-types psychométriques tirés sont tronqués à une borne inférieure de 0,05. Cette règle est une décision de stabilisation logicielle, pas une propriété empirique.
6. Les variables dérivées (`psych_mean_lag`, `psych_sd_change`, `psych_sd_sq`) sont recalculées à partir de la séquence tirée.

## 3. Risques et limites à ne pas masquer

- Une covariance arbitraire ou issue d'une hypothèse de travail ne devient pas une estimation de l'erreur de mesure réelle.
- Les résultats dépendent de la forme gaussienne, des covariances, de la borne 0,05 et de la spécification des modèles aval.
- La remise à zéro du retard au début de chaque séquence implique que l'appelant doit fournir des séquences correctement ordonnées et homogènes. Le module ne gère pas automatiquement plusieurs individus ou ménages entrelacés, ni les ruptures de séquence ; il ne doit donc pas être appliqué tel quel à un panel multi-unités sans segmentation préalable.
- Les champs de covariance doivent être estimés à partir d'une procédure défendable : répétitions, validation test-retest, modèle de mesure, réplicats ou méthode d'enquête appropriée. Ils ne sont pas identifiés par le seul modèle prédictif.
- Les quantiles Monte-Carlo sont des distributions conditionnelles aux paramètres et aux hypothèses fournis, pas des intervalles de confiance fréquentistes ou bayésiens sur les effets psychologiques.

## 4. Contrôles logiciels

Les tests existants couvrent notamment : covariance nulle (identité des indicateurs), recalcul des variables dérivées, dimensions incorrectes, asymétrie, non-positivité semi-définie, reproductibilité des tirages, cohérence du benchmark, dépendance entre périodes sous covariance jointe, et exclusivité des deux contrats de covariance.

Le workflow PPM inclut maintenant explicitement la suite `test_measurement_uncertainty` afin que ces contrôles soient exécutés avec les autres tests du moteur.

## 5. Prochaine étape empirique admissible

Avant toute interprétation substantielle, il faudra documenter, pour chaque item et population :

- formulation, répondant, modalités, période de référence et mode de collecte ;
- fiabilité et validité de mesure (sans postuler un facteur latent unique) ;
- source de l'estimation de variance/covariance et incertitude sur cette estimation ;
- traitement des non-réponses et effets de plan ;
- stabilité des résultats sous covariances alternatives plausibles.

Pour EHCVM, cette étape dépend d'abord de l'accès légal aux microdonnées et de l'authentification du plan de sondage. Les variances de mesure ne doivent pas être inventées à partir des seules distributions transversales.

## 6. Conclusion

Le module constitue un outil de stress-test de la sensibilité prédictive à une incertitude de mesure explicitée. Il n'est pas un modèle psychométrique validé et ne prouve pas que les construits subjectifs sont fiables, comparables ou causalement actifs. Le principal résultat scientifique possible de cette analyse peut être négatif : si de faibles incertitudes plausibles suffisent à annuler le gain prédictif, la revendication d'apport robuste doit être réduite ou abandonnée.
