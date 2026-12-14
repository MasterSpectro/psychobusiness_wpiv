# PPM — résultats du banc d'essai synthétique V1

**Statut :** test logiciel exploratoire, non empirique.  
**Générateur :** six DGP synthétiques, graine fixe 20261214, 500 observations par scénario.  
**Validation :** fenêtre croissante, prévision à un pas, 160 observations initiales, origine glissante avec pas de 4.  
**Métrique principale affichée :** MAE ; RMSE fourni en complément.  
**Modèles :** persistance naïve, M0, M1, M2, M3.

| Scénario | Persistance MAE | M0 MAE | M1 MAE | M2 MAE | M3 MAE |
|---|---:|---:|---:|---:|---:|
| Nul | 0.680 | 0.389 | 0.389 | 0.403 | 0.403 |
| Effet moyen faible | 0.798 | 0.476 | 0.400 | 0.418 | 0.401 |
| Effet de dispersion | 0.877 | 0.584 | 0.584 | 0.412 | 0.397 |
| Effet non linéaire | 0.744 | 0.486 | 0.488 | 0.477 | 0.412 |
| Dérive temporelle | 0.805 | 0.501 | 0.503 | 0.453 | 0.441 |
| Mesure bruitée | 0.676 | 0.382 | 0.388 | 0.387 | 0.391 |

| Scénario | Persistance RMSE | M0 RMSE | M1 RMSE | M2 RMSE | M3 RMSE |
|---|---:|---:|---:|---:|---:|
| Nul | 0.839 | 0.488 | 0.491 | 0.501 | 0.496 |
| Effet moyen faible | 1.010 | 0.607 | 0.513 | 0.526 | 0.494 |
| Effet de dispersion | 1.056 | 0.720 | 0.721 | 0.503 | 0.492 |
| Effet non linéaire | 0.931 | 0.622 | 0.625 | 0.619 | 0.510 |
| Dérive temporelle | 0.979 | 0.662 | 0.666 | 0.597 | 0.587 |
| Mesure bruitée | 0.860 | 0.487 | 0.494 | 0.493 | 0.495 |

## Lecture correcte

- **Scénario nul :** M0 reste meilleur que M2/M3 en MAE. Le banc d'essai n'impose donc pas un gain psychologique.
- **Effet moyen :** M1 améliore nettement M0, conformément au signal injecté.
- **Dispersion :** M2 améliore nettement M1.
- **Non-linéarité :** le terme quadratique introduit dans M3 permet de retrouver le signal.
- **Dérive :** les modèles enrichis améliorent ici le score agrégé, mais cette seule moyenne ne démontre pas une robustesse à la rupture ; une analyse par sous-période et un test final intact sont requis.
- **Mesure bruitée :** les ajouts psychologiques n'améliorent pas M0 ; c'est un résultat utile, cohérent avec le risque de perte d'information par erreur de mesure.

## Limites

Ces résultats proviennent d'un générateur écrit pour produire les relations testées. Ils montrent que le code peut détecter certains signaux programmés, pas que ces signaux existent dans les économies réelles. Une seule graine et un seul paramétrage ne suffisent pas à caractériser la puissance, le taux de faux positifs ou la stabilité. Il faudra répéter les simulations sur plusieurs graines et tailles d'échantillon, varier l'intensité des effets, puis examiner les distributions des gains.

Le prototype est limité aux régressions OLS, à une cible continue, à un horizon d'un pas et à une validation temporelle simple. Les pondérations d'enquête, l'incertitude des mesures collectives, les intervalles prédictifs, la calibration probabiliste, les tests de comparaison avec dépendance temporelle et la validation géographique restent à développer.

**Conclusion autorisée :** le prototype M0-M3 passe un premier banc d'essai logiciel synthétique déterministe.  
**Conclusion non autorisée :** la Psychobusiness améliore déjà la prévision économique dans les données réelles.
