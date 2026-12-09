# M0–M3 — premier test hors période

Découpage temporel fixe : vagues 31–53 pour l’apprentissage (`n=23`) et vagues 54–60 pour le test (`n=7`).

| Modèle | Contenu | MAE test | RMSE test |
|---|---|---:|---:|
| M0 | moyenne historique de la cible | 1,8385 | 1,8423 |
| M1 | HICP au mois de l’enquête | 0,5009 | 0,6093 |
| M2 | M1 + moyenne C1120 | 0,4906 | 0,6076 |
| M3 | M2 + entropie + désaccord JSD + masse extrême C1152 | 0,5722 | 0,5949 |

## Lecture scientifique

Dans ce premier découpage, M3 réduit légèrement le RMSE par rapport à M2, mais dégrade le MAE. Le test ne comporte que sept vagues et les modèles ne comprennent pas encore l’ensemble des contrôles économiques prévus. Ce résultat ne constitue donc pas un soutien robuste à H_P2 ; il justifie seulement une évaluation plus complète avec davantage d’issues observées et des spécifications stabilisées.

Les coefficients sont conservés dans `nested_models_out_of_time.csv`. Aucune interprétation causale n’est autorisée.
