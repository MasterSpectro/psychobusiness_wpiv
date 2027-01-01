# Psychobusiness Model Intelligence — V1

**Statut :** prototype logiciel ; contrat testé sur fixtures synthétiques.  
**Branche :** `research/model-intelligence-diagnostics-v1-2027-01-01`.  
**Dépendance :** moteur de comparaison appariée de la PR #91.

## Rôle

Cette couche reçoit les mêmes enregistrements de prévision que `forecast_comparison.py`. Elle ne ré-estime pas les modèles et ne reconstruit pas un second moteur de prévision. Elle ajoute un classement descriptif et des diagnostics temporels.

## Classement

Le classement est calculé séparément dans chaque cellule `target_id × horizon`, par ordre croissant de MAE, puis RMSE, puis valeur absolue du biais moyen. Aucun score composite ne mélange des cibles ou des horizons de nature ou d'unité différentes.

Pour chaque modèle, le verdict apparié versus baseline est l'un des suivants :

- `improves_both` : MAE et RMSE sont toutes deux meilleures ;
- `worse_on_both` : MAE et RMSE sont toutes deux pires ;
- `metric_tradeoff` : une métrique s'améliore et l'autre se dégrade ;
- `tie` : égalité sur les deux métriques.

Ces verdicts sont descriptifs et non des tests de significativité.

## Diagnostic temporel

Les origines sont ordonnées par `valid_time`, puis `origin`. Des fenêtres glissantes, éventuellement chevauchantes, sont calculées sur les mêmes origines pour tous les modèles. Chaque fenêtre fournit son classement et ses gains appariés contre la baseline. Le résumé compte les fenêtres où la MAE du candidat est meilleure, pire ou égale à celle de la baseline.

Pour des données empiriques, les dates doivent être des chaînes chronologiques triables (de préférence ISO-8601). Les fenêtres qui se chevauchent ne sont pas indépendantes : leurs décomptes ne constituent pas des tests statistiques.

## Qualification des preuves

L'appel doit fournir explicitement `evidence_class` :

- `synthetic` : le résultat est un test logiciel / une expérience sur données simulées ; il ne valide aucune performance réelle de Psychobusiness ;
- `empirical` : les enregistrements sont déclarés empiriques par l'appelant, mais ce module ne vérifie pas indépendamment la source, la disponibilité temporelle des prédicteurs, les pondérations d'enquête ni le caractère réellement hors échantillon.

La provenance et l'audit temporel restent des responsabilités en amont. Le label empirique n'est pas un certificat.

## Combinaison de modèles

Aucun ensemble ou modèle combiné n'est entraîné ici. Une combinaison ne sera envisagée qu'après diagnostic de complémentarité des erreurs, validation temporelle indépendante, règle de pondération définie à l'avance et comparaison appariée à chaque modèle individuel et à la baseline.

## Limites

- Pas d'intervalle de confiance, de test de significativité ou d'inférence causale.
- Pas d'agrégation inter-cibles ou inter-horizons.
- Pas de vérification autonome de la provenance des données.
- Pas de détection causale de rupture structurelle ; les fenêtres ne font que signaler des variations de performance.
- Aucun résultat empirique n'est revendiqué par les tests actuels.
