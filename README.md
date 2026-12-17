# Automatisation des travaux WP IV

Cette arborescence transforme le protocole WP IV en pipeline reproductible. Elle distingue :

- les **instructions du protocole** : source France, harmonisation C1150/C1152, entropie, leave-one-out, modèles M0-M3, test temporel, robustesses et confidentialité CES ;
- les **paramètres à confirmer** : noms de colonnes, table de recodage des probabilités, vagues réellement disponibles et seuil d'effectif effectif ;
- les **actions actuellement automatisées** : inventaire des fichiers, empreintes SHA-256 et audit CSV partiel ;\n- les **étapes encore à développer** : préparation du panel, estimation M0-M3, évaluation prédictive et rapport empirique.

Le contrat scientifique est consigné dans `config/research_spec.yml`. Il impose trois questions séparées (mesurabilité, information au-delà de la moyenne, gain prédictif) et interdit de présenter un résultat prédictif comme une preuve causale.

## Référence méthodologique

Le chapitre [`docs/CHAPITRE_METHODOLOGIQUE_REFERENCE_WPIV.md`](docs/CHAPITRE_METHODOLOGIQUE_REFERENCE_WPIV.md) formalise le périmètre scientifique, les caractéristiques distributionnelles, les modèles emboîtés M0-M3, la validation temporelle, les tests de robustesse et les critères de décision. Il constitue le document de référence méthodologique ; il ne remplace pas les confirmations de données exigées par la configuration.

## Démarrage

1. Déposer les fichiers CES originaux dans `data/raw/` (sans les modifier).
2. Renseigner `config/study.yml` et `config/variables.yml` à partir des dictionnaires CES.
3. Valider `config/probability_bins.yml` contre le guide CES avant toute estimation.
4. Lancer :

```text
python -m wpiv --config config/study.yml run
```

Les fonctions scientifiques réutilisables sont dans `wpiv/scientific.py`. Après installation d’un interpréteur Python, les tests minimaux se lancent avec :

```text
python -m unittest discover -s tests
```

Chaque exécution produit un manifeste et un statut dans `outputs/<run_id>/`. À ce stade, la commande réalise l'inventaire et un audit CSV partiel ; elle ne réalise pas encore les estimations M0-M3. Le statut demeure bloqué tant que le moteur empirique complet n'est pas implémenté et exécuté.

La structure attendue suit le guide CES : fichiers background, mensuels et trimestriels ; identifiant `A0010`, pays `A0020`, vague `A0030`, poids mensuel `WGT`, poids trimestriel `WGT_Q`, quintile de revenu `B7040_QUINTILE`, et modules probabilistes `C1150_1-8`/`C1152_1-10`. Ces noms doivent être contrôlés contre les métadonnées de chaque version avant fusion.

Le pipeline ajoute aussi les contraintes de diffusion CES : usage scientifique, aucune tentative de désanonymisation ou de rapprochement individuel, citation « ECB Consumer Expectations Survey », mention obligatoire et transmission d’une copie de la recherche à `ecb-ces@ecb.europa.eu`.

Un premier audit réel des fichiers CES 2026 est consigné dans `DATA_AUDIT_2026.md`. Il confirme que C1152 est l’instrument actif et renseigné dans le mensuel 2026, tandis que C1150 est absent de ces vagues. La normalisation des points (0–100) en probabilités (0–1) est documentée, mais l’harmonisation inter-instruments reste bloquée tant que le support commun du WP IV n’est pas fixé.

## Sécurité scientifique

Le pipeline ne publie jamais de microdonnées. Il conserve les données brutes hors des sorties, exige un audit des variables et n'autorise pas la comparaison C1150/C1152 avant harmonisation déclarée.
