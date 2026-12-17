# Audit de correspondance entre doctrine scientifique et implémentation WP IV

**Version :** 1.0 — 17 décembre 2026  
**Statut :** audit statique du code et des contrats consultés ; aucune exécution nouvelle ni validation empirique revendiquée.

## 1. Pourquoi cet audit est nécessaire

La documentation scientifique générale introduit une nomenclature commune pour Psychobusiness : M0–M2 (niveaux de connaissance), P0–P2 (blocs comparatifs de prédicteurs), D0–D3 (blocs PPM) et E0–E5 (niveaux de preuve).

Le dépôt logiciel actuellement inspecté reste cependant principalement un pipeline WP IV construit autour des données CES de la BCE. Son contrat historique config/research_spec.yml utilise les modèles M0–M3 pour une question spécifique aux distributions de probabilités subjectives CES. Ces M0–M3 ne sont pas les niveaux scientifiques M0–M2 de la doctrine générale. La ressemblance des lettres est accidentelle et ne doit pas conduire à une conversion automatique.

Cet audit crée donc un pont explicite entre la doctrine du programme et le périmètre réellement implémenté.

## 2. Périmètre logiciel effectivement observé

Le README de la branche de base décrit un pipeline WP IV consacré aux données CES, notamment :
- l'inventaire des fichiers background, mensuels et trimestriels ;
- les identifiants d'enquête et les poids CES ;
- les modules probabilistes C1150 et C1152 ;
- l'audit de la disponibilité des instruments et l'harmonisation ;
- les caractéristiques de distribution et les comparaisons de modèles ;
- les contraintes de confidentialité et de diffusion des données CES.

Le fichier config/research_spec.yml définit les modèles historiques suivants :

| Identifiant historique | Définition du contrat CES | Interprétation |
|---|---|---|
| M0 | baseline outcome only | Référence sans covariables économiques ou psychologiques |
| M1 | conventional economic covariates | Référence économique |
| M2 | mean psychological measure | Ajout de la moyenne psychologique |
| M3 | mean plus distributional characteristics | Ajout des caractéristiques distributionnelles |

Ces quatre modèles sont une séquence expérimentale propre à WP IV. Ils ne doivent pas être renommés M0–M3 dans la doctrine générale.

Le module wpiv/scientific.py contient déjà des fonctions de taille effective, validation de vecteurs de probabilités, entropie normalisée, distribution pondérée, écart de Jensen–Shannon, MAE/RMSE et OLS. Ces fonctions opèrent sur des lignes déjà auditées ; elles ne reconstruisent pas le plan de sondage, les codes CES ou l'harmonisation inter-instruments.

## 3. Table de correspondance sans équivalence abusive

| Doctrine Psychobusiness | Question | Correspondance possible dans WP IV | Statut |
|---|---|---|---|
| M0 général | Décrire | Audit des réponses, distributions et indicateurs CES | Partiellement présent ; description complète à formaliser |
| M1 général | Expliquer / identifier | Associations entre caractéristiques CES et résultats, sous hypothèses explicites | Non démontré par la seule présence d'OLS |
| M2 général | Prédire | Évaluation chronologique hors période | À vérifier dans l'exécution effective ; le contrat seul ne prouve pas une validation |
| P0 | Prédicteurs économiques | Modèle économique de référence | À cartographier précisément sur les variables et le code |
| P1 | Prédicteurs comportementaux seuls | Modèle CES comportemental | À spécifier ; pas d'équivalence automatique avec le M2 historique |
| P2 | Prédicteurs économiques + comportementaux | Modèle hybride | À spécifier et comparer hors échantillon |
| D0 | Socle économique | M1 historique peut servir de candidat | Correspondance conceptuelle partielle, pas identité garantie |
| D1 | Socle + moyenne psychologique | M2 historique | Correspondance candidate |
| D2 | Ajout dispersion / forme | Une partie de M3, si les caractéristiques sont réellement codées | Correspondance incomplète |
| D3 | Caractéristiques distributionnelles étendues | Une partie de M3, si entropie/désaccord/autres mesures sont spécifiés | Correspondance incomplète |

**Décision :** conserver M0–M3 comme identifiants historiques du protocole CES ; utiliser P0–P2 et D0–D3 uniquement dans les nouveaux manifestes d'expérience qui définissent leurs variables, formules et comparateurs. Ne jamais inférer une comparaison P0/P1/P2 ou D0–D3 à partir du seul nom des modèles M0–M3.

## 4. Constats techniques issus de l'inspection statique

### 4.1 Contrat d'expérience et code d'exécution ne sont pas encore alignés

Le fichier wpiv/__main__.py expose une option CLI --config, mais la fonction run(config) recharge en dur config/study.yml et config/variables.yml depuis la racine du dépôt. Le chemin transmis par l'argument CLI ne semble donc pas piloter ces lectures. En outre, le lecteur YAML est volontairement minimal et ignore les structures imbriquées ; il ne peut pas être considéré comme un parseur YAML général.

**Action requise :** tester le comportement avec deux fichiers de configuration distincts, puis faire respecter le chemin fourni ou retirer l'illusion d'une option configurable. Utiliser un parseur YAML déclaré comme dépendance, ou un format de configuration strictement limité et validé.

### 4.2 Le statut « ready » n'est pas une preuve de pipeline complet

Le code d'exécution peut émettre ready_for_full_pipeline après certains contrôles de présence et de chaîne de caractères de la table de bins, alors que le message indique lui-même qu'il reste à brancher ingest, harmonize, features, models et report.

**Action requise :** distinguer explicitement inputs_audited, analysis_ready et analysis_completed. Aucun statut « prêt » ne doit être confondu avec une estimation exécutée ou une validation prédictive.

### 4.3 Les calculs scientifiques exigent des contrôles d'entrée renforcés

Les fonctions de calcul travaillent sur des lignes déjà auditées et ne remplacent pas les contrôles d'unité statistique, de poids, de support des catégories, de valeurs manquantes ou de plan d'enquête. La fonction d'entropie suppose un vecteur de probabilités valide ; la distribution pondérée exige une masse de poids positive, mais la politique sur les poids négatifs, nuls ou manquants doit être explicitée et testée.

**Action requise :** centraliser la validation des poids et des vecteurs avant calcul ; vérifier les poids finis et non négatifs, l'effectif effectif, les valeurs manquantes, la cardinalité du support et les sommes des probabilités ; tracer chaque exclusion.

### 4.4 L'évaluation temporelle est un module séparé, non une validation automatique

Le module wpiv/temporal.py vérifie les dates de disponibilité, périodes de référence, splits chronologiques et embargos. Il ne reconstruit pas les millésimes historiques et ne prouve pas qu'une source était réellement disponible à la date déclarée. La documentation du module le précise.

**Action requise :** relier les contrôles temporels aux manifestes d'expérience et à chaque ligne/variable ; conserver les preuves de disponibilité et les versions historiques des sources. Les exercices sans millésimes doivent être étiquetés rétrospectifs sur données révisées, pas « real-time backtests ».

## 5. Plan de travail logiciel priorisé

1. **T0 — contrat d'exécution :** corriger et tester la lecture du chemin --config, valider les clés obligatoires et distinguer les statuts d'audit, de préparation et d'exécution.
2. **T1 — contrats de données :** formaliser les schémas des fichiers CES, clés, poids, unités, vagues, instruments et cardinalités de jointure ; rejeter les colonnes ambiguës.
3. **T2 — fonctions statistiques :** ajouter des tests de propriétés et cas limites pour poids, probabilités, entropie, Jensen–Shannon, effectif effectif et métriques.
4. **T3 — modèles :** relier chaque modèle historique M0–M3 à une liste explicite de variables et à une formule ; établir les comparaisons P0/P1/P2 et D0–D3 seulement lorsqu'elles sont définies.
5. **T4 — validation :** implémenter les origines glissantes, baselines, métriques par horizon/origine, incertitude et contrôle de fuite ; préserver un holdout temporel.
6. **T5 — preuves :** produire manifeste, journal d'exclusions, résultats négatifs, rapport et statut E0–E5 ; distinguer simulation, exploration, validation temporelle et réplication externe.

Chaque étape doit être livrée par petits lots testables. Aucun gain prédictif, résultat confirmatoire ou statut E3+ ne peut être déclaré tant que les données, le protocole, les tests et les artefacts ne le justifient pas.

## 6. Limites de cet audit

Cet audit est fondé sur une lecture statique de README, configuration, module scientifique, point d'entrée CLI, tests scientifiques et module temporel accessibles sur la branche examinée. Il n'a pas exécuté le logiciel, n'a pas inspecté de microdonnées et n'a pas recalculé les résultats historiques. Les constats doivent être confirmés par des tests automatisés dans un environnement reproductible.

## 7. Critères de clôture

- Le chemin --config est effectivement respecté et couvert par un test positif et un test négatif.
- Les statuts de pipeline ne prétendent pas à une exécution non réalisée.
- Les fonctions statistiques rejettent les entrées non finies ou invalides selon une politique documentée.
- Les contrats M0–M3 CES, P0–P2 et D0–D3 sont séparés et leurs formules sont vérifiables.
- Les modèles prédictifs sont évalués chronologiquement contre des baselines simples.
- Les sorties sont traçables et le niveau de preuve est justifié par des artefacts.


## 8. État après le premier lot de corrections

Les constats T0 et une partie de T2 ont reçu un correctif sur la branche de cette PR :

- le chemin explicite `--config` est désormais utilisé pour charger la configuration de l'étude ;
- les chemins des données brutes, sorties, variables et bins sont configurables depuis les clés scalaires documentées ;
- le lecteur YAML limité ignore les clés imbriquées au lieu de les interpréter comme des clés de premier niveau ; il reste volontairement un lecteur de scalaires plats, pas un parseur YAML général ;
- les états du manifeste sont `blocked`, `inputs_audited` et `analysis_ready` ; aucune commande ne prétend avoir terminé les modèles ou la validation prédictive ;
- les fonctions statistiques rejettent les poids négatifs/non finis, les vecteurs de probabilités invalides, les tolérances non valides et les métriques non appariées/non finies ;
- les tests couvrent ces cas limites et le chargement d'une configuration personnalisée.

Le workflow GitHub Actions exécuté sur le commit courant a exécuté **19 tests avec succès** (`python -m unittest discover -s tests -v`, Python 3.11). Les tests couvrent notamment la séparation des lignes du fichier `run_status.txt`, les chemins de configuration personnalisés et les tolérances invalides. Le run `push` du commit courant est réussi ; le run `pull_request` correspondant a également été déclenché.

Ces corrections ne réalisent pas encore l'ingestion/harmonisation CES, la modélisation P0/P1/P2 ou D0–D3, ni la validation prédictive. Elles rendent plus fiable le contrat d'exécution et les garde-fous numériques.
