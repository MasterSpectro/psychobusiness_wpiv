# PPM V2 — protocole de plis temporels imbriqués

**Statut :** spécification et générateur logiciel ; aucune performance prédictive n'est revendiquée.

## Pourquoi un second générateur ?

Le K-fold aléatoire répété et le K-fold imbriqué de `nested_cv.py` sont réservés aux lignes échangeables/i.i.d. Ils ne conviennent pas aux séries temporelles ni aux panels de vagues ordonnées. Mélanger aléatoirement des périodes peut exposer l'entraînement à des observations futures et produire une estimation optimiste.

Le module `temporal_nested_cv.py` ajoute des fenêtres à origine glissante/expansive :

- les lignes d'entraînement précèdent toujours le bloc de validation ;
- les plis internes sont construits exclusivement dans le préfixe d'entraînement externe ;
- le bloc de test externe n'est jamais utilisé pour choisir les hyperparamètres ;
- les indices retournés restent dans l'espace original des lignes ;
- la taille maximale d'entraînement peut être plafonnée pour simuler une fenêtre roulante ;
- le pas inférieur à la taille de validation permet des blocs qui se chevauchent, mais ce chevauchement doit être déclaré et pris en compte dans l'inférence.

## Contrat d'utilisation

Le demandeur doit fournir des lignes déjà triées par date et vérifier l'unicité des dates, la fréquence réelle, les dates de disponibilité des variables, les millésimes de données, les groupes/PSU et la définition exacte de l'horizon cible. Le générateur ne vérifie pas ces éléments et ne reconstruit pas les vintages historiques.

Les hyperparamètres sont sélectionnés à l'intérieur de chaque préfixe externe. Les estimateurs doivent partager exactement les mêmes plis internes et externes ; prétraitements, imputations, standardisations et sélection de variables doivent être ajustés dans chaque sous-échantillon d'entraînement.

## Tests et limites

Les tests couvrent l'ordre temporel, la séparation train/validation, l'exclusion du test externe des plis internes, les tailles de fenêtre, les validations chevauchantes explicitement paramétrées et les configurations invalides.

Ce composant ne réalise ni tuning, ni fit, ni prévision, ni inférence statistique. Il ne remplace pas une validation adaptée aux panels dépendants, aux groupes, aux ruptures ou aux horizons multi-périodes. Les données synthétiques restent des tests de fonctionnement, pas une preuve empirique de Psychobusiness.


## Extension — contrôle de l'information disponible à l'origine

Le générateur de plis temporels ordonne les lignes et protège les préfixes d'entraînement, mais il ne prouve pas que chaque prédicteur aurait été disponible à l'origine historique. Cette vérification est désormais séparée dans research_architecture/predictive_mathematics/temporal_admissibility.py.

Avant d'appeler le générateur de plis, le pipeline doit auditer chaque cas de prévision avec :
- date d'origine et horizon calendaire ;
- date de fin de la période de référence de chaque prédicteur ;
- date de disponibilité publique de la version utilisée ;
- date du millésime, lorsqu'elle existe ;
- qualité de datation documentée ;
- période cible strictement postérieure à l'origine.

Le contrôle échoue en présence de dates inconnues/inférées, d'une publication postérieure à l'origine, d'un millésime futur, d'une période de référence future ou d'une cible chevauchant l'origine. Il s'agit d'un garde-fou de métadonnées, pas d'une authentification des sources ni d'une reconstruction des archives historiques.

La matrice de faisabilité propre au Togo est documentée dans docs/PPM_TOGO_MULTI_HORIZON_ADMISSIBILITY_V1.md. Elle rappelle que les coupes transversales et vagues irrégulières ne peuvent pas être transformées en séries annuelles par interpolation.
