# PPM V2 — contrat du moteur d'évaluation intégré (prototype)

**Statut :** prototype logiciel de recherche, testé sur données synthétiques uniquement.  
**Exécution empirique :** non autorisée.  
**Module :** `wpiv/ppm_v2_evaluation.py`

## Périmètre

Le moteur reçoit une série d'observations réelles et des prévisions déjà produites par plusieurs modèles, indexées par origine temporelle. Il ne construit pas les jeux d'entraînement, n'ajuste aucun modèle, ne choisit aucun hyperparamètre et ne certifie aucune date de diffusion. Les origines doivent avoir été préparées et contrôlées en amont.

Chaque modèle peut fournir une prévision ponctuelle (valeur numérique) ou un enregistrement `point`, avec éventuellement les bornes `lower` et `upper`. Les deux bornes doivent être présentes ensemble, finies et ordonnées.

## Comparabilité temporelle

L'ensemble de comparaison est l'intersection exacte des origines présentes dans les observations et dans chaque modèle. Les origines exclues sont restituées par modèle et pour les observations. Cela évite de comparer des scores calculés sur des périodes différentes.

Le moteur exige au moins deux modèles. Il refuse les valeurs non finies, les prévisions sans valeur ponctuelle, les intervalles incomplets ou inversés, et les ensembles sans origine commune.

## Mesures calculées

Pour chaque modèle, sur les seules origines communes :

- MAE : moyenne des erreurs absolues ;
- RMSE : racine de la moyenne des erreurs quadratiques ;
- erreur moyenne signée « prévision moins réalisé » ; son opposé « réalisé moins prévision » est également fourni ;
- nombre de prévisions ponctuelles évaluées.

Pour chaque modèle, les intervalles disponibles sont évalués séparément : couverture empirique observée et largeur moyenne. Le nombre d'intervalles et le nombre d'origines communes sans intervalle sont explicités. Le niveau nominal n'est pas deviné : il reste nul si aucune déclaration distincte n'est fournie. La couverture observée ne démontre donc pas, à elle seule, la calibration.

Pour chaque paire ordonnée A/B, la différence est définie comme MAE(A) moins MAE(B) : une valeur négative favorise A. Si une longueur de bloc est fournie, un intervalle bootstrap par blocs mobiles appariés est calculé sur les différences d'erreur absolue. Il quantifie l'incertitude de la différence moyenne ; il ne constitue pas une preuve causale.

## Mesures non implémentées dans ce moteur

- **MASE** : exige une échelle naïve calculée dans chaque fenêtre d'entraînement, pas une échelle reconstruite après coup.
- **WIS** : exige des quantiles ou des niveaux d'intervalles nominaux définis et cohérents.
- **Calibration prédictive** : exige une calibration chronologique indépendante, sans chevauchement avec l'ajustement ni le réglage.
- **Inférence de supériorité** : nécessite un audit préalable du nombre effectif de blocs temporels, de la dépendance induite par les horizons et d'un seuil de gain pratique préenregistré.

Ces mesures ne doivent pas être remplacées par des approximations silencieuses.

## Provenance et limites

Un champ de provenance facultatif peut contenir la cible, l'horizon, les origines, les fenêtres d'entraînement, les configurations, les versions de données, les dates de diffusion et les variables. Le moteur restitue ce champ sans en authentifier le contenu. La vérification « aucune information postérieure à l'origine » doit être effectuée par un contrôle de disponibilité distinct, avant l'évaluation.

Les tests CI sont des tests de contrat logiciel sur fixtures synthétiques. Ils ne certifient ni les microdonnées CES, ni les vintages HICP, ni les variables disponibles à une origine, ni une performance empirique de Psychobusiness.

## Décisions scientifiques toujours ouvertes

1. Ne pas fusionner la cible HICP France à t+12 et l'indicateur comportemental CES C6120 à la vague suivante.
2. Ne pas substituer C1120 à C6120 : les deux variables décrivent des construits différents tant que leur équivalence n'est pas démontrée.
3. Ne pas considérer M0–M3 comme une comparaison opérationnelle terminée : les définitions des caractéristiques, les cibles et les modèles doivent être verrouillés avant exécution.
4. Ne pas annoncer de gain prédictif avant certification des vintages, des horodatages de diffusion, de la disponibilité des prédicteurs et du protocole de validation final.

