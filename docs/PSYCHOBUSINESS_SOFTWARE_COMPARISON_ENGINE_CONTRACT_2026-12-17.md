# Contrat logiciel MVP — moteur de comparaison scientifique Psychobusiness

Date : 17 décembre 2026  
Version : 0.1 — contrat cible, non implémenté ni testé.

## 1. Objectif du premier moteur

Transformer une comparaison préspécifiée entre benchmark et modèle augmenté en exécution traçable. Le moteur ne décide pas qu'une théorie est vraie ; il vérifie que les entrées, échantillons, transformations, métriques et rapports respectent le protocole.

Le premier périmètre est volontairement restreint : données tabulaires, résultats ordinaux/catégoriels, modèles B0/B1/P1/P2/P3, comparaison d'ajustement sur échantillon commun et rapport agrégé. La validation prédictive prospective est un module ultérieur distinct.

## 2. Entrées minimales

Un projet d'analyse doit fournir :
- identifiant et version du dataset, source, licence, date, empreinte SHA-256 ;
- chemin local du fichier brut (jamais commité) ;
- dictionnaire versionné avec types, modalités, codes spéciaux, unités et provenance ;
- registre des construits et statut de mesure ;
- hypothèse et estimand préspécifiés ;
- registre de comparaison indiquant outcome, benchmark, modèles augmentés, covariables, échantillon cible et métriques ;
- spécification de plan de sondage documentée lorsque l'inférence le requiert ;
- environnement et version du moteur.

Le moteur refuse les champs obligatoires absents, les identifiants non résolus et les statuts de preuve incompatibles avec l'analyse demandée.

## 3. Contrat de comparabilité exécutable

Avant estimation, le moteur doit établir :
1. outcome identique et même codage ;
2. même population/unité/temps de référence ;
3. matrice de comparaison avec échantillon commun ;
4. même formule benchmark et covariables préspécifiées ;
5. variables supplémentaires explicitement listées ;
6. mêmes règles de pondération/plan de sondage ;
7. aucun prédicteur postérieur à l'outcome pour une analyse prédictive ;
8. absence de fuite entre apprentissage et évaluation pour les analyses prédictives.

Pour les comparaisons transversales, le rapport doit afficher explicitement « association transversale / ajustement », jamais « prévision future ».

## 4. Sortie structurée minimale

Chaque exécution produit un JSON de rapport avec :
- `run_id`, `timestamp_utc`, `software_version`, `git_commit`, `environment` ;
- `dataset_id`, `dataset_version`, `sha256`, `n_rows_imported` ;
- `hypothesis_id`, `hypothesis_version`, `estimand`, `analysis_type` ;
- `sample_flow`, `missingness`, `variable_audit` ;
- `models` : formule, statut, N, poids, estimateur, diagnostics et métriques ;
- `comparison_contract` : échantillon commun, cohérence outcome, information temporelle, plan et alertes ;
- `sensitivity_analyses`, `deviations`, `limitations` ;
- `evidence_status` et `permitted_claims`.

Le rapport n'embarque aucune ligne répondant, identifiant individuel, adresse ou microdonnée. Les artefacts exportés sont agrégés.

## 5. Erreurs bloquantes

Bloquer l'analyse ou dégrader explicitement le niveau d'inférence si :
- dataset ou dictionnaire non versionné ;
- colonnes/outcomes non trouvés ou codage inconnu ;
- codes spéciaux traités comme valeurs substantielles ;
- modèles comparés sur des échantillons différents sans comparaison commune ;
- poids, PSU, strates ou variance supposés plutôt que documentés ;
- modèle prédictif avec fuite temporelle ou holdout déjà utilisé pour la sélection ;
- score composite non validé utilisé comme construit établi ;
- tentative de qualifier une association transversale de causalité ou de prévision prospective.

Un mode descriptif peut rester possible lorsque le plan de sondage est incomplet, mais le rapport doit marquer les limites et interdire l'inférence design-based.

## 6. Interface en ligne de commande cible

Interface proposée, à adapter au dépôt existant après audit du code :

```bash
python -m psychobusiness audit --project configs/togo_r10.yml
python -m psychobusiness validate --project configs/togo_r10.yml
python -m psychobusiness compare --project configs/togo_r10.yml --comparison PBM-CMP-TG-R10-Q6
python -m psychobusiness report --run <RUN_ID> --format json,md
```

Ces commandes sont une interface cible, pas des commandes déjà disponibles.

## 7. Tests d'acceptation

- données synthétiques connues : retrouver N, valeurs manquantes, fréquences et empreinte ;
- codes spéciaux : vérifier les domaines variable par variable ;
- échantillons : refuser une comparaison de modèles non identiques ou construire explicitement leur intersection ;
- outcome : refuser un codage ou une modalité inconnue ;
- plan de sondage : distinguer champs présents, documentés et authentifiés ;
- temporalité : détecter prédicteurs post-outcome et fuite ;
- reproductibilité : même entrée, configuration et version donnent des agrégats identiques ;
- confidentialité : aucune ligne individuelle dans les artefacts ;
- rapport : inclure incertitude, diagnostics, limites et statut de preuve ;
- échec : conserver logs et statut non réussi, sans produire un rapport trompeusement complet.

## 8. Séparation des niveaux de preuve

Le logiciel gère au minimum les types d'analyse suivants : `descriptive`, `cross_sectional_association`, `incremental_fit`, `internal_prediction`, `temporal_validation`, `external_validation`, `causal_analysis`, `decision_utility`.

Il ne convertit jamais automatiquement un type en un autre. Une analyse peut recevoir un statut « bloquée », « exploratoire », « exécutable », « exécutée avec avertissements » ou « échec ». Les statuts scientifiques (soutenu, réfuté, répliqué) sont gérés séparément et nécessitent une revue.

## 9. Décision d'implémentation

Avant d'écrire le moteur, inventorier les modules et dépendances réellement présents. Réutiliser le code d'audit Togo existant plutôt que créer une seconde implémentation concurrente. Implémenter d'abord le contrat de comparabilité, le schéma de rapport et les tests synthétiques. Ne pas implémenter de prédiction prospective tant qu'aucune donnée appropriée n'existe.
