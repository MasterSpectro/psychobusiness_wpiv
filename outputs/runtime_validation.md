# Validation du runtime Python et de l’orchestrateur

## Tests scientifiques

Le runtime Python portable 3.13.16 a exécuté 4 tests unitaires : tous passent.

## Orchestrateur

L’exécution complète a inventorié les fichiers CES, calculé les hachages et audité les colonnes. Elle s’est arrêtée avec le statut attendu `blocked` parce que l’harmonisation C1150/C1152 inter-instruments n’est pas validée.

Le contrôle a aussi identifié 293 réponses France 2026 dont les dix points C1152 ne totalisent pas 100. Elles sont journalisées agrégées dans `post_wave31/probability_exclusions_2026.csv` et doivent être exclues des caractéristiques probabilistes conformément au protocole.

Ce blocage est intentionnel : il empêche une estimation silencieuse sur des réponses invalides ou une harmonisation non approuvée.
