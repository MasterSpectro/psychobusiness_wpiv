# PPM V2 — contrôle de disponibilité temporelle des prédicteurs

**Version :** 1.0 — 1 janvier 2027  
**Statut :** garde-fou logiciel ; tests synthétiques uniquement.

## Pourquoi ce contrôle est nécessaire

Une validation chronologique ne suffit pas si les prédicteurs de la ligne test n'étaient pas réellement disponibles à la date où la prévision aurait été produite. Le moteur PPM utilise les valeurs des prédicteurs de la ligne évaluée pour estimer le résultat de cette même ligne. Sans dates de disponibilité, cette opération doit être interprétée comme une estimation conditionnelle contemporaine, et non comme une prévision opérationnelle.

## Contrat d'entrée

L'argument facultatif `availability_by_feature` est un dictionnaire :
- clé : nom exact d'un prédicteur utilisé par les blocs M0–M3, les ablations et le modèle multi-tâches ;
- valeur : séquence de dates/heures de disponibilité, alignée ligne par ligne avec `rows` ;
- les valeurs doivent être numériques finies et exprimées dans la même échelle temporelle que `PanelRow.time`.

Pour chaque origine externe (i), le moteur définit l'origine de prévision comme l'horodatage de la dernière ligne d'entraînement, (t_{i-1}). Chaque prédicteur de la ligne test (i) doit satisfaire :

\[
a_{i,j} \leq t_{i-1},
\]

où (a_{i,j}) est la date réelle de disponibilité du prédicteur (j) pour la ligne (i).

Le contrôle vérifie la présence de toutes les clés, la longueur des séquences, les valeurs finies et la règle de disponibilité. Toute violation bloque l'évaluation.

## Interprétation des sorties

- Sans dates de disponibilité : `forecast_readiness = unverified` et `prediction_interpretation = contemporaneous_conditional_estimation_not_an_operational_forecast`.
- Avec dates fournies et toutes les vérifications réussies : `forecast_readiness = passed` et `prediction_interpretation = forecast_eligible_on_temporally_audited_inputs`.
- En cas de date manquante, invalide ou postérieure à l'origine : exception et arrêt de l'évaluation.

Le statut `passed` signifie uniquement que les horodatages fournis respectent la règle codée. Il ne certifie pas l'authenticité des métadonnées, l'exactitude de l'horloge, la disponibilité publique, ni l'absence de révisions ultérieures.

## Conditions avant usage empirique

1. Conserver pour chaque série sa source, sa fréquence, sa date de référence, sa date de publication et sa date de révision.
2. Utiliser le calendrier de publication réellement connu à chaque origine, pas une date rétrospective reconstruite.
3. Pour les enquêtes, distinguer la période de collecte, la date de clôture, la date de diffusion et la date d'accès du chercheur.
4. Gérer les retards, révisions, valeurs provisoires et changements de définition.
5. Éviter de transformer une date de publication nationale en date de disponibilité automatique pour chaque répondant ou chaque vague.
6. Conserver un holdout final intact et comparer PPM aux références naïves sur exactement les mêmes origines.

## Limites

- Le contrôle est au niveau des prédicteurs et des lignes ; il ne vérifie pas la provenance documentaire.
- Les timestamps doivent être fournis par l'utilisateur à partir de métadonnées vérifiées. Le moteur ne les invente pas.
- Les données synthétiques ne valident pas la disponibilité réelle des variables psychologiques ou économiques.
- Un prédicteur disponible à l'origine peut rester endogène, mal mesuré, révisé ou conceptuellement inadapté.
- Ce contrôle ne démontre ni causalité, ni validité prédictive empirique, ni stabilité hors période.
- Les analyses confirmatoires WPIV/CES restent inchangées.
