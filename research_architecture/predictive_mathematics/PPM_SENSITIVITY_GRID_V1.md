# PPM V1.1 — grille de sensibilité effets/bruit et holdout final

**Branche :** `research/ppm-survey-weights-prototype`  
**Statut :** implémentation versionnée ; exécution CI en cours au 16 décembre 2026.  
**Workflow :** [PPM sensitivity grid and final chronological holdout](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49744160050).

## Plan de simulation

- Scénarios : nul, effet moyen faible, dispersion, non-linéarité, dérive temporelle et mesure psychologique bruitée.
- Intensité d'effet : 0 ; 0,5 ; 1 ; 1,5 pour les quatre DGP à signal ; effet fixé à zéro pour les scénarios nul et mesure bruitée.
- Bruit de mesure : 0 ; 0,5 ; 1 ; 1,5.
- Tailles de panel : 200 et 350.
- 50 graines par cellule.
- 72 cellules par taille, soit 144 cellules et 7 200 panels synthétiques pour la grille.
- Validation expanding-window à un pas, pas de 10 observations, minimum d'entraînement de 32 %.
- Comparaisons : persistance naïve→M0, M0→M1, M1→M2, M2→M3 et M0→M3.
- Métriques : MAE et RMSE ; gains positifs, négatifs et nuls, moyenne, médiane, écart-type et quantiles 5/95.

## Holdout chronologique final

Un second volet réserve les 20 % dernières observations de chaque panel. Pour chaque scénario et taille, 50 graines sont utilisées, soit 600 panels. Les modèles sont estimés une seule fois sur le bloc initial et évalués sur la partie finale intacte. Il n'y a ni découpage aléatoire, ni ré-estimation sur le test, ni sélection de modèle fondée sur le test.

## Contrôles logiciels

La suite de tests vérifie notamment :
- l'identité des DGP quand l'effet et le bruit sont fixés à zéro ;
- le contrôle explicite des paramètres d'effet et de bruit ;
- l'absence de chevauchement temporel entre entraînement et holdout ;
- un échantillon de test commun aux modèles ;
- le comportement déterministe de la grille ;
- l'absence de régularisation implicite dans l'OLS et le WLS par défaut.

## Règles d'interprétation

Ce banc vérifie le comportement du logiciel sous les mécanismes synthétiques programmés. Les fréquences d'amélioration ne sont ni des p-values, ni des taux de rejet, ni une puissance statistique. Les résultats ne valident pas les mesures psychologiques, ne démontrent pas un mécanisme économique réel et ne constituent pas une validation empirique de Psychobusiness.

Le WLS demeure un estimateur ponctuel par poids de cas. Sans strates, unités primaires, poids répliqués et corrections de non-réponse, aucune inférence fondée sur un plan d'enquête complexe ne doit être publiée.
