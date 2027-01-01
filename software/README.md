# Psychobusiness Research Studio

**Prototype 0.1 — application HTML autonome, interface française, exécution locale.**

## Objectif

Fournir un premier instrument logiciel reproductible pour explorer les relations entre variables psychologiques, sociales et économiques dans des fichiers d'enquête. L'application n'est pas un moteur de prévision validé et ne prétend pas établir de causalité.

## Démarrage

Ouvrir `psychobusiness_research_studio.html` dans un navigateur moderne. Aucune installation, connexion internet, bibliothèque externe ou serveur n'est nécessaire.

1. Importer un fichier CSV UTF-8 ou charger le jeu synthétique intégré.
2. Sélectionner la variable quantitative, le groupe éventuel, le poids éventuel et la variable catégorielle.
3. Lancer les calculs.
4. Examiner les diagnostics et exporter le rapport JSON ou le tableau CSV.
5. Exécuter les tests intégrés pour vérifier les propriétés numériques de base.

## Fonctions de la version 0.1

- Import CSV avec séparateur virgule, point-virgule ou tabulation.
- Aperçu des données et sélection des variables.
- Statistiques descriptives pondérées : moyenne, variance, écart-type, coefficient de variation, asymétrie, quantiles, minimum et maximum.
- Effectif effectif calculé par (somme des poids)^2 / somme des poids au carré.
- Entropie de Shannon et entropie normalisée d'une variable catégorielle.
- Comparaisons descriptives par groupes.
- Histogramme pondéré.
- Diagnostics de valeurs manquantes et de poids non valides.
- Export de résultats agrégés en JSON et CSV.
- Tests intégrés de propriétés numériques générales et de contrôles synthétiques CES.

## Module CES-01 à CES-08 (prototype expérimental)

Le module CES dédié calcule, à partir d'un fichier importé localement, la moyenne et médiane pondérées de C6120, les quantiles 10/90 et leur écart, le solde qualitatif et la part inchangée de C6110, les diagnostics de valeurs invalides/manquantes, l'effectif efficace et des résumés descriptifs par groupe. Les colonnes et les trois modalités qualitatives doivent être confirmées par l'utilisateur dans le dictionnaire officiel de la vague. Le calcul est bloqué si les colonnes ou modalités requises ne sont pas sélectionnées.

Le module n'identifie pas automatiquement le poids correct, les filtres d'éligibilité, les strates, PSU ou poids de réplication. Le dénominateur des diagnostics est le nombre de lignes importées ; il peut différer de la population éligible. Le calcul des indicateurs qualitatifs exclut les modalités inconnues et les signale. Il n'effectue aucune inférence conforme au plan de sondage et ne valide ni la comparabilité inter-vagues ni la qualité empirique du construit. Les jeux synthétiques intégrés servent uniquement aux tests logiciels.

## Limites scientifiques explicites

- Les poids sont utilisés comme poids positifs d'analyse. La version 0.1 ne prend pas en charge les strates, unités primaires de sondage, poids de réplication, correction de non-réponse ni estimation de variance conforme à un plan complexe.
- Les quantiles pondérés utilisent la fonction de répartition empirique pondérée (inverse de la CDF).
- La variance est la variance descriptive pondérée avec dénominateur égal à la somme des poids, pas un estimateur sans biais de variance d'échantillonnage.
- L'entropie est calculée sur les modalités observées. Elle ne mesure pas à elle seule une polarisation, une incertitude subjective ou un construit psychologique latent.
- Les comparaisons entre groupes sont descriptives et non causales.
- Aucun modèle prédictif, aucune classification psychologique et aucun indice global Psychobusiness ne sont proposés dans cette version.
- Les données restent en mémoire dans l'onglet ; aucun transfert réseau ni stockage persistant n'est effectué. Fermer ou effacer la page supprime les données importées.

## Sécurité et confidentialité

Ne pas importer de données personnelles directement identifiantes. Le traitement local limite les transferts mais ne remplace pas les obligations légales, éthiques et contractuelles du dépositaire des données. Les exports ne contiennent que les résultats agrégés et les métadonnées de l'analyse.

## Évolutions conditionnelles

Les fonctions suivantes ne seront ajoutées qu'après formalisation scientifique et tests : mesures de polarisation, propagation de l'incertitude du plan d'enquête, analyses longitudinales, comparaisons M0–M3, validation temporelle et prévision. Chaque nouvelle fonction devra préciser son estimand, ses hypothèses, ses limites et un test indépendant.

## Statut

Prototype logiciel de recherche. L'audit de syntaxe JavaScript et les tests internes sont des contrôles techniques ; ils ne constituent pas une validation scientifique ou une validation indépendante multi-navigateurs.


Le module CES-01–CES-08 fournit également des diagnostics bruts et pondérés de valeurs manquantes / non reconnues (dénominateur limité aux lignes importées et aux poids positifs disponibles), ainsi que des contrastes descriptifs par paires pour CES-08. Ces sorties ne constituent ni des dénominateurs d'éligibilité certifiés ni une inférence de plan.
