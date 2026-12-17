# WP III — plan d'audit de reproductibilité et de réplication confirmatoire

**Version :** 1.0 — 17 décembre 2026  
**Statut :** protocole de travail à exécuter ; aucun résultat WP III n'est recalculé par ce document.

## 1. Objectif

Auditer puis, si les données et le code historiques sont récupérables, reproduire les analyses antérieures portant sur six soldes d'enquête Camme/INSEE et leurs relations avec des indicateurs économiques. L'objectif n'est pas de défendre les résultats existants, mais de déterminer quelles conclusions résistent à une reconstruction indépendante et à des tests plus stricts.

Les résultats historiques consignés dans le registre de preuves (MAE combinée 0,201 ; Clark–West p=0,017 sur l'échantillon complet et p=0,0006 hors 2020–2021 ; placebo p=0,008 ; Diebold–Mariano p=0,34 face à la persistance) sont des valeurs rapportées à auditer. Elles ne doivent pas être reprises comme résultats confirmés tant que les séries, dates, transformations, code et sorties ne sont pas reliés.

## 2. Inventaire obligatoire avant tout recalcul

Pour chacun des six soldes :
- nom exact, question d'enquête, unité, modalités et sens de codage ;
- pays / population / champ couvert ;
- dates de collecte, période de référence, date de publication et date de disponibilité ;
- fréquence et dates manquantes ;
- source originale, URL ou fichier, version / millésime, date d'extraction et empreinte ;
- traitement des révisions, désaisonnalisation, agrégation et éventuelle interpolation ;
- transformations, normalisation et règles de traitement des valeurs manquantes ;
- cible macroéconomique associée et horizon prévu.

Pour chaque variable macroéconomique, conserver les millésimes historiques lorsque disponibles. Une série révisée aujourd'hui ne peut pas être utilisée comme si sa valeur finale avait été connue à l'origine de la prévision.

Si les données originales ou les versions historiques ne sont pas disponibles, classer l'expérience comme non reproductible à ce stade. Ne pas reconstruire les valeurs manquantes par supposition.

## 3. Reconstitution de l'expérience historique

Créer un manifeste d'expérience indiquant :
- commit du code et environnement logiciel ;
- fichiers source et SHA-256 ;
- période d'entraînement et période d'évaluation ;
- définition exacte des origines de prévision et de l'horizon ;
- transformations et variables admissibles à chaque origine ;
- modèles, paramètres, réglages et règles de combinaison ;
- observations exclues et motif ;
- graines aléatoires, si applicable ;
- métriques et tests statistiques ;
- sorties intermédiaires et rapport final.

Reproduire d'abord le protocole historique à l'identique, en le qualifiant de reproduction exploratoire si le protocole initial était postérieur à l'observation des résultats. Ne pas modifier les spécifications pendant cette phase pour améliorer les chiffres.

## 4. Baselines et modèles comparateurs

Chaque cible doit être comparée à plusieurs références :
1. dernière observation disponible (persistance / naïf) ;
2. moyenne historique ou moyenne mobile lorsque pertinente ;
3. naïf saisonnier si la fréquence et la saisonnalité le justifient ;
4. AR ou ARIMA, avec diagnostic de stationnarité et de résidus ;
5. ETS ou modèle structurel si la longueur et la fréquence de série le permettent ;
6. modèle macroéconomique de référence ;
7. modèle avec variable(s) de confiance / comportementales ;
8. combinaison préspécifiée, si elle est justifiée.

Ne pas choisir une baseline après avoir observé celle qui rend le modèle proposé plus favorable. Le même calendrier d'évaluation doit être utilisé pour toutes les méthodes.

## 5. Validation temporelle

Privilégier une évaluation à origine glissante. À chaque origine t :
- reconstruire les prédicteurs avec les informations réellement publiées et accessibles à t ;
- ajuster les transformations et paramètres sur le passé uniquement ;
- générer les prévisions à l'horizon défini ;
- comparer à la réalisation observée selon une règle de millésime explicite ;
- enregistrer les erreurs et les métadonnées de l'origine.

Ne pas utiliser de séparation aléatoire train/test pour une série temporelle lorsque cela mélange passé et futur. Prévoir un embargo si les fenêtres d'information ou de cible se chevauchent. Les résultats sur 2020–2021 doivent être traités comme une analyse de sensibilité à une période exceptionnelle, pas supprimés uniquement parce que leur exclusion améliore un test.

## 6. Interprétation des tests statistiques

### Clark–West
Le test Clark–West peut être pertinent pour comparer des prévisions issues de modèles emboîtés dans certaines conditions. Documenter précisément le modèle restreint et le modèle non restreint, l'horizon, l'estimation de la variance et la correction utilisée. Une p-value faible ne compense ni une fuite temporelle ni un protocole post-sélection.

### Diebold–Mariano
Le test DM compare la différence de pertes prédictives entre deux méthodes sous les hypothèses retenues. Un p=0,34 ne permet pas de rejeter l'égalité des performances au seuil usuel ; ce résultat ne prouve pas que les méthodes sont identiques, et ne démontre pas que le modèle proposé surpasse la persistance. Rapporter aussi la différence moyenne de perte et son intervalle d'incertitude.

### Placebos
Un placebo statistiquement significatif (valeur rapportée p=0,008) doit déclencher un audit approfondi : fuite, alignement temporel, sélection postérieure, multiplicité des tests, structure commune ou spécification erronée. Il ne doit pas être présenté comme un résultat confirmatoire favorable. Définir les placebos avant l'analyse et expliquer précisément quelle hypothèse nulle ils testent.

### MAE
La MAE combinée rapportée à 0,201 n'est interprétable qu'avec l'unité, l'échelle, la transformation, la cible, l'horizon, le nombre d'origines et les performances des baselines. Comparer les MAE uniquement sur une cible, une échelle et un échantillon communs.

## 7. Protocole confirmatoire à préspécifier

Avant d'accéder aux résultats de la période test, fixer :
- cible primaire et cibles secondaires ;
- horizon principal ;
- modèle comportemental candidat et baseline principale ;
- période ou origines de test ;
- métrique primaire et seuil de gain minimal utile ;
- tests statistiques et correction de multiplicité ;
- placebos, sous-groupes et exclusions ;
- règles de données manquantes et de révision ;
- analyses de sensibilité ;
- critères d'arrêt et de conclusion négative.

Séparer clairement les analyses confirmatoires des explorations additionnelles. Une fois le jeu test consulté, les nouvelles hypothèses doivent être étiquetées exploratoires ou testées sur une période indépendante.

## 8. Résultats attendus et décisions

Le rapport doit aboutir à l'un des statuts suivants :
- **Reproduit** : même protocole, données et sorties retrouvés dans les tolérances documentées.
- **Partiellement reproduit** : certains résultats sont retrouvés, d'autres non, avec causes identifiées.
- **Non reproduit** : les résultats ne sont pas retrouvés malgré des données et code suffisamment documentés.
- **Non auditable** : les données, millésimes, code ou métadonnées nécessaires sont manquants.

Ensuite, l'expérience confirmatoire peut conclure à un gain robuste, un gain limité à certaines cibles/horizons, un résultat nul, ou une performance inférieure aux baselines. Toutes ces conclusions sont recevables.

## 9. Critères de clôture

L'audit WP III n'est clos que lorsque :
1. les six soldes sont identifiés et documentés ;
2. les données et millésimes sont archivés ou l'indisponibilité est consignée ;
3. les dates de disponibilité et l'alignement des prévisions sont vérifiés ;
4. les baselines ont été calculées sur les mêmes origines ;
5. les résultats historiques ont été reproduits ou classés non auditables ;
6. les placebos et tests ont une interprétation documentée ;
7. le protocole confirmatoire est figé avant l'évaluation indépendante ;
8. le rapport final contient résultats négatifs, incertitudes et limites.

Ce plan ne certifie pas les résultats historiques et ne constitue pas une preuve de validité empirique de Psychobusiness.
