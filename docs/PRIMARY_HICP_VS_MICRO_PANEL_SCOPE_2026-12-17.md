# WP IV — séparation du test macroéconomique HICP et du panel microéconomique

**Date :** 17 décembre 2026  
**Objet :** empêcher toute confusion entre les différentes issues et les modèles nommés M0–M3.

## 1. Test primaire retenu

Le test primaire actuel porte sur l'information prédictive agrégée contenue dans les distributions C1152 d'anticipations d'inflation en France, au-delà des variables économiques de référence et de la moyenne des anticipations, pour une issue HICP France à douze mois du mois de vague CES.

La comparaison confirmatoire est M3 contre M2, sur les mêmes origines et la même fenêtre de test. L'unité d'observation est la vague/mois. Les caractéristiques calculées à partir des répondants sont des variables explicatives agrégées ; elles ne créent pas des observations macroéconomiques indépendantes supplémentaires.

## 2. Script micro-panel existant

`scripts/run_wpiv.py` est un script d'analyse de panel individuel distinct. Il utilise notamment une issue individuelle C6120 à la vague suivante, des effets fixes répondant et vague, et des statistiques de groupe par quintile de revenu. Il peut contribuer à une analyse secondaire des comportements et anticipations individuelles.

Ce script n'est **pas** l'implémentation du test primaire HICP :
- il ne modélise pas l'issue HICP française à douze mois ;
- son issue est une anticipation individuelle de dépenses C6120 à la vague suivante ;
- ses erreurs sont regroupées par répondant, ce qui ne correspond pas à l'inférence de l'issue HICP agrégée ;
- il construit un score d'entropie à six classes en harmonisant C1150 et C1152, alors que l'analyse primaire de la présente étude est limitée à C1152, vague 31 et suivantes ;
- ses modèles M0–M3 ont une composition différente de celle du test primaire HICP.

Aucun résultat produit par ce script ne doit être présenté comme une validation de l'hypothèse primaire HICP. Si ce script est exploité, ses résultats doivent être rapportés sous une étiquette explicite « analyse secondaire micro-panel », avec sa propre préinscription, ses diagnostics et ses limites.

## 3. Spécification des modèles primaires

Les modèles du test primaire doivent être construits séparément et définis avant estimation :
- M0 : modèle de référence parcimonieux (niveau/persistance et saisonnalité documentée) ;
- M1 : M0 augmenté de contrôles économiques conventionnels disponibles à la date d'origine ;
- M2 : M1 augmenté de la moyenne pondérée des anticipations d'inflation ;
- M3 : M2 augmenté des caractéristiques distributionnelles C1152 présélectionnées.

La seule comparaison confirmatoire de l'apport distributionnel est M3 contre M2. Les variables candidates, transformations, pondérations, fenêtres d'estimation, origines test et métriques doivent être fixées avant de consulter les résultats de test.

## 4. Statut

La séparation des périmètres est documentée. Le script primaire d'assemblage vague-HICP et d'estimation agrégée M0–M3 n'est pas encore implémenté. Aucune estimation ni validation empirique primaire n'a été effectuée.
