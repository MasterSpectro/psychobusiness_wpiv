# Psychobusiness Statistical Evidence Engine — V1

**Statut :** prototype méthodologique et logiciel ; tests sur données synthétiques uniquement.  
**Dépendance :** comparateur strictement apparié (PR #91), diagnostics temporels (PR #92).

## Objet

Quantifier l'incertitude autour des gains d'erreur d'un modèle candidat face à une baseline, sans transformer un classement descriptif en preuve de supériorité. Le moteur n'entraîne aucun modèle et ne modifie pas les prévisions.

## Estimand et convention de signe

Pour chaque origine appariée, l'erreur est (e_t = y_t - \hat y_t). Le gain MAE est (MAE_{baseline} - MAE_{candidat}), et le gain RMSE est (RMSE_{baseline} - RMSE_{candidat}). Un gain positif signifie que le candidat a une erreur plus faible. Les calculs restent séparés par cible et horizon.

## Incertitude temporelle

Le module applique un bootstrap circulaire par blocs mobiles aux paires d'erreurs alignées dans le temps. L'ordre chronologique est établi à partir de `valid_time`, puis de `origin` en cas d'égalité : les identifiants de prévision ne sont jamais supposés chronologiques. Chaque réplication rééchantillonne des blocs contigus pour conserver une partie de la dépendance sérielle, puis recalcule les gains MAE et RMSE. La longueur de bloc doit être positive et ne peut dépasser le nombre d'origines appariées. Les quantiles donnent des intervalles bootstrap. Une graine explicite rend les résultats reproductibles.

Le choix de longueur de bloc est substantiel : il doit être justifié par la fréquence, la dynamique des erreurs et la quantité de données. Une analyse de sensibilité sur plusieurs longueurs de bloc est recommandée avant toute interprétation empirique. Les blocs circulaires sont un outil pratique, pas une solution universelle.

## Sensibilité aux observations

Le module calcule aussi l'étendue du gain MAE en retirant successivement une origine. Si le signe du gain change après retrait d'une seule origine, le résultat est sensible à cette observation. Ce diagnostic n'est ni un intervalle de confiance ni une preuve de biais.

## Interprétation

- Les intervalles décrivent l'incertitude de rééchantillonnage sous le schéma choisi.
- La proportion de réplications où le gain est positif est une probabilité bootstrap descriptive, **pas une p-value**.
- Un intervalle qui exclut zéro ne suffit pas à lui seul à établir une supériorité scientifique : il faut examiner le plan de prévision, le choix de baseline, les comparaisons multiples, la stabilité, les ruptures et la provenance des données.
- Aucun ajustement pour comparaisons multiples n'est effectué.
- Les tests actuels utilisent des fixtures synthétiques : ils ne démontrent aucune performance empirique de Psychobusiness.

## Garde-fous empiriques

Le label `empirical` est une déclaration de l'appelant, non une certification. Avant d'utiliser des données réelles, auditer les dates de disponibilité des prédicteurs, les origines de prévision, les fenêtres d'entraînement, les révisions de données, les pondérations et plans d'enquête, les valeurs manquantes et la séparation temporelle train/test.

## Suite méthodologique

Avant d'utiliser ce moteur sur CES ou une autre source réelle :
1. figer le protocole et les horizons ;
2. choisir la baseline avant d'observer les résultats ;
3. justifier les longueurs de bloc et conduire une sensibilité ;
4. définir les comparaisons primaires et gérer la multiplicité ;
5. répliquer sur une période ou un pays tenu à l'écart ;
6. publier les résultats négatifs et les diagnostics de sensibilité.
