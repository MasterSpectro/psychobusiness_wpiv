# Protocole de comparaison équitable — modèles économiques de référence et modèles augmentés Psychobusiness

Date : 17 décembre 2026  
Version : 0.1 — protocole méthodologique, non résultat empirique

## 1. Question centrale

Pour une cible, une population, un horizon et un ensemble d'informations disponibles donnés, l'ajout de mesures psychologiques ou sociales préspécifiées améliore-t-il de façon robuste l'explication ou la prédiction par rapport à un modèle de référence crédible ?

L'affirmation testée n'est pas que « la psychologie explique l'économie » en général. Elle est locale et conditionnelle : **un bloc de variables défini apporte-t-il une information supplémentaire pour une cible précise, dans un contexte et un domaine de validité spécifiés ?**

## 2. Deux familles d'évaluation non interchangeables

### 2.1 Explication transversale

Estimand : différence de contribution explicative conditionnelle entre un benchmark B et un modèle B+P sur un échantillon commun. Pour les résultats ordinaux, rapporter les coefficients/odds ratios avec incertitude, probabilités marginales, log-vraisemblance, AIC/BIC et diagnostics. Les tests de rapport de vraisemblance ne sont recevables que lorsque les modèles sont réellement emboîtés et les conditions usuelles satisfaites.

Cette comparaison ne prouve ni causalité, ni prédiction d'un résultat futur. Un pseudo-R² ne doit pas être présenté comme part de variance expliquée au sens d'une régression linéaire.

### 2.2 Prédiction hors échantillon

Estimand : différence de performance prédictive entre benchmark B et B+P sur des observations non utilisées pour choisir, régler ou ajuster le modèle. Les métriques sont déterminées par le type de cible : log-loss et score de Brier pour probabilités, MAE/RMSE pour cible continue, métriques de discrimination et calibration en complément si pertinentes.

Une vraie prévision prospective exige que les prédicteurs soient disponibles avant la cible et que l'horizon soit explicite. Une validation aléatoire d'une coupe transversale ne transforme pas une association en prévision temporelle.

## 3. Architecture des benchmarks

| Niveau | Contenu | Rôle |
|---|---|---|
| B0 | Modèle nul / fréquence ou prévalence de la cible | Référence minimale |
| B1 | Variables économiques, démographiques et contraintes matérielles documentées | Benchmark substantiel |
| B2 | B1 + bloc psychologique/social défini avant analyse | Test d'apport PBM |
| B3 | B1 + bloc PBM + interactions justifiées à l'avance | Extension exploratoire ou confirmatoire séparée |
| B4 | Modèle externe publié ou méthode de référence reconnue, si comparable | Benchmark externe |

B1 ne doit pas être artificiellement faible. Il inclut les déterminants économiques classiques disponibles et admissibles pour l'estimand. Toute variable indisponible doit être signalée comme limite ; elle ne doit pas être remplacée silencieusement par un proxy.

Le modèle B2 doit être identique à B1 à l'exception du bloc ajouté. Les deux modèles sont comparés sur exactement les mêmes observations, outcome, horizon, poids et règles de validation. Si l'ajout de variables change l'échantillon, produire une comparaison sur l'échantillon commun avant toute comparaison secondaire.

## 4. Application pilote Togo R10

### Cible

Q4A : appréciation subjective actuelle de l'économie nationale. Elle n'est ni le PIB, ni l'inflation mesurée, ni une mesure objective de la conjoncture.

### Comparaisons préspécifiées

| Comparaison | Benchmark | Bloc ajouté | Statut |
|---|---|---|---|
| TG-A | B1 : contrôles socio-économiques et contexte | Q6 : attentes subjectives nationales à 12 mois | Principale |
| TG-B | B1 | LPI officiel reproduit | Principale |
| TG-C | B1 + Q4B | LPI officiel reproduit | Principale |
| TG-D | B1 | Items Q37 de confiance, item par item | Exploratoire |
| TG-E | B1 | Items Q47 de performance perçue, item par item | Exploratoire |

Le modèle ordinal est un point de départ naturel si la cible est ordinale. Vérifier la direction des catégories, l'ordre, les seuils et l'hypothèse de proportional odds. En cas de violation, rapporter des modèles alternatifs adaptés sans choisir uniquement celui qui donne le résultat le plus favorable.

**Plan de sondage :** aucune estimation inférentielle représentative ne doit être publiée avant authentification des poids, strates, PSU et informations de variance. Les analyses non pondérées peuvent être utilisées pour tester le pipeline et la cohérence logicielle, mais elles doivent être étiquetées comme telles et ne pas être généralisées à la population.

### Sensibilité minimale

- codages ordinaux et catégories de non-réponse conformes au codebook ;
- données manquantes et échantillons comparables ;
- spécification des contrôles et colinéarité ;
- pondération et plan complexe après authentification ;
- modèles ordinal logit/probit et diagnostics ;
- influence des observations et catégories rares ;
- analyse séparée des items, sans agrégation opportuniste ;
- sous-groupes uniquement s'ils sont justifiés et dimensionnés.

Aucune conclusion de H01–H04 ne doit être interprétée comme un effet causal ou comme prévision de performance macroéconomique future.

## 5. Règles de validation prédictive

Pour toute étude prospective ultérieure :

1. définir une seule cible primaire observable, son unité, sa fenêtre et sa source ;
2. fixer la date de disponibilité de chaque prédicteur ;
3. réserver un jeu de test temporel ou externe non consulté pendant le développement ;
4. réaliser toute imputation, sélection, normalisation et calibration à l'intérieur des données d'entraînement ;
5. utiliser des plis groupés par individu, ménage, grappe ou zone lorsque les dépendances le requièrent ;
6. comparer à B0, B1 et à une référence opérationnelle crédible ;
7. rapporter métriques principales, intervalles d'incertitude, calibration, stabilité et sous-groupes préspécifiés ;
8. répéter sur un contexte indépendant avant de généraliser.

La taille d'échantillon doit être justifiée par la prévalence/variance de la cible, le nombre de paramètres effectifs, la dépendance, l'attrition et la précision visée. Aucun seuil universel de N n'est substitué à cette justification.

## 6. Décision sur l'apport PBM

Ne pas décider sur une seule p-value. Avant analyse, fixer la plus petite amélioration jugée substantiellement pertinente et la métrique principale, en fonction de l'usage scientifique ou opérationnel. Si aucun seuil pertinent ne peut être justifié, présenter les différences avec leurs intervalles et éviter le verdict binaire « améliore / n'améliore pas ».

| Observation | Conclusion admissible |
|---|---|
| Association significative, apport faible ou instable | Association observée ; valeur ajoutée non établie |
| Apport explicatif robuste, mais coupe transversale | Contribution explicative conditionnelle dans cet échantillon ; pas de causalité |
| Gain prédictif interne sans test indépendant | Signal exploratoire ; risque d'optimisme |
| Gain hors échantillon et calibration satisfaisante | Validité prédictive dans le domaine testé |
| Réplication externe du gain | Robustesse accrue, domaine de validité toujours délimité |
| Échec ou gain nul | Hypothèse non soutenue dans le contexte testé ; résultat à conserver |

## 7. Prévention des biais et transparence

- Établir un journal horodaté des hypothèses, exclusions, transformations et analyses.
- Séparer confirmatoire, exploratoire et post hoc.
- Contrôler la multiplicité pour les familles de tests et signaler les analyses non préspécifiées.
- Ne pas sélectionner les modèles selon leur performance sur le jeu de test.
- Documenter les données absentes, les variables non mesurées et les écarts de comparabilité.
- Publier les scripts, versions, graines, empreintes des données et sorties agrégées autorisées.
- Préserver les résultats défavorables et les échecs de réplication.

## 8. Porte de décision avant exécution empirique

Une analyse ne peut être lancée comme test scientifique que si les éléments suivants sont renseignés : question et estimand ; cible et population ; provenance/licence ; mesure et codage ; benchmark ; bloc ajouté ; échantillon commun ; plan de sondage ; données manquantes ; métrique primaire ; diagnostics ; sensibilité ; critère d'interprétation.

Pour Togo R10, le verrou actuel demeure l'accès aux microdonnées et l'authentification du plan complexe. Le protocole est prêt à guider l'analyse, mais aucun résultat empirique n'est produit par ce document.
