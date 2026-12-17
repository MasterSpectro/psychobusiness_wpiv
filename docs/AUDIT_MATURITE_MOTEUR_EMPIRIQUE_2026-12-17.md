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

Un workflow GitHub Actions `.github/workflows/wpiv-tests.yml` a été ajouté pour exécuter :

```bash
python -m unittest discover -s tests -v
```

L'ajout du workflow ne prouve pas que les tests ont passé. Le statut doit être confirmé à partir d'une exécution GitHub Actions observable. Aucune exécution réussie n'est revendiquée dans ce document.

## 5. Conditions avant première estimation empirique

Les étapes suivantes sont bloquantes :
1. Vérifier l'exécution CI et corriger les échecs.
2. Implémenter l'ingestion structurée des fichiers CES, avec contrôle des versions, des identifiants, des poids, des valeurs spéciales et des vagues.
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

Le module `wpiv/ingest.py` ajoute une ingestion CSV stricte :
- mapping approuvé et déclaré explicitement ; C1152 seulement ;
- vérification de l'existence des colonnes et de l'empreinte SHA-256 ;
- vérification du pays, de l'identifiant, de la vague et des doublons répondant-vague ;
- exclusion documentée des codes spéciaux, des valeurs non numériques/non finies, des probabilités hors plage, des sommes incohérentes et des poids non positifs ;
- conservation de la ligne source, des exclusions et de la provenance ;
- aucune conversion d'un code spécial en zéro.

Les configurations `config/ces_ingestion.json` (machine) et `config/ces_ingestion.yml` (lecture humaine) documentent le mapping mensuel France, vague 31 et suivantes. L'existence du mapping technique ne valide pas à elle seule le construit psychométrique ni les dates historiques de publication des variables. Le classeur de dictionnaire et l'inventaire officiel des vagues doivent encore être confrontés avant l'assemblage définitif du panel.

Les tests `tests/test_ingest.py` couvrent notamment les mappings non approuvés, le périmètre C1152, les colonnes absentes, les codes spéciaux, les doublons et les sommes invalides. Une exécution GitHub Actions associée au lot est observable en échec ; ses journaux ne sont pas accessibles par l'interface GitHub connectée. **Aucun succès CI n'est revendiqué.** La cause de cet échec reste donc à diagnostiquer.

**Statut scientifique inchangé :** les fichiers sources sont présents dans le dépôt, mais l'ingestion intégrale des microdonnées, l'assemblage des observations France, les caractéristiques de vague, les modèles M0-M3 et l'évaluation hors échantillon n'ont pas encore été exécutés. Aucun résultat empirique n'est revendiqué.
