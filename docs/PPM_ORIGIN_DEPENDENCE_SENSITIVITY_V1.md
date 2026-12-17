# PPM — audit de dépendance entre origines et sensibilité des blocs

**Statut :** diagnostic méthodologique et outil logiciel exploratoire. Aucun résultat empirique ni choix automatique de modèle de dépendance n'est revendiqué.

## 1. Deux dimensions distinctes

La dépendance entre erreurs de prévision doit être examinée à deux niveaux :

1. **Ordre des origines** : des prévisions émises à des dates voisines peuvent partager des chocs, des observations et des fenêtres cibles.
2. **Temps écoulé** : deux origines consécutives dans une liste peuvent être séparées de quelques jours, de plusieurs mois ou de plusieurs années.

Un bloc de quatre origines n'a donc pas une durée constante lorsque le calendrier des prévisions est irrégulier. Le diagnostic logiciel restitue les écarts réels en jours, leur minimum, maximum, moyenne, médiane et coefficient de variation. Il n'impose volontairement aucun seuil universel de régularité.

## 2. Sensibilité à la longueur des blocs

Le module de sensibilité recalcule les intervalles appariés pour chaque longueur explicitement déclarée. Par défaut, la grille exploratoire comprend 2, la racine carrée du nombre d'origines, un quart et la moitié du nombre d'origines, après déduplication.

Pour chaque longueur, le module restitue l'intervalle percentile à 95 %, la médiane bootstrap de la différence candidat moins référence, le nombre de réplications et la longueur du bloc. Une différence négative favorise le candidat.

La stabilité ou l'instabilité des intervalles doit être rapportée, pas masquée en ne retenant que la longueur la plus favorable. Le seuil logiciel de dix origines est un garde-fou opérationnel, pas une garantie de validité statistique.

## 3. Hypothèses et limites

Le bootstrap circulaire par blocs mobiles rééchantillonne des blocs dans l'ordre des origines et conserve l'appariement candidat-référence. Il suppose néanmoins que la dépendance peut être représentée de façon suffisamment locale. Il peut être inadapté en présence de ruptures structurelles, de dépendance longue, d'origines très irrégulières ou de très petits échantillons.

Les longueurs de blocs comptent des origines, non des jours. Si les intervalles calendaires sont très inégaux, les résultats doivent être considérés comme une sensibilité en rang d'origine et non comme un ajustement fiable à une durée de dépendance. Des méthodes fondées sur le temps écoulé, des modèles explicites de dépendance ou une inférence par randomisation peuvent être nécessaires selon le plan d'étude.

## 4. Règle de compte rendu

Pour chaque comparaison multi-horizon : publier la distribution des écarts calendaires entre origines ; déclarer toutes les longueurs de blocs examinées ; rapporter la variation des bornes et de la médiane bootstrap ; documenter ruptures, chevauchement des fenêtres cibles et disponibilité des données à l'origine ; si les hypothèses ne sont pas défendables, déclarer l'intervalle non interprétable plutôt que de le présenter comme une preuve.

Ces diagnostics ne démontrent ni causalité, ni validité externe, ni gain prédictif sur données réelles. Aucun microfichier n'est ajouté au dépôt.
