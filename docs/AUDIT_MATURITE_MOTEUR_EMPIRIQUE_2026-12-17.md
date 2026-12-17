# WP IV — audit de maturité du moteur empirique

**Date :** 17 décembre 2026  
**Périmètre :** branche `data/togo-official-source-registry-2026-12-17`  
**Objet :** distinguer les contrôles réellement exécutés des étapes encore à développer.

## 1. État vérifié du code

Les fonctions actuellement présentes dans `wpiv/scientific.py` couvrent notamment :
- taille effective de l'échantillon ;
- validation et filtrage des vecteurs probabilistes ;
- distribution probabiliste pondérée ;
- entropie individuelle et écart de Jensen-Shannon ;
- régression OLS élémentaire et prédiction ;
- métriques MAE et RMSE.

Le module `wpiv/temporal.py` contrôle la disponibilité des variables à une origine de prévision, les périodes de référence et l'ordre chronologique d'une séparation train/test.

La commande `python -m wpiv --config config/study.yml run` inventorie les fichiers, calcule leurs empreintes SHA-256 et audite certains champs CSV. **Elle n'exécute pas encore les étapes d'estimation des caractéristiques, d'assemblage du panel, de construction des modèles M0-M3, de comparaison prédictive, de bootstrap ou de génération d'un rapport de résultats.**

## 2. Correction de statut

Le moteur CLI ne doit plus annoncer « prêt pour le pipeline complet » à la seule lecture d'un indicateur de configuration. Un audit de source ou un codage natif confirmé ne constitue pas une estimation empirique.

Le statut est donc maintenu à `blocked` tant que les modèles et validations prévus ne sont pas exécutés. Le manifeste précise :
- l'étape effectivement réalisée : inventaire et audit CSV ;
- `model_estimation_performed: false` ;
- le motif de blocage ;
- le périmètre d'instrument lorsque celui-ci peut être identifié.

Le code de sortie non nul signale que l'étude n'a pas atteint un état d'analyse empirique complète. Ce comportement est intentionnel.

## 3. Renforcement numérique

Les fonctions scientifiques ont été renforcées pour :
- rejeter les poids négatifs ou non finis ;
- rejeter les probabilités non finies et les vecteurs incohérents ;
- exiger des vecteurs actualisés et prédits de même longueur non nulle pour MAE/RMSE ;
- éviter que des NaN/Inf contaminent silencieusement les calculs ;
- vérifier les cas dégénérés et les matrices OLS singulières ;
- documenter que l'OLS fourni est une base pédagogique/élémentaire et non un estimateur tenant compte du plan de sondage.

Les tests unitaires couvrent désormais les cas limites numériques, les agrégations pondérées, l'entropie, le désaccord distributionnel, les métriques et l'OLS.

## 4. Intégration continue

Un workflow GitHub Actions `.github/workflows/wpiv-tests.yml` exécute :

```bash
python -m unittest discover -s tests -v
```

L'ajout du workflow ne prouve pas que les tests ont passé. Le statut doit être confirmé à partir d'une exécution GitHub Actions observable. Aucune exécution réussie n'est revendiquée dans ce document.

## 5. Conditions avant première estimation empirique

Les étapes suivantes sont bloquantes :
1. Vérifier l'exécution CI et corriger les échecs.
2. Implémenter et vérifier l'ingestion structurée des fichiers CES, avec contrôle des versions, des identifiants, des poids, des valeurs et des vagues.
3. Construire un panel ou des agrégats temporels dont l'unité et la fréquence sont cohérentes ; documenter explicitement les limites d'un panel non équilibré.
4. Définir l'issue économique (Y_{t+h}), son horizon, sa fréquence et sa source, sans la choisir en fonction des résultats observés.
5. Calculer les caractéristiques individuelles et agrégées uniquement après validation du questionnaire et des règles de recodage.
6. Estimer M0-M3 sur des échantillons comparables, avec séparation chronologique et contrôle de disponibilité « as-of ».
7. Ajouter une inférence adaptée au plan d'enquête et à la dépendance longitudinale ; ne pas utiliser l'OLS élémentaire comme preuve d'inférence robuste.
8. Générer des rapports traçables avec résultats nuls, incertitude, exclusions et limites.

## 6. Règle de publication

Aucun chiffre de simulation, test unitaire, audit de fichiers ou exemple synthétique ne doit être présenté comme un résultat empirique sur la population. Le premier résultat empirique ne sera communiqué qu'après exécution sur les microdonnées autorisées, validation des variables et reproduction de l'analyse à partir d'un manifeste complet.

## 7. Ingestion CES — lot du 17 décembre 2026

Le dépôt contient des fichiers mensuels CES 2022 à 2026, un fichier trimestriel 2026, un fichier de données de contexte et des classeurs de métadonnées. Le fichier mensuel 2026 a été inspecté au niveau de son en-tête : les champs observés comprennent `a0010`, `a0020`, `a0030`, `wgt` et les dix colonnes `c1152_1` à `c1152_10`. L'ordre physique des colonnes n'est pas l'ordre numérique des classes ; le mapping explicite les ordonne de 1 à 10.

Le module `wpiv/ingest.py` fournit une ingestion CSV stricte :
- mapping approuvé et déclaré explicitement ; C1152 seulement ;
- vérification de l'existence des colonnes et de l'empreinte SHA-256 ;
- vérification du pays, de l'identifiant, de la vague et des doublons répondant-vague ;
- rejet des valeurs non numériques/non finies, des probabilités hors plage, des sommes incohérentes et des poids non positifs ;
- conservation de la ligne source, des exclusions et de la provenance ;
- aucun code générique de valeur spéciale n'est présumé pour C1152 ; les cellules vides sont des valeurs manquantes, et les nombres hors de [0,100] sont rejetés.

Le guide officiel ECB CES Microdata Guide 2026, **version 9 du 23 octobre 2026**, définit C1152 comme un module probabiliste mensuel à dix classes, avec valeurs valides de 0 à 100, totalisant 100 points, introduit en vague 31 (juillet 2022) en remplacement de C1150. Le mapping machine et humain retient donc la version 9, la vague minimale 31 et une liste de codes spéciaux déclarés vide. Il ne fusionne pas C1150 et C1152.

Les tests `tests/test_ingest.py` vérifient notamment qu'une valeur C1152 de -1 est rejetée comme hors plage, qu'une cellule vide n'est pas convertie en zéro, que les mappings non approuvés échouent, et que les doublons et sommes invalides sont exclus.

L'existence du mapping technique ne valide pas à elle seule le construit psychométrique ni les dates historiques de publication des variables. Le classeur de dictionnaire et l'inventaire officiel des vagues doivent encore être confrontés avant l'assemblage définitif du panel. Les journaux de la dernière exécution CI n'ont pas été accessibles lors du dernier audit ; **aucun succès CI n'est revendiqué** tant qu'une exécution verte n'est pas observable.

**Statut scientifique inchangé :** l'ingestion intégrale des microdonnées, l'assemblage des observations France, les caractéristiques de vague, les modèles M0-M3 et l'évaluation hors échantillon n'ont pas encore été exécutés. Aucun résultat empirique n'est revendiqué.

## 8. Ordonnancement des vagues et périmètre des fichiers — lot complémentaire

Une revue du code a révélé que `wpiv/features.py` triait les identifiants de vague comme des chaînes. Ce tri lexicographique ne garantit pas l'ordre numérique (par exemple, la vague 100 pourrait précéder la vague 31). Le module trie désormais les vagues comme des entiers, conserve les identifiants mal formés dans un compteur d'exclusion et expose les identifiants de vague numériques dans les enregistrements de sortie. Un test spécifique couvre les vagues 4, 31 et 100 ainsi qu'une valeur mal formée.

Le CLI distingue désormais les fichiers mensuels, trimestriels, de contexte et de données de fond à partir de leur nom de fichier. Seuls les fichiers mensuels alimentent le contrôle de périmètre C1152 à partir de la vague 31. Les fichiers trimestriels et de contexte restent inventoriés et hachés, mais ne sont pas mélangés au pool mensuel C1152. L'audit mensuel distingue les vecteurs absents, partiels, non numériques, hors plage et dont la somme n'est pas égale à 100.

La configuration générale `config/variables.yml` ne porte plus de liste globale de codes spéciaux génériques. Les règles de valeurs manquantes doivent être définies au niveau de chaque variable et de son dictionnaire. Cela évite d'appliquer par inadvertance des codes génériques à C1152.

## 9. État CI observé après les corrections

Les exécutions Actions récentes ont le statut `failure`, mais la réponse GitHub des jobs présente une liste `steps` vide, aucun runner assigné (`runner_id: 0)) et aucun journal téléchargeable. Il n'est donc pas possible de conclure que les tests Python eux-mêmes ont échoué : l'exécution semble s'être interrompue avant l'exécution des étapes, mais la cause exacte n'est pas documentée. Les tests ne sont pas déclarés passants. Une exécution avec étapes et journaux consultables est nécessaire avant de lever ce blocage.

## 10. Limite actuelle de l'audit des microdonnées

Les changements ci-dessus améliorent les contrôles programmés, mais le CLI n'a pas encore été exécuté avec succès sur les fichiers complets dans un environnement de calcul. Les compteurs produits par `audit_csv` sont des sorties attendues de l'exécution, pas des résultats déjà observés. Aucun effectif France, taux d'exclusion, ESS ou profil distributionnel ne doit être communiqué avant obtention et archivage du manifeste réel.
