# Moteur de comparaison appariée des prévisions — V1

**Statut :** prototype logiciel ; tests sur fixtures synthétiques uniquement.  
**Branche :** `research/paired-forecast-comparison-v1-2027-01-01`.

## Rôle

Cette couche ne ré-estime aucun modèle. Elle reçoit les prévisions produites par PPM V2, ses baselines ou un modèle externe, puis vérifie que les comparaisons sont faites sur les mêmes cibles, horizons, origines et observations réalisées.

Chaque enregistrement contient : `model_id`, `target_id`, `origin`, `valid_time`, `horizon`, `actual`, `predicted`.

## Garde-fous

- Chaque modèle doit fournir exactement le même ensemble d'origines dans une cellule cible × horizon.
- Les valeurs observées et les dates de réalisation doivent être identiques entre modèles pour une origine donnée.
- Les doublons, valeurs non finies, horizons invalides et baselines absentes sont rejetés.
- Les cibles et horizons différents restent dans des cellules séparées ; aucune agrégation arbitraire entre unités différentes.
- Les gains sont calculés comme erreur de la baseline moins erreur du candidat : un gain positif indique une réduction d'erreur.

## Indicateurs

MAE, RMSE et erreur moyenne signée par modèle ; gains appariés de MAE/RMSE et amélioration relative de MAE versus baseline. Si la MAE de la baseline est nulle, l'amélioration relative est laissée à `null`.

## Limites

L'outil ne prouve pas que les prévisions sont réellement hors échantillon et ne contrôle pas lui-même les dates de disponibilité des prédicteurs. Ces audits restent en amont, notamment dans le contrôle temporel PPM V2. Il ne calcule ni intervalles de confiance ni tests de comparaison statistique ; les erreurs sont dépendantes dans le temps et nécessitent une procédure adaptée avant inférence. Aucun résultat synthétique n'est une validation empirique de Psychobusiness.
