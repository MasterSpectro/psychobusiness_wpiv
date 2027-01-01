# PPM V2 — références naïves complémentaires

**Version :** 1.0 — 1 janvier 2027  
**Statut :** extension du banc logiciel de prévision à un pas ; validation synthétique/logicielle uniquement.

## Objectif

Le moteur PPM V2 possédait déjà une référence de persistance. Cette extension ajoute deux références univariées simples, calculées sur la même fenêtre d'entraînement que les modèles PPM et évaluées aux mêmes origines chronologiques :

1. **NAIVE_PERSISTENCE** : dernière valeur observée de la cible.
2. **NAIVE_EXPANDING_MEAN** : moyenne de toutes les valeurs de la cible observées dans la fenêtre d'entraînement.
3. **NAIVE_DRIFT_LINEAR_TREND** : extrapolation à l'origine suivante de la tendance linéaire OLS de la cible, estimée uniquement sur la fenêtre d'entraînement.

Pour la cible (y_t), la moyenne naïve à l'origine (o) est :

\[
\hat y_{o+1|o}^{mean}=\frac{1}{o}\sum_{t=1}^{o} y_t.
\]

La persistance est :

\[
\hat y_{o+1|o}^{pers}=y_o.
\]

La référence de tendance estime (y_t=a+bt+u_t) sur les observations disponibles jusqu'à (o), puis calcule :

\[
\hat y_{o+1|o}^{drift}=y_o+\hat b(t_{o+1}-t_o).
\]

Le code estime la pente par régression linéaire sur tous les temps d'entraînement et utilise uniquement les données antérieures à l'origine.

## Comparabilité

- Les trois références utilisent exactement les mêmes origines externes que les modèles M0–M3, les ablations univariées et le group lasso.
- Les scores MAE et RMSE sont calculés séparément pour chaque cible.
- Aucune référence n'accède aux observations postérieures à l'origine.
- Les résultats des références ne doivent pas être comparés à des modèles évalués sur un autre horizon ou un autre jeu d'origines.
- Le modèle M0 reste la référence économique multivariée de base ; les références naïves ne la remplacent pas.

## Tests

Le test de non-régression vérifie la présence des trois références, leur évaluation sur le même nombre d'origines, et la non-négativité des MAE/RMSE. Les tests ne démontrent pas qu'une référence est optimale ni qu'un modèle PPM la surpasse sur des données réelles.

## Limites

- Évaluation actuelle à un pas avec fenêtre croissante ; pas de preuve sur des horizons multiples.
- Le modèle de tendance linéaire peut extrapoler mal en présence de ruptures, de saisonnalité ou de non-stationnarité.
- Aucune implémentation ARIMA ou ETS n'est ajoutée ici ; elles nécessitent un audit préalable des fréquences, saisons, révisions et disponibilités des séries.
- Aucun benchmark réel n'est exécuté dans cette PR.
- Les dates de disponibilité des prédicteurs psychologiques et macroéconomiques doivent être alignées avec l'origine de prévision avant tout usage réel.
- Les analyses confirmatoires WPIV/CES restent inchangées.

## Critère d'interprétation

Un score PPM inférieur aux trois références naïves serait un résultat de benchmark logiciel, pas une preuve suffisante de validité générale. Toute affirmation empirique exige des données admissibles, une chronologie de publication vérifiée, un holdout final intact, des comparaisons appariées et une réplication indépendante.
