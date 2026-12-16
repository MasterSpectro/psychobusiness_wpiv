# PPM V1.4 — covariance psychométrique conjointe dans le temps

## Motivation

La V1.3 initiale utilisait une matrice de covariance 3×3 par vague et supposait l'indépendance des erreurs de mesure entre vagues. Cette hypothèse peut être inadaptée aux panels longitudinaux ou aux échantillons qui partagent des unités.

V1.4 ajoute un second contrat d'entrée : une covariance conjointe de dimension 3T × 3T pour T vagues. Elle permet de conserver simultanément les covariances entre les trois indicateurs d'une même vague et les covariances entre vagues.

## Construction de la covariance conjointe

Pour chaque réplication officielle r du plan d'enquête, former un vecteur aligné :

`b_r = (mean_1, sd_1, skew_1, ..., mean_T, sd_T, skew_T)`

Former de la même manière l'estimation complète et appliquer les facteurs globaux, facteurs par réplication et convention de centrage documentés par l'enquête. Le module générique `survey_design/replicate_variance.py` peut calculer la covariance de ce vecteur aplati, à condition que les réplications soient alignées sur les mêmes unités et vagues.

Le plan de réplication doit préserver les liens entre les vagues. Des poids indépendants générés séparément à chaque vague ne permettent pas de reconstruire les covariances intertemporelles d'un véritable panel.

## Tirages conjoints

Le vecteur de mesures est perturbé par une approximation normale multivariée de dimension 3T. La factorisation de Cholesky est calculée une fois par exécution, puis réutilisée pour tous les tirages. Après chaque tirage, les retards, variations et termes quadratiques du moteur PPM sont recalculés.

Deux voies sont désormais disponibles :
- matrices 3×3 par vague : hypothèse explicite d'indépendance des erreurs entre vagues ;
- matrice 3T × 3T : covariance croisée dans le temps préservée.

## Tests

Les tests vérifient :
- la préservation d'une corrélation intertemporelle connue ;
- le contrat de dimension de la covariance conjointe ;
- la reproductibilité et le calcul des métriques sur holdout ;
- l'exclusivité des deux contrats de covariance ;
- la compatibilité avec le chemin antérieur à covariance par vague.

## Limites

L'approche demeure une approximation normale conditionnelle aux covariances fournies. Elle ne remplace pas le bootstrap de plan, les poids répliqués officiels, un modèle latent conjoint ni une analyse de sensibilité aux erreurs non normales. La taille de la matrice 3T × 3T peut devenir coûteuse lorsque T est grand.

Aucune microdonnée réelle ni aucun plan d'enquête officiel n'est encore connecté. La V1.4 étend le contrat logiciel et les tests synthétiques ; elle ne constitue pas une validation empirique.
