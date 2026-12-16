# Monte-Carlo M0–M3 — résultats synthétiques du 16 décembre 2026

**Run CI :** 49919809250  
**Artefact :** 17055227956 (`ppm-simulation-results`)  
**Statut :** test logiciel synthétique ; aucun résultat empirique.

## 1. Configuration

- 100 graines par cellule ;
- tailles de panels synthétiques : n=200 et n=350 ;
- six DGP : null, weak_mean, dispersion, nonlinear, drift, noisy_measure ;
- 12 cellules au total ;
- validation temporelle expanding-window, prévision à un pas ;
- fenêtre minimale d'apprentissage : 32 % de n ;
- origine de prévision avancée par pas de 40 ;
- gains définis comme erreur du modèle de référence moins erreur du modèle augmenté ; un gain positif signifie une réduction de l'erreur.

Les quantiles q05/q95 sont les quantiles empiriques des 100 simulations, pas des intervalles de confiance. Les fréquences de gain positif ne sont ni des p-values, ni une puissance statistique.

## 2. Définition des modèles

Le moteur est un benchmark OLS expanding-window ; il ne s'agit pas du group lasso multi-sorties audité séparément.

| Modèle | Variables utilisées |
|---|---|
| M0 | x (prédicteur macro) |
| M1 | x + psych_mean |
| M2 | M1 + psych_sd + psych_skew |
| M3 | M2 + psych_mean_lag + psych_sd_change + psych_sd_sq |

Le benchmark sépare ainsi l'apport de la moyenne psychologique (M1), de la dispersion/asymétrie (M2), puis des dynamiques temporelles et de la non-linéarité (M3).

## 3. Résultats — apport de M2 sur M1

| DGP | n | Gain MAE moyen | Fréquence gain MAE positif | Gain RMSE moyen | Fréquence gain RMSE positif |
|---|---:|---:|---:|---:|---:|
| Null | 200 | -0,0028 | 0,48 | -0,0058 | 0,47 |
| Null | 350 | -0,0018 | 0,44 | -0,0040 | 0,39 |
| Weak mean | 200 | -0,0039 | 0,44 | -0,0063 | 0,46 |
| Weak mean | 350 | -0,0016 | 0,47 | -0,0042 | 0,39 |
| Dispersion | 200 | 0,1607 | 0,79 | 0,1771 | 0,81 |
| Dispersion | 350 | 0,1300 | 0,79 | 0,1569 | 0,77 |
| Nonlinear | 200 | 0,0024 | 0,50 | -0,0001 | 0,53 |
| Nonlinear | 350 | 0,0010 | 0,56 | 0,0040 | 0,55 |
| Drift | 200 | 0,0412 | 0,75 | 0,0446 | 0,71 |
| Drift | 350 | 0,0393 | 0,72 | 0,0479 | 0,83 |
| Noisy measure | 200 | -0,0091 | 0,37 | -0,0082 | 0,43 |
| Noisy measure | 350 | -0,0028 | 0,45 | -0,0022 | 0,46 |

### Interprétation M2

- Sous DGP null, M2 n'améliore pas M1 en moyenne.
- Sous weak_mean, l'ajout de dispersion et d'asymétrie n'apporte pas de gain supplémentaire notable.
- Sous dispersion, les gains moyens sont importants et positifs dans les deux tailles.
- Sous drift, les gains moyens sont positifs et le taux de gain positif est de 0,71–0,83.
- Sous nonlinear, M2 seul apporte peu ; le signal non linéaire est surtout capté par M3.
- Sous noisy_measure, M2 dégrade en moyenne MAE et RMSE.

Ce comportement est cohérent avec les DGP programmés : les mesures de dispersion portent un signal dans les scénarios dispersion/drift, mais pas dans le scénario nul ou lorsque les mesures sont bruitées. Il démontre que le moteur réagit aux mécanismes synthétiques codés ; il ne démontre pas que les données psychologiques réelles possèdent ces propriétés.

## 4. Résultats — apport de M3 sur M2

| DGP | n | Gain MAE moyen | Fréquence gain MAE positif | Gain RMSE moyen | Fréquence gain RMSE positif |
|---|---:|---:|---:|---:|---:|
| Null | 200 | -0,0039 | 0,47 | -0,0068 | 0,43 |
| Null | 350 | 0,0013 | 0,52 | 0,0021 | 0,53 |
| Weak mean | 200 | 0,0127 | 0,56 | 0,0107 | 0,54 |
| Weak mean | 350 | 0,0219 | 0,60 | 0,0243 | 0,62 |
| Dispersion | 200 | 0,0234 | 0,62 | 0,0176 | 0,59 |
| Dispersion | 350 | 0,0247 | 0,61 | 0,0290 | 0,67 |
| Nonlinear | 200 | 0,0536 | 0,67 | 0,0582 | 0,67 |
| Nonlinear | 350 | 0,0612 | 0,74 | 0,0757 | 0,77 |
| Drift | 200 | 0,0053 | 0,53 | 0,0041 | 0,51 |
| Drift | 350 | 0,0113 | 0,60 | 0,0132 | 0,64 |
| Noisy measure | 200 | -0,0023 | 0,50 | -0,0029 | 0,51 |
| Noisy measure | 350 | -0,0049 | 0,40 | -0,0045 | 0,44 |

M3 apporte surtout un gain dans le DGP nonlinear, puis des gains plus modestes dans weak_mean et dispersion. Il n'apporte pas de gain stable sous null, drift ou noisy_measure.

## 5. Résultats globaux M3 vs M0

Le gain total de M3 sur le modèle macro M0 est positif en moyenne dans les DGP à signal (weak_mean, dispersion, nonlinear, drift), mais négatif ou proche de zéro sous null et noisy_measure. Les distributions de gains restent larges ; les quantiles q05/q95 traversent zéro dans de nombreuses cellules.

## 6. Conclusion scientifique

Le benchmark montre une propriété logicielle attendue : l'ajout de variables psychologiques peut améliorer la prévision lorsque le DGP leur attribue un signal informatif, mais peut dégrader la prévision lorsqu'elles sont nulles ou trop bruitées. La dispersion et les dynamiques temporelles apportent des gains dans les DGP correspondants ; aucune amélioration universelle n'est observée.

**Ce qui est démontré :** la mécanique de prévision expanding-window, les contrôles de fuite, la reproductibilité et le comportement conditionnel du code sur des données synthétiques connues.

**Ce qui n'est pas démontré :** la validité des variables psychologiques dans une population, l'apport prédictif sur des données réelles, la transportabilité, la causalité ou la supériorité de Psychobusiness sur les disciplines voisines.

La prochaine étape scientifique est une validation réelle pré-enregistrée sur EHCVM, Afrobarometer ou Global Findex, avec baselines, poids et structure de sondage vérifiés.
